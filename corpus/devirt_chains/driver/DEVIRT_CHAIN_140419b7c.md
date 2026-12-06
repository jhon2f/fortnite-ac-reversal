# Devirtualized pseudocode — chain driver_140419b7c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140419b7c` |
| seed | `0xb54f467cd03b648` |
| insns_emulated | `4000` |
| expected_insns | `2216` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2533c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2105 |
| raw mem_writes | 5330 |
| stmts after lifting | 4145 |
| constant-only writes before fold | 2043 |
| constant-only writes after fold  | 2043 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 1505 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.38 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2533e
```

## CSE common sub-expressions

```
    t1 = (v2818 - v2794)
    t2 = (v2820 + v2828)
    t3 = (v2830 - v2811)
    t4 = (v2820 + v3278)
    t5 = (v3280 - v2811)
    t6 = (v2811 + v2794)
    t7 = (v3288 - v3193)
    t8 = (v3296 + v3193)
    t9 = (v3312 + v3340)
   t10 = (v5253 ^ v5251)
   t11 = (v5255 * v5251)
   t12 = (v5266 >> 0x3c)
   t13 = (v5275 >> 0x20)
   t14 = (v5277 >> (zext<64>(extract<7:0>(v5268)) & 0x3f))
   t15 = (v5284 ^ v5262)
   t16 = (v5303 * v5251)
   t17 = (v5316 ^ v5314)
   t18 = (v5318 * v5314)
   t19 = (v5329 >> 0x3c)
   t20 = (v5338 >> 0x20)
   t21 = (v5340 >> (zext<64>(extract<7:0>(v5331)) & 0x3f))
   t22 = (v5347 ^ v5325)
   t23 = (v5354 * v5314)
   t24 = (v5310 ^ v5361)
   t25 = (v5374 ^ v5372)
   t26 = (v5376 * v5372)
   t27 = (v5387 >> 0x3c)
   t28 = (v5396 >> 0x20)
   t29 = (v5398 >> (zext<64>(extract<7:0>(v5389)) & 0x3f))
   t30 = (v5412 ^ v5365)
   t31 = (v5405 ^ v5383)
   t32 = (v5421 * v5372)
   t33 = (v5428 ^ v5361)
   t34 = (v5439 ^ v5432)
   t35 = (v5441 | v5414)
   t36 = (v5457 ^ v5455)
   t37 = (v5459 * v5455)
   t38 = (v5470 >> 0x3c)
   t39 = (v5479 >> 0x20)
   t40 = (v5481 >> (zext<64>(extract<7:0>(v5472)) & 0x3f))
   t41 = (v5488 ^ v5466)
   t42 = (v5495 * v5455)
   t43 = (v5502 ^ v5361)
   t44 = (v5513 ^ v5506)
   t45 = (v5515 | v5448)
   t46 = concat(0x0, ((v5601 == 1) ? 0x1 : 0x0))
   t47 = (v4681 ^ v5634)
   t48 = (v5636 * v5634)
   t49 = (v5647 >> 0x3c)
   t50 = (v5656 >> 0x20)
   t51 = (v5658 >> (zext<64>(extract<7:0>(v5649)) & 0x3f))
   t52 = zext<?>(v5672)
   t53 = (v5665 ^ v5643)
   t54 = (v5691 * v5634)
   t55 = (v5698 ^ v5361)
   t56 = (v5702 - v5570)
   t57 = (v5709 - v5585)
   t58 = (v5736 + v5728)
   t59 = (v5738 * v5673)
   t60 = (v5585 + v5786)
   t61 = (v5790 + v5570)
   t62 = (v5811 - v5803)
   t63 = (v6200 - v5786)
   t64 = (v6224 + v6216)
   t65 = (v6252 + v5790)
   t66 = (v6278 + v6276)
   t67 = (v6327 * v6329)
   t68 = (v6402 | v6404)
   t69 = (v6413 - v6355)
   t70 = (v6423 * v6406)
   t71 = (v6488 - v6355)
   t72 = (v6526 + v6519)
   t73 = (v6534 - v6425)
   t74 = (v6415 - v6425)
   t75 = (v6425 + v6355)
   t76 = -(v6613)
   t77 = (v6627 * v6613)
   t78 = (v6629 - v6623)
   t79 = (v6645 + v6623)
   t80 = (v6633 + v6649)
   t81 = (v6669 | v6400)
   t82 = -(v6649)
   t83 = (v6703 * v6685)
   t84 = (v6711 + v6657)
   t85 = (v6777 * v6759)
   t86 = (v6783 + v6779)
   t87 = (v6785 * v4278)
   t88 = (v6808 - v6801)
   t89 = (v6818 + v6810)
   t90 = (v6743 | v6643)
   t91 = (v6871 * v6820)
   t92 = (v6888 + v6884)
   t93 = (v6406 | v6855)
   t94 = (v6940 | v5092)
   t95 = (v6956 * v6947)
   t96 = (v6971 - v6958)
   t97 = (v6987 + v6979)
   t98 = (v6924 + v6958)
   t99 = (v7003 - v6958)
  t100 = zext<?>(v7189)
  t101 = zext<?>(v7192)
  t102 = zext<?>(v7200)
  t103 = zext<?>(v7203)
  t104 = (v7211 >> 0x1d)
  t105 = zext<?>(v7220)
  t106 = zext<?>(v7223)
  t107 = concat(0x0, (((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v7257)
  t109 = zext<?>(v7266)
  t110 = zext<?>(v7275)
  t111 = (v7267 << 0x1d)
  t112 = (v7204 | v7283)
  t113 = (v7297 >> 0x3a)
  t114 = concat(0x0, extract<7:0>(v7299))
  t115 = concat(extract<63:8>(v7344), (((~(v7323) & ~(v7327)) == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, ((v7408 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, ((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7408 == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, (((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7408 == 1) ? 0x1 : 0x0)) | (((~(v7323) & ~(v7327)) == 1) ? 0x1 : 0x0)))
  t119 = concat(0x0, ((((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7408 == 1) ? 0x1 : 0x0)) | (((~(v7323) & ~(v7327)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7299)))
  t120 = (v7434 & v7290)
  t121 = zext<?>(v7444)
  t122 = (v7445 << 0x3a)
  t123 = (v7436 | v7447)
  t124 = (v7461 * v7454)
  t125 = (v7467 * v7454)
  t126 = (v7469 + v7187)
  t127 = (v7473 * v6759)
  t128 = (v7481 + v7463)
  t129 = (v7629 * v7631)
  t130 = (v7633 + v7639)
  t131 = (v7647 - v7625)
  t132 = (v7639 + v7631)
  t133 = (v7669 - v7625)
  t134 = (v7671 - v7665)
  t135 = (v7679 * v6676)
  t136 = (v7691 * v7631)
  t137 = (v7693 + v7639)
  t138 = (v7697 - v7625)
  t139 = (v7705 - v7665)
  t140 = (v7713 + v7665)
  t141 = (v7721 - v7687)
  t142 = (v7729 + v7687)
  t143 = (v7753 + v7745)
  t144 = (v8042 * v8034)
  t145 = (v8034 - v8044)
  t146 = (v8058 + v8048)
  t147 = (v8080 + v8072)
  t148 = (v8118 + v8056)
  t149 = (v8150 + v8142)
  t150 = (v8152 + v7331)
  t151 = (v8404 ^ v8402)
  t152 = (v8406 * v8402)
  t153 = (v8417 >> 0x3c)
  t154 = (v8426 >> 0x20)
  t155 = (v8428 >> (zext<64>(extract<7:0>(v8419)) & 0x3f))
  t156 = (v8444 ^ v8442)
  t157 = (v8446 * v8442)
  t158 = (v8457 >> 0x3c)
  t159 = (v8466 >> 0x20)
  t160 = (v8468 >> (zext<64>(extract<7:0>(v8459)) & 0x3f))
  t161 = (v8435 ^ v8413)
  t162 = (v8482 * v8402)
  t163 = (v8475 ^ v8453)
  t164 = (v8493 * v8442)
  t165 = (v8500 ^ v8489)
  t166 = (v8511 ^ v8504)
  t167 = (v8533 ^ v8520)
  t168 = (v8535 * v8520)
  t169 = (v8546 >> 0x3c)
  t170 = (v8555 >> 0x20)
  t171 = (v8557 >> (zext<64>(extract<7:0>(v8548)) & 0x3f))
  t172 = (v8564 ^ v8542)
  t173 = (v8571 * v8520)
  t174 = (v8578 ^ v8489)
  t175 = (v8600 ^ v8582)
  t176 = (v8611 ^ v8609)
  t177 = (v8613 * v8609)
  t178 = (v8624 >> 0x3c)
  t179 = (v8633 >> 0x20)
  t180 = (v8635 >> (zext<64>(extract<7:0>(v8626)) & 0x3f))
  t181 = (v8602 | v8513)
  t182 = (v8642 ^ v8620)
  t183 = (v8656 * v8609)
  t184 = (v8663 ^ v8489)
  t185 = (v8674 ^ v8667)
  t186 = (v8676 | v8649)
  t187 = concat(0x0, ((v8704 == 1) ? 0x1 : 0x0))
  t188 = (v8723 ^ v8710)
  t189 = (v8725 * v8710)
  t190 = (v8736 >> 0x3c)
  t191 = (v8745 >> 0x20)
  t192 = (v8747 >> (zext<64>(extract<7:0>(v8738)) & 0x3f))
  t193 = (v8763 ^ v8761)
  t194 = (v8765 * v8761)
  t195 = (v8776 >> 0x3c)
  t196 = (v8785 >> 0x20)
  t197 = (v8787 >> (zext<64>(extract<7:0>(v8778)) & 0x3f))
  t198 = (v8754 ^ v8732)
  t199 = (v8801 * v8710)
  t200 = (v8794 ^ v8772)
  t201 = (v8812 * v8761)
  t202 = (v8808 ^ v8819)
  t203 = (v8832 ^ v8823)
  t204 = (v8854 ^ v8841)
  t205 = (v8856 * v8841)
  t206 = (v8867 >> 0x3c)
  t207 = (v8876 >> 0x20)
  t208 = (v8878 >> (zext<64>(extract<7:0>(v8869)) & 0x3f))
  t209 = (v8885 ^ v8863)
  t210 = (v8892 * v8841)
  t211 = (v8899 ^ v8830)
  t212 = (v8921 ^ v8903)
  t213 = (v8708 ^ v8930)
  t214 = (v8932 * v8930)
  t215 = (v8943 >> 0x3c)
  t216 = (v8952 >> 0x20)
  t217 = (v8954 >> (zext<64>(extract<7:0>(v8945)) & 0x3f))
  t218 = (v8923 | v8834)
  t219 = (v8961 ^ v8939)
  t220 = (v8975 * v8930)
  t221 = (v8982 ^ v8830)
  t222 = (v8993 ^ v8986)
  t223 = (v8995 | v8968)
  t224 = concat(0x0, ((v9036 == 1) ? 0x1 : 0x0))
  t225 = (v9307 - v9236)
  t226 = (v9317 - v9298)
  t227 = (v9327 + v9319)
  t228 = (v9298 + v9236)
  t229 = (v9341 + v9337)
  t230 = (v9264 + v9461)
  t231 = (v9468 - v9438)
  t232 = (v9470 - v9455)
  t233 = (v9494 + v9486)
  t234 = (v9530 - v9523)
  t235 = (v9540 + v9532)
  t236 = (v9523 + v9236)
  t237 = (v9554 + v9550)
  t238 = (v9305 - v9264)
  t239 = (v9600 - v9585)
  t240 = (v9610 + v9602)
  t241 = (v9585 + v9264)
  t242 = (v9624 + v9620)
  t243 = (v9664 - v9657)
  t244 = (v9674 + v9666)
  t245 = (v9657 + v9236)
  t246 = (v9688 + v9684)
  t247 = (v9754 - v9264)
  t248 = (v9756 - v9734)
  t249 = (v9724 + v9764)
  t250 = (v9734 + v9780)
  t251 = (v9592 - v9784)
  t252 = (v9800 + v9792)
  t253 = (v9812 + v9764)
  t254 = (v9819 - v9780)
  t255 = (v9849 + v9841)
  t256 = (v9784 + v9264)
  t257 = (v9913 - v9906)
  t258 = (v9923 + v9915)
  t259 = (v9906 + v9236)
  t260 = (v9948 + v9933)
  t261 = (v9309 - v9979)
  t262 = (v9994 + v9986)
  t263 = (v9979 + v9236)
  t264 = (v10008 + v10004)
  t265 = (v10204 * v10202)
  t266 = (v10932 ^ v10928)
  t267 = (v10934 * v10928)
  t268 = (v10945 >> 0x3c)
  t269 = (v10954 >> 0x20)
  t270 = (v10956 >> (zext<64>(extract<7:0>(v10947)) & 0x3f))
  t271 = (v10972 ^ v10970)
  t272 = (v10974 * v10970)
  t273 = (v10985 >> 0x3c)
  t274 = (v10994 >> 0x20)
  t275 = (v10996 >> (zext<64>(extract<7:0>(v10987)) & 0x3f))
  t276 = (v10963 ^ v10941)
  t277 = (v11010 * v10928)
  t278 = (v11003 ^ v10981)
  t279 = (v11021 * v10970)
  t280 = (v11017 ^ v11028)
  t281 = (v11039 ^ v11032)
  t282 = (v11063 ^ v11061)
  t283 = (v11065 * v11061)
  t284 = (v11076 >> 0x3c)
  t285 = (v11085 >> 0x20)
  t286 = (v11087 >> (zext<64>(extract<7:0>(v11078)) & 0x3f))
  t287 = (v11094 ^ v11072)
  t288 = (v11101 * v11061)
  t289 = (v11108 ^ v11028)
  t290 = (v11119 ^ v11112)
  t291 = (v11143 ^ v11141)
  t292 = (v11145 * v11141)
  t293 = (v11156 >> 0x3c)
  t294 = (v11165 >> 0x20)
  t295 = (v11167 >> (zext<64>(extract<7:0>(v11158)) & 0x3f))
  t296 = (v11174 ^ v11152)
  t297 = (v11181 * v11141)
  t298 = (v11188 ^ v11028)
  t299 = (v11199 ^ v11192)
  t300 = (v11261 | v11048)
  t301 = (v11263 | v11208)
  t302 = concat(0x0, ((v11282 == 1) ? 0x1 : 0x0))
  t303 = (v11288 ^ v11286)
  t304 = (v11290 * v11286)
  t305 = (v11301 >> 0x3c)
  t306 = (v11310 >> 0x20)
  t307 = (v11312 >> (zext<64>(extract<7:0>(v11303)) & 0x3f))
  t308 = zext<?>(v11326)
  t309 = (v11319 ^ v11297)
  t310 = (v11334 * v11286)
  t311 = (v11341 ^ v11028)
  t312 = (v11371 - v11363)
  t313 = (v11381 + v11373)
  t314 = (v11383 * v11327)
  t315 = (v11391 + v11363)
  t316 = (v11407 ^ v11405)
  t317 = (v11409 * v11405)
  t318 = (v11420 >> 0x3c)
  t319 = (v11429 >> 0x20)
  t320 = (v11431 >> (zext<64>(extract<7:0>(v11422)) & 0x3f))
  t321 = (v11438 ^ v11416)
  t322 = (v11445 * v11405)
  t323 = (v11452 ^ v8489)
  t324 = (v11496 - v11397)
  t325 = (v11510 - v11397)
  t326 = (v11528 + v11520)
  t327 = (v11540 ^ v11538)
  t328 = (v11542 * v11538)
  t329 = (v11553 >> 0x3c)
  t330 = (v11562 >> 0x20)
  t331 = (v11564 >> (zext<64>(extract<7:0>(v11555)) & 0x3f))
  t332 = (v11571 ^ v11549)
  t333 = (v11578 * v11538)
  t334 = (v11585 ^ v8830)
  t335 = (v11589 - v11397)
  t336 = (v11636 - v11604)
  t337 = (v11660 + v11652)
  t338 = (v11604 + v9156)
  t339 = (v11686 + v11678)
  t340 = (v11723 + v9236)
  t341 = (v11738 * v11740)
  t342 = (v11740 - v11730)
  t343 = (v11754 + v11746)
  t344 = (v11395 | v11248)
  t345 = (v11742 - v11730)
  t346 = (v11818 + v11810)
  t347 = (v11834 - v11730)
  t348 = (v11844 * v11801)
  t349 = (v11826 - v11852)
  t350 = (v11746 - v11879)
  t351 = (v11895 + v11754)
  t352 = (v11927 - v11852)
  t353 = (v11879 + v11730)
  t354 = (v12021 + v12013)
  t355 = zext<?>(v12057)
  t356 = -(v12060)
  t357 = (v12070 * v12072)
  t358 = (v12072 - v12058)
  t359 = (v12104 + v12096)
  t360 = (v12074 + v12096)
  t361 = (v11801 * v12106)
  t362 = (v12126 - v12122)
  t363 = (v12114 - v12122)
  t364 = (v12106 - v12122)
  t365 = (v12172 + v12122)
  t366 = (v12281 * v12283)
  t367 = (v12285 - v12058)
  t368 = (v12283 + v12301)
  t369 = (v12351 | v12333)
  t370 = (v12369 * v12309)
  t371 = (v12317 - v12376)
  t372 = (v12309 - v12376)
  t373 = (v12325 + v12376)
  t374 = zext<?>(v12444)
  t375 = zext<?>(v12452)
  t376 = zext<?>(v12476)
  t377 = (v12491 >> 0x17)
  t378 = zext<?>(v12518)
  t379 = zext<?>(v12521)
  t380 = concat(0x0, (((~(v12538) & ~(v12542)) == 1) ? 0x1 : 0x0))
  t381 = concat(0x0, (((~(v12555) & ~(v12559)) == 1) ? 0x1 : 0x0))
  t382 = zext<?>(v12563)
  t383 = zext<?>(v12574)
  t384 = zext<?>(v12582)
  t385 = zext<?>(v12591)
  t386 = zext<?>(v12600)
  t387 = (v12592 << 0x17)
  t388 = (v12622 >> 0x2e)
  t389 = zext<?>(v12642)
  t390 = concat(0x0, (((~(v12659) & ~(v12663)) == 1) ? 0x1 : 0x0))
  t391 = zext<?>(v12667)
  t392 = concat(0x0, ((v12688 == 1) ? 0x1 : 0x0))
  t393 = zext<?>(v12692)
  t394 = zext<?>(v12700)
  t395 = concat(0x0, (((~(v12717) & ~(v12721)) == 1) ? 0x1 : 0x0))
  t396 = zext<?>(v12725)
  t397 = zext<?>(v12734)
  t398 = concat(0x0, ((v12755 == 1) ? 0x1 : 0x0))
  t399 = zext<?>(v12759)
  t400 = zext<?>(v12767)
  t401 = zext<?>(v12775)
  t402 = zext<?>(v12784)
  t403 = zext<?>(v12793)
  t404 = zext<?>(v12802)
  t405 = (v12811 & v12615)
  t406 = (v12803 << 0x2e)
  t407 = (v12813 | v12820)
  t408 = (v12847 | v11121)
  t409 = concat(extract<63:8>(v12735), 0x0)
  t410 = (v12849 | v11041)
  t411 = concat(extract<63:8>(v12876), ((v12881 == 0) ? 0x1 : 0x0))
  t412 = concat(extract<63:8>(v12876), (((v12881 == 0) ? 0x1 : 0x0) & 0xba))
  t413 = zext<?>(v12900)
  t414 = zext<?>(v12912)
  t415 = zext<?>(v12924)
  t416 = (v12937 - v12834)
  t417 = (v12903 * v12939)
  t418 = zext<?>(v12964)
  t419 = zext<?>(v12967)
  t420 = zext<?>(v12975)
  t421 = (v12910 >> 0x1a)
  t422 = zext<?>(v12997)
  t423 = zext<?>(v13000)
  t424 = zext<?>(v13017)
  t425 = zext<?>(v13020)
  t426 = concat(0x0, (((~(v13054) & ~(v13058)) == 1) ? 0x1 : 0x0))
  t427 = zext<?>(v13089)
  t428 = zext<?>(v13105)
  t429 = zext<?>(v13114)
  t430 = (v13106 << 0x1a)
  t431 = (v13136 >> 0x34)
  t432 = zext<?>(v13156)
  t433 = concat(0x0, (((~(v13230) & ~(v13234)) == 1) ? 0x1 : 0x0))
  t434 = zext<?>(v13305)
  t435 = zext<?>(v13314)
  t436 = concat(0x0, ((v13335 == 1) ? 0x1 : 0x0))
  t437 = zext<?>(v13339)
  t438 = zext<?>(v13347)
  t439 = zext<?>(v13355)
  t440 = zext<?>(v13364)
  t441 = zext<?>(v13381)
  t442 = (v13390 & v13129)
  t443 = (v13382 << 0x34)
  t444 = (v13392 | v13399)
  t445 = (v13406 - v13413)
  t446 = (v13413 + v12958)
  t447 = (v13415 - v12958)
  t448 = (v13439 - v12958)
  t449 = (v13496 * v13498)
  t450 = (v13520 * v13522)
  t451 = (v13530 * v13528)
  t452 = (v13536 * v13528)
  t453 = (v13542 * v13522)
  t454 = (v13549 + v13498)
  t455 = (v13594 | v12351)
  t456 = (v13577 * v13601)
  t457 = (v13647 * v13635)
  t458 = (v13679 * v13522)
  t459 = (v13532 + v13681)
  t460 = (v13693 * v13522)
  t461 = (v13524 * v13677)
  t462 = (v13703 + v13695)
  t463 = (v13705 + v13699)
  t464 = (v13538 + v13735)
  t465 = (v13553 + v13735)
  t466 = (v13645 | v13843)
  t467 = (v13845 | v13836)
  t468 = (v13861 * v13852)
  t469 = (v13867 + v13863)
  t470 = (v13892 | v13843)
  t471 = (v13894 | v13859)
  t472 = (v13901 * v13908)
  t473 = (v13914 * v13916)
  t474 = (v13918 - v13910)
  t475 = (v13942 * v13916)
  t476 = (v13950 * v13916)
  t477 = (v13944 + v13934)
  t478 = (v13957 - v13934)
  t479 = (v13977 - v13934)
  t480 = (v14064 - v14062)
  t481 = (v14074 + v14066)
  t482 = (v14076 * v14084)
  t483 = (v14062 + v14090)
  t484 = (v14092 + v14086)
  t485 = (v14108 - v14100)
  t486 = (v14130 - v14122)
  t487 = (v14140 + v14122)
  t488 = (v14173 + v14090)
  t489 = (v14175 + v11456)
  t490 = (v14229 + v14090)
  t491 = (v14286 * v14084)
  t492 = (v14276 - v14294)
  t493 = (v14306 + v14298)
  t494 = (v14328 + v14320)
  t495 = (v14357 + v14349)
  t496 = (v14379 + v14294)
  t497 = (v14419 + v14411)
  t498 = (v14421 + v11700)
  t499 = (v14605 * v14603)
  t500 = (v14611 >> 0x20)
  t501 = (v14620 >> 0x3c)
  t502 = (v14613 >> (zext<64>(extract<7:0>(v14622)) & 0x3f))
  t503 = (v14629 ^ v14607)
  t504 = (v14638 * v14603)
  t505 = (v14645 ^ v14599)
  t506 = (v14601 << 0x30)
  t507 = (v14656 | v14495)
  t508 = (v14670 * v14649)
  t509 = -(v14672)
  t510 = (v14688 * v14649)
  t511 = (v14694 ^ v14599)
  t512 = (v14696 ^ v14690)
  t513 = (v14710 * v14649)
  t514 = (v14716 - v14712)
  t515 = extract<63:56>(v2048)
  t516 = extract<55:48>(v2048)
  t517 = extract<47:40>(v2048)
  t518 = extract<39:32>(v2048)
  t519 = extract<31:24>(v2048)
  t520 = extract<23:16>(v2048)
  t521 = extract<15:8>(v2048)
  t522 = extract<63:56>(v2050)
  t523 = extract<55:48>(v2050)
  t524 = extract<47:40>(v2050)
  t525 = extract<39:32>(v2050)
  t526 = extract<31:24>(v2050)
  t527 = extract<23:16>(v2050)
  t528 = extract<15:8>(v2050)
  t529 = extract<63:56>(v2054)
  t530 = extract<55:48>(v2054)
  t531 = extract<47:40>(v2054)
  t532 = extract<39:32>(v2054)
  t533 = extract<31:24>(v2054)
  t534 = extract<23:16>(v2054)
  t535 = extract<15:8>(v2054)
  t536 = extract<63:56>(v2058)
  t537 = extract<55:48>(v2058)
  t538 = extract<47:40>(v2058)
  t539 = extract<39:32>(v2058)
  t540 = extract<31:24>(v2058)
  t541 = extract<23:16>(v2058)
  t542 = extract<15:8>(v2058)
  t543 = extract<63:56>(v2056)
  t544 = extract<55:48>(v2056)
  t545 = extract<47:40>(v2056)
  t546 = extract<39:32>(v2056)
  t547 = extract<31:24>(v2056)
  t548 = extract<23:16>(v2056)
  t549 = extract<15:8>(v2056)
  t550 = extract<63:56>(v2051)
  t551 = extract<55:48>(v2051)
  t552 = extract<47:40>(v2051)
  t553 = extract<39:32>(v2051)
  t554 = extract<31:24>(v2051)
  t555 = extract<23:16>(v2051)
  t556 = extract<15:8>(v2051)
  t557 = extract<63:56>(v2053)
  t558 = extract<55:48>(v2053)
  t559 = extract<47:40>(v2053)
  t560 = extract<39:32>(v2053)
  t561 = extract<31:24>(v2053)
  t562 = extract<23:16>(v2053)
  t563 = extract<15:8>(v2053)
  t564 = extract<63:56>(v2055)
  t565 = extract<55:48>(v2055)
  t566 = extract<47:40>(v2055)
  t567 = extract<39:32>(v2055)
  t568 = extract<31:24>(v2055)
  t569 = extract<23:16>(v2055)
  t570 = extract<15:8>(v2055)
  t571 = extract<63:56>(v2057)
  t572 = extract<55:48>(v2057)
  t573 = extract<47:40>(v2057)
  t574 = extract<39:32>(v2057)
  t575 = extract<31:24>(v2057)
  t576 = extract<23:16>(v2057)
  t577 = extract<15:8>(v2057)
  t578 = extract<63:56>(v2403)
  t579 = extract<55:48>(v2403)
  t580 = extract<47:40>(v2403)
  t581 = extract<39:32>(v2403)
  t582 = extract<31:24>(v2403)
  t583 = extract<23:16>(v2403)
  t584 = extract<15:8>(v2403)
  t585 = extract<63:56>(v2059)
  t586 = extract<55:48>(v2059)
  t587 = extract<47:40>(v2059)
  t588 = extract<39:32>(v2059)
  t589 = extract<31:24>(v2059)
  t590 = extract<23:16>(v2059)
  t591 = extract<15:8>(v2059)
  t592 = extract<63:56>(v2049)
  t593 = extract<55:48>(v2049)
  t594 = extract<47:40>(v2049)
  t595 = extract<39:32>(v2049)
  t596 = extract<31:24>(v2049)
  t597 = extract<23:16>(v2049)
  t598 = extract<15:8>(v2049)
  t599 = extract<63:56>(v3344)
  t600 = extract<55:48>(v3344)
  t601 = extract<47:40>(v3344)
  t602 = extract<39:32>(v3344)
  t603 = extract<31:24>(v3344)
  t604 = extract<23:16>(v3344)
  t605 = extract<15:8>(v3344)
  t606 = extract<63:56>(v4655)
  t607 = extract<55:48>(v4655)
  t608 = extract<47:40>(v4655)
  t609 = extract<39:32>(v4655)
  t610 = extract<31:24>(v4655)
  t611 = extract<23:16>(v4655)
  t612 = extract<15:8>(v4655)
  t613 = extract<63:56>(v4668)
  t614 = extract<55:48>(v4668)
  t615 = extract<47:40>(v4668)
  t616 = extract<39:32>(v4668)
  t617 = extract<31:24>(v4668)
  t618 = extract<23:16>(v4668)
  t619 = extract<15:8>(v4668)
  t620 = extract<63:56>(v4683)
  t621 = extract<55:48>(v4683)
  t622 = extract<47:40>(v4683)
  t623 = extract<39:32>(v4683)
  t624 = extract<31:24>(v4683)
  t625 = extract<23:16>(v4683)
  t626 = extract<15:8>(v4683)
  t627 = extract<63:56>(v4696)
  t628 = extract<55:48>(v4696)
  t629 = extract<47:40>(v4696)
  t630 = extract<39:32>(v4696)
  t631 = extract<31:24>(v4696)
  t632 = extract<23:16>(v4696)
  t633 = extract<15:8>(v4696)
  t634 = extract<63:56>(v4722)
  t635 = extract<55:48>(v4722)
  t636 = extract<47:40>(v4722)
  t637 = extract<39:32>(v4722)
  t638 = extract<31:24>(v4722)
  t639 = extract<23:16>(v4722)
  t640 = extract<15:8>(v4722)
  t641 = (extract<31:0>(v5632) & 0x1)
  t642 = extract<63:56>(v5673)
  t643 = extract<55:48>(v5673)
  t644 = extract<47:40>(v5673)
  t645 = extract<39:32>(v5673)
  t646 = extract<31:24>(v5672)
  t647 = extract<23:16>(v5672)
  t648 = extract<15:8>(v5672)
  t649 = extract<63:56>(v5790)
  t650 = extract<55:48>(v5790)
  t651 = extract<47:40>(v5790)
  t652 = extract<39:32>(v5790)
  t653 = extract<31:24>(v5790)
  t654 = extract<23:16>(v5790)
  t655 = extract<15:8>(v5790)
  t656 = extract<63:56>(v6292)
  t657 = extract<55:48>(v6292)
  t658 = extract<47:40>(v6292)
  t659 = extract<39:32>(v6292)
  t660 = extract<31:24>(v6292)
  t661 = extract<23:16>(v6292)
  t662 = extract<15:8>(v6292)
  t663 = extract<63:56>(v6594)
  t664 = extract<55:48>(v6594)
  t665 = extract<47:40>(v6594)
  t666 = extract<39:32>(v6594)
  t667 = extract<31:24>(v6594)
  t668 = extract<23:16>(v6594)
  t669 = extract<15:8>(v6594)
  t670 = extract<63:56>(v6676)
  t671 = extract<55:48>(v6676)
  t672 = extract<47:40>(v6676)
  t673 = extract<39:32>(v6676)
  t674 = extract<31:24>(v6676)
  t675 = extract<23:16>(v6676)
  t676 = extract<15:8>(v6676)
  t677 = extract<63:56>(v6759)
  t678 = extract<55:48>(v6759)
  t679 = extract<47:40>(v6759)
  t680 = extract<39:32>(v6759)
  t681 = extract<31:24>(v6759)
  t682 = extract<23:16>(v6759)
  t683 = extract<15:8>(v6759)
  t684 = extract<31:0>(v7187)
  t685 = (v7189 & 0x1fffffff)
  t686 = extract<31:0>((v7177 + v7187))
  t687 = (v7200 & 0x1fffffff)
  t688 = extract<31:0>(v7213)
  t689 = (v7220 & 0x1fffffff)
  t690 = (v7192 - v7203)
  t691 = extract<31:0>(v7255)
  t692 = (extract<31:0>(v7213) + v7257)
  t693 = (0x1fffffff & v7266)
  t694 = (v7223 - v7275)
  t695 = extract<63:56>(v7331)
  t696 = extract<55:48>(v7331)
  t697 = extract<47:40>(v7331)
  t698 = extract<39:32>(v7331)
  t699 = extract<31:24>(v7331)
  t700 = extract<23:16>(v7331)
  t701 = extract<15:8>(v7331)
  t702 = extract<63:56>(v7344)
  t703 = extract<55:48>(v7344)
  t704 = extract<47:40>(v7344)
  t705 = extract<39:32>(v7344)
  t706 = extract<31:24>(v7344)
  t707 = extract<23:16>(v7344)
  t708 = extract<15:8>(v7344)
  t709 = extract<63:56>(v6715)
  t710 = extract<55:48>(v6715)
  t711 = extract<47:40>(v6715)
  t712 = extract<39:32>(v6715)
  t713 = extract<31:24>(v6715)
  t714 = extract<23:16>(v6715)
  t715 = extract<15:8>(v6715)
  t716 = extract<63:56>(v6793)
  t717 = extract<55:48>(v6793)
  t718 = extract<47:40>(v6793)
  t719 = extract<39:32>(v6793)
  t720 = extract<31:24>(v6793)
  t721 = extract<23:16>(v6793)
  t722 = extract<15:8>(v6793)
  t723 = extract<63:56>(v6896)
  t724 = extract<55:48>(v6896)
  t725 = extract<47:40>(v6896)
  t726 = extract<39:32>(v6896)
  t727 = extract<31:24>(v6896)
  t728 = extract<23:16>(v6896)
  t729 = extract<15:8>(v6896)
  t730 = extract<63:56>(v7051)
  t731 = extract<55:48>(v7051)
  t732 = extract<47:40>(v7051)
  t733 = extract<39:32>(v7051)
  t734 = extract<31:24>(v7051)
  t735 = extract<23:16>(v7051)
  t736 = extract<15:8>(v7051)
  t737 = (v7257 & 0x1fffffff)
  t738 = ((((((~(v7249) & ~(v7253)) == 1) ? 0x1 : 0x0) & ((v7408 == 1) ? 0x1 : 0x0)) | (((~(v7323) & ~(v7327)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7299))
  t739 = zext<?>(v7443)
  t740 = extract<63:56>(v7485)
  t741 = extract<55:48>(v7485)
  t742 = extract<47:40>(v7485)
  t743 = extract<39:32>(v7485)
  t744 = extract<31:24>(v7485)
  t745 = extract<23:16>(v7485)
  t746 = extract<15:8>(v7485)
  t747 = extract<63:56>(v7767)
  t748 = extract<55:48>(v7767)
  t749 = extract<47:40>(v7767)
  t750 = extract<39:32>(v7767)
  t751 = extract<31:24>(v7767)
  t752 = extract<23:16>(v7767)
  t753 = extract<15:8>(v7767)
  t754 = extract<63:56>(v8178)
  t755 = extract<55:48>(v8178)
  t756 = extract<47:40>(v8178)
  t757 = extract<39:32>(v8178)
  t758 = extract<31:24>(v8178)
  t759 = extract<23:16>(v8178)
  t760 = extract<15:8>(v8178)
  t761 = extract<63:56>(v8218)
  t762 = extract<55:48>(v8218)
  t763 = extract<47:40>(v8218)
  t764 = extract<39:32>(v8218)
  t765 = extract<31:24>(v8218)
  t766 = extract<23:16>(v8218)
  t767 = extract<15:8>(v8218)
  t768 = extract<63:56>(v8489)
  t769 = extract<55:48>(v8489)
  t770 = extract<47:40>(v8489)
  t771 = extract<39:32>(v8489)
  t772 = extract<31:24>(v8489)
  t773 = extract<23:16>(v8489)
  t774 = extract<15:8>(v8489)
  t775 = extract<63:56>(v8708)
  t776 = extract<55:48>(v8708)
  t777 = extract<47:40>(v8708)
  t778 = extract<39:32>(v8708)
  t779 = extract<31:24>(v8708)
  t780 = extract<23:16>(v8708)
  t781 = extract<15:8>(v8708)
  t782 = extract<63:56>(v8830)
  t783 = extract<55:48>(v8830)
  t784 = extract<47:40>(v8830)
  t785 = extract<39:32>(v8830)
  t786 = extract<31:24>(v8830)
  t787 = extract<23:16>(v8830)
  t788 = extract<15:8>(v8830)
  t789 = extract<63:56>(v9141)
  t790 = extract<55:48>(v9141)
  t791 = extract<47:40>(v9141)
  t792 = extract<39:32>(v9141)
  t793 = extract<31:24>(v9141)
  t794 = extract<23:16>(v9141)
  t795 = extract<15:8>(v9141)
  t796 = extract<63:56>(v9156)
  t797 = extract<55:48>(v9156)
  t798 = extract<47:40>(v9156)
  t799 = extract<39:32>(v9156)
  t800 = extract<31:24>(v9156)
  t801 = extract<23:16>(v9156)
  t802 = extract<15:8>(v9156)
  t803 = extract<63:56>(v9169)
  t804 = extract<55:48>(v9169)
  t805 = extract<47:40>(v9169)
  t806 = extract<39:32>(v9169)
  t807 = extract<31:24>(v9169)
  t808 = extract<23:16>(v9169)
  t809 = extract<15:8>(v9169)
  t810 = extract<63:56>(v9182)
  t811 = extract<55:48>(v9182)
  t812 = extract<47:40>(v9182)
  t813 = extract<39:32>(v9182)
  t814 = extract<31:24>(v9182)
  t815 = extract<23:16>(v9182)
  t816 = extract<15:8>(v9182)
  t817 = extract<63:56>(v9195)
  t818 = extract<55:48>(v9195)
  t819 = extract<47:40>(v9195)
  t820 = extract<39:32>(v9195)
  t821 = extract<31:24>(v9195)
  t822 = extract<23:16>(v9195)
  t823 = extract<15:8>(v9195)
  t824 = extract<63:56>(v9210)
  t825 = extract<55:48>(v9210)
  t826 = extract<47:40>(v9210)
  t827 = extract<39:32>(v9210)
  t828 = extract<31:24>(v9210)
  t829 = extract<23:16>(v9210)
  t830 = extract<15:8>(v9210)
  t831 = extract<63:56>(v9223)
  t832 = extract<55:48>(v9223)
  t833 = extract<47:40>(v9223)
  t834 = extract<39:32>(v9223)
  t835 = extract<31:24>(v9223)
  t836 = extract<23:16>(v9223)
  t837 = extract<15:8>(v9223)
  t838 = extract<63:56>(v9238)
  t839 = extract<55:48>(v9238)
  t840 = extract<47:40>(v9238)
  t841 = extract<39:32>(v9238)
  t842 = extract<31:24>(v9238)
  t843 = extract<23:16>(v9238)
  t844 = extract<15:8>(v9238)
  t845 = extract<63:56>(v9266)
  t846 = extract<55:48>(v9266)
  t847 = extract<47:40>(v9266)
  t848 = extract<39:32>(v9266)
  t849 = extract<31:24>(v9266)
  t850 = extract<23:16>(v9266)
  t851 = extract<15:8>(v9266)
  t852 = extract<63:56>(v9279)
  t853 = extract<55:48>(v9279)
  t854 = extract<47:40>(v9279)
  t855 = extract<39:32>(v9279)
  t856 = extract<31:24>(v9279)
  t857 = extract<23:16>(v9279)
  t858 = extract<15:8>(v9279)
  t859 = extract<63:56>(v9236)
  t860 = extract<55:48>(v9236)
  t861 = extract<47:40>(v9236)
  t862 = extract<39:32>(v9236)
  t863 = extract<31:24>(v9236)
  t864 = extract<23:16>(v9236)
  t865 = extract<15:8>(v9236)
  t866 = extract<15:8>(v10026)
  t867 = extract<15:0>(v10026)
  t868 = extract<63:56>(v10212)
  t869 = extract<55:48>(v10212)
  t870 = extract<47:40>(v10212)
  t871 = extract<39:32>(v10212)
  t872 = extract<31:24>(v10212)
  t873 = extract<23:16>(v10212)
  t874 = extract<15:8>(v10212)
  t875 = extract<63:56>(v11041)
  t876 = extract<55:48>(v11041)
  t877 = extract<47:40>(v11041)
  t878 = extract<39:32>(v11041)
  t879 = extract<31:24>(v11041)
  t880 = extract<23:16>(v11041)
  t881 = extract<15:8>(v11041)
  t882 = extract<63:56>(v11121)
  t883 = extract<55:48>(v11121)
  t884 = extract<47:40>(v11121)
  t885 = extract<39:32>(v11121)
  t886 = extract<31:24>(v11121)
  t887 = extract<23:16>(v11121)
  t888 = extract<15:8>(v11121)
  t889 = extract<63:56>(v11201)
  t890 = extract<55:48>(v11201)
  t891 = extract<47:40>(v11201)
  t892 = extract<39:32>(v11201)
  t893 = extract<31:24>(v11201)
  t894 = extract<23:16>(v11201)
  t895 = extract<15:8>(v11201)
  t896 = (extract<31:0>(v11284) & 0x1)
  t897 = extract<63:56>(v11345)
  t898 = extract<55:48>(v11345)
  t899 = extract<47:40>(v11345)
  t900 = extract<39:32>(v11345)
  t901 = extract<31:24>(v11345)
  t902 = extract<23:16>(v11345)
  t903 = extract<15:8>(v11345)
  t904 = extract<63:56>(v11456)
  t905 = extract<55:48>(v11456)
  t906 = extract<47:40>(v11456)
  t907 = extract<39:32>(v11456)
  t908 = extract<31:24>(v11456)
  t909 = extract<23:16>(v11456)
  t910 = extract<15:8>(v11456)
  t911 = extract<63:56>(v11700)
  t912 = extract<55:48>(v11700)
  t913 = extract<47:40>(v11700)
  t914 = extract<39:32>(v11700)
  t915 = extract<31:24>(v11700)
  t916 = extract<23:16>(v11700)
  t917 = extract<15:8>(v11700)
  t918 = extract<63:56>(v11395)
  t919 = extract<55:48>(v11395)
  t920 = extract<47:40>(v11395)
  t921 = extract<39:32>(v11395)
  t922 = extract<31:24>(v11326)
  t923 = extract<23:16>(v11326)
  t924 = extract<15:8>(v11326)
  t925 = extract<63:56>(v11801)
  t926 = extract<55:48>(v11801)
  t927 = extract<47:40>(v11801)
  t928 = extract<39:32>(v11801)
  t929 = extract<31:24>(v11801)
  t930 = extract<23:16>(v11801)
  t931 = extract<15:8>(v11801)
  t932 = extract<63:56>(v12037)
  t933 = extract<55:48>(v12037)
  t934 = extract<47:40>(v12037)
  t935 = extract<39:32>(v12037)
  t936 = extract<31:24>(v12037)
  t937 = extract<23:16>(v12037)
  t938 = extract<15:8>(v12037)
  t939 = extract<15:0>(v9266)
  t940 = zext<?>(v12056)
  t941 = extract<63:56>(v12262)
  t942 = extract<55:48>(v12262)
  t943 = extract<47:40>(v12262)
  t944 = extract<39:32>(v12262)
  t945 = extract<31:24>(v12262)
  t946 = extract<23:16>(v12262)
  t947 = extract<15:8>(v12262)
  t948 = extract<63:56>(v12351)
  t949 = extract<55:48>(v12351)
  t950 = extract<47:40>(v12351)
  t951 = extract<39:32>(v12351)
  t952 = extract<31:0>(v12442)
  t953 = (v12452 & 0x7fffff)
  t954 = extract<31:0>(v12493)
  t955 = -(v12476)
  t956 = (v12518 + extract<31:0>(v12544))
  t957 = (v12563 & 0x7fffff)
  t958 = (v12563 - v12521)
  t959 = (v12582 - extract<31:0>(v12561))
  t960 = (0x7fffff & v12591)
  t961 = extract<31:0>(v12624)
  t962 = -(v12574)
  t963 = (extract<31:0>(v12493) + extract<31:0>(v12544))
  t964 = (v12667 & 0x7fffff)
  t965 = (extract<31:0>(v12690) & extract<31:0>(v12544))
  t966 = (v12692 | extract<31:0>(v12665))
  t967 = (v12600 - v12574)
  t968 = (v12521 + extract<31:0>(v12561))
  t969 = -(v12725)
  t970 = (v12734 & 0x7fffff)
  t971 = (extract<31:0>(v12757) & extract<31:0>(v12561))
  t972 = (v12759 | extract<31:0>(v12723))
  t973 = (v12767 + v12642)
  t974 = (v12784 + v12700)
  t975 = (v12793 - v12775)
  t976 = extract<63:56>(v12827)
  t977 = extract<55:48>(v12827)
  t978 = extract<47:40>(v12827)
  t979 = extract<39:32>(v12827)
  t980 = extract<31:24>(v12827)
  t981 = extract<23:16>(v12827)
  t982 = extract<15:8>(v12827)
  t983 = (((v12881 == 0) ? 0x1 : 0x0) & 0xba)
  t984 = zext<?>(v12899)
  t985 = extract<31:0>(v12910)
  t986 = extract<63:56>(v12939)
  t987 = extract<55:48>(v12939)
  t988 = extract<47:40>(v12939)
  t989 = extract<39:32>(v12939)
  t990 = extract<31:24>(v12939)
  t991 = extract<23:16>(v12939)
  t992 = extract<15:8>(v12939)
  t993 = (v12964 & 0x3ffffff)
  t994 = (v12924 & 0x3ffffff)
  t995 = extract<31:0>(v12990)
  t996 = (v12997 & 0x3ffffff)
  t997 = -(v12975)
  t998 = (v13017 & 0x3ffffff)
  t999 = -(extract<31:0>(v13060))
  t1000 = (0x3ffffff & v13105)
  t1001 = extract<31:0>(v13138)
  t1002 = (v13114 - v13089)
  t1003 = extract<63:56>(v13238)
  t1004 = extract<55:48>(v13238)
  t1005 = extract<47:40>(v13238)
  t1006 = extract<39:32>(v13238)
  t1007 = extract<31:24>(v13238)
  t1008 = extract<23:16>(v13238)
  t1009 = extract<15:8>(v13238)
  t1010 = extract<63:56>(v13251)
  t1011 = extract<55:48>(v13251)
  t1012 = extract<47:40>(v13251)
  t1013 = extract<39:32>(v13251)
  t1014 = extract<31:24>(v13251)
  t1015 = extract<23:16>(v13251)
  t1016 = extract<15:8>(v13251)
  t1017 = extract<63:56>(v13264)
  t1018 = extract<55:48>(v13264)
  t1019 = extract<47:40>(v13264)
  t1020 = extract<39:32>(v13264)
  t1021 = extract<31:24>(v13264)
  t1022 = extract<23:16>(v13264)
  t1023 = extract<15:8>(v13264)
  t1024 = extract<63:56>(v13277)
  t1025 = extract<55:48>(v13277)
  t1026 = extract<47:40>(v13277)
  t1027 = extract<39:32>(v13277)
  t1028 = extract<31:24>(v13277)
  t1029 = extract<23:16>(v13277)
  t1030 = extract<15:8>(v13277)
  t1031 = extract<63:56>(v12430)
  t1032 = extract<55:48>(v12430)
  t1033 = extract<47:40>(v12430)
  t1034 = extract<39:32>(v12430)
  t1035 = extract<31:24>(v12430)
  t1036 = extract<23:16>(v12430)
  t1037 = extract<15:8>(v12430)
  t1038 = (v13020 + extract<31:0>(v13060))
  t1039 = -(v13305)
  t1040 = (v13314 & 0x3ffffff)
  t1041 = (extract<31:0>(v13337) & extract<31:0>(v13060))
  t1042 = (v13339 | extract<31:0>(v13290))
  t1043 = (v13347 + v13156)
  t1044 = extract<31:0>(v13164)
  t1045 = (v13364 - v13355)
  t1046 = extract<63:56>(v13477)
  t1047 = extract<55:48>(v13477)
  t1048 = extract<47:40>(v13477)
  t1049 = extract<39:32>(v13477)
  t1050 = extract<31:24>(v13477)
  t1051 = extract<23:16>(v13477)
  t1052 = extract<15:8>(v13477)
  t1053 = extract<63:56>(v13612)
  t1054 = extract<55:48>(v13612)
  t1055 = extract<47:40>(v13612)
  t1056 = extract<39:32>(v13612)
  t1057 = extract<31:24>(v13612)
  t1058 = extract<23:16>(v13612)
  t1059 = extract<15:8>(v13612)
  t1060 = extract<63:56>(v13658)
  t1061 = extract<55:48>(v13658)
  t1062 = extract<47:40>(v13658)
  t1063 = extract<39:32>(v13658)
  t1064 = extract<31:24>(v13658)
  t1065 = extract<23:16>(v13658)
  t1066 = extract<15:8>(v13658)
  t1067 = extract<63:56>(v13815)
  t1068 = extract<55:48>(v13815)
  t1069 = extract<47:40>(v13815)
  t1070 = extract<39:32>(v13815)
  t1071 = extract<31:24>(v13815)
  t1072 = extract<23:16>(v13815)
  t1073 = extract<15:8>(v13815)
  t1074 = extract<63:56>(v14043)
  t1075 = extract<55:48>(v14043)
  t1076 = extract<47:40>(v14043)
  t1077 = extract<39:32>(v14043)
  t1078 = extract<31:24>(v14043)
  t1079 = extract<23:16>(v14043)
  t1080 = extract<15:8>(v14043)
  t1081 = extract<63:56>(v14154)
  t1082 = extract<55:48>(v14154)
  t1083 = extract<47:40>(v14154)
  t1084 = extract<39:32>(v14154)
  t1085 = extract<31:24>(v14154)
  t1086 = extract<23:16>(v14154)
  t1087 = extract<15:8>(v14154)
  t1088 = extract<63:56>(v14231)
  t1089 = extract<55:48>(v14231)
  t1090 = extract<47:40>(v14231)
  t1091 = extract<39:32>(v14231)
  t1092 = extract<31:24>(v14231)
  t1093 = extract<23:16>(v14231)
  t1094 = extract<15:8>(v14231)
  t1095 = extract<63:56>(v14477)
  t1096 = extract<55:48>(v14477)
  t1097 = extract<47:40>(v14477)
  t1098 = extract<39:32>(v14477)
  t1099 = extract<31:24>(v14477)
  t1100 = extract<23:16>(v14477)
  t1101 = extract<15:8>(v14477)
  t1102 = extract<63:56>(v14485)
  t1103 = extract<55:48>(v14485)
  t1104 = extract<47:40>(v14485)
  t1105 = extract<39:32>(v14485)
  t1106 = extract<31:24>(v14485)
  t1107 = extract<23:16>(v14485)
  t1108 = extract<15:8>(v14485)
  t1109 = extract<63:56>(v14517)
  t1110 = extract<55:48>(v14517)
  t1111 = extract<47:40>(v14517)
  t1112 = extract<39:32>(v14517)
  t1113 = extract<31:24>(v14517)
  t1114 = extract<23:16>(v14517)
  t1115 = extract<15:8>(v14517)
  t1116 = extract<63:56>(v14515)
  t1117 = extract<55:48>(v14515)
  t1118 = extract<47:40>(v14515)
  t1119 = extract<39:32>(v14515)
  t1120 = extract<31:24>(v14515)
  t1121 = extract<23:16>(v14515)
  t1122 = extract<15:8>(v14515)
  t1123 = extract<7:0>(v14663)
  t1124 = (0x2 * extract<7:0>(v14663))
  t1125 = (0x3 * extract<7:0>(v14663))
  t1126 = (0x4 * extract<7:0>(v14663))
  t1127 = (0x5 * extract<7:0>(v14663))
  t1128 = (0x6 * extract<7:0>(v14663))
  t1129 = (0x7 * extract<7:0>(v14663))
  t1130 = (0x8 * extract<7:0>(v14663))
  t1131 = (0x9 * extract<7:0>(v14663))
  t1132 = (0xa * extract<7:0>(v14663))
  t1133 = (0xb * extract<7:0>(v14663))
  t1134 = (0xc * extract<7:0>(v14663))
  t1135 = (0xd * extract<7:0>(v14663))
  t1136 = (0xe * extract<7:0>(v14663))
  t1137 = (0xf * extract<7:0>(v14663))
  t1138 = (0x10 * extract<7:0>(v14663))
  t1139 = (0x11 * extract<7:0>(v14663))
  t1140 = (0x12 * extract<7:0>(v14663))
  t1141 = (0x13 * extract<7:0>(v14663))
  t1142 = (0x14 * extract<7:0>(v14663))
  t1143 = (0x15 * extract<7:0>(v14663))
  t1144 = (0x16 * extract<7:0>(v14663))
  t1145 = (0x17 * extract<7:0>(v14663))
  t1146 = (0x18 * extract<7:0>(v14663))
  t1147 = (0x19 * extract<7:0>(v14663))
  t1148 = (0x1a * extract<7:0>(v14663))
  t1149 = (0x1b * extract<7:0>(v14663))
  t1150 = (0x1c * extract<7:0>(v14663))
  t1151 = (0x1d * extract<7:0>(v14663))
  t1152 = (0x1e * extract<7:0>(v14663))
  t1153 = (0x1f * extract<7:0>(v14663))
  t1154 = (0x20 * extract<7:0>(v14663))
  t1155 = (0x21 * extract<7:0>(v14663))
  t1156 = (0x22 * extract<7:0>(v14663))
  t1157 = (0x23 * extract<7:0>(v14663))
  t1158 = (0x24 * extract<7:0>(v14663))
  t1159 = (0x25 * extract<7:0>(v14663))
  t1160 = (0x26 * extract<7:0>(v14663))
  t1161 = (0x27 * extract<7:0>(v14663))
  t1162 = (0x28 * extract<7:0>(v14663))
  t1163 = (0x29 * extract<7:0>(v14663))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420f2306: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14131ac93: mov rbp, rsp
    rbp = v2770;

    // 0x14131ac9d: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14131aca5: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x14131acad: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14131acd0: sub rdx, rsi
    rdx = t1;

    // 0x14131acda: lea rdi, [rdx + r9]
    rdi = t2;

    // 0x14131acde: sub rdi, rax
    rdi = t3;

    // 0x14131aceb: mov r11, r10
    r11 = v2792;

    // 0x14131acee: xor r11, r8
    r11 = v2840;

    // 0x14131acf5: mov rcx, r11
    rcx = v2851;

    // 0x14131acfc: mov rbx, r11
    rbx = v2851;

    // 0x14131ad09: mov r13, rbx
    r13 = v2880;

    // 0x14131ad16: mov rbx, r10
    rbx = v2792;

    // 0x14131ad19: xor rbx, r11
    rbx = v2889;

    // 0x14131ad20: mov rcx, rbx
    rcx = v2900;

    // 0x14131ad27: mov r14, rbx
    r14 = v2900;

    // 0x14131ad62: mov rbx, r10
    rbx = v2792;

    // 0x14131ad65: xor rbx, r11
    rbx = v2980;

    // 0x14131ad6c: mov rcx, rbx
    rcx = v2991;

    // 0x14131ad73: mov r14, rbx
    r14 = v2991;

    // 0x14131ada8: or rcx, r8
    rcx = v2960;

    // 0x14131adb8: mov r11, r10
    r11 = v2792;

    // 0x14131adbb: xor r11, r8
    r11 = v3094;

    // 0x14131adc2: mov rcx, r11
    rcx = v3105;

    // 0x14131adc9: mov r14, r11
    r14 = v3105;

    // 0x14131adff: imul rdi, rcx
    rdi = v2832;

    // 0x14131ae03: mov r11, rcx
    r11 = v3186;

    // 0x14131ae54: add rdx, rcx
    rdx = t4;

    // 0x14131ae57: sub rdx, rax
    rdx = t5;

    // 0x14131ae5a: add rax, rsi
    rax = t6;

    // 0x14131ae5d: sub rdx, rdi
    rdx = t7;

    // 0x14131ae60: add rax, rdi
    rax = t8;

    // 0x14131ae63: mov rsi, r8
    rsi = v3265;

    // 0x14131ae66: or rsi, r14
    rsi = v3216;

    // 0x14131ae6d: imul rdx, rsi
    rdx = v3304;

    // 0x14131ae71: add rax, rdx
    rax = t9;

    // 0x14131ae85: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14131aea1: imul rdi, r11
    rdi = v3392;

    // 0x14131aeb4: imul rdx, rsi
    rdx = v3414;

    // 0x14131aed9: imul rdi, r11
    rdi = v3469;

    // 0x14131aedd: mov rbx, r11
    rbx = v3197;

    // 0x14131aee9: mov r11, r8
    r11 = v3372;

    // 0x14131aeef: imul rdx, rsi
    rdx = v3485;

    // 0x14131af18: imul r8, rbx
    r8 = v3553;

    // 0x14131af29: imul rdi, rsi
    rdi = v3586;

    // 0x14131afad: imul rsi, rbx
    rsi = v3703;

    // 0x14131afb4: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3235;

    // 0x14131afb8: imul rax, rbx
    rax = v3742;

    // 0x14131afe0: imul rsi, r14
    rsi = v3768;

    // 0x14131b001: add rdi, rdx
    rdi = v3831;

    // 0x14131b008: mov rsi, r10
    rsi = v2792;

    // 0x14131b019: mov rax, rsi
    rax = v3864;

    // 0x14131b01f: mov rcx, rax
    rcx = v3875;

    // 0x14131b05e: mov r9, r8
    r9 = v3647;

    // 0x14131b065: add rax, rcx
    rax = v3880;

    // 0x14131b077: add rsi, rsi
    rsi = v3992;

    // 0x14131b084: lea rcx, [rax + rdi]
    rcx = v4007;

    // 0x14131b088: mov r8, rcx
    r8 = v4009;

    // 0x14131b08b: sub rcx, rsi
    rcx = v4009;

    // 0x14131b091: mov rsi, rax
    rsi = v3974;

    // 0x14131b0e9: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x14131b0ed: mov rax, qword ptr [r14 + 0xc0]
    rax = v2390;

    // 0x14131b118: imul rcx, rbx
    rcx = v4192;

    // 0x14131b11c: mov r11, rbx
    r11 = v3750;

    // 0x14131b133: add rdi, rsi
    rdi = v4121;

    // 0x14131b14b: mov rsi, rax
    rsi = v4272;

    // 0x14131b14e: mov r9, rax
    r9 = v4272;

    // 0x14131b158: mov rcx, rsi
    rcx = v4287;

    // 0x14131b15f: mov r10, rsi
    r10 = v4287;

    // 0x14131b173: mov r8, rax
    r8 = v4272;

    // 0x14131b17d: mov rcx, r8
    rcx = v4327;

    // 0x14131b184: mov rax, r8
    rax = v4327;

    // 0x14131b1a6: mov rdi, r9
    rdi = v4278;

    // 0x14131b1b0: mov rcx, rdi
    rcx = v4389;

    // 0x14131b1b7: mov rdx, rdi
    rdx = v4389;

    // 0x14131b1d5: mov rdi, r9
    rdi = v4278;

    // 0x14131b1e3: mov rcx, rdi
    rcx = v4458;

    // 0x14131b1ea: mov r8, rdi
    r8 = v4458;

    // 0x14131b241: mov rdi, r9
    rdi = v4278;

    // 0x14131b24b: mov rcx, rdi
    rcx = v4578;

    // 0x14131b252: mov r8, rdi
    r8 = v4578;

    // 0x14131b275: mov rax, qword ptr [r14]
    rax = v2710;

    // 0x14131b27f: mov rax, qword ptr [r14 + 8]
    rax = v2048;

    // 0x14131b28a: mov rax, qword ptr [r14 + 0x30]
    rax = v2050;

    // 0x14131b292: mov rdi, qword ptr [r14 + 0x88]
    rdi = v2058;

    // 0x14131b299: mov rax, qword ptr [r14 + 0xe8]
    rax = v2051;

    // 0x14131b2a7: mov rax, qword ptr [r14 + 0x120]
    rax = v2057;

    // 0x14131b2c3: mov rax, qword ptr [r14 + 0x170]
    rax = v2049;

    // 0x14131b2db: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3344;

    // 0x14131b2e6: mov r10, rcx
    r10 = v4741;

    // 0x14131b2f3: mov r9, rax
    r9 = v4739;

    // 0x14131b2f6: xor r9, r8
    r9 = v4745;

    // 0x14131b2fd: mov rcx, r9
    rcx = v4756;

    // 0x14131b304: mov rsi, r9
    rsi = v4756;

    // 0x14131b337: mov r9, rax
    r9 = v4739;

    // 0x14131b33a: xor r9, r8
    r9 = v4827;

    // 0x14131b341: mov rcx, r9
    rcx = v4838;

    // 0x14131b348: mov rdx, r9
    rdx = v4838;

    // 0x14131b366: mov r9, rax
    r9 = v4739;

    // 0x14131b369: xor r9, r8
    r9 = v4885;

    // 0x14131b370: mov rcx, r9
    rcx = v4896;

    // 0x14131b377: mov rbx, r9
    rbx = v4896;

    // 0x14131b38e: mov r15, rcx
    r15 = v4927;

    // 0x14131b3c9: xor rax, r8
    rax = v4998;

    // 0x14131b3d0: mov rcx, rax
    rcx = v5007;

    // 0x14131b3d7: mov r9, rax
    r9 = v5007;

    // 0x14131b410: mov rsi, rax
    rsi = v5092;

    // 0x14131b417: mov r10, qword ptr [rbp - 0x18]
    r10 = v3475;

    // 0x14131b42c: mov r11, qword ptr [rbp - 0x70]
    r11 = v2792;

    // 0x14131b430: mov rdx, r11
    rdx = v5134;

    // 0x14131b433: xor rdx, rax
    rdx = v5132;

    // 0x14131b43a: mov rcx, rdx
    rcx = v5145;

    // 0x14131b441: mov r8, rdx
    r8 = v5145;

    // 0x14131b46b: sub rax, r12
    rax = v5203;

    // 0x14131b46e: imul rax, rsi
    rax = v5216;

    // 0x14131b479: lea rbx, [r12 + rax]
    rbx = v5224;

    // 0x14131b47d: mov rax, r8
    rax = v5185;

    // 0x14131b48d: mov r8, rdi
    r8 = v4681;

    // 0x14131b490: xor r8, rsi
    r8 = t10;

    // 0x14131b493: imul r8, rsi
    r8 = t11;

    // 0x14131b497: mov rcx, r8
    rcx = v5262;

    // 0x14131b49a: shr rcx, 0x3c
    rcx = t12;

    // 0x14131b49e: mov rdx, r8
    rdx = v5262;

    // 0x14131b4a1: shr rdx, 0x20
    rdx = t13;

    // 0x14131b4a5: shr rdx, cl
    rdx = t14;

    // 0x14131b4b5: mov r14, rcx
    r14 = v5293;

    // 0x14131b4b8: xor rdx, r8
    rdx = t15;

    // 0x14131b4bb: imul rdx, rsi
    rdx = t16;

    // 0x14131b4c9: mov r8, rdi
    r8 = v4681;

    // 0x14131b4cc: xor r8, rsi
    r8 = t17;

    // 0x14131b4cf: imul r8, rsi
    r8 = t18;

    // 0x14131b4d3: mov rcx, r8
    rcx = v5325;

    // 0x14131b4d6: shr rcx, 0x3c
    rcx = t19;

    // 0x14131b4da: mov rax, r8
    rax = v5325;

    // 0x14131b4dd: shr rax, 0x20
    rax = t20;

    // 0x14131b4e1: shr rax, cl
    rax = t21;

    // 0x14131b4e4: xor rax, r8
    rax = t22;

    // 0x14131b4e7: imul rax, rsi
    rax = t23;

    // 0x14131b4eb: xor rdx, rax
    rdx = t24;

    // 0x14131b4f8: mov r8, rdi
    r8 = v4681;

    // 0x14131b4fb: xor r8, rsi
    r8 = t25;

    // 0x14131b4fe: imul r8, rsi
    r8 = t26;

    // 0x14131b502: mov rcx, r8
    rcx = v5383;

    // 0x14131b505: shr rcx, 0x3c
    rcx = t27;

    // 0x14131b509: mov r9, r8
    r9 = v5383;

    // 0x14131b50c: shr r9, 0x20
    r9 = t28;

    // 0x14131b510: shr r9, cl
    r9 = t29;

    // 0x14131b51d: xor rcx, rdx
    rcx = t30;

    // 0x14131b520: xor r9, r8
    r9 = t31;

    // 0x14131b523: imul r9, rsi
    r9 = t32;

    // 0x14131b527: xor r9, rax
    r9 = t33;

    // 0x14131b534: xor rdx, r9
    rdx = t34;

    // 0x14131b537: or rdx, rcx
    rdx = t35;

    // 0x14131b544: mov r8, rdi
    r8 = v4681;

    // 0x14131b547: xor r8, rsi
    r8 = t36;

    // 0x14131b54a: imul r8, rsi
    r8 = t37;

    // 0x14131b54e: mov rcx, r8
    rcx = v5466;

    // 0x14131b551: shr rcx, 0x3c
    rcx = t38;

    // 0x14131b555: mov r9, r8
    r9 = v5466;

    // 0x14131b558: shr r9, 0x20
    r9 = t39;

    // 0x14131b55c: shr r9, cl
    r9 = t40;

    // 0x14131b55f: xor r9, r8
    r9 = t41;

    // 0x14131b562: imul r9, rsi
    r9 = t42;

    // 0x14131b566: xor r9, rax
    r9 = t43;

    // 0x14131b573: xor rcx, r9
    rcx = t44;

    // 0x14131b576: imul r14, r10
    r14 = v5301;

    // 0x14131b581: mov r9, qword ptr [rbp - 8]
    r9 = v3216;

    // 0x14131b588: mov r15, qword ptr [rbp - 0x60]
    r15 = v2796;

    // 0x14131b58f: mov r8, rbx
    r8 = v5239;

    // 0x14131b5a2: mov r10, r8
    r10 = v5552;

    // 0x14131b5ad: imul rbx, rsi
    rbx = v5562;

    // 0x14131b5b3: or rcx, rdx
    rcx = t45;

    // 0x14131b5c0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3515;

    // 0x14131b5c4: mov r14, qword ptr [rcx + rdx]
    r14 = v4739;

    // 0x14131b5d2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3611;

    // 0x14131b5de: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3946;

    // 0x14131b5e5: mov r11, qword ptr [rdx + rcx]
    r11 = v5134;

    // 0x14131b5e9: sete sil
    rsi = t46;

    // 0x14131b5ed: mov r8, rsi
    r8 = v5630;

    // 0x14131b5fa: xor rdi, rdx
    rdi = t47;

    // 0x14131b5fd: imul rdi, rdx
    rdi = t48;

    // 0x14131b601: mov rcx, rdi
    rcx = v5643;

    // 0x14131b604: shr rcx, 0x3c
    rcx = t49;

    // 0x14131b608: mov rsi, rdi
    rsi = v5643;

    // 0x14131b60b: shr rsi, 0x20
    rsi = t50;

    // 0x14131b60f: shr rsi, cl
    rsi = t51;

    // 0x14131b612: and r8d, r9d
    r8 = t52;

    // 0x14131b619: xor rsi, rdi
    rsi = t53;

    // 0x14131b61c: imul rsi, rdx
    rsi = t54;

    // 0x14131b620: xor rsi, rax
    rsi = t55;

    // 0x14131b623: sub rsi, r10
    rsi = t56;

    // 0x14131b62d: sub rsi, rbx
    rsi = t57;

    // 0x14131b63a: add r9, rsi
    r9 = t58;

    // 0x14131b647: mov rdi, r11
    rdi = v5628;

    // 0x14131b64a: xor rdi, rdx
    rdi = v5746;

    // 0x14131b651: mov rcx, rdi
    rcx = v5757;

    // 0x14131b658: mov rax, rdi
    rax = v5757;

    // 0x14131b662: imul r9, r8
    r9 = t59;

    // 0x14131b666: lea rcx, [rbx + r9]
    rcx = t60;

    // 0x14131b66e: add rcx, r10
    rcx = t61;

    // 0x14131b67b: sub rsi, rcx
    rsi = t62;

    // 0x14131b68f: mov r10, r11
    r10 = v5628;

    // 0x14131b692: xor r10, rdx
    r10 = v5832;

    // 0x14131b699: mov rcx, r10
    rcx = v5843;

    // 0x14131b6a0: mov rdi, r10
    rdi = v5843;

    // 0x14131b6cb: mov r8, r11
    r8 = v5628;

    // 0x14131b6ce: xor r8, rdi
    r8 = v5899;

    // 0x14131b6d5: mov rcx, r8
    rcx = v5910;

    // 0x14131b6dc: mov r10, r8
    r10 = v5910;

    // 0x14131b700: mov r12, qword ptr [rbp - 0x40]
    r12 = v3647;

    // 0x14131b723: mov r8, r11
    r8 = v5628;

    // 0x14131b726: xor r8, rdi
    r8 = v6003;

    // 0x14131b72d: mov rcx, r8
    rcx = v6014;

    // 0x14131b734: mov r10, r8
    r10 = v6014;

    // 0x14131b748: mov r13, qword ptr [rbp - 0x20]
    r13 = v3843;

    // 0x14131b74c: mov r15, qword ptr [rbp - 0x48]
    r15 = v4253;

    // 0x14131b77c: mov r10, rdi
    r10 = v6101;

    // 0x14131b78d: mov r8, r11
    r8 = v5628;

    // 0x14131b790: xor r8, rdx
    r8 = v6121;

    // 0x14131b797: mov rcx, r8
    rcx = v6132;

    // 0x14131b79e: mov rdi, r8
    rdi = v6132;

    // 0x14131b7b6: mov rax, rdi
    rax = v6172;

    // 0x14131b7c3: sub rax, r9
    rax = t63;

    // 0x14131b7c6: sub rax, rsi
    rax = v6208;

    // 0x14131b7d3: add rcx, rax
    rcx = t64;

    // 0x14131b7d6: mov rax, qword ptr [rbp - 0xa8]
    rax = v4958;

    // 0x14131b7dd: add rax, qword ptr [rbp - 0x90]
    rax = v4642;

    // 0x14131b7f2: add rax, qword ptr [rbp - 8]
    rax = t65;

    // 0x14131b7f6: add rax, rsi
    rax = v6260;

    // 0x14131b7f9: mov rdx, rax
    rdx = v6268;

    // 0x14131b806: add rax, rdx
    rax = t66;

    // 0x14131b80d: add rax, rcx
    rax = v6280;

    // 0x14131b814: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4278;

    // 0x14131b81b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5092;

    // 0x14131b81f: imul r14, rdi
    r14 = v6313;

    // 0x14131b82d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v4655;

    // 0x14131b834: imul rax, r9
    rax = t67;

    // 0x14131b83b: sub rax, r14
    rax = v6331;

    // 0x14131b83e: imul rax, qword ptr [rbp - 0x18]
    rax = v6343;

    // 0x14131b843: add rax, r14
    rax = v6351;

    // 0x14131b853: add rcx, rcx
    rcx = v6365;

    // 0x14131b860: add rsi, r11
    rsi = v6380;

    // 0x14131b863: mov r8, rsi
    r8 = v6382;

    // 0x14131b866: sub rsi, rcx
    rsi = v6382;

    // 0x14131b869: mov r15, qword ptr [rbp - 0x38]
    r15 = v5673;

    // 0x14131b86d: mov r12, r15
    r12 = v6400;

    // 0x14131b870: mov r13, qword ptr [rbp - 0x30]
    r13 = v5572;

    // 0x14131b874: or r12, r13
    r12 = t68;

    // 0x14131b877: mov rcx, r9
    rcx = v6329;

    // 0x14131b87a: sub rcx, rax
    rcx = t69;

    // 0x14131b87d: mov rdx, rcx
    rdx = v6415;

    // 0x14131b880: imul rdx, r12
    rdx = t70;

    // 0x14131b88e: mov r10, r11
    r10 = v5628;

    // 0x14131b897: mov rbx, r11
    rbx = v5628;

    // 0x14131b89e: mov r14, r11
    r14 = v5628;

    // 0x14131b8c5: sub rsi, rax
    rsi = t71;

    // 0x14131b8c8: add rsi, rbx
    rsi = t72;

    // 0x14131b8cb: sub rsi, rdx
    rsi = t73;

    // 0x14131b8ce: sub rcx, rdx
    rcx = t74;

    // 0x14131b8d1: add rdx, rax
    rdx = t75;

    // 0x14131b8d4: mov rax, qword ptr [rbp - 0x28]
    rax = v5977;

    // 0x14131b8dc: sub rcx, rsi
    rcx = v6550;

    // 0x14131b8df: add rdx, rsi
    rdx = v6558;

    // 0x14131b8e2: mov r8, qword ptr [rbp - 0x20]
    r8 = v6101;

    // 0x14131b8ea: add rdx, rcx
    rdx = v6580;

    // 0x14131b8f1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4668;

    // 0x14131b8f5: sub r11, rsi
    r11 = t76;

    // 0x14131b8f8: imul r11, rdi
    r11 = v6615;

    // 0x14131b906: imul r9, rsi
    r9 = t77;

    // 0x14131b90a: mov rdi, rsi
    rdi = v6613;

    // 0x14131b90d: sub r9, r11
    r9 = t78;

    // 0x14131b910: mov r14, qword ptr [rbp - 0x18]
    r14 = v5114;

    // 0x14131b914: imul r9, r14
    r9 = v6635;

    // 0x14131b918: add r9, r11
    r9 = t79;

    // 0x14131b91b: add rdi, r9
    rdi = t80;

    // 0x14131b91e: mov rcx, rax
    rcx = v6566;

    // 0x14131b921: mov rdx, rax
    rdx = v6566;

    // 0x14131b924: or rcx, r13
    rcx = v6404;

    // 0x14131b927: or rcx, r15
    rcx = t81;

    // 0x14131b92a: mov rsi, r8
    rsi = v6588;

    // 0x14131b92d: or rsi, rcx
    rsi = v6676;

    // 0x14131b934: neg r9
    r9 = t82;

    // 0x14131b937: imul r9, rsi
    r9 = t83;

    // 0x14131b93b: add r9, rdi
    r9 = t84;

    // 0x14131b93e: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2967;

    // 0x14131b945: or rsi, qword ptr [rbp - 0x118]
    rsi = v3065;

    // 0x14131b94c: mov rax, qword ptr [rbp - 0x68]
    rax = v3169;

    // 0x14131b950: or rax, rsi
    rax = v6725;

    // 0x14131b953: mov r11, qword ptr [rbp - 0x110]
    r11 = v3265;

    // 0x14131b95a: or r11, rcx
    r11 = v6676;

    // 0x14131b95d: or rax, r11
    rax = v6743;

    // 0x14131b960: mov rdi, r8
    rdi = v6588;

    // 0x14131b963: or rax, r8
    rax = v6750;

    // 0x14131b974: imul rsi, rax
    rsi = t85;

    // 0x14131b982: add r10, rsi
    r10 = t86;

    // 0x14131b985: imul r10, qword ptr [rbp - 0x78]
    r10 = t87;

    // 0x14131b994: mov r15, qword ptr [rbp - 0x60]
    r15 = v2796;

    // 0x14131b99b: mov rax, qword ptr [rbp - 0xe0]
    rax = v4683;

    // 0x14131b9a2: sub rax, rsi
    rax = t88;

    // 0x14131b9af: add r8, rax
    r8 = t89;

    // 0x14131b9b4: mov rax, qword ptr [rbp - 0xc8]
    rax = v5056;

    // 0x14131b9c5: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4985;

    // 0x14131b9ce: mov rax, r14
    rax = v6643;

    // 0x14131b9d1: or r11, r14
    r11 = t90;

    // 0x14131b9d4: or r11, rcx
    r11 = v6857;

    // 0x14131b9d7: or r11, rdi
    r11 = v6864;

    // 0x14131b9da: mov r13, rdi
    r13 = v6757;

    // 0x14131b9dd: imul r11, r8
    r11 = t91;

    // 0x14131b9e1: mov r8, r11
    r8 = v6880;

    // 0x14131b9f1: add r11, r8
    r11 = t92;

    // 0x14131b9f4: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4121;

    // 0x14131b9fb: mov rsi, rdi
    rsi = v6904;

    // 0x14131ba22: add r8, rdi
    r8 = v6904;

    // 0x14131ba28: or r12, rax
    r12 = t93;

    // 0x14131ba2b: or r12, qword ptr [rbp - 0x10]
    r12 = t94;

    // 0x14131ba2f: mov rax, qword ptr [rbp - 0x70]
    rax = v2792;

    // 0x14131ba33: lea rbx, [r14 + rax]
    rbx = v6932;

    // 0x14131ba37: imul rbx, r12
    rbx = t95;

    // 0x14131ba4b: sub rcx, rbx
    rcx = t96;

    // 0x14131ba58: add r15, rcx
    r15 = t97;

    // 0x14131ba69: add rsi, r14
    rsi = v6932;

    // 0x14131ba6c: add r8, rbx
    r8 = t98;

    // 0x14131ba6f: sub rsi, rbx
    rsi = t99;

    // 0x14131ba76: add r8, r15
    r8 = v7011;

    // 0x14131ba79: sub rsi, r15
    rsi = v7019;

    // 0x14131ba80: add rsi, r8
    rsi = v7031;

    // 0x14131ba8d: mov r14, rax
    r14 = v6954;

    // 0x14131ba90: xor r14, r8
    r14 = v7059;

    // 0x14131ba97: mov rcx, r14
    rcx = v7070;

    // 0x14131ba9e: mov rbx, r14
    rbx = v7070;

    // 0x14131bab5: xor rax, r14
    rax = v7106;

    // 0x14131babc: mov rcx, rax
    rcx = v7115;

    // 0x14131bac3: mov r15, rax
    r15 = v7115;

    // 0x14131bafb: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4696;

    // 0x14131bb02: mov r15d, edi
    r15 = t100;

    // 0x14131bb05: and r15d, r14d
    r15 = t101;

    // 0x14131bb08: lea r8d, [rcx + rdi]
    r8 = t102;

    // 0x14131bb0c: and r8d, r14d
    r8 = t103;

    // 0x14131bb0f: mov rax, rdi
    rax = v7187;

    // 0x14131bb12: shr rax, 0x1d
    rax = t104;

    // 0x14131bb16: mov r13d, eax
    r13 = t105;

    // 0x14131bb19: and r13d, r14d
    r13 = t106;

    // 0x14131bb1c: mov r12, rcx
    r12 = v7177;

    // 0x14131bb28: seta bl
    rbx = t107;

    // 0x14131bb2b: add r12d, ebx
    r12 = t108;

    // 0x14131bb2e: add eax, r12d
    rax = t109;

    // 0x14131bb31: and r14d, eax
    r14 = t110;

    // 0x14131bb34: shl rax, 0x1d
    rax = t111;

    // 0x14131bb38: or r8, rax
    r8 = t112;

    // 0x14131bb3b: mov rax, rdi
    rax = v7187;

    // 0x14131bb3e: shr rax, 0x3a
    rax = t113;

    // 0x14131bb46: add cl, al
    rcx = t114;

    // 0x14131bb4b: mov r14, qword ptr [rbp - 0x80]
    r14 = v2673;

    // 0x14131bb4f: mov r15, qword ptr [rbp - 8]
    r15 = v6292;

    // 0x14131bb56: mov rax, qword ptr [rbp - 0x40]
    rax = v6594;

    // 0x14131bb6d: seta al
    rax = t115;

    // 0x14131bb7e: sete dl
    rdx = t116;

    // 0x14131bb81: and bl, dl
    rbx = t117;

    // 0x14131bb83: or bl, al
    rbx = t118;

    // 0x14131bb85: add bl, cl
    rbx = t119;

    // 0x14131bb91: and rax, r8
    rax = t120;

    // 0x14131bb94: movzx ecx, bl
    rcx = t121;

    // 0x14131bb97: shl rcx, 0x3a
    rcx = t122;

    // 0x14131bb9b: or rax, rcx
    rax = t123;

    // 0x14131bba8: imul rcx, rax
    rcx = t124;

    // 0x14131bbb6: imul rdx, rax
    rdx = t125;

    // 0x14131bbba: add rdx, rdi
    rdx = t126;

    // 0x14131bbbd: imul rdx, qword ptr [rbp - 0x68]
    rdx = t127;

    // 0x14131bbc2: add rdx, rcx
    rdx = t128;

    // 0x14131bbd6: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4709;

    // 0x14131bbe1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6101;

    // 0x14131bbe9: add rax, rcx
    rax = v7506;

    // 0x14131bbfd: mov r9, qword ptr [rbp - 0x60]
    r9 = v2796;

    // 0x14131bc0e: mov r8, qword ptr [rbp - 0x128]
    r8 = v3501;

    // 0x14131bc36: mov r11, qword ptr [rbp - 0x88]
    r11 = v4798;

    // 0x14131bc41: add rcx, rax
    rcx = v7541;

    // 0x14131bc57: mov r12, qword ptr [rbp - 0x10]
    r12 = v5092;

    // 0x14131bc5b: imul rdx, r12
    rdx = v7607;

    // 0x14131bc69: mov r10, qword ptr [rbp - 0x100]
    r10 = v4722;

    // 0x14131bc70: imul rsi, r10
    rsi = t129;

    // 0x14131bc81: add rsi, rax
    rsi = t130;

    // 0x14131bc84: sub rsi, rdx
    rsi = t131;

    // 0x14131bc87: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5114;

    // 0x14131bc8b: imul rsi, rdi
    rsi = v7655;

    // 0x14131bc8f: lea r8, [rax + r10]
    r8 = t132;

    // 0x14131bc93: sub r8, rdx
    r8 = t133;

    // 0x14131bc96: sub r8, rsi
    r8 = t134;

    // 0x14131bc99: imul r8, qword ptr [rbp - 0x50]
    r8 = t135;

    // 0x14131bca8: imul r9, r10
    r9 = t136;

    // 0x14131bcac: add r9, rax
    r9 = t137;

    // 0x14131bcaf: sub r9, rdx
    r9 = t138;

    // 0x14131bcb5: sub r9, rsi
    r9 = t139;

    // 0x14131bcb8: add rcx, rsi
    rcx = t140;

    // 0x14131bcbb: sub r9, r8
    r9 = t141;

    // 0x14131bcbe: add rcx, r8
    rcx = t142;

    // 0x14131bccb: add rax, rcx
    rax = t143;

    // 0x14131bcd2: add rax, r9
    rax = v7755;

    // 0x14131bcdc: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4523;

    // 0x14131bce3: mov r8, qword ptr [rbp - 0x90]
    r8 = v4642;

    // 0x14131bcfb: imul rcx, rdi
    rcx = v7794;

    // 0x14131bcff: mov r10, rdi
    r10 = v7663;

    // 0x14131bd12: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6172;

    // 0x14131bd19: mov r9, qword ptr [rbp - 0x30]
    r9 = v5572;

    // 0x14131bd1d: imul rdx, r9
    rdx = v7818;

    // 0x14131bd48: add rax, rsi
    rax = v7878;

    // 0x14131bdb2: add rcx, rdx
    rcx = v7976;

    // 0x14131bdb5: imul rcx, r12
    rcx = v7978;

    // 0x14131bdc9: imul rsi, r10
    rsi = v8000;

    // 0x14131bddd: imul r8, r9
    r8 = v8022;

    // 0x14131bde4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5673;

    // 0x14131bde8: imul rdi, rdx
    rdi = t144;

    // 0x14131bdec: sub rdx, rdi
    rdx = t145;

    // 0x14131bdef: mov r10, rdi
    r10 = v8044;

    // 0x14131bdfc: add rdi, rdx
    rdi = t146;

    // 0x14131be04: sub rdx, rdi
    rdx = v8048;

    // 0x14131be11: add r9, rdx
    r9 = t147;

    // 0x14131be18: add rax, qword ptr [rbp - 0x130]
    rax = v4160;

    // 0x14131be28: add rax, r10
    rax = t148;

    // 0x14131be2b: add rax, rdi
    rax = v8126;

    // 0x14131be2e: add rax, r9
    rax = v8134;

    // 0x14131be3b: add rcx, rax
    rcx = t149;

    // 0x14131be3e: add rcx, r15
    rcx = t150;

    // 0x14131be41: mov r12, r14
    r12 = v7329;

    // 0x14131be4b: pop rbp
    rbp = v2057;

    // 0x14241831a: mov rbp, rsp
    rbp = v8183;

    // 0x142418324: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142418330: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7051;

    // 0x142418338: mov rdi, qword ptr [r12 + 0x198]
    rdi = v7890;

    // 0x142418390: imul rcx, r13
    rcx = v8295;

    // 0x1424183e4: mov r9, r8
    r9 = v8218;

    // 0x1424183e7: xor r9, rax
    r9 = t151;

    // 0x1424183ea: imul r9, rax
    r9 = t152;

    // 0x1424183ee: mov rcx, r9
    rcx = v8413;

    // 0x1424183f1: shr rcx, 0x3c
    rcx = t153;

    // 0x1424183f5: mov rdx, r9
    rdx = v8413;

    // 0x1424183f8: shr rdx, 0x20
    rdx = t154;

    // 0x1424183fc: shr rdx, cl
    rdx = t155;

    // 0x142418409: mov r14, r8
    r14 = v8218;

    // 0x14241840c: xor r14, rbx
    r14 = t156;

    // 0x14241840f: imul r14, rbx
    r14 = t157;

    // 0x142418413: mov rcx, r14
    rcx = v8453;

    // 0x142418416: shr rcx, 0x3c
    rcx = t158;

    // 0x14241841a: mov r15, r14
    r15 = v8453;

    // 0x14241841d: shr r15, 0x20
    r15 = t159;

    // 0x142418421: shr r15, cl
    r15 = t160;

    // 0x142418424: xor rdx, r9
    rdx = t161;

    // 0x142418427: imul rdx, rax
    rdx = t162;

    // 0x14241842b: xor r15, r14
    r15 = t163;

    // 0x14241842e: imul r15, rbx
    r15 = t164;

    // 0x142418432: xor r15, rdx
    r15 = t165;

    // 0x14241843f: xor rax, r15
    rax = t166;

    // 0x142418453: mov rbx, r8
    rbx = v8218;

    // 0x142418456: xor rbx, r9
    rbx = t167;

    // 0x142418459: imul rbx, r9
    rbx = t168;

    // 0x14241845d: mov rcx, rbx
    rcx = v8542;

    // 0x142418460: shr rcx, 0x3c
    rcx = t169;

    // 0x142418464: mov r14, rbx
    r14 = v8542;

    // 0x142418467: shr r14, 0x20
    r14 = t170;

    // 0x14241846b: shr r14, cl
    r14 = t171;

    // 0x14241846e: xor r14, rbx
    r14 = t172;

    // 0x142418471: imul r14, r9
    r14 = t173;

    // 0x142418475: xor r14, rdx
    r14 = t174;

    // 0x142418486: xor r9, r14
    r9 = t175;

    // 0x142418493: mov r14, r8
    r14 = v8218;

    // 0x142418496: xor r14, rbx
    r14 = t176;

    // 0x142418499: imul r14, rbx
    r14 = t177;

    // 0x14241849d: mov rcx, r14
    rcx = v8620;

    // 0x1424184a0: shr rcx, 0x3c
    rcx = t178;

    // 0x1424184a4: mov r15, r14
    r15 = v8620;

    // 0x1424184a7: shr r15, 0x20
    r15 = t179;

    // 0x1424184ab: shr r15, cl
    r15 = t180;

    // 0x1424184ae: or r9, rax
    r9 = t181;

    // 0x1424184b1: xor r15, r14
    r15 = t182;

    // 0x1424184b4: imul r15, rbx
    r15 = t183;

    // 0x1424184b8: xor r15, rdx
    r15 = t184;

    // 0x1424184c5: xor rcx, r15
    rcx = t185;

    // 0x1424184d0: or rcx, r9
    rcx = t186;

    // 0x1424184d3: sete r8b
    r8 = t187;

    // 0x1424184d7: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1424184ed: mov r12, rdx
    r12 = v8708;

    // 0x1424184f0: xor r12, r9
    r12 = t188;

    // 0x1424184f3: imul r12, r9
    r12 = t189;

    // 0x1424184f7: mov rcx, r12
    rcx = v8732;

    // 0x1424184fa: shr rcx, 0x3c
    rcx = t190;

    // 0x1424184fe: mov r14, r12
    r14 = v8732;

    // 0x142418501: shr r14, 0x20
    r14 = t191;

    // 0x142418505: shr r14, cl
    r14 = t192;

    // 0x142418512: mov rax, rdx
    rax = v8708;

    // 0x142418515: xor rax, rsi
    rax = t193;

    // 0x142418518: imul rax, rsi
    rax = t194;

    // 0x14241851c: mov rcx, rax
    rcx = v8772;

    // 0x14241851f: shr rcx, 0x3c
    rcx = t195;

    // 0x142418523: mov r15, rax
    r15 = v8772;

    // 0x142418526: shr r15, 0x20
    r15 = t196;

    // 0x14241852a: shr r15, cl
    r15 = t197;

    // 0x14241852d: xor r14, r12
    r14 = t198;

    // 0x142418530: imul r14, r9
    r14 = t199;

    // 0x142418534: xor r15, rax
    r15 = t200;

    // 0x142418537: imul r15, rsi
    r15 = t201;

    // 0x14241853b: xor r14, r15
    r14 = t202;

    // 0x14241853e: mov rsi, r15
    rsi = v8819;

    // 0x14241854b: xor r9, r14
    r9 = t203;

    // 0x14241855c: mov r14, rdx
    r14 = v8708;

    // 0x14241855f: xor r14, rax
    r14 = t204;

    // 0x142418562: imul r14, rax
    r14 = t205;

    // 0x142418566: mov rcx, r14
    rcx = v8863;

    // 0x142418569: shr rcx, 0x3c
    rcx = t206;

    // 0x14241856d: mov r15, r14
    r15 = v8863;

    // 0x142418570: shr r15, 0x20
    r15 = t207;

    // 0x142418574: shr r15, cl
    r15 = t208;

    // 0x142418577: xor r15, r14
    r15 = t209;

    // 0x14241857a: imul r15, rax
    r15 = t210;

    // 0x14241857e: xor r15, rsi
    r15 = t211;

    // 0x14241858f: xor r14, r15
    r14 = t212;

    // 0x14241859c: xor rdx, rax
    rdx = t213;

    // 0x14241859f: imul rdx, rax
    rdx = t214;

    // 0x1424185a3: mov rcx, rdx
    rcx = v8939;

    // 0x1424185a6: shr rcx, 0x3c
    rcx = t215;

    // 0x1424185aa: mov r12, rdx
    r12 = v8939;

    // 0x1424185ad: shr r12, 0x20
    r12 = t216;

    // 0x1424185b1: shr r12, cl
    r12 = t217;

    // 0x1424185b4: or r14, r9
    r14 = t218;

    // 0x1424185b7: xor r12, rdx
    r12 = t219;

    // 0x1424185ba: imul r12, rax
    r12 = t220;

    // 0x1424185be: xor r12, rsi
    r12 = t221;

    // 0x1424185cb: xor rax, r12
    rax = t222;

    // 0x1424185d6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8340;

    // 0x1424185df: or rax, r14
    rax = t223;

    // 0x1424185e7: sete dl
    rdx = t224;

    // 0x1424185f7: or rax, r10
    rax = v8370;

    // 0x1424185fc: mov r9, rsi
    r9 = v9020;

    // 0x142418603: or r8, rdx
    r8 = v9069;

    // 0x142418610: or rax, rcx
    rax = v9062;

    // 0x142418613: or rax, r8
    rax = v9109;

    // 0x142418620: imul rcx, rax
    rcx = v9123;

    // 0x142418631: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8168;

    // 0x142418638: imul rax, qword ptr [rcx + 0x48]
    rax = v6793;

    // 0x142418644: mov rax, qword ptr [rcx]
    rax = v7331;

    // 0x14241864e: mov rax, qword ptr [rcx + 8]
    rax = v7344;

    // 0x142418656: mov rax, qword ptr [rcx + 0x30]
    rax = v6715;

    // 0x14241865e: mov rax, qword ptr [rcx + 0x88]
    rax = v2058;

    // 0x142418669: mov r12, qword ptr [rcx + 0xc0]
    r12 = v2390;

    // 0x142418670: mov rax, qword ptr [rcx + 0xe8]
    rax = v6896;

    // 0x14241867e: mov rax, qword ptr [rcx + 0xf8]
    rax = v2053;

    // 0x14241868c: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x142418693: mov rax, qword ptr [rcx + 0x120]
    rax = v7485;

    // 0x1424186a1: mov rax, qword ptr [rcx + 0x128]
    rax = v7518;

    // 0x1424186af: mov rax, qword ptr [rcx + 0x150]
    rax = v2403;

    // 0x1424186b6: mov rsi, qword ptr [rcx + 0x158]
    rsi = v2059;

    // 0x1424186c1: mov rcx, qword ptr [rcx + 0x170]
    rcx = v7767;

    // 0x1424186f1: mov r11, rsi
    r11 = v9305;

    // 0x1424186f4: sub r11, rdx
    r11 = t225;

    // 0x1424186f7: mov r8, r11
    r8 = v9309;

    // 0x1424186fa: sub r8, rcx
    r8 = t226;

    // 0x142418707: add rbx, r8
    rbx = t227;

    // 0x14241870a: imul rbx, r13
    rbx = v9329;

    // 0x14241870e: add rcx, rdx
    rcx = t228;

    // 0x142418711: add rcx, rbx
    rcx = t229;

    // 0x142418714: mov r8, rsi
    r8 = v9305;

    // 0x142418717: sub r8, r14
    r8 = v9357;

    // 0x14241871a: imul r8, r13
    r8 = v9359;

    // 0x14241873a: mov r8, r14
    r8 = v9294;

    // 0x142418747: mov r15, r14
    r15 = v9294;

    // 0x142418759: or r15, rbx
    r15 = v9399;

    // 0x14241875c: mov r8, rsi
    r8 = v9305;

    // 0x142418762: imul r8, r13
    r8 = v9447;

    // 0x142418773: lea rbx, [rax + rcx]
    rbx = t230;

    // 0x142418777: sub rbx, r15
    rbx = t231;

    // 0x14241877d: sub rbx, r8
    rbx = t232;

    // 0x14241878a: add r8, rbx
    r8 = t233;

    // 0x142418791: mov r9, qword ptr [r8 + r15]
    r9 = v9371;

    // 0x1424187a6: mov rbx, r11
    rbx = v9309;

    // 0x1424187a9: sub rbx, r8
    rbx = t234;

    // 0x1424187b6: add r15, rbx
    r15 = t235;

    // 0x1424187b9: imul r15, r13
    r15 = v9542;

    // 0x1424187bd: add r8, rdx
    r8 = t236;

    // 0x1424187c0: add r8, r15
    r8 = t237;

    // 0x1424187de: sub rsi, rax
    rsi = t238;

    // 0x1424187e1: mov rbx, rsi
    rbx = v9592;

    // 0x1424187e4: sub rbx, r8
    rbx = t239;

    // 0x1424187f1: add r15, rbx
    r15 = t240;

    // 0x1424187f4: imul r15, r13
    r15 = v9612;

    // 0x1424187f8: add r8, rax
    r8 = t241;

    // 0x1424187fb: add r8, r15
    r8 = t242;

    // 0x142418820: mov rbx, r11
    rbx = v9309;

    // 0x142418823: sub rbx, r8
    rbx = t243;

    // 0x142418830: add r15, rbx
    r15 = t244;

    // 0x142418833: imul r15, r13
    r15 = v9676;

    // 0x142418837: add r8, rdx
    r8 = t245;

    // 0x14241883a: add r8, r15
    r8 = t246;

    // 0x142418872: mov r10, r12
    r10 = v9208;

    // 0x14241887c: mov r15, r12
    r15 = v9208;

    // 0x14241887f: sub r15, rax
    r15 = t247;

    // 0x142418882: sub r15, r8
    r15 = t248;

    // 0x142418885: add rbx, r15
    rbx = t249;

    // 0x142418888: imul rbx, r13
    rbx = v9772;

    // 0x14241888c: add r8, rbx
    r8 = t250;

    // 0x14241888f: sub rsi, r8
    rsi = t251;

    // 0x14241889c: add r12, rsi
    r12 = t252;

    // 0x1424188ac: add rsi, r15
    rsi = t253;

    // 0x1424188af: sub rsi, rbx
    rsi = t254;

    // 0x1424188b2: mov r9, qword ptr [rbp - 0x10]
    r9 = v8389;

    // 0x1424188ba: sub rsi, r12
    rsi = v9827;

    // 0x1424188c7: add rbx, rsi
    rbx = t255;

    // 0x1424188ca: add r8, rax
    r8 = t256;

    // 0x1424188cd: add r8, r12
    r8 = v9859;

    // 0x1424188d0: mov r12, qword ptr [rbp - 0x18]
    r12 = v8340;

    // 0x1424188d8: add r8, rbx
    r8 = v9867;

    // 0x1424188fa: mov rsi, r11
    rsi = v9309;

    // 0x1424188fd: sub rsi, rax
    rsi = t257;

    // 0x14241890a: add r8, rsi
    r8 = t258;

    // 0x14241890d: imul r8, r13
    r8 = v9925;

    // 0x142418918: add rax, rdx
    rax = t259;

    // 0x14241891b: add rax, r8
    rax = t260;

    // 0x142418939: sub r11, rax
    r11 = t261;

    // 0x142418946: add rsi, r11
    rsi = t262;

    // 0x142418949: imul rsi, r13
    rsi = v9996;

    // 0x14241894d: add rax, rdx
    rax = t263;

    // 0x142418950: add rax, rsi
    rax = t264;

    // 0x14241895d: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9266;

    // 0x14241897f: mov r8, r10
    r8 = v9741;

    // 0x142418982: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8205;

    // 0x14241899c: imul r11, r13
    r11 = v10081;

    // 0x1424189a4: mov r10, qword ptr [rbp - 0x38]
    r10 = v8266;

    // 0x1424189a8: mov rbx, r10
    rbx = v10095;

    // 0x1424189d5: sub rbx, r15
    rbx = v10142;

    // 0x1424189e8: mov r11, rdx
    r11 = v10053;

    // 0x1424189eb: add rax, r15
    rax = v10172;

    // 0x1424189f2: add rax, rsi
    rax = v10182;

    // 0x1424189ff: mov r8, qword ptr [rbp - 0xb0]
    r8 = v9279;

    // 0x142418a06: imul r8, rsi
    r8 = t265;

    // 0x142418a14: add r8, qword ptr [rsi + rax]
    r8 = v10206;

    // 0x142418a49: imul rdx, r13
    rdx = v10259;

    // 0x142418a67: sub rcx, rax
    rcx = v10301;

    // 0x142418a7a: add rdx, rax
    rdx = v10327;

    // 0x142418a81: add rdx, rsi
    rdx = v10335;

    // 0x142418a95: mov r9, rdi
    r9 = v8220;

    // 0x142418ab8: imul rsi, r13
    rsi = v10396;

    // 0x142418abc: mov r15, r13
    r15 = v8262;

    // 0x142418afa: mov rdx, rcx
    rdx = v10467;

    // 0x142418b07: mov rsi, r14
    rsi = v9294;

    // 0x142418b0a: xor rsi, rax
    rsi = v10477;

    // 0x142418b11: mov rcx, rsi
    rcx = v10488;

    // 0x142418b18: mov r10, rsi
    r10 = v10488;

    // 0x142418b22: add rdx, r8
    rdx = v10475;

    // 0x142418b33: mov rbx, r10
    rbx = v10543;

    // 0x142418b40: mov r8, r14
    r8 = v9294;

    // 0x142418b43: xor r8, rsi
    r8 = v10549;

    // 0x142418b4a: mov rcx, r8
    rcx = v10560;

    // 0x142418b51: mov rax, r8
    rax = v10560;

    // 0x142418b68: mov r10, r14
    r10 = v9294;

    // 0x142418b6b: xor r10, r8
    r10 = v10596;

    // 0x142418b72: mov rcx, r10
    rcx = v10607;

    // 0x142418b79: mov r11, r10
    r11 = v10607;

    // 0x142418bcb: mov r10, r14
    r10 = v9294;

    // 0x142418bce: xor r10, rsi
    r10 = v10715;

    // 0x142418bd5: mov rcx, r10
    rcx = v10726;

    // 0x142418bdc: mov r11, r10
    r11 = v10726;

    // 0x142418c1d: xor r14, r8
    r14 = v10818;

    // 0x142418c24: mov rcx, r14
    rcx = v10827;

    // 0x142418c2b: mov r10, r14
    r10 = v10827;

    // 0x142418c62: mov r14, rax
    r14 = v10908;

    // 0x142418c73: mov r12, qword ptr [rbp - 0x30]
    r12 = v9195;

    // 0x142418c77: mov r10, r12
    r10 = v10930;

    // 0x142418c7a: xor r10, r8
    r10 = t266;

    // 0x142418c7d: imul r10, r8
    r10 = t267;

    // 0x142418c81: mov rcx, r10
    rcx = v10941;

    // 0x142418c84: shr rcx, 0x3c
    rcx = t268;

    // 0x142418c88: mov rsi, r10
    rsi = v10941;

    // 0x142418c8b: shr rsi, 0x20
    rsi = t269;

    // 0x142418c8f: shr rsi, cl
    rsi = t270;

    // 0x142418c9c: mov rbx, r12
    rbx = v10930;

    // 0x142418c9f: xor rbx, r11
    rbx = t271;

    // 0x142418ca2: imul rbx, r11
    rbx = t272;

    // 0x142418ca6: mov rcx, rbx
    rcx = v10981;

    // 0x142418ca9: shr rcx, 0x3c
    rcx = t273;

    // 0x142418cad: mov rax, rbx
    rax = v10981;

    // 0x142418cb0: shr rax, 0x20
    rax = t274;

    // 0x142418cb4: shr rax, cl
    rax = t275;

    // 0x142418cb7: xor rsi, r10
    rsi = t276;

    // 0x142418cba: imul rsi, r8
    rsi = t277;

    // 0x142418cbe: xor rax, rbx
    rax = t278;

    // 0x142418cc1: imul rax, r11
    rax = t279;

    // 0x142418cc5: xor rsi, rax
    rsi = t280;

    // 0x142418cd2: xor rcx, rsi
    rcx = t281;

    // 0x142418cd5: mov rdx, rcx
    rdx = v11041;

    // 0x142418ce9: mov r8, r12
    r8 = v10930;

    // 0x142418cec: xor r8, rsi
    r8 = t282;

    // 0x142418cef: imul r8, rsi
    r8 = t283;

    // 0x142418cf3: mov rcx, r8
    rcx = v11072;

    // 0x142418cf6: shr rcx, 0x3c
    rcx = t284;

    // 0x142418cfa: mov r10, r8
    r10 = v11072;

    // 0x142418cfd: shr r10, 0x20
    r10 = t285;

    // 0x142418d01: shr r10, cl
    r10 = t286;

    // 0x142418d04: xor r10, r8
    r10 = t287;

    // 0x142418d07: imul r10, rsi
    r10 = t288;

    // 0x142418d0b: xor r10, rax
    r10 = t289;

    // 0x142418d18: xor rcx, r10
    rcx = t290;

    // 0x142418d1b: mov rdi, rcx
    rdi = v11121;

    // 0x142418d2f: mov r8, r12
    r8 = v10930;

    // 0x142418d32: xor r8, rsi
    r8 = t291;

    // 0x142418d35: imul r8, rsi
    r8 = t292;

    // 0x142418d39: mov rcx, r8
    rcx = v11152;

    // 0x142418d3c: shr rcx, 0x3c
    rcx = t293;

    // 0x142418d40: mov r11, r8
    r11 = v11152;

    // 0x142418d43: shr r11, 0x20
    r11 = t294;

    // 0x142418d47: shr r11, cl
    r11 = t295;

    // 0x142418d4a: xor r11, r8
    r11 = t296;

    // 0x142418d4d: imul r11, rsi
    r11 = t297;

    // 0x142418d51: xor r11, rax
    r11 = t298;

    // 0x142418d5e: xor rcx, r11
    rcx = t299;

    // 0x142418d61: mov r8, rcx
    r8 = v11201;

    // 0x142418d7f: sub rsi, r13
    rsi = v11234;

    // 0x142418d82: imul rsi, rcx
    rsi = v11236;

    // 0x142418d86: mov r14, rcx
    r14 = v11227;

    // 0x142418d8d: mov rcx, rdi
    rcx = v11128;

    // 0x142418d90: or rcx, rdx
    rcx = t300;

    // 0x142418d95: or rcx, r8
    rcx = t301;

    // 0x142418d98: sete dl
    rdx = t302;

    // 0x142418da5: mov r11, r12
    r11 = v10930;

    // 0x142418da8: xor r11, r8
    r11 = t303;

    // 0x142418dab: imul r11, r8
    r11 = t304;

    // 0x142418daf: mov rcx, r11
    rcx = v11297;

    // 0x142418db2: shr rcx, 0x3c
    rcx = t305;

    // 0x142418db6: mov rdi, r11
    rdi = v11297;

    // 0x142418db9: shr rdi, 0x20
    rdi = t306;

    // 0x142418dbd: shr rdi, cl
    rdi = t307;

    // 0x142418dc0: and edx, r15d
    rdx = t308;

    // 0x142418dc3: xor rdi, r11
    rdi = t309;

    // 0x142418dc6: imul rdi, r8
    rdi = t310;

    // 0x142418dca: xor rdi, rax
    rdi = t311;

    // 0x142418dd4: add rsi, r13
    rsi = v11244;

    // 0x142418dd7: mov rcx, rdi
    rcx = v11345;

    // 0x142418dda: sub rcx, rsi
    rcx = t312;

    // 0x142418de7: add rax, rcx
    rax = t313;

    // 0x142418dea: imul rax, rdx
    rax = t314;

    // 0x142418dee: mov r12, rdx
    r12 = v11327;

    // 0x142418df1: add rax, rsi
    rax = t315;

    // 0x142418dfe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8218;

    // 0x142418e05: xor rdi, rsi
    rdi = t316;

    // 0x142418e08: imul rdi, rsi
    rdi = t317;

    // 0x142418e0c: mov rcx, rdi
    rcx = v11416;

    // 0x142418e0f: shr rcx, 0x3c
    rcx = t318;

    // 0x142418e13: mov rdx, rdi
    rdx = v11416;

    // 0x142418e16: shr rdx, 0x20
    rdx = t319;

    // 0x142418e1a: shr rdx, cl
    rdx = t320;

    // 0x142418e1d: xor rdx, rdi
    rdx = t321;

    // 0x142418e20: imul rdx, rsi
    rdx = t322;

    // 0x142418e24: xor rdx, qword ptr [rbp - 0x40]
    rdx = t323;

    // 0x142418e2f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8389;

    // 0x142418e47: sub rsi, rax
    rsi = t324;

    // 0x142418e4e: mov rcx, rdx
    rcx = v11456;

    // 0x142418e51: sub rcx, rax
    rcx = t325;

    // 0x142418e54: sub rcx, rsi
    rcx = v11512;

    // 0x142418e61: add rdi, rcx
    rdi = t326;

    // 0x142418e6e: mov r11, qword ptr [rbp - 0x48]
    r11 = v8708;

    // 0x142418e72: xor r11, r8
    r11 = t327;

    // 0x142418e75: imul r11, r8
    r11 = t328;

    // 0x142418e79: mov rcx, r11
    rcx = v11549;

    // 0x142418e7c: shr rcx, 0x3c
    rcx = t329;

    // 0x142418e80: mov rbx, r11
    rbx = v11549;

    // 0x142418e83: shr rbx, 0x20
    rbx = t330;

    // 0x142418e87: shr rbx, cl
    rbx = t331;

    // 0x142418e8a: xor rbx, r11
    rbx = t332;

    // 0x142418e8d: imul rbx, r8
    rbx = t333;

    // 0x142418e91: xor rbx, qword ptr [rbp - 0x58]
    rbx = t334;

    // 0x142418e95: mov r15, qword ptr [rbp - 0x78]
    r15 = v9002;

    // 0x142418ea1: add rcx, rax
    rcx = v11397;

    // 0x142418ea4: sub rbx, rax
    rbx = t335;

    // 0x142418ea7: sub rbx, rsi
    rbx = v11612;

    // 0x142418eaa: sub rbx, rdi
    rbx = v11620;

    // 0x142418eb7: sub rax, rcx
    rax = t336;

    // 0x142418eba: mov r10, qword ptr [rbp - 0x90]
    r10 = v9096;

    // 0x142418ec5: sub rbx, rax
    rbx = v11628;

    // 0x142418ed2: add rsi, rbx
    rsi = t337;

    // 0x142418ed5: add rcx, qword ptr [rbp - 0xc0]
    rcx = t338;

    // 0x142418edc: add rcx, rax
    rcx = v11670;

    // 0x142418ee9: add rax, rcx
    rax = t339;

    // 0x142418ef1: add rax, rsi
    rax = v11688;

    // 0x142418f02: mov r8, r9
    r8 = v10368;

    // 0x142418f08: add rdi, qword ptr [rbp - 0xe0]
    rdi = t340;

    // 0x142418f19: mov r13, qword ptr [rbp - 0x20]
    r13 = v9169;

    // 0x142418f1d: imul rsi, r13
    rsi = t341;

    // 0x142418f21: sub r13, rdi
    r13 = t342;

    // 0x142418f2e: lea rax, [r9 + r13]
    rax = t343;

    // 0x142418f40: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9891;

    // 0x142418f44: mov r11, rdx
    r11 = v11779;

    // 0x142418f4e: or r12, r14
    r12 = t344;

    // 0x142418f51: mov rcx, r9
    rcx = v11754;

    // 0x142418f54: sub rcx, rax
    rcx = v11808;

    // 0x142418f57: sub rsi, rdi
    rsi = t345;

    // 0x142418f5a: add rsi, rcx
    rsi = t346;

    // 0x142418f5d: mov r14, rcx
    r14 = v11810;

    // 0x142418f60: sub r14, rdi
    r14 = t347;

    // 0x142418f63: add r11, r14
    r11 = v11836;

    // 0x142418f66: imul r11, r12
    r11 = t348;

    // 0x142418f6e: sub rsi, r11
    rsi = t349;

    // 0x142418f76: add rax, r11
    rax = v11852;

    // 0x142418f79: sub r13, rax
    r13 = t350;

    // 0x142418f7c: sub r13, rsi
    r13 = v11887;

    // 0x142418f89: add r13, r9
    r13 = t351;

    // 0x142418f8c: add rdx, r14
    rdx = v11836;

    // 0x142418f8f: sub rdx, r11
    rdx = t352;

    // 0x142418f92: add rax, rdi
    rax = t353;

    // 0x142418f95: sub rdx, rsi
    rdx = v11935;

    // 0x142418f98: add rax, rsi
    rax = v11943;

    // 0x142418f9b: mov rcx, r13
    rcx = v11919;

    // 0x142418fa2: mov r14, r15
    r14 = v11596;

    // 0x142418fa5: sub rdx, rcx
    rdx = v11951;

    // 0x142418fa8: sub r13, rcx
    r13 = v11919;

    // 0x142418fab: add rax, rcx
    rax = v11959;

    // 0x142418fb2: mov r9, r10
    r9 = v11646;

    // 0x142418fb5: sub r13, rdx
    r13 = v11983;

    // 0x142418fb8: add rax, rdx
    rax = v11991;

    // 0x142418fc5: add rcx, rax
    rcx = t354;

    // 0x142418fc8: mov r11, qword ptr [rbp - 0x80]
    r11 = v9069;

    // 0x142418fd0: add rcx, r13
    rcx = v12023;

    // 0x142418fd7: movzx edx, word ptr [rbp - 0x50]
    rdx = t355;

    // 0x142418fdb: mov rax, rdx
    rax = v12058;

    // 0x142418fde: neg rax
    rax = t356;

    // 0x142418feb: mov rcx, qword ptr [rbp - 0x68]
    rcx = v9182;

    // 0x142418fef: imul rsi, rcx
    rsi = t357;

    // 0x142418ff3: sub rcx, rdx
    rcx = t358;

    // 0x142418ff6: mov r15, qword ptr [rbp - 0x18]
    r15 = v10908;

    // 0x142418ffa: mov r13, r15
    r13 = v12086;

    // 0x142419001: mov rdi, rax
    rdi = v12062;

    // 0x142419004: sub rdi, r13
    rdi = v12094;

    // 0x142419007: mov r10, qword ptr [rbp - 0x48]
    r10 = v8708;

    // 0x14241900b: add r10, rdi
    r10 = t359;

    // 0x14241900e: add rsi, rdi
    rsi = t360;

    // 0x142419011: imul r12, r10
    r12 = t361;

    // 0x142419015: sub rcx, r13
    rcx = v12078;

    // 0x142419018: sub rcx, r12
    rcx = t362;

    // 0x14241901b: sub rsi, r12
    rsi = t363;

    // 0x14241901e: mov rbx, qword ptr [rbp - 0x10]
    rbx = v11483;

    // 0x142419026: sub r10, r12
    r10 = t364;

    // 0x142419029: sub r10, rsi
    r10 = v12156;

    // 0x14241902c: add r13, rdx
    r13 = v12058;

    // 0x14241902f: add r13, r12
    r13 = t365;

    // 0x142419032: sub rcx, rsi
    rcx = v12134;

    // 0x142419035: add r13, rsi
    r13 = v12180;

    // 0x142419038: mov rsi, rcx
    rsi = v12188;

    // 0x14241903f: sub r10, rsi
    r10 = v12164;

    // 0x142419042: sub rcx, rsi
    rcx = v12188;

    // 0x142419045: add r13, rsi
    r13 = v12196;

    // 0x142419048: mov rdi, r9
    rdi = v12003;

    // 0x14241904b: mov rsi, r10
    rsi = v12210;

    // 0x142419052: sub rcx, rsi
    rcx = v12218;

    // 0x142419055: add r13, rsi
    r13 = v12226;

    // 0x14241905c: add r13, rcx
    r13 = v12250;

    // 0x14241906d: mov r9, qword ptr [rbp - 0x30]
    r9 = v9195;

    // 0x142419071: imul r13, r9
    r13 = t366;

    // 0x142419075: sub r13, rdx
    r13 = t367;

    // 0x14241907c: sub rax, r13
    rax = v12062;

    // 0x14241907f: add r9, rax
    r9 = t368;

    // 0x142419082: add rax, qword ptr [rbp - 0x60]
    rax = v12301;

    // 0x142419086: add r13, rdx
    r13 = v12058;

    // 0x142419089: or rbx, qword ptr [rbp - 0x38]
    rbx = v11227;

    // 0x142419091: or r14, qword ptr [rbp - 0x28]
    r14 = v11395;

    // 0x142419099: or r14, rbx
    r14 = t369;

    // 0x14241909c: imul r14, r9
    r14 = t370;

    // 0x1424190a0: sub rax, r14
    rax = t371;

    // 0x1424190a3: sub r9, r14
    r9 = t372;

    // 0x1424190a6: add r13, r14
    r13 = t373;

    // 0x1424190ad: mov rcx, r9
    rcx = v12388;

    // 0x1424190b0: sub rcx, rax
    rcx = v12408;

    // 0x1424190b3: add r13, rax
    r13 = v12396;

    // 0x1424190ba: add r13, rcx
    r13 = v12418;

    // 0x1424190bd: mov r14, qword ptr [rbp - 0x70]
    r14 = v9891;

    // 0x1424190c4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v9238;

    // 0x1424190cb: or eax, ecx
    rax = t374;

    // 0x1424190cd: lea r10d, [r14 + rcx]
    r10 = t375;

    // 0x1424190d1: mov esi, r10d
    rsi = t375;

    // 0x1424190e2: and esi, edi
    rsi = t376;

    // 0x1424190e7: mov rax, rcx
    rax = v12442;

    // 0x1424190ea: shr rax, 0x17
    rax = t377;

    // 0x1424190ee: mov rdx, r14
    rdx = v12438;

    // 0x1424190fb: lea r11d, [rdx + rax]
    r11 = t378;

    // 0x1424190ff: or edx, eax
    rdx = t379;

    // 0x142419106: seta bl
    rbx = t380;

    // 0x14241910f: seta r9b
    r9 = t381;

    // 0x142419113: add r11d, ebx
    r11 = t382;

    // 0x142419116: mov r15d, r11d
    r15 = t382;

    // 0x142419119: and r15d, edi
    r15 = t383;

    // 0x14241911c: sub r11d, edx
    r11 = t384;

    // 0x14241911f: sub r11d, r9d
    r11 = t385;

    // 0x142419122: and edi, r11d
    rdi = t386;

    // 0x142419125: shl r11, 0x17
    r11 = t387;

    // 0x142419129: or r10, r11
    r10 = v12608;

    // 0x14241912c: mov r11, rcx
    r11 = v12442;

    // 0x14241912f: shr r11, 0x2e
    r11 = t388;

    // 0x142419133: mov rsi, r14
    rsi = v12438;

    // 0x14241913d: or r12d, r11d
    r12 = t389;

    // 0x142419145: seta cl
    rcx = t390;

    // 0x142419148: add eax, ebx
    rax = t391;

    // 0x142419152: sete r8b
    r8 = t392;

    // 0x142419156: and r8d, ebx
    r8 = t393;

    // 0x142419159: or r8d, ecx
    r8 = t394;

    // 0x142419161: seta al
    rax = t395;

    // 0x142419164: add edx, r9d
    rdx = t396;

    // 0x142419167: neg edx
    rdx = t397;

    // 0x142419171: sete cl
    rcx = t398;

    // 0x142419174: and ecx, r9d
    rcx = t399;

    // 0x142419177: or ecx, eax
    rcx = t400;

    // 0x142419179: add ecx, r12d
    rcx = t401;

    // 0x14241917c: add esi, r11d
    rsi = t402;

    // 0x14241917f: add esi, r8d
    rsi = t403;

    // 0x142419182: sub esi, ecx
    rsi = t404;

    // 0x14241918e: and rax, r10
    rax = t405;

    // 0x142419191: shl rsi, 0x2e
    rsi = t406;

    // 0x142419195: or rax, rsi
    rax = t407;

    // 0x142419198: mov r8, rax
    r8 = v12827;

    // 0x14241919f: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11201;

    // 0x1424191a6: or rcx, qword ptr [rbp - 0xd0]
    rcx = t408;

    // 0x1424191ad: mov rax, qword ptr [rbp - 0x78]
    rax = v9002;

    // 0x1424191b1: or rax, qword ptr [rbp - 0x10]
    rax = v11483;

    // 0x1424191b5: mov dl, byte ptr [rbp - 1]
    rdx = t409;

    // 0x1424191b8: mov rsi, qword ptr [rbp - 0x130]
    rsi = v9042;

    // 0x1424191c2: or rcx, qword ptr [rbp - 0xd8]
    rcx = t410;

    // 0x1424191c9: setne cl
    rcx = t411;

    // 0x1424191cc: or cl, dl
    rcx = t411;

    // 0x1424191ce: and cl, sil
    rcx = t412;

    // 0x1424191d1: movzx r12d, cl
    r12 = t413;

    // 0x1424191d5: or r12, rax
    r12 = v12901;

    // 0x1424191d8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9266;

    // 0x1424191dc: mov eax, edx
    rax = t414;

    // 0x1424191de: mov r15, r14
    r15 = v12438;

    // 0x1424191e1: or eax, r15d
    rax = t414;

    // 0x1424191e4: lea r10d, [r14 + rdx]
    r10 = t415;

    // 0x1424191e8: mov esi, r10d
    rsi = t415;

    // 0x1424191ee: mov rax, qword ptr [rbp - 0x88]
    rax = v9210;

    // 0x1424191f5: sub rax, r8
    rax = t416;

    // 0x1424191ff: imul r12, rax
    r12 = t417;

    // 0x142419208: mov ebx, edx
    rbx = t418;

    // 0x14241920a: and ebx, ecx
    rbx = t419;

    // 0x14241920c: and esi, ecx
    rsi = t420;

    // 0x142419211: shr rdx, 0x1a
    rdx = t421;

    // 0x142419215: mov r11d, edx
    r11 = t422;

    // 0x142419218: and r11d, ecx
    r11 = t423;

    // 0x14241921b: mov rdi, r14
    rdi = v12438;

    // 0x142419222: lea r8d, [rdi + rdx]
    r8 = t424;

    // 0x142419226: or edx, edi
    rdx = t425;

    // 0x142419236: seta bl
    rbx = t426;

    // 0x142419243: mov rax, qword ptr [rbp - 0xf0]
    rax = v10347;

    // 0x14241924a: mov r14, qword ptr [rbp - 0xe8]
    r14 = v10517;

    // 0x142419255: add r8d, r9d
    r8 = t424;

    // 0x142419258: mov esi, r8d
    rsi = t424;

    // 0x14241925b: and esi, ecx
    rsi = t427;

    // 0x142419260: sub r8d, ebx
    r8 = t428;

    // 0x142419263: and ecx, r8d
    rcx = t429;

    // 0x142419266: shl r8, 0x1a
    r8 = t430;

    // 0x14241926a: or r10, r8
    r10 = v13122;

    // 0x14241926d: mov rax, qword ptr [rbp - 0x50]
    rax = v9266;

    // 0x142419271: shr rax, 0x34
    rax = t431;

    // 0x142419275: mov r8, r15
    r8 = v12915;

    // 0x14241927f: or r14d, eax
    r14 = t432;

    // 0x142419282: mov r15, rax
    r15 = v13138;

    // 0x1424192a7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v8168;

    // 0x1424192ae: mov rsi, qword ptr [rbp - 0x40]
    rsi = v11700;

    // 0x1424192b5: mov rsi, qword ptr [rbp - 0x58]
    rsi = v12037;

    // 0x1424192bd: mov rsi, qword ptr [rbp - 0x68]
    rsi = v12262;

    // 0x1424192c5: mov rsi, qword ptr [rbp - 0x140]
    rsi = v9141;

    // 0x1424192d0: seta al
    rax = t433;

    // 0x1424192da: mov r13, rcx
    r13 = v13236;

    // 0x1424192dd: add edx, ebx
    rdx = t434;

    // 0x1424192df: neg edx
    rdx = t435;

    // 0x1424192e9: sete cl
    rcx = t436;

    // 0x1424192ec: and ecx, ebx
    rcx = t437;

    // 0x1424192ee: or ecx, eax
    rcx = t438;

    // 0x1424192f0: add ecx, r14d
    rcx = t439;

    // 0x1424192f3: add r8d, r15d
    r8 = t440;

    // 0x1424192f6: add r8d, r11d
    r8 = t440;

    // 0x1424192f9: sub r8d, ecx
    r8 = t441;

    // 0x142419306: and rax, r10
    rax = t442;

    // 0x142419309: shl r8, 0x34
    r8 = t443;

    // 0x14241930d: or rax, r8
    rax = t444;

    // 0x142419310: mov rcx, qword ptr [rbp - 0x60]
    rcx = v12827;

    // 0x142419314: sub rax, rcx
    rax = t445;

    // 0x142419317: add rcx, r12
    rcx = t446;

    // 0x14241931a: sub rax, r12
    rax = t447;

    // 0x14241931d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v12939;

    // 0x142419324: sub rdx, r12
    rdx = t448;

    // 0x142419327: mov r14, qword ptr [rbp - 0x90]
    r14 = v9096;

    // 0x142419332: add rcx, rax
    rcx = v13423;

    // 0x142419335: sub rdx, rax
    rdx = v13441;

    // 0x142419338: mov r12, qword ptr [rbp - 0x80]
    r12 = v9069;

    // 0x142419340: add rdx, rcx
    rdx = v13455;

    // 0x142419354: mov r8, qword ptr [rbp - 0xb8]
    r8 = v8218;

    // 0x14241935b: imul rdx, r8
    rdx = t449;

    // 0x14241935f: mov r9, qword ptr [rbp - 0x138]
    r9 = v9642;

    // 0x142419366: sub rdx, r9
    rdx = v13500;

    // 0x142419369: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10908;

    // 0x142419371: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11801;

    // 0x142419375: mov r11, qword ptr [rbp - 0x98]
    r11 = v9238;

    // 0x14241937c: imul rsi, r11
    rsi = t450;

    // 0x14241938a: mov rax, rsi
    rax = v13524;

    // 0x14241938d: imul rax, rcx
    rax = t451;

    // 0x142419391: mov rdi, r11
    rdi = v13522;

    // 0x142419394: imul rdi, rcx
    rdi = t452;

    // 0x14241939b: imul rcx, r11
    rcx = t453;

    // 0x14241939f: add rcx, r8
    rcx = t454;

    // 0x1424193a2: sub r8, r9
    r8 = v13498;

    // 0x1424193a5: add r9, rdx
    r9 = v13516;

    // 0x1424193a8: sub r8, rdx
    r8 = v13561;

    // 0x1424193ab: mov r10, qword ptr [rbp - 0x30]
    r10 = v12333;

    // 0x1424193af: or r10, r14
    r10 = v13585;

    // 0x1424193b2: or r10, r12
    r10 = v13587;

    // 0x1424193b5: or r10, qword ptr [rbp - 0x48]
    r10 = t455;

    // 0x1424193b9: imul r8, r10
    r8 = t456;

    // 0x1424193bd: add r8, r9
    r8 = v13608;

    // 0x1424193c7: mov r8, qword ptr [rbp - 0x148]
    r8 = v9223;

    // 0x1424193ce: mov r9, qword ptr [rbp - 0x70]
    r9 = v9891;

    // 0x1424193d2: sub r8, r9
    r8 = v13631;

    // 0x1424193d5: mov rdx, r10
    rdx = v13601;

    // 0x1424193d8: mov r15, r10
    r15 = v13601;

    // 0x1424193db: or rdx, rbx
    rdx = v13643;

    // 0x1424193de: imul rdx, r8
    rdx = t457;

    // 0x1424193e2: add rdx, r9
    rdx = v13654;

    // 0x1424193fa: imul r8, r11
    r8 = t458;

    // 0x1424193fe: add rax, r8
    rax = t459;

    // 0x14241940b: imul r8, r11
    r8 = t460;

    // 0x14241940f: imul rsi, rdx
    rsi = t461;

    // 0x14241941d: add rdx, r8
    rdx = t462;

    // 0x142419420: add rdx, rsi
    rdx = t463;

    // 0x142419423: mov r10, qword ptr [rbp - 0x10]
    r10 = v11483;

    // 0x14241942b: add rax, rdx
    rax = v13685;

    // 0x14241942e: sub rsi, rdx
    rsi = v13699;

    // 0x142419431: add rdi, rsi
    rdi = t464;

    // 0x142419434: add rcx, rsi
    rcx = t465;

    // 0x142419437: mov rdx, rdi
    rdx = v13743;

    // 0x14241943a: mov r9, qword ptr [rbp - 0x78]
    r9 = v9002;

    // 0x142419442: add rax, rdx
    rax = v13727;

    // 0x142419445: sub rcx, rdx
    rcx = v13751;

    // 0x142419448: sub rdi, rdx
    rdi = v13743;

    // 0x14241944f: add rax, rcx
    rax = v13767;

    // 0x142419452: sub rdi, rcx
    rdi = v13783;

    // 0x142419459: add rdi, rax
    rdi = v13795;

    // 0x142419463: mov rax, qword ptr [rbp - 0x108]
    rax = v10891;

    // 0x142419471: mov rdx, qword ptr [rbp - 0x118]
    rdx = v10702;

    // 0x142419478: or r15, rdx
    r15 = t466;

    // 0x14241947b: or r15, rax
    r15 = t467;

    // 0x14241947e: mov rsi, rax
    rsi = v13836;

    // 0x14241948b: imul rax, r15
    rax = t468;

    // 0x142419499: add rcx, rax
    rcx = t469;

    // 0x1424194ab: mov rax, qword ptr [rbp - 0x20]
    rax = v11801;

    // 0x1424194af: or rax, rdx
    rax = t470;

    // 0x1424194b2: or rax, rsi
    rax = t471;

    // 0x1424194b5: mov rsi, qword ptr [rbp - 0x128]
    rsi = v10212;

    // 0x1424194bc: imul rax, rsi
    rax = t472;

    // 0x1424194ca: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9279;

    // 0x1424194d1: imul rcx, rdx
    rcx = t473;

    // 0x1424194d5: sub rcx, rax
    rcx = t474;

    // 0x1424194dc: add rcx, rax
    rcx = v13910;

    // 0x1424194e9: imul rax, rdx
    rax = t475;

    // 0x1424194fa: imul rdi, rdx
    rdi = t476;

    // 0x1424194fe: add rax, rcx
    rax = t477;

    // 0x142419501: sub rdi, rcx
    rdi = t478;

    // 0x142419504: mov rdx, rsi
    rdx = v13908;

    // 0x142419507: sub rdx, rcx
    rdx = t479;

    // 0x14241950a: mov rcx, rdi
    rcx = v13969;

    // 0x142419511: add rax, rcx
    rax = v13961;

    // 0x142419514: sub rdx, rcx
    rdx = v13979;

    // 0x142419517: sub rdi, rcx
    rdi = v13969;

    // 0x14241951e: add rax, rdx
    rax = v13993;

    // 0x142419521: sub rdi, rdx
    rdi = v14009;

    // 0x142419528: mov r11, r12
    r11 = v13471;

    // 0x14241952b: add rdi, rax
    rdi = v14021;

    // 0x142419535: mov rcx, qword ptr [rbp - 0x120]
    rcx = v10651;

    // 0x14241953c: mov rdx, qword ptr [rbp - 0x100]
    rdx = v11345;

    // 0x142419543: sub rdx, rcx
    rdx = t480;

    // 0x142419550: add rax, rdx
    rax = t481;

    // 0x142419553: mov r8, qword ptr [rbp - 0x28]
    r8 = v11395;

    // 0x142419557: imul rax, r8
    rax = t482;

    // 0x14241955b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v9156;

    // 0x142419562: add rcx, rdi
    rcx = t483;

    // 0x142419565: add rcx, rax
    rcx = t484;

    // 0x142419572: sub rax, rcx
    rax = t485;

    // 0x142419579: add rax, rcx
    rax = v14100;

    // 0x142419586: sub rcx, rax
    rcx = t486;

    // 0x142419593: add rdx, rax
    rdx = t487;

    // 0x14241959a: add rdx, rcx
    rdx = v14142;

    // 0x1424195ae: add rax, rdi
    rax = t488;

    // 0x1424195b1: add rax, qword ptr [rbp - 0xf8]
    rax = t489;

    // 0x1424195c6: add rcx, rax
    rcx = v14195;

    // 0x1424195eb: add rax, rdi
    rax = t490;

    // 0x14241961b: add rcx, rdx
    rcx = v14262;

    // 0x14241961e: imul rcx, qword ptr [rbp - 0x38]
    rcx = v14264;

    // 0x142419633: imul rsi, r8
    rsi = t491;

    // 0x142419637: sub rdx, rsi
    rdx = t492;

    // 0x142419644: add rdi, rdx
    rdi = t493;

    // 0x14241964b: sub rdx, rdi
    rdx = v14298;

    // 0x142419658: add r8, rdx
    r8 = t494;

    // 0x14241965f: or r11, r14
    r11 = v13449;

    // 0x142419662: sub rdx, r8
    rdx = v14320;

    // 0x14241966f: add r9, rdx
    r9 = t495;

    // 0x142419676: add rax, qword ptr [rbp - 0xa0]
    rax = v9208;

    // 0x142419680: add rax, rsi
    rax = t496;

    // 0x142419683: add rax, rdi
    rax = v14387;

    // 0x142419686: add rax, r8
    rax = v14395;

    // 0x142419689: add rax, r9
    rax = v14403;

    // 0x142419696: add rcx, rax
    rcx = t497;

    // 0x142419699: add rcx, qword ptr [rbp - 0x40]
    rcx = t498;

    // 0x14241969d: mov r12, r13
    r12 = v13303;

    // 0x1424196a7: pop rbp
    rbp = v8178;

    // 0x14039c480: mov rsp, r12
    rsp = v14437;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13251;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13264;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13277;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12430;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13477;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13612;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13658;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13815;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13877;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14043;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14471;

    // 0x14014ff7b: mov rax, rcx
    rax = v14465;

    // 0x14014ff88: mov r10, rsi
    r10 = v14599;

    // 0x14014ff8b: imul r10, r8
    r10 = t499;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14607;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t500;

    // 0x14014ff96: mov rcx, r10
    rcx = v14607;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t501;

    // 0x14014ff9d: shr rbx, cl
    rbx = t502;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14521;

    // 0x14014ffa3: xor rbx, r10
    rbx = t503;

    // 0x14014ffa6: imul rbx, r8
    rbx = t504;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t505;

    // 0x14014ffad: shl rax, 0x30
    rax = t506;

    // 0x14014ffb1: or rax, r9
    rax = t507;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t508;

    // 0x14014ffc9: neg rcx
    rcx = t509;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t510;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t511;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t512;

    // 0x14014fff8: imul rdx, rbx
    rdx = t513;

    // 0x140150003: sub r9, rdx
    r9 = t514;

    // 0x140150006: mov rdx, rax
    rdx = v14663;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t515;
    *(uint8_t*)0x7fff001fee4e = t516;
    *(uint8_t*)0x7fff001fee4d = t517;
    *(uint8_t*)0x7fff001fee4c = t518;
    *(uint8_t*)0x7fff001fee4b = t519;
    *(uint8_t*)0x7fff001fee4a = t520;
    *(uint8_t*)0x7fff001fee49 = t521;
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
    *(uint8_t*)0x7fff001fee77 = t522;
    *(uint8_t*)0x7fff001fee76 = t523;
    *(uint8_t*)0x7fff001fee75 = t524;
    *(uint8_t*)0x7fff001fee74 = t525;
    *(uint8_t*)0x7fff001fee73 = t526;
    *(uint8_t*)0x7fff001fee72 = t527;
    *(uint8_t*)0x7fff001fee71 = t528;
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
    *(uint8_t*)0x7fff001fee97 = t529;
    *(uint8_t*)0x7fff001fee96 = t530;
    *(uint8_t*)0x7fff001fee95 = t531;
    *(uint8_t*)0x7fff001fee94 = t532;
    *(uint8_t*)0x7fff001fee93 = t533;
    *(uint8_t*)0x7fff001fee92 = t534;
    *(uint8_t*)0x7fff001fee91 = t535;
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
    *(uint8_t*)0x7fff001feecf = t536;
    *(uint8_t*)0x7fff001feece = t537;
    *(uint8_t*)0x7fff001feecd = t538;
    *(uint8_t*)0x7fff001feecc = t539;
    *(uint8_t*)0x7fff001feecb = t540;
    *(uint8_t*)0x7fff001feeca = t541;
    *(uint8_t*)0x7fff001feec9 = t542;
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
    *(uint8_t*)0x7fff001fee27 = t543;
    *(uint8_t*)0x7fff001fee26 = t544;
    *(uint8_t*)0x7fff001fee25 = t545;
    *(uint8_t*)0x7fff001fee24 = t546;
    *(uint8_t*)0x7fff001fee23 = t547;
    *(uint8_t*)0x7fff001fee22 = t548;
    *(uint8_t*)0x7fff001fee21 = t549;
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
    *(uint8_t*)0x7fff001fef2f = t550;
    *(uint8_t*)0x7fff001fef2e = t551;
    *(uint8_t*)0x7fff001fef2d = t552;
    *(uint8_t*)0x7fff001fef2c = t553;
    *(uint8_t*)0x7fff001fef2b = t554;
    *(uint8_t*)0x7fff001fef2a = t555;
    *(uint8_t*)0x7fff001fef29 = t556;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t557;
    *(uint8_t*)0x7fff001fef3e = t558;
    *(uint8_t*)0x7fff001fef3d = t559;
    *(uint8_t*)0x7fff001fef3c = t560;
    *(uint8_t*)0x7fff001fef3b = t561;
    *(uint8_t*)0x7fff001fef3a = t562;
    *(uint8_t*)0x7fff001fef39 = t563;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t564;
    *(uint8_t*)0x7fff001fef46 = t565;
    *(uint8_t*)0x7fff001fef45 = t566;
    *(uint8_t*)0x7fff001fef44 = t567;
    *(uint8_t*)0x7fff001fef43 = t568;
    *(uint8_t*)0x7fff001fef42 = t569;
    *(uint8_t*)0x7fff001fef41 = t570;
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
    *(uint8_t*)0x7fff001fef67 = t571;
    *(uint8_t*)0x7fff001fef66 = t572;
    *(uint8_t*)0x7fff001fef65 = t573;
    *(uint8_t*)0x7fff001fef64 = t574;
    *(uint8_t*)0x7fff001fef63 = t575;
    *(uint8_t*)0x7fff001fef62 = t576;
    *(uint8_t*)0x7fff001fef61 = t577;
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
    *(uint8_t*)0x7fff001fef97 = t578;
    *(uint8_t*)0x7fff001fef96 = t579;
    *(uint8_t*)0x7fff001fef95 = t580;
    *(uint8_t*)0x7fff001fef94 = t581;
    *(uint8_t*)0x7fff001fef93 = t582;
    *(uint8_t*)0x7fff001fef92 = t583;
    *(uint8_t*)0x7fff001fef91 = t584;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t585;
    *(uint8_t*)0x7fff001fef9e = t586;
    *(uint8_t*)0x7fff001fef9d = t587;
    *(uint8_t*)0x7fff001fef9c = t588;
    *(uint8_t*)0x7fff001fef9b = t589;
    *(uint8_t*)0x7fff001fef9a = t590;
    *(uint8_t*)0x7fff001fef99 = t591;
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
    *(uint8_t*)0x7fff001fefb7 = t592;
    *(uint8_t*)0x7fff001fefb6 = t593;
    *(uint8_t*)0x7fff001fefb5 = t594;
    *(uint8_t*)0x7fff001fefb4 = t595;
    *(uint8_t*)0x7fff001fefb3 = t596;
    *(uint8_t*)0x7fff001fefb2 = t597;
    *(uint8_t*)0x7fff001fefb1 = t598;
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

    // 0x140419b93: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420f2317: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420f2328: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14131ac92: push rbp
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14131acb5: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14131ad51: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v2967;

    // 0x14131ad87: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2929;

    // 0x14131ad9f: mov qword ptr [rbp - 0x118], r11
    *(uint64_t*)0x7fff001fed18 = v3065;

    // 0x14131adea: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131adf1: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3169;

    // 0x14131ae13: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1e1fc9f94742d89c;

    // 0x14131ae27: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9ae91c7eeacd1b56;

    // 0x14131ae2e: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3235;

    // 0x14131ae3f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9ae91c7eeacd1b55;

    // 0x14131ae46: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v3265;

    // 0x14131ae69: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3216;

    // 0x14131ae74: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t599;
    *(uint8_t*)0x7fff001fee26 = t600;
    *(uint8_t*)0x7fff001fee25 = t601;
    *(uint8_t*)0x7fff001fee24 = t602;
    *(uint8_t*)0x7fff001fee23 = t603;
    *(uint8_t*)0x7fff001fee22 = t604;
    *(uint8_t*)0x7fff001fee21 = t605;
    *(uint64_t*)0x7fff001fee20 = v3344;

    // 0x14131aef6: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3515;

    // 0x14131af1c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3475;

    // 0x14131af31: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v3501;

    // 0x14131af3b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3611;

    // 0x14131af4c: cmp r15, rsi
    *(bytes<0>*)<sym> = 0xdfe6cee9ede41e06;

    // 0x14131b004: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3843;

    // 0x14131b03a: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x14131b057: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v3946;

    // 0x14131b061: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3647;

    // 0x14131b0b0: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131b0b9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131b0d5: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x14131b0f4: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v4160;

    // 0x14131b0fe: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4121;

    // 0x14131b139: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4253;

    // 0x14131b1d8: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4278;

    // 0x14131b21b: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v4523;

    // 0x14131b272: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf171c1dfdee5643c;

    // 0x14131b278: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4642;

    // 0x14131b283: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t606;
    *(uint8_t*)0x7fff001fed76 = t607;
    *(uint8_t*)0x7fff001fed75 = t608;
    *(uint8_t*)0x7fff001fed74 = t609;
    *(uint8_t*)0x7fff001fed73 = t610;
    *(uint8_t*)0x7fff001fed72 = t611;
    *(uint8_t*)0x7fff001fed71 = t612;
    *(uint64_t*)0x7fff001fed70 = v4655;

    // 0x14131b28e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t613;
    *(uint8_t*)0x7fff001fede6 = t614;
    *(uint8_t*)0x7fff001fede5 = t615;
    *(uint8_t*)0x7fff001fede4 = t616;
    *(uint8_t*)0x7fff001fede3 = t617;
    *(uint8_t*)0x7fff001fede2 = t618;
    *(uint8_t*)0x7fff001fede1 = t619;
    *(uint64_t*)0x7fff001fede0 = v4668;

    // 0x14131b2a0: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t620;
    *(uint8_t*)0x7fff001fed56 = t621;
    *(uint8_t*)0x7fff001fed55 = t622;
    *(uint8_t*)0x7fff001fed54 = t623;
    *(uint8_t*)0x7fff001fed53 = t624;
    *(uint8_t*)0x7fff001fed52 = t625;
    *(uint8_t*)0x7fff001fed51 = t626;
    *(uint64_t*)0x7fff001fed50 = v4683;

    // 0x14131b2ae: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t627;
    *(uint8_t*)0x7fff001fed4e = t628;
    *(uint8_t*)0x7fff001fed4d = t629;
    *(uint8_t*)0x7fff001fed4c = t630;
    *(uint8_t*)0x7fff001fed4b = t631;
    *(uint8_t*)0x7fff001fed4a = t632;
    *(uint8_t*)0x7fff001fed49 = t633;
    *(uint64_t*)0x7fff001fed48 = v4696;

    // 0x14131b2bc: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v4709;

    // 0x14131b2ca: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t634;
    *(uint8_t*)0x7fff001fed36 = t635;
    *(uint8_t*)0x7fff001fed35 = t636;
    *(uint8_t*)0x7fff001fed34 = t637;
    *(uint8_t*)0x7fff001fed33 = t638;
    *(uint8_t*)0x7fff001fed32 = t639;
    *(uint8_t*)0x7fff001fed31 = t640;
    *(uint64_t*)0x7fff001fed30 = v4722;

    // 0x14131b318: mov qword ptr [rcx + r13], rax
    *(uint64_t*)0x7fff001fecf0 = v4739;

    // 0x14131b31f: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4798;

    // 0x14131b391: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4927;

    // 0x14131b3b8: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4985;

    // 0x14131b3f8: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5056;

    // 0x14131b413: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5092;

    // 0x14131b41e: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5114;

    // 0x14131b456: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5185;

    // 0x14131b464: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v4958;

    // 0x14131b472: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5224;

    // 0x14131b57a: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v5522;

    // 0x14131b5a9: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5572;

    // 0x14131b5d6: mov qword ptr [rcx + rdx], r11
    *(uint64_t*)0x7fff001fecf0 = v5134;

    // 0x14131b612: and r8d, r9d
    *(bytes<0>*)<sym> = t641;

    // 0x14131b615: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t642;
    *(uint8_t*)0x7fff001fedfe = t643;
    *(uint8_t*)0x7fff001fedfd = t644;
    *(uint8_t*)0x7fff001fedfc = t645;
    *(uint8_t*)0x7fff001fedfb = t646;
    *(uint8_t*)0x7fff001fedfa = t647;
    *(uint8_t*)0x7fff001fedf9 = t648;
    *(uint64_t*)0x7fff001fedf8 = v5673;

    // 0x14131b626: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v5570;

    // 0x14131b66a: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t649;
    *(uint8_t*)0x7fff001fee2e = t650;
    *(uint8_t*)0x7fff001fee2d = t651;
    *(uint8_t*)0x7fff001fee2c = t652;
    *(uint8_t*)0x7fff001fee2b = t653;
    *(uint8_t*)0x7fff001fee2a = t654;
    *(uint8_t*)0x7fff001fee29 = t655;
    *(uint64_t*)0x7fff001fee28 = v5790;

    // 0x14131b70b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5977;

    // 0x14131b750: mov qword ptr [rcx + r13], r15
    *(uint64_t*)0x7fff001fecf0 = v6047;

    // 0x14131b76b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdd5d99d42a454f0d;

    // 0x14131b77f: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6101;

    // 0x14131b7b2: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v6172;

    // 0x14131b810: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t656;
    *(uint8_t*)0x7fff001fee2e = t657;
    *(uint8_t*)0x7fff001fee2d = t658;
    *(uint8_t*)0x7fff001fee2c = t659;
    *(uint8_t*)0x7fff001fee2b = t660;
    *(uint8_t*)0x7fff001fee2a = t661;
    *(uint8_t*)0x7fff001fee29 = t662;
    *(uint64_t*)0x7fff001fee28 = v6292;

    // 0x14131b8ac: cmp r8, r10
    *(bytes<0>*)<sym> = v6440;

    // 0x14131b8b5: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131b8ed: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t663;
    *(uint8_t*)0x7fff001fedf6 = t664;
    *(uint8_t*)0x7fff001fedf5 = t665;
    *(uint8_t*)0x7fff001fedf4 = t666;
    *(uint8_t*)0x7fff001fedf3 = t667;
    *(uint8_t*)0x7fff001fedf2 = t668;
    *(uint8_t*)0x7fff001fedf1 = t669;
    *(uint64_t*)0x7fff001fedf0 = v6594;

    // 0x14131b930: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t670;
    *(uint8_t*)0x7fff001fede6 = t671;
    *(uint8_t*)0x7fff001fede5 = t672;
    *(uint8_t*)0x7fff001fede4 = t673;
    *(uint8_t*)0x7fff001fede3 = t674;
    *(uint8_t*)0x7fff001fede2 = t675;
    *(uint8_t*)0x7fff001fede1 = t676;
    *(uint64_t*)0x7fff001fede0 = v6676;

    // 0x14131b966: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t677;
    *(uint8_t*)0x7fff001fedce = t678;
    *(uint8_t*)0x7fff001fedcd = t679;
    *(uint8_t*)0x7fff001fedcc = t680;
    *(uint8_t*)0x7fff001fedcb = t681;
    *(uint8_t*)0x7fff001fedca = t682;
    *(uint8_t*)0x7fff001fedc9 = t683;
    *(uint64_t*)0x7fff001fedc8 = v6759;

    // 0x14131bb02: mov r15d, edi
    *(bytes<0>*)<sym> = t684;

    // 0x14131bb05: and r15d, r14d
    *(bytes<0>*)<sym> = t685;

    // 0x14131bb08: lea r8d, [rcx + rdi]
    *(bytes<0>*)<sym> = t686;

    // 0x14131bb0c: and r8d, r14d
    *(bytes<0>*)<sym> = t687;

    // 0x14131bb16: mov r13d, eax
    *(bytes<0>*)<sym> = t688;

    // 0x14131bb19: and r13d, r14d
    *(bytes<0>*)<sym> = t689;

    // 0x14131bb25: cmp r15d, r8d
    *(bytes<0>*)<sym> = t690;

    // 0x14131bb2b: add r12d, ebx
    *(bytes<0>*)<sym> = t691;

    // 0x14131bb2e: add eax, r12d
    *(bytes<0>*)<sym> = t692;

    // 0x14131bb31: and r14d, eax
    *(bytes<0>*)<sym> = t693;

    // 0x14131bb48: cmp r13d, r14d
    *(bytes<0>*)<sym> = t694;

    // 0x14131bb53: mov qword ptr [r14], r15
    *(uint8_t*)0x7fff001fee47 = t695;
    *(uint8_t*)0x7fff001fee46 = t696;
    *(uint8_t*)0x7fff001fee45 = t697;
    *(uint8_t*)0x7fff001fee44 = t698;
    *(uint8_t*)0x7fff001fee43 = t699;
    *(uint8_t*)0x7fff001fee42 = t700;
    *(uint8_t*)0x7fff001fee41 = t701;
    *(uint64_t*)0x7fff001fee40 = v7331;

    // 0x14131bb5a: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t702;
    *(uint8_t*)0x7fff001fee4e = t703;
    *(uint8_t*)0x7fff001fee4d = t704;
    *(uint8_t*)0x7fff001fee4c = t705;
    *(uint8_t*)0x7fff001fee4b = t706;
    *(uint8_t*)0x7fff001fee4a = t707;
    *(uint8_t*)0x7fff001fee49 = t708;
    *(uint64_t*)0x7fff001fee48 = v7344;

    // 0x14131bb5e: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t709;
    *(uint8_t*)0x7fff001fee76 = t710;
    *(uint8_t*)0x7fff001fee75 = t711;
    *(uint8_t*)0x7fff001fee74 = t712;
    *(uint8_t*)0x7fff001fee73 = t713;
    *(uint8_t*)0x7fff001fee72 = t714;
    *(uint8_t*)0x7fff001fee71 = t715;
    *(uint64_t*)0x7fff001fee70 = v6715;

    // 0x14131bb62: mov qword ptr [r14 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t716;
    *(uint8_t*)0x7fff001fee8e = t717;
    *(uint8_t*)0x7fff001fee8d = t718;
    *(uint8_t*)0x7fff001fee8c = t719;
    *(uint8_t*)0x7fff001fee8b = t720;
    *(uint8_t*)0x7fff001fee8a = t721;
    *(uint8_t*)0x7fff001fee89 = t722;
    *(uint64_t*)0x7fff001fee88 = v6793;

    // 0x14131bb66: mov qword ptr [r14 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t723;
    *(uint8_t*)0x7fff001fef2e = t724;
    *(uint8_t*)0x7fff001fef2d = t725;
    *(uint8_t*)0x7fff001fef2c = t726;
    *(uint8_t*)0x7fff001fef2b = t727;
    *(uint8_t*)0x7fff001fef2a = t728;
    *(uint8_t*)0x7fff001fef29 = t729;
    *(uint64_t*)0x7fff001fef28 = v6896;

    // 0x14131bb70: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t730;
    *(uint8_t*)0x7fff001fef36 = t731;
    *(uint8_t*)0x7fff001fef35 = t732;
    *(uint8_t*)0x7fff001fef34 = t733;
    *(uint8_t*)0x7fff001fef33 = t734;
    *(uint8_t*)0x7fff001fef32 = t735;
    *(uint8_t*)0x7fff001fef31 = t736;
    *(uint64_t*)0x7fff001fef30 = v7051;

    // 0x14131bb77: test r12d, 0x1fffffff
    *(bytes<0>*)<sym> = t737;

    // 0x14131bb94: movzx ecx, bl
    *(bytes<0>*)<sym> = t738;
    *(bytes<0>*)<sym> = t739;

    // 0x14131bbc5: mov qword ptr [r14 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t740;
    *(uint8_t*)0x7fff001fef66 = t741;
    *(uint8_t*)0x7fff001fef65 = t742;
    *(uint8_t*)0x7fff001fef64 = t743;
    *(uint8_t*)0x7fff001fef63 = t744;
    *(uint8_t*)0x7fff001fef62 = t745;
    *(uint8_t*)0x7fff001fef61 = t746;
    *(uint64_t*)0x7fff001fef60 = v7485;

    // 0x14131bbec: mov qword ptr [r14 + 0x128], rax
    *(uint64_t*)0x7fff001fef68 = v7518;

    // 0x14131bcd5: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t747;
    *(uint8_t*)0x7fff001fefb6 = t748;
    *(uint8_t*)0x7fff001fefb5 = t749;
    *(uint8_t*)0x7fff001fefb4 = t750;
    *(uint8_t*)0x7fff001fefb3 = t751;
    *(uint8_t*)0x7fff001fefb2 = t752;
    *(uint8_t*)0x7fff001fefb1 = t753;
    *(uint64_t*)0x7fff001fefb0 = v7767;

    // 0x14131bd4b: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7890;

    // 0x14131bd5c: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7909;

    // 0x14131bd6d: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7922;

    // 0x14131bd85: mov qword ptr [r14 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7945;

    // 0x142418319: push rbp
    *(uint8_t*)0x7fff001fee37 = t754;
    *(uint8_t*)0x7fff001fee36 = t755;
    *(uint8_t*)0x7fff001fee35 = t756;
    *(uint8_t*)0x7fff001fee34 = t757;
    *(uint8_t*)0x7fff001fee33 = t758;
    *(uint8_t*)0x7fff001fee32 = t759;
    *(uint8_t*)0x7fff001fee31 = t760;
    *(uint64_t*)0x7fff001fee30 = v8178;

    // 0x14241832c: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8205;

    // 0x142418357: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1e0e3b0e3a6fcafd;

    // 0x14241835a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14241836b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1e0e3b0e3a6fcafe;

    // 0x14241837c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8266;

    // 0x1424183a6: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xbcd1467b319fb044;

    // 0x1424183ac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8340;

    // 0x1424183bd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe0510c171c8ac517;

    // 0x1424183d0: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe0510c171c8ac518;

    // 0x1424183d6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8389;

    // 0x14241844c: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t761;
    *(uint8_t*)0x7fff001fed7e = t762;
    *(uint8_t*)0x7fff001fed7d = t763;
    *(uint8_t*)0x7fff001fed7c = t764;
    *(uint8_t*)0x7fff001fed7b = t765;
    *(uint8_t*)0x7fff001fed7a = t766;
    *(uint8_t*)0x7fff001fed79 = t767;
    *(uint64_t*)0x7fff001fed78 = v8218;

    // 0x142418478: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t768;
    *(uint8_t*)0x7fff001fedf6 = t769;
    *(uint8_t*)0x7fff001fedf5 = t770;
    *(uint8_t*)0x7fff001fedf4 = t771;
    *(uint8_t*)0x7fff001fedf3 = t772;
    *(uint8_t*)0x7fff001fedf2 = t773;
    *(uint8_t*)0x7fff001fedf1 = t774;
    *(uint64_t*)0x7fff001fedf0 = v8489;

    // 0x1424184e6: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v8168;

    // 0x142418558: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t775;
    *(uint8_t*)0x7fff001fedee = t776;
    *(uint8_t*)0x7fff001feded = t777;
    *(uint8_t*)0x7fff001fedec = t778;
    *(uint8_t*)0x7fff001fedeb = t779;
    *(uint8_t*)0x7fff001fedea = t780;
    *(uint8_t*)0x7fff001fede9 = t781;
    *(uint64_t*)0x7fff001fede8 = v8708;

    // 0x142418581: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t782;
    *(uint8_t*)0x7fff001fedde = t783;
    *(uint8_t*)0x7fff001feddd = t784;
    *(uint8_t*)0x7fff001feddc = t785;
    *(uint8_t*)0x7fff001feddb = t786;
    *(uint8_t*)0x7fff001fedda = t787;
    *(uint8_t*)0x7fff001fedd9 = t788;
    *(uint64_t*)0x7fff001fedd8 = v8830;

    // 0x1424185d2: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9002;

    // 0x1424185ed: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9042;

    // 0x1424185ff: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9069;

    // 0x142418609: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9096;

    // 0x14241863d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t789;
    *(uint8_t*)0x7fff001fecf6 = t790;
    *(uint8_t*)0x7fff001fecf5 = t791;
    *(uint8_t*)0x7fff001fecf4 = t792;
    *(uint8_t*)0x7fff001fecf3 = t793;
    *(uint8_t*)0x7fff001fecf2 = t794;
    *(uint8_t*)0x7fff001fecf1 = t795;
    *(uint64_t*)0x7fff001fecf0 = v9141;

    // 0x142418647: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t796;
    *(uint8_t*)0x7fff001fed76 = t797;
    *(uint8_t*)0x7fff001fed75 = t798;
    *(uint8_t*)0x7fff001fed74 = t799;
    *(uint8_t*)0x7fff001fed73 = t800;
    *(uint8_t*)0x7fff001fed72 = t801;
    *(uint8_t*)0x7fff001fed71 = t802;
    *(uint64_t*)0x7fff001fed70 = v9156;

    // 0x142418652: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t803;
    *(uint8_t*)0x7fff001fee16 = t804;
    *(uint8_t*)0x7fff001fee15 = t805;
    *(uint8_t*)0x7fff001fee14 = t806;
    *(uint8_t*)0x7fff001fee13 = t807;
    *(uint8_t*)0x7fff001fee12 = t808;
    *(uint8_t*)0x7fff001fee11 = t809;
    *(uint64_t*)0x7fff001fee10 = v9169;

    // 0x14241865a: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t810;
    *(uint8_t*)0x7fff001fedce = t811;
    *(uint8_t*)0x7fff001fedcd = t812;
    *(uint8_t*)0x7fff001fedcc = t813;
    *(uint8_t*)0x7fff001fedcb = t814;
    *(uint8_t*)0x7fff001fedca = t815;
    *(uint8_t*)0x7fff001fedc9 = t816;
    *(uint64_t*)0x7fff001fedc8 = v9182;

    // 0x142418665: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t817;
    *(uint8_t*)0x7fff001fee06 = t818;
    *(uint8_t*)0x7fff001fee05 = t819;
    *(uint8_t*)0x7fff001fee04 = t820;
    *(uint8_t*)0x7fff001fee03 = t821;
    *(uint8_t*)0x7fff001fee02 = t822;
    *(uint8_t*)0x7fff001fee01 = t823;
    *(uint64_t*)0x7fff001fee00 = v9195;

    // 0x142418677: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t824;
    *(uint8_t*)0x7fff001fedae = t825;
    *(uint8_t*)0x7fff001fedad = t826;
    *(uint8_t*)0x7fff001fedac = t827;
    *(uint8_t*)0x7fff001fedab = t828;
    *(uint8_t*)0x7fff001fedaa = t829;
    *(uint8_t*)0x7fff001feda9 = t830;
    *(uint64_t*)0x7fff001feda8 = v9210;

    // 0x142418685: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t831;
    *(uint8_t*)0x7fff001fecee = t832;
    *(uint8_t*)0x7fff001feced = t833;
    *(uint8_t*)0x7fff001fecec = t834;
    *(uint8_t*)0x7fff001feceb = t835;
    *(uint8_t*)0x7fff001fecea = t836;
    *(uint8_t*)0x7fff001fece9 = t837;
    *(uint64_t*)0x7fff001fece8 = v9223;

    // 0x14241869a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t838;
    *(uint8_t*)0x7fff001fed9e = t839;
    *(uint8_t*)0x7fff001fed9d = t840;
    *(uint8_t*)0x7fff001fed9c = t841;
    *(uint8_t*)0x7fff001fed9b = t842;
    *(uint8_t*)0x7fff001fed9a = t843;
    *(uint8_t*)0x7fff001fed99 = t844;
    *(uint64_t*)0x7fff001fed98 = v9238;

    // 0x1424186a8: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9251;

    // 0x1424186bd: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t845;
    *(uint8_t*)0x7fff001fede6 = t846;
    *(uint8_t*)0x7fff001fede5 = t847;
    *(uint8_t*)0x7fff001fede4 = t848;
    *(uint8_t*)0x7fff001fede3 = t849;
    *(uint8_t*)0x7fff001fede2 = t850;
    *(uint8_t*)0x7fff001fede1 = t851;
    *(uint64_t*)0x7fff001fede0 = v9266;

    // 0x1424186c8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t852;
    *(uint8_t*)0x7fff001fed86 = t853;
    *(uint8_t*)0x7fff001fed85 = t854;
    *(uint8_t*)0x7fff001fed84 = t855;
    *(uint8_t*)0x7fff001fed83 = t856;
    *(uint8_t*)0x7fff001fed82 = t857;
    *(uint8_t*)0x7fff001fed81 = t858;
    *(uint64_t*)0x7fff001fed80 = v9279;

    // 0x14241872c: mov qword ptr [rbx + rcx], r8
    *(uint64_t*)0x7fff001fecd8 = v9371;

    // 0x14241874e: cmp rbx, r8
    *(bytes<0>*)<sym> = v9399;

    // 0x142418795: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v9508;

    // 0x1424187cd: mov qword ptr [rbx + r8], r9
    *(uint64_t*)0x7fff001fecd8 = v9508;

    // 0x14241880c: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v9642;

    // 0x142418847: mov dword ptr [rbx + r8], r10d
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x142418875: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v9208;

    // 0x1424188e9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9891;

    // 0x142418911: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t859;
    *(uint8_t*)0x7fff001fed56 = t860;
    *(uint8_t*)0x7fff001fed55 = t861;
    *(uint8_t*)0x7fff001fed54 = t862;
    *(uint8_t*)0x7fff001fed53 = t863;
    *(uint8_t*)0x7fff001fed52 = t864;
    *(uint8_t*)0x7fff001fed51 = t865;
    *(uint64_t*)0x7fff001fed50 = v9236;

    // 0x142418928: mov qword ptr [rsi + rax], rbx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9891;

    // 0x142418961: mov word ptr [rsi + rax], dx
    *(uint8_t*)0x7fff001fecd9 = t866;
    *(uint16_t*)0x7fff001fecd8 = t867;

    // 0x142418a18: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t868;
    *(uint8_t*)0x7fff001fed0e = t869;
    *(uint8_t*)0x7fff001fed0d = t870;
    *(uint8_t*)0x7fff001fed0c = t871;
    *(uint8_t*)0x7fff001fed0b = t872;
    *(uint8_t*)0x7fff001fed0a = t873;
    *(uint8_t*)0x7fff001fed09 = t874;
    *(uint64_t*)0x7fff001fed08 = v10212;

    // 0x142418a84: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xaa;
    *(uint8_t*)0x7fff001fed46 = 0xdd;
    *(uint8_t*)0x7fff001fed45 = 0xa2;
    *(uint8_t*)0x7fff001fed44 = 0x6f;
    *(uint8_t*)0x7fff001fed43 = 0xe9;
    *(uint8_t*)0x7fff001fed42 = 0xd7;
    *(uint8_t*)0x7fff001fed41 = 0x8;
    *(uint64_t*)0x7fff001fed40 = v10347;

    // 0x142418b25: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0xff;
    *(uint64_t*)0x7fff001fed48 = v10517;

    // 0x142418b91: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x72;
    *(uint8_t*)0x7fff001fed16 = 0x9e;
    *(uint8_t*)0x7fff001fed15 = 0xd0;
    *(uint8_t*)0x7fff001fed14 = 0x83;
    *(uint8_t*)0x7fff001fed13 = 0x22;
    *(uint8_t*)0x7fff001fed12 = 0x46;
    *(uint8_t*)0x7fff001fed11 = 0x47;
    *(uint64_t*)0x7fff001fed10 = v10651;

    // 0x142418bba: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10702;

    // 0x142418c03: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v10789;

    // 0x142418c4b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x4ec6c1680bbd2df5;

    // 0x142418c51: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10891;

    // 0x142418c65: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10908;

    // 0x142418cd8: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t875;
    *(uint8_t*)0x7fff001fed5e = t876;
    *(uint8_t*)0x7fff001fed5d = t877;
    *(uint8_t*)0x7fff001fed5c = t878;
    *(uint8_t*)0x7fff001fed5b = t879;
    *(uint8_t*)0x7fff001fed5a = t880;
    *(uint8_t*)0x7fff001fed59 = t881;
    *(uint64_t*)0x7fff001fed58 = v11041;

    // 0x142418d1e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t882;
    *(uint8_t*)0x7fff001fed66 = t883;
    *(uint8_t*)0x7fff001fed65 = t884;
    *(uint8_t*)0x7fff001fed64 = t885;
    *(uint8_t*)0x7fff001fed63 = t886;
    *(uint8_t*)0x7fff001fed62 = t887;
    *(uint8_t*)0x7fff001fed61 = t888;
    *(uint64_t*)0x7fff001fed60 = v11121;

    // 0x142418d64: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t889;
    *(uint8_t*)0x7fff001fed6e = t890;
    *(uint8_t*)0x7fff001fed6d = t891;
    *(uint8_t*)0x7fff001fed6c = t892;
    *(uint8_t*)0x7fff001fed6b = t893;
    *(uint8_t*)0x7fff001fed6a = t894;
    *(uint8_t*)0x7fff001fed69 = t895;
    *(uint64_t*)0x7fff001fed68 = v11201;

    // 0x142418d89: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11227;

    // 0x142418dc0: and edx, r15d
    *(bytes<0>*)<sym> = t896;

    // 0x142418dcd: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t897;
    *(uint8_t*)0x7fff001fed36 = t898;
    *(uint8_t*)0x7fff001fed35 = t899;
    *(uint8_t*)0x7fff001fed34 = t900;
    *(uint8_t*)0x7fff001fed33 = t901;
    *(uint8_t*)0x7fff001fed32 = t902;
    *(uint8_t*)0x7fff001fed31 = t903;
    *(uint64_t*)0x7fff001fed30 = v11345;

    // 0x142418e28: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t904;
    *(uint8_t*)0x7fff001fed3e = t905;
    *(uint8_t*)0x7fff001fed3d = t906;
    *(uint8_t*)0x7fff001fed3c = t907;
    *(uint8_t*)0x7fff001fed3b = t908;
    *(uint8_t*)0x7fff001fed3a = t909;
    *(uint8_t*)0x7fff001fed39 = t910;
    *(uint64_t*)0x7fff001fed38 = v11456;

    // 0x142418e39: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11483;

    // 0x142418ef4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t911;
    *(uint8_t*)0x7fff001fedf6 = t912;
    *(uint8_t*)0x7fff001fedf5 = t913;
    *(uint8_t*)0x7fff001fedf4 = t914;
    *(uint8_t*)0x7fff001fedf3 = t915;
    *(uint8_t*)0x7fff001fedf2 = t916;
    *(uint8_t*)0x7fff001fedf1 = t917;
    *(uint64_t*)0x7fff001fedf0 = v11700;

    // 0x142418f4a: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = t918;
    *(uint8_t*)0x7fff001fee0e = t919;
    *(uint8_t*)0x7fff001fee0d = t920;
    *(uint8_t*)0x7fff001fee0c = t921;
    *(uint8_t*)0x7fff001fee0b = t922;
    *(uint8_t*)0x7fff001fee0a = t923;
    *(uint8_t*)0x7fff001fee09 = t924;
    *(uint64_t*)0x7fff001fee08 = v11395;

    // 0x142418f6a: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t925;
    *(uint8_t*)0x7fff001fee16 = t926;
    *(uint8_t*)0x7fff001fee15 = t927;
    *(uint8_t*)0x7fff001fee14 = t928;
    *(uint8_t*)0x7fff001fee13 = t929;
    *(uint8_t*)0x7fff001fee12 = t930;
    *(uint8_t*)0x7fff001fee11 = t931;
    *(uint64_t*)0x7fff001fee10 = v11801;

    // 0x142418fd3: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t932;
    *(uint8_t*)0x7fff001fedde = t933;
    *(uint8_t*)0x7fff001feddd = t934;
    *(uint8_t*)0x7fff001feddc = t935;
    *(uint8_t*)0x7fff001feddb = t936;
    *(uint8_t*)0x7fff001fedda = t937;
    *(uint8_t*)0x7fff001fedd9 = t938;
    *(uint64_t*)0x7fff001fedd8 = v12037;

    // 0x142418fd7: movzx edx, word ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t939;
    *(bytes<0>*)<sym> = t940;

    // 0x14241905f: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t941;
    *(uint8_t*)0x7fff001fedce = t942;
    *(uint8_t*)0x7fff001fedcd = t943;
    *(uint8_t*)0x7fff001fedcc = t944;
    *(uint8_t*)0x7fff001fedcb = t945;
    *(uint8_t*)0x7fff001fedca = t946;
    *(uint8_t*)0x7fff001fedc9 = t947;
    *(uint64_t*)0x7fff001fedc8 = v12262;

    // 0x14241908d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12333;

    // 0x142419095: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t948;
    *(uint8_t*)0x7fff001fedee = t949;
    *(uint8_t*)0x7fff001feded = t950;
    *(uint8_t*)0x7fff001fedec = t951;
    *(uint8_t*)0x7fff001fedeb = t922;
    *(uint8_t*)0x7fff001fedea = t923;
    *(uint8_t*)0x7fff001fede9 = t924;
    *(uint64_t*)0x7fff001fede8 = v12351;

    // 0x1424190cb: or eax, ecx
    *(bytes<0>*)<sym> = t952;

    // 0x1424190cd: lea r10d, [r14 + rcx]
    *(bytes<0>*)<sym> = t952;

    // 0x1424190e2: and esi, edi
    *(bytes<0>*)<sym> = t953;

    // 0x1424190fb: lea r11d, [rdx + rax]
    *(bytes<0>*)<sym> = t954;

    // 0x1424190ff: or edx, eax
    *(bytes<0>*)<sym> = t954;

    // 0x142419103: cmp r9d, esi
    *(bytes<0>*)<sym> = t955;

    // 0x14241910c: cmp r10d, esi
    *(bytes<0>*)<sym> = t955;

    // 0x142419113: add r11d, ebx
    *(bytes<0>*)<sym> = t956;

    // 0x142419119: and r15d, edi
    *(bytes<0>*)<sym> = t957;

    // 0x14241911c: sub r11d, edx
    *(bytes<0>*)<sym> = t958;

    // 0x14241911f: sub r11d, r9d
    *(bytes<0>*)<sym> = t959;

    // 0x142419122: and edi, r11d
    *(bytes<0>*)<sym> = t960;

    // 0x14241913d: or r12d, r11d
    *(bytes<0>*)<sym> = t961;

    // 0x142419142: cmp r8d, r15d
    *(bytes<0>*)<sym> = t962;

    // 0x142419148: add eax, ebx
    *(bytes<0>*)<sym> = t963;

    // 0x14241914d: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t964;

    // 0x142419156: and r8d, ebx
    *(bytes<0>*)<sym> = t965;

    // 0x142419159: or r8d, ecx
    *(bytes<0>*)<sym> = t966;

    // 0x14241915e: cmp edi, r15d
    *(bytes<0>*)<sym> = t967;

    // 0x142419164: add edx, r9d
    *(bytes<0>*)<sym> = t968;

    // 0x142419167: neg edx
    *(bytes<0>*)<sym> = t969;

    // 0x14241916b: test edx, 0x7fffff
    *(bytes<0>*)<sym> = t970;

    // 0x142419174: and ecx, r9d
    *(bytes<0>*)<sym> = t971;

    // 0x142419177: or ecx, eax
    *(bytes<0>*)<sym> = t972;

    // 0x142419179: add ecx, r12d
    *(bytes<0>*)<sym> = t973;

    // 0x14241917c: add esi, r11d
    *(bytes<0>*)<sym> = t961;

    // 0x14241917f: add esi, r8d
    *(bytes<0>*)<sym> = t974;

    // 0x142419182: sub esi, ecx
    *(bytes<0>*)<sym> = t975;

    // 0x14241919b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t976;
    *(uint8_t*)0x7fff001fedd6 = t977;
    *(uint8_t*)0x7fff001fedd5 = t978;
    *(uint8_t*)0x7fff001fedd4 = t979;
    *(uint8_t*)0x7fff001fedd3 = t980;
    *(uint8_t*)0x7fff001fedd2 = t981;
    *(uint8_t*)0x7fff001fedd1 = t982;
    *(uint64_t*)0x7fff001fedd0 = v12827;

    // 0x1424191d1: movzx r12d, cl
    *(bytes<0>*)<sym> = t983;
    *(bytes<0>*)<sym> = t984;

    // 0x1424191dc: mov eax, edx
    *(bytes<0>*)<sym> = t985;

    // 0x1424191e4: lea r10d, [r14 + rdx]
    *(bytes<0>*)<sym> = t985;

    // 0x1424191f8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t986;
    *(uint8_t*)0x7fff001fedae = t987;
    *(uint8_t*)0x7fff001fedad = t988;
    *(uint8_t*)0x7fff001fedac = t989;
    *(uint8_t*)0x7fff001fedab = t990;
    *(uint8_t*)0x7fff001fedaa = t991;
    *(uint8_t*)0x7fff001feda9 = t992;
    *(uint64_t*)0x7fff001feda8 = v12939;

    // 0x142419208: mov ebx, edx
    *(bytes<0>*)<sym> = t985;

    // 0x14241920a: and ebx, ecx
    *(bytes<0>*)<sym> = t993;

    // 0x14241920c: and esi, ecx
    *(bytes<0>*)<sym> = t994;

    // 0x142419215: mov r11d, edx
    *(bytes<0>*)<sym> = t995;

    // 0x142419218: and r11d, ecx
    *(bytes<0>*)<sym> = t996;

    // 0x142419222: lea r8d, [rdi + rdx]
    *(bytes<0>*)<sym> = t995;

    // 0x142419226: or edx, edi
    *(bytes<0>*)<sym> = t995;

    // 0x14241922b: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142419233: cmp r10d, esi
    *(bytes<0>*)<sym> = t997;

    // 0x142419251: mov qword ptr [rsi + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13066;

    // 0x14241925b: and esi, ecx
    *(bytes<0>*)<sym> = t998;

    // 0x142419260: sub r8d, ebx
    *(bytes<0>*)<sym> = t999;

    // 0x142419263: and ecx, r8d
    *(bytes<0>*)<sym> = t1000;

    // 0x14241927f: or r14d, eax
    *(bytes<0>*)<sym> = t1001;

    // 0x142419287: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142419293: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424192a5: cmp ecx, esi
    *(bytes<0>*)<sym> = t1002;

    // 0x1424192b2: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t1003;
    *(uint8_t*)0x7fff001fee46 = t1004;
    *(uint8_t*)0x7fff001fee45 = t1005;
    *(uint8_t*)0x7fff001fee44 = t1006;
    *(uint8_t*)0x7fff001fee43 = t1007;
    *(uint8_t*)0x7fff001fee42 = t1008;
    *(uint8_t*)0x7fff001fee41 = t1009;
    *(uint64_t*)0x7fff001fee40 = v13238;

    // 0x1424192b9: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t1010;
    *(uint8_t*)0x7fff001fee4e = t1011;
    *(uint8_t*)0x7fff001fee4d = t1012;
    *(uint8_t*)0x7fff001fee4c = t1013;
    *(uint8_t*)0x7fff001fee4b = t1014;
    *(uint8_t*)0x7fff001fee4a = t1015;
    *(uint8_t*)0x7fff001fee49 = t1016;
    *(uint64_t*)0x7fff001fee48 = v13251;

    // 0x1424192c1: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t1017;
    *(uint8_t*)0x7fff001fee76 = t1018;
    *(uint8_t*)0x7fff001fee75 = t1019;
    *(uint8_t*)0x7fff001fee74 = t1020;
    *(uint8_t*)0x7fff001fee73 = t1021;
    *(uint8_t*)0x7fff001fee72 = t1022;
    *(uint8_t*)0x7fff001fee71 = t1023;
    *(uint64_t*)0x7fff001fee70 = v13264;

    // 0x1424192cc: mov qword ptr [rcx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t1024;
    *(uint8_t*)0x7fff001fee8e = t1025;
    *(uint8_t*)0x7fff001fee8d = t1026;
    *(uint8_t*)0x7fff001fee8c = t1027;
    *(uint8_t*)0x7fff001fee8b = t1028;
    *(uint8_t*)0x7fff001fee8a = t1029;
    *(uint8_t*)0x7fff001fee89 = t1030;
    *(uint64_t*)0x7fff001fee88 = v13277;

    // 0x1424192d3: mov qword ptr [rcx + 0x88], r13
    *(uint8_t*)0x7fff001feecf = t1031;
    *(uint8_t*)0x7fff001feece = t1032;
    *(uint8_t*)0x7fff001feecd = t1033;
    *(uint8_t*)0x7fff001feecc = t1034;
    *(uint8_t*)0x7fff001feecb = t1035;
    *(uint8_t*)0x7fff001feeca = t1036;
    *(uint8_t*)0x7fff001feec9 = t1037;
    *(uint64_t*)0x7fff001feec8 = v12430;

    // 0x1424192dd: add edx, ebx
    *(bytes<0>*)<sym> = t1038;

    // 0x1424192df: neg edx
    *(bytes<0>*)<sym> = t1039;

    // 0x1424192e3: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = t1040;

    // 0x1424192ec: and ecx, ebx
    *(bytes<0>*)<sym> = t1041;

    // 0x1424192ee: or ecx, eax
    *(bytes<0>*)<sym> = t1042;

    // 0x1424192f0: add ecx, r14d
    *(bytes<0>*)<sym> = t1043;

    // 0x1424192f3: add r8d, r15d
    *(bytes<0>*)<sym> = t1044;

    // 0x1424192f9: sub r8d, ecx
    *(bytes<0>*)<sym> = t1045;

    // 0x142419343: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t1046;
    *(uint8_t*)0x7fff001fef2e = t1047;
    *(uint8_t*)0x7fff001fef2d = t1048;
    *(uint8_t*)0x7fff001fef2c = t1049;
    *(uint8_t*)0x7fff001fef2b = t1050;
    *(uint8_t*)0x7fff001fef2a = t1051;
    *(uint8_t*)0x7fff001fef29 = t1052;
    *(uint64_t*)0x7fff001fef28 = v13477;

    // 0x1424193c0: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t1053;
    *(uint8_t*)0x7fff001fef36 = t1054;
    *(uint8_t*)0x7fff001fef35 = t1055;
    *(uint8_t*)0x7fff001fef34 = t1056;
    *(uint8_t*)0x7fff001fef33 = t1057;
    *(uint8_t*)0x7fff001fef32 = t1058;
    *(uint8_t*)0x7fff001fef31 = t1059;
    *(uint64_t*)0x7fff001fef30 = v13612;

    // 0x1424193e5: mov qword ptr [r13 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t1060;
    *(uint8_t*)0x7fff001fef3e = t1061;
    *(uint8_t*)0x7fff001fef3d = t1062;
    *(uint8_t*)0x7fff001fef3c = t1063;
    *(uint8_t*)0x7fff001fef3b = t1064;
    *(uint8_t*)0x7fff001fef3a = t1065;
    *(uint8_t*)0x7fff001fef39 = t1066;
    *(uint64_t*)0x7fff001fef38 = v13658;

    // 0x14241945c: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t1067;
    *(uint8_t*)0x7fff001fef66 = t1068;
    *(uint8_t*)0x7fff001fef65 = t1069;
    *(uint8_t*)0x7fff001fef64 = t1070;
    *(uint8_t*)0x7fff001fef63 = t1071;
    *(uint8_t*)0x7fff001fef62 = t1072;
    *(uint8_t*)0x7fff001fef61 = t1073;
    *(uint64_t*)0x7fff001fef60 = v13815;

    // 0x1424194a4: mov qword ptr [r13 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13877;

    // 0x14241952e: mov qword ptr [r13 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t1074;
    *(uint8_t*)0x7fff001fefb6 = t1075;
    *(uint8_t*)0x7fff001fefb5 = t1076;
    *(uint8_t*)0x7fff001fefb4 = t1077;
    *(uint8_t*)0x7fff001fefb3 = t1078;
    *(uint8_t*)0x7fff001fefb2 = t1079;
    *(uint8_t*)0x7fff001fefb1 = t1080;
    *(uint64_t*)0x7fff001fefb0 = v14043;

    // 0x14241959d: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t1081;
    *(uint8_t*)0x7fff001fefde = t1082;
    *(uint8_t*)0x7fff001fefdd = t1083;
    *(uint8_t*)0x7fff001fefdc = t1084;
    *(uint8_t*)0x7fff001fefdb = t1085;
    *(uint8_t*)0x7fff001fefda = t1086;
    *(uint8_t*)0x7fff001fefd9 = t1087;
    *(uint64_t*)0x7fff001fefd8 = v14154;

    // 0x1424195c9: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14197;

    // 0x1424195da: mov qword ptr [r13 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14216;

    // 0x1424195ee: mov qword ptr [r13 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1088;
    *(uint8_t*)0x7fff001feff6 = t1089;
    *(uint8_t*)0x7fff001feff5 = t1090;
    *(uint8_t*)0x7fff001feff4 = t1091;
    *(uint8_t*)0x7fff001feff3 = t1092;
    *(uint8_t*)0x7fff001feff2 = t1093;
    *(uint8_t*)0x7fff001feff1 = t1094;
    *(uint64_t*)0x7fff001feff0 = v14231;

    // 0x14039c483: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14039c488;

    // 0x14039c490: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14039c494;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1095;
    *(uint8_t*)0x7fff001feff6 = t1096;
    *(uint8_t*)0x7fff001feff5 = t1097;
    *(uint8_t*)0x7fff001feff4 = t1098;
    *(uint8_t*)0x7fff001feff3 = t1099;
    *(uint8_t*)0x7fff001feff2 = t1100;
    *(uint8_t*)0x7fff001feff1 = t1101;
    *(uint64_t*)0x7fff001feff0 = v14477;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1102;
    *(uint8_t*)0x7fff001fefee = t1103;
    *(uint8_t*)0x7fff001fefed = t1104;
    *(uint8_t*)0x7fff001fefec = t1105;
    *(uint8_t*)0x7fff001fefeb = t1106;
    *(uint8_t*)0x7fff001fefea = t1107;
    *(uint8_t*)0x7fff001fefe9 = t1108;
    *(uint64_t*)0x7fff001fefe8 = v14485;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1109;
    *(uint8_t*)0x7fff001fefe6 = t1110;
    *(uint8_t*)0x7fff001fefe5 = t1111;
    *(uint8_t*)0x7fff001fefe4 = t1112;
    *(uint8_t*)0x7fff001fefe3 = t1113;
    *(uint8_t*)0x7fff001fefe2 = t1114;
    *(uint8_t*)0x7fff001fefe1 = t1115;
    *(uint64_t*)0x7fff001fefe0 = v14517;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1116;
    *(uint8_t*)0x7fff001fefde = t1117;
    *(uint8_t*)0x7fff001fefdd = t1118;
    *(uint8_t*)0x7fff001fefdc = t1119;
    *(uint8_t*)0x7fff001fefdb = t1120;
    *(uint8_t*)0x7fff001fefda = t1121;
    *(uint8_t*)0x7fff001fefd9 = t1122;
    *(uint64_t*)0x7fff001fefd8 = v14515;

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
    *(uint8_t*)0x0 = t1123;
    *(uint8_t*)0x0 = t1123;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1124;
    *(uint8_t*)0x0 = t1124;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1125;
    *(uint8_t*)0x0 = t1125;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1126;
    *(uint8_t*)0x0 = t1126;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1127;
    *(uint8_t*)0x0 = t1127;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1128;
    *(uint8_t*)0x0 = t1128;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1129;
    *(uint8_t*)0x0 = t1129;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1130;
    *(uint8_t*)0x0 = t1130;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1131;
    *(uint8_t*)0x0 = t1131;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1132;
    *(uint8_t*)0x0 = t1132;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1133;
    *(uint8_t*)0x0 = t1133;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1134;
    *(uint8_t*)0x0 = t1134;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1135;
    *(uint8_t*)0x0 = t1135;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1136;
    *(uint8_t*)0x0 = t1136;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1137;
    *(uint8_t*)0x0 = t1137;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1138;
    *(uint8_t*)0x0 = t1138;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1139;
    *(uint8_t*)0x0 = t1139;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1140;
    *(uint8_t*)0x0 = t1140;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1141;
    *(uint8_t*)0x0 = t1141;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1142;
    *(uint8_t*)0x0 = t1142;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1143;
    *(uint8_t*)0x0 = t1143;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1144;
    *(uint8_t*)0x0 = t1144;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1145;
    *(uint8_t*)0x0 = t1145;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1146;
    *(uint8_t*)0x0 = t1146;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;
```
