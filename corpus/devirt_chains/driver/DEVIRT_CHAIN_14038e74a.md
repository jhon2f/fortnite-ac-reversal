# Devirtualized pseudocode — chain driver_14038e74a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038e74a` |
| seed | `0x23dcac5e3d6aea2c` |
| insns_emulated | `4611` |
| expected_insns | `2112` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd258d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1997 |
| raw mem_writes | 6636 |
| stmts after lifting | 3913 |
| constant-only writes before fold | 1936 |
| constant-only writes after fold  | 1936 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1356 |
| CSE duplicate RHS avoided | 80 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd258d4
```

## CSE common sub-expressions

```
    t1 = (v3005 + v3012)
    t2 = concat(extract<63:8>(v2403), 0x0)
    t3 = (v3304 - v3025)
    t4 = (v3327 + v3319)
    t5 = zext<?>(v3337)
    t6 = concat(extract<63:8>(v3338), 0x1)
    t7 = (v3349 + v3306)
    t8 = concat(v4086, v4087, v4088, v4089, v4090, v4091, v4092, v4097)
    t9 = (v4358 >> 0x27)
   t10 = (0x18 + v4275)
   t11 = (v4367 & v4382)
   t12 = zext<?>(v4399)
   t13 = zext<?>(v4402)
   t14 = (v4419 + v4384)
   t15 = (v4403 << 0x27)
   t16 = (v4427 + v4435)
   t17 = (v4442 - v4312)
   t18 = -(v4492)
   t19 = (v4482 + v4492)
   t20 = (v4504 + v4512)
   t21 = (0x20 + v4369)
   t22 = (v4608 & v4610)
   t23 = zext<?>(v4627)
   t24 = (v4644 + v4612)
   t25 = (v4628 << 0x27)
   t26 = (v4652 + v4660)
   t27 = (v4667 - v4572)
   t28 = -(v4715)
   t29 = (v4707 + v4715)
   t30 = (v4729 + v4739)
   t31 = (v4849 - v4841)
   t32 = (v4851 - v4861)
   t33 = (v4873 + v4865)
   t34 = -(v4917)
   t35 = (v4907 + v4917)
   t36 = (v4929 + v4937)
   t37 = (v5069 - v5062)
   t38 = (v5079 + v5071)
   t39 = (v5132 + v5091)
   t40 = (v5454 - v5461)
   t41 = (v5471 + v5463)
   t42 = (v5505 + v5461)
   t43 = (0x8 + v4753)
   t44 = (v5616 & v5618)
   t45 = (v4753 >> 0x27)
   t46 = zext<?>(v5642)
   t47 = (v5643 << 0x27)
   t48 = (v5651 | v5620)
   t49 = (v5676 - v5658)
   t50 = (v5893 & v5906)
   t51 = (v5919 >> 0x22)
   t52 = zext<?>(v5987)
   t53 = (v6000 >> 0x1b)
   t54 = zext<?>(v6038)
   t55 = zext<?>(v6041)
   t56 = zext<?>(v6049)
   t57 = zext<?>(v6057)
   t58 = (v6065 >> 0x1c)
   t59 = zext<?>(v6083)
   t60 = zext<?>(v6086)
   t61 = zext<?>(v6138)
   t62 = zext<?>(v6162)
   t63 = (v6154 << 0x1c)
   t64 = (v6058 | v6170)
   t65 = (v5970 >> 0x38)
   t66 = concat(extract<63:8>(v6087), (((~(v6233) & ~(v6237)) == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, (((~(v6233) & ~(v6237)) == 1) ? 0x1 : 0x0))
   t68 = concat(extract<63:8>(v6139), 0x0)
   t69 = concat(extract<63:8>(v6333), (extract<7:0>(v6333) + (((~(v6233) & ~(v6237)) == 1) ? 0x1 : 0x0)))
   t70 = (v6349 & v6177)
   t71 = zext<?>(v6367)
   t72 = (v6368 << 0x38)
   t73 = (v6351 | v6370)
   t74 = (v6405 + v6377)
   t75 = (v6405 + concat(v5520, v5521, v5522, v5523, v5599, v5600, v5601, v5602))
   t76 = (v6419 - v6429)
   t77 = (v6429 + v6395)
   t78 = (v6449 + v6441)
   t79 = (v6459 + v6503)
   t80 = (v7949 >> 0x1e)
   t81 = (v7994 - v7951)
   t82 = (v7951 + v8008)
   t83 = (v8020 - v8012)
   t84 = (v8008 + v8032)
   t85 = (v7996 - v8036)
   t86 = (v8060 - v8012)
   t87 = (v8062 - v8032)
   t88 = (v8090 * v7947)
   t89 = (v8092 - v8012)
   t90 = (v8096 - v8032)
   t91 = (v8112 - v8086)
   t92 = (v8032 + v8012)
   t93 = (v8054 - v8128)
   t94 = (v8136 + v8128)
   t95 = (v8174 + v8193)
   t96 = (v8218 - v8220)
   t97 = (v8238 - v8220)
   t98 = (v8240 - v8232)
   t99 = (v8232 + v8220)
  t100 = (v8232 + v8256)
  t101 = (v8222 - v8262)
  t102 = (v8297 & v8295)
  t103 = (v8308 | v8299)
  t104 = (v8322 * v8315)
  t105 = (v8315 - v8260)
  t106 = (v8324 - v8260)
  t107 = (v8260 + v8256)
  t108 = (v8328 - v8256)
  t109 = (v8336 - v8256)
  t110 = (v8390 - v8386)
  t111 = (v8344 + v8398)
  t112 = (v8270 - v8398)
  t113 = (v8450 + v8434)
  t114 = (v8462 - v8464)
  t115 = (v8480 - v8464)
  t116 = (v8464 + v8476)
  t117 = (v8482 - v8476)
  t118 = (v8466 - v8476)
  t119 = (v8490 + v8514)
  t120 = (v8506 - v8514)
  t121 = (v8579 + v8518)
  t122 = zext<?>(v8593)
  t123 = zext<?>(v8598)
  t124 = (v8606 >> 0x17)
  t125 = zext<?>(v8615)
  t126 = zext<?>(v8618)
  t127 = concat(0x0, ((v8639 == 0) ? 0x1 : 0x0))
  t128 = concat(0x0, (((~(v8654) & ~(v8658)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v8662)
  t130 = zext<?>(v8667)
  t131 = (v8668 << 0x17)
  t132 = zext<?>(v8685)
  t133 = zext<?>(v8688)
  t134 = (v8689 | v8678)
  t135 = zext<?>(v8703)
  t136 = (v8591 >> 0x2e)
  t137 = zext<?>(v8718)
  t138 = zext<?>(v8721)
  t139 = concat(0x0, ((v8741 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v8745)
  t141 = zext<?>(v8748)
  t142 = zext<?>(v8756)
  t143 = zext<?>(v8764)
  t144 = concat(0x0, ((v8785 == 0) ? 0x1 : 0x0))
  t145 = zext<?>(v8789)
  t146 = concat(0x89e54c75189271, (((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((((~(v8654) & ~(v8658)) == 1) ? 0x1 : 0x0) | (((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0)))
  t148 = zext<?>(v8863)
  t149 = zext<?>(v8866)
  t150 = zext<?>(v8875)
  t151 = zext<?>(v8884)
  t152 = (v8696 & v8893)
  t153 = zext<?>(v8902)
  t154 = (v8903 << 0x2e)
  t155 = (v8895 | v8911)
  t156 = (v8925 - v8918)
  t157 = (v8941 - v8918)
  t158 = (v8943 - v8937)
  t159 = (v8961 + v8937)
  t160 = (v8918 + v8965)
  t161 = (v8927 - v8965)
  t162 = (v9009 - v8997)
  t163 = (v9024 + v9016)
  t164 = (v8997 + v9036)
  t165 = (v8981 - v9048)
  t166 = (v9064 - v9040)
  t167 = (v9100 + v9080)
  t168 = -(v9160)
  t169 = (v9194 * v9196)
  t170 = (v9198 + v9180)
  t171 = (v9180 + v9196)
  t172 = (v9230 - v9226)
  t173 = (v9164 + v9238)
  t174 = (v9172 - v9238)
  t175 = (v9290 + v9274)
  t176 = (v9493 - v9462)
  t177 = (v9495 - v9489)
  t178 = (v9513 + v9511)
  t179 = (v9523 - v9525)
  t180 = (v9548 + v9525)
  t181 = (v9583 + v9535)
  t182 = concat(extract<63:8>(v9525), 0x0)
  t183 = (v9766 - v9196)
  t184 = (v9196 + v9790)
  t185 = (v9804 - v9794)
  t186 = (v9819 + v9811)
  t187 = (v9794 + v9829)
  t188 = (v9829 + v9790)
  t189 = (v9849 - v9841)
  t190 = (v9560 & v9859)
  t191 = (v9887 | v9861)
  t192 = (v9911 * v9894)
  t193 = (v9894 - v9833)
  t194 = (v9913 - v9833)
  t195 = (v9947 - v9935)
  t196 = (v9955 + v9833)
  t197 = (v9903 - v9955)
  t198 = (v10003 + v9985)
  t199 = (v10646 - v10515)
  t200 = (v10705 ^ v10703)
  t201 = (v10707 * v10703)
  t202 = (v10718 >> 0x3c)
  t203 = (v10727 >> 0x20)
  t204 = (v10729 >> (zext<64>(extract<7:0>(v10720)) & 0x3f))
  t205 = (v10736 ^ v10714)
  t206 = (v10763 ^ v10761)
  t207 = (v10765 * v10761)
  t208 = (v10776 >> 0x3c)
  t209 = (v10785 >> 0x20)
  t210 = (v10787 >> (zext<64>(extract<7:0>(v10778)) & 0x3f))
  t211 = (v10743 * v10703)
  t212 = (v10794 ^ v10772)
  t213 = (v10805 * v10761)
  t214 = (v10801 ^ v10812)
  t215 = (v10825 ^ v10823)
  t216 = (v10838 * v10823)
  t217 = (v10849 >> 0x3c)
  t218 = (v10858 >> 0x20)
  t219 = (v10860 >> (zext<64>(extract<7:0>(v10851)) & 0x3f))
  t220 = (v10874 ^ v10816)
  t221 = (v10867 ^ v10845)
  t222 = (v10883 * v10823)
  t223 = (v10890 ^ v10812)
  t224 = (v10914 ^ v10894)
  t225 = (v10916 | v10876)
  t226 = concat(0x0, ((v10944 == 1) ? 0x1 : 0x0))
  t227 = (v10660 ^ v10948)
  t228 = (v10950 * v10948)
  t229 = (v10961 >> 0x3c)
  t230 = (v10970 >> 0x20)
  t231 = (v10972 >> (zext<64>(extract<7:0>(v10963)) & 0x3f))
  t232 = (v10979 ^ v10957)
  t233 = (v10986 * v10948)
  t234 = (v10993 ^ v10901)
  t235 = concat(0x0, ((v11012 == 1) ? 0x1 : 0x0))
  t236 = zext<?>(v11018)
  t237 = (v10695 * v11019)
  t238 = (v11036 + v11044)
  t239 = (v11108 * v11048)
  t240 = (v11135 + v11143)
  t241 = (v11219 * v11048)
  t242 = (v11246 + v11254)
  t243 = (v11316 * v11048)
  t244 = (v11343 + v11351)
  t245 = (v11475 ^ v11471)
  t246 = (v11477 * v11471)
  t247 = (v11488 >> 0x3c)
  t248 = (v11497 >> 0x20)
  t249 = (v11499 >> (zext<64>(extract<7:0>(v11490)) & 0x3f))
  t250 = (v11515 ^ v11513)
  t251 = (v11517 * v11513)
  t252 = (v11528 >> 0x3c)
  t253 = (v11537 >> 0x20)
  t254 = (v11539 >> (zext<64>(extract<7:0>(v11530)) & 0x3f))
  t255 = (v11506 ^ v11484)
  t256 = (v11553 * v11471)
  t257 = (v11546 ^ v11524)
  t258 = (v11564 * v11513)
  t259 = (v11577 ^ v11575)
  t260 = (v11579 * v11575)
  t261 = (v11590 >> 0x3c)
  t262 = (v11599 >> 0x20)
  t263 = (v11601 >> (zext<64>(extract<7:0>(v11592)) & 0x3f))
  t264 = (v11608 ^ v11586)
  t265 = (v11615 * v11575)
  t266 = (v11622 ^ v11571)
  t267 = (v11635 ^ v11633)
  t268 = (v11637 * v11633)
  t269 = (v11648 >> 0x3c)
  t270 = (v11657 >> 0x20)
  t271 = (v11659 >> (zext<64>(extract<7:0>(v11650)) & 0x3f))
  t272 = (v11673 ^ v11626)
  t273 = (v11666 ^ v11644)
  t274 = (v11682 * v11633)
  t275 = (v11689 ^ v11571)
  t276 = (v11700 ^ v11693)
  t277 = (v11560 ^ v11571)
  t278 = (v11727 + v11709)
  t279 = (v11702 | v11675)
  t280 = concat(0x0, ((v11749 == 1) ? 0x1 : 0x0))
  t281 = (v11473 ^ v11753)
  t282 = (v11755 * v11753)
  t283 = (v11766 >> 0x3c)
  t284 = (v11775 >> 0x20)
  t285 = (v11777 >> (zext<64>(extract<7:0>(v11768)) & 0x3f))
  t286 = (v11784 ^ v11762)
  t287 = (v11791 * v11753)
  t288 = (v11798 ^ v11571)
  t289 = concat(0x0, ((v11824 == 1) ? 0x1 : 0x0))
  t290 = (v11832 ^ v11828)
  t291 = (v11834 * v11828)
  t292 = (v11845 >> 0x3c)
  t293 = (v11854 >> 0x20)
  t294 = (v11856 >> (zext<64>(extract<7:0>(v11847)) & 0x3f))
  t295 = zext<?>(v11870)
  t296 = (v11863 ^ v11841)
  t297 = (v11880 * v11828)
  t298 = (v11893 ^ v11891)
  t299 = (v11895 * v11891)
  t300 = (v11906 >> 0x3c)
  t301 = (v11915 >> 0x20)
  t302 = (v11917 >> (zext<64>(extract<7:0>(v11908)) & 0x3f))
  t303 = (v11924 ^ v11902)
  t304 = (v11931 * v11891)
  t305 = (v11887 ^ v11938)
  t306 = (v11951 ^ v11949)
  t307 = (v11953 * v11949)
  t308 = (v11964 >> 0x3c)
  t309 = (v11973 >> 0x20)
  t310 = (v11975 >> (zext<64>(extract<7:0>(v11966)) & 0x3f))
  t311 = (v11989 ^ v11942)
  t312 = (v11982 ^ v11960)
  t313 = (v11998 * v11949)
  t314 = (v12005 ^ v11938)
  t315 = (v11830 ^ v12016)
  t316 = (v12018 * v12016)
  t317 = (v12029 >> 0x3c)
  t318 = (v12038 >> 0x20)
  t319 = (v12040 >> (zext<64>(extract<7:0>(v12031)) & 0x3f))
  t320 = (v12054 ^ v12009)
  t321 = (v12056 | v11991)
  t322 = (v12047 ^ v12025)
  t323 = (v12070 * v12016)
  t324 = (v12077 ^ v11938)
  t325 = (v12088 ^ v12081)
  t326 = (v11729 * v11878)
  t327 = (v12132 - v12097)
  t328 = (v12090 | v12063)
  t329 = concat(0x0, ((v12158 == 1) ? 0x1 : 0x0))
  t330 = (v12202 ^ v12198)
  t331 = (v12204 * v12198)
  t332 = (v12215 >> 0x3c)
  t333 = (v12224 >> 0x20)
  t334 = (v12226 >> (zext<64>(extract<7:0>(v12217)) & 0x3f))
  t335 = zext<?>(v12240)
  t336 = (v12233 ^ v12211)
  t337 = (v12257 * v12198)
  t338 = (v12264 ^ v10812)
  t339 = (v12286 - v12097)
  t340 = (v12304 + v12296)
  t341 = (v12097 + v10378)
  t342 = (v12330 + v12322)
  t343 = (v12427 * v12391)
  t344 = -(v12429)
  t345 = (v12391 - v12429)
  t346 = (v12512 - v12514)
  t347 = zext<?>(v12639)
  t348 = (v12616 * v12665)
  t349 = (v12595 & v12708)
  t350 = (v12582 >> 0x23)
  t351 = zext<?>(v12742)
  t352 = zext<?>(v12758)
  t353 = zext<?>(v12782)
  t354 = (v12783 << 0x23)
  t355 = (v12805 - v12798)
  t356 = (v12807 * v12425)
  t357 = (v12815 + v12798)
  t358 = zext<?>(v12842)
  t359 = zext<?>(v12850)
  t360 = zext<?>(v12865)
  t361 = zext<?>(v12868)
  t362 = zext<?>(v12876)
  t363 = (v12840 >> 0x15)
  t364 = zext<?>(v12909)
  t365 = zext<?>(v12912)
  t366 = zext<?>(v12920)
  t367 = zext<?>(v12923)
  t368 = concat(0x0, (((~(v12957) & ~(v12961)) == 1) ? 0x1 : 0x0))
  t369 = zext<?>(v12990)
  t370 = (v12991 << 0x15)
  t371 = zext<?>(v13015)
  t372 = zext<?>(v13023)
  t373 = (v13051 >> 0x2a)
  t374 = zext<?>(v13060)
  t375 = zext<?>(v13063)
  t376 = zext<?>(v13078)
  t377 = zext<?>(v13081)
  t378 = concat(0x0, (((~(v13179) & ~(v13183)) == 1) ? 0x1 : 0x0))
  t379 = zext<?>(v13187)
  t380 = zext<?>(v13190)
  t381 = zext<?>(v13199)
  t382 = concat(0x0, ((v13220 == 1) ? 0x1 : 0x0))
  t383 = (v13224 & v13008)
  t384 = zext<?>(v13233)
  t385 = zext<?>(v13236)
  t386 = zext<?>(v13244)
  t387 = zext<?>(v13262)
  t388 = zext<?>(v13278)
  t389 = zext<?>(v13287)
  t390 = (v13279 << 0x2a)
  t391 = (v13226 | v13295)
  t392 = (v13309 >> 0x3f)
  t393 = zext<?>(v13325)
  t394 = concat(extract<63:8>(v13326), extract<7:0>(v13311))
  t395 = concat(extract<63:8>(v13335), (extract<7:0>(v13335) ^ extract<7:0>(v13311)))
  t396 = concat(extract<63:8>(v13326), 0x0)
  t397 = concat(0x0, (extract<7:0>(v13335) ^ extract<7:0>(v13311)))
  t398 = concat(extract<63:8>(v13460), (((~(v13413) & ~(v13417)) == 1) ? 0x1 : 0x0))
  t399 = concat(0x0, (((v13220 == 1) ? 0x1 : 0x0) & (((~(v12957) & ~(v12961)) == 1) ? 0x1 : 0x0)))
  t400 = concat(0x0, ((((~(v13179) & ~(v13183)) == 1) ? 0x1 : 0x0) | (((v13220 == 1) ? 0x1 : 0x0) & (((~(v12957) & ~(v12961)) == 1) ? 0x1 : 0x0))))
  t401 = zext<?>(v13489)
  t402 = zext<?>(v13498)
  t403 = concat(extract<63:8>(v13326), ((v13512 == 1) ? 0x1 : 0x0))
  t404 = concat(extract<63:8>(v13326), (((v13512 == 1) ? 0x1 : 0x0) & ((((~(v13179) & ~(v13183)) == 1) ? 0x1 : 0x0) | (((v13220 == 1) ? 0x1 : 0x0) & (((~(v12957) & ~(v12961)) == 1) ? 0x1 : 0x0)))))
  t405 = concat(extract<63:8>(v13326), ((((v13512 == 1) ? 0x1 : 0x0) & ((((~(v13179) & ~(v13183)) == 1) ? 0x1 : 0x0) | (((v13220 == 1) ? 0x1 : 0x0) & (((~(v12957) & ~(v12961)) == 1) ? 0x1 : 0x0)))) | (((~(v13413) & ~(v13417)) == 1) ? 0x1 : 0x0)))
  t406 = concat(extract<63:8>(v13326), (((((v13512 == 1) ? 0x1 : 0x0) & ((((~(v13179) & ~(v13183)) == 1) ? 0x1 : 0x0) | (((v13220 == 1) ? 0x1 : 0x0) & (((~(v12957) & ~(v12961)) == 1) ? 0x1 : 0x0)))) | (((~(v13413) & ~(v13417)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v13335) ^ extract<7:0>(v13311))))
  t407 = zext<?>(v13538)
  t408 = (v13539 << 0x3f)
  t409 = ((extract<0:0>((v13302 >> 0x3f)) == 0) ? v13302 : (v13302 & (v13302 - 0x8000000000000000)))
  t410 = (v13549 | v13541)
  t411 = (v13558 * v10576)
  t412 = (v13575 - v13551)
  t413 = (v13585 + v13551)
  t414 = (v13551 - v13597)
  t415 = (v13560 - v13597)
  t416 = (v13678 * v13666)
  t417 = (v13723 * v12665)
  t418 = (v13756 - v13754)
  t419 = (v13766 + v13758)
  t420 = (v13754 + v10378)
  t421 = (v13786 + v13784)
  t422 = (v13819 * v13674)
  t423 = (v13825 * v13674)
  t424 = (v13831 + v13827)
  t425 = (v13853 + v13845)
  t426 = (v13821 + v10574)
  t427 = (v13883 + v13421)
  t428 = (v13899 + v13891)
  t429 = (v14075 * v14073)
  t430 = (v14081 >> 0x20)
  t431 = (v14090 >> 0x3c)
  t432 = (v14083 >> (zext<64>(extract<7:0>(v14092)) & 0x3f))
  t433 = (v14099 ^ v14077)
  t434 = (v14108 * v14073)
  t435 = (v14115 ^ v14069)
  t436 = (v14071 << 0x30)
  t437 = (v14126 | v13965)
  t438 = (v14140 * v14119)
  t439 = -(v14142)
  t440 = (v14158 * v14119)
  t441 = (v14164 ^ v14069)
  t442 = (v14166 ^ v14160)
  t443 = (v14180 * v14119)
  t444 = (v14186 - v14182)
  t445 = extract<63:56>(v2048)
  t446 = extract<55:48>(v2048)
  t447 = extract<47:40>(v2048)
  t448 = extract<39:32>(v2048)
  t449 = extract<31:24>(v2048)
  t450 = extract<23:16>(v2048)
  t451 = extract<15:8>(v2048)
  t452 = extract<63:56>(v2050)
  t453 = extract<55:48>(v2050)
  t454 = extract<47:40>(v2050)
  t455 = extract<39:32>(v2050)
  t456 = extract<31:24>(v2050)
  t457 = extract<23:16>(v2050)
  t458 = extract<15:8>(v2050)
  t459 = extract<63:56>(v2054)
  t460 = extract<55:48>(v2054)
  t461 = extract<47:40>(v2054)
  t462 = extract<39:32>(v2054)
  t463 = extract<31:24>(v2054)
  t464 = extract<23:16>(v2054)
  t465 = extract<15:8>(v2054)
  t466 = extract<63:56>(v2058)
  t467 = extract<55:48>(v2058)
  t468 = extract<47:40>(v2058)
  t469 = extract<39:32>(v2058)
  t470 = extract<31:24>(v2058)
  t471 = extract<23:16>(v2058)
  t472 = extract<15:8>(v2058)
  t473 = extract<63:56>(v2056)
  t474 = extract<55:48>(v2056)
  t475 = extract<47:40>(v2056)
  t476 = extract<39:32>(v2056)
  t477 = extract<31:24>(v2056)
  t478 = extract<23:16>(v2056)
  t479 = extract<15:8>(v2056)
  t480 = extract<63:56>(v2051)
  t481 = extract<55:48>(v2051)
  t482 = extract<47:40>(v2051)
  t483 = extract<39:32>(v2051)
  t484 = extract<31:24>(v2051)
  t485 = extract<23:16>(v2051)
  t486 = extract<15:8>(v2051)
  t487 = extract<63:56>(v2053)
  t488 = extract<55:48>(v2053)
  t489 = extract<47:40>(v2053)
  t490 = extract<39:32>(v2053)
  t491 = extract<31:24>(v2053)
  t492 = extract<23:16>(v2053)
  t493 = extract<15:8>(v2053)
  t494 = extract<63:56>(v2055)
  t495 = extract<55:48>(v2055)
  t496 = extract<47:40>(v2055)
  t497 = extract<39:32>(v2055)
  t498 = extract<31:24>(v2055)
  t499 = extract<23:16>(v2055)
  t500 = extract<15:8>(v2055)
  t501 = extract<63:56>(v2057)
  t502 = extract<55:48>(v2057)
  t503 = extract<47:40>(v2057)
  t504 = extract<39:32>(v2057)
  t505 = extract<31:24>(v2057)
  t506 = extract<23:16>(v2057)
  t507 = extract<15:8>(v2057)
  t508 = extract<63:56>(v2403)
  t509 = extract<55:48>(v2403)
  t510 = extract<47:40>(v2403)
  t511 = extract<39:32>(v2403)
  t512 = extract<31:24>(v2403)
  t513 = extract<23:16>(v2403)
  t514 = extract<15:8>(v2403)
  t515 = extract<63:56>(v2059)
  t516 = extract<55:48>(v2059)
  t517 = extract<47:40>(v2059)
  t518 = extract<39:32>(v2059)
  t519 = extract<31:24>(v2059)
  t520 = extract<23:16>(v2059)
  t521 = extract<15:8>(v2059)
  t522 = extract<63:56>(v2049)
  t523 = extract<55:48>(v2049)
  t524 = extract<47:40>(v2049)
  t525 = extract<39:32>(v2049)
  t526 = extract<31:24>(v2049)
  t527 = extract<23:16>(v2049)
  t528 = extract<15:8>(v2049)
  t529 = extract<63:56>(v3012)
  t530 = extract<55:48>(v3012)
  t531 = extract<47:40>(v3012)
  t532 = extract<39:32>(v3012)
  t533 = extract<31:24>(v3012)
  t534 = extract<23:16>(v3012)
  t535 = extract<15:8>(v3012)
  t536 = extract<63:56>(v3106)
  t537 = extract<55:48>(v3106)
  t538 = extract<47:40>(v3106)
  t539 = extract<39:32>(v3106)
  t540 = extract<31:24>(v3106)
  t541 = extract<23:16>(v3106)
  t542 = extract<15:8>(v3106)
  t543 = extract<63:56>(v3119)
  t544 = extract<55:48>(v3119)
  t545 = extract<47:40>(v3119)
  t546 = extract<39:32>(v3119)
  t547 = extract<31:24>(v3119)
  t548 = extract<23:16>(v3119)
  t549 = extract<15:8>(v3119)
  t550 = extract<63:56>(v3132)
  t551 = extract<55:48>(v3132)
  t552 = extract<47:40>(v3132)
  t553 = extract<39:32>(v3132)
  t554 = extract<31:24>(v3132)
  t555 = extract<23:16>(v3132)
  t556 = extract<15:8>(v3132)
  t557 = extract<63:56>(v3145)
  t558 = extract<55:48>(v3145)
  t559 = extract<47:40>(v3145)
  t560 = extract<39:32>(v3145)
  t561 = extract<31:24>(v3145)
  t562 = extract<23:16>(v3145)
  t563 = extract<15:8>(v3145)
  t564 = extract<63:56>(v3184)
  t565 = extract<55:48>(v3184)
  t566 = extract<47:40>(v3184)
  t567 = extract<39:32>(v3184)
  t568 = extract<31:24>(v3184)
  t569 = extract<23:16>(v3184)
  t570 = extract<15:8>(v3184)
  t571 = extract<63:56>(v3210)
  t572 = extract<55:48>(v3210)
  t573 = extract<47:40>(v3210)
  t574 = extract<39:32>(v3210)
  t575 = extract<31:24>(v3210)
  t576 = extract<23:16>(v3210)
  t577 = extract<15:8>(v3210)
  t578 = extract<63:56>(v3223)
  t579 = extract<55:48>(v3223)
  t580 = extract<47:40>(v3223)
  t581 = extract<39:32>(v3223)
  t582 = extract<31:24>(v3223)
  t583 = extract<23:16>(v3223)
  t584 = extract<15:8>(v3223)
  t585 = extract<63:56>(v3262)
  t586 = extract<55:48>(v3262)
  t587 = extract<47:40>(v3262)
  t588 = extract<39:32>(v3262)
  t589 = extract<31:24>(v3262)
  t590 = extract<23:16>(v3262)
  t591 = extract<15:8>(v3262)
  t592 = extract<63:56>(v3025)
  t593 = extract<55:48>(v3025)
  t594 = extract<47:40>(v3025)
  t595 = extract<39:32>(v3025)
  t596 = extract<31:24>(v3025)
  t597 = extract<23:16>(v3025)
  t598 = extract<15:8>(v3025)
  t599 = extract<31:0>(v3298)
  t600 = extract<63:56>(v4083)
  t601 = extract<55:48>(v4083)
  t602 = extract<47:40>(v4083)
  t603 = extract<39:32>(v4083)
  t604 = extract<31:24>(v4083)
  t605 = extract<23:16>(v4083)
  t606 = extract<15:8>(v4083)
  t607 = (v4384 - 0x18)
  t608 = extract<31:0>(v4360)
  t609 = (v4399 + zext<?>(v4393))
  t610 = (v4612 - 0x20)
  t611 = (extract<31:0>(v4360) + zext<?>(v4621))
  t612 = extract<63:56>(v5136)
  t613 = extract<55:48>(v5136)
  t614 = extract<47:40>(v5136)
  t615 = extract<39:32>(v5136)
  t616 = extract<31:24>(v5136)
  t617 = extract<23:16>(v5136)
  t618 = extract<15:8>(v5136)
  t619 = extract<63:56>(v5511)
  t620 = extract<55:48>(v5511)
  t621 = extract<47:40>(v5511)
  t622 = extract<39:32>(v5511)
  t623 = extract<31:24>(v5511)
  t624 = extract<23:16>(v5511)
  t625 = extract<15:8>(v5511)
  t626 = (v5620 - 0x8)
  t627 = (extract<31:0>(v5627) + zext<?>(v5636))
  t628 = extract<63:56>(v5658)
  t629 = extract<55:48>(v5658)
  t630 = extract<47:40>(v5658)
  t631 = extract<39:32>(v5658)
  t632 = extract<31:24>(v5658)
  t633 = extract<23:16>(v5658)
  t634 = extract<15:8>(v5658)
  t635 = extract<63:56>(v5686)
  t636 = extract<55:48>(v5686)
  t637 = extract<47:40>(v5686)
  t638 = extract<39:32>(v5686)
  t639 = extract<31:24>(v5686)
  t640 = extract<23:16>(v5686)
  t641 = extract<15:8>(v5686)
  t642 = extract<31:0>(v5970)
  t643 = (v6038 & 0xfffffff)
  t644 = (v5987 & 0xfffffff)
  t645 = extract<31:0>(v6067)
  t646 = (extract<31:0>(v6067) & 0xfffffff)
  t647 = (v6083 & 0xfffffff)
  t648 = (0xfffffff & v6083)
  t649 = (v6086 - v6138)
  t650 = (extract<7:0>(v6333) + (((~(v6233) & ~(v6237)) == 1) ? 0x1 : 0x0))
  t651 = zext<?>(v6366)
  t652 = extract<63:56>(v6377)
  t653 = extract<55:48>(v6377)
  t654 = extract<47:40>(v6377)
  t655 = extract<39:32>(v6377)
  t656 = extract<31:24>(v6377)
  t657 = extract<23:16>(v6377)
  t658 = extract<15:8>(v6377)
  t659 = extract<63:56>(v6507)
  t660 = extract<55:48>(v6507)
  t661 = extract<47:40>(v6507)
  t662 = extract<39:32>(v6507)
  t663 = extract<31:24>(v6507)
  t664 = extract<23:16>(v6507)
  t665 = extract<15:8>(v6507)
  t666 = extract<63:56>(v7804)
  t667 = extract<55:48>(v7804)
  t668 = extract<47:40>(v7804)
  t669 = extract<39:32>(v7804)
  t670 = extract<31:24>(v7804)
  t671 = extract<23:16>(v7804)
  t672 = extract<15:8>(v7804)
  t673 = extract<31:0>(v8591)
  t674 = (v8593 & 0x7fffff)
  t675 = extract<31:0>((0xffffffffffffffff + v8591))
  t676 = (v8615 & 0x7fffff)
  t677 = (v8618 - 0x7fffff)
  t678 = (v8598 - v8618)
  t679 = extract<31:0>((v8608 + v8643))
  t680 = (v8662 - extract<31:0>(v8660))
  t681 = (v8685 & 0x7fffff)
  t682 = (v8667 & 0x7fffff)
  t683 = extract<31:0>(v8711)
  t684 = (v8718 | 0x3)
  t685 = (v8662 & 0x7fffff)
  t686 = (v8745 - 0x1)
  t687 = (extract<31:0>(v8743) & extract<31:0>(v8643))
  t688 = (v8748 & 0x7fffff)
  t689 = (v8764 - 0x7fffff)
  t690 = (extract<31:0>(v8787) | v8756)
  t691 = (v8703 - v8764)
  t692 = extract<63:56>(v8208)
  t693 = extract<55:48>(v8208)
  t694 = extract<47:40>(v8208)
  t695 = extract<39:32>(v8208)
  t696 = extract<31:24>(v8208)
  t697 = extract<23:16>(v8208)
  t698 = extract<15:8>(v8208)
  t699 = extract<63:56>(v8454)
  t700 = extract<55:48>(v8454)
  t701 = extract<47:40>(v8454)
  t702 = extract<39:32>(v8454)
  t703 = extract<31:24>(v8454)
  t704 = extract<23:16>(v8454)
  t705 = extract<15:8>(v8454)
  t706 = extract<63:56>(v8583)
  t707 = extract<55:48>(v8583)
  t708 = extract<47:40>(v8583)
  t709 = extract<39:32>(v8583)
  t710 = extract<31:24>(v8583)
  t711 = extract<23:16>(v8583)
  t712 = extract<15:8>(v8583)
  t713 = ((((~(v8654) & ~(v8658)) == 1) ? 0x1 : 0x0) | (((~(v8799) & ~(v8803)) == 1) ? 0x1 : 0x0))
  t714 = zext<?>(v8862)
  t715 = (v8863 + v8721)
  t716 = (v8789 + extract<31:0>(v8711))
  t717 = (v8875 - v8866)
  t718 = (v8884 + 0x3)
  t719 = extract<63:56>(v9104)
  t720 = extract<55:48>(v9104)
  t721 = extract<47:40>(v9104)
  t722 = extract<39:32>(v9104)
  t723 = extract<31:24>(v9104)
  t724 = extract<23:16>(v9104)
  t725 = extract<15:8>(v9104)
  t726 = extract<63:56>(v9294)
  t727 = extract<55:48>(v9294)
  t728 = extract<47:40>(v9294)
  t729 = extract<39:32>(v9294)
  t730 = extract<31:24>(v9294)
  t731 = extract<23:16>(v9294)
  t732 = extract<15:8>(v9294)
  t733 = extract<63:56>(v9552)
  t734 = extract<55:48>(v9552)
  t735 = extract<47:40>(v9552)
  t736 = extract<39:32>(v9552)
  t737 = extract<31:24>(v9552)
  t738 = extract<23:16>(v9552)
  t739 = extract<15:8>(v9552)
  t740 = extract<63:56>(v9591)
  t741 = extract<55:48>(v9591)
  t742 = extract<47:40>(v9591)
  t743 = extract<39:32>(v9591)
  t744 = extract<31:24>(v9591)
  t745 = extract<23:16>(v9591)
  t746 = extract<15:8>(v9591)
  t747 = extract<63:56>(v10007)
  t748 = extract<55:48>(v10007)
  t749 = extract<47:40>(v10007)
  t750 = extract<39:32>(v10007)
  t751 = extract<31:24>(v10007)
  t752 = extract<23:16>(v10007)
  t753 = extract<15:8>(v10007)
  t754 = extract<63:56>(v10351)
  t755 = extract<55:48>(v10351)
  t756 = extract<47:40>(v10351)
  t757 = extract<39:32>(v10351)
  t758 = extract<31:24>(v10351)
  t759 = extract<23:16>(v10351)
  t760 = extract<15:8>(v10351)
  t761 = extract<63:56>(v10391)
  t762 = extract<55:48>(v10391)
  t763 = extract<47:40>(v10391)
  t764 = extract<39:32>(v10391)
  t765 = extract<31:24>(v10391)
  t766 = extract<23:16>(v10391)
  t767 = extract<15:8>(v10391)
  t768 = extract<63:56>(v10404)
  t769 = extract<55:48>(v10404)
  t770 = extract<47:40>(v10404)
  t771 = extract<39:32>(v10404)
  t772 = extract<31:24>(v10404)
  t773 = extract<23:16>(v10404)
  t774 = extract<15:8>(v10404)
  t775 = extract<63:56>(v10419)
  t776 = extract<55:48>(v10419)
  t777 = extract<47:40>(v10419)
  t778 = extract<39:32>(v10419)
  t779 = extract<31:24>(v10419)
  t780 = extract<23:16>(v10419)
  t781 = extract<15:8>(v10419)
  t782 = extract<63:56>(v10548)
  t783 = extract<55:48>(v10548)
  t784 = extract<47:40>(v10548)
  t785 = extract<39:32>(v10548)
  t786 = extract<31:24>(v10548)
  t787 = extract<23:16>(v10548)
  t788 = extract<15:8>(v10548)
  t789 = extract<63:56>(v10576)
  t790 = extract<55:48>(v10576)
  t791 = extract<47:40>(v10576)
  t792 = extract<39:32>(v10576)
  t793 = extract<31:24>(v10576)
  t794 = extract<23:16>(v10576)
  t795 = extract<15:8>(v10576)
  t796 = extract<63:56>(v10589)
  t797 = extract<55:48>(v10589)
  t798 = extract<47:40>(v10589)
  t799 = extract<39:32>(v10589)
  t800 = extract<31:24>(v10589)
  t801 = extract<23:16>(v10589)
  t802 = extract<15:8>(v10589)
  t803 = extract<63:56>(v10602)
  t804 = extract<55:48>(v10602)
  t805 = extract<47:40>(v10602)
  t806 = extract<39:32>(v10602)
  t807 = extract<31:24>(v10602)
  t808 = extract<23:16>(v10602)
  t809 = extract<15:8>(v10602)
  t810 = extract<63:56>(v10615)
  t811 = extract<55:48>(v10615)
  t812 = extract<47:40>(v10615)
  t813 = extract<39:32>(v10615)
  t814 = extract<31:24>(v10615)
  t815 = extract<23:16>(v10615)
  t816 = extract<15:8>(v10615)
  t817 = extract<63:56>(v10628)
  t818 = extract<55:48>(v10628)
  t819 = extract<47:40>(v10628)
  t820 = extract<39:32>(v10628)
  t821 = extract<31:24>(v10628)
  t822 = extract<23:16>(v10628)
  t823 = extract<15:8>(v10628)
  t824 = extract<63:56>(v10660)
  t825 = extract<55:48>(v10660)
  t826 = extract<47:40>(v10660)
  t827 = extract<39:32>(v10660)
  t828 = extract<31:24>(v10660)
  t829 = extract<23:16>(v10660)
  t830 = extract<15:8>(v10660)
  t831 = extract<63:56>(v10812)
  t832 = extract<55:48>(v10812)
  t833 = extract<47:40>(v10812)
  t834 = extract<39:32>(v10812)
  t835 = extract<31:24>(v10812)
  t836 = extract<23:16>(v10812)
  t837 = extract<15:8>(v10812)
  t838 = (v10997 - v11004)
  t839 = (extract<31:0>(v11016) & extract<31:0>(v10946))
  t840 = extract<63:56>(v11048)
  t841 = extract<55:48>(v11048)
  t842 = extract<47:40>(v11048)
  t843 = extract<39:32>(v11048)
  t844 = extract<31:24>(v11018)
  t845 = extract<23:16>(v11018)
  t846 = extract<15:8>(v11018)
  t847 = extract<63:56>(v11709)
  t848 = extract<55:48>(v11709)
  t849 = extract<47:40>(v11709)
  t850 = extract<39:32>(v11709)
  t851 = extract<31:24>(v11709)
  t852 = extract<23:16>(v11709)
  t853 = extract<15:8>(v11709)
  t854 = (v11802 - v11809)
  t855 = (extract<31:0>(v11826) & extract<31:0>(v11751))
  t856 = (extract<31:0>(v12196) | v11018)
  t857 = extract<63:56>(v12268)
  t858 = extract<55:48>(v12268)
  t859 = extract<47:40>(v12268)
  t860 = extract<39:32>(v12268)
  t861 = extract<31:24>(v12268)
  t862 = extract<23:16>(v12268)
  t863 = extract<15:8>(v12268)
  t864 = extract<63:56>(v12344)
  t865 = extract<55:48>(v12344)
  t866 = extract<47:40>(v12344)
  t867 = extract<39:32>(v12344)
  t868 = extract<31:24>(v12344)
  t869 = extract<23:16>(v12344)
  t870 = extract<15:8>(v12344)
  t871 = extract<63:56>(v12493)
  t872 = extract<55:48>(v12493)
  t873 = extract<47:40>(v12493)
  t874 = extract<39:32>(v12493)
  t875 = extract<31:24>(v12493)
  t876 = extract<23:16>(v12493)
  t877 = extract<15:8>(v12493)
  t878 = extract<63:56>(v12561)
  t879 = extract<55:48>(v12561)
  t880 = extract<47:40>(v12561)
  t881 = extract<39:32>(v12561)
  t882 = extract<31:24>(v12561)
  t883 = extract<23:16>(v12561)
  t884 = extract<15:8>(v12561)
  t885 = extract<63:56>(v12425)
  t886 = extract<55:48>(v12425)
  t887 = extract<47:40>(v12425)
  t888 = extract<39:32>(v12425)
  t889 = extract<31:24>(v11870)
  t890 = extract<23:16>(v11870)
  t891 = extract<15:8>(v11870)
  t892 = (v11870 & 0x25)
  t893 = extract<63:56>(v12665)
  t894 = extract<55:48>(v12665)
  t895 = extract<47:40>(v12665)
  t896 = extract<39:32>(v12665)
  t897 = extract<31:24>(v12639)
  t898 = extract<23:16>(v12639)
  t899 = extract<15:8>(v12639)
  t900 = extract<63:56>(v12687)
  t901 = extract<55:48>(v12687)
  t902 = extract<47:40>(v12687)
  t903 = extract<39:32>(v12687)
  t904 = extract<31:24>(v12687)
  t905 = extract<23:16>(v12687)
  t906 = extract<15:8>(v12687)
  t907 = extract<31:0>(v12724)
  t908 = (extract<31:0>(v12724) + zext<?>(v12752))
  t909 = (v12758 - (v12742 + zext<?>(v12776)))
  t910 = extract<63:56>(v12819)
  t911 = extract<55:48>(v12819)
  t912 = extract<47:40>(v12819)
  t913 = extract<39:32>(v12819)
  t914 = extract<31:24>(v12819)
  t915 = extract<23:16>(v12819)
  t916 = extract<15:8>(v12819)
  t917 = extract<31:0>(v12840)
  t918 = (v12865 & 0x1fffff)
  t919 = (v12850 & 0x1fffff)
  t920 = extract<31:0>(v12902)
  t921 = (v12909 & 0x1fffff)
  t922 = -(v12876)
  t923 = (((~(v12957) & ~(v12961)) == 1) ? 0x1 : 0x0)
  t924 = extract<31:0>(v12963)
  t925 = -(extract<31:0>(v12963))
  t926 = (v12920 & 0x1fffff)
  t927 = (v12990 & 0x1fffff)
  t928 = extract<31:0>(v13053)
  t929 = (v13060 & 0x1fffff)
  t930 = extract<31:24>(v13063)
  t931 = extract<23:16>(v13063)
  t932 = extract<15:8>(v13063)
  t933 = extract<7:0>(v13063)
  t934 = (v13023 - v13015)
  t935 = (v12923 + v13187)
  t936 = -(v13190)
  t937 = (v13199 & 0x1fffff)
  t938 = extract<31:0>(v13222)
  t939 = (v13233 & v13187)
  t940 = (v13236 | extract<31:0>(v13185))
  t941 = (v13078 & 0x1fffff)
  t942 = -(v13244)
  t943 = (0x1fffff & v13278)
  t944 = extract<31:0>(v13311)
  t945 = (v13287 - v13262)
  t946 = extract<63:56>(v13421)
  t947 = extract<55:48>(v13421)
  t948 = extract<47:40>(v13421)
  t949 = extract<39:32>(v13421)
  t950 = extract<31:24>(v13421)
  t951 = extract<23:16>(v13421)
  t952 = extract<15:8>(v13421)
  t953 = extract<63:56>(v13434)
  t954 = extract<55:48>(v13434)
  t955 = extract<47:40>(v13434)
  t956 = extract<39:32>(v13434)
  t957 = extract<31:24>(v13434)
  t958 = extract<23:16>(v13434)
  t959 = extract<15:8>(v13434)
  t960 = extract<63:56>(v13447)
  t961 = extract<55:48>(v13447)
  t962 = extract<47:40>(v13447)
  t963 = extract<39:32>(v13447)
  t964 = extract<31:24>(v13447)
  t965 = extract<23:16>(v13447)
  t966 = extract<15:8>(v13447)
  t967 = extract<63:56>(v13460)
  t968 = extract<55:48>(v13460)
  t969 = extract<47:40>(v13460)
  t970 = extract<39:32>(v13460)
  t971 = extract<31:24>(v13460)
  t972 = extract<23:16>(v13460)
  t973 = extract<15:8>(v13460)
  t974 = (v13244 + v13081)
  t975 = -(v13489)
  t976 = (v13498 & 0x1fffff)
  t977 = (((((v13512 == 1) ? 0x1 : 0x0) & ((((~(v13179) & ~(v13183)) == 1) ? 0x1 : 0x0) | (((v13220 == 1) ? 0x1 : 0x0) & (((~(v12957) & ~(v12961)) == 1) ? 0x1 : 0x0)))) | (((~(v13413) & ~(v13417)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v13335) ^ extract<7:0>(v13311)))
  t978 = zext<?>(v13537)
  t979 = extract<63:56>(v13643)
  t980 = extract<55:48>(v13643)
  t981 = extract<47:40>(v13643)
  t982 = extract<39:32>(v13643)
  t983 = extract<31:24>(v13643)
  t984 = extract<23:16>(v13643)
  t985 = extract<15:8>(v13643)
  t986 = extract<63:56>(v13689)
  t987 = extract<55:48>(v13689)
  t988 = extract<47:40>(v13689)
  t989 = extract<39:32>(v13689)
  t990 = extract<31:24>(v13689)
  t991 = extract<23:16>(v13689)
  t992 = extract<15:8>(v13689)
  t993 = extract<63:56>(v13589)
  t994 = extract<55:48>(v13589)
  t995 = extract<47:40>(v13589)
  t996 = extract<39:32>(v13589)
  t997 = extract<31:24>(v13589)
  t998 = extract<23:16>(v13589)
  t999 = extract<15:8>(v13589)
  t1000 = extract<63:56>(v13735)
  t1001 = extract<55:48>(v13735)
  t1002 = extract<47:40>(v13735)
  t1003 = extract<39:32>(v13735)
  t1004 = extract<31:24>(v13735)
  t1005 = extract<23:16>(v13735)
  t1006 = extract<15:8>(v13735)
  t1007 = extract<63:56>(v13800)
  t1008 = extract<55:48>(v13800)
  t1009 = extract<47:40>(v13800)
  t1010 = extract<39:32>(v13800)
  t1011 = extract<31:24>(v13800)
  t1012 = extract<23:16>(v13800)
  t1013 = extract<15:8>(v13800)
  t1014 = extract<63:56>(v13947)
  t1015 = extract<55:48>(v13947)
  t1016 = extract<47:40>(v13947)
  t1017 = extract<39:32>(v13947)
  t1018 = extract<31:24>(v13947)
  t1019 = extract<23:16>(v13947)
  t1020 = extract<15:8>(v13947)
  t1021 = extract<63:56>(v13955)
  t1022 = extract<55:48>(v13955)
  t1023 = extract<47:40>(v13955)
  t1024 = extract<39:32>(v13955)
  t1025 = extract<31:24>(v13955)
  t1026 = extract<23:16>(v13955)
  t1027 = extract<15:8>(v13955)
  t1028 = extract<63:56>(v13987)
  t1029 = extract<55:48>(v13987)
  t1030 = extract<47:40>(v13987)
  t1031 = extract<39:32>(v13987)
  t1032 = extract<31:24>(v13987)
  t1033 = extract<23:16>(v13987)
  t1034 = extract<15:8>(v13987)
  t1035 = extract<63:56>(v13985)
  t1036 = extract<55:48>(v13985)
  t1037 = extract<47:40>(v13985)
  t1038 = extract<39:32>(v13985)
  t1039 = extract<31:24>(v13985)
  t1040 = extract<23:16>(v13985)
  t1041 = extract<15:8>(v13985)
  t1042 = extract<7:0>(v14133)
  t1043 = (0x2 * extract<7:0>(v14133))
  t1044 = (0x3 * extract<7:0>(v14133))
  t1045 = (0x4 * extract<7:0>(v14133))
  t1046 = (0x5 * extract<7:0>(v14133))
  t1047 = (0x6 * extract<7:0>(v14133))
  t1048 = (0x7 * extract<7:0>(v14133))
  t1049 = (0x8 * extract<7:0>(v14133))
  t1050 = (0x9 * extract<7:0>(v14133))
  t1051 = (0xa * extract<7:0>(v14133))
  t1052 = (0xb * extract<7:0>(v14133))
  t1053 = (0xc * extract<7:0>(v14133))
  t1054 = (0xd * extract<7:0>(v14133))
  t1055 = (0xe * extract<7:0>(v14133))
  t1056 = (0xf * extract<7:0>(v14133))
  t1057 = (0x10 * extract<7:0>(v14133))
  t1058 = (0x11 * extract<7:0>(v14133))
  t1059 = (0x12 * extract<7:0>(v14133))
  t1060 = (0x13 * extract<7:0>(v14133))
  t1061 = (0x14 * extract<7:0>(v14133))
  t1062 = (0x15 * extract<7:0>(v14133))
  t1063 = (0x16 * extract<7:0>(v14133))
  t1064 = (0x17 * extract<7:0>(v14133))
  t1065 = (0x18 * extract<7:0>(v14133))
  t1066 = (0x19 * extract<7:0>(v14133))
  t1067 = (0x1a * extract<7:0>(v14133))
  t1068 = (0x1b * extract<7:0>(v14133))
  t1069 = (0x1c * extract<7:0>(v14133))
  t1070 = (0x1d * extract<7:0>(v14133))
  t1071 = (0x1e * extract<7:0>(v14133))
  t1072 = (0x1f * extract<7:0>(v14133))
  t1073 = (0x20 * extract<7:0>(v14133))
  t1074 = (0x21 * extract<7:0>(v14133))
  t1075 = (0x22 * extract<7:0>(v14133))
  t1076 = (0x23 * extract<7:0>(v14133))
  t1077 = (0x24 * extract<7:0>(v14133))
  t1078 = (0x25 * extract<7:0>(v14133))
  t1079 = (0x26 * extract<7:0>(v14133))
  t1080 = (0x27 * extract<7:0>(v14133))
  t1081 = (0x28 * extract<7:0>(v14133))
  t1082 = (0x29 * extract<7:0>(v14133))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141976588: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1415c12d4: mov rbp, rsp
    rbp = v2770;

    // 0x1415c12f6: mov rcx, r14
    rcx = v2792;

    // 0x1415c1313: mov rdi, rsi
    rdi = v2874;

    // 0x1415c1346: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1415c136c: mov rdx, r8
    rdx = v2985;

    // 0x1415c136f: mov r11, r8
    r11 = v2985;

    // 0x1415c1375: imul rdx, rsi
    rdx = v2991;

    // 0x1415c1386: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x1415c1395: add r8, rsi
    r8 = t1;

    // 0x1415c13c8: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1415c13d3: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1415c13df: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1415c13eb: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1415c13f4: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1415c1400: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x1415c140c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1415c141b: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1415c142a: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1415c1439: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1415c1445: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1415c1472: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1415c1499: setb bl
    rbx = t2;

    // 0x1415c149f: mov rax, r11
    rax = v2989;

    // 0x1415c14a2: mov rsi, r8
    rsi = v3025;

    // 0x1415c14a9: sub rax, r8
    rax = t3;

    // 0x1415c14b6: add rdx, rax
    rdx = t4;

    // 0x1415c14b9: mov eax, ebx
    rax = t5;

    // 0x1415c14bb: or al, r9b
    rax = t6;

    // 0x1415c14c2: imul rdx, r8
    rdx = v3329;

    // 0x1415c14c6: add rdx, rsi
    rdx = t7;

    // 0x1415c14dc: lea rsi, [rax + rdx]
    rsi = v3365;

    // 0x1415c14fb: or rax, rsi
    rax = v3378;

    // 0x1415c14fe: mov rdx, r11
    rdx = v2989;

    // 0x1415c1504: imul rdx, r8
    rdx = v3417;

    // 0x1415c150c: mov r10, r11
    r10 = v3429;

    // 0x1415c1512: mov rdx, r11
    rdx = v3429;

    // 0x1415c1523: add rax, r11
    rax = v3449;

    // 0x1415c153e: lea r9, [r11 + rdi]
    r9 = v3484;

    // 0x1415c1586: imul r9, r8
    r9 = v3567;

    // 0x1415c1598: add rdi, r11
    rdi = v3590;

    // 0x1415c15bc: mov r11, rax
    r11 = v3651;

    // 0x1415c15c6: imul r11, r8
    r11 = v3655;

    // 0x1415c15d1: mov r12, rax
    r12 = v3651;

    // 0x1415c15d7: imul r12, r8
    r12 = v3691;

    // 0x1415c15e4: mov rax, qword ptr [rbp - 0x48]
    rax = v2792;

    // 0x1415c161b: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3275;

    // 0x1415c1622: mov r9, r10
    r9 = v3803;

    // 0x1415c1625: xor r9, rdi
    r9 = v3801;

    // 0x1415c162c: mov rcx, r9
    rcx = v3814;

    // 0x1415c1633: mov r15, r9
    r15 = v3814;

    // 0x1415c165e: mov r9, r10
    r9 = v3803;

    // 0x1415c1661: xor r9, r8
    r9 = v3870;

    // 0x1415c1668: mov rcx, r9
    rcx = v3881;

    // 0x1415c166f: mov rdi, r9
    rdi = v3881;

    // 0x1415c168d: mov r9, r10
    r9 = v3803;

    // 0x1415c1690: mov r13, r10
    r13 = v3803;

    // 0x1415c1693: xor r9, r8
    r9 = v3928;

    // 0x1415c169a: mov rcx, r9
    rcx = v3941;

    // 0x1415c16a1: mov r10, r9
    r10 = v3941;

    // 0x1415c16df: or r9, rcx
    r9 = v3972;

    // 0x1415c16f0: mov r10, r13
    r10 = v3932;

    // 0x1415c16f3: xor r10, r9
    r10 = v4043;

    // 0x1415c16fa: mov rcx, r10
    rcx = v4054;

    // 0x1415c1701: mov r13, r10
    r13 = v4054;

    // 0x1415c170b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3132;

    // 0x1415c1738: imul r8, rcx
    r8 = v4019;

    // 0x1415c173c: mov r14, rcx
    r14 = v4132;

    // 0x1415c1750: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2953;

    // 0x1415c1757: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3158;

    // 0x1415c1768: mov rax, r10
    rax = v4193;

    // 0x1415c176e: mov rdx, rax
    rdx = v4197;

    // 0x1415c1771: mov r9, qword ptr [rbp - 0x18]
    r9 = v2972;

    // 0x1415c1775: imul rdx, r9
    rdx = v4205;

    // 0x1415c178f: mov r13, qword ptr [rbp - 0x30]
    r13 = v3080;

    // 0x1415c1793: imul rsi, r13
    rsi = v4223;

    // 0x1415c179d: mov r15, qword ptr [rbp - 0x50]
    r15 = v3050;

    // 0x1415c17a1: imul rax, r15
    rax = v4253;

    // 0x1415c17a5: mov rbx, qword ptr [rax + rdx]
    rbx = t8;

    // 0x1415c17bd: mov r12, qword ptr [rbp - 0x88]
    r12 = v3171;

    // 0x1415c17d1: mov r8, rdx
    r8 = v4298;

    // 0x1415c17db: imul r11, r14
    r11 = v4310;

    // 0x1415c17df: mov rax, r10
    rax = v4193;

    // 0x1415c17e5: mov r10, rax
    r10 = v4318;

    // 0x1415c17f1: mov rdi, r10
    rdi = v4344;

    // 0x1415c17f4: imul rdi, r9
    rdi = v4352;

    // 0x1415c17f8: mov rdx, rbx
    rdx = v4275;

    // 0x1415c17fb: shr rdx, 0x27
    rdx = t9;

    // 0x1415c17ff: lea r9, [rbx + 0x18]
    r9 = t10;

    // 0x1415c1803: mov r14, rbx
    r14 = v4275;

    // 0x1415c1817: and r9, rbx
    r9 = t11;

    // 0x1415c181e: mov ebx, edx
    rbx = t12;

    // 0x1415c1820: adc ebx, 0
    rbx = t13;

    // 0x1415c1829: add r8, r9
    r8 = t14;

    // 0x1415c182c: shl rbx, 0x27
    rbx = t15;

    // 0x1415c1830: add r8, rbx
    r8 = t16;

    // 0x1415c1833: sub r8, r11
    r8 = t17;

    // 0x1415c1842: mov rbx, r13
    rbx = v4247;

    // 0x1415c1845: imul r8, r13
    r8 = v4450;

    // 0x1415c1849: sub r10, r8
    r10 = t18;

    // 0x1415c184c: add rsi, r8
    rsi = t19;

    // 0x1415c184f: imul r10, r15
    r10 = v4496;

    // 0x1415c1853: add rsi, r10
    rsi = t20;

    // 0x1415c1860: mov rsi, qword ptr [rdi + rsi]
    rsi = t8;

    // 0x1415c1872: mov r13, qword ptr [rbp - 0x80]
    r13 = v2953;

    // 0x1415c1883: mov r8, rdi
    r8 = v4550;

    // 0x1415c188c: mov r11, qword ptr [rbp - 0x10]
    r11 = v4132;

    // 0x1415c1890: imul rcx, r11
    rcx = v4562;

    // 0x1415c189d: mov rdi, rax
    rdi = v4592;

    // 0x1415c18a0: mov r15, qword ptr [rbp - 0x18]
    r15 = v2972;

    // 0x1415c18a4: imul rdi, r15
    rdi = v4600;

    // 0x1415c18a8: lea r9, [r14 + 0x20]
    r9 = t21;

    // 0x1415c18b6: and r9, r10
    r9 = t22;

    // 0x1415c18bd: adc edx, 0
    rdx = t23;

    // 0x1415c18c6: add r8, r9
    r8 = t24;

    // 0x1415c18c9: shl rdx, 0x27
    rdx = t25;

    // 0x1415c18cd: add r8, rdx
    r8 = t26;

    // 0x1415c18d0: sub r8, rcx
    r8 = t27;

    // 0x1415c18df: imul r8, rbx
    r8 = v4675;

    // 0x1415c18e3: mov r14, rbx
    r14 = v4490;

    // 0x1415c18e6: sub rax, r8
    rax = t28;

    // 0x1415c18e9: add rsi, r8
    rsi = t29;

    // 0x1415c18ec: mov r9, qword ptr [rbp - 0x50]
    r9 = v3050;

    // 0x1415c18f0: imul rax, r9
    rax = v4721;

    // 0x1415c18f4: add rsi, rax
    rsi = t30;

    // 0x1415c1901: mov r10, qword ptr [rax + rsi]
    r10 = t8;

    // 0x1415c1912: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3158;

    // 0x1415c1934: imul rdx, r11
    rdx = v4797;

    // 0x1415c193f: mov rcx, r12
    rcx = v4809;

    // 0x1415c1949: mov rsi, rcx
    rsi = v4813;

    // 0x1415c1955: mov r11, qword ptr [rbp - 0x70]
    r11 = v3025;

    // 0x1415c1959: sub r11, r8
    r11 = t31;

    // 0x1415c195c: mov rdi, rsi
    rdi = v4833;

    // 0x1415c195f: imul rdi, r15
    rdi = v4859;

    // 0x1415c1963: sub r11, rdi
    r11 = t32;

    // 0x1415c1970: add r8, r11
    r8 = t33;

    // 0x1415c197f: mov r11, r14
    r11 = v4719;

    // 0x1415c1982: imul r8, r14
    r8 = v4875;

    // 0x1415c1986: sub rsi, r8
    rsi = t34;

    // 0x1415c1989: add rax, r8
    rax = t35;

    // 0x1415c198c: imul rsi, r9
    rsi = v4921;

    // 0x1415c1990: add rax, rsi
    rax = t36;

    // 0x1415c199d: mov r8, qword ptr [rdx + rax]
    r8 = t8;

    // 0x1415c19af: mov r14, r13
    r14 = v4541;

    // 0x1415c19b5: mov rax, rbx
    rax = v4764;

    // 0x1415c19b8: mov r13, rbx
    r13 = v4764;

    // 0x1415c19ce: imul rsi, r15
    rsi = v4997;

    // 0x1415c19d2: mov r12, r15
    r12 = v4602;

    // 0x1415c19f5: mov r15, r11
    r15 = v4915;

    // 0x1415c19f8: imul rdx, r11
    rdx = v5038;

    // 0x1415c1a0c: mov rdi, r8
    rdi = v4951;

    // 0x1415c1a0f: sub rdi, rsi
    rdi = t37;

    // 0x1415c1a1c: add r8, rdi
    r8 = t38;

    // 0x1415c1a41: imul rdx, r9
    rdx = v5120;

    // 0x1415c1a45: imul r8, r11
    r8 = v5081;

    // 0x1415c1a49: add r8, rdi
    r8 = t39;

    // 0x1415c1a5d: mov rsi, rcx
    rsi = v4813;

    // 0x1415c1a70: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3347;

    // 0x1415c1a74: imul rdi, rbx
    rdi = v5176;

    // 0x1415c1add: mov rsi, rcx
    rsi = v4813;

    // 0x1415c1af0: imul rdi, rbx
    rdi = v5321;

    // 0x1415c1b36: imul rsi, r12
    rsi = v5389;

    // 0x1415c1b3a: mov r11, r12
    r11 = v5009;

    // 0x1415c1b4d: mov r8, r15
    r8 = v5046;

    // 0x1415c1b50: imul rax, r15
    rax = v5430;

    // 0x1415c1b64: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3210;

    // 0x1415c1b68: sub rdx, rdi
    rdx = t40;

    // 0x1415c1b75: add rsi, rdx
    rsi = t41;

    // 0x1415c1b86: imul rax, r9
    rax = v5491;

    // 0x1415c1b8a: mov r15, r9
    r15 = v4737;

    // 0x1415c1b8d: imul rsi, r8
    rsi = v5473;

    // 0x1415c1b91: mov r12, r8
    r12 = v5438;

    // 0x1415c1b94: add rsi, rdi
    rsi = t42;

    // 0x1415c1ba8: mov rdx, rcx
    rdx = v4813;

    // 0x1415c1bbb: imul rsi, rbx
    rsi = v5551;

    // 0x1415c1be8: lea rax, [r10 + 8]
    rax = t43;

    // 0x1415c1bf6: and rax, rdx
    rax = t44;

    // 0x1415c1bf9: shr r10, 0x27
    r10 = t45;

    // 0x1415c1c01: adc r10d, 0
    r10 = t46;

    // 0x1415c1c05: shl r10, 0x27
    r10 = t47;

    // 0x1415c1c09: or r10, rax
    r10 = t48;

    // 0x1415c1c1a: sub rax, r10
    rax = t49;

    // 0x1415c1c1d: imul rax, rbx
    rax = v5678;

    // 0x1415c1c32: mov r10, qword ptr [rbp - 0x58]
    r10 = v4768;

    // 0x1415c1c46: imul r10, qword ptr [rbp - 0x10]
    r10 = v5722;

    // 0x1415c1c6c: imul rdx, r11
    rdx = v5755;

    // 0x1415c1c93: imul r8, r12
    r8 = v5794;

    // 0x1415c1cac: imul rcx, r15
    rcx = v5830;

    // 0x1415c1cc4: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3197;

    // 0x1415c1ccb: mov rcx, rsi
    rcx = v5895;

    // 0x1415c1cd1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3145;

    // 0x1415c1cd5: and rax, rdi
    rax = t50;

    // 0x1415c1cdc: mov rdx, rdi
    rdx = v5906;

    // 0x1415c1cdf: shr rdx, 0x22
    rdx = t51;

    // 0x1415c1ce6: mov rcx, rsi
    rcx = v5895;

    // 0x1415c1cf6: add rcx, rax
    rcx = v5915;

    // 0x1415c1cfb: mov r10, qword ptr [rbp - 0x20]
    r10 = v3132;

    // 0x1415c1d04: lea r8d, [rcx + r10]
    r8 = t52;

    // 0x1415c1d08: mov edx, r8d
    rdx = t52;

    // 0x1415c1d0b: sub r8d, eax
    r8 = t52;

    // 0x1415c1d0e: mov rax, r10
    rax = v5970;

    // 0x1415c1d11: shr rax, 0x1b
    rax = t53;

    // 0x1415c1d15: mov rsi, rcx
    rsi = v5960;

    // 0x1415c1d2b: mov r13, r14
    r13 = v4966;

    // 0x1415c1d34: mov eax, r10d
    rax = t54;

    // 0x1415c1d37: and eax, r14d
    rax = t55;

    // 0x1415c1d3a: and edx, r14d
    rdx = t56;

    // 0x1415c1d3d: and r8d, r14d
    r8 = t57;

    // 0x1415c1d40: mov r12, r10
    r12 = v5970;

    // 0x1415c1d43: shr r12, 0x1c
    r12 = t58;

    // 0x1415c1d47: mov r15, rcx
    r15 = v5960;

    // 0x1415c1d4e: lea r9d, [r15 + r12]
    r9 = t59;

    // 0x1415c1d52: and r12d, r14d
    r12 = t60;

    // 0x1415c1d64: add r9d, ebx
    r9 = t59;

    // 0x1415c1d67: mov edi, r9d
    rdi = t59;

    // 0x1415c1d6a: and edi, r14d
    rdi = t61;

    // 0x1415c1d6d: sub r9d, esi
    r9 = t59;

    // 0x1415c1d70: sub r9d, eax
    r9 = t59;

    // 0x1415c1d73: and r14d, r9d
    r14 = t62;

    // 0x1415c1d76: shl r9, 0x1c
    r9 = t63;

    // 0x1415c1d7a: or r8, r9
    r8 = t64;

    // 0x1415c1d7d: mov r9, rcx
    r9 = v5960;

    // 0x1415c1d90: shr r10, 0x38
    r10 = t65;

    // 0x1415c1d9b: seta r12b
    r12 = t66;

    // 0x1415c1db0: or bl, r12b
    rbx = t67;

    // 0x1415c1db6: seta dil
    rdi = t68;

    // 0x1415c1dd2: add r10b, r9b
    r10 = v6217;

    // 0x1415c1dd5: add r10b, bl
    r10 = t69;

    // 0x1415c1de2: and rdx, r8
    rdx = t70;

    // 0x1415c1de5: add r10b, al
    r10 = t69;

    // 0x1415c1de8: movzx eax, r10b
    rax = t71;

    // 0x1415c1dec: shl rax, 0x38
    rax = t72;

    // 0x1415c1df0: or rdx, rax
    rdx = t73;

    // 0x1415c1e0e: lea rcx, [rax + rdx]
    rcx = t74;

    // 0x1415c1e12: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5658;

    // 0x1415c1e19: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5686;

    // 0x1415c1e1d: add rax, qword ptr [rsi + rdx]
    rax = t75;

    // 0x1415c1e21: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2972;

    // 0x1415c1e25: imul rcx, rbx
    rcx = v6413;

    // 0x1415c1e29: sub rax, rcx
    rax = t76;

    // 0x1415c1e2c: add rcx, r11
    rcx = t77;

    // 0x1415c1e39: add rdx, rcx
    rdx = t78;

    // 0x1415c1e3c: mov r8, rdx
    r8 = v6451;

    // 0x1415c1e49: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3275;

    // 0x1415c1e50: xor rsi, rdx
    rsi = v6461;

    // 0x1415c1e57: mov rcx, rsi
    rcx = v6472;

    // 0x1415c1e5e: mov rdi, rsi
    rdi = v6472;

    // 0x1415c1e68: mov r15, qword ptr [rbp - 0x30]
    r15 = v3080;

    // 0x1415c1e6c: imul rax, r15
    rax = v6433;

    // 0x1415c1e70: add r8, rax
    r8 = t79;

    // 0x1415c1e8b: mov r14, qword ptr [rbp - 0x48]
    r14 = v2792;

    // 0x1415c1e8f: mov rsi, r14
    rsi = v6539;

    // 0x1415c1e99: mov rcx, rsi
    rcx = v6550;

    // 0x1415c1ea0: mov rax, rsi
    rax = v6550;

    // 0x1415c1eae: mov r10, rdi
    r10 = v6579;

    // 0x1415c1ec9: mov rsi, r14
    rsi = v6539;

    // 0x1415c1ed3: mov rcx, rsi
    rcx = v6621;

    // 0x1415c1eda: mov rdi, rsi
    rdi = v6621;

    // 0x1415c1f05: mov r8, r14
    r8 = v6539;

    // 0x1415c1f0f: mov rcx, r8
    rcx = v6688;

    // 0x1415c1f16: mov rsi, r8
    rsi = v6688;

    // 0x1415c1f34: mov r8, r14
    r8 = v6539;

    // 0x1415c1f3e: mov rcx, r8
    rcx = v6746;

    // 0x1415c1f45: mov r9, r8
    r9 = v6746;

    // 0x1415c1f83: imul rsi, qword ptr [rbp - 0x10]
    rsi = v6820;

    // 0x1415c1f88: mov r8, rbx
    r8 = v6427;

    // 0x1415c1fa3: imul rdx, r9
    rdx = v6843;

    // 0x1415c1fb5: mov r10, rcx
    r10 = v6879;

    // 0x1415c1fc6: mov r8, r14
    r8 = v6539;

    // 0x1415c1fd0: mov rcx, r8
    rcx = v6910;

    // 0x1415c1fd7: mov r9, r8
    r9 = v6910;

    // 0x1415c1ff5: mov rax, r9
    rax = v6950;

    // 0x1415c2012: mov r8, r14
    r8 = v6539;

    // 0x1415c201c: mov rcx, r8
    rcx = v7007;

    // 0x1415c2023: mov rax, r8
    rax = v7007;

    // 0x1415c2031: add r11, rdx
    r11 = v6968;

    // 0x1415c2045: mov r8, r14
    r8 = v6539;

    // 0x1415c204f: mov rcx, r8
    rcx = v7070;

    // 0x1415c2056: mov rdx, r8
    rdx = v7070;

    // 0x1415c2074: mov r8, r14
    r8 = v6539;

    // 0x1415c207e: mov rcx, r8
    rcx = v7128;

    // 0x1415c2085: mov r9, r8
    r9 = v7128;

    // 0x1415c20c0: mov r8, r14
    r8 = v6539;

    // 0x1415c20ca: mov rcx, r8
    rcx = v7211;

    // 0x1415c20d1: mov r9, r8
    r9 = v7211;

    // 0x1415c20f2: mov rdi, r15
    rdi = v6501;

    // 0x1415c210e: imul r8, rsi
    r8 = v7280;

    // 0x1415c2123: mov rbx, rcx
    rbx = v7320;

    // 0x1415c2134: mov rsi, r14
    rsi = v6539;

    // 0x1415c213e: mov rcx, rsi
    rcx = v7351;

    // 0x1415c2145: mov rdi, rsi
    rdi = v7351;

    // 0x1415c2160: mov rax, rdi
    rax = v7391;

    // 0x1415c2180: mov rdx, r14
    rdx = v6539;

    // 0x1415c218a: mov rcx, rdx
    rcx = v7448;

    // 0x1415c2191: mov r12, rdx
    r12 = v7448;

    // 0x1415c21a8: mov r9, r14
    r9 = v6539;

    // 0x1415c21b2: mov rcx, r9
    rcx = v7495;

    // 0x1415c21b9: mov r10, r9
    r10 = v7495;

    // 0x1415c21d2: mov rax, qword ptr [rbp - 0x50]
    rax = v3050;

    // 0x1415c21db: lea rdx, [r8 + rsi]
    rdx = v7301;

    // 0x1415c21f6: imul rdi, rax
    rdi = v7566;

    // 0x1415c2218: mov rax, r14
    rax = v6539;

    // 0x1415c2222: mov rcx, rax
    rcx = v7623;

    // 0x1415c2229: mov r10, rax
    r10 = v7623;

    // 0x1415c225c: mov r9, r14
    r9 = v6539;

    // 0x1415c2266: mov rcx, r9
    rcx = v7697;

    // 0x1415c226d: mov r10, r9
    r10 = v7697;

    // 0x1415c229e: mov r10, r14
    r10 = v6539;

    // 0x1415c22a8: mov rcx, r10
    rcx = v7771;

    // 0x1415c22af: mov r9, r10
    r9 = v7771;

    // 0x1415c22c3: mov r14, qword ptr [rbp - 0xe0]
    r14 = v5874;

    // 0x1415c22ca: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6507;

    // 0x1415c22e5: sub r9, rsi
    r9 = v7843;

    // 0x1415c230f: mov rdi, rax
    rdi = v7895;

    // 0x1415c2320: mov r15, qword ptr [rbp - 0x80]
    r15 = v2953;

    // 0x1415c232d: mov r11, qword ptr [rbp - 0x78]
    r11 = v4526;

    // 0x1415c2331: mov rdx, r11
    rdx = v7947;

    // 0x1415c2334: shr rdx, cl
    rdx = t80;

    // 0x1415c233b: mov r9, rax
    r9 = v7921;

    // 0x1415c2342: add rdi, rsi
    rdi = v7903;

    // 0x1415c2349: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3106;

    // 0x1415c2350: sub rcx, rdx
    rcx = t81;

    // 0x1415c2353: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4132;

    // 0x1415c2357: mov rax, rdi
    rax = v8004;

    // 0x1415c235a: imul rax, rcx
    rax = v7996;

    // 0x1415c235e: add rdx, rax
    rdx = t82;

    // 0x1415c2361: mov r10, qword ptr [rbp - 0x40]
    r10 = v3210;

    // 0x1415c2365: sub r10, rdx
    r10 = t83;

    // 0x1415c2368: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6851;

    // 0x1415c236c: imul r10, rbx
    r10 = v8022;

    // 0x1415c2370: add rax, r10
    rax = t84;

    // 0x1415c2373: sub rcx, rax
    rcx = t85;

    // 0x1415c2376: mov rsi, rcx
    rsi = v8044;

    // 0x1415c2379: mov r8, rcx
    r8 = v8044;

    // 0x1415c2381: mov rcx, r11
    rcx = v7947;

    // 0x1415c2384: sub rcx, rdx
    rcx = t86;

    // 0x1415c2387: sub rcx, r10
    rcx = t87;

    // 0x1415c238a: sub rcx, rsi
    rcx = v8070;

    // 0x1415c238d: imul rcx, qword ptr [rbp - 0x20]
    rcx = v8078;

    // 0x1415c239c: imul rax, r11
    rax = t88;

    // 0x1415c23a0: sub rax, rdx
    rax = t89;

    // 0x1415c23a3: sub rax, r10
    rax = t90;

    // 0x1415c23a6: sub rax, rsi
    rax = v8104;

    // 0x1415c23a9: sub rax, rcx
    rax = t91;

    // 0x1415c23ac: add rcx, rsi
    rcx = v8086;

    // 0x1415c23af: add r10, rdx
    r10 = t92;

    // 0x1415c23b2: sub r8, rcx
    r8 = t93;

    // 0x1415c23b5: add r10, rcx
    r10 = t94;

    // 0x1415c23b8: mov r12, qword ptr [rbp - 0x58]
    r12 = v7320;

    // 0x1415c23c0: sub r8, rax
    r8 = v8144;

    // 0x1415c23c3: add r10, rax
    r10 = v8152;

    // 0x1415c23c6: mov r11, r9
    r11 = v7962;

    // 0x1415c23c9: mov r13, qword ptr [rbp - 0x60]
    r13 = v7574;

    // 0x1415c23cd: or r11, r13
    r11 = v8184;

    // 0x1415c23d0: imul r8, r11
    r8 = v8166;

    // 0x1415c23d8: add r10, r8
    r10 = t95;

    // 0x1415c23db: mov r9, qword ptr [rbp - 0x130]
    r9 = v3119;

    // 0x1415c23e2: mov rdx, r9
    rdx = v8216;

    // 0x1415c23e5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4951;

    // 0x1415c23e9: sub rdx, rcx
    rdx = t96;

    // 0x1415c23ec: mov rax, rdi
    rax = v8004;

    // 0x1415c23ef: imul rax, rdx
    rax = v8222;

    // 0x1415c23f3: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5091;

    // 0x1415c23fa: mov rsi, r14
    rsi = v8236;

    // 0x1415c23fd: sub rsi, rcx
    rsi = t97;

    // 0x1415c2400: sub rsi, rax
    rsi = t98;

    // 0x1415c2403: imul rsi, rbx
    rsi = v8248;

    // 0x1415c2407: lea rdi, [rax + rcx]
    rdi = t99;

    // 0x1415c240b: add rax, rsi
    rax = t100;

    // 0x1415c240e: sub rdx, rax
    rdx = t101;

    // 0x1415c2429: mov rax, r9
    rax = v8216;

    // 0x1415c242c: and rax, rcx
    rax = t102;

    // 0x1415c2437: or r8, rax
    r8 = t103;

    // 0x1415c2444: imul rax, r8
    rax = t104;

    // 0x1415c2448: sub r8, rdi
    r8 = t105;

    // 0x1415c244b: sub rax, rdi
    rax = t106;

    // 0x1415c244e: add rdi, rsi
    rdi = t107;

    // 0x1415c2451: sub r8, rsi
    r8 = t108;

    // 0x1415c2454: sub rax, rsi
    rax = t109;

    // 0x1415c2457: mov rsi, rdx
    rsi = v8270;

    // 0x1415c245a: mov r15, qword ptr [rbp - 0x18]
    r15 = v6879;

    // 0x1415c2462: sub r8, rsi
    r8 = v8352;

    // 0x1415c2465: mov r9, qword ptr [rbp - 0x20]
    r9 = v7288;

    // 0x1415c2469: imul r8, r9
    r8 = v8376;

    // 0x1415c246d: sub rax, rsi
    rax = v8360;

    // 0x1415c2470: add rsi, r8
    rsi = v8386;

    // 0x1415c2473: sub rax, r8
    rax = t110;

    // 0x1415c2476: add rdi, rsi
    rdi = t111;

    // 0x1415c2479: sub rdx, rsi
    rdx = t112;

    // 0x1415c2480: add rdi, rax
    rdi = v8414;

    // 0x1415c2483: sub rdx, rax
    rdx = v8422;

    // 0x1415c2486: imul rdx, r11
    rdx = v8442;

    // 0x1415c248a: add rdx, rdi
    rdx = t113;

    // 0x1415c248d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3145;

    // 0x1415c2491: mov rax, qword ptr [rbp - 0x108]
    rax = v4275;

    // 0x1415c2498: sub rcx, rax
    rcx = t114;

    // 0x1415c249b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v4132;

    // 0x1415c249f: imul rsi, rcx
    rsi = v8466;

    // 0x1415c24a3: mov rdi, r14
    rdi = v8236;

    // 0x1415c24a6: sub rdi, rax
    rdi = t115;

    // 0x1415c24a9: add rax, rsi
    rax = t116;

    // 0x1415c24ac: sub rdi, rsi
    rdi = t117;

    // 0x1415c24af: sub rcx, rsi
    rcx = t118;

    // 0x1415c24b2: imul rdi, rbx
    rdi = v8498;

    // 0x1415c24b6: add rax, rdi
    rax = t119;

    // 0x1415c24b9: sub rcx, rdi
    rcx = t120;

    // 0x1415c24bc: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7921;

    // 0x1415c24c0: or rdi, r15
    rdi = v8370;

    // 0x1415c24c7: mov r14, r13
    r14 = v8184;

    // 0x1415c24cd: mov rsi, r14
    rsi = v8556;

    // 0x1415c24d0: or rsi, r12
    rsi = v8563;

    // 0x1415c24d3: or rsi, rdi
    rsi = v8565;

    // 0x1415c24d6: imul rcx, rsi
    rcx = v8526;

    // 0x1415c24da: add rcx, rax
    rcx = t121;

    // 0x1415c24dd: mov r8, qword ptr [rbp - 0x78]
    r8 = v4526;

    // 0x1415c24e1: mov eax, r8d
    rax = t122;

    // 0x1415c24e9: and eax, edi
    rax = t123;

    // 0x1415c24eb: mov r12, r8
    r12 = v8591;

    // 0x1415c24ee: shr r12, 0x17
    r12 = t124;

    // 0x1415c24f2: lea esi, [r8 - 1]
    rsi = t125;

    // 0x1415c24f6: and esi, edi
    rsi = t126;

    // 0x1415c2503: setne r13b
    r13 = t127;

    // 0x1415c250b: seta dil
    rdi = t128;

    // 0x1415c250f: lea r11d, [r12 + r13]
    r11 = t129;

    // 0x1415c2513: mov eax, r11d
    rax = t129;

    // 0x1415c2516: sub eax, edi
    rax = t130;

    // 0x1415c2518: mov r9d, eax
    r9 = t130;

    // 0x1415c251b: shl rax, 0x17
    rax = t131;

    // 0x1415c251f: mov esi, r8d
    rsi = t132;

    // 0x1415c2522: and esi, 0x7fffff
    rsi = t133;

    // 0x1415c2528: or rsi, rax
    rsi = t134;

    // 0x1415c252b: and r9d, r15d
    r9 = t135;

    // 0x1415c252e: shr r8, 0x2e
    r8 = t136;

    // 0x1415c2532: mov ebx, r8d
    rbx = t137;

    // 0x1415c2535: or ebx, 3
    rbx = t138;

    // 0x1415c2541: sete al
    rax = t139;

    // 0x1415c2544: lea r11d, [r12 + r13]
    r11 = t140;

    // 0x1415c2548: dec r11d
    r11 = t141;

    // 0x1415c254b: and eax, r13d
    rax = t142;

    // 0x1415c254e: and r11d, r15d
    r11 = t143;

    // 0x1415c2557: setne r13b
    r13 = t144;

    // 0x1415c255b: or r13d, eax
    r13 = t145;

    // 0x1415c2561: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x1415c2568: mov rax, qword ptr [rbp - 0x48]
    rax = v7975;

    // 0x1415c257a: seta al
    rax = t146;

    // 0x1415c2585: or dil, al
    rdi = t147;

    // 0x1415c2588: movzx eax, dil
    rax = t148;

    // 0x1415c258c: add eax, ebx
    rax = t149;

    // 0x1415c258e: add r13d, r8d
    r13 = t150;

    // 0x1415c2591: sub r13d, eax
    r13 = t151;

    // 0x1415c259e: and rsi, rax
    rsi = t152;

    // 0x1415c25a1: add r13d, 3
    r13 = t153;

    // 0x1415c25a5: shl r13, 0x2e
    r13 = t154;

    // 0x1415c25a9: or rsi, r13
    rsi = t155;

    // 0x1415c25ac: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3184;

    // 0x1415c25b3: sub rdi, rsi
    rdi = t156;

    // 0x1415c25b6: mov rax, rdi
    rax = v8927;

    // 0x1415c25b9: imul rax, qword ptr [rbp - 0x10]
    rax = v8935;

    // 0x1415c25be: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5091;

    // 0x1415c25c5: sub rcx, rsi
    rcx = t157;

    // 0x1415c25c8: sub rcx, rax
    rcx = t158;

    // 0x1415c25cb: mov r15, qword ptr [rbp - 0x28]
    r15 = v6851;

    // 0x1415c25cf: imul rcx, r15
    rcx = v8951;

    // 0x1415c25d3: add rcx, rax
    rcx = t159;

    // 0x1415c25d6: add rsi, rcx
    rsi = t160;

    // 0x1415c25d9: sub rdi, rcx
    rdi = t161;

    // 0x1415c25dc: mov rax, rdi
    rax = v8981;

    // 0x1415c25df: mov r10, qword ptr [rbp - 0x18]
    r10 = v6879;

    // 0x1415c25e7: add rsi, rax
    rsi = v8973;

    // 0x1415c25f4: mov r11, qword ptr [rbp - 0x80]
    r11 = v2953;

    // 0x1415c25fb: sub rcx, rsi
    rcx = t162;

    // 0x1415c2608: add rdx, rcx
    rdx = t163;

    // 0x1415c260b: mov r9, qword ptr [rbp - 0x20]
    r9 = v7288;

    // 0x1415c260f: imul rdx, r9
    rdx = v9026;

    // 0x1415c2613: add rsi, rdx
    rsi = t164;

    // 0x1415c2616: add rdx, rax
    rdx = v9036;

    // 0x1415c2619: sub rdi, rdx
    rdi = t165;

    // 0x1415c2626: sub rax, rsi
    rax = t166;

    // 0x1415c2629: mov r13, qword ptr [rbp - 0x58]
    r13 = v7320;

    // 0x1415c2631: add rsi, rax
    rsi = v9040;

    // 0x1415c2634: mov rcx, rdi
    rcx = v9056;

    // 0x1415c2637: sub rcx, rax
    rcx = v9088;

    // 0x1415c263a: mov r8, qword ptr [rbp - 0x40]
    r8 = v8186;

    // 0x1415c263e: imul rcx, r8
    rcx = v9090;

    // 0x1415c2642: add rcx, rsi
    rcx = t167;

    // 0x1415c2657: mov rax, qword ptr [rbp - 0xc0]
    rax = v3197;

    // 0x1415c266c: mov rdi, rax
    rdi = v9125;

    // 0x1415c267a: mov rax, qword ptr [rbp - 0xe8]
    rax = v6377;

    // 0x1415c2681: add rax, rdi
    rax = v9150;

    // 0x1415c2684: imul rax, r15
    rax = v9152;

    // 0x1415c2688: add rcx, rax
    rcx = v9160;

    // 0x1415c268b: sub rsi, rax
    rsi = t168;

    // 0x1415c268e: sub rdi, rax
    rdi = t168;

    // 0x1415c2691: mov rax, rsi
    rax = v9172;

    // 0x1415c26a2: mov rbx, qword ptr [rbp - 0x100]
    rbx = v4753;

    // 0x1415c26a9: imul rdx, rbx
    rdx = t169;

    // 0x1415c26ad: add rdx, rdi
    rdx = t170;

    // 0x1415c26b0: add rdi, rbx
    rdi = t171;

    // 0x1415c26b3: sub rdi, rax
    rdi = v9210;

    // 0x1415c26b6: imul rdi, r9
    rdi = v9218;

    // 0x1415c26ba: sub rdx, rax
    rdx = v9202;

    // 0x1415c26bd: add rax, rdi
    rax = v9226;

    // 0x1415c26c0: sub rdx, rdi
    rdx = t172;

    // 0x1415c26c3: add rcx, rax
    rcx = t173;

    // 0x1415c26c6: sub rsi, rax
    rsi = t174;

    // 0x1415c26cd: add rcx, rdx
    rcx = v9254;

    // 0x1415c26d0: sub rsi, rdx
    rsi = v9262;

    // 0x1415c26d3: imul rsi, r8
    rsi = v9282;

    // 0x1415c26d7: add rsi, rcx
    rsi = t175;

    // 0x1415c26e5: or r14, r13
    r14 = v9313;

    // 0x1415c26f2: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3275;

    // 0x1415c26f9: mov rsi, r9
    rsi = v9329;

    // 0x1415c26fc: xor rsi, rax
    rsi = v9327;

    // 0x1415c2703: mov rcx, rsi
    rcx = v9340;

    // 0x1415c270a: mov rdi, rsi
    rdi = v9340;

    // 0x1415c2711: shr rdi, cl
    rdi = v9355;

    // 0x1415c2714: or r14, qword ptr [rbp - 0x68]
    r14 = v9320;

    // 0x1415c2722: xor r9, rdx
    r9 = v9376;

    // 0x1415c2729: mov rcx, r9
    rcx = v9385;

    // 0x1415c2730: mov r8, r9
    r8 = v9385;

    // 0x1415c2770: mov r8, r11
    r8 = v9007;

    // 0x1415c2786: mov r11, qword ptr [rbp - 0x10]
    r11 = v4132;

    // 0x1415c278a: imul rdx, r11
    rdx = v9479;

    // 0x1415c278e: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3223;

    // 0x1415c2795: sub rcx, rax
    rcx = t176;

    // 0x1415c2798: sub rcx, rdx
    rcx = t177;

    // 0x1415c279b: mov rsi, rcx
    rsi = v9503;

    // 0x1415c27a8: add rcx, rsi
    rcx = t178;

    // 0x1415c27ab: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3012;

    // 0x1415c27b2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4951;

    // 0x1415c27b6: sub rsi, rdi
    rsi = t179;

    // 0x1415c27b9: imul rcx, r14
    rcx = v9515;

    // 0x1415c27bd: mov r10, r14
    r10 = v9369;

    // 0x1415c27c3: imul r10, rsi
    r10 = v9527;

    // 0x1415c27c7: add r10, rdi
    r10 = t180;

    // 0x1415c27ca: mov r14, rdi
    r14 = v9525;

    // 0x1415c27e5: add rax, rcx
    rax = t181;

    // 0x1415c27f0: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3249;

    // 0x1415c2808: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3236;

    // 0x1415c2839: mov dil, byte ptr [rbp - 4]
    rdi = t182;

    // 0x1415c284e: or rdx, rcx
    rdx = v9675;

    // 0x1415c2855: imul rdx, rax
    rdx = v9634;

    // 0x1415c2877: mov r9, qword ptr [rbp - 0x168]
    r9 = v3262;

    // 0x1415c287e: sub r9, rbx
    r9 = t183;

    // 0x1415c288b: mov rax, r11
    rax = v9487;

    // 0x1415c288e: imul rcx, r11
    rcx = v9776;

    // 0x1415c289c: imul rsi, r11
    rsi = v9784;

    // 0x1415c28a0: imul rax, r9
    rax = v9768;

    // 0x1415c28a4: add rbx, rax
    rbx = t184;

    // 0x1415c28b4: sub rdx, rbx
    rdx = t185;

    // 0x1415c28c1: add rdi, rdx
    rdi = t186;

    // 0x1415c28c4: imul rdi, r15
    rdi = v9821;

    // 0x1415c28c8: add rbx, rdi
    rbx = t187;

    // 0x1415c28cb: add rdi, rax
    rdi = t188;

    // 0x1415c28ce: mov rdx, r9
    rdx = v9768;

    // 0x1415c28d1: sub rdx, rdi
    rdx = t189;

    // 0x1415c28db: and r14, rax
    r14 = t190;

    // 0x1415c28de: mov rdi, r8
    rdi = v9460;

    // 0x1415c28f4: or rdi, r14
    rdi = t191;

    // 0x1415c28f7: mov rax, rdx
    rax = v9851;

    // 0x1415c28fa: mov r8, rdx
    r8 = v9851;

    // 0x1415c28fd: mov r9, qword ptr [rbp - 0x18]
    r9 = v6879;

    // 0x1415c290f: imul rdx, rdi
    rdx = t192;

    // 0x1415c2913: sub rdi, rbx
    rdi = t193;

    // 0x1415c2916: sub rdi, rax
    rdi = v9917;

    // 0x1415c2919: mov r14, qword ptr [rbp - 0x20]
    r14 = v7288;

    // 0x1415c291d: imul rdi, r14
    rdi = v9925;

    // 0x1415c2921: sub rdx, rbx
    rdx = t194;

    // 0x1415c2924: sub rdx, rax
    rdx = v9939;

    // 0x1415c2927: add rax, rdi
    rax = v9935;

    // 0x1415c292a: sub rdx, rdi
    rdx = t195;

    // 0x1415c292d: lea rdi, [rax + rbx]
    rdi = t196;

    // 0x1415c2931: sub r8, rax
    r8 = t197;

    // 0x1415c2938: add rdi, rdx
    rdi = v9971;

    // 0x1415c293b: sub r8, rdx
    r8 = v9973;

    // 0x1415c293e: mov rax, r8
    rax = v9993;

    // 0x1415c2941: imul rax, qword ptr [rbp - 0x40]
    rax = v10001;

    // 0x1415c2946: add rax, rdi
    rax = t198;

    // 0x1415c2951: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6579;

    // 0x1415c2958: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v6950;

    // 0x1415c2973: add rax, rdx
    rax = v10026;

    // 0x1415c2976: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v7391;

    // 0x1415c2991: add rdx, rax
    rdx = v10052;

    // 0x1415c29b5: mov r11, qword ptr [rbp - 0x60]
    r11 = v7574;

    // 0x1415c29b9: imul rax, r11
    rax = v10094;

    // 0x1415c29d5: imul rdx, r15
    rdx = v10147;

    // 0x1415c29ed: sub rsi, rdi
    rsi = v10159;

    // 0x1415c29fd: imul r8, r14
    r8 = v10191;

    // 0x1415c2a15: sub rsi, rax
    rsi = v10203;

    // 0x1415c2a25: imul r9, r11
    r9 = v10235;

    // 0x1415c2a48: add rcx, rdi
    rcx = v10277;

    // 0x1415c2a4e: add rcx, rax
    rcx = v10293;

    // 0x1415c2a54: add rcx, r10
    rcx = v10309;

    // 0x1415c2a6f: pop rbp
    rbp = v2057;

    // 0x140d38738: mov rbp, rsp
    rbp = v10356;

    // 0x140d38742: mov rax, qword ptr [r12]
    rax = v8807;

    // 0x140d3874d: mov rax, qword ptr [r12 + 8]
    rax = v8208;

    // 0x140d38756: mov rax, qword ptr [r12 + 0x30]
    rax = v8454;

    // 0x140d38764: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140d3876d: mov r15, qword ptr [r12 + 0x198]
    r15 = v10126;

    // 0x140d387c2: mov rsi, rcx
    rsi = v10515;

    // 0x140d387db: mov rdx, qword ptr [r12 + 0x88]
    rdx = v8583;

    // 0x140d387e7: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140d387f3: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x140d387fb: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v9104;

    // 0x140d38807: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x140d38813: mov rdx, qword ptr [r12 + 0x150]
    rdx = v9552;

    // 0x140d3881f: mov rdx, qword ptr [r12 + 0x158]
    rdx = v9591;

    // 0x140d3882b: mov rdx, qword ptr [r12 + 0x170]
    rdx = v10007;

    // 0x140d3883e: mov rax, r8
    rax = v10589;

    // 0x140d38841: sub rax, rcx
    rax = t199;

    // 0x140d38848: mov rax, qword ptr [rax + rcx]
    rax = v6377;

    // 0x140d38860: mov rdi, rdx
    rdi = v10671;

    // 0x140d38866: mov rcx, rdi
    rcx = v10675;

    // 0x140d38883: mov r9, rax
    r9 = v10660;

    // 0x140d38886: xor r9, r11
    r9 = t200;

    // 0x140d38889: imul r9, r11
    r9 = t201;

    // 0x140d3888d: mov rcx, r9
    rcx = v10714;

    // 0x140d38890: shr rcx, 0x3c
    rcx = t202;

    // 0x140d38894: mov r10, r9
    r10 = v10714;

    // 0x140d38897: shr r10, 0x20
    r10 = t203;

    // 0x140d3889b: shr r10, cl
    r10 = t204;

    // 0x140d3889e: xor r10, r9
    r10 = t205;

    // 0x140d388b2: mov r13, rax
    r13 = v10660;

    // 0x140d388b5: xor r13, r12
    r13 = t206;

    // 0x140d388b8: imul r13, r12
    r13 = t207;

    // 0x140d388bc: mov rcx, r13
    rcx = v10772;

    // 0x140d388bf: shr rcx, 0x3c
    rcx = t208;

    // 0x140d388c3: mov r9, r13
    r9 = v10772;

    // 0x140d388c6: shr r9, 0x20
    r9 = t209;

    // 0x140d388ca: shr r9, cl
    r9 = t210;

    // 0x140d388cd: imul r10, r11
    r10 = t211;

    // 0x140d388d1: xor r9, r13
    r9 = t212;

    // 0x140d388d4: imul r9, r12
    r9 = t213;

    // 0x140d388d8: xor r10, r9
    r10 = t214;

    // 0x140d388e5: mov r12, rax
    r12 = v10660;

    // 0x140d388ec: xor r12, r11
    r12 = t215;

    // 0x140d388ef: imul r12, r11
    r12 = t216;

    // 0x140d388f3: mov rcx, r12
    rcx = v10845;

    // 0x140d388f6: shr rcx, 0x3c
    rcx = t217;

    // 0x140d388fa: mov r13, r12
    r13 = v10845;

    // 0x140d388fd: shr r13, 0x20
    r13 = t218;

    // 0x140d38901: shr r13, cl
    r13 = t219;

    // 0x140d3890e: xor rcx, r10
    rcx = t220;

    // 0x140d38911: xor r13, r12
    r13 = t221;

    // 0x140d38914: imul r13, r11
    r13 = t222;

    // 0x140d38918: xor r13, r9
    r13 = t223;

    // 0x140d3891b: mov r11, r9
    r11 = v10812;

    // 0x140d3892c: xor r12, r13
    r12 = t224;

    // 0x140d3893f: or r12, rcx
    r12 = t225;

    // 0x140d38942: sete r10b
    r10 = t226;

    // 0x140d38950: xor rax, r12
    rax = t227;

    // 0x140d38953: imul rax, r12
    rax = t228;

    // 0x140d38957: mov rcx, rax
    rcx = v10957;

    // 0x140d3895a: shr rcx, 0x3c
    rcx = t229;

    // 0x140d3895e: mov r13, rax
    r13 = v10957;

    // 0x140d38961: shr r13, 0x20
    r13 = t230;

    // 0x140d38965: shr r13, cl
    r13 = t231;

    // 0x140d38968: xor r13, rax
    r13 = t232;

    // 0x140d3896b: imul r13, r12
    r13 = t233;

    // 0x140d3896f: xor r13, r11
    r13 = t234;

    // 0x140d38984: sete cl
    rcx = t235;

    // 0x140d38987: and ecx, r10d
    rcx = t236;

    // 0x140d3899a: imul r8, rcx
    r8 = t237;

    // 0x140d3899e: mov r10, rcx
    r10 = v11019;

    // 0x140d389a1: add rax, r8
    rax = t238;

    // 0x140d389ab: add r9, rax
    r9 = v11062;

    // 0x140d389ec: imul rcx, r10
    rcx = t239;

    // 0x140d389f0: add rsi, rcx
    rsi = t240;

    // 0x140d389f7: mov r11, rbx
    r11 = v10513;

    // 0x140d38a04: add r12, rsi
    r12 = v11161;

    // 0x140d38a14: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10561;

    // 0x140d38a1b: mov rcx, rdx
    rcx = v11199;

    // 0x140d38a4b: imul rdi, r10
    rdi = t241;

    // 0x140d38a53: add rcx, rdi
    rcx = t242;

    // 0x140d38a5d: add r9, rcx
    r9 = v11281;

    // 0x140d38a9a: imul rcx, r10
    rcx = t243;

    // 0x140d38a9e: add rdx, rcx
    rdx = t244;

    // 0x140d38aa8: add rsi, rdx
    rsi = v11363;

    // 0x140d38af0: add rcx, rdx
    rcx = v11440;

    // 0x140d38b04: mov r8, qword ptr [rbp - 0x78]
    r8 = v10602;

    // 0x140d38b08: mov r10, r8
    r10 = v11473;

    // 0x140d38b0b: xor r10, rax
    r10 = t245;

    // 0x140d38b0e: imul r10, rax
    r10 = t246;

    // 0x140d38b12: mov rcx, r10
    rcx = v11484;

    // 0x140d38b15: shr rcx, 0x3c
    rcx = t247;

    // 0x140d38b19: mov r13, r10
    r13 = v11484;

    // 0x140d38b1c: shr r13, 0x20
    r13 = t248;

    // 0x140d38b20: shr r13, cl
    r13 = t249;

    // 0x140d38b2d: mov r14, r8
    r14 = v11473;

    // 0x140d38b30: xor r14, rdx
    r14 = t250;

    // 0x140d38b33: imul r14, rdx
    r14 = t251;

    // 0x140d38b37: mov rcx, r14
    rcx = v11524;

    // 0x140d38b3a: shr rcx, 0x3c
    rcx = t252;

    // 0x140d38b3e: mov rdi, r14
    rdi = v11524;

    // 0x140d38b41: shr rdi, 0x20
    rdi = t253;

    // 0x140d38b45: shr rdi, cl
    rdi = t254;

    // 0x140d38b48: xor r13, r10
    r13 = t255;

    // 0x140d38b4b: imul r13, rax
    r13 = t256;

    // 0x140d38b4f: xor rdi, r14
    rdi = t257;

    // 0x140d38b52: imul rdi, rdx
    rdi = t258;

    // 0x140d38b60: mov r10, r8
    r10 = v11473;

    // 0x140d38b63: xor r10, rdx
    r10 = t259;

    // 0x140d38b66: imul r10, rdx
    r10 = t260;

    // 0x140d38b6a: mov rcx, r10
    rcx = v11586;

    // 0x140d38b6d: shr rcx, 0x3c
    rcx = t261;

    // 0x140d38b71: mov rax, r10
    rax = v11586;

    // 0x140d38b74: shr rax, 0x20
    rax = t262;

    // 0x140d38b78: shr rax, cl
    rax = t263;

    // 0x140d38b7b: xor rax, r10
    rax = t264;

    // 0x140d38b7e: imul rax, rdx
    rax = t265;

    // 0x140d38b82: xor rax, rdi
    rax = t266;

    // 0x140d38b8f: mov r10, r8
    r10 = v11473;

    // 0x140d38b92: xor r10, rdx
    r10 = t267;

    // 0x140d38b95: imul r10, rdx
    r10 = t268;

    // 0x140d38b99: mov rcx, r10
    rcx = v11644;

    // 0x140d38b9c: shr rcx, 0x3c
    rcx = t269;

    // 0x140d38ba0: mov r14, r10
    r14 = v11644;

    // 0x140d38ba3: shr r14, 0x20
    r14 = t270;

    // 0x140d38ba7: shr r14, cl
    r14 = t271;

    // 0x140d38bb4: xor rcx, rax
    rcx = t272;

    // 0x140d38bb7: xor r14, r10
    r14 = t273;

    // 0x140d38bba: imul r14, rdx
    r14 = t274;

    // 0x140d38bbe: xor r14, rdi
    r14 = t275;

    // 0x140d38bcb: xor rdx, r14
    rdx = t276;

    // 0x140d38bce: xor r13, rdi
    r13 = t277;

    // 0x140d38bdf: add rsi, r13
    rsi = t278;

    // 0x140d38be5: or rdx, rcx
    rdx = t279;

    // 0x140d38be8: sete r10b
    r10 = t280;

    // 0x140d38bf6: xor r8, rdx
    r8 = t281;

    // 0x140d38bf9: imul r8, rdx
    r8 = t282;

    // 0x140d38bfd: mov rcx, r8
    rcx = v11762;

    // 0x140d38c00: shr rcx, 0x3c
    rcx = t283;

    // 0x140d38c04: mov r13, r8
    r13 = v11762;

    // 0x140d38c07: shr r13, 0x20
    r13 = t284;

    // 0x140d38c0b: shr r13, cl
    r13 = t285;

    // 0x140d38c0e: xor r13, r8
    r13 = t286;

    // 0x140d38c11: imul r13, rdx
    r13 = t287;

    // 0x140d38c15: xor r13, rdi
    r13 = t288;

    // 0x140d38c27: sete al
    rax = t289;

    // 0x140d38c34: mov r8, qword ptr [rbp - 0x10]
    r8 = v10589;

    // 0x140d38c38: mov rdi, r8
    rdi = v11830;

    // 0x140d38c3b: xor rdi, rdx
    rdi = t290;

    // 0x140d38c3e: imul rdi, rdx
    rdi = t291;

    // 0x140d38c42: mov rcx, rdi
    rcx = v11841;

    // 0x140d38c45: shr rcx, 0x3c
    rcx = t292;

    // 0x140d38c49: mov r14, rdi
    r14 = v11841;

    // 0x140d38c4c: shr r14, 0x20
    r14 = t293;

    // 0x140d38c50: shr r14, cl
    r14 = t294;

    // 0x140d38c53: and eax, r10d
    rax = t295;

    // 0x140d38c56: mov rbx, rax
    rbx = v11871;

    // 0x140d38c59: xor r14, rdi
    r14 = t296;

    // 0x140d38c5c: imul r14, rdx
    r14 = t297;

    // 0x140d38c6a: mov r10, r8
    r10 = v11830;

    // 0x140d38c6d: xor r10, rdx
    r10 = t298;

    // 0x140d38c70: imul r10, rdx
    r10 = t299;

    // 0x140d38c74: mov rcx, r10
    rcx = v11902;

    // 0x140d38c77: shr rcx, 0x3c
    rcx = t300;

    // 0x140d38c7b: mov rdi, r10
    rdi = v11902;

    // 0x140d38c7e: shr rdi, 0x20
    rdi = t301;

    // 0x140d38c82: shr rdi, cl
    rdi = t302;

    // 0x140d38c85: xor rdi, r10
    rdi = t303;

    // 0x140d38c88: imul rdi, rdx
    rdi = t304;

    // 0x140d38c8c: xor r14, rdi
    r14 = t305;

    // 0x140d38c99: mov r13, r8
    r13 = v11830;

    // 0x140d38c9c: xor r13, rdx
    r13 = t306;

    // 0x140d38c9f: imul r13, rdx
    r13 = t307;

    // 0x140d38ca3: mov rcx, r13
    rcx = v11960;

    // 0x140d38ca6: shr rcx, 0x3c
    rcx = t308;

    // 0x140d38caa: mov r10, r13
    r10 = v11960;

    // 0x140d38cad: shr r10, 0x20
    r10 = t309;

    // 0x140d38cb1: shr r10, cl
    r10 = t310;

    // 0x140d38cbe: xor rax, r14
    rax = t311;

    // 0x140d38cc1: xor r10, r13
    r10 = t312;

    // 0x140d38cc4: imul r10, rdx
    r10 = t313;

    // 0x140d38cc8: xor r10, rdi
    r10 = t314;

    // 0x140d38cd5: xor r8, rdx
    r8 = t315;

    // 0x140d38cd8: imul r8, rdx
    r8 = t316;

    // 0x140d38cdc: mov rcx, r8
    rcx = v12025;

    // 0x140d38cdf: shr rcx, 0x3c
    rcx = t317;

    // 0x140d38ce3: mov r14, r8
    r14 = v12025;

    // 0x140d38ce6: shr r14, 0x20
    r14 = t318;

    // 0x140d38cea: shr r14, cl
    r14 = t319;

    // 0x140d38cf7: xor rcx, r10
    rcx = t320;

    // 0x140d38cfa: or rcx, rax
    rcx = t321;

    // 0x140d38cfd: xor r14, r8
    r14 = t322;

    // 0x140d38d00: imul r14, rdx
    r14 = t323;

    // 0x140d38d04: xor r14, rdi
    r14 = t324;

    // 0x140d38d11: xor rax, r14
    rax = t325;

    // 0x140d38d14: imul rsi, rbx
    rsi = t326;

    // 0x140d38d18: mov r14, rbx
    r14 = v11878;

    // 0x140d38d35: sub rdi, rsi
    rdi = t327;

    // 0x140d38d3f: or rax, rcx
    rax = t328;

    // 0x140d38d4c: mov rcx, qword ptr [rbp - 8]
    rcx = v11070;

    // 0x140d38d7b: sete r10b
    r10 = t329;

    // 0x140d38d89: mov r9, qword ptr [rbp - 0x48]
    r9 = v10660;

    // 0x140d38d8d: mov r8, r9
    r8 = v12200;

    // 0x140d38d90: xor r8, rax
    r8 = t330;

    // 0x140d38d93: imul r8, rax
    r8 = t331;

    // 0x140d38d97: mov rcx, r8
    rcx = v12211;

    // 0x140d38d9a: shr rcx, 0x3c
    rcx = t332;

    // 0x140d38d9e: mov r13, r8
    r13 = v12211;

    // 0x140d38da1: shr r13, 0x20
    r13 = t333;

    // 0x140d38da5: shr r13, cl
    r13 = t334;

    // 0x140d38da8: or r10d, dword ptr [rbp - 0x20]
    r10 = t335;

    // 0x140d38daf: mov r12, r10
    r12 = v12248;

    // 0x140d38db2: xor r13, r8
    r13 = t336;

    // 0x140d38db5: imul r13, rax
    r13 = t337;

    // 0x140d38db9: xor r13, qword ptr [rbp - 0x18]
    r13 = t338;

    // 0x140d38dc1: mov rax, r13
    rax = v12268;

    // 0x140d38dc4: sub rax, rsi
    rax = t339;

    // 0x140d38dc7: sub rax, rdi
    rax = v12288;

    // 0x140d38dd4: add rcx, rax
    rcx = t340;

    // 0x140d38dd7: add rsi, qword ptr [rbp - 0x88]
    rsi = t341;

    // 0x140d38dde: add rsi, rdi
    rsi = v12314;

    // 0x140d38deb: add rax, rsi
    rax = t342;

    // 0x140d38df2: add rax, rcx
    rax = v12332;

    // 0x140d38e05: mov rax, rbx
    rax = v12164;

    // 0x140d38e0b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v10391;

    // 0x140d38e0f: sub rdi, rax
    rdi = v12389;

    // 0x140d38e1a: mov rsi, rbx
    rsi = v12164;

    // 0x140d38e23: mov r10, r14
    r10 = v12101;

    // 0x140d38e26: mov rcx, r14
    rcx = v12101;

    // 0x140d38e29: imul rcx, rdi
    rcx = t343;

    // 0x140d38e2d: sub rsi, rax
    rsi = v12418;

    // 0x140d38e30: add rax, rcx
    rax = v12429;

    // 0x140d38e33: sub rsi, rcx
    rsi = t344;

    // 0x140d38e36: sub rdi, rcx
    rdi = t345;

    // 0x140d38e39: mov rcx, rdi
    rcx = v12457;

    // 0x140d38e3c: mov r14, qword ptr [rbp - 0x10]
    r14 = v12114;

    // 0x140d38e44: add rax, rsi
    rax = v12441;

    // 0x140d38e47: sub rcx, rsi
    rcx = v12465;

    // 0x140d38e4e: add rcx, rax
    rcx = v12473;

    // 0x140d38e55: mov rax, r9
    rax = v12200;

    // 0x140d38e58: mov rcx, qword ptr [rbp - 0x30]
    rcx = v10548;

    // 0x140d38e5c: sub rax, rcx
    rax = t346;

    // 0x140d38e5f: mov rsi, r12
    rsi = v12255;

    // 0x140d38e62: mov r9, r12
    r9 = v12255;

    // 0x140d38e6c: or rsi, r14
    rsi = v12467;

    // 0x140d38e77: add rax, rcx
    rax = v12514;

    // 0x140d38e7e: mov rsi, rbx
    rsi = v12164;

    // 0x140d38e81: mov r8, qword ptr [rbp - 0x40]
    r8 = v10419;

    // 0x140d38e85: or rsi, r8
    rsi = v12582;

    // 0x140d38e88: lea rax, [rbx + r8]
    rax = v12582;

    // 0x140d38e8c: mov r12, rbx
    r12 = v12164;

    // 0x140d38e8f: mov rcx, rax
    rcx = v12591;

    // 0x140d38e98: mov rsi, qword ptr [rbp - 0x60]
    rsi = v10404;

    // 0x140d38e9c: mov r11, qword ptr [rbp - 8]
    r11 = v12183;

    // 0x140d38ea0: sub rsi, r11
    rsi = v12612;

    // 0x140d38ea6: mov edi, r10d
    rdi = t295;

    // 0x140d38eb0: and edi, edx
    rdi = t347;

    // 0x140d38eb9: or edi, r9d
    rdi = t347;

    // 0x140d38ec0: imul rsi, rdi
    rsi = t348;

    // 0x140d38ec4: add rsi, r11
    rsi = v12683;

    // 0x140d38ecb: mov rdx, rbx
    rdx = v12164;

    // 0x140d38edb: and rcx, r9
    rcx = t349;

    // 0x140d38ede: shr r8, 0x23
    r8 = t350;

    // 0x140d38ee2: mov rsi, rbx
    rsi = v12164;

    // 0x140d38eeb: or edi, r8d
    rdi = t351;

    // 0x140d38ef1: adc esi, r8d
    rsi = t352;

    // 0x140d38efa: sbb esi, edi
    rsi = t353;

    // 0x140d38efc: shl rsi, 0x23
    rsi = t354;

    // 0x140d38f00: or rsi, rax
    rsi = v12791;

    // 0x140d38f03: mov rax, qword ptr [rbp - 0x80]
    rax = v10576;

    // 0x140d38f07: sub rax, rsi
    rax = t355;

    // 0x140d38f0a: imul rax, r10
    rax = t356;

    // 0x140d38f0e: add rax, rsi
    rax = t357;

    // 0x140d38f18: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10615;

    // 0x140d38f1c: or eax, ecx
    rax = t358;

    // 0x140d38f1e: lea esi, [rbx + rcx]
    rsi = t359;

    // 0x140d38f21: mov ebx, esi
    rbx = t359;

    // 0x140d38f2b: mov eax, ecx
    rax = t360;

    // 0x140d38f2d: and eax, r11d
    rax = t361;

    // 0x140d38f30: and ebx, r11d
    rbx = t362;

    // 0x140d38f36: mov rdx, r12
    rdx = v12593;

    // 0x140d38f3d: mov r14, rcx
    r14 = v12840;

    // 0x140d38f40: shr rcx, 0x15
    rcx = t363;

    // 0x140d38f44: mov edi, ecx
    rdi = t364;

    // 0x140d38f46: and edi, r11d
    rdi = t365;

    // 0x140d38f49: lea r9d, [rdx + rcx]
    r9 = t366;

    // 0x140d38f4d: or ecx, edx
    rcx = t367;

    // 0x140d38f5c: seta al
    rax = t368;

    // 0x140d38f62: add r9d, r8d
    r9 = t366;

    // 0x140d38f65: mov r10d, r9d
    r10 = t366;

    // 0x140d38f6b: sub r9d, eax
    r9 = t369;

    // 0x140d38f6e: mov r15d, r9d
    r15 = t369;

    // 0x140d38f71: shl r9, 0x15
    r9 = t370;

    // 0x140d38f75: or rsi, r9
    rsi = v13001;

    // 0x140d38f78: and r10d, r11d
    r10 = t371;

    // 0x140d38f7b: and r15d, r11d
    r15 = t372;

    // 0x140d38f7e: mov rbx, r12
    rbx = v12593;

    // 0x140d38f8c: mov r9, r14
    r9 = v12900;

    // 0x140d38f8f: shr r9, 0x2a
    r9 = t373;

    // 0x140d38f93: mov eax, r9d
    rax = t374;

    // 0x140d38f96: and eax, r11d
    rax = t375;

    // 0x140d38f9c: lea eax, [rbx + r9]
    rax = t376;

    // 0x140d38fa0: or r9d, ebx
    r9 = t377;

    // 0x140d38fb7: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v11375;

    // 0x140d38fbe: mov r14, qword ptr [rbp - 0xb8]
    r14 = v11452;

    // 0x140d38fe9: seta r14b
    r14 = t378;

    // 0x140d38fed: mov r15d, dword ptr [rbp - 0x64]
    r15 = t379;

    // 0x140d38ff1: add ecx, r15d
    rcx = t380;

    // 0x140d38ff4: neg ecx
    rcx = t381;

    // 0x140d38fff: sete r8b
    r8 = t382;

    // 0x140d3900d: and rdi, rsi
    rdi = t383;

    // 0x140d39010: mov esi, r8d
    rsi = t384;

    // 0x140d39013: and esi, r15d
    rsi = t385;

    // 0x140d39016: or esi, r14d
    rsi = t386;

    // 0x140d39019: add eax, edx
    rax = t376;

    // 0x140d3901b: mov r10d, eax
    r10 = t376;

    // 0x140d3901e: and r10d, r11d
    r10 = t387;

    // 0x140d39024: sub eax, esi
    rax = t388;

    // 0x140d39026: and r11d, eax
    r11 = t389;

    // 0x140d39029: shl rax, 0x2a
    rax = t390;

    // 0x140d3902d: or rdi, rax
    rdi = t391;

    // 0x140d39030: mov rax, qword ptr [rbp - 0x58]
    rax = v10615;

    // 0x140d39034: shr rax, 0x3f
    rax = t392;

    // 0x140d3903c: mov ecx, eax
    rcx = t393;

    // 0x140d3903e: xor cl, r12b
    rcx = t394;

    // 0x140d39041: or al, r12b
    rax = v13311;

    // 0x140d39044: xor al, cl
    rax = t395;

    // 0x140d3904a: seta cl
    rcx = t396;

    // 0x140d39067: xor dl, al
    rdx = t397;

    // 0x140d3906c: mov r12, qword ptr [rbp - 0xd0]
    r12 = v8805;

    // 0x140d39073: mov r10, qword ptr [rbp - 0xa8]
    r10 = v12344;

    // 0x140d3907e: mov rax, qword ptr [rbp - 0x50]
    rax = v12493;

    // 0x140d39087: mov rax, qword ptr [rbp - 0x60]
    rax = v12687;

    // 0x140d39090: mov rax, qword ptr [rbp - 0x48]
    rax = v12561;

    // 0x140d3909c: seta al
    rax = t398;

    // 0x140d3909f: and r8b, r15b
    r8 = t399;

    // 0x140d390a2: or r14b, r8b
    r14 = t400;

    // 0x140d390a5: add esi, r9d
    rsi = t401;

    // 0x140d390a8: neg esi
    rsi = t402;

    // 0x140d390b0: sete cl
    rcx = t403;

    // 0x140d390b3: and cl, r14b
    rcx = t404;

    // 0x140d390b6: or cl, al
    rcx = t405;

    // 0x140d390b8: xor cl, dl
    rcx = t406;

    // 0x140d390ba: movzx eax, cl
    rax = t407;

    // 0x140d390bd: shl rax, 0x3f
    rax = t408;

    // 0x140d390c1: btr rdi, 0x3f
    rdi = t409;

    // 0x140d390c6: or rdi, rax
    rdi = t410;

    // 0x140d390d3: imul rax, qword ptr [rbp - 0x80]
    rax = t411;

    // 0x140d390d8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v12255;

    // 0x140d390df: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12647;

    // 0x140d390e3: or rsi, rdx
    rsi = v13566;

    // 0x140d390e6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10615;

    // 0x140d390ea: sub rcx, rdi
    rcx = t412;

    // 0x140d390ed: imul rcx, rsi
    rcx = v13577;

    // 0x140d390f1: add rcx, rdi
    rcx = t413;

    // 0x140d390f4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v12819;

    // 0x140d390f8: sub rdi, rsi
    rdi = t414;

    // 0x140d390fb: mov r8, qword ptr [rbp - 0x10]
    r8 = v12114;

    // 0x140d39103: sub rax, rsi
    rax = t415;

    // 0x140d39106: add rsi, rdi
    rsi = v13597;

    // 0x140d39109: sub rax, rdi
    rax = v13613;

    // 0x140d39110: mov rdi, rdx
    rdi = v13564;

    // 0x140d39113: add rax, rsi
    rax = v13621;

    // 0x140d3911e: mov rax, qword ptr [rbp - 0x78]
    rax = v10602;

    // 0x140d39122: mov r9, qword ptr [rbp - 8]
    r9 = v12183;

    // 0x140d39126: sub rax, r9
    rax = v13662;

    // 0x140d39129: mov rsi, qword ptr [rbp - 0x98]
    rsi = v12425;

    // 0x140d39130: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12539;

    // 0x140d39134: or rdx, rsi
    rdx = v13674;

    // 0x140d39137: imul rdx, rax
    rdx = t416;

    // 0x140d3913b: add rdx, r9
    rdx = v13685;

    // 0x140d3914e: mov rax, qword ptr [rbp - 0xd8]
    rax = v10628;

    // 0x140d39155: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12168;

    // 0x140d3915c: sub rax, rcx
    rax = v13719;

    // 0x140d3915f: imul rax, qword ptr [rbp - 0x38]
    rax = t417;

    // 0x140d39164: add rax, rcx
    rax = v13731;

    // 0x140d3916f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11709;

    // 0x140d39173: mov rdx, qword ptr [rbp - 0x20]
    rdx = v12268;

    // 0x140d39177: sub rdx, rcx
    rdx = t418;

    // 0x140d39184: add rax, rdx
    rax = t419;

    // 0x140d39187: add rcx, qword ptr [rbp - 0x88]
    rcx = t420;

    // 0x140d3918e: mov rdx, rcx
    rdx = v13776;

    // 0x140d3919b: add rcx, rdx
    rcx = t421;

    // 0x140d391a2: add rcx, rax
    rcx = v13788;

    // 0x140d391b7: imul rax, rsi
    rax = t422;

    // 0x140d391c5: imul rcx, rsi
    rcx = t423;

    // 0x140d391d3: add rdx, rcx
    rdx = t424;

    // 0x140d391da: sub rcx, rdx
    rcx = v13827;

    // 0x140d391e7: add rsi, rcx
    rsi = t425;

    // 0x140d391ee: add rax, qword ptr [rbp - 0xc8]
    rax = t426;

    // 0x140d391f5: add rax, rdx
    rax = v13867;

    // 0x140d391f8: add rax, rsi
    rax = v13875;

    // 0x140d391fb: add rax, r10
    rax = t427;

    // 0x140d39208: add rcx, rax
    rcx = t428;

    // 0x140d39212: pop rbp
    rbp = v10351;

    // 0x140416606: mov rsp, r12
    rsp = v13419;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13434;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13447;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13460;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13643;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9294;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13689;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13589;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13735;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13941;

    // 0x14014ff7b: mov rax, rcx
    rax = v13935;

    // 0x14014ff88: mov r10, rsi
    r10 = v14069;

    // 0x14014ff8b: imul r10, r8
    r10 = t429;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14077;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t430;

    // 0x14014ff96: mov rcx, r10
    rcx = v14077;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t431;

    // 0x14014ff9d: shr rbx, cl
    rbx = t432;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13991;

    // 0x14014ffa3: xor rbx, r10
    rbx = t433;

    // 0x14014ffa6: imul rbx, r8
    rbx = t434;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t435;

    // 0x14014ffad: shl rax, 0x30
    rax = t436;

    // 0x14014ffb1: or rax, r9
    rax = t437;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t438;

    // 0x14014ffc9: neg rcx
    rcx = t439;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t440;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t441;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t442;

    // 0x14014fff8: imul rdx, rbx
    rdx = t443;

    // 0x140150003: sub r9, rdx
    r9 = t444;

    // 0x140150006: mov rdx, rax
    rdx = v14133;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t445;
    *(uint8_t*)0x7fff001fee4e = t446;
    *(uint8_t*)0x7fff001fee4d = t447;
    *(uint8_t*)0x7fff001fee4c = t448;
    *(uint8_t*)0x7fff001fee4b = t449;
    *(uint8_t*)0x7fff001fee4a = t450;
    *(uint8_t*)0x7fff001fee49 = t451;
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
    *(uint8_t*)0x7fff001fee77 = t452;
    *(uint8_t*)0x7fff001fee76 = t453;
    *(uint8_t*)0x7fff001fee75 = t454;
    *(uint8_t*)0x7fff001fee74 = t455;
    *(uint8_t*)0x7fff001fee73 = t456;
    *(uint8_t*)0x7fff001fee72 = t457;
    *(uint8_t*)0x7fff001fee71 = t458;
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
    *(uint8_t*)0x7fff001fee97 = t459;
    *(uint8_t*)0x7fff001fee96 = t460;
    *(uint8_t*)0x7fff001fee95 = t461;
    *(uint8_t*)0x7fff001fee94 = t462;
    *(uint8_t*)0x7fff001fee93 = t463;
    *(uint8_t*)0x7fff001fee92 = t464;
    *(uint8_t*)0x7fff001fee91 = t465;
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
    *(uint8_t*)0x7fff001feecf = t466;
    *(uint8_t*)0x7fff001feece = t467;
    *(uint8_t*)0x7fff001feecd = t468;
    *(uint8_t*)0x7fff001feecc = t469;
    *(uint8_t*)0x7fff001feecb = t470;
    *(uint8_t*)0x7fff001feeca = t471;
    *(uint8_t*)0x7fff001feec9 = t472;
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
    *(uint8_t*)0x7fff001fee27 = t473;
    *(uint8_t*)0x7fff001fee26 = t474;
    *(uint8_t*)0x7fff001fee25 = t475;
    *(uint8_t*)0x7fff001fee24 = t476;
    *(uint8_t*)0x7fff001fee23 = t477;
    *(uint8_t*)0x7fff001fee22 = t478;
    *(uint8_t*)0x7fff001fee21 = t479;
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
    *(uint8_t*)0x7fff001fef2f = t480;
    *(uint8_t*)0x7fff001fef2e = t481;
    *(uint8_t*)0x7fff001fef2d = t482;
    *(uint8_t*)0x7fff001fef2c = t483;
    *(uint8_t*)0x7fff001fef2b = t484;
    *(uint8_t*)0x7fff001fef2a = t485;
    *(uint8_t*)0x7fff001fef29 = t486;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t487;
    *(uint8_t*)0x7fff001fef3e = t488;
    *(uint8_t*)0x7fff001fef3d = t489;
    *(uint8_t*)0x7fff001fef3c = t490;
    *(uint8_t*)0x7fff001fef3b = t491;
    *(uint8_t*)0x7fff001fef3a = t492;
    *(uint8_t*)0x7fff001fef39 = t493;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t494;
    *(uint8_t*)0x7fff001fef46 = t495;
    *(uint8_t*)0x7fff001fef45 = t496;
    *(uint8_t*)0x7fff001fef44 = t497;
    *(uint8_t*)0x7fff001fef43 = t498;
    *(uint8_t*)0x7fff001fef42 = t499;
    *(uint8_t*)0x7fff001fef41 = t500;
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
    *(uint8_t*)0x7fff001fef67 = t501;
    *(uint8_t*)0x7fff001fef66 = t502;
    *(uint8_t*)0x7fff001fef65 = t503;
    *(uint8_t*)0x7fff001fef64 = t504;
    *(uint8_t*)0x7fff001fef63 = t505;
    *(uint8_t*)0x7fff001fef62 = t506;
    *(uint8_t*)0x7fff001fef61 = t507;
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
    *(uint8_t*)0x7fff001fef97 = t508;
    *(uint8_t*)0x7fff001fef96 = t509;
    *(uint8_t*)0x7fff001fef95 = t510;
    *(uint8_t*)0x7fff001fef94 = t511;
    *(uint8_t*)0x7fff001fef93 = t512;
    *(uint8_t*)0x7fff001fef92 = t513;
    *(uint8_t*)0x7fff001fef91 = t514;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t515;
    *(uint8_t*)0x7fff001fef9e = t516;
    *(uint8_t*)0x7fff001fef9d = t517;
    *(uint8_t*)0x7fff001fef9c = t518;
    *(uint8_t*)0x7fff001fef9b = t519;
    *(uint8_t*)0x7fff001fef9a = t520;
    *(uint8_t*)0x7fff001fef99 = t521;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t522;
    *(uint8_t*)0x7fff001fefb6 = t523;
    *(uint8_t*)0x7fff001fefb5 = t524;
    *(uint8_t*)0x7fff001fefb4 = t525;
    *(uint8_t*)0x7fff001fefb3 = t526;
    *(uint8_t*)0x7fff001fefb2 = t527;
    *(uint8_t*)0x7fff001fefb1 = t528;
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

    // 0x14038e761: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141976599: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419765aa: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1415c12d3: push rbp
    *(uint8_t*)0x7fff001fee37 = t501;
    *(uint8_t*)0x7fff001fee36 = t502;
    *(uint8_t*)0x7fff001fee35 = t503;
    *(uint8_t*)0x7fff001fee34 = t504;
    *(uint8_t*)0x7fff001fee33 = t505;
    *(uint8_t*)0x7fff001fee32 = t506;
    *(uint8_t*)0x7fff001fee31 = t507;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1415c12ed: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x400;

    // 0x1415c12f9: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2792;

    // 0x1415c1305: mov dword ptr [rbp - 0x10], edx
    *(uint32_t*)0x7fff001fee20 = 0x400000;

    // 0x1415c130a: cmp eax, 0x58
    *(bytes<0>*)<sym> = 0x400;

    // 0x1415c1323: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x400000;

    // 0x1415c135a: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x8271db0e87dc6008;

    // 0x1415c1361: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2972;

    // 0x1415c138e: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t529;
    *(uint8_t*)0x7fff001fecd6 = t530;
    *(uint8_t*)0x7fff001fecd5 = t531;
    *(uint8_t*)0x7fff001fecd4 = t532;
    *(uint8_t*)0x7fff001fecd3 = t533;
    *(uint8_t*)0x7fff001fecd2 = t534;
    *(uint8_t*)0x7fff001fecd1 = t535;
    *(uint64_t*)0x7fff001fecd0 = v3012;

    // 0x1415c13a5: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xe4b4d379af57b7e;

    // 0x1415c13ac: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3050;

    // 0x1415c13bd: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x4e656cf202337f36;

    // 0x1415c13c4: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v3080;

    // 0x1415c13cc: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3093;

    // 0x1415c13d8: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t536;
    *(uint8_t*)0x7fff001fed0e = t537;
    *(uint8_t*)0x7fff001fed0d = t538;
    *(uint8_t*)0x7fff001fed0c = t539;
    *(uint8_t*)0x7fff001fed0b = t540;
    *(uint8_t*)0x7fff001fed0a = t541;
    *(uint8_t*)0x7fff001fed09 = t542;
    *(uint64_t*)0x7fff001fed08 = v3106;

    // 0x1415c13e4: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t543;
    *(uint8_t*)0x7fff001fed06 = t544;
    *(uint8_t*)0x7fff001fed05 = t545;
    *(uint8_t*)0x7fff001fed04 = t546;
    *(uint8_t*)0x7fff001fed03 = t547;
    *(uint8_t*)0x7fff001fed02 = t548;
    *(uint8_t*)0x7fff001fed01 = t549;
    *(uint64_t*)0x7fff001fed00 = v3119;

    // 0x1415c13f0: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t550;
    *(uint8_t*)0x7fff001fee16 = t551;
    *(uint8_t*)0x7fff001fee15 = t552;
    *(uint8_t*)0x7fff001fee14 = t553;
    *(uint8_t*)0x7fff001fee13 = t554;
    *(uint8_t*)0x7fff001fee12 = t555;
    *(uint8_t*)0x7fff001fee11 = t556;
    *(uint64_t*)0x7fff001fee10 = v3132;

    // 0x1415c13fc: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t557;
    *(uint8_t*)0x7fff001fedce = t558;
    *(uint8_t*)0x7fff001fedcd = t559;
    *(uint8_t*)0x7fff001fedcc = t560;
    *(uint8_t*)0x7fff001fedcb = t561;
    *(uint8_t*)0x7fff001fedca = t562;
    *(uint8_t*)0x7fff001fedc9 = t563;
    *(uint64_t*)0x7fff001fedc8 = v3145;

    // 0x1415c1408: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3158;

    // 0x1415c1414: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3171;

    // 0x1415c1423: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t564;
    *(uint8_t*)0x7fff001fecf6 = t565;
    *(uint8_t*)0x7fff001fecf5 = t566;
    *(uint8_t*)0x7fff001fecf4 = t567;
    *(uint8_t*)0x7fff001fecf3 = t568;
    *(uint8_t*)0x7fff001fecf2 = t569;
    *(uint8_t*)0x7fff001fecf1 = t570;
    *(uint64_t*)0x7fff001fecf0 = v3184;

    // 0x1415c1432: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v3197;

    // 0x1415c1441: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t571;
    *(uint8_t*)0x7fff001fedf6 = t572;
    *(uint8_t*)0x7fff001fedf5 = t573;
    *(uint8_t*)0x7fff001fedf4 = t574;
    *(uint8_t*)0x7fff001fedf3 = t575;
    *(uint8_t*)0x7fff001fedf2 = t576;
    *(uint8_t*)0x7fff001fedf1 = t577;
    *(uint64_t*)0x7fff001fedf0 = v3210;

    // 0x1415c144d: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t578;
    *(uint8_t*)0x7fff001fecee = t579;
    *(uint8_t*)0x7fff001feced = t580;
    *(uint8_t*)0x7fff001fecec = t581;
    *(uint8_t*)0x7fff001feceb = t582;
    *(uint8_t*)0x7fff001fecea = t583;
    *(uint8_t*)0x7fff001fece9 = t584;
    *(uint64_t*)0x7fff001fece8 = v3223;

    // 0x1415c145c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3236;

    // 0x1415c146b: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3249;

    // 0x1415c147a: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t585;
    *(uint8_t*)0x7fff001fecce = t586;
    *(uint8_t*)0x7fff001feccd = t587;
    *(uint8_t*)0x7fff001feccc = t588;
    *(uint8_t*)0x7fff001feccb = t589;
    *(uint8_t*)0x7fff001fecca = t590;
    *(uint8_t*)0x7fff001fecc9 = t591;
    *(uint64_t*)0x7fff001fecc8 = v3262;

    // 0x1415c1485: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3275;

    // 0x1415c1496: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4e656cf202337f35;

    // 0x1415c14a5: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t592;
    *(uint8_t*)0x7fff001fedc6 = t593;
    *(uint8_t*)0x7fff001fedc5 = t594;
    *(uint8_t*)0x7fff001fedc4 = t595;
    *(uint8_t*)0x7fff001fedc3 = t596;
    *(uint8_t*)0x7fff001fedc2 = t597;
    *(uint8_t*)0x7fff001fedc1 = t598;
    *(uint64_t*)0x7fff001fedc0 = v3025;

    // 0x1415c14b9: mov eax, ebx
    *(bytes<0>*)<sym> = t599;

    // 0x1415c14f1: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1529: cmp rax, r10
    *(bytes<0>*)<sym> = v3459;

    // 0x1415c1545: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1561: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v2953;

    // 0x1415c158a: mov qword ptr [r9 + rdi], rbx
    *(uint64_t*)0x7fff001fed90 = v3557;

    // 0x1415c159e: cmp rdi, r10
    *(bytes<0>*)<sym> = v3600;

    // 0x1415c15c2: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3347;

    // 0x1415c15ca: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x1415c15f4: cmp eax, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = 0x38;

    // 0x1415c1606: cmp edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c16c2: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3866;

    // 0x1415c170f: mov qword ptr [r11 + rdx], rcx
    *(uint8_t*)0x7fff001fed97 = t600;
    *(uint8_t*)0x7fff001fed96 = t601;
    *(uint8_t*)0x7fff001fed95 = t602;
    *(uint8_t*)0x7fff001fed94 = t603;
    *(uint8_t*)0x7fff001fed93 = t604;
    *(uint8_t*)0x7fff001fed92 = t605;
    *(uint8_t*)0x7fff001fed91 = t606;
    *(uint64_t*)0x7fff001fed90 = v4083;

    // 0x1415c172b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c173f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4132;

    // 0x1415c1806: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = v4086;
    *(uint8_t*)0x7fff001fed2e = v4087;
    *(uint8_t*)0x7fff001fed2d = v4088;
    *(uint8_t*)0x7fff001fed2c = v4089;
    *(uint8_t*)0x7fff001fed2b = v4090;
    *(uint8_t*)0x7fff001fed2a = v4091;
    *(uint8_t*)0x7fff001fed29 = v4092;
    *(uint64_t*)0x7fff001fed28 = v4275;

    // 0x1415c181a: cmp r9, 0x18
    *(bytes<0>*)<sym> = t607;

    // 0x1415c181e: mov ebx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1415c1820: adc ebx, 0
    *(bytes<0>*)<sym> = t609;

    // 0x1415c1864: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = v4086;
    *(uint8_t*)0x7fff001fedbe = v4087;
    *(uint8_t*)0x7fff001fedbd = v4088;
    *(uint8_t*)0x7fff001fedbc = v4089;
    *(uint8_t*)0x7fff001fedbb = v4090;
    *(uint8_t*)0x7fff001fedba = v4091;
    *(uint8_t*)0x7fff001fedb9 = v4092;
    *(uint64_t*)0x7fff001fedb8 = v4526;

    // 0x1415c18b9: cmp r9, 0x20
    *(bytes<0>*)<sym> = t610;

    // 0x1415c18bd: adc edx, 0
    *(bytes<0>*)<sym> = t611;

    // 0x1415c1920: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v4768;

    // 0x1415c19a1: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = v4086;
    *(uint8_t*)0x7fff001fedc6 = v4087;
    *(uint8_t*)0x7fff001fedc5 = v4088;
    *(uint8_t*)0x7fff001fedc4 = v4089;
    *(uint8_t*)0x7fff001fedc3 = v4090;
    *(uint8_t*)0x7fff001fedc2 = v4091;
    *(uint8_t*)0x7fff001fedc1 = v4092;
    *(uint64_t*)0x7fff001fedc0 = v4951;

    // 0x1415c1a2c: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v5091;

    // 0x1415c1a4c: mov qword ptr [rdx + rsi], r8
    *(uint8_t*)0x7fff001fed97 = t612;
    *(uint8_t*)0x7fff001fed96 = t613;
    *(uint8_t*)0x7fff001fed95 = t614;
    *(uint8_t*)0x7fff001fed94 = t615;
    *(uint8_t*)0x7fff001fed93 = t616;
    *(uint8_t*)0x7fff001fed92 = t617;
    *(uint8_t*)0x7fff001fed91 = t618;
    *(uint64_t*)0x7fff001fed90 = v5136;

    // 0x1415c1a8b: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0xc6;
    *(uint8_t*)0x7fff001fed26 = 0xe7;
    *(uint8_t*)0x7fff001fed25 = 0x31;
    *(uint8_t*)0x7fff001fed24 = 0x76;
    *(uint8_t*)0x7fff001fed23 = 0xf8;
    *(uint8_t*)0x7fff001fed22 = 0x3c;
    *(uint8_t*)0x7fff001fed21 = 0x19;
    *(uint64_t*)0x7fff001fed20 = v5208;

    // 0x1415c1aa1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0xd8;
    *(uint8_t*)0x7fff001fed1e = 0x7b;
    *(uint8_t*)0x7fff001fed1d = 0x84;
    *(uint8_t*)0x7fff001fed1c = 0xb8;
    *(uint8_t*)0x7fff001fed1b = 0x69;
    *(uint8_t*)0x7fff001fed1a = 0x3;
    *(uint8_t*)0x7fff001fed19 = 0x41;
    *(uint64_t*)0x7fff001fed18 = v5235;

    // 0x1415c1aac: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v5254;

    // 0x1415c1b04: movdqu xmmword ptr [rsi + rdx], xmm0
    *(uint128_t*)0x7fff001fed90 = 0xffffffffffffffffd87b84b8690341f8;

    // 0x1415c1b97: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001fed97 = t619;
    *(uint8_t*)0x7fff001fed96 = t620;
    *(uint8_t*)0x7fff001fed95 = t621;
    *(uint8_t*)0x7fff001fed94 = t622;
    *(uint8_t*)0x7fff001fed93 = t623;
    *(uint8_t*)0x7fff001fed92 = t624;
    *(uint8_t*)0x7fff001fed91 = t625;
    *(uint64_t*)0x7fff001fed90 = v5511;

    // 0x1415c1bde: mov dword ptr [rsi + rax], edx
    *(uint32_t*)0x7fff001fed90 = 0xb30449fc;

    // 0x1415c1be1: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = v4086;
    *(uint8_t*)0x7fff001fed36 = v4087;
    *(uint8_t*)0x7fff001fed35 = v4088;
    *(uint8_t*)0x7fff001fed34 = v4089;
    *(uint8_t*)0x7fff001fed33 = v4090;
    *(uint8_t*)0x7fff001fed32 = v4091;
    *(uint8_t*)0x7fff001fed31 = v4092;
    *(uint64_t*)0x7fff001fed30 = v4753;

    // 0x1415c1bfd: cmp rax, 8
    *(bytes<0>*)<sym> = t626;

    // 0x1415c1c01: adc r10d, 0
    *(bytes<0>*)<sym> = t627;

    // 0x1415c1c0c: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t628;
    *(uint8_t*)0x7fff001fed8e = t629;
    *(uint8_t*)0x7fff001fed8d = t630;
    *(uint8_t*)0x7fff001fed8c = t631;
    *(uint8_t*)0x7fff001fed8b = t632;
    *(uint8_t*)0x7fff001fed8a = t633;
    *(uint8_t*)0x7fff001fed89 = t634;
    *(uint64_t*)0x7fff001fed88 = v5658;

    // 0x1415c1c21: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t635;
    *(uint8_t*)0x7fff001fee0e = t636;
    *(uint8_t*)0x7fff001fee0d = t637;
    *(uint8_t*)0x7fff001fee0c = t638;
    *(uint8_t*)0x7fff001fee0b = t639;
    *(uint8_t*)0x7fff001fee0a = t640;
    *(uint8_t*)0x7fff001fee09 = t641;
    *(uint64_t*)0x7fff001fee08 = v5686;

    // 0x1415c1cb3: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x44;
    *(uint8_t*)0x7fff001fed56 = 0xe4;
    *(uint8_t*)0x7fff001fed55 = 0xf1;
    *(uint8_t*)0x7fff001fed54 = 0x4;
    *(uint8_t*)0x7fff001fed53 = 0xde;
    *(uint8_t*)0x7fff001fed52 = 0x51;
    *(uint8_t*)0x7fff001fed51 = 0xcf;
    *(uint64_t*)0x7fff001fed50 = v5874;

    // 0x1415c1d04: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t642;

    // 0x1415c1d34: mov eax, r10d
    *(bytes<0>*)<sym> = t642;

    // 0x1415c1d37: and eax, r14d
    *(bytes<0>*)<sym> = t643;

    // 0x1415c1d3a: and edx, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x1415c1d3d: and r8d, r14d
    *(bytes<0>*)<sym> = t644;

    // 0x1415c1d4e: lea r9d, [r15 + r12]
    *(bytes<0>*)<sym> = t645;

    // 0x1415c1d52: and r12d, r14d
    *(bytes<0>*)<sym> = t646;

    // 0x1415c1d57: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1d5e: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1d6a: and edi, r14d
    *(bytes<0>*)<sym> = t647;

    // 0x1415c1d73: and r14d, r9d
    *(bytes<0>*)<sym> = t648;

    // 0x1415c1d98: cmp r12d, edi
    *(bytes<0>*)<sym> = t649;

    // 0x1415c1da2: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1db3: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1dbe: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415c1de8: movzx eax, r10b
    *(bytes<0>*)<sym> = t650;
    *(bytes<0>*)<sym> = t651;

    // 0x1415c1df3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t652;
    *(uint8_t*)0x7fff001fed4e = t653;
    *(uint8_t*)0x7fff001fed4d = t654;
    *(uint8_t*)0x7fff001fed4c = t655;
    *(uint8_t*)0x7fff001fed4b = t656;
    *(uint8_t*)0x7fff001fed4a = t657;
    *(uint8_t*)0x7fff001fed49 = t658;
    *(uint64_t*)0x7fff001fed48 = v6377;

    // 0x1415c1e73: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t659;
    *(uint8_t*)0x7fff001fed5e = t660;
    *(uint8_t*)0x7fff001fed5d = t661;
    *(uint8_t*)0x7fff001fed5c = t662;
    *(uint8_t*)0x7fff001fed5b = t663;
    *(uint8_t*)0x7fff001fed5a = t664;
    *(uint8_t*)0x7fff001fed59 = t665;
    *(uint64_t*)0x7fff001fed58 = v6507;

    // 0x1415c1eb1: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v6579;

    // 0x1415c1f9f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6851;

    // 0x1415c1fb8: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6879;

    // 0x1415c1feb: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x45;
    *(uint8_t*)0x7fff001fed3e = 0xc1;
    *(uint8_t*)0x7fff001fed3d = 0x3a;
    *(uint8_t*)0x7fff001fed3c = 0xcc;
    *(uint8_t*)0x7fff001fed3b = 0x1f;
    *(uint8_t*)0x7fff001fed3a = 0x22;
    *(uint8_t*)0x7fff001fed39 = 0x28;
    *(uint64_t*)0x7fff001fed38 = v6950;

    // 0x1415c210a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7288;

    // 0x1415c2126: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7320;

    // 0x1415c2159: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x26;
    *(uint8_t*)0x7fff001fed46 = 0x8e;
    *(uint8_t*)0x7fff001fed45 = 0x20;
    *(uint8_t*)0x7fff001fed44 = 0x75;
    *(uint8_t*)0x7fff001fed43 = 0xf9;
    *(uint8_t*)0x7fff001fed42 = 0xb1;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v7391;

    // 0x1415c21f2: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7574;

    // 0x1415c2207: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x13a1a61581ea5a17;

    // 0x1415c2247: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6ab0262d2d8b214b;

    // 0x1415c228b: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd496571e6f119f08;

    // 0x1415c22d1: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001fed97 = t666;
    *(uint8_t*)0x7fff001fed96 = t667;
    *(uint8_t*)0x7fff001fed95 = t668;
    *(uint8_t*)0x7fff001fed94 = t669;
    *(uint8_t*)0x7fff001fed93 = t670;
    *(uint8_t*)0x7fff001fed92 = t671;
    *(uint8_t*)0x7fff001fed91 = t672;
    *(uint64_t*)0x7fff001fed90 = v7804;

    // 0x1415c233e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7921;

    // 0x1415c2345: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v7975;

    // 0x1415c23d4: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v8186;

    // 0x1415c24c3: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v8536;

    // 0x1415c24e1: mov eax, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x1415c24e9: and eax, edi
    *(bytes<0>*)<sym> = t674;

    // 0x1415c24f2: lea esi, [r8 - 1]
    *(bytes<0>*)<sym> = t675;

    // 0x1415c24f6: and esi, edi
    *(bytes<0>*)<sym> = t676;

    // 0x1415c24fb: cmp esi, edi
    *(bytes<0>*)<sym> = t677;

    // 0x1415c2509: cmp eax, esi
    *(bytes<0>*)<sym> = t678;

    // 0x1415c250f: lea r11d, [r12 + r13]
    *(bytes<0>*)<sym> = t679;

    // 0x1415c2516: sub eax, edi
    *(bytes<0>*)<sym> = t680;

    // 0x1415c251f: mov esi, r8d
    *(bytes<0>*)<sym> = t673;

    // 0x1415c2522: and esi, 0x7fffff
    *(bytes<0>*)<sym> = t681;

    // 0x1415c252b: and r9d, r15d
    *(bytes<0>*)<sym> = t682;

    // 0x1415c2532: mov ebx, r8d
    *(bytes<0>*)<sym> = t683;

    // 0x1415c2535: or ebx, 3
    *(bytes<0>*)<sym> = t684;

    // 0x1415c253a: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = t685;

    // 0x1415c2544: lea r11d, [r12 + r13]
    *(bytes<0>*)<sym> = t679;

    // 0x1415c2548: dec r11d
    *(bytes<0>*)<sym> = t686;

    // 0x1415c254b: and eax, r13d
    *(bytes<0>*)<sym> = t687;

    // 0x1415c254e: and r11d, r15d
    *(bytes<0>*)<sym> = t688;

    // 0x1415c2554: cmp r11d, r15d
    *(bytes<0>*)<sym> = t689;

    // 0x1415c255b: or r13d, eax
    *(bytes<0>*)<sym> = t690;

    // 0x1415c255e: cmp r9d, r11d
    *(bytes<0>*)<sym> = t691;

    // 0x1415c256c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8807;

    // 0x1415c2570: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t692;
    *(uint8_t*)0x7fff001fee4e = t693;
    *(uint8_t*)0x7fff001fee4d = t694;
    *(uint8_t*)0x7fff001fee4c = t695;
    *(uint8_t*)0x7fff001fee4b = t696;
    *(uint8_t*)0x7fff001fee4a = t697;
    *(uint8_t*)0x7fff001fee49 = t698;
    *(uint64_t*)0x7fff001fee48 = v8208;

    // 0x1415c2575: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t699;
    *(uint8_t*)0x7fff001fee76 = t700;
    *(uint8_t*)0x7fff001fee75 = t701;
    *(uint8_t*)0x7fff001fee74 = t702;
    *(uint8_t*)0x7fff001fee73 = t703;
    *(uint8_t*)0x7fff001fee72 = t704;
    *(uint8_t*)0x7fff001fee71 = t705;
    *(uint64_t*)0x7fff001fee70 = v8454;

    // 0x1415c257d: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t706;
    *(uint8_t*)0x7fff001feece = t707;
    *(uint8_t*)0x7fff001feecd = t708;
    *(uint8_t*)0x7fff001feecc = t709;
    *(uint8_t*)0x7fff001feecb = t710;
    *(uint8_t*)0x7fff001feeca = t711;
    *(uint8_t*)0x7fff001feec9 = t712;
    *(uint64_t*)0x7fff001feec8 = v8583;

    // 0x1415c2588: movzx eax, dil
    *(bytes<0>*)<sym> = t713;
    *(bytes<0>*)<sym> = t714;

    // 0x1415c258c: add eax, ebx
    *(bytes<0>*)<sym> = t715;

    // 0x1415c258e: add r13d, r8d
    *(bytes<0>*)<sym> = t716;

    // 0x1415c2591: sub r13d, eax
    *(bytes<0>*)<sym> = t717;

    // 0x1415c25a1: add r13d, 3
    *(bytes<0>*)<sym> = t718;

    // 0x1415c2645: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t719;
    *(uint8_t*)0x7fff001fef2e = t720;
    *(uint8_t*)0x7fff001fef2d = t721;
    *(uint8_t*)0x7fff001fef2c = t722;
    *(uint8_t*)0x7fff001fef2b = t723;
    *(uint8_t*)0x7fff001fef2a = t724;
    *(uint8_t*)0x7fff001fef29 = t725;
    *(uint64_t*)0x7fff001fef28 = v9104;

    // 0x1415c26da: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t726;
    *(uint8_t*)0x7fff001fef36 = t727;
    *(uint8_t*)0x7fff001fef35 = t728;
    *(uint8_t*)0x7fff001fef34 = t729;
    *(uint8_t*)0x7fff001fef33 = t730;
    *(uint8_t*)0x7fff001fef32 = t731;
    *(uint8_t*)0x7fff001fef31 = t732;
    *(uint64_t*)0x7fff001fef30 = v9294;

    // 0x1415c27cd: mov qword ptr [r12 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t733;
    *(uint8_t*)0x7fff001fef96 = t734;
    *(uint8_t*)0x7fff001fef95 = t735;
    *(uint8_t*)0x7fff001fef94 = t736;
    *(uint8_t*)0x7fff001fef93 = t737;
    *(uint8_t*)0x7fff001fef92 = t738;
    *(uint8_t*)0x7fff001fef91 = t739;
    *(uint64_t*)0x7fff001fef90 = v9552;

    // 0x1415c27e8: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t740;
    *(uint8_t*)0x7fff001fef9e = t741;
    *(uint8_t*)0x7fff001fef9d = t742;
    *(uint8_t*)0x7fff001fef9c = t743;
    *(uint8_t*)0x7fff001fef9b = t744;
    *(uint8_t*)0x7fff001fef9a = t745;
    *(uint8_t*)0x7fff001fef99 = t746;
    *(uint64_t*)0x7fff001fef98 = v9591;

    // 0x1415c2867: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v9736;

    // 0x1415c286f: mov qword ptr [r12 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v9728;

    // 0x1415c2949: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t747;
    *(uint8_t*)0x7fff001fefb6 = t748;
    *(uint8_t*)0x7fff001fefb5 = t749;
    *(uint8_t*)0x7fff001fefb4 = t750;
    *(uint8_t*)0x7fff001fefb3 = t751;
    *(uint8_t*)0x7fff001fefb2 = t752;
    *(uint8_t*)0x7fff001fefb1 = t753;
    *(uint64_t*)0x7fff001fefb0 = v10007;

    // 0x1415c29c0: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v10126;

    // 0x140d38737: push rbp
    *(uint8_t*)0x7fff001fee37 = t754;
    *(uint8_t*)0x7fff001fee36 = t755;
    *(uint8_t*)0x7fff001fee35 = t756;
    *(uint8_t*)0x7fff001fee34 = t757;
    *(uint8_t*)0x7fff001fee33 = t758;
    *(uint8_t*)0x7fff001fee32 = t759;
    *(uint8_t*)0x7fff001fee31 = t760;
    *(uint64_t*)0x7fff001fee30 = v10351;

    // 0x140d38746: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x89;
    *(uint8_t*)0x7fff001fedae = 0xe5;
    *(uint8_t*)0x7fff001fedad = 0x4c;
    *(uint8_t*)0x7fff001fedac = 0x75;
    *(uint8_t*)0x7fff001fedab = 0x18;
    *(uint8_t*)0x7fff001fedaa = 0x92;
    *(uint8_t*)0x7fff001feda9 = 0x71;
    *(uint64_t*)0x7fff001feda8 = v10378;

    // 0x140d38752: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t761;
    *(uint8_t*)0x7fff001fede6 = t762;
    *(uint8_t*)0x7fff001fede5 = t763;
    *(uint8_t*)0x7fff001fede4 = t764;
    *(uint8_t*)0x7fff001fede3 = t765;
    *(uint8_t*)0x7fff001fede2 = t766;
    *(uint8_t*)0x7fff001fede1 = t767;
    *(uint64_t*)0x7fff001fede0 = v10391;

    // 0x140d3875b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t768;
    *(uint8_t*)0x7fff001fedd6 = t769;
    *(uint8_t*)0x7fff001fedd5 = t770;
    *(uint8_t*)0x7fff001fedd4 = t771;
    *(uint8_t*)0x7fff001fedd3 = t772;
    *(uint8_t*)0x7fff001fedd2 = t773;
    *(uint8_t*)0x7fff001fedd1 = t774;
    *(uint64_t*)0x7fff001fedd0 = v10404;

    // 0x140d38769: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t775;
    *(uint8_t*)0x7fff001fedf6 = t776;
    *(uint8_t*)0x7fff001fedf5 = t777;
    *(uint8_t*)0x7fff001fedf4 = t778;
    *(uint8_t*)0x7fff001fedf3 = t779;
    *(uint8_t*)0x7fff001fedf2 = t780;
    *(uint8_t*)0x7fff001fedf1 = t781;
    *(uint64_t*)0x7fff001fedf0 = v10419;

    // 0x140d3878a: cmp rcx, 0x30
    *(bytes<0>*)<sym> = 0x400;

    // 0x140d387a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xecb5631261eef8b1;

    // 0x140d387b5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xecb5631261eef8b2;

    // 0x140d387e3: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t782;
    *(uint8_t*)0x7fff001fee06 = t783;
    *(uint8_t*)0x7fff001fee05 = t784;
    *(uint8_t*)0x7fff001fee04 = t785;
    *(uint8_t*)0x7fff001fee03 = t786;
    *(uint8_t*)0x7fff001fee02 = t787;
    *(uint8_t*)0x7fff001fee01 = t788;
    *(uint64_t*)0x7fff001fee00 = v10548;

    // 0x140d387ef: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10561;

    // 0x140d38803: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t789;
    *(uint8_t*)0x7fff001fedb6 = t790;
    *(uint8_t*)0x7fff001fedb5 = t791;
    *(uint8_t*)0x7fff001fedb4 = t792;
    *(uint8_t*)0x7fff001fedb3 = t793;
    *(uint8_t*)0x7fff001fedb2 = t794;
    *(uint8_t*)0x7fff001fedb1 = t795;
    *(uint64_t*)0x7fff001fedb0 = v10576;

    // 0x140d3880f: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t796;
    *(uint8_t*)0x7fff001fee26 = t797;
    *(uint8_t*)0x7fff001fee25 = t798;
    *(uint8_t*)0x7fff001fee24 = t799;
    *(uint8_t*)0x7fff001fee23 = t800;
    *(uint8_t*)0x7fff001fee22 = t801;
    *(uint8_t*)0x7fff001fee21 = t802;
    *(uint64_t*)0x7fff001fee20 = v10589;

    // 0x140d3881b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t803;
    *(uint8_t*)0x7fff001fedbe = t804;
    *(uint8_t*)0x7fff001fedbd = t805;
    *(uint8_t*)0x7fff001fedbc = t806;
    *(uint8_t*)0x7fff001fedbb = t807;
    *(uint8_t*)0x7fff001fedba = t808;
    *(uint8_t*)0x7fff001fedb9 = t809;
    *(uint64_t*)0x7fff001fedb8 = v10602;

    // 0x140d38827: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t810;
    *(uint8_t*)0x7fff001fedde = t811;
    *(uint8_t*)0x7fff001feddd = t812;
    *(uint8_t*)0x7fff001feddc = t813;
    *(uint8_t*)0x7fff001feddb = t814;
    *(uint8_t*)0x7fff001fedda = t815;
    *(uint8_t*)0x7fff001fedd9 = t816;
    *(uint64_t*)0x7fff001fedd8 = v10615;

    // 0x140d38833: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t817;
    *(uint8_t*)0x7fff001fed5e = t818;
    *(uint8_t*)0x7fff001fed5d = t819;
    *(uint8_t*)0x7fff001fed5c = t820;
    *(uint8_t*)0x7fff001fed5b = t821;
    *(uint8_t*)0x7fff001fed5a = t822;
    *(uint8_t*)0x7fff001fed59 = t823;
    *(uint64_t*)0x7fff001fed58 = v10628;

    // 0x140d3883a: mov word ptr [rsi + rax], di
    *(uint8_t*)0x600000000431 = 0x1;
    *(uint8_t*)0x600000000430 = 0x1;
    *(uint16_t*)0x600000000430 = 0x101;

    // 0x140d388a1: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v8805;

    // 0x140d388e8: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t824;
    *(uint8_t*)0x7fff001fedee = t825;
    *(uint8_t*)0x7fff001feded = t826;
    *(uint8_t*)0x7fff001fedec = t827;
    *(uint8_t*)0x7fff001fedeb = t828;
    *(uint8_t*)0x7fff001fedea = t829;
    *(uint8_t*)0x7fff001fede9 = t830;
    *(uint64_t*)0x7fff001fede8 = v10660;

    // 0x140d3891e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t831;
    *(uint8_t*)0x7fff001fee1e = t832;
    *(uint8_t*)0x7fff001fee1d = t833;
    *(uint8_t*)0x7fff001fee1c = t834;
    *(uint8_t*)0x7fff001fee1b = t835;
    *(uint8_t*)0x7fff001fee1a = t836;
    *(uint8_t*)0x7fff001fee19 = t837;
    *(uint64_t*)0x7fff001fee18 = v10812;

    // 0x140d3897c: cmp r13, rax
    *(bytes<0>*)<sym> = t838;

    // 0x140d38987: and ecx, r10d
    *(bytes<0>*)<sym> = t839;

    // 0x140d389ae: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v11070;

    // 0x140d389fd: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v10574;

    // 0x140d38a4f: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t840;
    *(uint8_t*)0x7fff001fee16 = t841;
    *(uint8_t*)0x7fff001fee15 = t842;
    *(uint8_t*)0x7fff001fee14 = t843;
    *(uint8_t*)0x7fff001fee13 = t844;
    *(uint8_t*)0x7fff001fee12 = t845;
    *(uint8_t*)0x7fff001fee11 = t846;
    *(uint64_t*)0x7fff001fee10 = v11048;

    // 0x140d38aab: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x49;
    *(uint8_t*)0x7fff001fed76 = 0x56;
    *(uint8_t*)0x7fff001fed75 = 0xe0;
    *(uint8_t*)0x7fff001fed74 = 0xcc;
    *(uint8_t*)0x7fff001fed73 = 0xb4;
    *(uint8_t*)0x7fff001fed72 = 0x47;
    *(uint8_t*)0x7fff001fed71 = 0xd8;
    *(uint64_t*)0x7fff001fed70 = v11375;

    // 0x140d38af3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x14;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v11452;

    // 0x140d38bd1: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t847;
    *(uint8_t*)0x7fff001fee0e = t848;
    *(uint8_t*)0x7fff001fee0d = t849;
    *(uint8_t*)0x7fff001fee0c = t850;
    *(uint8_t*)0x7fff001fee0b = t851;
    *(uint8_t*)0x7fff001fee0a = t852;
    *(uint8_t*)0x7fff001fee09 = t853;
    *(uint64_t*)0x7fff001fee08 = v11709;

    // 0x140d38c24: cmp r13, rcx
    *(bytes<0>*)<sym> = t854;

    // 0x140d38c53: and eax, r10d
    *(bytes<0>*)<sym> = t855;

    // 0x140d38d27: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12114;

    // 0x140d38d62: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v12168;

    // 0x140d38d77: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v12183;

    // 0x140d38da8: or r10d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t856;

    // 0x140d38dbd: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t857;
    *(uint8_t*)0x7fff001fee16 = t858;
    *(uint8_t*)0x7fff001fee15 = t859;
    *(uint8_t*)0x7fff001fee14 = t860;
    *(uint8_t*)0x7fff001fee13 = t861;
    *(uint8_t*)0x7fff001fee12 = t862;
    *(uint8_t*)0x7fff001fee11 = t863;
    *(uint64_t*)0x7fff001fee10 = v12268;

    // 0x140d38df5: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t864;
    *(uint8_t*)0x7fff001fed8e = t865;
    *(uint8_t*)0x7fff001fed8d = t866;
    *(uint8_t*)0x7fff001fed8c = t867;
    *(uint8_t*)0x7fff001fed8b = t868;
    *(uint8_t*)0x7fff001fed8a = t869;
    *(uint8_t*)0x7fff001fed89 = t870;
    *(uint64_t*)0x7fff001fed88 = v12344;

    // 0x140d38e51: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t871;
    *(uint8_t*)0x7fff001fede6 = t872;
    *(uint8_t*)0x7fff001fede5 = t873;
    *(uint8_t*)0x7fff001fede4 = t874;
    *(uint8_t*)0x7fff001fede3 = t875;
    *(uint8_t*)0x7fff001fede2 = t876;
    *(uint8_t*)0x7fff001fede1 = t877;
    *(uint64_t*)0x7fff001fede0 = v12493;

    // 0x140d38e65: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12255;

    // 0x140d38e6f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12539;

    // 0x140d38e7a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t878;
    *(uint8_t*)0x7fff001fedee = t879;
    *(uint8_t*)0x7fff001feded = t880;
    *(uint8_t*)0x7fff001fedec = t881;
    *(uint8_t*)0x7fff001fedeb = t882;
    *(uint8_t*)0x7fff001fedea = t883;
    *(uint8_t*)0x7fff001fede9 = t884;
    *(uint64_t*)0x7fff001fede8 = v12561;

    // 0x140d38ea9: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t885;
    *(uint8_t*)0x7fff001fed9e = t886;
    *(uint8_t*)0x7fff001fed9d = t887;
    *(uint8_t*)0x7fff001fed9c = t888;
    *(uint8_t*)0x7fff001fed9b = t889;
    *(uint8_t*)0x7fff001fed9a = t890;
    *(uint8_t*)0x7fff001fed99 = t891;
    *(uint64_t*)0x7fff001fed98 = v12425;

    // 0x140d38eb0: and edi, edx
    *(bytes<0>*)<sym> = t892;

    // 0x140d38eb5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12647;

    // 0x140d38ebc: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t893;
    *(uint8_t*)0x7fff001fedfe = t894;
    *(uint8_t*)0x7fff001fedfd = t895;
    *(uint8_t*)0x7fff001fedfc = t896;
    *(uint8_t*)0x7fff001fedfb = t897;
    *(uint8_t*)0x7fff001fedfa = t898;
    *(uint8_t*)0x7fff001fedf9 = t899;
    *(uint64_t*)0x7fff001fedf8 = v12665;

    // 0x140d38ec7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t900;
    *(uint8_t*)0x7fff001fedd6 = t901;
    *(uint8_t*)0x7fff001fedd5 = t902;
    *(uint8_t*)0x7fff001fedd4 = t903;
    *(uint8_t*)0x7fff001fedd3 = t904;
    *(uint8_t*)0x7fff001fedd2 = t905;
    *(uint8_t*)0x7fff001fedd1 = t906;
    *(uint64_t*)0x7fff001fedd0 = v12687;

    // 0x140d38eeb: or edi, r8d
    *(bytes<0>*)<sym> = t907;

    // 0x140d38eee: cmp rcx, rdx
    *(bytes<0>*)<sym> = v12717;

    // 0x140d38ef1: adc esi, r8d
    *(bytes<0>*)<sym> = t908;

    // 0x140d38ef7: cmp rcx, rax
    *(bytes<0>*)<sym> = v12717;

    // 0x140d38efa: sbb esi, edi
    *(bytes<0>*)<sym> = t909;

    // 0x140d38f11: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t910;
    *(uint8_t*)0x7fff001fedf6 = t911;
    *(uint8_t*)0x7fff001fedf5 = t912;
    *(uint8_t*)0x7fff001fedf4 = t913;
    *(uint8_t*)0x7fff001fedf3 = t914;
    *(uint8_t*)0x7fff001fedf2 = t915;
    *(uint8_t*)0x7fff001fedf1 = t916;
    *(uint64_t*)0x7fff001fedf0 = v12819;

    // 0x140d38f1c: or eax, ecx
    *(bytes<0>*)<sym> = t917;

    // 0x140d38f1e: lea esi, [rbx + rcx]
    *(bytes<0>*)<sym> = t917;

    // 0x140d38f2b: mov eax, ecx
    *(bytes<0>*)<sym> = t917;

    // 0x140d38f2d: and eax, r11d
    *(bytes<0>*)<sym> = t918;

    // 0x140d38f30: and ebx, r11d
    *(bytes<0>*)<sym> = t919;

    // 0x140d38f44: mov edi, ecx
    *(bytes<0>*)<sym> = t920;

    // 0x140d38f46: and edi, r11d
    *(bytes<0>*)<sym> = t921;

    // 0x140d38f49: lea r9d, [rdx + rcx]
    *(bytes<0>*)<sym> = t920;

    // 0x140d38f4d: or ecx, edx
    *(bytes<0>*)<sym> = t920;

    // 0x140d38f52: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d38f5a: cmp esi, ebx
    *(bytes<0>*)<sym> = t922;

    // 0x140d38f5f: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t923;
    *(uint32_t*)0x7fff001fedcc = t924;

    // 0x140d38f6b: sub r9d, eax
    *(bytes<0>*)<sym> = t925;

    // 0x140d38f78: and r10d, r11d
    *(bytes<0>*)<sym> = t926;

    // 0x140d38f7b: and r15d, r11d
    *(bytes<0>*)<sym> = t927;

    // 0x140d38f85: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v13033;

    // 0x140d38f93: mov eax, r9d
    *(bytes<0>*)<sym> = t928;

    // 0x140d38f96: and eax, r11d
    *(bytes<0>*)<sym> = t929;

    // 0x140d38f99: mov dword ptr [rbp - 0x6c], eax
    *(uint8_t*)0x7fff001fedc7 = t930;
    *(uint8_t*)0x7fff001fedc6 = t931;
    *(uint8_t*)0x7fff001fedc5 = t932;
    *(uint8_t*)0x7fff001fedc4 = t933;
    *(uint32_t*)0x7fff001fedc4 = v13063;

    // 0x140d38f9c: lea eax, [rbx + r9]
    *(bytes<0>*)<sym> = t928;

    // 0x140d38fa0: or r9d, ebx
    *(bytes<0>*)<sym> = t928;

    // 0x140d38fa6: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d38fc5: mov qword ptr [rdi + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13110;

    // 0x140d38fc9: mov dword ptr [rbp - 0x68], r8d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140d38fd2: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d38fe6: cmp r15d, r10d
    *(bytes<0>*)<sym> = t934;

    // 0x140d38fed: mov r15d, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t924;

    // 0x140d38ff1: add ecx, r15d
    *(bytes<0>*)<sym> = t935;

    // 0x140d38ff4: neg ecx
    *(bytes<0>*)<sym> = t936;

    // 0x140d38ff9: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t937;

    // 0x140d39010: mov esi, r8d
    *(bytes<0>*)<sym> = t938;

    // 0x140d39013: and esi, r15d
    *(bytes<0>*)<sym> = t939;

    // 0x140d39016: or esi, r14d
    *(bytes<0>*)<sym> = t940;

    // 0x140d3901e: and r10d, r11d
    *(bytes<0>*)<sym> = t941;

    // 0x140d39024: sub eax, esi
    *(bytes<0>*)<sym> = t942;

    // 0x140d39026: and r11d, eax
    *(bytes<0>*)<sym> = t943;

    // 0x140d3903c: mov ecx, eax
    *(bytes<0>*)<sym> = t944;

    // 0x140d39046: cmp dword ptr [rbp - 0x6c], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d39059: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d39069: cmp r11d, r10d
    *(bytes<0>*)<sym> = t945;

    // 0x140d3907a: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t946;
    *(uint8_t*)0x7fff001fee46 = t947;
    *(uint8_t*)0x7fff001fee45 = t948;
    *(uint8_t*)0x7fff001fee44 = t949;
    *(uint8_t*)0x7fff001fee43 = t950;
    *(uint8_t*)0x7fff001fee42 = t951;
    *(uint8_t*)0x7fff001fee41 = t952;
    *(uint64_t*)0x7fff001fee40 = v13421;

    // 0x140d39082: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t953;
    *(uint8_t*)0x7fff001fee4e = t954;
    *(uint8_t*)0x7fff001fee4d = t955;
    *(uint8_t*)0x7fff001fee4c = t956;
    *(uint8_t*)0x7fff001fee4b = t957;
    *(uint8_t*)0x7fff001fee4a = t958;
    *(uint8_t*)0x7fff001fee49 = t959;
    *(uint64_t*)0x7fff001fee48 = v13434;

    // 0x140d3908b: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t960;
    *(uint8_t*)0x7fff001fee76 = t961;
    *(uint8_t*)0x7fff001fee75 = t962;
    *(uint8_t*)0x7fff001fee74 = t963;
    *(uint8_t*)0x7fff001fee73 = t964;
    *(uint8_t*)0x7fff001fee72 = t965;
    *(uint8_t*)0x7fff001fee71 = t966;
    *(uint64_t*)0x7fff001fee70 = v13447;

    // 0x140d39094: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t967;
    *(uint8_t*)0x7fff001feece = t968;
    *(uint8_t*)0x7fff001feecd = t969;
    *(uint8_t*)0x7fff001feecc = t970;
    *(uint8_t*)0x7fff001feecb = t971;
    *(uint8_t*)0x7fff001feeca = t972;
    *(uint8_t*)0x7fff001feec9 = t973;
    *(uint64_t*)0x7fff001feec8 = v13460;

    // 0x140d390a5: add esi, r9d
    *(bytes<0>*)<sym> = t974;

    // 0x140d390a8: neg esi
    *(bytes<0>*)<sym> = t975;

    // 0x140d390aa: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t976;

    // 0x140d390ba: movzx eax, cl
    *(bytes<0>*)<sym> = t977;
    *(bytes<0>*)<sym> = t978;

    // 0x140d39116: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t979;
    *(uint8_t*)0x7fff001fef2e = t980;
    *(uint8_t*)0x7fff001fef2d = t981;
    *(uint8_t*)0x7fff001fef2c = t982;
    *(uint8_t*)0x7fff001fef2b = t983;
    *(uint8_t*)0x7fff001fef2a = t984;
    *(uint8_t*)0x7fff001fef29 = t985;
    *(uint64_t*)0x7fff001fef28 = v13643;

    // 0x140d3913e: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t986;
    *(uint8_t*)0x7fff001fef96 = t987;
    *(uint8_t*)0x7fff001fef95 = t988;
    *(uint8_t*)0x7fff001fef94 = t989;
    *(uint8_t*)0x7fff001fef93 = t990;
    *(uint8_t*)0x7fff001fef92 = t991;
    *(uint8_t*)0x7fff001fef91 = t992;
    *(uint64_t*)0x7fff001fef90 = v13689;

    // 0x140d39146: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t993;
    *(uint8_t*)0x7fff001fef9e = t994;
    *(uint8_t*)0x7fff001fef9d = t995;
    *(uint8_t*)0x7fff001fef9c = t996;
    *(uint8_t*)0x7fff001fef9b = t997;
    *(uint8_t*)0x7fff001fef9a = t998;
    *(uint8_t*)0x7fff001fef99 = t999;
    *(uint64_t*)0x7fff001fef98 = v13589;

    // 0x140d39167: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1000;
    *(uint8_t*)0x7fff001fefb6 = t1001;
    *(uint8_t*)0x7fff001fefb5 = t1002;
    *(uint8_t*)0x7fff001fefb4 = t1003;
    *(uint8_t*)0x7fff001fefb3 = t1004;
    *(uint8_t*)0x7fff001fefb2 = t1005;
    *(uint8_t*)0x7fff001fefb1 = t1006;
    *(uint64_t*)0x7fff001fefb0 = v13735;

    // 0x140d391a5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1007;
    *(uint8_t*)0x7fff001fefde = t1008;
    *(uint8_t*)0x7fff001fefdd = t1009;
    *(uint8_t*)0x7fff001fefdc = t1010;
    *(uint8_t*)0x7fff001fefdb = t1011;
    *(uint8_t*)0x7fff001fefda = t1012;
    *(uint8_t*)0x7fff001fefd9 = t1013;
    *(uint64_t*)0x7fff001fefd8 = v13800;

    // 0x140416609: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x14041660e;

    // 0x140416616: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x14041661a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1014;
    *(uint8_t*)0x7fff001feff6 = t1015;
    *(uint8_t*)0x7fff001feff5 = t1016;
    *(uint8_t*)0x7fff001feff4 = t1017;
    *(uint8_t*)0x7fff001feff3 = t1018;
    *(uint8_t*)0x7fff001feff2 = t1019;
    *(uint8_t*)0x7fff001feff1 = t1020;
    *(uint64_t*)0x7fff001feff0 = v13947;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1021;
    *(uint8_t*)0x7fff001fefee = t1022;
    *(uint8_t*)0x7fff001fefed = t1023;
    *(uint8_t*)0x7fff001fefec = t1024;
    *(uint8_t*)0x7fff001fefeb = t1025;
    *(uint8_t*)0x7fff001fefea = t1026;
    *(uint8_t*)0x7fff001fefe9 = t1027;
    *(uint64_t*)0x7fff001fefe8 = v13955;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1028;
    *(uint8_t*)0x7fff001fefe6 = t1029;
    *(uint8_t*)0x7fff001fefe5 = t1030;
    *(uint8_t*)0x7fff001fefe4 = t1031;
    *(uint8_t*)0x7fff001fefe3 = t1032;
    *(uint8_t*)0x7fff001fefe2 = t1033;
    *(uint8_t*)0x7fff001fefe1 = t1034;
    *(uint64_t*)0x7fff001fefe0 = v13987;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1035;
    *(uint8_t*)0x7fff001fefde = t1036;
    *(uint8_t*)0x7fff001fefdd = t1037;
    *(uint8_t*)0x7fff001fefdc = t1038;
    *(uint8_t*)0x7fff001fefdb = t1039;
    *(uint8_t*)0x7fff001fefda = t1040;
    *(uint8_t*)0x7fff001fefd9 = t1041;
    *(uint64_t*)0x7fff001fefd8 = v13985;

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
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1052;
    *(uint8_t*)0x0 = t1052;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1053;
    *(uint8_t*)0x0 = t1053;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1054;
    *(uint8_t*)0x0 = t1054;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1055;
    *(uint8_t*)0x0 = t1055;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1056;
    *(uint8_t*)0x0 = t1056;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1057;
    *(uint8_t*)0x0 = t1057;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1058;
    *(uint8_t*)0x0 = t1058;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1059;
    *(uint8_t*)0x0 = t1059;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1060;
    *(uint8_t*)0x0 = t1060;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1061;
    *(uint8_t*)0x0 = t1061;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1062;
    *(uint8_t*)0x0 = t1062;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1063;
    *(uint8_t*)0x0 = t1063;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1064;
    *(uint8_t*)0x0 = t1064;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1065;
    *(uint8_t*)0x0 = t1065;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1066;
    *(uint8_t*)0x0 = t1066;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1067;
    *(uint8_t*)0x0 = t1067;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1068;
    *(uint8_t*)0x0 = t1068;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1069;
    *(uint8_t*)0x0 = t1069;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1070;
    *(uint8_t*)0x0 = t1070;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1071;
    *(uint8_t*)0x0 = t1071;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1072;
    *(uint8_t*)0x0 = t1072;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1073;
    *(uint8_t*)0x0 = t1073;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1074;
    *(uint8_t*)0x0 = t1074;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1075;
    *(uint8_t*)0x0 = t1075;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1076;
    *(uint8_t*)0x0 = t1076;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1077;
    *(uint8_t*)0x0 = t1077;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1078;
    *(uint8_t*)0x0 = t1078;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1079;
    *(uint8_t*)0x0 = t1079;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1080;
    *(uint8_t*)0x0 = t1080;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1081;
    *(uint8_t*)0x0 = t1081;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1082;
    *(uint8_t*)0x0 = t1082;
```
