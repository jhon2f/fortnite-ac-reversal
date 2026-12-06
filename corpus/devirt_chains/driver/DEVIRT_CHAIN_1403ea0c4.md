# Devirtualized pseudocode — chain driver_1403ea0c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea0c4` |
| seed | `0xee6e4f0d1e0fef37` |
| insns_emulated | `4000` |
| expected_insns | `2308` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25284` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2165 |
| raw mem_writes | 5282 |
| stmts after lifting | 4341 |
| constant-only writes before fold | 2270 |
| constant-only writes after fold  | 2270 |
| byte-stores coalesced | 210 |
| stmts killed by DCE | 1642 |
| CSE duplicate RHS avoided | 89 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.29 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25286
```

## CSE common sub-expressions

```
    t1 = (v3692 * v3705)
    t2 = (v3722 + v3707)
    t3 = (v5392 ^ v5388)
    t4 = (v5394 * v5388)
    t5 = (v5405 >> 0x3c)
    t6 = (v5414 >> 0x20)
    t7 = (v5416 >> (zext<64>(extract<7:0>(v5407)) & 0x3f))
    t8 = (v5423 ^ v5401)
    t9 = (v5430 * v5388)
   t10 = (v5443 ^ v5441)
   t11 = (v5445 * v5441)
   t12 = (v5456 >> 0x3c)
   t13 = (v5465 >> 0x20)
   t14 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
   t15 = (v5474 ^ v5452)
   t16 = (v5481 * v5441)
   t17 = (v5437 ^ v5488)
   t18 = (v5501 ^ v5499)
   t19 = (v5505 * v5499)
   t20 = (v5516 >> 0x3c)
   t21 = (v5525 >> 0x20)
   t22 = (v5527 >> (zext<64>(extract<7:0>(v5518)) & 0x3f))
   t23 = (v5541 ^ v5492)
   t24 = (v5534 ^ v5512)
   t25 = (v5550 * v5499)
   t26 = (v5557 ^ v5488)
   t27 = (v5568 ^ v5561)
   t28 = (v5570 | v5543)
   t29 = concat(0x0, ((v5666 == 1) ? 0x1 : 0x0))
   t30 = (v5672 ^ v5670)
   t31 = (v5674 * v5670)
   t32 = (v5685 >> 0x3c)
   t33 = (v5694 >> 0x20)
   t34 = (v5696 >> (zext<64>(extract<7:0>(v5687)) & 0x3f))
   t35 = (v5703 ^ v5681)
   t36 = (v5710 * v5670)
   t37 = (v5717 ^ v5488)
   t38 = concat(0x0, ((v5750 == 1) ? 0x1 : 0x0))
   t39 = (v5760 ^ v5758)
   t40 = (v5762 * v5758)
   t41 = (v5773 >> 0x3c)
   t42 = (v5782 >> 0x20)
   t43 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t44 = (v5791 ^ v5769)
   t45 = (v5816 * v5758)
   t46 = (v5823 ^ v5488)
   t47 = (v5834 + v5827)
   t48 = (v5944 ^ v5940)
   t49 = (v5946 * v5940)
   t50 = (v5957 >> 0x3c)
   t51 = (v5966 >> 0x20)
   t52 = (v5968 >> (zext<64>(extract<7:0>(v5959)) & 0x3f))
   t53 = (v5975 ^ v5953)
   t54 = (v6003 * v5940)
   t55 = (v6016 ^ v6014)
   t56 = (v6018 * v6014)
   t57 = (v6029 >> 0x3c)
   t58 = (v6038 >> 0x20)
   t59 = (v6040 >> (zext<64>(extract<7:0>(v6031)) & 0x3f))
   t60 = (v6047 ^ v6025)
   t61 = (v6054 * v6014)
   t62 = (v6061 ^ v6010)
   t63 = (v6072 ^ v6065)
   t64 = (v6083 ^ v6081)
   t65 = (v6085 * v6081)
   t66 = (v6096 >> 0x3c)
   t67 = (v6105 >> 0x20)
   t68 = (v6107 >> (zext<64>(extract<7:0>(v6098)) & 0x3f))
   t69 = (v6114 ^ v6092)
   t70 = (v6121 * v6081)
   t71 = (v6128 ^ v6010)
   t72 = (v6141 ^ v6139)
   t73 = (v6143 * v6139)
   t74 = (v6154 >> 0x3c)
   t75 = (v6163 >> 0x20)
   t76 = (v6165 >> (zext<64>(extract<7:0>(v6156)) & 0x3f))
   t77 = (v6179 ^ v6132)
   t78 = (v6181 | v6074)
   t79 = (v6172 ^ v6150)
   t80 = (v6195 * v6139)
   t81 = (v6202 ^ v6010)
   t82 = (v6213 ^ v6206)
   t83 = (v6215 | v6188)
   t84 = concat(0x0, ((v6353 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v6397)
   t86 = (v6582 * v6584)
   t87 = (v6664 - v6660)
   t88 = (v6711 - v6713)
   t89 = (v6743 + v6713)
   t90 = zext<?>(v7246)
   t91 = zext<?>(v7254)
   t92 = zext<?>(v7288)
   t93 = zext<?>(v7293)
   t94 = zext<?>(v7301)
   t95 = (v7327 >> 0x1d)
   t96 = zext<?>(v7336)
   t97 = zext<?>(v7339)
   t98 = zext<?>(v7347)
   t99 = zext<?>(v7350)
  t100 = concat(0x0, (((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7410)
  t102 = (v7411 << 0x1d)
  t103 = zext<?>(v7435)
  t104 = zext<?>(v7443)
  t105 = (v7244 >> 0x3a)
  t106 = concat(0x0, extract<7:0>(v7451))
  t107 = concat(extract<63:8>(v7340), 0x0)
  t108 = concat(extract<63:8>(v7340), (((~(v7517) & ~(v7521)) == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v7557)
  t110 = zext<?>(v7566)
  t111 = concat(extract<63:8>(v7567), ((v7580 == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, ((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7580 == 1) ? 0x1 : 0x0)))
  t113 = concat(0x0, (((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7580 == 1) ? 0x1 : 0x0)) | (((~(v7517) & ~(v7521)) == 1) ? 0x1 : 0x0)))
  t114 = concat(0x0, ((((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7580 == 1) ? 0x1 : 0x0)) | (((~(v7517) & ~(v7521)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7451)))
  t115 = concat(0x0, (extract<7:0>(v7451) - ((((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7580 == 1) ? 0x1 : 0x0)) | (((~(v7517) & ~(v7521)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7451))))
  t116 = zext<?>(v7631)
  t117 = (v7632 << 0x3a)
  t118 = (v7428 & v7641)
  t119 = (v7643 | v7634)
  t120 = (v7657 - v7650)
  t121 = (v7667 + v7650)
  t122 = (v7862 * v7858)
  t123 = (v7932 * v7876)
  t124 = (v7909 + v7938)
  t125 = (v7966 + v7958)
  t126 = (v7968 + v7928)
  t127 = (v7996 + v7988)
  t128 = (v7876 * v7884)
  t129 = (v8084 * v8082)
  t130 = (v8960 * v3692)
  t131 = (v9062 * v9058)
  t132 = (v9060 * v9074)
  t133 = (v9126 + v9118)
  t134 = (v9128 + v9103)
  t135 = (v9146 + v9118)
  t136 = (v9173 + v9165)
  t137 = (v9305 + v9118)
  t138 = (v9353 + v9345)
  t139 = (v9872 * v9776)
  t140 = (v9880 ^ v9878)
  t141 = (v9884 * v9878)
  t142 = (v9895 >> 0x3c)
  t143 = (v9904 >> 0x20)
  t144 = (v9906 >> (zext<64>(extract<7:0>(v9897)) & 0x3f))
  t145 = (v9913 ^ v9891)
  t146 = (v9939 * v9878)
  t147 = (v9954 ^ v9952)
  t148 = (v9958 * v9952)
  t149 = (v9969 >> 0x3c)
  t150 = (v9978 >> 0x20)
  t151 = (v9980 >> (zext<64>(extract<7:0>(v9971)) & 0x3f))
  t152 = (v9987 ^ v9965)
  t153 = (v9994 * v9952)
  t154 = (v10001 ^ v9950)
  t155 = (v10012 ^ v10005)
  t156 = (v9882 ^ v10021)
  t157 = (v10034 * v10021)
  t158 = (v10045 >> 0x3c)
  t159 = (v10054 >> 0x20)
  t160 = (v10056 >> (zext<64>(extract<7:0>(v10047)) & 0x3f))
  t161 = (v10063 ^ v10041)
  t162 = (v10070 * v10021)
  t163 = (v10077 ^ v9950)
  t164 = (v10101 ^ v10099)
  t165 = (v10103 * v10099)
  t166 = (v10114 >> 0x3c)
  t167 = (v10123 >> 0x20)
  t168 = (v10125 >> (zext<64>(extract<7:0>(v10116)) & 0x3f))
  t169 = (v10139 ^ v10081)
  t170 = (v10132 ^ v10110)
  t171 = (v10148 * v10099)
  t172 = (v10155 ^ v9950)
  t173 = (v10175 ^ v10168)
  t174 = concat(0x0, ((v10189 == 1) ? 0x1 : 0x0))
  t175 = (v10208 ^ v10206)
  t176 = (v10212 * v10206)
  t177 = (v10223 >> 0x3c)
  t178 = (v10232 >> 0x20)
  t179 = (v10234 >> (zext<64>(extract<7:0>(v10225)) & 0x3f))
  t180 = (v10241 ^ v10219)
  t181 = (v10268 ^ v10255)
  t182 = (v10270 * v10255)
  t183 = (v10281 >> 0x3c)
  t184 = (v10290 >> 0x20)
  t185 = (v10292 >> (zext<64>(extract<7:0>(v10283)) & 0x3f))
  t186 = (v10248 * v10206)
  t187 = (v10299 ^ v10277)
  t188 = (v10310 * v10255)
  t189 = (v10306 ^ v10317)
  t190 = (v10330 ^ v10328)
  t191 = (v10343 * v10328)
  t192 = (v10354 >> 0x3c)
  t193 = (v10363 >> 0x20)
  t194 = (v10365 >> (zext<64>(extract<7:0>(v10356)) & 0x3f))
  t195 = (v10379 ^ v10321)
  t196 = (v10372 ^ v10350)
  t197 = (v10388 * v10328)
  t198 = (v10395 ^ v10317)
  t199 = (v10417 ^ v10399)
  t200 = (v10419 | v10381)
  t201 = concat(extract<63:8>(v10437), ((v10442 == 1) ? 0x1 : 0x0))
  t202 = (v10448 ^ v10446)
  t203 = (v10450 * v10446)
  t204 = (v10461 >> 0x3c)
  t205 = (v10470 >> 0x20)
  t206 = (v10472 >> (zext<64>(extract<7:0>(v10463)) & 0x3f))
  t207 = (v10479 ^ v10457)
  t208 = (v10486 * v10446)
  t209 = concat(extract<63:8>(v10437), 0x0)
  t210 = (v10493 ^ v10317)
  t211 = concat(0x0, ((v10521 == 1) ? 0x1 : 0x0))
  t212 = (v10141 | v10014)
  t213 = (v10184 | v10547)
  t214 = concat(0x0, ((v10643 == 0) ? 0x1 : 0x0))
  t215 = zext<?>(v10655)
  t216 = (v10693 * v9367)
  t217 = (v11008 >> 0x24)
  t218 = (v11061 & v11052)
  t219 = (v11292 & v11290)
  t220 = (v11337 >> 0x1c)
  t221 = (v11339 & v11290)
  t222 = (v11288 >> 0x38)
  t223 = (v12191 ^ v12189)
  t224 = (v12195 * v12189)
  t225 = (v12206 >> 0x3c)
  t226 = (v12215 >> 0x20)
  t227 = (v12217 >> (zext<64>(extract<7:0>(v12208)) & 0x3f))
  t228 = (v12224 ^ v12202)
  t229 = (v12240 ^ v12238)
  t230 = (v12242 * v12238)
  t231 = (v12253 >> 0x3c)
  t232 = (v12262 >> 0x20)
  t233 = (v12264 >> (zext<64>(extract<7:0>(v12255)) & 0x3f))
  t234 = (v12231 * v12189)
  t235 = (v12271 ^ v12249)
  t236 = (v12282 * v12238)
  t237 = (v12289 ^ v12278)
  t238 = (v12302 ^ v12300)
  t239 = (v12306 * v12300)
  t240 = (v12317 >> 0x3c)
  t241 = (v12326 >> 0x20)
  t242 = (v12328 >> (zext<64>(extract<7:0>(v12319)) & 0x3f))
  t243 = (v12342 ^ v12293)
  t244 = (v12335 ^ v12313)
  t245 = (v12351 * v12300)
  t246 = (v12358 ^ v12278)
  t247 = (v12369 ^ v12362)
  t248 = (v12371 | v12344)
  t249 = concat(0x0, ((v12431 == 1) ? 0x1 : 0x0))
  t250 = (v12514 ^ v12512)
  t251 = (v12529 * v12512)
  t252 = (v12540 >> 0x3c)
  t253 = (v12549 >> 0x20)
  t254 = (v12551 >> (zext<64>(extract<7:0>(v12542)) & 0x3f))
  t255 = concat(0x0, (((v12431 == 1) ? 0x1 : 0x0) & 0x1))
  t256 = (v12558 ^ v12536)
  t257 = (v12587 * v12512)
  t258 = (v12594 ^ v12278)
  t259 = concat(0x0, ((v12613 == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v12620)
  t261 = zext<?>(v12623)
  t262 = (v12516 ^ v12633)
  t263 = (v12635 * v12633)
  t264 = (v12646 >> 0x3c)
  t265 = (v12655 >> 0x20)
  t266 = (v12657 >> (zext<64>(extract<7:0>(v12648)) & 0x3f))
  t267 = (v12664 ^ v12642)
  t268 = (v12671 * v12633)
  t269 = (v12678 ^ v12278)
  t270 = (v12708 - v12700)
  t271 = (v12718 + v12710)
  t272 = (v12720 * v12631)
  t273 = (v12728 + v12700)
  t274 = (v12755 - v12734)
  t275 = concat(0x0, ((v12788 == 1) ? 0x1 : 0x0))
  t276 = concat(0x0, (((v12788 == 1) ? 0x1 : 0x0) & 0x1))
  t277 = zext<?>(v12800)
  t278 = zext<?>(v12805)
  t279 = (v12815 ^ v12813)
  t280 = (v12817 * v12813)
  t281 = (v12828 >> 0x3c)
  t282 = (v12837 >> 0x20)
  t283 = (v12839 >> (zext<64>(extract<7:0>(v12830)) & 0x3f))
  t284 = (v12846 ^ v12824)
  t285 = (v12853 * v12813)
  t286 = (v12860 ^ v9950)
  t287 = (v12882 - v12734)
  t288 = (v12884 - v12778)
  t289 = (v12900 + v12892)
  t290 = (v12912 ^ v12910)
  t291 = (v12914 * v12910)
  t292 = (v12925 >> 0x3c)
  t293 = (v12934 >> 0x20)
  t294 = (v12936 >> (zext<64>(extract<7:0>(v12927)) & 0x3f))
  t295 = (v12943 ^ v12921)
  t296 = (v12950 * v12910)
  t297 = (v12957 ^ v10317)
  t298 = (v12902 * v12806)
  t299 = (v12778 + v12979)
  t300 = (v12994 + v12734)
  t301 = (v13004 - v12734)
  t302 = (v13006 - v12778)
  t303 = (v13014 - v12979)
  t304 = (v13030 - v12996)
  t305 = (v13052 + v13044)
  t306 = (v12996 + v12433)
  t307 = (v13101 - v13099)
  t308 = (v13133 * v13103)
  t309 = -(v13099)
  t310 = (v13174 - v13140)
  t311 = (v13103 - v13140)
  t312 = (v13140 + v13099)
  t313 = (v13198 + v13202)
  t314 = (v13190 - v13202)
  t315 = (v13214 * v13224)
  t316 = (v13231 + v13206)
  t317 = (v12459 - v13276)
  t318 = (v13283 + v13291)
  t319 = (v13301 * v13293)
  t320 = (v12461 - v13308)
  t321 = (v13312 - v13276)
  t322 = (v13320 + v13291)
  t323 = (v13293 - v13336)
  t324 = (v13340 - v13308)
  t325 = (v13308 + v13276)
  t326 = (v13356 + v13336)
  t327 = (v13372 + v13364)
  t328 = (v13348 * v13235)
  t329 = (v13374 + v13382)
  t330 = zext<?>(v13429)
  t331 = zext<?>(v13437)
  t332 = zext<?>(v13452)
  t333 = zext<?>(v13455)
  t334 = zext<?>(v13463)
  t335 = (v13487 >> 0x19)
  t336 = zext<?>(v13498)
  t337 = zext<?>(v13501)
  t338 = zext<?>(v13509)
  t339 = zext<?>(v13512)
  t340 = concat(0x0, (((~(v13546) & ~(v13550)) == 1) ? 0x1 : 0x0))
  t341 = zext<?>(v13564)
  t342 = zext<?>(v13580)
  t343 = zext<?>(v13589)
  t344 = (v13581 << 0x19)
  t345 = (v13618 >> 0x32)
  t346 = zext<?>(v13629)
  t347 = (0x2d0db + (v13707 + v13082))
  t348 = concat(0x0, (((~(v13701) & ~(v13705)) == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v13776)
  t350 = zext<?>(v13785)
  t351 = concat(0x0, ((v13806 == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v13810)
  t353 = zext<?>(v13818)
  t354 = zext<?>(v13826)
  t355 = zext<?>(v13835)
  t356 = zext<?>(v13852)
  t357 = (v13861 & v13604)
  t358 = (v13853 << 0x32)
  t359 = (v13863 | v13870)
  t360 = (v13920 - v13877)
  t361 = (v13922 * v13902)
  t362 = (v13930 + v13877)
  t363 = (v14054 - v14047)
  t364 = (v14056 + v14064)
  t365 = (v14137 - v12682)
  t366 = (v14147 + v14139)
  t367 = (v14175 * v14177)
  t368 = (v14149 * v13900)
  t369 = (v14189 * v14177)
  t370 = (v14171 - v14197)
  t371 = (v14220 + v14212)
  t372 = (v14212 - v14232)
  t373 = (v14244 + v14236)
  t374 = (v14246 * v13900)
  t375 = (v13900 | v14230)
  t376 = (v14035 - v14179)
  t377 = (v14265 * v14258)
  t378 = (v14027 + v14179)
  t379 = (v14011 - v14179)
  t380 = (v14277 + v14273)
  t381 = (v14285 - v14273)
  t382 = (v14346 * v10995)
  t383 = (v14369 * v9776)
  t384 = (v14411 - v13877)
  t385 = (v14413 * v13902)
  t386 = (v14421 + v13877)
  t387 = (v14454 - v14446)
  t388 = (v14464 * v14456)
  t389 = (v14480 - v14466)
  t390 = (v14488 + v14496)
  t391 = (v14456 - v14466)
  t392 = (v14510 - v14506)
  t393 = (v14518 * v13224)
  t394 = (v14530 + v14466)
  t395 = (v14538 + v14506)
  t396 = (v14554 + v14546)
  t397 = (v14556 + v14526)
  t398 = (v14585 - v14592)
  t399 = (v14594 - v14183)
  t400 = (v14604 - v14602)
  t401 = (v14620 + v14612)
  t402 = (v14592 + v14602)
  t403 = (v14630 + v14183)
  t404 = (v14646 + v14638)
  t405 = (v14679 + v12961)
  t406 = (v14236 - v14254)
  t407 = (v14740 + v14732)
  t408 = (v14754 + v14197)
  t409 = (v14762 + v14232)
  t410 = (v14770 + v14254)
  t411 = (v14794 + v14786)
  t412 = (v14796 + v13709)
  t413 = (v14978 * v14976)
  t414 = (v14984 >> 0x20)
  t415 = (v14993 >> 0x3c)
  t416 = (v14986 >> (zext<64>(extract<7:0>(v14995)) & 0x3f))
  t417 = (v15002 ^ v14980)
  t418 = (v15011 * v14976)
  t419 = (v15018 ^ v14972)
  t420 = (v14974 << 0x30)
  t421 = (v15029 | v14868)
  t422 = (v15043 * v15022)
  t423 = -(v15045)
  t424 = (v15061 * v15022)
  t425 = (v15067 ^ v14972)
  t426 = (v15069 ^ v15063)
  t427 = (v15083 * v15022)
  t428 = (v15089 - v15085)
  t429 = extract<63:56>(v2048)
  t430 = extract<55:48>(v2048)
  t431 = extract<47:40>(v2048)
  t432 = extract<39:32>(v2048)
  t433 = extract<31:24>(v2048)
  t434 = extract<23:16>(v2048)
  t435 = extract<15:8>(v2048)
  t436 = extract<63:56>(v2050)
  t437 = extract<55:48>(v2050)
  t438 = extract<47:40>(v2050)
  t439 = extract<39:32>(v2050)
  t440 = extract<31:24>(v2050)
  t441 = extract<23:16>(v2050)
  t442 = extract<15:8>(v2050)
  t443 = extract<63:56>(v2054)
  t444 = extract<55:48>(v2054)
  t445 = extract<47:40>(v2054)
  t446 = extract<39:32>(v2054)
  t447 = extract<31:24>(v2054)
  t448 = extract<23:16>(v2054)
  t449 = extract<15:8>(v2054)
  t450 = extract<63:56>(v2058)
  t451 = extract<55:48>(v2058)
  t452 = extract<47:40>(v2058)
  t453 = extract<39:32>(v2058)
  t454 = extract<31:24>(v2058)
  t455 = extract<23:16>(v2058)
  t456 = extract<15:8>(v2058)
  t457 = extract<63:56>(v2056)
  t458 = extract<55:48>(v2056)
  t459 = extract<47:40>(v2056)
  t460 = extract<39:32>(v2056)
  t461 = extract<31:24>(v2056)
  t462 = extract<23:16>(v2056)
  t463 = extract<15:8>(v2056)
  t464 = extract<63:56>(v2051)
  t465 = extract<55:48>(v2051)
  t466 = extract<47:40>(v2051)
  t467 = extract<39:32>(v2051)
  t468 = extract<31:24>(v2051)
  t469 = extract<23:16>(v2051)
  t470 = extract<15:8>(v2051)
  t471 = extract<63:56>(v2053)
  t472 = extract<55:48>(v2053)
  t473 = extract<47:40>(v2053)
  t474 = extract<39:32>(v2053)
  t475 = extract<31:24>(v2053)
  t476 = extract<23:16>(v2053)
  t477 = extract<15:8>(v2053)
  t478 = extract<63:56>(v2055)
  t479 = extract<55:48>(v2055)
  t480 = extract<47:40>(v2055)
  t481 = extract<39:32>(v2055)
  t482 = extract<31:24>(v2055)
  t483 = extract<23:16>(v2055)
  t484 = extract<15:8>(v2055)
  t485 = extract<63:56>(v2057)
  t486 = extract<55:48>(v2057)
  t487 = extract<47:40>(v2057)
  t488 = extract<39:32>(v2057)
  t489 = extract<31:24>(v2057)
  t490 = extract<23:16>(v2057)
  t491 = extract<15:8>(v2057)
  t492 = extract<63:56>(v2403)
  t493 = extract<55:48>(v2403)
  t494 = extract<47:40>(v2403)
  t495 = extract<39:32>(v2403)
  t496 = extract<31:24>(v2403)
  t497 = extract<23:16>(v2403)
  t498 = extract<15:8>(v2403)
  t499 = extract<63:56>(v2059)
  t500 = extract<55:48>(v2059)
  t501 = extract<47:40>(v2059)
  t502 = extract<39:32>(v2059)
  t503 = extract<31:24>(v2059)
  t504 = extract<23:16>(v2059)
  t505 = extract<15:8>(v2059)
  t506 = extract<63:56>(v2049)
  t507 = extract<55:48>(v2049)
  t508 = extract<47:40>(v2049)
  t509 = extract<39:32>(v2049)
  t510 = extract<31:24>(v2049)
  t511 = extract<23:16>(v2049)
  t512 = extract<15:8>(v2049)
  t513 = extract<63:56>(v3692)
  t514 = extract<55:48>(v3692)
  t515 = extract<47:40>(v3692)
  t516 = extract<39:32>(v3692)
  t517 = extract<31:24>(v3692)
  t518 = extract<23:16>(v3692)
  t519 = extract<15:8>(v3692)
  t520 = extract<63:56>(v3707)
  t521 = extract<55:48>(v3707)
  t522 = extract<47:40>(v3707)
  t523 = extract<39:32>(v3707)
  t524 = extract<31:24>(v3707)
  t525 = extract<23:16>(v3707)
  t526 = extract<15:8>(v3707)
  t527 = extract<63:56>(v3724)
  t528 = extract<55:48>(v3724)
  t529 = extract<47:40>(v3724)
  t530 = extract<39:32>(v3724)
  t531 = extract<31:24>(v3724)
  t532 = extract<23:16>(v3724)
  t533 = extract<15:8>(v3724)
  t534 = extract<63:56>(v3743)
  t535 = extract<55:48>(v3743)
  t536 = extract<47:40>(v3743)
  t537 = extract<39:32>(v3743)
  t538 = extract<31:24>(v3743)
  t539 = extract<23:16>(v3743)
  t540 = extract<15:8>(v3743)
  t541 = extract<63:56>(v3756)
  t542 = extract<55:48>(v3756)
  t543 = extract<47:40>(v3756)
  t544 = extract<39:32>(v3756)
  t545 = extract<31:24>(v3756)
  t546 = extract<23:16>(v3756)
  t547 = extract<15:8>(v3756)
  t548 = extract<63:56>(v3782)
  t549 = extract<55:48>(v3782)
  t550 = extract<47:40>(v3782)
  t551 = extract<39:32>(v3782)
  t552 = extract<31:24>(v3782)
  t553 = extract<23:16>(v3782)
  t554 = extract<15:8>(v3782)
  t555 = extract<63:56>(v3795)
  t556 = extract<55:48>(v3795)
  t557 = extract<47:40>(v3795)
  t558 = extract<39:32>(v3795)
  t559 = extract<31:24>(v3795)
  t560 = extract<23:16>(v3795)
  t561 = extract<15:8>(v3795)
  t562 = extract<63:56>(v3821)
  t563 = extract<55:48>(v3821)
  t564 = extract<47:40>(v3821)
  t565 = extract<39:32>(v3821)
  t566 = extract<31:24>(v3821)
  t567 = extract<23:16>(v3821)
  t568 = extract<15:8>(v3821)
  t569 = extract<63:56>(v3834)
  t570 = extract<55:48>(v3834)
  t571 = extract<47:40>(v3834)
  t572 = extract<39:32>(v3834)
  t573 = extract<31:24>(v3834)
  t574 = extract<23:16>(v3834)
  t575 = extract<15:8>(v3834)
  t576 = extract<63:56>(v3847)
  t577 = extract<55:48>(v3847)
  t578 = extract<47:40>(v3847)
  t579 = extract<39:32>(v3847)
  t580 = extract<31:24>(v3847)
  t581 = extract<23:16>(v3847)
  t582 = extract<15:8>(v3847)
  t583 = extract<63:56>(v3860)
  t584 = extract<55:48>(v3860)
  t585 = extract<47:40>(v3860)
  t586 = extract<39:32>(v3860)
  t587 = extract<31:24>(v3860)
  t588 = extract<23:16>(v3860)
  t589 = extract<15:8>(v3860)
  t590 = extract<63:56>(v3873)
  t591 = extract<55:48>(v3873)
  t592 = extract<47:40>(v3873)
  t593 = extract<39:32>(v3873)
  t594 = extract<31:24>(v3873)
  t595 = extract<23:16>(v3873)
  t596 = extract<15:8>(v3873)
  t597 = (v5728 - v5735)
  t598 = (extract<31:0>(v6355) | 0x1)
  t599 = extract<63:56>(v6692)
  t600 = extract<55:48>(v6692)
  t601 = extract<47:40>(v6692)
  t602 = extract<39:32>(v6692)
  t603 = extract<31:24>(v6692)
  t604 = extract<23:16>(v6692)
  t605 = extract<15:8>(v6692)
  t606 = extract<63:56>(v6747)
  t607 = extract<55:48>(v6747)
  t608 = extract<47:40>(v6747)
  t609 = extract<39:32>(v6747)
  t610 = extract<31:24>(v6747)
  t611 = extract<23:16>(v6747)
  t612 = extract<15:8>(v6747)
  t613 = extract<31:0>(v7244)
  t614 = extract<63:56>(v7267)
  t615 = extract<55:48>(v7267)
  t616 = extract<47:40>(v7267)
  t617 = extract<39:32>(v7267)
  t618 = extract<31:24>(v7267)
  t619 = extract<23:16>(v7267)
  t620 = extract<15:8>(v7267)
  t621 = (v7288 & 0x1fffffff)
  t622 = (v7254 & 0x1fffffff)
  t623 = extract<31:0>(v7329)
  t624 = (v7336 & 0x1fffffff)
  t625 = -(v7301)
  t626 = -(extract<31:0>(v7390))
  t627 = (v7347 & 0x1fffffff)
  t628 = (v7410 & 0x1fffffff)
  t629 = (v7443 - v7435)
  t630 = (v7350 + extract<31:0>(v7390))
  t631 = -(v7557)
  t632 = (v7566 & 0x1fffffff)
  t633 = (extract<7:0>(v7451) - ((((((~(v7384) & ~(v7388)) == 1) ? 0x1 : 0x0) & ((v7580 == 1) ? 0x1 : 0x0)) | (((~(v7517) & ~(v7521)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7451)))
  t634 = zext<?>(v7630)
  t635 = extract<63:56>(v7671)
  t636 = extract<55:48>(v7671)
  t637 = extract<47:40>(v7671)
  t638 = extract<39:32>(v7671)
  t639 = extract<31:24>(v7671)
  t640 = extract<23:16>(v7671)
  t641 = extract<15:8>(v7671)
  t642 = extract<63:56>(v8086)
  t643 = extract<55:48>(v8086)
  t644 = extract<47:40>(v8086)
  t645 = extract<39:32>(v8086)
  t646 = extract<31:24>(v8086)
  t647 = extract<23:16>(v8086)
  t648 = extract<15:8>(v8086)
  t649 = extract<63:56>(v8120)
  t650 = extract<55:48>(v8120)
  t651 = extract<47:40>(v8120)
  t652 = extract<39:32>(v8120)
  t653 = extract<31:24>(v8120)
  t654 = extract<23:16>(v8120)
  t655 = extract<15:8>(v8120)
  t656 = extract<63:56>(v8479)
  t657 = extract<55:48>(v8479)
  t658 = extract<47:40>(v8479)
  t659 = extract<39:32>(v8479)
  t660 = extract<31:24>(v8479)
  t661 = extract<23:16>(v8479)
  t662 = extract<15:8>(v8479)
  t663 = extract<63:56>(v8724)
  t664 = extract<55:48>(v8724)
  t665 = extract<47:40>(v8724)
  t666 = extract<39:32>(v8724)
  t667 = extract<31:24>(v8724)
  t668 = extract<23:16>(v8724)
  t669 = extract<15:8>(v8724)
  t670 = extract<63:56>(v8737)
  t671 = extract<55:48>(v8737)
  t672 = extract<47:40>(v8737)
  t673 = extract<39:32>(v8737)
  t674 = extract<31:24>(v8737)
  t675 = extract<23:16>(v8737)
  t676 = extract<15:8>(v8737)
  t677 = extract<63:56>(v8763)
  t678 = extract<55:48>(v8763)
  t679 = extract<47:40>(v8763)
  t680 = extract<39:32>(v8763)
  t681 = extract<31:24>(v8763)
  t682 = extract<23:16>(v8763)
  t683 = extract<15:8>(v8763)
  t684 = extract<63:56>(v8789)
  t685 = extract<55:48>(v8789)
  t686 = extract<47:40>(v8789)
  t687 = extract<39:32>(v8789)
  t688 = extract<31:24>(v8789)
  t689 = extract<23:16>(v8789)
  t690 = extract<15:8>(v8789)
  t691 = extract<63:56>(v8074)
  t692 = extract<55:48>(v8074)
  t693 = extract<47:40>(v8074)
  t694 = extract<39:32>(v8074)
  t695 = extract<31:24>(v8074)
  t696 = extract<23:16>(v8074)
  t697 = extract<15:8>(v8074)
  t698 = extract<63:56>(v9039)
  t699 = extract<55:48>(v9039)
  t700 = extract<47:40>(v9039)
  t701 = extract<39:32>(v9039)
  t702 = extract<31:24>(v9039)
  t703 = extract<23:16>(v9039)
  t704 = extract<15:8>(v9039)
  t705 = extract<63:56>(v9367)
  t706 = extract<55:48>(v9367)
  t707 = extract<47:40>(v9367)
  t708 = extract<39:32>(v9367)
  t709 = extract<31:24>(v9367)
  t710 = extract<23:16>(v9367)
  t711 = extract<15:8>(v9367)
  t712 = extract<63:56>(v9402)
  t713 = extract<55:48>(v9402)
  t714 = extract<47:40>(v9402)
  t715 = extract<39:32>(v9402)
  t716 = extract<31:24>(v9402)
  t717 = extract<23:16>(v9402)
  t718 = extract<15:8>(v9402)
  t719 = extract<63:56>(v9650)
  t720 = extract<55:48>(v9650)
  t721 = extract<47:40>(v9650)
  t722 = extract<39:32>(v9650)
  t723 = extract<31:24>(v9650)
  t724 = extract<23:16>(v9650)
  t725 = extract<15:8>(v9650)
  t726 = extract<63:56>(v9776)
  t727 = extract<55:48>(v9776)
  t728 = extract<47:40>(v9776)
  t729 = extract<39:32>(v9776)
  t730 = extract<31:24>(v9776)
  t731 = extract<23:16>(v9776)
  t732 = extract<15:8>(v9776)
  t733 = extract<63:56>(v9882)
  t734 = extract<55:48>(v9882)
  t735 = extract<47:40>(v9882)
  t736 = extract<39:32>(v9882)
  t737 = extract<31:24>(v9882)
  t738 = extract<23:16>(v9882)
  t739 = extract<15:8>(v9882)
  t740 = extract<63:56>(v9950)
  t741 = extract<55:48>(v9950)
  t742 = extract<47:40>(v9950)
  t743 = extract<39:32>(v9950)
  t744 = extract<31:24>(v9950)
  t745 = extract<23:16>(v9950)
  t746 = extract<15:8>(v9950)
  t747 = extract<63:56>(v10210)
  t748 = extract<55:48>(v10210)
  t749 = extract<47:40>(v10210)
  t750 = extract<39:32>(v10210)
  t751 = extract<31:24>(v10210)
  t752 = extract<23:16>(v10210)
  t753 = extract<15:8>(v10210)
  t754 = extract<63:56>(v10317)
  t755 = extract<55:48>(v10317)
  t756 = extract<47:40>(v10317)
  t757 = extract<39:32>(v10317)
  t758 = extract<31:24>(v10317)
  t759 = extract<23:16>(v10317)
  t760 = extract<15:8>(v10317)
  t761 = (v10506 - v10513)
  t762 = extract<63:56>(v10547)
  t763 = extract<55:48>(v10547)
  t764 = extract<47:40>(v10547)
  t765 = extract<39:32>(v10547)
  t766 = extract<31:24>(v10547)
  t767 = extract<23:16>(v10547)
  t768 = extract<15:8>(v10547)
  t769 = ((v10643 == 0) ? 0x1 : 0x0)
  t770 = zext<?>(v10654)
  t771 = extract<63:56>(v10765)
  t772 = extract<55:48>(v10765)
  t773 = extract<47:40>(v10765)
  t774 = extract<39:32>(v10765)
  t775 = extract<31:24>(v10765)
  t776 = extract<23:16>(v10765)
  t777 = extract<15:8>(v10765)
  t778 = extract<63:56>(v10995)
  t779 = extract<55:48>(v10995)
  t780 = extract<47:40>(v10995)
  t781 = extract<39:32>(v10995)
  t782 = extract<31:24>(v10995)
  t783 = extract<23:16>(v10995)
  t784 = extract<15:8>(v10995)
  t785 = extract<63:56>(v12446)
  t786 = extract<55:48>(v12446)
  t787 = extract<47:40>(v12446)
  t788 = extract<39:32>(v12446)
  t789 = extract<31:24>(v12446)
  t790 = extract<23:16>(v12446)
  t791 = extract<15:8>(v12446)
  t792 = extract<63:56>(v12463)
  t793 = extract<55:48>(v12463)
  t794 = extract<47:40>(v12463)
  t795 = extract<39:32>(v12463)
  t796 = extract<31:24>(v12463)
  t797 = extract<23:16>(v12463)
  t798 = extract<15:8>(v12463)
  t799 = extract<63:56>(v12304)
  t800 = extract<55:48>(v12304)
  t801 = extract<47:40>(v12304)
  t802 = extract<39:32>(v12304)
  t803 = extract<31:24>(v12304)
  t804 = extract<23:16>(v12304)
  t805 = extract<15:8>(v12304)
  t806 = (v12598 - v12605)
  t807 = (((v12431 == 1) ? 0x1 : 0x0) & 0x1)
  t808 = zext<?>(v12619)
  t809 = (extract<31:0>(v12617) & v12620)
  t810 = extract<63:56>(v12682)
  t811 = extract<55:48>(v12682)
  t812 = extract<47:40>(v12682)
  t813 = extract<39:32>(v12682)
  t814 = extract<31:24>(v12682)
  t815 = extract<23:16>(v12682)
  t816 = extract<15:8>(v12682)
  t817 = (((v12788 == 1) ? 0x1 : 0x0) & 0x1)
  t818 = zext<?>(v12799)
  t819 = (extract<31:0>(v12803) & v12800)
  t820 = extract<63:56>(v12864)
  t821 = extract<55:48>(v12864)
  t822 = extract<47:40>(v12864)
  t823 = extract<39:32>(v12864)
  t824 = extract<31:24>(v12864)
  t825 = extract<23:16>(v12864)
  t826 = extract<15:8>(v12864)
  t827 = extract<63:56>(v12961)
  t828 = extract<55:48>(v12961)
  t829 = extract<47:40>(v12961)
  t830 = extract<39:32>(v12961)
  t831 = extract<31:24>(v12961)
  t832 = extract<23:16>(v12961)
  t833 = extract<15:8>(v12961)
  t834 = extract<63:56>(v12806)
  t835 = extract<55:48>(v12806)
  t836 = extract<47:40>(v12806)
  t837 = extract<39:32>(v12806)
  t838 = extract<31:24>(v12805)
  t839 = extract<23:16>(v12805)
  t840 = extract<15:8>(v12805)
  t841 = extract<63:56>(v12732)
  t842 = extract<55:48>(v12732)
  t843 = extract<47:40>(v12732)
  t844 = extract<39:32>(v12732)
  t845 = extract<31:24>(v12623)
  t846 = extract<23:16>(v12623)
  t847 = extract<15:8>(v12623)
  t848 = extract<63:56>(v13224)
  t849 = extract<55:48>(v13224)
  t850 = extract<47:40>(v13224)
  t851 = extract<39:32>(v13224)
  t852 = extract<63:56>(v13248)
  t853 = extract<55:48>(v13248)
  t854 = extract<47:40>(v13248)
  t855 = extract<39:32>(v13248)
  t856 = extract<31:24>(v13248)
  t857 = extract<23:16>(v13248)
  t858 = extract<15:8>(v13248)
  t859 = extract<63:56>(v13386)
  t860 = extract<55:48>(v13386)
  t861 = extract<47:40>(v13386)
  t862 = extract<39:32>(v13386)
  t863 = extract<31:24>(v13386)
  t864 = extract<23:16>(v13386)
  t865 = extract<15:8>(v13386)
  t866 = extract<31:0>(v13427)
  t867 = (v13452 & 0x1ffffff)
  t868 = (v13437 & 0x1ffffff)
  t869 = extract<31:0>(v13491)
  t870 = (v13498 & 0x1ffffff)
  t871 = -(v13463)
  t872 = (v13509 & 0x1ffffff)
  t873 = -(extract<31:0>(v13552))
  t874 = (0x1ffffff & v13580)
  t875 = extract<31:0>(v13620)
  t876 = (v13589 - v13564)
  t877 = extract<63:56>(v13709)
  t878 = extract<55:48>(v13709)
  t879 = extract<47:40>(v13709)
  t880 = extract<39:32>(v13709)
  t881 = extract<31:24>(v13709)
  t882 = extract<23:16>(v13709)
  t883 = extract<15:8>(v13709)
  t884 = extract<63:56>(v13735)
  t885 = extract<55:48>(v13735)
  t886 = extract<47:40>(v13735)
  t887 = extract<39:32>(v13735)
  t888 = extract<31:24>(v13735)
  t889 = extract<23:16>(v13735)
  t890 = extract<15:8>(v13735)
  t891 = extract<63:56>(v13748)
  t892 = extract<55:48>(v13748)
  t893 = extract<47:40>(v13748)
  t894 = extract<39:32>(v13748)
  t895 = extract<31:24>(v13748)
  t896 = extract<23:16>(v13748)
  t897 = extract<15:8>(v13748)
  t898 = (v13512 + extract<31:0>(v13552))
  t899 = -(v13776)
  t900 = (v13785 & 0x1ffffff)
  t901 = (extract<31:0>(v13808) & extract<31:0>(v13552))
  t902 = (v13810 | extract<31:0>(v13774))
  t903 = (v13818 + v13629)
  t904 = (v13835 - v13826)
  t905 = extract<63:56>(v13902)
  t906 = extract<55:48>(v13902)
  t907 = extract<47:40>(v13902)
  t908 = extract<39:32>(v13902)
  t909 = extract<63:56>(v13934)
  t910 = extract<55:48>(v13934)
  t911 = extract<47:40>(v13934)
  t912 = extract<39:32>(v13934)
  t913 = extract<31:24>(v13934)
  t914 = extract<23:16>(v13934)
  t915 = extract<15:8>(v13934)
  t916 = extract<63:56>(v14066)
  t917 = extract<55:48>(v14066)
  t918 = extract<47:40>(v14066)
  t919 = extract<39:32>(v14066)
  t920 = extract<31:24>(v14066)
  t921 = extract<23:16>(v14066)
  t922 = extract<15:8>(v14066)
  t923 = extract<63:56>(v14197)
  t924 = extract<55:48>(v14197)
  t925 = extract<47:40>(v14197)
  t926 = extract<39:32>(v14197)
  t927 = extract<31:24>(v14197)
  t928 = extract<23:16>(v14197)
  t929 = extract<15:8>(v14197)
  t930 = extract<63:56>(v14315)
  t931 = extract<55:48>(v14315)
  t932 = extract<47:40>(v14315)
  t933 = extract<39:32>(v14315)
  t934 = extract<31:24>(v14315)
  t935 = extract<23:16>(v14315)
  t936 = extract<15:8>(v14315)
  t937 = extract<63:56>(v14354)
  t938 = extract<55:48>(v14354)
  t939 = extract<47:40>(v14354)
  t940 = extract<39:32>(v14354)
  t941 = extract<31:24>(v14354)
  t942 = extract<23:16>(v14354)
  t943 = extract<15:8>(v14354)
  t944 = extract<63:56>(v14379)
  t945 = extract<55:48>(v14379)
  t946 = extract<47:40>(v14379)
  t947 = extract<39:32>(v14379)
  t948 = extract<31:24>(v14379)
  t949 = extract<23:16>(v14379)
  t950 = extract<15:8>(v14379)
  t951 = extract<63:56>(v14398)
  t952 = extract<55:48>(v14398)
  t953 = extract<47:40>(v14398)
  t954 = extract<39:32>(v14398)
  t955 = extract<31:24>(v14398)
  t956 = extract<23:16>(v14398)
  t957 = extract<15:8>(v14398)
  t958 = extract<63:56>(v14425)
  t959 = extract<55:48>(v14425)
  t960 = extract<47:40>(v14425)
  t961 = extract<39:32>(v14425)
  t962 = extract<31:24>(v14425)
  t963 = extract<23:16>(v14425)
  t964 = extract<15:8>(v14425)
  t965 = extract<63:56>(v14564)
  t966 = extract<55:48>(v14564)
  t967 = extract<47:40>(v14564)
  t968 = extract<39:32>(v14564)
  t969 = extract<31:24>(v14564)
  t970 = extract<23:16>(v14564)
  t971 = extract<15:8>(v14564)
  t972 = extract<63:56>(v14660)
  t973 = extract<55:48>(v14660)
  t974 = extract<47:40>(v14660)
  t975 = extract<39:32>(v14660)
  t976 = extract<31:24>(v14660)
  t977 = extract<23:16>(v14660)
  t978 = extract<15:8>(v14660)
  t979 = extract<63:56>(v14850)
  t980 = extract<55:48>(v14850)
  t981 = extract<47:40>(v14850)
  t982 = extract<39:32>(v14850)
  t983 = extract<31:24>(v14850)
  t984 = extract<23:16>(v14850)
  t985 = extract<15:8>(v14850)
  t986 = extract<63:56>(v14858)
  t987 = extract<55:48>(v14858)
  t988 = extract<47:40>(v14858)
  t989 = extract<39:32>(v14858)
  t990 = extract<31:24>(v14858)
  t991 = extract<23:16>(v14858)
  t992 = extract<15:8>(v14858)
  t993 = extract<63:56>(v14890)
  t994 = extract<55:48>(v14890)
  t995 = extract<47:40>(v14890)
  t996 = extract<39:32>(v14890)
  t997 = extract<31:24>(v14890)
  t998 = extract<23:16>(v14890)
  t999 = extract<15:8>(v14890)
  t1000 = extract<63:56>(v14888)
  t1001 = extract<55:48>(v14888)
  t1002 = extract<47:40>(v14888)
  t1003 = extract<39:32>(v14888)
  t1004 = extract<31:24>(v14888)
  t1005 = extract<23:16>(v14888)
  t1006 = extract<15:8>(v14888)
  t1007 = extract<7:0>(v15036)
  t1008 = (0x2 * extract<7:0>(v15036))
  t1009 = (0x3 * extract<7:0>(v15036))
  t1010 = (0x4 * extract<7:0>(v15036))
  t1011 = (0x5 * extract<7:0>(v15036))
  t1012 = (0x6 * extract<7:0>(v15036))
  t1013 = (0x7 * extract<7:0>(v15036))
  t1014 = (0x8 * extract<7:0>(v15036))
  t1015 = (0x9 * extract<7:0>(v15036))
  t1016 = (0xa * extract<7:0>(v15036))
  t1017 = (0xb * extract<7:0>(v15036))
  t1018 = (0xc * extract<7:0>(v15036))
  t1019 = (0xd * extract<7:0>(v15036))
  t1020 = (0xe * extract<7:0>(v15036))
  t1021 = (0xf * extract<7:0>(v15036))
  t1022 = (0x10 * extract<7:0>(v15036))
  t1023 = (0x11 * extract<7:0>(v15036))
  t1024 = (0x12 * extract<7:0>(v15036))
  t1025 = (0x13 * extract<7:0>(v15036))
  t1026 = (0x14 * extract<7:0>(v15036))
  t1027 = (0x15 * extract<7:0>(v15036))
  t1028 = (0x16 * extract<7:0>(v15036))
  t1029 = (0x17 * extract<7:0>(v15036))
  t1030 = (0x18 * extract<7:0>(v15036))
  t1031 = (0x19 * extract<7:0>(v15036))
  t1032 = (0x1a * extract<7:0>(v15036))
  t1033 = (0x1b * extract<7:0>(v15036))
  t1034 = (0x1c * extract<7:0>(v15036))
  t1035 = (0x1d * extract<7:0>(v15036))
  t1036 = (0x1e * extract<7:0>(v15036))
  t1037 = (0x1f * extract<7:0>(v15036))
  t1038 = (0x20 * extract<7:0>(v15036))
  t1039 = (0x21 * extract<7:0>(v15036))
  t1040 = (0x22 * extract<7:0>(v15036))
  t1041 = (0x23 * extract<7:0>(v15036))
  t1042 = (0x24 * extract<7:0>(v15036))
  t1043 = (0x25 * extract<7:0>(v15036))
  t1044 = (0x26 * extract<7:0>(v15036))
  t1045 = (0x27 * extract<7:0>(v15036))
  t1046 = (0x28 * extract<7:0>(v15036))
  t1047 = (0x29 * extract<7:0>(v15036))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14214127d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14287ee39: mov rbp, rsp
    rbp = v2783;

    // 0x14287ee43: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x14287ee4b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14287ee53: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x14287ee8a: mov r13, rdx
    r13 = v2869;

    // 0x14287eea1: mov rax, r10
    rax = v2882;

    // 0x14287eecc: mov r8, rsi
    r8 = v2807;

    // 0x14287eecf: xor r8, rax
    r8 = v2934;

    // 0x14287eed6: mov rcx, r8
    rcx = v2945;

    // 0x14287eedd: mov r15, r8
    r15 = v2945;

    // 0x14287eef1: mov r11, rsi
    r11 = v2807;

    // 0x14287eef4: xor r11, r9
    r11 = v2974;

    // 0x14287eefb: mov rcx, r11
    rcx = v2985;

    // 0x14287ef02: mov rbx, r11
    rbx = v2985;

    // 0x14287ef34: mov r9, rsi
    r9 = v2807;

    // 0x14287ef37: xor r9, rax
    r9 = v3052;

    // 0x14287ef3e: mov rcx, r9
    rcx = v3063;

    // 0x14287ef45: mov r11, r9
    r11 = v3063;

    // 0x14287ef4c: shr r11, cl
    r11 = v3078;

    // 0x14287ef6c: or rcx, r8
    rcx = v3045;

    // 0x14287ef7c: mov r9, rsi
    r9 = v2807;

    // 0x14287ef7f: xor r9, r8
    r9 = v3146;

    // 0x14287ef86: mov rcx, r9
    rcx = v3157;

    // 0x14287ef8d: mov r11, r9
    r11 = v3157;

    // 0x14287efbf: mov r8, r14
    r8 = v2805;

    // 0x14287efc9: mov r14, rax
    r14 = v3225;

    // 0x14287efdc: imul rdi, rcx
    rdi = v2926;

    // 0x14287efe0: mov r15, rcx
    r15 = v3218;

    // 0x14287eff4: mov r8, rsi
    r8 = v2807;

    // 0x14287eff7: xor r8, rdi
    r8 = v3293;

    // 0x14287effe: mov rcx, r8
    rcx = v3304;

    // 0x14287f005: mov rdx, r8
    rdx = v3304;

    // 0x14287f01c: mov r11, rsi
    r11 = v2807;

    // 0x14287f01f: xor r11, r9
    r11 = v3340;

    // 0x14287f026: mov rcx, r11
    rcx = v3351;

    // 0x14287f02d: mov r8, r11
    r8 = v3351;

    // 0x14287f04f: mov r11, rsi
    r11 = v2807;

    // 0x14287f052: xor r11, r9
    r11 = v3402;

    // 0x14287f059: mov rcx, r11
    rcx = v3413;

    // 0x14287f060: mov rbx, r11
    rbx = v3413;

    // 0x14287f098: mov r11, rsi
    r11 = v2807;

    // 0x14287f09b: xor r11, r9
    r11 = v3479;

    // 0x14287f0a2: mov rcx, r11
    rcx = v3490;

    // 0x14287f0a9: mov rbx, r11
    rbx = v3490;

    // 0x14287f0e4: mov r9, rsi
    r9 = v2807;

    // 0x14287f0e7: xor r9, r8
    r9 = v3577;

    // 0x14287f0ee: mov rcx, r9
    rcx = v3588;

    // 0x14287f0f5: mov r11, r9
    r11 = v3588;

    // 0x14287f12b: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14287f12f: add rcx, rdx
    rcx = v3671;

    // 0x14287f139: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14287f152: imul rcx, rdx
    rcx = t1;

    // 0x14287f15d: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x14287f165: add rdx, rcx
    rdx = t2;

    // 0x14287f16c: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14287f175: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14287f18d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14287f196: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14287f1a5: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14287f1b4: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14287f1c3: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14287f1d2: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14287f1e1: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14287f1f0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14287f219: mov rdx, rsi
    rdx = v2807;

    // 0x14287f231: mov rcx, rdx
    rcx = v3952;

    // 0x14287f238: or rax, rcx
    rax = v3962;

    // 0x14287f23b: mov rcx, rsi
    rcx = v2807;

    // 0x14287f266: or rax, rcx
    rax = v4011;

    // 0x14287f269: mov rcx, r10
    rcx = v2882;

    // 0x14287f26c: sub rcx, rax
    rcx = v4034;

    // 0x14287f26f: mov rdi, r14
    rdi = v3248;

    // 0x14287f275: imul rcx, r15
    rcx = v4036;

    // 0x14287f28a: mov rdx, r10
    rdx = v2882;

    // 0x14287f2ac: mov rax, rdi
    rax = v4118;

    // 0x14287f2bd: mov r9, rax
    r9 = v4122;

    // 0x14287f2c0: xor r9, r8
    r9 = v4129;

    // 0x14287f2c7: mov rcx, r9
    rcx = v4140;

    // 0x14287f2ce: mov rdx, r9
    rdx = v4140;

    // 0x14287f2e5: mov r11, rax
    r11 = v4122;

    // 0x14287f2e8: xor r11, r9
    r11 = v4176;

    // 0x14287f2ef: mov rcx, r11
    rcx = v4187;

    // 0x14287f2f6: mov r13, r11
    r13 = v4187;

    // 0x14287f318: mov r9, rax
    r9 = v4122;

    // 0x14287f31b: mov r15, rax
    r15 = v4122;

    // 0x14287f322: xor r9, r8
    r9 = v4238;

    // 0x14287f329: mov rcx, r9
    rcx = v4262;

    // 0x14287f330: mov r11, r9
    r11 = v4262;

    // 0x14287f347: mov rdx, rax
    rdx = v4293;

    // 0x14287f384: mov rcx, r8
    rcx = v4333;

    // 0x14287f387: or rcx, rdx
    rcx = v4300;

    // 0x14287f397: mov r8, r15
    r8 = v4242;

    // 0x14287f39a: xor r8, rdx
    r8 = v4400;

    // 0x14287f3a1: mov rcx, r8
    rcx = v4411;

    // 0x14287f3a8: mov r11, r8
    r11 = v4411;

    // 0x14287f3e1: mov r11, rdi
    r11 = v4118;

    // 0x14287f3e4: xor r11, r8
    r11 = v4487;

    // 0x14287f3eb: mov rcx, r11
    rcx = v4498;

    // 0x14287f3f2: mov rdx, r11
    rdx = v4498;

    // 0x14287f414: mov r11, rdi
    r11 = v4118;

    // 0x14287f417: xor r11, r8
    r11 = v4556;

    // 0x14287f41e: mov rcx, r11
    rcx = v4567;

    // 0x14287f425: mov rbx, r11
    rbx = v4567;

    // 0x14287f457: mov r12, rdi
    r12 = v4118;

    // 0x14287f45a: xor r12, rbx
    r12 = v4623;

    // 0x14287f461: mov rcx, r12
    rcx = v4645;

    // 0x14287f468: mov r11, r12
    r11 = v4645;

    // 0x14287f486: mov rax, rdi
    rax = v4118;

    // 0x14287f489: xor rax, rbx
    rax = v4692;

    // 0x14287f490: mov rcx, rax
    rcx = v4703;

    // 0x14287f497: mov r12, rax
    r12 = v4703;

    // 0x14287f4ce: mov rax, rdi
    rax = v4118;

    // 0x14287f4d5: mov r15, rax
    r15 = v4786;

    // 0x14287f4df: mov rax, rdi
    rax = v4118;

    // 0x14287f4e6: mov rdx, rax
    rdx = v4808;

    // 0x14287f577: mov rcx, r10
    rcx = v4527;

    // 0x14287f57e: or rcx, rax
    rcx = v5102;

    // 0x14287f581: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3808;

    // 0x14287f588: mov rax, rdx
    rax = v5116;

    // 0x14287f5a5: imul rsi, rcx
    rsi = v4106;

    // 0x14287f5ac: mov r10, rdi
    r10 = v5152;

    // 0x14287f5b9: mov r8, qword ptr [rbp - 0x68]
    r8 = v2809;

    // 0x14287f5c0: mov rdi, qword ptr [rbp - 0x50]
    rdi = v4077;

    // 0x14287f5e4: imul r11, rcx
    r11 = v5185;

    // 0x14287f5eb: mov rdi, rax
    rdi = v5215;

    // 0x14287f5fb: mov r9, qword ptr [rbp - 0x18]
    r9 = v2886;

    // 0x14287f60f: imul rsi, rcx
    rsi = v5246;

    // 0x14287f64b: mov rax, qword ptr [rbp - 0x30]
    rax = v2871;

    // 0x14287f68c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3873;

    // 0x14287f693: mov r11, rax
    r11 = v5390;

    // 0x14287f696: xor r11, rsi
    r11 = t3;

    // 0x14287f699: imul r11, rsi
    r11 = t4;

    // 0x14287f69d: mov rcx, r11
    rcx = v5401;

    // 0x14287f6a0: shr rcx, 0x3c
    rcx = t5;

    // 0x14287f6a4: mov r10, r11
    r10 = v5401;

    // 0x14287f6a7: shr r10, 0x20
    r10 = t6;

    // 0x14287f6ab: shr r10, cl
    r10 = t7;

    // 0x14287f6ae: xor r10, r11
    r10 = t8;

    // 0x14287f6b1: imul r10, rsi
    r10 = t9;

    // 0x14287f6bf: mov rbx, rax
    rbx = v5390;

    // 0x14287f6c2: xor rbx, r11
    rbx = t10;

    // 0x14287f6c5: imul rbx, r11
    rbx = t11;

    // 0x14287f6c9: mov rcx, rbx
    rcx = v5452;

    // 0x14287f6cc: shr rcx, 0x3c
    rcx = t12;

    // 0x14287f6d0: mov rsi, rbx
    rsi = v5452;

    // 0x14287f6d3: shr rsi, 0x20
    rsi = t13;

    // 0x14287f6d7: shr rsi, cl
    rsi = t14;

    // 0x14287f6da: xor rsi, rbx
    rsi = t15;

    // 0x14287f6dd: imul rsi, r11
    rsi = t16;

    // 0x14287f6e1: xor r10, rsi
    r10 = t17;

    // 0x14287f6ee: mov rbx, rax
    rbx = v5390;

    // 0x14287f6f1: mov rdi, rax
    rdi = v5390;

    // 0x14287f6f4: xor rbx, r11
    rbx = t18;

    // 0x14287f6f7: imul rbx, r11
    rbx = t19;

    // 0x14287f6fb: mov rcx, rbx
    rcx = v5512;

    // 0x14287f6fe: shr rcx, 0x3c
    rcx = t20;

    // 0x14287f702: mov r14, rbx
    r14 = v5512;

    // 0x14287f705: shr r14, 0x20
    r14 = t21;

    // 0x14287f709: shr r14, cl
    r14 = t22;

    // 0x14287f716: xor rcx, r10
    rcx = t23;

    // 0x14287f719: xor r14, rbx
    r14 = t24;

    // 0x14287f71c: imul r14, r11
    r14 = t25;

    // 0x14287f720: xor r14, rsi
    r14 = t26;

    // 0x14287f72d: xor r11, r14
    r11 = t27;

    // 0x14287f730: mov rax, r8
    rax = v5164;

    // 0x14287f73d: mov r15, r8
    r15 = v5164;

    // 0x14287f749: mov r8, qword ptr [rbp - 0x90]
    r8 = v3656;

    // 0x14287f750: mov r9, r8
    r9 = v5614;

    // 0x14287f767: sub r10, r8
    r10 = v5637;

    // 0x14287f76a: mov r14, r8
    r14 = v5614;

    // 0x14287f778: or r11, rcx
    r11 = t28;

    // 0x14287f77b: sete bl
    rbx = t29;

    // 0x14287f788: mov rax, rdi
    rax = v5503;

    // 0x14287f78b: xor rax, r11
    rax = t30;

    // 0x14287f78e: imul rax, r11
    rax = t31;

    // 0x14287f792: mov rcx, rax
    rcx = v5681;

    // 0x14287f795: shr rcx, 0x3c
    rcx = t32;

    // 0x14287f799: mov r12, rax
    r12 = v5681;

    // 0x14287f79c: shr r12, 0x20
    r12 = t33;

    // 0x14287f7a0: shr r12, cl
    r12 = t34;

    // 0x14287f7a3: xor r12, rax
    r12 = t35;

    // 0x14287f7a6: imul r12, r11
    r12 = t36;

    // 0x14287f7ac: xor r12, rsi
    r12 = t37;

    // 0x14287f7be: sete cl
    rcx = t38;

    // 0x14287f7c1: mov r12, rcx
    r12 = v5752;

    // 0x14287f7d1: mov r11, rdi
    r11 = v5503;

    // 0x14287f7d4: xor r11, rdx
    r11 = t39;

    // 0x14287f7d7: imul r11, rdx
    r11 = t40;

    // 0x14287f7db: mov rcx, r11
    rcx = v5769;

    // 0x14287f7de: shr rcx, 0x3c
    rcx = t41;

    // 0x14287f7e2: mov rbx, r11
    rbx = v5769;

    // 0x14287f7e5: shr rbx, 0x20
    rbx = t42;

    // 0x14287f7e9: shr rbx, cl
    rbx = t43;

    // 0x14287f7f3: xor rbx, r11
    rbx = t44;

    // 0x14287f7f6: imul rbx, rdx
    rbx = t45;

    // 0x14287f7fa: xor rbx, rsi
    rbx = t46;

    // 0x14287f807: add r8, rbx
    r8 = t47;

    // 0x14287f80a: sub r9, r10
    r9 = v5618;

    // 0x14287f80d: add r8, r9
    r8 = v5836;

    // 0x14287f814: add r8, r10
    r8 = v5657;

    // 0x14287f821: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4122;

    // 0x14287f825: xor rsi, rdx
    rsi = v5872;

    // 0x14287f82c: mov rcx, rsi
    rcx = v5883;

    // 0x14287f833: mov r10, rsi
    r10 = v5883;

    // 0x14287f847: mov rax, r14
    rax = v5647;

    // 0x14287f84a: sub r10, r14
    r10 = v5923;

    // 0x14287f857: mov r13, qword ptr [rbp - 0x20]
    r13 = v3782;

    // 0x14287f85b: mov r11, r13
    r11 = v5942;

    // 0x14287f85e: xor r11, rdx
    r11 = t48;

    // 0x14287f861: imul r11, rdx
    r11 = t49;

    // 0x14287f865: mov rcx, r11
    rcx = v5953;

    // 0x14287f868: shr rcx, 0x3c
    rcx = t50;

    // 0x14287f86c: mov rsi, r11
    rsi = v5953;

    // 0x14287f86f: shr rsi, 0x20
    rsi = t51;

    // 0x14287f873: shr rsi, cl
    rsi = t52;

    // 0x14287f88a: xor rsi, r11
    rsi = t53;

    // 0x14287f88d: imul rsi, rdx
    rsi = t54;

    // 0x14287f89b: mov r10, r13
    r10 = v5942;

    // 0x14287f89e: xor r10, rdx
    r10 = t55;

    // 0x14287f8a1: imul r10, rdx
    r10 = t56;

    // 0x14287f8a5: mov rcx, r10
    rcx = v6025;

    // 0x14287f8a8: shr rcx, 0x3c
    rcx = t57;

    // 0x14287f8ac: mov r11, r10
    r11 = v6025;

    // 0x14287f8af: shr r11, 0x20
    r11 = t58;

    // 0x14287f8b3: shr r11, cl
    r11 = t59;

    // 0x14287f8b6: xor r11, r10
    r11 = t60;

    // 0x14287f8b9: imul r11, rdx
    r11 = t61;

    // 0x14287f8bd: xor r11, rsi
    r11 = t62;

    // 0x14287f8ca: xor r10, r11
    r10 = t63;

    // 0x14287f8d7: mov rbx, r13
    rbx = v5942;

    // 0x14287f8da: xor rbx, rdx
    rbx = t64;

    // 0x14287f8dd: imul rbx, rdx
    rbx = t65;

    // 0x14287f8e1: mov rcx, rbx
    rcx = v6092;

    // 0x14287f8e4: shr rcx, 0x3c
    rcx = t66;

    // 0x14287f8e8: mov r11, rbx
    r11 = v6092;

    // 0x14287f8eb: shr r11, 0x20
    r11 = t67;

    // 0x14287f8ef: shr r11, cl
    r11 = t68;

    // 0x14287f8f2: xor r11, rbx
    r11 = t69;

    // 0x14287f8f5: imul r11, rdx
    r11 = t70;

    // 0x14287f8f9: xor r11, rsi
    r11 = t71;

    // 0x14287f906: mov rbx, r13
    rbx = v5942;

    // 0x14287f909: xor rbx, rdx
    rbx = t72;

    // 0x14287f90c: imul rbx, rdx
    rbx = t73;

    // 0x14287f910: mov rcx, rbx
    rcx = v6150;

    // 0x14287f913: shr rcx, 0x3c
    rcx = t74;

    // 0x14287f917: mov r12, rbx
    r12 = v6150;

    // 0x14287f91a: shr r12, 0x20
    r12 = t75;

    // 0x14287f91e: shr r12, cl
    r12 = t76;

    // 0x14287f92b: xor rcx, r11
    rcx = t77;

    // 0x14287f92e: or rcx, r10
    rcx = t78;

    // 0x14287f931: xor r12, rbx
    r12 = t79;

    // 0x14287f934: imul r12, rdx
    r12 = t80;

    // 0x14287f938: xor r12, rsi
    r12 = t81;

    // 0x14287f945: xor rdx, r12
    rdx = t82;

    // 0x14287f948: mov r13, qword ptr [rbp - 0x30]
    r13 = v2871;

    // 0x14287f94f: mov r14, r15
    r14 = v5594;

    // 0x14287f959: mov r15, rax
    r15 = v5930;

    // 0x14287f966: sub r10, rsi
    r10 = v6239;

    // 0x14287f974: mov rax, qword ptr [rbp - 0x40]
    rax = v4527;

    // 0x14287f97f: mov r11, rdi
    r11 = v5984;

    // 0x14287f982: sub r11, r8
    r11 = v6286;

    // 0x14287f985: sub r11, r10
    r11 = v6288;

    // 0x14287f98c: mov rax, qword ptr [rbp - 0x58]
    rax = v5080;

    // 0x14287f99b: add rsi, r9
    rsi = v6319;

    // 0x14287f9a7: or rdx, rcx
    rdx = t83;

    // 0x14287f9aa: sete dil
    rdi = t84;

    // 0x14287f9b8: mov rax, qword ptr [rbp - 0xb8]
    rax = v2807;

    // 0x14287f9bf: xor rax, rdx
    rax = v6357;

    // 0x14287f9c6: mov rcx, rax
    rcx = v6368;

    // 0x14287f9cd: mov rbx, rax
    rbx = v6368;

    // 0x14287f9d7: or edi, dword ptr [rbp - 0x38]
    rdi = t85;

    // 0x14287f9e8: sub rbx, r15
    rbx = v6423;

    // 0x14287f9f2: sub rbx, r8
    rbx = v6430;

    // 0x14287f9f5: sub rbx, r10
    rbx = v6449;

    // 0x14287f9f8: sub rbx, r11
    rbx = v6457;

    // 0x14287f9fb: sub rbx, rsi
    rbx = v6465;

    // 0x14287fa0b: add r8, qword ptr [rbp - 0x108]
    r8 = v3673;

    // 0x14287fa12: add r8, r9
    r8 = v6491;

    // 0x14287fa15: add r8, rsi
    r8 = v6499;

    // 0x14287fa25: mov r8, rcx
    r8 = v6517;

    // 0x14287fa2f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5324;

    // 0x14287fa47: mov rsi, r15
    rsi = v6531;

    // 0x14287fa4d: add r8, rdx
    r8 = v6525;

    // 0x14287fa5e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3743;

    // 0x14287fa62: imul r10, rcx
    r10 = t86;

    // 0x14287fa66: sub rcx, rsi
    rcx = v6584;

    // 0x14287fa69: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2839;

    // 0x14287fa85: mov rdx, r12
    rdx = v6317;

    // 0x14287fa88: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6268;

    // 0x14287fa8c: or rdx, rbx
    rdx = v6633;

    // 0x14287fa93: or r8, rdx
    r8 = v6613;

    // 0x14287fa96: imul rcx, r8
    rcx = v6590;

    // 0x14287fa9a: sub r10, rsi
    r10 = v6586;

    // 0x14287fa9d: sub r10, rcx
    r10 = t87;

    // 0x14287faa4: add r10, rcx
    r10 = v6660;

    // 0x14287faa7: add r10, rsi
    r10 = v6684;

    // 0x14287faae: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3756;

    // 0x14287fab5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3795;

    // 0x14287fabc: sub rcx, rdx
    rcx = t88;

    // 0x14287fabf: or r8, rdi
    r8 = v6653;

    // 0x14287fac6: mov r11, rdi
    r11 = v6405;

    // 0x14287fac9: imul rcx, r8
    rcx = v6715;

    // 0x14287facd: add rcx, rdx
    rcx = t89;

    // 0x14287fad7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5798;

    // 0x14287fadb: or rdi, qword ptr [rbp - 0x118]
    rdi = v5596;

    // 0x14287faf0: mov r10, qword ptr [rbp - 0x28]
    r10 = v4122;

    // 0x14287faf4: mov rsi, r10
    rsi = v6788;

    // 0x14287faf7: xor rsi, rdx
    rsi = v6786;

    // 0x14287fafe: mov rcx, rsi
    rcx = v6799;

    // 0x14287fb05: mov r8, rsi
    r8 = v6799;

    // 0x14287fb0c: shr r8, cl
    r8 = v6814;

    // 0x14287fb20: mov rsi, r10
    rsi = v6788;

    // 0x14287fb23: xor rsi, rdx
    rsi = v6839;

    // 0x14287fb2a: mov rcx, rsi
    rcx = v6850;

    // 0x14287fb31: mov r10, rsi
    r10 = v6850;

    // 0x14287fb45: mov r8, r10
    r8 = v6890;

    // 0x14287fb56: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3769;

    // 0x14287fb5d: mov rdx, rsi
    rdx = v6912;

    // 0x14287fb64: mov rcx, rdi
    rcx = v6768;

    // 0x14287fb67: or rcx, qword ptr [rbp - 0x18]
    rcx = v6249;

    // 0x14287fb76: mov r10, rsi
    r10 = v6912;

    // 0x14287fb9f: add rcx, rdx
    rcx = v6916;

    // 0x14287fbaa: add rdx, rax
    rdx = v6986;

    // 0x14287fbc1: sub rdx, r8
    rdx = v6990;

    // 0x14287fbd5: add rcx, r8
    rcx = v6976;

    // 0x14287fbd8: sub rax, r8
    rax = v6966;

    // 0x14287fbdb: add rax, r10
    rax = v7038;

    // 0x14287fbe2: add rcx, rsi
    rcx = v7042;

    // 0x14287fbe5: sub rax, rsi
    rax = v7058;

    // 0x14287fbec: add rax, rcx
    rax = v7070;

    // 0x14287fbf6: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4467;

    // 0x14287fbfd: or rcx, qword ptr [rbp - 0x148]
    rcx = v4293;

    // 0x14287fc04: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2807;

    // 0x14287fc0b: mov rax, qword ptr [rbp - 0x20]
    rax = v3782;

    // 0x14287fc0f: sub rax, rdi
    rax = v7120;

    // 0x14287fc12: or rcx, qword ptr [rbp - 0x78]
    rcx = v4333;

    // 0x14287fc1c: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5055;

    // 0x14287fc42: imul r13, rax
    r13 = v7122;

    // 0x14287fc50: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2805;

    // 0x14287fc5f: add rdx, rcx
    rdx = v7213;

    // 0x14287fc69: mov r12, qword ptr [rbp - 0x160]
    r12 = v3860;

    // 0x14287fc70: or edx, r12d
    rdx = t90;

    // 0x14287fc73: lea ecx, [r15 + r12]
    rcx = t91;

    // 0x14287fc77: mov r9d, ecx
    r9 = t91;

    // 0x14287fc7c: add r13, rdi
    r13 = v7207;

    // 0x14287fc86: mov r13, rdi
    r13 = v7118;

    // 0x14287fc89: mov esi, r12d
    rsi = t92;

    // 0x14287fc91: and esi, edx
    rsi = t93;

    // 0x14287fc93: and r9d, edx
    r9 = t94;

    // 0x14287fc9d: mov r8, r15
    r8 = v6531;

    // 0x14287fca4: mov rdi, r12
    rdi = v7244;

    // 0x14287fca7: shr rdi, 0x1d
    rdi = t95;

    // 0x14287fcab: mov ebx, edi
    rbx = t96;

    // 0x14287fcad: and ebx, eax
    rbx = t97;

    // 0x14287fcaf: lea r11d, [r8 + rdi]
    r11 = t98;

    // 0x14287fcb3: or edi, r8d
    rdi = t99;

    // 0x14287fcc3: seta sil
    rsi = t100;

    // 0x14287fcc7: add r11d, edx
    r11 = t98;

    // 0x14287fcca: mov r10d, r11d
    r10 = t98;

    // 0x14287fcd0: sub r11d, esi
    r11 = t101;

    // 0x14287fcd3: mov r14d, r11d
    r14 = t101;

    // 0x14287fcd6: shl r11, 0x1d
    r11 = t102;

    // 0x14287fcda: or rcx, r11
    rcx = v7421;

    // 0x14287fcdd: and r10d, eax
    r10 = t103;

    // 0x14287fce0: and r14d, eax
    r14 = t104;

    // 0x14287fce3: shr r12, 0x3a
    r12 = t105;

    // 0x14287fcee: or r9b, r12b
    r9 = t106;

    // 0x14287fcf4: seta bl
    rbx = t107;

    // 0x14287fd14: mov r10, qword ptr [rbp - 0x128]
    r10 = v5339;

    // 0x14287fd26: seta bl
    rbx = t108;

    // 0x14287fd29: mov r10, qword ptr [rbp - 0x138]
    r10 = v5303;

    // 0x14287fd30: mov r11, qword ptr [rbp - 0x130]
    r11 = v5354;

    // 0x14287fd3b: add edi, esi
    rdi = t109;

    // 0x14287fd3d: neg edi
    rdi = t110;

    // 0x14287fd45: sete dil
    rdi = t111;

    // 0x14287fd49: add r15b, r12b
    r15 = t106;

    // 0x14287fd4c: add r15b, dl
    r15 = t106;

    // 0x14287fd4f: and sil, dil
    rsi = t112;

    // 0x14287fd52: or sil, bl
    rsi = t113;

    // 0x14287fd55: add sil, r9b
    rsi = t114;

    // 0x14287fd58: sub r15b, sil
    r15 = t115;

    // 0x14287fd5b: movzx eax, r15b
    rax = t116;

    // 0x14287fd5f: shl rax, 0x3a
    rax = t117;

    // 0x14287fd6d: and rcx, rdx
    rcx = t118;

    // 0x14287fd70: or rcx, rax
    rcx = t119;

    // 0x14287fd73: mov rax, qword ptr [rbp - 0xc8]
    rax = v3821;

    // 0x14287fd7a: sub rax, rcx
    rax = t120;

    // 0x14287fd7d: imul rax, qword ptr [rbp - 0x60]
    rax = v7659;

    // 0x14287fd82: add rax, rcx
    rax = t121;

    // 0x14287fd96: mov rsi, r13
    rsi = v7286;

    // 0x14287fd9d: mov r9, qword ptr [rbp - 0x10]
    r9 = v6768;

    // 0x14287fda1: mov rdx, r9
    rdx = v7698;

    // 0x14287fda8: mov r11, r13
    r11 = v7286;

    // 0x14287fdc1: add rdx, rsi
    rdx = v7694;

    // 0x14287fdd5: add rsi, qword ptr [rbp - 0x158]
    rsi = v4364;

    // 0x14287fde4: add r8, rax
    r8 = v7710;

    // 0x14287fdeb: imul rsi, rcx
    rsi = v7690;

    // 0x14287fdef: add rsi, r8
    rsi = v7770;

    // 0x14287fdf2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6249;

    // 0x14287fdfe: sub rax, r13
    rax = v7710;

    // 0x14287fe01: add rax, rdi
    rax = v7788;

    // 0x14287fe04: sub rsi, r13
    rsi = v7774;

    // 0x14287fe07: add r13, rdx
    r13 = v7720;

    // 0x14287fe0f: sub rax, rsi
    rax = v7800;

    // 0x14287fe12: add r13, rsi
    r13 = v7824;

    // 0x14287fe15: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6741;

    // 0x14287fe1d: add r13, rax
    r13 = v7846;

    // 0x14287fe2a: mov rax, qword ptr [rbp - 0xa8]
    rax = v3834;

    // 0x14287fe31: mov rdi, rax
    rdi = v7860;

    // 0x14287fe34: imul rdi, rsi
    rdi = t122;

    // 0x14287fe38: mov rcx, r9
    rcx = v7698;

    // 0x14287fe3b: mov r14, r9
    r14 = v7698;

    // 0x14287fe42: mov r11, rax
    r11 = v7860;

    // 0x14287fe5b: add rcx, rdi
    rcx = v7864;

    // 0x14287fe83: mov r15, qword ptr [rbp - 0x28]
    r15 = v6890;

    // 0x14287fe92: imul r8, r11
    r8 = t123;

    // 0x14287fe96: add r8, rax
    r8 = v7934;

    // 0x14287fe99: add r9, r8
    r9 = t124;

    // 0x14287fea0: sub r8, r9
    r8 = v7938;

    // 0x14287fead: add rsi, r8
    rsi = t125;

    // 0x14287feb0: add rsi, rdi
    rsi = t126;

    // 0x14287feb8: sub r8, rsi
    r8 = v7958;

    // 0x14287fec5: add rdi, r8
    rdi = t127;

    // 0x14287fec8: imul r11, rdx
    r11 = t128;

    // 0x14287fecc: sub rax, r9
    rax = v7880;

    // 0x14287fecf: add rax, r11
    rax = v8006;

    // 0x14287fed2: add r9, rcx
    r9 = v7890;

    // 0x14287fed5: sub rax, rsi
    rax = v8018;

    // 0x14287fed8: add r9, rsi
    r9 = v8026;

    // 0x14287fee0: sub rax, rdi
    rax = v8034;

    // 0x14287fee3: add r9, rdi
    r9 = v8042;

    // 0x14287feea: add r9, rax
    r9 = v8062;

    // 0x14287fef7: mov rax, qword ptr [rbp - 0x100]
    rax = v3692;

    // 0x14287fefe: imul rax, rcx
    rax = t129;

    // 0x14287ff06: mov rax, qword ptr [rbp - 0x48]
    rax = v3724;

    // 0x14287ff12: mov r14, qword ptr [rbp - 0xd0]
    r14 = v3707;

    // 0x14287ff19: sub r14, rax
    r14 = v8118;

    // 0x14287ff21: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4118;

    // 0x14287ff58: mov r11, qword ptr [rbp - 0xe8]
    r11 = v4808;

    // 0x14287ff6d: or r8, rsi
    r8 = v8229;

    // 0x14287ff90: mov r12, qword ptr [rbp - 0x168]
    r12 = v4786;

    // 0x14287ffb7: mov rdx, r14
    rdx = v8120;

    // 0x14287ffc1: add r8, r14
    r8 = v8120;

    // 0x14287ffc4: add r8, rax
    r8 = v8373;

    // 0x14287ffe3: mov rax, qword ptr [rbp - 0x70]
    rax = v4118;

    // 0x14287fff4: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8103;

    // 0x14287fff8: add rcx, r8
    rcx = v8437;

    // 0x142880003: sub rdx, r8
    rdx = v8360;

    // 0x14288001a: mov rdx, rsi
    rdx = v8400;

    // 0x14288002d: mov rdi, r11
    rdi = v8213;

    // 0x14288005a: or rax, r11
    rax = v8634;

    // 0x14288006a: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4808;

    // 0x14288008d: mov r14, qword ptr [rbp - 0x178]
    r14 = v2673;

    // 0x142880094: mov r11, qword ptr [rbp - 0x38]
    r11 = v6563;

    // 0x14288009b: mov r11, qword ptr [rbp - 0x80]
    r11 = v6692;

    // 0x1428800a3: mov r11, qword ptr [rbp - 0xb0]
    r11 = v6747;

    // 0x1428800ae: mov r11, qword ptr [rbp - 0x98]
    r11 = v7090;

    // 0x1428800b9: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7267;

    // 0x1428800c4: mov r11, qword ptr [rbp - 0x78]
    r11 = v7223;

    // 0x1428800cf: mov r11, qword ptr [rbp - 0xc8]
    r11 = v7671;

    // 0x142880120: or rax, rcx
    rax = v8908;

    // 0x142880131: add rax, qword ptr [rbp - 0xa8]
    rax = v8479;

    // 0x142880138: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4118;

    // 0x142880140: add rdx, qword ptr [rbp - 0xd0]
    rdx = v8120;

    // 0x142880147: sub rdx, r8
    rdx = v8942;

    // 0x142880157: imul rcx, qword ptr [rbp - 0x100]
    rcx = t130;

    // 0x14288015f: sub rcx, qword ptr [rbp - 0x48]
    rcx = v8967;

    // 0x142880163: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6268;

    // 0x14288016b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8086;

    // 0x14288016f: add rsi, rax
    rsi = v8985;

    // 0x142880172: sub rdx, rax
    rdx = v8950;

    // 0x142880175: sub rcx, rax
    rcx = v8971;

    // 0x142880178: mov r15, qword ptr [rbp - 0x58]
    r15 = v6317;

    // 0x142880180: add rsi, rdx
    rsi = v8987;

    // 0x142880183: sub rcx, rdx
    rcx = v9003;

    // 0x142880186: mov r12, qword ptr [rbp - 0x50]
    r12 = v6741;

    // 0x14288018e: add rcx, rsi
    rcx = v9017;

    // 0x1428801a2: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3847;

    // 0x1428801a9: mov rcx, rdi
    rcx = v9060;

    // 0x1428801ac: imul rcx, rdx
    rcx = t131;

    // 0x1428801b0: mov r8, qword ptr [rbp - 0x88]
    r8 = v6922;

    // 0x1428801cd: add rax, rcx
    rax = v9064;

    // 0x1428801d0: imul rdi, rsi
    rdi = t132;

    // 0x1428801ed: add rdx, rdi
    rdx = v9090;

    // 0x1428801fa: add rsi, rdx
    rsi = t133;

    // 0x1428801fd: add rsi, rcx
    rsi = t134;

    // 0x142880212: add rcx, rdx
    rcx = t135;

    // 0x142880215: sub rcx, rsi
    rcx = v9157;

    // 0x142880222: add rdi, rcx
    rdi = t136;

    // 0x14288022f: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2807;

    // 0x142880236: mov r9, r11
    r9 = v9185;

    // 0x142880239: xor r9, r8
    r9 = v9183;

    // 0x142880240: mov rcx, r9
    rcx = v9196;

    // 0x142880247: mov r10, r9
    r10 = v9196;

    // 0x142880262: mov r9, r11
    r9 = v9185;

    // 0x142880265: xor r9, r8
    r9 = v9236;

    // 0x14288026c: mov rcx, r9
    rcx = v9247;

    // 0x14288026f: mov r11, r9
    r11 = v9247;

    // 0x1428802a2: add r8, rdx
    r8 = t137;

    // 0x1428802a5: add rax, rsi
    rax = v9082;

    // 0x1428802a8: sub r8, rsi
    r8 = v9309;

    // 0x1428802af: add rax, rdi
    rax = v9317;

    // 0x1428802b2: sub r8, rdi
    r8 = v9325;

    // 0x1428802bf: add rcx, r8
    rcx = t138;

    // 0x1428802c6: add rcx, rax
    rcx = v9337;

    // 0x1428802d0: mov rax, qword ptr [rbp - 0xf0]
    rax = v3873;

    // 0x1428802d7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7527;

    // 0x1428802de: sub rax, rcx
    rax = v9386;

    // 0x1428802e1: imul rax, qword ptr [rbp - 0x60]
    rax = v9390;

    // 0x1428802e6: add rax, rcx
    rax = v9398;

    // 0x1428802f0: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5984;

    // 0x1428802fb: mov rax, qword ptr [rbp - 0x170]
    rax = v5618;

    // 0x142880302: sub rax, rdx
    rax = v9427;

    // 0x142880309: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6430;

    // 0x142880310: sub rcx, rdx
    rcx = v9441;

    // 0x142880313: sub rcx, rax
    rcx = v9443;

    // 0x142880316: mov rsi, rcx
    rsi = v9451;

    // 0x142880319: mov rcx, rax
    rcx = v9437;

    // 0x142880329: add rdx, qword ptr [rbp - 0x108]
    rdx = v3673;

    // 0x142880330: add rdx, rcx
    rdx = v9473;

    // 0x142880344: add rcx, rax
    rcx = v9491;

    // 0x142880358: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6768;

    // 0x142880378: add rcx, rdx
    rcx = v9536;

    // 0x142880380: sub rdx, rcx
    rdx = v9532;

    // 0x142880383: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6635;

    // 0x14288038b: sub rdx, rsi
    rdx = v9550;

    // 0x14288038e: mov rdi, rsi
    rdi = v9560;

    // 0x142880391: mov rsi, rdx
    rsi = v9564;

    // 0x14288039e: add rdx, rsi
    rdx = v9576;

    // 0x1428803a5: add rax, qword ptr [rbp - 0xf8]
    rax = v3808;

    // 0x1428803ac: add rax, rcx
    rax = v9590;

    // 0x1428803af: add rax, rdi
    rax = v9598;

    // 0x1428803c0: add rcx, rdx
    rcx = v9622;

    // 0x1428803c6: mov r12, r14
    r12 = v8709;

    // 0x1428803d0: pop rbp
    rbp = v2057;

    // 0x140ad321e: mov rbp, rsp
    rbp = v9655;

    // 0x140ad3228: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x140ad3230: mov rsi, qword ptr [r12 + 0x198]
    rsi = v9503;

    // 0x140ad325a: mov rcx, rax
    rcx = v9692;

    // 0x140ad3260: mov rbx, rdx
    rbx = v9683;

    // 0x140ad3282: mov rdx, rax
    rdx = v9761;

    // 0x140ad3289: mov r11, qword ptr [r12 + 0x100]
    r11 = v9039;

    // 0x140ad32c2: mov rax, r8
    rax = v9836;

    // 0x140ad32c5: or rax, rdx
    rax = v9763;

    // 0x140ad32d0: mov rax, rbx
    rax = v9732;

    // 0x140ad32e0: imul rcx, r11
    rcx = t139;

    // 0x140ad32ee: mov r11, rcx
    r11 = v9874;

    // 0x140ad32f1: mov rbx, rcx
    rbx = v9874;

    // 0x140ad32f4: xor r11, r10
    r11 = t140;

    // 0x140ad32f7: imul r11, r10
    r11 = t141;

    // 0x140ad32fb: mov rcx, r11
    rcx = v9891;

    // 0x140ad32fe: shr rcx, 0x3c
    rcx = t142;

    // 0x140ad3302: mov r14, r11
    r14 = v9891;

    // 0x140ad3305: shr r14, 0x20
    r14 = t143;

    // 0x140ad3309: shr r14, cl
    r14 = t144;

    // 0x140ad330c: add rax, r9
    rax = v9864;

    // 0x140ad3313: xor r14, r11
    r14 = t145;

    // 0x140ad3316: imul r14, r10
    r14 = t146;

    // 0x140ad331a: mov r15, r14
    r15 = v9946;

    // 0x140ad3327: mov r10, rbx
    r10 = v9882;

    // 0x140ad332a: mov r14, rbx
    r14 = v9882;

    // 0x140ad332d: xor r10, r9
    r10 = t147;

    // 0x140ad3330: imul r10, r9
    r10 = t148;

    // 0x140ad3334: mov rcx, r10
    rcx = v9965;

    // 0x140ad3337: shr rcx, 0x3c
    rcx = t149;

    // 0x140ad333b: mov r11, r10
    r11 = v9965;

    // 0x140ad333e: shr r11, 0x20
    r11 = t150;

    // 0x140ad3342: shr r11, cl
    r11 = t151;

    // 0x140ad3345: xor r11, r10
    r11 = t152;

    // 0x140ad3348: imul r11, r9
    r11 = t153;

    // 0x140ad334c: xor r11, r15
    r11 = t154;

    // 0x140ad3359: xor r9, r11
    r9 = t155;

    // 0x140ad336d: xor rbx, r11
    rbx = t156;

    // 0x140ad3370: imul rbx, r11
    rbx = t157;

    // 0x140ad3374: mov rcx, rbx
    rcx = v10041;

    // 0x140ad3377: shr rcx, 0x3c
    rcx = t158;

    // 0x140ad337b: mov r10, rbx
    r10 = v10041;

    // 0x140ad337e: shr r10, 0x20
    r10 = t159;

    // 0x140ad3382: shr r10, cl
    r10 = t160;

    // 0x140ad3385: xor r10, rbx
    r10 = t161;

    // 0x140ad3388: imul r10, r11
    r10 = t162;

    // 0x140ad338c: xor r10, r15
    r10 = t163;

    // 0x140ad339d: mov rbx, r14
    rbx = v9956;

    // 0x140ad33a0: xor rbx, r11
    rbx = t164;

    // 0x140ad33a3: imul rbx, r11
    rbx = t165;

    // 0x140ad33a7: mov rcx, rbx
    rcx = v10110;

    // 0x140ad33aa: shr rcx, 0x3c
    rcx = t166;

    // 0x140ad33ae: mov r14, rbx
    r14 = v10110;

    // 0x140ad33b1: shr r14, 0x20
    r14 = t167;

    // 0x140ad33b5: shr r14, cl
    r14 = t168;

    // 0x140ad33c2: xor rdi, r10
    rdi = t169;

    // 0x140ad33c5: xor r14, rbx
    r14 = t170;

    // 0x140ad33c8: imul r14, r11
    r14 = t171;

    // 0x140ad33d1: xor r14, r15
    r14 = t172;

    // 0x140ad33e0: xor r10, r14
    r10 = t173;

    // 0x140ad33e3: sete al
    rax = t174;

    // 0x140ad33ea: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9402;

    // 0x140ad33fc: mov r15, rcx
    r15 = v10204;

    // 0x140ad33ff: mov r13, rcx
    r13 = v10204;

    // 0x140ad3402: xor r15, r14
    r15 = t175;

    // 0x140ad3405: imul r15, r14
    r15 = t176;

    // 0x140ad3409: mov rcx, r15
    rcx = v10219;

    // 0x140ad340c: shr rcx, 0x3c
    rcx = t177;

    // 0x140ad3410: mov r11, r15
    r11 = v10219;

    // 0x140ad3413: shr r11, 0x20
    r11 = t178;

    // 0x140ad3417: shr r11, cl
    r11 = t179;

    // 0x140ad341a: xor r11, r15
    r11 = t180;

    // 0x140ad342b: mov rax, r13
    rax = v10210;

    // 0x140ad342e: xor rax, r15
    rax = t181;

    // 0x140ad3431: imul rax, r15
    rax = t182;

    // 0x140ad3435: mov rcx, rax
    rcx = v10277;

    // 0x140ad3438: shr rcx, 0x3c
    rcx = t183;

    // 0x140ad343c: mov rdx, rax
    rdx = v10277;

    // 0x140ad343f: shr rdx, 0x20
    rdx = t184;

    // 0x140ad3443: shr rdx, cl
    rdx = t185;

    // 0x140ad3446: imul r11, r14
    r11 = t186;

    // 0x140ad344a: xor rdx, rax
    rdx = t187;

    // 0x140ad344d: imul rdx, r15
    rdx = t188;

    // 0x140ad3451: xor r11, rdx
    r11 = t189;

    // 0x140ad345e: mov r15, r13
    r15 = v10210;

    // 0x140ad3465: xor r15, r14
    r15 = t190;

    // 0x140ad3468: imul r15, r14
    r15 = t191;

    // 0x140ad346c: mov rcx, r15
    rcx = v10350;

    // 0x140ad346f: shr rcx, 0x3c
    rcx = t192;

    // 0x140ad3473: mov r12, r15
    r12 = v10350;

    // 0x140ad3476: shr r12, 0x20
    r12 = t193;

    // 0x140ad347a: shr r12, cl
    r12 = t194;

    // 0x140ad3487: xor rcx, r11
    rcx = t195;

    // 0x140ad348a: xor r12, r15
    r12 = t196;

    // 0x140ad348d: imul r12, r14
    r12 = t197;

    // 0x140ad3491: xor r12, rdx
    r12 = t198;

    // 0x140ad34a2: xor r14, r12
    r14 = t199;

    // 0x140ad34a5: mov rax, qword ptr [rbp - 0x38]
    rax = v9761;

    // 0x140ad34af: or r14, rcx
    r14 = t200;

    // 0x140ad34b2: sete r14b
    r14 = t201;

    // 0x140ad34c0: mov r12, r13
    r12 = v10210;

    // 0x140ad34c3: xor r12, r15
    r12 = t202;

    // 0x140ad34c6: imul r12, r15
    r12 = t203;

    // 0x140ad34ca: mov rcx, r12
    rcx = v10457;

    // 0x140ad34cd: shr rcx, 0x3c
    rcx = t204;

    // 0x140ad34d1: mov r13, r12
    r13 = v10457;

    // 0x140ad34d4: shr r13, 0x20
    r13 = t205;

    // 0x140ad34d8: shr r13, cl
    r13 = t206;

    // 0x140ad34db: xor r13, r12
    r13 = t207;

    // 0x140ad34de: imul r13, r15
    r13 = t208;

    // 0x140ad34e2: and r14b, al
    r14 = t209;

    // 0x140ad34e5: mov r12, rax
    r12 = v10426;

    // 0x140ad34e8: xor r13, rdx
    r13 = t210;

    // 0x140ad34fe: sete r15b
    r15 = t211;

    // 0x140ad3510: or rdi, r9
    rdi = t212;

    // 0x140ad352f: mov rcx, r15
    rcx = v10529;

    // 0x140ad3532: or rcx, r9
    rcx = v10585;

    // 0x140ad3535: mov r9, rcx
    r9 = v10600;

    // 0x140ad353f: or rbx, r8
    rbx = v9836;

    // 0x140ad3546: or r10, rdi
    r10 = t213;

    // 0x140ad3549: setne cl
    rcx = t214;

    // 0x140ad354c: or r8b, cl
    r8 = t214;

    // 0x140ad354f: movzx ecx, r8b
    rcx = t215;

    // 0x140ad3559: or r8, r9
    r8 = v10607;

    // 0x140ad357b: add r8, rcx
    r8 = v10691;

    // 0x140ad3588: mov rax, rsi
    rax = v9679;

    // 0x140ad358e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v9692;

    // 0x140ad35ae: add rdx, rcx
    rdx = v10736;

    // 0x140ad35b5: mov rdi, qword ptr [rbp - 0x48]
    rdi = v9640;

    // 0x140ad35b9: imul r8, qword ptr [rdi + 0x150]
    r8 = t216;

    // 0x140ad3620: imul r8, rdx
    r8 = v10863;

    // 0x140ad3644: imul rsi, qword ptr [rbp - 0x18]
    rsi = v10902;

    // 0x140ad3653: mov rdx, rdi
    rdx = v10763;

    // 0x140ad3656: mov rcx, qword ptr [rdi + 0xa8]
    rcx = v8776;

    // 0x140ad367a: add r8, rdi
    r8 = v10966;

    // 0x140ad3681: mov rcx, rdx
    rcx = v10924;

    // 0x140ad3684: mov rdx, qword ptr [rdx + 0xf8]
    rdx = v8074;

    // 0x140ad3692: mov rax, rdx
    rax = v10995;

    // 0x140ad3695: shr rax, 0x24
    rax = t217;

    // 0x140ad3699: mov rdi, qword ptr [rcx + 0xf0]
    rdi = v7850;

    // 0x140ad36a0: mov r9, rcx
    r9 = v10993;

    // 0x140ad36a7: mov rsi, rdi
    rsi = v11017;

    // 0x140ad36b2: add rsi, rax
    rsi = v11021;

    // 0x140ad36bf: mov rcx, rdi
    rcx = v11017;

    // 0x140ad36c2: mov r8, rdi
    r8 = v11017;

    // 0x140ad36c5: mov rdi, rax
    rdi = v11046;

    // 0x140ad36cb: mov rax, rdx
    rax = v10995;

    // 0x140ad36ce: and rax, rdi
    rax = t218;

    // 0x140ad36d4: mov rcx, rsi
    rcx = v11038;

    // 0x140ad36df: add rsi, rax
    rsi = v11070;

    // 0x140ad36e4: mov rbx, qword ptr [r9 + 0x48]
    rbx = v8750;

    // 0x140ad36e8: mov r10, r9
    r10 = v11019;

    // 0x140ad36eb: mov rdi, rsi
    rdi = v11091;

    // 0x140ad36f1: add rdi, rdi
    rdi = v11113;

    // 0x140ad36f4: lea rax, [rsi + rbx]
    rax = v11107;

    // 0x140ad36f8: mov rdx, rax
    rdx = v11128;

    // 0x140ad36fb: sub rax, rdi
    rax = v11128;

    // 0x140ad3701: mov r9, rsi
    r9 = v11091;

    // 0x140ad370b: mov rcx, rbx
    rcx = v11107;

    // 0x140ad3712: mov rdi, rsi
    rdi = v11091;

    // 0x140ad372b: mov r11, rbx
    r11 = v11107;

    // 0x140ad3750: mov r10, qword ptr [r10 + 0x120]
    r10 = v2057;

    // 0x140ad375c: mov rdx, r10
    rdx = v11288;

    // 0x140ad375f: and rdx, rcx
    rdx = t219;

    // 0x140ad3762: mov rdi, r8
    rdi = v11050;

    // 0x140ad3768: mov r11, r8
    r11 = v11050;

    // 0x140ad3779: mov rsi, r10
    rsi = v11288;

    // 0x140ad377c: shr rsi, 0x1c
    rsi = t220;

    // 0x140ad3780: and rsi, rcx
    rsi = t221;

    // 0x140ad378b: mov r9, rdx
    r9 = v11294;

    // 0x140ad379a: mov r13, r9
    r13 = v11381;

    // 0x140ad37a1: add r13, rdx
    r13 = v11377;

    // 0x140ad37a4: mov r12, rsi
    r12 = v11346;

    // 0x140ad37ab: mov r14, r12
    r14 = v11404;

    // 0x140ad37b2: add r14, r13
    r14 = v11394;

    // 0x140ad37c5: mov rax, r14
    rax = v11417;

    // 0x140ad37c8: mov rdi, rbx
    rdi = v11107;

    // 0x140ad37cb: add rbx, r14
    rbx = v11107;

    // 0x140ad37d8: add r14, r14
    r14 = v11453;

    // 0x140ad37db: mov rcx, rbx
    rcx = v11445;

    // 0x140ad37de: sub rbx, r14
    rbx = v11445;

    // 0x140ad37e5: shr r10, 0x38
    r10 = t222;

    // 0x140ad3806: mov r14, r15
    r14 = v11434;

    // 0x140ad3871: mov rax, r14
    rax = v11719;

    // 0x140ad3874: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11270;

    // 0x140ad387b: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10820;

    // 0x140ad3890: mov r12, qword ptr [rbp - 0x40]
    r12 = v10703;

    // 0x140ad38a1: sub rcx, rax
    rcx = v11774;

    // 0x140ad38b1: add rax, rdx
    rax = v11739;

    // 0x140ad38b4: imul r11, qword ptr [rbp - 0x18]
    r11 = v11792;

    // 0x140ad38c6: mov rax, qword ptr [rbp - 0xa8]
    rax = v11050;

    // 0x140ad38cd: mov rdi, rax
    rdi = v11822;

    // 0x140ad38d0: xor rdi, rsi
    rdi = v11820;

    // 0x140ad38d7: mov rcx, rdi
    rcx = v11833;

    // 0x140ad38de: mov rdx, rdi
    rdx = v11833;

    // 0x140ad38f2: mov r10, rax
    r10 = v11822;

    // 0x140ad38f5: mov rbx, rax
    rbx = v11822;

    // 0x140ad38f8: xor r10, r9
    r10 = v11862;

    // 0x140ad38ff: mov rcx, r10
    rcx = v11875;

    // 0x140ad3906: mov rax, r10
    rax = v11875;

    // 0x140ad3938: mov rsi, rbx
    rsi = v11866;

    // 0x140ad393b: xor rsi, rdx
    rsi = v11943;

    // 0x140ad3942: mov rcx, rsi
    rcx = v11954;

    // 0x140ad3949: mov rdi, rsi
    rdi = v11954;

    // 0x140ad3974: mov rdi, rbx
    rdi = v11866;

    // 0x140ad3977: xor rdi, rdx
    rdi = v12010;

    // 0x140ad397e: mov rcx, rdi
    rcx = v12021;

    // 0x140ad3985: mov r9, rdi
    r9 = v12021;

    // 0x140ad39b8: mov rdi, rbx
    rdi = v11866;

    // 0x140ad39bb: xor rdi, rsi
    rdi = v12093;

    // 0x140ad39c2: mov rcx, rdi
    rcx = v12104;

    // 0x140ad39c9: mov r9, rdi
    r9 = v12104;

    // 0x140ad39f4: mov r10, rax
    r10 = v12165;

    // 0x140ad39fb: mov r14, qword ptr [rbp - 0x48]
    r14 = v9640;

    // 0x140ad39ff: mov rcx, qword ptr [r14 + 0x158]
    rcx = v2059;

    // 0x140ad3a10: mov rsi, rcx
    rsi = v12187;

    // 0x140ad3a13: mov rbx, rcx
    rbx = v12187;

    // 0x140ad3a16: xor rsi, rax
    rsi = t223;

    // 0x140ad3a19: imul rsi, rax
    rsi = t224;

    // 0x140ad3a1d: mov rcx, rsi
    rcx = v12202;

    // 0x140ad3a20: shr rcx, 0x3c
    rcx = t225;

    // 0x140ad3a24: mov rdx, rsi
    rdx = v12202;

    // 0x140ad3a27: shr rdx, 0x20
    rdx = t226;

    // 0x140ad3a2b: shr rdx, cl
    rdx = t227;

    // 0x140ad3a2e: xor rdx, rsi
    rdx = t228;

    // 0x140ad3a3b: mov r9, rbx
    r9 = v12193;

    // 0x140ad3a3e: xor r9, rdi
    r9 = t229;

    // 0x140ad3a41: imul r9, rdi
    r9 = t230;

    // 0x140ad3a45: mov rcx, r9
    rcx = v12249;

    // 0x140ad3a48: shr rcx, 0x3c
    rcx = t231;

    // 0x140ad3a4c: mov rsi, r9
    rsi = v12249;

    // 0x140ad3a4f: shr rsi, 0x20
    rsi = t232;

    // 0x140ad3a53: shr rsi, cl
    rsi = t233;

    // 0x140ad3a56: imul rdx, rax
    rdx = t234;

    // 0x140ad3a5a: xor rsi, r9
    rsi = t235;

    // 0x140ad3a5d: imul rsi, rdi
    rsi = t236;

    // 0x140ad3a61: xor rsi, rdx
    rsi = t237;

    // 0x140ad3a6e: mov rdi, rbx
    rdi = v12193;

    // 0x140ad3a71: mov r13, rbx
    r13 = v12193;

    // 0x140ad3a74: xor rdi, rax
    rdi = t238;

    // 0x140ad3a77: imul rdi, rax
    rdi = t239;

    // 0x140ad3a7b: mov rcx, rdi
    rcx = v12313;

    // 0x140ad3a7e: shr rcx, 0x3c
    rcx = t240;

    // 0x140ad3a82: mov r9, rdi
    r9 = v12313;

    // 0x140ad3a85: shr r9, 0x20
    r9 = t241;

    // 0x140ad3a89: shr r9, cl
    r9 = t242;

    // 0x140ad3a96: xor rcx, rsi
    rcx = t243;

    // 0x140ad3a99: xor r9, rdi
    r9 = t244;

    // 0x140ad3a9c: imul r9, rax
    r9 = t245;

    // 0x140ad3aa0: xor r9, rdx
    r9 = t246;

    // 0x140ad3aad: xor rsi, r9
    rsi = t247;

    // 0x140ad3ac4: sub rax, r15
    rax = v12391;

    // 0x140ad3ad7: imul rax, rdi
    rax = v12401;

    // 0x140ad3adb: or rsi, rcx
    rsi = t248;

    // 0x140ad3ade: mov rsi, qword ptr [r14]
    rsi = v8711;

    // 0x140ad3ae8: mov rsi, qword ptr [r14 + 8]
    rsi = v8724;

    // 0x140ad3af0: mov rdi, qword ptr [r14 + 0x30]
    rdi = v8737;

    // 0x140ad3af4: mov r12, qword ptr [r14 + 0x88]
    r12 = v2058;

    // 0x140ad3afb: mov r9, qword ptr [r14 + 0xe8]
    r9 = v8789;

    // 0x140ad3b13: mov r9, qword ptr [rbp - 0x30]
    r9 = v9920;

    // 0x140ad3b2c: mov r9, qword ptr [rbp - 0x28]
    r9 = v10744;

    // 0x140ad3b3b: sete bl
    rbx = t249;

    // 0x140ad3b48: mov r10, r13
    r10 = v12304;

    // 0x140ad3b4b: mov rsi, r13
    rsi = v12304;

    // 0x140ad3b55: xor r10, r9
    r10 = t250;

    // 0x140ad3b58: imul r10, r9
    r10 = t251;

    // 0x140ad3b5c: mov rcx, r10
    rcx = v12536;

    // 0x140ad3b5f: shr rcx, 0x3c
    rcx = t252;

    // 0x140ad3b63: mov r14, r10
    r14 = v12536;

    // 0x140ad3b66: shr r14, 0x20
    r14 = t253;

    // 0x140ad3b6a: shr r14, cl
    r14 = t254;

    // 0x140ad3b77: mov r13, qword ptr [rbp - 0x20]
    r13 = v10974;

    // 0x140ad3b7f: and bl, r8b
    rbx = t255;

    // 0x140ad3b82: xor r14, r10
    r14 = t256;

    // 0x140ad3b85: imul r14, r9
    r14 = t257;

    // 0x140ad3b89: xor r14, rdx
    r14 = t258;

    // 0x140ad3b9f: sete r8b
    r8 = t259;

    // 0x140ad3ba3: movzx ecx, bl
    rcx = t260;

    // 0x140ad3ba6: and r8d, ecx
    r8 = t261;

    // 0x140ad3ba9: mov rbx, r8
    rbx = v12624;

    // 0x140ad3bb6: xor rsi, r8
    rsi = t262;

    // 0x140ad3bb9: imul rsi, r8
    rsi = t263;

    // 0x140ad3bbd: mov rcx, rsi
    rcx = v12642;

    // 0x140ad3bc0: shr rcx, 0x3c
    rcx = t264;

    // 0x140ad3bc4: mov r10, rsi
    r10 = v12642;

    // 0x140ad3bc7: shr r10, 0x20
    r10 = t265;

    // 0x140ad3bcb: shr r10, cl
    r10 = t266;

    // 0x140ad3bce: xor r10, rsi
    r10 = t267;

    // 0x140ad3bd1: imul r10, r8
    r10 = t268;

    // 0x140ad3bd5: xor r10, rdx
    r10 = t269;

    // 0x140ad3bdc: add rax, r15
    rax = v12422;

    // 0x140ad3bdf: mov rcx, r10
    rcx = v12682;

    // 0x140ad3be2: sub rcx, rax
    rcx = t270;

    // 0x140ad3bef: add rdx, rcx
    rdx = t271;

    // 0x140ad3bf2: imul rdx, rbx
    rdx = t272;

    // 0x140ad3bf6: mov r15, rbx
    r15 = v12631;

    // 0x140ad3bf9: add rdx, rax
    rdx = t273;

    // 0x140ad3bfc: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10703;

    // 0x140ad3c02: mov r8, qword ptr [rbp - 0x18]
    r8 = v9806;

    // 0x140ad3c13: sub rax, rdx
    rax = t274;

    // 0x140ad3c1d: imul rax, rcx
    rax = v12757;

    // 0x140ad3c29: sete cl
    rcx = t275;

    // 0x140ad3c2c: and cl, r8b
    rcx = t276;

    // 0x140ad3c2f: movzx ecx, cl
    rcx = t277;

    // 0x140ad3c32: mov r11, qword ptr [rbp - 0x78]
    r11 = v10191;

    // 0x140ad3c36: and r11d, ecx
    r11 = t278;

    // 0x140ad3c43: mov r9, qword ptr [rbp - 0xd0]
    r9 = v9882;

    // 0x140ad3c4a: xor r9, r8
    r9 = t279;

    // 0x140ad3c4d: imul r9, r8
    r9 = t280;

    // 0x140ad3c51: mov rcx, r9
    rcx = v12824;

    // 0x140ad3c54: shr rcx, 0x3c
    rcx = t281;

    // 0x140ad3c58: mov r10, r9
    r10 = v12824;

    // 0x140ad3c5b: shr r10, 0x20
    r10 = t282;

    // 0x140ad3c5f: shr r10, cl
    r10 = t283;

    // 0x140ad3c62: xor r10, r9
    r10 = t284;

    // 0x140ad3c65: imul r10, r8
    r10 = t285;

    // 0x140ad3c69: xor r10, qword ptr [rbp - 0x70]
    r10 = t286;

    // 0x140ad3c71: mov rcx, r10
    rcx = v12864;

    // 0x140ad3c74: sub rcx, rdx
    rcx = t287;

    // 0x140ad3c77: sub rcx, rax
    rcx = t288;

    // 0x140ad3c84: add r8, rcx
    r8 = t289;

    // 0x140ad3c91: mov r10, qword ptr [rbp - 0x50]
    r10 = v10210;

    // 0x140ad3c95: xor r10, r9
    r10 = t290;

    // 0x140ad3c98: imul r10, r9
    r10 = t291;

    // 0x140ad3c9c: mov rcx, r10
    rcx = v12921;

    // 0x140ad3c9f: shr rcx, 0x3c
    rcx = t292;

    // 0x140ad3ca3: mov r14, r10
    r14 = v12921;

    // 0x140ad3ca6: shr r14, 0x20
    r14 = t293;

    // 0x140ad3caa: shr r14, cl
    r14 = t294;

    // 0x140ad3cad: xor r14, r10
    r14 = t295;

    // 0x140ad3cb0: imul r14, r9
    r14 = t296;

    // 0x140ad3cb4: xor r14, qword ptr [rbp - 0x60]
    r14 = t297;

    // 0x140ad3cbc: imul r8, r11
    r8 = t298;

    // 0x140ad3cc4: lea r13, [rax + r8]
    r13 = t299;

    // 0x140ad3cc8: add r13, rdx
    r13 = t300;

    // 0x140ad3ccb: mov rcx, r14
    rcx = v12961;

    // 0x140ad3cce: sub rcx, rdx
    rcx = t301;

    // 0x140ad3cd1: sub rcx, rax
    rcx = t302;

    // 0x140ad3cd4: sub rcx, r8
    rcx = t303;

    // 0x140ad3ce1: sub rax, r13
    rax = t304;

    // 0x140ad3cec: sub rcx, rax
    rcx = v13022;

    // 0x140ad3cf9: add rdx, rcx
    rdx = t305;

    // 0x140ad3cfc: add r13, qword ptr [rbp - 0xa0]
    r13 = t306;

    // 0x140ad3d03: add r13, rax
    r13 = v13062;

    // 0x140ad3d0e: add r13, rdx
    r13 = v13070;

    // 0x140ad3d11: mov rax, qword ptr [rbp - 0x68]
    rax = v10565;

    // 0x140ad3d18: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9776;

    // 0x140ad3d1f: mov r10, qword ptr [rbp - 8]
    r10 = v12446;

    // 0x140ad3d23: sub r10, r9
    r10 = t307;

    // 0x140ad3d29: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12165;

    // 0x140ad3d33: or edx, r15d
    rdx = t261;

    // 0x140ad3d36: imul rdx, r10
    rdx = t308;

    // 0x140ad3d3a: mov rsi, rbx
    rsi = v12742;

    // 0x140ad3d45: mov r14, qword ptr [rbp - 0xd8]
    r14 = v12480;

    // 0x140ad3d4c: mov r8, r14
    r8 = v13163;

    // 0x140ad3d52: sub r8, r9
    r8 = t309;

    // 0x140ad3d55: sub r8, rdx
    r8 = t310;

    // 0x140ad3d58: sub r10, rdx
    r10 = t311;

    // 0x140ad3d5b: lea rcx, [rdx + r9]
    rcx = t312;

    // 0x140ad3d5f: mov r9, qword ptr [rbp - 0x28]
    r9 = v12765;

    // 0x140ad3d63: imul r8, r9
    r8 = v13182;

    // 0x140ad3d67: add rcx, r8
    rcx = t313;

    // 0x140ad3d6a: sub r10, r8
    r10 = t314;

    // 0x140ad3d6d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10600;

    // 0x140ad3d74: or rdx, r11
    rdx = v12806;

    // 0x140ad3d77: imul r10, rdx
    r10 = t315;

    // 0x140ad3d7b: mov r8, rdx
    r8 = v13224;

    // 0x140ad3d82: add r10, rcx
    r10 = t316;

    // 0x140ad3d99: sub rdi, rcx
    rdi = t317;

    // 0x140ad3da6: add rdi, rdx
    rdi = t318;

    // 0x140ad3da9: or rax, r15
    rax = v12732;

    // 0x140ad3dac: imul rax, rdi
    rax = t319;

    // 0x140ad3db0: sub r12, rax
    r12 = t320;

    // 0x140ad3db3: sub r12, rcx
    r12 = t321;

    // 0x140ad3db6: add r12, rdx
    r12 = t322;

    // 0x140ad3db9: imul r12, r9
    r12 = v13328;

    // 0x140ad3dbd: sub rdi, r12
    rdi = t323;

    // 0x140ad3dc0: sub rdi, rax
    rdi = t324;

    // 0x140ad3dc3: add rax, rcx
    rax = t325;

    // 0x140ad3dc6: add rax, r12
    rax = t326;

    // 0x140ad3dd3: add rcx, rax
    rcx = t327;

    // 0x140ad3dd6: imul rdi, r8
    rdi = t328;

    // 0x140ad3dda: add rcx, rdi
    rcx = t329;

    // 0x140ad3dfd: add r12, rax
    r12 = v13411;

    // 0x140ad3e0b: mov r15, qword ptr [rbp - 0x98]
    r15 = v12304;

    // 0x140ad3e12: or eax, r15d
    rax = t330;

    // 0x140ad3e15: lea r10d, [r14 + r15]
    r10 = t331;

    // 0x140ad3e19: mov edx, r10d
    rdx = t331;

    // 0x140ad3e24: mov r9d, r15d
    r9 = t332;

    // 0x140ad3e27: and r9d, esi
    r9 = t333;

    // 0x140ad3e2a: and edx, esi
    rdx = t334;

    // 0x140ad3e2f: mov r8, r14
    r8 = v13163;

    // 0x140ad3e36: mov rcx, r15
    rcx = v13427;

    // 0x140ad3e39: mov rax, r15
    rax = v13427;

    // 0x140ad3e3c: shr rcx, 0x19
    rcx = t335;

    // 0x140ad3e40: mov ebx, ecx
    rbx = t336;

    // 0x140ad3e42: and ebx, esi
    rbx = t337;

    // 0x140ad3e44: lea r15d, [r8 + rcx]
    r15 = t338;

    // 0x140ad3e48: or ecx, r8d
    rcx = t339;

    // 0x140ad3e5a: seta r9b
    r9 = t340;

    // 0x140ad3e5e: add r15d, edi
    r15 = t338;

    // 0x140ad3e61: mov edx, r15d
    rdx = t338;

    // 0x140ad3e64: and edx, esi
    rdx = t341;

    // 0x140ad3e69: sub r15d, r9d
    r15 = t342;

    // 0x140ad3e6c: and esi, r15d
    rsi = t343;

    // 0x140ad3e6f: shl r15, 0x19
    r15 = t344;

    // 0x140ad3e73: or r10, r15
    r10 = v13597;

    // 0x140ad3e7a: mov r15, rax
    r15 = v13489;

    // 0x140ad3e7d: shr r15, 0x32
    r15 = t345;

    // 0x140ad3e84: or r11d, r15d
    r11 = t346;

    // 0x140ad3eaf: lea rsi, [rdx + r13 + 0x2d0db]
    rsi = t347;

    // 0x140ad3ebb: mov rdx, qword ptr [rbp - 0x48]
    rdx = v9640;

    // 0x140ad3ec2: mov rsi, qword ptr [rbp - 8]
    rsi = v13248;

    // 0x140ad3eca: mov rsi, qword ptr [rbp - 0x58]
    rsi = v13386;

    // 0x140ad3ed6: mov rsi, rdx
    rsi = v13722;

    // 0x140ad3ed9: seta al
    rax = t348;

    // 0x140ad3edc: add ecx, r9d
    rcx = t349;

    // 0x140ad3edf: neg ecx
    rcx = t350;

    // 0x140ad3ee9: sete dl
    rdx = t351;

    // 0x140ad3eec: and edx, r9d
    rdx = t352;

    // 0x140ad3eef: or edx, eax
    rdx = t353;

    // 0x140ad3ef1: add edx, r11d
    rdx = t354;

    // 0x140ad3ef4: add r14d, r15d
    r14 = t355;

    // 0x140ad3ef7: add r14d, ebx
    r14 = t355;

    // 0x140ad3efa: sub r14d, edx
    r14 = t356;

    // 0x140ad3f07: and rcx, r10
    rcx = t357;

    // 0x140ad3f0a: shl r14, 0x32
    r14 = t358;

    // 0x140ad3f0e: or rcx, r14
    rcx = t359;

    // 0x140ad3f11: mov rax, qword ptr [rbp - 0x80]
    rax = v10620;

    // 0x140ad3f15: or rax, qword ptr [rbp - 0xb8]
    rax = v10585;

    // 0x140ad3f1c: or rax, qword ptr [rbp - 0x88]
    rax = v10529;

    // 0x140ad3f23: mov r12, qword ptr [rbp - 0x78]
    r12 = v12806;

    // 0x140ad3f27: or rax, r12
    rax = v13900;

    // 0x140ad3f2e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v12463;

    // 0x140ad3f35: sub rdx, rcx
    rdx = t360;

    // 0x140ad3f38: imul rdx, rax
    rdx = t361;

    // 0x140ad3f3c: add rdx, rcx
    rdx = t362;

    // 0x140ad3f50: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11050;

    // 0x140ad3f5b: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11270;

    // 0x140ad3f62: mov rax, rdx
    rax = v13963;

    // 0x140ad3f65: mov r9, qword ptr [rbp - 0x10]
    r9 = v12165;

    // 0x140ad3f6d: add rdi, rax
    rdi = v13961;

    // 0x140ad3f70: mov r8, qword ptr [rbp - 0x110]
    r8 = v11719;

    // 0x140ad3f7a: mov r14, qword ptr [rbp - 0xf0]
    r14 = v12409;

    // 0x140ad3f85: add rax, r8
    rax = v13999;

    // 0x140ad3f88: sub rdx, rax
    rdx = v13963;

    // 0x140ad3f8e: add rdi, r8
    rdi = v13979;

    // 0x140ad3f91: sub rsi, r8
    rsi = v14019;

    // 0x140ad3f9e: mov r11, qword ptr [rbp - 0x40]
    r11 = v10703;

    // 0x140ad3fa5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v10210;

    // 0x140ad3fa9: sub rbx, r10
    rbx = t363;

    // 0x140ad3fb6: add rbx, rax
    rbx = t364;

    // 0x140ad3fbd: mov r8, r9
    r8 = v13973;

    // 0x140ad3fd5: add r10, r8
    r10 = v14047;

    // 0x140ad3fe8: mov rax, qword ptr [rbp - 0x70]
    rax = v12864;

    // 0x140ad3fec: sub rax, qword ptr [rbp - 0x30]
    rax = t365;

    // 0x140ad3ffa: add r8, rax
    r8 = t366;

    // 0x140ad3ffd: mov r11, r14
    r11 = v13997;

    // 0x140ad4000: imul rbx, r14
    rbx = v14129;

    // 0x140ad400e: imul r9, r14
    r9 = v14163;

    // 0x140ad401c: imul r11, rax
    r11 = v14169;

    // 0x140ad4020: mov r15, rdx
    r15 = v14011;

    // 0x140ad4023: mov r14, qword ptr [rbp - 0x20]
    r14 = v12732;

    // 0x140ad4027: imul r15, r14
    r15 = t367;

    // 0x140ad402b: imul r8, r12
    r8 = t368;

    // 0x140ad403c: imul rax, r14
    rax = t369;

    // 0x140ad4044: sub r11, rax
    r11 = t370;

    // 0x140ad4051: add r14, r11
    r14 = t371;

    // 0x140ad4054: mov r13, qword ptr [rbp - 0x28]
    r13 = v12765;

    // 0x140ad4058: imul r14, r13
    r14 = v14222;

    // 0x140ad405c: sub r11, r14
    r11 = t372;

    // 0x140ad4069: add rax, r11
    rax = t373;

    // 0x140ad406c: imul rax, r12
    rax = t374;

    // 0x140ad4070: or r12, r13
    r12 = t375;

    // 0x140ad4073: sub rsi, r15
    rsi = t376;

    // 0x140ad4076: imul rsi, r12
    rsi = t377;

    // 0x140ad407a: add rdi, r15
    rdi = t378;

    // 0x140ad407d: sub rdx, r15
    rdx = t379;

    // 0x140ad4080: add rdi, rsi
    rdi = t380;

    // 0x140ad4083: sub rdx, rsi
    rdx = t381;

    // 0x140ad4086: mov r15, qword ptr [rbp - 0xc0]
    r15 = v10600;

    // 0x140ad4091: add rdx, rdi
    rdx = v14293;

    // 0x140ad4094: mov r12, qword ptr [rbp - 0x48]
    r12 = v9640;

    // 0x140ad40aa: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10667;

    // 0x140ad40bf: add rsi, rdx
    rsi = v14344;

    // 0x140ad40c2: imul rsi, qword ptr [rbp - 0x118]
    rsi = t382;

    // 0x140ad40dc: imul rdx, qword ptr [rbp - 0xb0]
    rdx = t383;

    // 0x140ad40e8: add rdx, qword ptr [rbp - 0xd0]
    rdx = v9882;

    // 0x140ad40f7: mov rdx, qword ptr [rbp - 0x120]
    rdx = v10765;

    // 0x140ad4106: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12304;

    // 0x140ad410d: sub rdx, rcx
    rdx = t384;

    // 0x140ad4110: imul rdx, qword ptr [rbp - 0x80]
    rdx = t385;

    // 0x140ad4115: add rdx, rcx
    rdx = t386;

    // 0x140ad4120: mov rcx, qword ptr [rbp - 0x10]
    rcx = v14087;

    // 0x140ad4124: add rcx, rbx
    rcx = v14159;

    // 0x140ad4127: mov rdx, qword ptr [rbp - 0x50]
    rdx = v14066;

    // 0x140ad412b: sub rdx, rcx
    rdx = t387;

    // 0x140ad412e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12732;

    // 0x140ad4132: imul rcx, rdx
    rcx = t388;

    // 0x140ad4136: mov rsi, qword ptr [rbp - 0x100]
    rsi = v12497;

    // 0x140ad4143: sub rsi, rcx
    rsi = t389;

    // 0x140ad4150: add rsi, rdi
    rsi = t390;

    // 0x140ad4153: imul rsi, r13
    rsi = v14498;

    // 0x140ad4157: sub rdx, rcx
    rdx = t391;

    // 0x140ad415a: sub rdx, rsi
    rdx = t392;

    // 0x140ad415d: imul rdx, qword ptr [rbp - 0x68]
    rdx = t393;

    // 0x140ad4165: add rbx, rcx
    rbx = t394;

    // 0x140ad4168: add rbx, rsi
    rbx = t395;

    // 0x140ad4175: add rcx, rbx
    rcx = t396;

    // 0x140ad4178: add rcx, rdx
    rcx = t397;

    // 0x140ad4191: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12682;

    // 0x140ad4195: sub rcx, rdi
    rcx = t398;

    // 0x140ad4198: mov r10, qword ptr [rbp - 0xa0]
    r10 = v12433;

    // 0x140ad419f: sub rcx, r8
    rcx = t399;

    // 0x140ad41a2: sub rcx, r10
    rcx = t400;

    // 0x140ad41af: add rdx, rcx
    rdx = t401;

    // 0x140ad41b2: add rdi, r10
    rdi = t402;

    // 0x140ad41b5: add rdi, r8
    rdi = t403;

    // 0x140ad41c2: add rcx, rdi
    rcx = t404;

    // 0x140ad41c9: add rcx, rdx
    rcx = v14648;

    // 0x140ad41de: add rcx, qword ptr [rbp - 0x18]
    rcx = t405;

    // 0x140ad41ea: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9677;

    // 0x140ad4201: add rdx, rcx
    rdx = v14705;

    // 0x140ad420c: sub r11, rax
    r11 = t406;

    // 0x140ad4219: add rcx, r11
    rcx = t407;

    // 0x140ad4223: add r9, qword ptr [rbp - 8]
    r9 = t408;

    // 0x140ad4227: add r9, r14
    r9 = t409;

    // 0x140ad422a: add r9, rax
    r9 = t410;

    // 0x140ad422d: add r9, rcx
    r9 = v14778;

    // 0x140ad423a: add rax, r9
    rax = t411;

    // 0x140ad423d: add rax, qword ptr [rbp - 0x60]
    rax = t412;

    // 0x140ad4248: pop rbp
    rbp = v9650;

    // 0x14039c91d: mov rsp, r12
    rsp = v14323;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13735;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13748;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13421;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8763;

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
    r9 = v13934;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14315;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14354;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v14379;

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
    rbx = v14398;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14425;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14564;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14844;

    // 0x14014ff7b: mov rax, rcx
    rax = v14838;

    // 0x14014ff88: mov r10, rsi
    r10 = v14972;

    // 0x14014ff8b: imul r10, r8
    r10 = t413;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14980;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t414;

    // 0x14014ff96: mov rcx, r10
    rcx = v14980;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t415;

    // 0x14014ff9d: shr rbx, cl
    rbx = t416;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14894;

    // 0x14014ffa3: xor rbx, r10
    rbx = t417;

    // 0x14014ffa6: imul rbx, r8
    rbx = t418;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t419;

    // 0x14014ffad: shl rax, 0x30
    rax = t420;

    // 0x14014ffb1: or rax, r9
    rax = t421;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t422;

    // 0x14014ffc9: neg rcx
    rcx = t423;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t424;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t425;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t426;

    // 0x14014fff8: imul rdx, rbx
    rdx = t427;

    // 0x140150003: sub r9, rdx
    r9 = t428;

    // 0x140150006: mov rdx, rax
    rdx = v15036;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t429;
    *(uint8_t*)0x7fff001fee4e = t430;
    *(uint8_t*)0x7fff001fee4d = t431;
    *(uint8_t*)0x7fff001fee4c = t432;
    *(uint8_t*)0x7fff001fee4b = t433;
    *(uint8_t*)0x7fff001fee4a = t434;
    *(uint8_t*)0x7fff001fee49 = t435;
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
    *(uint8_t*)0x7fff001fee77 = t436;
    *(uint8_t*)0x7fff001fee76 = t437;
    *(uint8_t*)0x7fff001fee75 = t438;
    *(uint8_t*)0x7fff001fee74 = t439;
    *(uint8_t*)0x7fff001fee73 = t440;
    *(uint8_t*)0x7fff001fee72 = t441;
    *(uint8_t*)0x7fff001fee71 = t442;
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
    *(uint8_t*)0x7fff001fee97 = t443;
    *(uint8_t*)0x7fff001fee96 = t444;
    *(uint8_t*)0x7fff001fee95 = t445;
    *(uint8_t*)0x7fff001fee94 = t446;
    *(uint8_t*)0x7fff001fee93 = t447;
    *(uint8_t*)0x7fff001fee92 = t448;
    *(uint8_t*)0x7fff001fee91 = t449;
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
    *(uint8_t*)0x7fff001feecf = t450;
    *(uint8_t*)0x7fff001feece = t451;
    *(uint8_t*)0x7fff001feecd = t452;
    *(uint8_t*)0x7fff001feecc = t453;
    *(uint8_t*)0x7fff001feecb = t454;
    *(uint8_t*)0x7fff001feeca = t455;
    *(uint8_t*)0x7fff001feec9 = t456;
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
    *(uint8_t*)0x7fff001fee27 = t457;
    *(uint8_t*)0x7fff001fee26 = t458;
    *(uint8_t*)0x7fff001fee25 = t459;
    *(uint8_t*)0x7fff001fee24 = t460;
    *(uint8_t*)0x7fff001fee23 = t461;
    *(uint8_t*)0x7fff001fee22 = t462;
    *(uint8_t*)0x7fff001fee21 = t463;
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
    *(uint8_t*)0x7fff001fef2f = t464;
    *(uint8_t*)0x7fff001fef2e = t465;
    *(uint8_t*)0x7fff001fef2d = t466;
    *(uint8_t*)0x7fff001fef2c = t467;
    *(uint8_t*)0x7fff001fef2b = t468;
    *(uint8_t*)0x7fff001fef2a = t469;
    *(uint8_t*)0x7fff001fef29 = t470;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t471;
    *(uint8_t*)0x7fff001fef3e = t472;
    *(uint8_t*)0x7fff001fef3d = t473;
    *(uint8_t*)0x7fff001fef3c = t474;
    *(uint8_t*)0x7fff001fef3b = t475;
    *(uint8_t*)0x7fff001fef3a = t476;
    *(uint8_t*)0x7fff001fef39 = t477;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t478;
    *(uint8_t*)0x7fff001fef46 = t479;
    *(uint8_t*)0x7fff001fef45 = t480;
    *(uint8_t*)0x7fff001fef44 = t481;
    *(uint8_t*)0x7fff001fef43 = t482;
    *(uint8_t*)0x7fff001fef42 = t483;
    *(uint8_t*)0x7fff001fef41 = t484;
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
    *(uint8_t*)0x7fff001fef67 = t485;
    *(uint8_t*)0x7fff001fef66 = t486;
    *(uint8_t*)0x7fff001fef65 = t487;
    *(uint8_t*)0x7fff001fef64 = t488;
    *(uint8_t*)0x7fff001fef63 = t489;
    *(uint8_t*)0x7fff001fef62 = t490;
    *(uint8_t*)0x7fff001fef61 = t491;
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
    *(uint8_t*)0x7fff001fef97 = t492;
    *(uint8_t*)0x7fff001fef96 = t493;
    *(uint8_t*)0x7fff001fef95 = t494;
    *(uint8_t*)0x7fff001fef94 = t495;
    *(uint8_t*)0x7fff001fef93 = t496;
    *(uint8_t*)0x7fff001fef92 = t497;
    *(uint8_t*)0x7fff001fef91 = t498;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t499;
    *(uint8_t*)0x7fff001fef9e = t500;
    *(uint8_t*)0x7fff001fef9d = t501;
    *(uint8_t*)0x7fff001fef9c = t502;
    *(uint8_t*)0x7fff001fef9b = t503;
    *(uint8_t*)0x7fff001fef9a = t504;
    *(uint8_t*)0x7fff001fef99 = t505;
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
    *(uint8_t*)0x7fff001fefb7 = t506;
    *(uint8_t*)0x7fff001fefb6 = t507;
    *(uint8_t*)0x7fff001fefb5 = t508;
    *(uint8_t*)0x7fff001fefb4 = t509;
    *(uint8_t*)0x7fff001fefb3 = t510;
    *(uint8_t*)0x7fff001fefb2 = t511;
    *(uint8_t*)0x7fff001fefb1 = t512;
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

    // 0x1403ea0db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14214128e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14214129c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1421412b1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14287ee38: push rbp
    *(uint8_t*)0x7fff001fee37 = t485;
    *(uint8_t*)0x7fff001fee36 = t486;
    *(uint8_t*)0x7fff001fee35 = t487;
    *(uint8_t*)0x7fff001fee34 = t488;
    *(uint8_t*)0x7fff001fee33 = t489;
    *(uint8_t*)0x7fff001fee32 = t490;
    *(uint8_t*)0x7fff001fee31 = t491;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14287ee5b: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2809;

    // 0x14287ee6b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x69344987c48b58f7;

    // 0x14287ee71: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v2839;

    // 0x14287ee84: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x69344987c48b58f8;

    // 0x14287eea7: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2886;

    // 0x14287eeab: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x14287ef56: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v3021;

    // 0x14287efab: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287efc5: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3229;

    // 0x14287efe3: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3218;

    // 0x14287f0ca: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2871;

    // 0x14287f113: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe00f0b5c77f9c253;

    // 0x14287f124: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3656;

    // 0x14287f132: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3673;

    // 0x14287f141: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t513;
    *(uint8_t*)0x7fff001fed36 = t514;
    *(uint8_t*)0x7fff001fed35 = t515;
    *(uint8_t*)0x7fff001fed34 = t516;
    *(uint8_t*)0x7fff001fed33 = t517;
    *(uint8_t*)0x7fff001fed32 = t518;
    *(uint8_t*)0x7fff001fed31 = t519;
    *(uint64_t*)0x7fff001fed30 = v3692;

    // 0x14287f156: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t520;
    *(uint8_t*)0x7fff001fed66 = t521;
    *(uint8_t*)0x7fff001fed65 = t522;
    *(uint8_t*)0x7fff001fed64 = t523;
    *(uint8_t*)0x7fff001fed63 = t524;
    *(uint8_t*)0x7fff001fed62 = t525;
    *(uint8_t*)0x7fff001fed61 = t526;
    *(uint64_t*)0x7fff001fed60 = v3707;

    // 0x14287f168: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t527;
    *(uint8_t*)0x7fff001fedee = t528;
    *(uint8_t*)0x7fff001feded = t529;
    *(uint8_t*)0x7fff001fedec = t530;
    *(uint8_t*)0x7fff001fedeb = t531;
    *(uint8_t*)0x7fff001fedea = t532;
    *(uint8_t*)0x7fff001fede9 = t533;
    *(uint64_t*)0x7fff001fede8 = v3724;

    // 0x14287f171: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t534;
    *(uint8_t*)0x7fff001fedb6 = t535;
    *(uint8_t*)0x7fff001fedb5 = t536;
    *(uint8_t*)0x7fff001fedb4 = t537;
    *(uint8_t*)0x7fff001fedb3 = t538;
    *(uint8_t*)0x7fff001fedb2 = t539;
    *(uint8_t*)0x7fff001fedb1 = t540;
    *(uint64_t*)0x7fff001fedb0 = v3743;

    // 0x14287f17a: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t541;
    *(uint8_t*)0x7fff001fed86 = t542;
    *(uint8_t*)0x7fff001fed85 = t543;
    *(uint8_t*)0x7fff001fed84 = t544;
    *(uint8_t*)0x7fff001fed83 = t545;
    *(uint8_t*)0x7fff001fed82 = t546;
    *(uint8_t*)0x7fff001fed81 = t547;
    *(uint64_t*)0x7fff001fed80 = v3756;

    // 0x14287f186: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3769;

    // 0x14287f192: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t548;
    *(uint8_t*)0x7fff001fee16 = t549;
    *(uint8_t*)0x7fff001fee15 = t550;
    *(uint8_t*)0x7fff001fee14 = t551;
    *(uint8_t*)0x7fff001fee13 = t552;
    *(uint8_t*)0x7fff001fee12 = t553;
    *(uint8_t*)0x7fff001fee11 = t554;
    *(uint64_t*)0x7fff001fee10 = v3782;

    // 0x14287f19e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t555;
    *(uint8_t*)0x7fff001fedae = t556;
    *(uint8_t*)0x7fff001fedad = t557;
    *(uint8_t*)0x7fff001fedac = t558;
    *(uint8_t*)0x7fff001fedab = t559;
    *(uint8_t*)0x7fff001fedaa = t560;
    *(uint8_t*)0x7fff001feda9 = t561;
    *(uint64_t*)0x7fff001feda8 = v3795;

    // 0x14287f1ad: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v3808;

    // 0x14287f1bc: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t562;
    *(uint8_t*)0x7fff001fed6e = t563;
    *(uint8_t*)0x7fff001fed6d = t564;
    *(uint8_t*)0x7fff001fed6c = t565;
    *(uint8_t*)0x7fff001fed6b = t566;
    *(uint8_t*)0x7fff001fed6a = t567;
    *(uint8_t*)0x7fff001fed69 = t568;
    *(uint64_t*)0x7fff001fed68 = v3821;

    // 0x14287f1cb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t569;
    *(uint8_t*)0x7fff001fed8e = t570;
    *(uint8_t*)0x7fff001fed8d = t571;
    *(uint8_t*)0x7fff001fed8c = t572;
    *(uint8_t*)0x7fff001fed8b = t573;
    *(uint8_t*)0x7fff001fed8a = t574;
    *(uint8_t*)0x7fff001fed89 = t575;
    *(uint64_t*)0x7fff001fed88 = v3834;

    // 0x14287f1da: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t576;
    *(uint8_t*)0x7fff001fecb6 = t577;
    *(uint8_t*)0x7fff001fecb5 = t578;
    *(uint8_t*)0x7fff001fecb4 = t579;
    *(uint8_t*)0x7fff001fecb3 = t580;
    *(uint8_t*)0x7fff001fecb2 = t581;
    *(uint8_t*)0x7fff001fecb1 = t582;
    *(uint64_t*)0x7fff001fecb0 = v3847;

    // 0x14287f1e9: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t583;
    *(uint8_t*)0x7fff001fecd6 = t584;
    *(uint8_t*)0x7fff001fecd5 = t585;
    *(uint8_t*)0x7fff001fecd4 = t586;
    *(uint8_t*)0x7fff001fecd3 = t587;
    *(uint8_t*)0x7fff001fecd2 = t588;
    *(uint8_t*)0x7fff001fecd1 = t589;
    *(uint64_t*)0x7fff001fecd0 = v3860;

    // 0x14287f1f8: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t590;
    *(uint8_t*)0x7fff001fed46 = t591;
    *(uint8_t*)0x7fff001fed45 = t592;
    *(uint8_t*)0x7fff001fed44 = t593;
    *(uint8_t*)0x7fff001fed43 = t594;
    *(uint8_t*)0x7fff001fed42 = t595;
    *(uint8_t*)0x7fff001fed41 = t596;
    *(uint64_t*)0x7fff001fed40 = v3873;

    // 0x14287f204: mov dword ptr [rbp - 0xdc], eax
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x14287f21c: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v2807;

    // 0x14287f229: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287f242: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287f290: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v4077;

    // 0x14287f31e: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4122;

    // 0x14287f34a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4293;

    // 0x14287f368: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4333;

    // 0x14287f37b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4364;

    // 0x14287f3cc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4467;

    // 0x14287f3ff: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4527;

    // 0x14287f450: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v2673;

    // 0x14287f4d8: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4786;

    // 0x14287f4e9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4808;

    // 0x14287f517: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v4118;

    // 0x14287f51e: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x1000;

    // 0x14287f529: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287f53b: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287f562: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v5055;

    // 0x14287f570: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5080;

    // 0x14287f644: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xcb;
    *(uint8_t*)0x7fff001fecfe = 0x4e;
    *(uint8_t*)0x7fff001fecfd = 0x21;
    *(uint8_t*)0x7fff001fecfc = 0x95;
    *(uint8_t*)0x7fff001fecfb = 0x11;
    *(uint8_t*)0x7fff001fecfa = 0x8e;
    *(uint8_t*)0x7fff001fecf9 = 0x2b;
    *(uint64_t*)0x7fff001fecf8 = v5303;

    // 0x14287f653: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v5324;

    // 0x14287f65e: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5339;

    // 0x14287f669: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5354;

    // 0x14287f67c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xf7cbf964c61c7ce8;

    // 0x14287f742: mov qword ptr [rbp - 0x118], rbx
    *(uint64_t*)0x7fff001fed18 = v5596;

    // 0x14287f756: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5618;

    // 0x14287f7bb: cmp r12, rax
    *(bytes<0>*)<sym> = t597;

    // 0x14287f7ef: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5798;

    // 0x14287f883: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5984;

    // 0x14287f96c: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6249;

    // 0x14287f97b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6268;

    // 0x14287f9d7: or edi, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t598;

    // 0x14287f9eb: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v6430;

    // 0x14287fa50: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6563;

    // 0x14287fa81: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v6317;

    // 0x14287fa8f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6635;

    // 0x14287faaa: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t599;
    *(uint8_t*)0x7fff001fedb6 = t600;
    *(uint8_t*)0x7fff001fedb5 = t601;
    *(uint8_t*)0x7fff001fedb4 = t602;
    *(uint8_t*)0x7fff001fedb3 = t603;
    *(uint8_t*)0x7fff001fedb2 = t604;
    *(uint8_t*)0x7fff001fedb1 = t605;
    *(uint64_t*)0x7fff001fedb0 = v6692;

    // 0x14287fac2: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6723;

    // 0x14287fad0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t606;
    *(uint8_t*)0x7fff001fed86 = t607;
    *(uint8_t*)0x7fff001fed85 = t608;
    *(uint8_t*)0x7fff001fed84 = t609;
    *(uint8_t*)0x7fff001fed83 = t610;
    *(uint8_t*)0x7fff001fed82 = t611;
    *(uint8_t*)0x7fff001fed81 = t612;
    *(uint64_t*)0x7fff001fed80 = v6747;

    // 0x14287fae2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6768;

    // 0x14287fb48: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6890;

    // 0x14287fb6b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v6922;

    // 0x14287fbef: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v7090;

    // 0x14287fc3b: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v6741;

    // 0x14287fc62: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7223;

    // 0x14287fc70: or edx, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x14287fc73: lea ecx, [r15 + r12]
    *(bytes<0>*)<sym> = t613;

    // 0x14287fc7f: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t614;
    *(uint8_t*)0x7fff001fed76 = t615;
    *(uint8_t*)0x7fff001fed75 = t616;
    *(uint8_t*)0x7fff001fed74 = t617;
    *(uint8_t*)0x7fff001fed73 = t618;
    *(uint8_t*)0x7fff001fed72 = t619;
    *(uint8_t*)0x7fff001fed71 = t620;
    *(uint64_t*)0x7fff001fed70 = v7267;

    // 0x14287fc89: mov esi, r12d
    *(bytes<0>*)<sym> = t613;

    // 0x14287fc91: and esi, edx
    *(bytes<0>*)<sym> = t621;

    // 0x14287fc93: and r9d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x14287fcab: mov ebx, edi
    *(bytes<0>*)<sym> = t623;

    // 0x14287fcad: and ebx, eax
    *(bytes<0>*)<sym> = t624;

    // 0x14287fcaf: lea r11d, [r8 + rdi]
    *(bytes<0>*)<sym> = t623;

    // 0x14287fcb3: or edi, r8d
    *(bytes<0>*)<sym> = t623;

    // 0x14287fcb8: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287fcc0: cmp ecx, r9d
    *(bytes<0>*)<sym> = t625;

    // 0x14287fcd0: sub r11d, esi
    *(bytes<0>*)<sym> = t626;

    // 0x14287fcdd: and r10d, eax
    *(bytes<0>*)<sym> = t627;

    // 0x14287fce0: and r14d, eax
    *(bytes<0>*)<sym> = t628;

    // 0x14287fcf1: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287fcfa: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287fd0a: cmp r14d, r10d
    *(bytes<0>*)<sym> = t629;

    // 0x14287fd1f: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v7527;

    // 0x14287fd37: mov qword ptr [r11 + r8], r10
    *(uint64_t*)0x7fff001fed58 = v7542;

    // 0x14287fd3b: add edi, esi
    *(bytes<0>*)<sym> = t630;

    // 0x14287fd3d: neg edi
    *(bytes<0>*)<sym> = t631;

    // 0x14287fd3f: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = t632;

    // 0x14287fd5b: movzx eax, r15b
    *(bytes<0>*)<sym> = t633;
    *(bytes<0>*)<sym> = t634;

    // 0x14287fd85: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t635;
    *(uint8_t*)0x7fff001fed6e = t636;
    *(uint8_t*)0x7fff001fed6d = t637;
    *(uint8_t*)0x7fff001fed6c = t638;
    *(uint8_t*)0x7fff001fed6b = t639;
    *(uint8_t*)0x7fff001fed6a = t640;
    *(uint8_t*)0x7fff001fed69 = t641;
    *(uint64_t*)0x7fff001fed68 = v7671;

    // 0x14287ff02: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t642;
    *(uint8_t*)0x7fff001fee16 = t643;
    *(uint8_t*)0x7fff001fee15 = t644;
    *(uint8_t*)0x7fff001fee14 = t645;
    *(uint8_t*)0x7fff001fee13 = t646;
    *(uint8_t*)0x7fff001fee12 = t647;
    *(uint8_t*)0x7fff001fee11 = t648;
    *(uint64_t*)0x7fff001fee10 = v8086;

    // 0x14287ff0e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8103;

    // 0x14287ff4b: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287ff52: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xe0001000;

    // 0x14287ff73: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287ff88: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14287ff9a: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x14287ffba: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t649;
    *(uint8_t*)0x7fff001fed66 = t650;
    *(uint8_t*)0x7fff001fed65 = t651;
    *(uint8_t*)0x7fff001fed64 = t652;
    *(uint8_t*)0x7fff001fed63 = t653;
    *(uint8_t*)0x7fff001fed62 = t654;
    *(uint8_t*)0x7fff001fed61 = t655;
    *(uint64_t*)0x7fff001fed60 = v8120;

    // 0x14287fffb: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8443;

    // 0x14287ffff: add qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t642;
    *(uint8_t*)0x7fff001fee16 = t643;
    *(uint8_t*)0x7fff001fee15 = t644;
    *(uint8_t*)0x7fff001fee14 = t645;
    *(uint8_t*)0x7fff001fee13 = t646;
    *(uint8_t*)0x7fff001fee12 = t647;
    *(uint8_t*)0x7fff001fee11 = t648;
    *(uint64_t*)0x7fff001fee10 = v8086;

    // 0x142880006: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t656;
    *(uint8_t*)0x7fff001fed8e = t657;
    *(uint8_t*)0x7fff001fed8d = t658;
    *(uint8_t*)0x7fff001fed8c = t659;
    *(uint8_t*)0x7fff001fed8b = t660;
    *(uint8_t*)0x7fff001fed8a = t661;
    *(uint8_t*)0x7fff001fed89 = t662;
    *(uint64_t*)0x7fff001fed88 = v8479;

    // 0x142880037: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14288003f: cmp eax, ebx
    *(bytes<0>*)<sym> = 0xe0001000;

    // 0x142880067: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142880079: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14288008a: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x142880098: mov qword ptr [r14], r11
    *(uint64_t*)0x7fff001fee40 = v8711;

    // 0x14288009f: mov qword ptr [r14 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t663;
    *(uint8_t*)0x7fff001fee4e = t664;
    *(uint8_t*)0x7fff001fee4d = t665;
    *(uint8_t*)0x7fff001fee4c = t666;
    *(uint8_t*)0x7fff001fee4b = t667;
    *(uint8_t*)0x7fff001fee4a = t668;
    *(uint8_t*)0x7fff001fee49 = t669;
    *(uint64_t*)0x7fff001fee48 = v8724;

    // 0x1428800aa: mov qword ptr [r14 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t670;
    *(uint8_t*)0x7fff001fee76 = t671;
    *(uint8_t*)0x7fff001fee75 = t672;
    *(uint8_t*)0x7fff001fee74 = t673;
    *(uint8_t*)0x7fff001fee73 = t674;
    *(uint8_t*)0x7fff001fee72 = t675;
    *(uint8_t*)0x7fff001fee71 = t676;
    *(uint64_t*)0x7fff001fee70 = v8737;

    // 0x1428800b5: mov qword ptr [r14 + 0x48], r11
    *(uint64_t*)0x7fff001fee88 = v8750;

    // 0x1428800c0: mov qword ptr [r14 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t677;
    *(uint8_t*)0x7fff001fee96 = t678;
    *(uint8_t*)0x7fff001fee95 = t679;
    *(uint8_t*)0x7fff001fee94 = t680;
    *(uint8_t*)0x7fff001fee93 = t681;
    *(uint8_t*)0x7fff001fee92 = t682;
    *(uint8_t*)0x7fff001fee91 = t683;
    *(uint64_t*)0x7fff001fee90 = v8763;

    // 0x1428800c8: mov qword ptr [r14 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8776;

    // 0x1428800d6: mov qword ptr [r14 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t684;
    *(uint8_t*)0x7fff001fef2e = t685;
    *(uint8_t*)0x7fff001fef2d = t686;
    *(uint8_t*)0x7fff001fef2c = t687;
    *(uint8_t*)0x7fff001fef2b = t688;
    *(uint8_t*)0x7fff001fef2a = t689;
    *(uint8_t*)0x7fff001fef29 = t690;
    *(uint64_t*)0x7fff001fef28 = v8789;

    // 0x1428800dd: mov qword ptr [r14 + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v7850;

    // 0x1428800e4: mov qword ptr [r14 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t691;
    *(uint8_t*)0x7fff001fef3e = t692;
    *(uint8_t*)0x7fff001fef3d = t693;
    *(uint8_t*)0x7fff001fef3c = t694;
    *(uint8_t*)0x7fff001fef3b = t695;
    *(uint8_t*)0x7fff001fef3a = t696;
    *(uint8_t*)0x7fff001fef39 = t697;
    *(uint64_t*)0x7fff001fef38 = v8074;

    // 0x1428800f2: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x142880191: mov qword ptr [r14 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t698;
    *(uint8_t*)0x7fff001fef46 = t699;
    *(uint8_t*)0x7fff001fef45 = t700;
    *(uint8_t*)0x7fff001fef44 = t701;
    *(uint8_t*)0x7fff001fef43 = t702;
    *(uint8_t*)0x7fff001fef42 = t703;
    *(uint8_t*)0x7fff001fef41 = t704;
    *(uint64_t*)0x7fff001fef40 = v9039;

    // 0x1428802c9: mov qword ptr [r14 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t705;
    *(uint8_t*)0x7fff001fef96 = t706;
    *(uint8_t*)0x7fff001fef95 = t707;
    *(uint8_t*)0x7fff001fef94 = t708;
    *(uint8_t*)0x7fff001fef93 = t709;
    *(uint8_t*)0x7fff001fef92 = t710;
    *(uint8_t*)0x7fff001fef91 = t711;
    *(uint64_t*)0x7fff001fef90 = v9367;

    // 0x1428802e9: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t712;
    *(uint8_t*)0x7fff001fefb6 = t713;
    *(uint8_t*)0x7fff001fefb5 = t714;
    *(uint8_t*)0x7fff001fefb4 = t715;
    *(uint8_t*)0x7fff001fefb3 = t716;
    *(uint8_t*)0x7fff001fefb2 = t717;
    *(uint8_t*)0x7fff001fefb1 = t718;
    *(uint64_t*)0x7fff001fefb0 = v9402;

    // 0x142880347: mov qword ptr [r14 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9503;

    // 0x140ad321d: push rbp
    *(uint8_t*)0x7fff001fee37 = t719;
    *(uint8_t*)0x7fff001fee36 = t720;
    *(uint8_t*)0x7fff001fee35 = t721;
    *(uint8_t*)0x7fff001fee34 = t722;
    *(uint8_t*)0x7fff001fee33 = t723;
    *(uint8_t*)0x7fff001fee32 = t724;
    *(uint8_t*)0x7fff001fee31 = t725;
    *(uint64_t*)0x7fff001fee30 = v9650;

    // 0x140ad324f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9692;

    // 0x140ad3253: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v9677;

    // 0x140ad327c: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc98a928e6bee102a;

    // 0x140ad3285: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9761;

    // 0x140ad3291: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t726;
    *(uint8_t*)0x7fff001fed86 = t727;
    *(uint8_t*)0x7fff001fed85 = t728;
    *(uint8_t*)0x7fff001fed84 = t729;
    *(uint8_t*)0x7fff001fed83 = t730;
    *(uint8_t*)0x7fff001fed82 = t731;
    *(uint8_t*)0x7fff001fed81 = t732;
    *(uint64_t*)0x7fff001fed80 = v9776;

    // 0x140ad32a4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1c92f17f5204944a;

    // 0x140ad32aa: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9806;

    // 0x140ad32bb: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x1c92f17f52049449;

    // 0x140ad32c8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v9840;

    // 0x140ad330f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9920;

    // 0x140ad3366: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t733;
    *(uint8_t*)0x7fff001fed66 = t734;
    *(uint8_t*)0x7fff001fed65 = t735;
    *(uint8_t*)0x7fff001fed64 = t736;
    *(uint8_t*)0x7fff001fed63 = t737;
    *(uint8_t*)0x7fff001fed62 = t738;
    *(uint8_t*)0x7fff001fed61 = t739;
    *(uint64_t*)0x7fff001fed60 = v9882;

    // 0x140ad338f: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t740;
    *(uint8_t*)0x7fff001fedc6 = t741;
    *(uint8_t*)0x7fff001fedc5 = t742;
    *(uint8_t*)0x7fff001fedc4 = t743;
    *(uint8_t*)0x7fff001fedc3 = t744;
    *(uint8_t*)0x7fff001fedc2 = t745;
    *(uint8_t*)0x7fff001fedc1 = t746;
    *(uint64_t*)0x7fff001fedc0 = v9950;

    // 0x140ad33e6: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v10191;

    // 0x140ad3427: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v9640;

    // 0x140ad3461: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t747;
    *(uint8_t*)0x7fff001fede6 = t748;
    *(uint8_t*)0x7fff001fede5 = t749;
    *(uint8_t*)0x7fff001fede4 = t750;
    *(uint8_t*)0x7fff001fede3 = t751;
    *(uint8_t*)0x7fff001fede2 = t752;
    *(uint8_t*)0x7fff001fede1 = t753;
    *(uint64_t*)0x7fff001fede0 = v10210;

    // 0x140ad3494: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t754;
    *(uint8_t*)0x7fff001fedd6 = t755;
    *(uint8_t*)0x7fff001fedd5 = t756;
    *(uint8_t*)0x7fff001fedd4 = t757;
    *(uint8_t*)0x7fff001fedd3 = t758;
    *(uint8_t*)0x7fff001fedd2 = t759;
    *(uint8_t*)0x7fff001fedd1 = t760;
    *(uint64_t*)0x7fff001fedd0 = v10317;

    // 0x140ad34f5: cmp r13, rcx
    *(bytes<0>*)<sym> = t761;

    // 0x140ad3509: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v10529;

    // 0x140ad3513: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t762;
    *(uint8_t*)0x7fff001fed2e = t763;
    *(uint8_t*)0x7fff001fed2d = t764;
    *(uint8_t*)0x7fff001fed2c = t765;
    *(uint8_t*)0x7fff001fed2b = t766;
    *(uint8_t*)0x7fff001fed2a = t767;
    *(uint8_t*)0x7fff001fed29 = t768;
    *(uint64_t*)0x7fff001fed28 = v10547;

    // 0x140ad351d: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v10565;

    // 0x140ad3528: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10585;

    // 0x140ad3538: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10600;

    // 0x140ad3542: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v10620;

    // 0x140ad354f: movzx ecx, r8b
    *(bytes<0>*)<sym> = t769;
    *(bytes<0>*)<sym> = t770;

    // 0x140ad355c: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10667;

    // 0x140ad35b1: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v10744;

    // 0x140ad35c1: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t771;
    *(uint8_t*)0x7fff001fed16 = t772;
    *(uint8_t*)0x7fff001fed15 = t773;
    *(uint8_t*)0x7fff001fed14 = t774;
    *(uint8_t*)0x7fff001fed13 = t775;
    *(uint8_t*)0x7fff001fed12 = t776;
    *(uint8_t*)0x7fff001fed11 = t777;
    *(uint64_t*)0x7fff001fed10 = v10765;

    // 0x140ad35df: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x6739d6bd1d2a8d69;

    // 0x140ad35f2: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x6739d6bd1d2a8d6a;

    // 0x140ad35f8: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10820;

    // 0x140ad360c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xa6;
    *(uint8_t*)0x7fff001fedf6 = 0xe5;
    *(uint8_t*)0x7fff001fedf5 = 0x94;
    *(uint8_t*)0x7fff001fedf4 = 0x59;
    *(uint8_t*)0x7fff001fedf3 = 0xad;
    *(uint8_t*)0x7fff001fedf2 = 0xec;
    *(uint8_t*)0x7fff001fedf1 = 0xd8;
    *(uint64_t*)0x7fff001fedf0 = v10703;

    // 0x140ad367d: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v10974;

    // 0x140ad368b: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t778;
    *(uint8_t*)0x7fff001fed1e = t779;
    *(uint8_t*)0x7fff001fed1d = t780;
    *(uint8_t*)0x7fff001fed1c = t781;
    *(uint8_t*)0x7fff001fed1b = t782;
    *(uint8_t*)0x7fff001fed1a = t783;
    *(uint8_t*)0x7fff001fed19 = t784;
    *(uint64_t*)0x7fff001fed18 = v10995;

    // 0x140ad3732: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v11206;

    // 0x140ad3736: cmp rdx, rdi
    *(bytes<0>*)<sym> = v11197;

    // 0x140ad373f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad374c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xe2;
    *(uint8_t*)0x7fff001fedfe = 0xbb;
    *(uint8_t*)0x7fff001fedfd = 0x1d;
    *(uint8_t*)0x7fff001fedfc = 0xbf;
    *(uint8_t*)0x7fff001fedfb = 0x3f;
    *(uint8_t*)0x7fff001fedfa = 0x13;
    *(uint8_t*)0x7fff001fedf9 = 0x54;
    *(uint64_t*)0x7fff001fedf8 = v11270;

    // 0x140ad376b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v11050;

    // 0x140ad378e: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v11303;

    // 0x140ad37d1: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xe2;
    *(uint8_t*)0x7fff001fed3e = 0xbb;
    *(uint8_t*)0x7fff001fed3d = 0x1d;
    *(uint8_t*)0x7fff001fed3c = 0xbf;
    *(uint8_t*)0x7fff001fed3b = 0x3f;
    *(uint8_t*)0x7fff001fed3a = 0x13;
    *(uint8_t*)0x7fff001fed39 = 0x54;
    *(uint64_t*)0x7fff001fed38 = v11443;

    // 0x140ad37fb: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v11506;

    // 0x140ad3818: cmp rdx, r13
    *(bytes<0>*)<sym> = v11377;

    // 0x140ad382b: cmp r15, r13
    *(bytes<0>*)<sym> = v11434;

    // 0x140ad3846: cmp rcx, qword ptr [rbp - 8]
    *(bytes<0>*)<sym> = v11524;

    // 0x140ad385d: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad386a: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0xe2;
    *(uint8_t*)0x7fff001fed26 = 0xbb;
    *(uint8_t*)0x7fff001fed25 = 0x1d;
    *(uint8_t*)0x7fff001fed24 = 0xbf;
    *(uint8_t*)0x7fff001fed23 = 0x3f;
    *(uint8_t*)0x7fff001fed22 = 0x13;
    *(uint8_t*)0x7fff001fed21 = 0x54;
    *(uint64_t*)0x7fff001fed20 = v11719;

    // 0x140ad39e7: cmp r9, rax
    *(bytes<0>*)<sym> = 0xfc79a3f7663825c6;

    // 0x140ad39f7: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v12165;

    // 0x140ad3ad0: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12409;

    // 0x140ad3ae1: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x10;
    *(uint8_t*)0x7fff001fed96 = 0xf;
    *(uint8_t*)0x7fff001fed95 = 0xa;
    *(uint8_t*)0x7fff001fed94 = 0x93;
    *(uint8_t*)0x7fff001fed93 = 0xd7;
    *(uint8_t*)0x7fff001fed92 = 0x4b;
    *(uint8_t*)0x7fff001fed91 = 0xc2;
    *(uint64_t*)0x7fff001fed90 = v12433;

    // 0x140ad3aec: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t785;
    *(uint8_t*)0x7fff001fee2e = t786;
    *(uint8_t*)0x7fff001fee2d = t787;
    *(uint8_t*)0x7fff001fee2c = t788;
    *(uint8_t*)0x7fff001fee2b = t789;
    *(uint8_t*)0x7fff001fee2a = t790;
    *(uint8_t*)0x7fff001fee29 = t791;
    *(uint64_t*)0x7fff001fee28 = v12446;

    // 0x140ad3b02: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t792;
    *(uint8_t*)0x7fff001fed4e = t793;
    *(uint8_t*)0x7fff001fed4d = t794;
    *(uint8_t*)0x7fff001fed4c = t795;
    *(uint8_t*)0x7fff001fed4b = t796;
    *(uint8_t*)0x7fff001fed4a = t797;
    *(uint8_t*)0x7fff001fed49 = t798;
    *(uint64_t*)0x7fff001fed48 = v12463;

    // 0x140ad3b1b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12480;

    // 0x140ad3b34: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12497;

    // 0x140ad3b4e: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t799;
    *(uint8_t*)0x7fff001fed9e = t800;
    *(uint8_t*)0x7fff001fed9d = t801;
    *(uint8_t*)0x7fff001fed9c = t802;
    *(uint8_t*)0x7fff001fed9b = t803;
    *(uint8_t*)0x7fff001fed9a = t804;
    *(uint8_t*)0x7fff001fed99 = t805;
    *(uint64_t*)0x7fff001fed98 = v12304;

    // 0x140ad3b7b: mov qword ptr [rcx + r13], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11812;

    // 0x140ad3b96: cmp r14, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x140ad3ba3: movzx ecx, bl
    *(bytes<0>*)<sym> = t807;
    *(bytes<0>*)<sym> = t808;

    // 0x140ad3ba6: and r8d, ecx
    *(bytes<0>*)<sym> = t809;

    // 0x140ad3bd8: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t810;
    *(uint8_t*)0x7fff001fee06 = t811;
    *(uint8_t*)0x7fff001fee05 = t812;
    *(uint8_t*)0x7fff001fee04 = t813;
    *(uint8_t*)0x7fff001fee03 = t814;
    *(uint8_t*)0x7fff001fee02 = t815;
    *(uint8_t*)0x7fff001fee01 = t816;
    *(uint64_t*)0x7fff001fee00 = v12682;

    // 0x140ad3c19: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12765;

    // 0x140ad3c21: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v10547;

    // 0x140ad3c2f: movzx ecx, cl
    *(bytes<0>*)<sym> = t817;
    *(bytes<0>*)<sym> = t818;

    // 0x140ad3c36: and r11d, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x140ad3c6d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t820;
    *(uint8_t*)0x7fff001fedc6 = t821;
    *(uint8_t*)0x7fff001fedc5 = t822;
    *(uint8_t*)0x7fff001fedc4 = t823;
    *(uint8_t*)0x7fff001fedc3 = t824;
    *(uint8_t*)0x7fff001fedc2 = t825;
    *(uint8_t*)0x7fff001fedc1 = t826;
    *(uint64_t*)0x7fff001fedc0 = v12864;

    // 0x140ad3cb8: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t827;
    *(uint8_t*)0x7fff001fee1e = t828;
    *(uint8_t*)0x7fff001fee1d = t829;
    *(uint8_t*)0x7fff001fee1c = t830;
    *(uint8_t*)0x7fff001fee1b = t831;
    *(uint8_t*)0x7fff001fee1a = t832;
    *(uint8_t*)0x7fff001fee19 = t833;
    *(uint64_t*)0x7fff001fee18 = v12961;

    // 0x140ad3cc0: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t834;
    *(uint8_t*)0x7fff001fedbe = t835;
    *(uint8_t*)0x7fff001fedbd = t836;
    *(uint8_t*)0x7fff001fedbc = t837;
    *(uint8_t*)0x7fff001fedbb = t838;
    *(uint8_t*)0x7fff001fedba = t839;
    *(uint8_t*)0x7fff001fedb9 = t840;
    *(uint64_t*)0x7fff001fedb8 = v12806;

    // 0x140ad3d2f: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t841;
    *(uint8_t*)0x7fff001fee16 = t842;
    *(uint8_t*)0x7fff001fee15 = t843;
    *(uint8_t*)0x7fff001fee14 = t844;
    *(uint8_t*)0x7fff001fee13 = t845;
    *(uint8_t*)0x7fff001fee12 = t846;
    *(uint8_t*)0x7fff001fee11 = t847;
    *(uint64_t*)0x7fff001fee10 = v12732;

    // 0x140ad3d7e: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t848;
    *(uint8_t*)0x7fff001fedce = t849;
    *(uint8_t*)0x7fff001fedcd = t850;
    *(uint8_t*)0x7fff001fedcc = t851;
    *(uint8_t*)0x7fff001fedcb = t838;
    *(uint8_t*)0x7fff001fedca = t839;
    *(uint8_t*)0x7fff001fedc9 = t840;
    *(uint64_t*)0x7fff001fedc8 = v13224;

    // 0x140ad3d85: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t852;
    *(uint8_t*)0x7fff001fee2e = t853;
    *(uint8_t*)0x7fff001fee2d = t854;
    *(uint8_t*)0x7fff001fee2c = t855;
    *(uint8_t*)0x7fff001fee2b = t856;
    *(uint8_t*)0x7fff001fee2a = t857;
    *(uint8_t*)0x7fff001fee29 = t858;
    *(uint64_t*)0x7fff001fee28 = v13248;

    // 0x140ad3ddd: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t859;
    *(uint8_t*)0x7fff001fedde = t860;
    *(uint8_t*)0x7fff001feddd = t861;
    *(uint8_t*)0x7fff001feddc = t862;
    *(uint8_t*)0x7fff001feddb = t863;
    *(uint8_t*)0x7fff001fedda = t864;
    *(uint8_t*)0x7fff001fedd9 = t865;
    *(uint64_t*)0x7fff001fedd8 = v13386;

    // 0x140ad3e12: or eax, r15d
    *(bytes<0>*)<sym> = t866;

    // 0x140ad3e15: lea r10d, [r14 + r15]
    *(bytes<0>*)<sym> = t866;

    // 0x140ad3e24: mov r9d, r15d
    *(bytes<0>*)<sym> = t866;

    // 0x140ad3e27: and r9d, esi
    *(bytes<0>*)<sym> = t867;

    // 0x140ad3e2a: and edx, esi
    *(bytes<0>*)<sym> = t868;

    // 0x140ad3e40: mov ebx, ecx
    *(bytes<0>*)<sym> = t869;

    // 0x140ad3e42: and ebx, esi
    *(bytes<0>*)<sym> = t870;

    // 0x140ad3e44: lea r15d, [r8 + rcx]
    *(bytes<0>*)<sym> = t869;

    // 0x140ad3e48: or ecx, r8d
    *(bytes<0>*)<sym> = t869;

    // 0x140ad3e4d: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad3e57: cmp r10d, edx
    *(bytes<0>*)<sym> = t871;

    // 0x140ad3e64: and edx, esi
    *(bytes<0>*)<sym> = t872;

    // 0x140ad3e69: sub r15d, r9d
    *(bytes<0>*)<sym> = t873;

    // 0x140ad3e6c: and esi, r15d
    *(bytes<0>*)<sym> = t874;

    // 0x140ad3e84: or r11d, r15d
    *(bytes<0>*)<sym> = t875;

    // 0x140ad3e89: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad3e93: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140ad3ea3: cmp esi, edx
    *(bytes<0>*)<sym> = t876;

    // 0x140ad3eb7: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t877;
    *(uint8_t*)0x7fff001fedd6 = t878;
    *(uint8_t*)0x7fff001fedd5 = t879;
    *(uint8_t*)0x7fff001fedd4 = t880;
    *(uint8_t*)0x7fff001fedd3 = t881;
    *(uint8_t*)0x7fff001fedd2 = t882;
    *(uint8_t*)0x7fff001fedd1 = t883;
    *(uint64_t*)0x7fff001fedd0 = v13709;

    // 0x140ad3ebf: mov qword ptr [rdx], rsi
    *(uint8_t*)0x7fff001fee47 = t877;
    *(uint8_t*)0x7fff001fee46 = t878;
    *(uint8_t*)0x7fff001fee45 = t879;
    *(uint8_t*)0x7fff001fee44 = t880;
    *(uint8_t*)0x7fff001fee43 = t881;
    *(uint8_t*)0x7fff001fee42 = t882;
    *(uint8_t*)0x7fff001fee41 = t883;
    *(uint64_t*)0x7fff001fee40 = v13709;

    // 0x140ad3ec6: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t884;
    *(uint8_t*)0x7fff001fee4e = t885;
    *(uint8_t*)0x7fff001fee4d = t886;
    *(uint8_t*)0x7fff001fee4c = t887;
    *(uint8_t*)0x7fff001fee4b = t888;
    *(uint8_t*)0x7fff001fee4a = t889;
    *(uint8_t*)0x7fff001fee49 = t890;
    *(uint64_t*)0x7fff001fee48 = v13735;

    // 0x140ad3ece: mov qword ptr [rdx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t891;
    *(uint8_t*)0x7fff001fee76 = t892;
    *(uint8_t*)0x7fff001fee75 = t893;
    *(uint8_t*)0x7fff001fee74 = t894;
    *(uint8_t*)0x7fff001fee73 = t895;
    *(uint8_t*)0x7fff001fee72 = t896;
    *(uint8_t*)0x7fff001fee71 = t897;
    *(uint64_t*)0x7fff001fee70 = v13748;

    // 0x140ad3ed2: mov qword ptr [rdx + 0x48], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v13421;

    // 0x140ad3edc: add ecx, r9d
    *(bytes<0>*)<sym> = t898;

    // 0x140ad3edf: neg ecx
    *(bytes<0>*)<sym> = t899;

    // 0x140ad3ee3: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t900;

    // 0x140ad3eec: and edx, r9d
    *(bytes<0>*)<sym> = t901;

    // 0x140ad3eef: or edx, eax
    *(bytes<0>*)<sym> = t902;

    // 0x140ad3ef1: add edx, r11d
    *(bytes<0>*)<sym> = t903;

    // 0x140ad3ef4: add r14d, r15d
    *(bytes<0>*)<sym> = t875;

    // 0x140ad3efa: sub r14d, edx
    *(bytes<0>*)<sym> = t904;

    // 0x140ad3f2a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t905;
    *(uint8_t*)0x7fff001fedb6 = t906;
    *(uint8_t*)0x7fff001fedb5 = t907;
    *(uint8_t*)0x7fff001fedb4 = t908;
    *(uint8_t*)0x7fff001fedb3 = t838;
    *(uint8_t*)0x7fff001fedb2 = t839;
    *(uint8_t*)0x7fff001fedb1 = t840;
    *(uint64_t*)0x7fff001fedb0 = v13902;

    // 0x140ad3f3f: mov qword ptr [rsi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t909;
    *(uint8_t*)0x7fff001fef2e = t910;
    *(uint8_t*)0x7fff001fef2d = t911;
    *(uint8_t*)0x7fff001fef2c = t912;
    *(uint8_t*)0x7fff001fef2b = t913;
    *(uint8_t*)0x7fff001fef2a = t914;
    *(uint8_t*)0x7fff001fef29 = t915;
    *(uint64_t*)0x7fff001fef28 = v13934;

    // 0x140ad3fb9: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t916;
    *(uint8_t*)0x7fff001fede6 = t917;
    *(uint8_t*)0x7fff001fede5 = t918;
    *(uint8_t*)0x7fff001fede4 = t919;
    *(uint8_t*)0x7fff001fede3 = t920;
    *(uint8_t*)0x7fff001fede2 = t921;
    *(uint8_t*)0x7fff001fede1 = t922;
    *(uint64_t*)0x7fff001fede0 = v14066;

    // 0x140ad3fc4: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v14087;

    // 0x140ad4040: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t923;
    *(uint8_t*)0x7fff001fee2e = t924;
    *(uint8_t*)0x7fff001fee2d = t925;
    *(uint8_t*)0x7fff001fee2c = t926;
    *(uint8_t*)0x7fff001fee2b = t927;
    *(uint8_t*)0x7fff001fee2a = t928;
    *(uint8_t*)0x7fff001fee29 = t929;
    *(uint64_t*)0x7fff001fee28 = v14197;

    // 0x140ad4098: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t930;
    *(uint8_t*)0x7fff001fef36 = t931;
    *(uint8_t*)0x7fff001fef35 = t932;
    *(uint8_t*)0x7fff001fef34 = t933;
    *(uint8_t*)0x7fff001fef33 = t934;
    *(uint8_t*)0x7fff001fef32 = t935;
    *(uint8_t*)0x7fff001fef31 = t936;
    *(uint64_t*)0x7fff001fef30 = v14315;

    // 0x140ad40ca: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t937;
    *(uint8_t*)0x7fff001fef3e = t938;
    *(uint8_t*)0x7fff001fef3d = t939;
    *(uint8_t*)0x7fff001fef3c = t940;
    *(uint8_t*)0x7fff001fef3b = t941;
    *(uint8_t*)0x7fff001fef3a = t942;
    *(uint8_t*)0x7fff001fef39 = t943;
    *(uint64_t*)0x7fff001fef38 = v14354;

    // 0x140ad40ef: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t944;
    *(uint8_t*)0x7fff001fef46 = t945;
    *(uint8_t*)0x7fff001fef45 = t946;
    *(uint8_t*)0x7fff001fef44 = t947;
    *(uint8_t*)0x7fff001fef43 = t948;
    *(uint8_t*)0x7fff001fef42 = t949;
    *(uint8_t*)0x7fff001fef41 = t950;
    *(uint64_t*)0x7fff001fef40 = v14379;

    // 0x140ad40fe: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t951;
    *(uint8_t*)0x7fff001fef96 = t952;
    *(uint8_t*)0x7fff001fef95 = t953;
    *(uint8_t*)0x7fff001fef94 = t954;
    *(uint8_t*)0x7fff001fef93 = t955;
    *(uint8_t*)0x7fff001fef92 = t956;
    *(uint8_t*)0x7fff001fef91 = t957;
    *(uint64_t*)0x7fff001fef90 = v14398;

    // 0x140ad4118: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t958;
    *(uint8_t*)0x7fff001fef9e = t959;
    *(uint8_t*)0x7fff001fef9d = t960;
    *(uint8_t*)0x7fff001fef9c = t961;
    *(uint8_t*)0x7fff001fef9b = t962;
    *(uint8_t*)0x7fff001fef9a = t963;
    *(uint8_t*)0x7fff001fef99 = t964;
    *(uint64_t*)0x7fff001fef98 = v14425;

    // 0x140ad417b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t965;
    *(uint8_t*)0x7fff001fefb6 = t966;
    *(uint8_t*)0x7fff001fefb5 = t967;
    *(uint8_t*)0x7fff001fefb4 = t968;
    *(uint8_t*)0x7fff001fefb3 = t969;
    *(uint8_t*)0x7fff001fefb2 = t970;
    *(uint8_t*)0x7fff001fefb1 = t971;
    *(uint64_t*)0x7fff001fefb0 = v14564;

    // 0x140ad41cc: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t972;
    *(uint8_t*)0x7fff001fefde = t973;
    *(uint8_t*)0x7fff001fefdd = t974;
    *(uint8_t*)0x7fff001fefdc = t975;
    *(uint8_t*)0x7fff001fefdb = t976;
    *(uint8_t*)0x7fff001fefda = t977;
    *(uint8_t*)0x7fff001fefd9 = t978;
    *(uint64_t*)0x7fff001fefd8 = v14660;

    // 0x140ad4204: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v14713;

    // 0x14039c920: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xc9;
    *(uint64_t*)0x7fff001fee38 = 0x14039c925;

    // 0x14039c92d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = 0x14039c931;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t979;
    *(uint8_t*)0x7fff001feff6 = t980;
    *(uint8_t*)0x7fff001feff5 = t981;
    *(uint8_t*)0x7fff001feff4 = t982;
    *(uint8_t*)0x7fff001feff3 = t983;
    *(uint8_t*)0x7fff001feff2 = t984;
    *(uint8_t*)0x7fff001feff1 = t985;
    *(uint64_t*)0x7fff001feff0 = v14850;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t986;
    *(uint8_t*)0x7fff001fefee = t987;
    *(uint8_t*)0x7fff001fefed = t988;
    *(uint8_t*)0x7fff001fefec = t989;
    *(uint8_t*)0x7fff001fefeb = t990;
    *(uint8_t*)0x7fff001fefea = t991;
    *(uint8_t*)0x7fff001fefe9 = t992;
    *(uint64_t*)0x7fff001fefe8 = v14858;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t993;
    *(uint8_t*)0x7fff001fefe6 = t994;
    *(uint8_t*)0x7fff001fefe5 = t995;
    *(uint8_t*)0x7fff001fefe4 = t996;
    *(uint8_t*)0x7fff001fefe3 = t997;
    *(uint8_t*)0x7fff001fefe2 = t998;
    *(uint8_t*)0x7fff001fefe1 = t999;
    *(uint64_t*)0x7fff001fefe0 = v14890;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1000;
    *(uint8_t*)0x7fff001fefde = t1001;
    *(uint8_t*)0x7fff001fefdd = t1002;
    *(uint8_t*)0x7fff001fefdc = t1003;
    *(uint8_t*)0x7fff001fefdb = t1004;
    *(uint8_t*)0x7fff001fefda = t1005;
    *(uint8_t*)0x7fff001fefd9 = t1006;
    *(uint64_t*)0x7fff001fefd8 = v14888;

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
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;
```
