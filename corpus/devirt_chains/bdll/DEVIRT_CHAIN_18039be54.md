# Devirtualized pseudocode — chain bdll_18039be54

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039be54` |
| seed | `0x8b564346a482406b` |
| insns_emulated | `1716` |
| expected_insns | `1622` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1529 |
| raw mem_writes | 1724 |
| stmts after lifting | 3253 |
| constant-only writes before fold | 1767 |
| constant-only writes after fold  | 1767 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 1132 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0xa8cdd738dcfde395
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v4652 ^ v4648)
    t2 = (v4654 * v4648)
    t3 = (v4665 >> 0x3c)
    t4 = (v4674 >> 0x20)
    t5 = (v4676 >> (zext<64>(extract<7:0>(v4667)) & 0x3f))
    t6 = (v4683 ^ v4661)
    t7 = (v4699 ^ v4697)
    t8 = (v4701 * v4697)
    t9 = (v4712 >> 0x3c)
   t10 = (v4721 >> 0x20)
   t11 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t12 = (v4690 * v4648)
   t13 = (v4730 ^ v4708)
   t14 = (v4741 * v4697)
   t15 = (v4748 ^ v4737)
   t16 = (v4761 ^ v4759)
   t17 = (v4763 * v4759)
   t18 = (v4774 >> 0x3c)
   t19 = (v4783 >> 0x20)
   t20 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t21 = (v4799 ^ v4752)
   t22 = (v4792 ^ v4770)
   t23 = (v4808 * v4759)
   t24 = (v4815 ^ v4737)
   t25 = (v4826 ^ v4819)
   t26 = (v4828 | v4801)
   t27 = concat(0x954c78, ((v4894 == 1) ? 0x1 : 0x0))
   t28 = (v4907 ^ v4905)
   t29 = (v4909 * v4905)
   t30 = (v4920 >> 0x3c)
   t31 = (v4929 >> 0x20)
   t32 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t33 = (v4938 ^ v4916)
   t34 = (v4945 * v4905)
   t35 = (v4952 ^ v4737)
   t36 = concat(0x0, ((v4971 == 1) ? 0x1 : 0x0))
   t37 = (v4990 ^ v4988)
   t38 = (v4992 * v4988)
   t39 = (v5003 >> 0x3c)
   t40 = (v5012 >> 0x20)
   t41 = (v5014 >> (zext<64>(extract<7:0>(v5005)) & 0x3f))
   t42 = (v5021 ^ v4999)
   t43 = (v5028 * v4988)
   t44 = (v5035 ^ v4737)
   t45 = (v5091 + v5083)
   t46 = (v5174 - v3159)
   t47 = concat(extract<63:8>(v4999), 0x1)
   t48 = (v5494 + v3159)
   t49 = zext<?>(v5715)
   t50 = (v5716 ^ v5681)
   t51 = -(v5720)
   t52 = (v5737 + v5720)
   t53 = (v5835 + v5833)
   t54 = (v6593 + v6701)
   t55 = (v6595 + v6761)
   t56 = (v7112 ^ v7108)
   t57 = (v7114 * v7108)
   t58 = (v7125 >> 0x3c)
   t59 = (v7134 >> 0x20)
   t60 = (v7136 >> (zext<64>(extract<7:0>(v7127)) & 0x3f))
   t61 = (v7152 ^ v7150)
   t62 = (v7156 * v7150)
   t63 = (v7167 >> 0x3c)
   t64 = (v7176 >> 0x20)
   t65 = (v7178 >> (zext<64>(extract<7:0>(v7169)) & 0x3f))
   t66 = (v7143 ^ v7121)
   t67 = (v7192 * v7108)
   t68 = (v7185 ^ v7163)
   t69 = (v7203 * v7150)
   t70 = (v7199 ^ v7210)
   t71 = (v7221 + v7214)
   t72 = (v7233 ^ v7231)
   t73 = (v7235 * v7231)
   t74 = (v7246 >> 0x3c)
   t75 = (v7255 >> 0x20)
   t76 = (v7257 >> (zext<64>(extract<7:0>(v7248)) & 0x3f))
   t77 = (v7264 ^ v7242)
   t78 = (v7271 * v7231)
   t79 = (v7278 ^ v7210)
   t80 = (v7289 ^ v7282)
   t81 = (v7300 ^ v7298)
   t82 = (v7302 * v7298)
   t83 = (v7313 >> 0x3c)
   t84 = (v7322 >> 0x20)
   t85 = (v7324 >> (zext<64>(extract<7:0>(v7315)) & 0x3f))
   t86 = (v7331 ^ v7309)
   t87 = (v7338 * v7298)
   t88 = (v7345 ^ v7210)
   t89 = (v7356 ^ v7349)
   t90 = (v7358 | v7291)
   t91 = concat(0x0, ((v7377 == 1) ? 0x1 : 0x0))
   t92 = (v7383 ^ v7381)
   t93 = (v7385 * v7381)
   t94 = (v7396 >> 0x3c)
   t95 = (v7405 >> 0x20)
   t96 = (v7407 >> (zext<64>(extract<7:0>(v7398)) & 0x3f))
   t97 = (v7414 ^ v7392)
   t98 = (v7421 * v7381)
   t99 = (v7428 ^ v7210)
  t100 = concat(0x0, ((v7454 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v7458)
  t102 = (v7459 * v7223)
  t103 = (v7521 ^ v7519)
  t104 = (v7523 * v7519)
  t105 = (v7534 >> 0x3c)
  t106 = (v7543 >> 0x20)
  t107 = (v7545 >> (zext<64>(extract<7:0>(v7536)) & 0x3f))
  t108 = (v7552 ^ v7530)
  t109 = (v7568 ^ v7566)
  t110 = (v7572 * v7566)
  t111 = (v7583 >> 0x3c)
  t112 = (v7592 >> 0x20)
  t113 = (v7594 >> (zext<64>(extract<7:0>(v7585)) & 0x3f))
  t114 = (v7559 * v7519)
  t115 = (v7601 ^ v7579)
  t116 = (v7612 * v7566)
  t117 = (v7619 ^ v7608)
  t118 = (v7632 ^ v7630)
  t119 = (v7634 * v7630)
  t120 = (v7645 >> 0x3c)
  t121 = (v7654 >> 0x20)
  t122 = (v7656 >> (zext<64>(extract<7:0>(v7647)) & 0x3f))
  t123 = (v7670 ^ v7623)
  t124 = (v7663 ^ v7641)
  t125 = (v7679 * v7630)
  t126 = (v7686 ^ v7608)
  t127 = (v7697 ^ v7690)
  t128 = (v7726 - v7466)
  t129 = (v7728 + 0x4080d)
  t130 = (v7699 | v7672)
  t131 = concat(extract<63:8>(v7748), ((v7753 == 1) ? 0x1 : 0x0))
  t132 = (v7759 ^ v7757)
  t133 = (v7761 * v7757)
  t134 = (v7772 >> 0x3c)
  t135 = (v7781 >> 0x20)
  t136 = (v7783 >> (zext<64>(extract<7:0>(v7774)) & 0x3f))
  t137 = (v7790 ^ v7768)
  t138 = (v7797 * v7757)
  t139 = concat(0x0, (0x1 & ((v7753 == 1) ? 0x1 : 0x0)))
  t140 = (v7804 ^ v7608)
  t141 = concat(0x0, ((v7837 == 1) ? 0x1 : 0x0))
  t142 = (v7845 ^ v7843)
  t143 = (v7847 * v7843)
  t144 = (v7858 >> 0x3c)
  t145 = (v7867 >> 0x20)
  t146 = (v7869 >> (zext<64>(extract<7:0>(v7860)) & 0x3f))
  t147 = zext<?>(v7884)
  t148 = zext<?>(v7887)
  t149 = (v7876 ^ v7854)
  t150 = (v7908 * v7843)
  t151 = (v7915 ^ v7608)
  t152 = (v7937 + v7466)
  t153 = (v7466 + v7744)
  t154 = (v7966 - v7958)
  t155 = (v8022 + v7968)
  t156 = (v8024 * v7895)
  t157 = (v7958 + v8201)
  t158 = (v8224 - v8216)
  t159 = (v8438 - v8216)
  t160 = (v8445 - v8247)
  t161 = (v8463 ^ v8461)
  t162 = (v8465 * v8461)
  t163 = (v8476 >> 0x3c)
  t164 = (v8485 >> 0x20)
  t165 = (v8487 >> (zext<64>(extract<7:0>(v8478)) & 0x3f))
  t166 = (v8501 + v8453)
  t167 = (v8528 - v8216)
  t168 = (v8530 - v8515)
  t169 = (v8494 ^ v8472)
  t170 = (v8546 * v8461)
  t171 = (v8559 ^ v8557)
  t172 = (v8561 * v8557)
  t173 = (v8572 >> 0x3c)
  t174 = (v8581 >> 0x20)
  t175 = (v8583 >> (zext<64>(extract<7:0>(v8574)) & 0x3f))
  t176 = (v8590 ^ v8568)
  t177 = (v8597 * v8557)
  t178 = (v8604 ^ v8553)
  t179 = (v8617 ^ v8615)
  t180 = (v8621 * v8615)
  t181 = (v8632 >> 0x3c)
  t182 = (v8641 >> 0x20)
  t183 = (v8643 >> (zext<64>(extract<7:0>(v8634)) & 0x3f))
  t184 = (v8657 ^ v8608)
  t185 = (v8650 ^ v8628)
  t186 = (v8666 * v8615)
  t187 = (v8673 ^ v8553)
  t188 = (v8684 ^ v8677)
  t189 = (v8686 | v8659)
  t190 = concat(0x0, ((v8728 == 1) ? 0x1 : 0x0))
  t191 = (v8734 ^ v8732)
  t192 = (v8736 * v8732)
  t193 = (v8747 >> 0x3c)
  t194 = (v8756 >> 0x20)
  t195 = (v8758 >> (zext<64>(extract<7:0>(v8749)) & 0x3f))
  t196 = (v8765 ^ v8743)
  t197 = (v8772 * v8732)
  t198 = (v8779 ^ v8553)
  t199 = concat(0x0, ((v8812 == 1) ? 0x1 : 0x0))
  t200 = (v8854 ^ v8852)
  t201 = (v8856 * v8852)
  t202 = (v8867 >> 0x3c)
  t203 = (v8876 >> 0x20)
  t204 = (v8878 >> (zext<64>(extract<7:0>(v8869)) & 0x3f))
  t205 = (v8885 ^ v8863)
  t206 = (v8901 * v8852)
  t207 = (v8908 ^ v8553)
  t208 = (v8912 - v8216)
  t209 = (v8919 - v8247)
  t210 = (v8951 + v8943)
  t211 = (v7744 + v7939)
  t212 = (v8961 + v8201)
  t213 = (v8969 + v8515)
  t214 = (v8993 + v8985)
  t215 = zext<?>(v9032)
  t216 = (v9046 + v9033)
  t217 = (v9062 + v6465)
  t218 = (v9064 - v9058)
  t219 = (v9072 + v9080)
  t220 = (v9090 - v9058)
  t221 = (v9104 + v9058)
  t222 = (v9122 * v9082)
  t223 = (v9092 - v9124)
  t224 = (v9082 - v9124)
  t225 = (v9112 + v9124)
  t226 = (v9136 - v9156)
  t227 = (v9144 + v9156)
  t228 = (v9176 + v9168)
  t229 = (v9266 + v9264)
  t230 = (v9276 | v9056)
  t231 = (v9298 * v9268)
  t232 = (v9304 + v6530)
  t233 = (v9306 - v9300)
  t234 = (v9314 + v9264)
  t235 = (v9268 - v9300)
  t236 = (v9340 + v9300)
  t237 = (v9330 - v9356)
  t238 = (v9348 + v9356)
  t239 = (v9376 + v9368)
  t240 = (v9469 * v9419)
  t241 = -(v9480)
  t242 = (v9476 + v9492)
  t243 = (v9504 - v9496)
  t244 = (v9516 - v9480)
  t245 = (v9518 - v9492)
  t246 = (v9492 + v9480)
  t247 = zext<?>(v9644)
  t248 = zext<?>(v9647)
  t249 = zext<?>(v9655)
  t250 = zext<?>(v9666)
  t251 = zext<?>(v9671)
  t252 = zext<?>(v9679)
  t253 = zext<?>(v9688)
  t254 = zext<?>(v9691)
  t255 = zext<?>(v9702)
  t256 = (v9712 >> 0x19)
  t257 = (v9721 >> 0x18)
  t258 = zext<?>(v9730)
  t259 = concat(0x0, ((v9747 == 1) ? 0x1 : 0x0))
  t260 = concat(0x0, (((~(v9764) & ~(v9768)) == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v9772)
  t262 = zext<?>(v9783)
  t263 = zext<?>(v9788)
  t264 = zext<?>(v9796)
  t265 = zext<?>(v9805)
  t266 = zext<?>(v9814)
  t267 = (v9806 << 0x19)
  t268 = (v9703 | v9822)
  t269 = (v9700 >> 0x32)
  t270 = (v9836 >> 0x31)
  t271 = zext<?>(v9852)
  t272 = concat(0x0, ((v9869 == 1) ? 0x1 : 0x0))
  t273 = concat(0x0, ((v9889 == 1) ? 0x1 : 0x0))
  t274 = zext<?>(v9893)
  t275 = zext<?>(v9901)
  t276 = zext<?>(v9909)
  t277 = zext<?>(v9918)
  t278 = concat(0x0, ((v9939 == 1) ? 0x1 : 0x0))
  t279 = zext<?>(v9943)
  t280 = concat(0x0, (((~(v9960) & ~(v9964)) == 1) ? 0x1 : 0x0))
  t281 = zext<?>(v9968)
  t282 = zext<?>(v9976)
  t283 = zext<?>(v9985)
  t284 = zext<?>(v9994)
  t285 = (v9829 & v10003)
  t286 = zext<?>(v10012)
  t287 = (v10013 << 0x32)
  t288 = (v10005 | v10021)
  t289 = (v9617 + v10028)
  t290 = (v9608 + v10039)
  t291 = (v10051 - v10043)
  t292 = (v10053 + v10061)
  t293 = (v10071 * v10063)
  t294 = (v10077 - v10073)
  t295 = (v10079 - v10039)
  t296 = (v10063 - v10073)
  t297 = (v10099 - v10095)
  t298 = (v9617 + v6517)
  t299 = (v10115 - v10073)
  t300 = (v10123 - v10039)
  t301 = (v10147 - v10095)
  t302 = (v10073 + v10043)
  t303 = (v10167 + v10095)
  t304 = (v10215 + v10207)
  t305 = concat(extract<63:8>(v10231), 0x1)
  t306 = (v10449 | v10458)
  t307 = (v10481 * v10474)
  t308 = (v10483 + v10437)
  t309 = (v10508 | v10458)
  t310 = (v10540 - v10028)
  t311 = (v10542 * v10538)
  t312 = (v10550 + v10028)
  t313 = (v10589 - v10591)
  t314 = (v10601 + v10591)
  t315 = (v10640 * v7888)
  t316 = (v10634 - v10648)
  t317 = (v10660 + v10652)
  t318 = (v10652 - v10670)
  t319 = (v10682 + v10674)
  t320 = (v10727 * v10719)
  t321 = (v10709 - v10729)
  t322 = (v10719 - v10729)
  t323 = (v10729 + v10437)
  t324 = (v10745 - v10741)
  t325 = (v10753 + v10741)
  t326 = (v10858 - v10851)
  t327 = (v10860 * v10474)
  t328 = (v10868 + v10851)
  t329 = -(v10893)
  t330 = (v10897 * v10474)
  t331 = (v10905 + v10893)
  t332 = (v10940 + v7919)
  t333 = (v10948 * v7888)
  t334 = (v10962 + v10956)
  t335 = (v10993 + v7939)
  t336 = (v11030 + v11022)
  t337 = (v11044 + v10648)
  t338 = (v11052 + v10670)
  t339 = (v11084 + v11076)
  t340 = (v11086 + v9007)
  t341 = (v11248 * v11246)
  t342 = (v11254 >> 0x20)
  t343 = (v11263 >> 0x3c)
  t344 = (v11256 >> (zext<64>(extract<7:0>(v11265)) & 0x3f))
  t345 = (v11272 ^ v11250)
  t346 = (v11279 * v11246)
  t347 = (v11286 ^ v11134)
  t348 = (v11297 * v11290)
  t349 = (v11303 ^ v11299)
  t350 = (v11312 * v11290)
  t351 = (v11318 ^ v11314)
  t352 = (v11327 * v11290)
  t353 = (v11333 ^ v11329)
  t354 = (v11352 * v11244)
  t355 = extract<127:64>((zext<?>(v11352) * zext<?>(v11244)))
  t356 = extract<63:0>(bvudiv(concat(v11355, v11354), zext<?>(v11242)))
  t357 = extract<63:0>(bvurem(concat(v11355, v11354), zext<?>(v11242)))
  t358 = extract<63:56>(v2059)
  t359 = extract<55:48>(v2059)
  t360 = extract<47:40>(v2059)
  t361 = extract<39:32>(v2059)
  t362 = extract<31:24>(v2059)
  t363 = extract<23:16>(v2059)
  t364 = extract<15:8>(v2059)
  t365 = extract<63:56>(v2050)
  t366 = extract<55:48>(v2050)
  t367 = extract<47:40>(v2050)
  t368 = extract<39:32>(v2050)
  t369 = extract<31:24>(v2050)
  t370 = extract<23:16>(v2050)
  t371 = extract<15:8>(v2050)
  t372 = extract<63:56>(v2056)
  t373 = extract<55:48>(v2056)
  t374 = extract<47:40>(v2056)
  t375 = extract<39:32>(v2056)
  t376 = extract<31:24>(v2056)
  t377 = extract<23:16>(v2056)
  t378 = extract<15:8>(v2056)
  t379 = extract<63:56>(v2048)
  t380 = extract<55:48>(v2048)
  t381 = extract<47:40>(v2048)
  t382 = extract<39:32>(v2048)
  t383 = extract<31:24>(v2048)
  t384 = extract<23:16>(v2048)
  t385 = extract<15:8>(v2048)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v2055)
  t394 = extract<55:48>(v2055)
  t395 = extract<47:40>(v2055)
  t396 = extract<39:32>(v2055)
  t397 = extract<31:24>(v2055)
  t398 = extract<23:16>(v2055)
  t399 = extract<15:8>(v2055)
  t400 = extract<63:56>(v2054)
  t401 = extract<55:48>(v2054)
  t402 = extract<47:40>(v2054)
  t403 = extract<39:32>(v2054)
  t404 = extract<31:24>(v2054)
  t405 = extract<23:16>(v2054)
  t406 = extract<15:8>(v2054)
  t407 = extract<63:56>(v2051)
  t408 = extract<55:48>(v2051)
  t409 = extract<47:40>(v2051)
  t410 = extract<39:32>(v2051)
  t411 = extract<31:24>(v2051)
  t412 = extract<23:16>(v2051)
  t413 = extract<15:8>(v2051)
  t414 = extract<63:56>(v2247)
  t415 = extract<55:48>(v2247)
  t416 = extract<47:40>(v2247)
  t417 = extract<39:32>(v2247)
  t418 = extract<31:24>(v2247)
  t419 = extract<23:16>(v2247)
  t420 = extract<15:8>(v2247)
  t421 = extract<63:56>(v2058)
  t422 = extract<55:48>(v2058)
  t423 = extract<47:40>(v2058)
  t424 = extract<39:32>(v2058)
  t425 = extract<31:24>(v2058)
  t426 = extract<23:16>(v2058)
  t427 = extract<15:8>(v2058)
  t428 = extract<63:56>(v2053)
  t429 = extract<55:48>(v2053)
  t430 = extract<47:40>(v2053)
  t431 = extract<39:32>(v2053)
  t432 = extract<31:24>(v2053)
  t433 = extract<23:16>(v2053)
  t434 = extract<15:8>(v2053)
  t435 = extract<63:56>(v2057)
  t436 = extract<55:48>(v2057)
  t437 = extract<47:40>(v2057)
  t438 = extract<39:32>(v2057)
  t439 = extract<31:24>(v2057)
  t440 = extract<23:16>(v2057)
  t441 = extract<15:8>(v2057)
  t442 = extract<63:56>(v3159)
  t443 = extract<55:48>(v3159)
  t444 = extract<47:40>(v3159)
  t445 = extract<39:32>(v3159)
  t446 = extract<31:24>(v3159)
  t447 = extract<23:16>(v3159)
  t448 = extract<15:8>(v3159)
  t449 = extract<63:56>(v3219)
  t450 = extract<55:48>(v3219)
  t451 = extract<47:40>(v3219)
  t452 = extract<39:32>(v3219)
  t453 = extract<31:24>(v3219)
  t454 = extract<23:16>(v3219)
  t455 = extract<15:8>(v3219)
  t456 = extract<63:56>(v3234)
  t457 = extract<55:48>(v3234)
  t458 = extract<47:40>(v3234)
  t459 = extract<39:32>(v3234)
  t460 = extract<31:24>(v3234)
  t461 = extract<23:16>(v3234)
  t462 = extract<15:8>(v3234)
  t463 = extract<63:56>(v3247)
  t464 = extract<55:48>(v3247)
  t465 = extract<47:40>(v3247)
  t466 = extract<39:32>(v3247)
  t467 = extract<31:24>(v3247)
  t468 = extract<23:16>(v3247)
  t469 = extract<15:8>(v3247)
  t470 = extract<63:56>(v3260)
  t471 = extract<55:48>(v3260)
  t472 = extract<47:40>(v3260)
  t473 = extract<39:32>(v3260)
  t474 = extract<31:24>(v3260)
  t475 = extract<23:16>(v3260)
  t476 = extract<15:8>(v3260)
  t477 = (v4956 - v4963)
  t478 = extract<63:56>(v5039)
  t479 = extract<55:48>(v5039)
  t480 = extract<47:40>(v5039)
  t481 = extract<39:32>(v5039)
  t482 = extract<31:24>(v5039)
  t483 = extract<23:16>(v5039)
  t484 = extract<15:8>(v5039)
  t485 = extract<63:56>(v5498)
  t486 = extract<55:48>(v5498)
  t487 = extract<47:40>(v5498)
  t488 = extract<39:32>(v5498)
  t489 = extract<31:24>(v5498)
  t490 = extract<23:16>(v5498)
  t491 = extract<15:8>(v5498)
  t492 = (extract<31:0>(v5713) * 0xdccbf755)
  t493 = extract<63:56>(v5741)
  t494 = extract<55:48>(v5741)
  t495 = extract<47:40>(v5741)
  t496 = extract<39:32>(v5741)
  t497 = extract<31:24>(v5741)
  t498 = extract<23:16>(v5741)
  t499 = extract<15:8>(v5741)
  t500 = extract<63:56>(v5986)
  t501 = extract<55:48>(v5986)
  t502 = extract<47:40>(v5986)
  t503 = extract<39:32>(v5986)
  t504 = extract<31:24>(v5986)
  t505 = extract<23:16>(v5986)
  t506 = extract<15:8>(v5986)
  t507 = extract<63:56>(v6465)
  t508 = extract<55:48>(v6465)
  t509 = extract<47:40>(v6465)
  t510 = extract<39:32>(v6465)
  t511 = extract<31:24>(v6465)
  t512 = extract<23:16>(v6465)
  t513 = extract<15:8>(v6465)
  t514 = extract<63:56>(v6478)
  t515 = extract<55:48>(v6478)
  t516 = extract<47:40>(v6478)
  t517 = extract<39:32>(v6478)
  t518 = extract<31:24>(v6478)
  t519 = extract<23:16>(v6478)
  t520 = extract<15:8>(v6478)
  t521 = extract<63:56>(v6491)
  t522 = extract<55:48>(v6491)
  t523 = extract<47:40>(v6491)
  t524 = extract<39:32>(v6491)
  t525 = extract<31:24>(v6491)
  t526 = extract<23:16>(v6491)
  t527 = extract<15:8>(v6491)
  t528 = extract<63:56>(v6504)
  t529 = extract<55:48>(v6504)
  t530 = extract<47:40>(v6504)
  t531 = extract<39:32>(v6504)
  t532 = extract<31:24>(v6504)
  t533 = extract<23:16>(v6504)
  t534 = extract<15:8>(v6504)
  t535 = extract<63:56>(v6517)
  t536 = extract<55:48>(v6517)
  t537 = extract<47:40>(v6517)
  t538 = extract<39:32>(v6517)
  t539 = extract<31:24>(v6517)
  t540 = extract<23:16>(v6517)
  t541 = extract<15:8>(v6517)
  t542 = extract<63:56>(v6530)
  t543 = extract<55:48>(v6530)
  t544 = extract<47:40>(v6530)
  t545 = extract<39:32>(v6530)
  t546 = extract<31:24>(v6530)
  t547 = extract<23:16>(v6530)
  t548 = extract<15:8>(v6530)
  t549 = extract<63:56>(v6556)
  t550 = extract<55:48>(v6556)
  t551 = extract<47:40>(v6556)
  t552 = extract<39:32>(v6556)
  t553 = extract<31:24>(v6556)
  t554 = extract<23:16>(v6556)
  t555 = extract<15:8>(v6556)
  t556 = extract<63:56>(v6720)
  t557 = extract<55:48>(v6720)
  t558 = extract<47:40>(v6720)
  t559 = extract<39:32>(v6720)
  t560 = extract<31:24>(v6720)
  t561 = extract<23:16>(v6720)
  t562 = extract<15:8>(v6720)
  t563 = extract<63:56>(v6780)
  t564 = extract<55:48>(v6780)
  t565 = extract<47:40>(v6780)
  t566 = extract<39:32>(v6780)
  t567 = extract<31:24>(v6780)
  t568 = extract<23:16>(v6780)
  t569 = extract<15:8>(v6780)
  t570 = (v7432 - v7439)
  t571 = (extract<31:0>(v7456) & extract<31:0>(v7379))
  t572 = (v7815 - v7822)
  t573 = (0x1 & ((v7753 == 1) ? 0x1 : 0x0))
  t574 = zext<?>(v7883)
  t575 = (extract<31:0>(v7841) & v7884)
  t576 = extract<63:56>(v7888)
  t577 = extract<55:48>(v7888)
  t578 = extract<47:40>(v7888)
  t579 = extract<39:32>(v7888)
  t580 = extract<31:24>(v7887)
  t581 = extract<23:16>(v7887)
  t582 = extract<15:8>(v7887)
  t583 = extract<63:56>(v7919)
  t584 = extract<55:48>(v7919)
  t585 = extract<47:40>(v7919)
  t586 = extract<39:32>(v7919)
  t587 = extract<31:24>(v7919)
  t588 = extract<23:16>(v7919)
  t589 = extract<15:8>(v7919)
  t590 = extract<63:56>(v7939)
  t591 = extract<55:48>(v7939)
  t592 = extract<47:40>(v7939)
  t593 = extract<39:32>(v7939)
  t594 = extract<31:24>(v7939)
  t595 = extract<23:16>(v7939)
  t596 = extract<15:8>(v7939)
  t597 = extract<63:56>(v8515)
  t598 = extract<55:48>(v8515)
  t599 = extract<47:40>(v8515)
  t600 = extract<39:32>(v8515)
  t601 = extract<31:24>(v8515)
  t602 = extract<23:16>(v8515)
  t603 = extract<15:8>(v8515)
  t604 = (v8790 - v8797)
  t605 = extract<63:56>(v9007)
  t606 = extract<55:48>(v9007)
  t607 = extract<47:40>(v9007)
  t608 = extract<39:32>(v9007)
  t609 = extract<31:24>(v9007)
  t610 = extract<23:16>(v9007)
  t611 = extract<15:8>(v9007)
  t612 = extract<31:0>(v8619)
  t613 = extract<63:56>(v9033)
  t614 = extract<55:48>(v9033)
  t615 = extract<47:40>(v9033)
  t616 = extract<39:32>(v9033)
  t617 = extract<31:24>(v8619)
  t618 = extract<23:16>(v8619)
  t619 = extract<15:8>(v8619)
  t620 = extract<63:56>(v9245)
  t621 = extract<55:48>(v9245)
  t622 = extract<47:40>(v9245)
  t623 = extract<39:32>(v9245)
  t624 = extract<31:24>(v9245)
  t625 = extract<23:16>(v9245)
  t626 = extract<15:8>(v9245)
  t627 = extract<63:56>(v9280)
  t628 = extract<55:48>(v9280)
  t629 = extract<47:40>(v9280)
  t630 = extract<39:32>(v9280)
  t631 = extract<31:24>(v9280)
  t632 = extract<23:16>(v9280)
  t633 = extract<15:8>(v9280)
  t634 = extract<63:56>(v9390)
  t635 = extract<55:48>(v9390)
  t636 = extract<47:40>(v9390)
  t637 = extract<39:32>(v9390)
  t638 = extract<31:24>(v9390)
  t639 = extract<23:16>(v9390)
  t640 = extract<15:8>(v9390)
  t641 = extract<31:0>(v9514)
  t642 = (v9644 & 0x347436)
  t643 = (v9647 + v9647)
  t644 = extract<31:0>((v9514 + v9664))
  t645 = (v9666 & 0x1ffffff)
  t646 = -(v9655)
  t647 = extract<31:0>((v9514 + v9680))
  t648 = (v9688 + 0x1347436)
  t649 = (v9691 & 0x1ffffff)
  t650 = (extract<31:0>(v9723) & 0xcb1569)
  t651 = (v9671 - 0x1347436)
  t652 = (v9702 - v9671)
  t653 = (extract<31:0>(v9714) + extract<31:0>(v9753))
  t654 = extract<31:0>((v9773 + v9781))
  t655 = (v9783 & 0x1ffffff)
  t656 = (v9783 - v9730)
  t657 = (v9796 - extract<31:0>(v9770))
  t658 = (0x1ffffff & v9805)
  t659 = (extract<31:0>(v9845) & 0x3225)
  t660 = (v9788 - 0x1658ab4)
  t661 = (v9772 & 0x1ffffff)
  t662 = (extract<31:0>(v9891) & extract<31:0>(v9753))
  t663 = (v9893 | extract<31:0>(v9875))
  t664 = (v9730 + extract<31:0>(v9770))
  t665 = -(v9909)
  t666 = (v9918 & 0x1ffffff)
  t667 = (extract<31:0>(v9941) & extract<31:0>(v9770))
  t668 = (v9814 - v9788)
  t669 = (extract<31:0>(v9966) | v9943)
  t670 = (v9968 + v9852)
  t671 = (v9901 + extract<31:0>(v9838))
  t672 = (v9985 - v9976)
  t673 = (v9994 + 0x3912)
  t674 = extract<63:56>(v10305)
  t675 = extract<55:48>(v10305)
  t676 = extract<47:40>(v10305)
  t677 = extract<39:32>(v10305)
  t678 = extract<31:24>(v10305)
  t679 = extract<23:16>(v10305)
  t680 = extract<15:8>(v10305)
  t681 = extract<63:56>(v10318)
  t682 = extract<55:48>(v10318)
  t683 = extract<47:40>(v10318)
  t684 = extract<39:32>(v10318)
  t685 = extract<31:24>(v10318)
  t686 = extract<23:16>(v10318)
  t687 = extract<15:8>(v10318)
  t688 = extract<63:56>(v10331)
  t689 = extract<55:48>(v10331)
  t690 = extract<47:40>(v10331)
  t691 = extract<39:32>(v10331)
  t692 = extract<31:24>(v10331)
  t693 = extract<23:16>(v10331)
  t694 = extract<15:8>(v10331)
  t695 = extract<63:56>(v9598)
  t696 = extract<55:48>(v9598)
  t697 = extract<47:40>(v9598)
  t698 = extract<39:32>(v9598)
  t699 = extract<31:24>(v9598)
  t700 = extract<23:16>(v9598)
  t701 = extract<15:8>(v9598)
  t702 = extract<63:56>(v10231)
  t703 = extract<55:48>(v10231)
  t704 = extract<47:40>(v10231)
  t705 = extract<39:32>(v10231)
  t706 = extract<31:24>(v10231)
  t707 = extract<23:16>(v10231)
  t708 = extract<15:8>(v10231)
  t709 = extract<63:56>(v10487)
  t710 = extract<55:48>(v10487)
  t711 = extract<47:40>(v10487)
  t712 = extract<39:32>(v10487)
  t713 = extract<31:24>(v10487)
  t714 = extract<23:16>(v10487)
  t715 = extract<15:8>(v10487)
  t716 = extract<63:56>(v10554)
  t717 = extract<55:48>(v10554)
  t718 = extract<47:40>(v10554)
  t719 = extract<39:32>(v10554)
  t720 = extract<31:24>(v10554)
  t721 = extract<23:16>(v10554)
  t722 = extract<15:8>(v10554)
  t723 = extract<63:56>(v10605)
  t724 = extract<55:48>(v10605)
  t725 = extract<47:40>(v10605)
  t726 = extract<39:32>(v10605)
  t727 = extract<31:24>(v10605)
  t728 = extract<23:16>(v10605)
  t729 = extract<15:8>(v10605)
  t730 = extract<63:56>(v10781)
  t731 = extract<55:48>(v10781)
  t732 = extract<47:40>(v10781)
  t733 = extract<39:32>(v10781)
  t734 = extract<31:24>(v10781)
  t735 = extract<23:16>(v10781)
  t736 = extract<15:8>(v10781)
  t737 = extract<63:56>(v10872)
  t738 = extract<55:48>(v10872)
  t739 = extract<47:40>(v10872)
  t740 = extract<39:32>(v10872)
  t741 = extract<31:24>(v10872)
  t742 = extract<23:16>(v10872)
  t743 = extract<15:8>(v10872)
  t744 = extract<63:56>(v10909)
  t745 = extract<55:48>(v10909)
  t746 = extract<47:40>(v10909)
  t747 = extract<39:32>(v10909)
  t748 = extract<31:24>(v10909)
  t749 = extract<23:16>(v10909)
  t750 = extract<15:8>(v10909)
  t751 = extract<63:56>(v10970)
  t752 = extract<55:48>(v10970)
  t753 = extract<47:40>(v10970)
  t754 = extract<39:32>(v10970)
  t755 = extract<31:24>(v10970)
  t756 = extract<23:16>(v10970)
  t757 = extract<15:8>(v10970)
  t758 = extract<63:56>(v11001)
  t759 = extract<55:48>(v11001)
  t760 = extract<47:40>(v11001)
  t761 = extract<39:32>(v11001)
  t762 = extract<31:24>(v11001)
  t763 = extract<23:16>(v11001)
  t764 = extract<15:8>(v11001)
  t765 = extract<63:56>(v11170)
  t766 = extract<55:48>(v11170)
  t767 = extract<47:40>(v11170)
  t768 = extract<39:32>(v11170)
  t769 = extract<31:24>(v11170)
  t770 = extract<23:16>(v11170)
  t771 = extract<15:8>(v11170)
  t772 = extract<63:56>(v11128)
  t773 = extract<55:48>(v11128)
  t774 = extract<47:40>(v11128)
  t775 = extract<39:32>(v11128)
  t776 = extract<31:24>(v11128)
  t777 = extract<23:16>(v11128)
  t778 = extract<15:8>(v11128)
  t779 = extract<63:56>(v11162)
  t780 = extract<55:48>(v11162)
  t781 = extract<47:40>(v11162)
  t782 = extract<39:32>(v11162)
  t783 = extract<31:24>(v11162)
  t784 = extract<23:16>(v11162)
  t785 = extract<15:8>(v11162)
  t786 = (v11320 & v11305)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180dfd7be: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a51b96: mov rbp, rsp
    rbp = v2770;

    // 0x180a51ba0: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180a51baf: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x180a51bb7: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180a51bda: mov rax, rcx
    rax = v2792;

    // 0x180a51c07: mov r8, r9
    r8 = v2805;

    // 0x180a51c0a: xor r8, rdi
    r8 = v2867;

    // 0x180a51c11: mov rcx, r8
    rcx = v2878;

    // 0x180a51c18: mov rdx, r8
    rdx = v2878;

    // 0x180a51c37: mov r8, r9
    r8 = v2805;

    // 0x180a51c3a: mov r10, r9
    r10 = v2805;

    // 0x180a51c3d: xor r8, rdi
    r8 = v2922;

    // 0x180a51c44: mov rcx, r8
    rcx = v2935;

    // 0x180a51c4b: mov r9, r8
    r9 = v2935;

    // 0x180a51c76: mov r9, r10
    r9 = v2926;

    // 0x180a51c79: mov rbx, r10
    rbx = v2926;

    // 0x180a51c7c: xor r9, rdi
    r9 = v2991;

    // 0x180a51c83: mov rcx, r9
    rcx = v3004;

    // 0x180a51c8a: mov r10, r9
    r10 = v3004;

    // 0x180a51cbe: mov r9, rbx
    r9 = v2995;

    // 0x180a51cc1: mov r14, rbx
    r14 = v2995;

    // 0x180a51cc4: xor r9, r8
    r9 = v3076;

    // 0x180a51ccb: mov rcx, r9
    rcx = v3089;

    // 0x180a51cd2: mov r10, r9
    r10 = v3089;

    // 0x180a51cf3: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x180a51cfb: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180a51d23: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180a51d2f: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180a51d43: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180a51d4f: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180a51d5e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180a51e3d: mov r10, rsi
    r10 = v3480;

    // 0x180a51e85: mov rdi, r14
    rdi = v3080;

    // 0x180a51e88: xor rdi, rsi
    rdi = v3547;

    // 0x180a51e8f: mov rcx, rdi
    rcx = v3558;

    // 0x180a51e96: mov r8, rdi
    r8 = v3558;

    // 0x180a51e9d: shr r8, cl
    r8 = v3573;

    // 0x180a51ee7: mov r9, r11
    r9 = v2807;

    // 0x180a51ef8: mov r10, r14
    r10 = v3080;

    // 0x180a51efb: xor r10, r8
    r10 = v3673;

    // 0x180a51f02: mov rcx, r10
    rcx = v3684;

    // 0x180a51f09: mov rdi, r10
    rdi = v3684;

    // 0x180a51f1d: mov rax, r14
    rax = v3080;

    // 0x180a51f20: xor rax, r11
    rax = v3713;

    // 0x180a51f27: mov rcx, rax
    rcx = v3724;

    // 0x180a51f35: mov r12, rax
    r12 = v3724;

    // 0x180a51f5d: mov r11, rax
    r11 = v3795;

    // 0x180a51f6e: mov r8, r14
    r8 = v3080;

    // 0x180a51f71: xor r8, rax
    r8 = v3815;

    // 0x180a51f78: mov rcx, r8
    rcx = v3826;

    // 0x180a51f7f: mov r10, r8
    r10 = v3826;

    // 0x180a51f86: shr r10, cl
    r10 = v3841;

    // 0x180a51fb7: sub r12, rdx
    r12 = v3913;

    // 0x180a51fbe: mov rax, r11
    rax = v3802;

    // 0x180a51fd1: mov r10, r14
    r10 = v3080;

    // 0x180a51fdb: xor r10, r8
    r10 = v3938;

    // 0x180a51fe2: mov rcx, r10
    rcx = v3960;

    // 0x180a51fe9: mov r11, r10
    r11 = v3960;

    // 0x180a52016: mov r10, rax
    r10 = v4041;

    // 0x180a52023: mov r8, r14
    r8 = v3080;

    // 0x180a52026: xor r8, rax
    r8 = v4045;

    // 0x180a5202d: mov rcx, r8
    rcx = v4056;

    // 0x180a52034: mov r11, r8
    r11 = v4056;

    // 0x180a5205d: add r12, rdx
    r12 = v3634;

    // 0x180a52060: mov rax, r11
    rax = v4116;

    // 0x180a52063: sub rax, r12
    rax = v4142;

    // 0x180a52081: mov rdi, r9
    rdi = v3669;

    // 0x180a5208f: add r14, r12
    r14 = v4134;

    // 0x180a5209c: mov r10, rbx
    r10 = v3232;

    // 0x180a5209f: xor r10, rsi
    r10 = v4199;

    // 0x180a520a6: mov rcx, r10
    rcx = v4210;

    // 0x180a520ad: mov rdx, r10
    rdx = v4210;

    // 0x180a520c1: mov r9, rbx
    r9 = v3232;

    // 0x180a520c4: xor r9, rax
    r9 = v4239;

    // 0x180a520cb: mov rcx, r9
    rcx = v4250;

    // 0x180a520d2: mov r12, r9
    r12 = v4250;

    // 0x180a52104: mov r9, rbx
    r9 = v3232;

    // 0x180a52107: xor r9, rax
    r9 = v4317;

    // 0x180a5210e: mov rcx, r9
    rcx = v4328;

    // 0x180a52115: mov r10, r9
    r10 = v4328;

    // 0x180a52145: sub rdi, r14
    rdi = v4393;

    // 0x180a52153: mov r11, rdi
    r11 = v4416;

    // 0x180a52167: mov r12, rbx
    r12 = v3232;

    // 0x180a5216a: xor r12, rax
    r12 = v4431;

    // 0x180a52171: mov rcx, r12
    rcx = v4442;

    // 0x180a52178: mov r9, r12
    r9 = v4442;

    // 0x180a52189: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3324;

    // 0x180a5218d: mov r10, qword ptr [rbp - 0x10]
    r10 = v3615;

    // 0x180a52195: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3528;

    // 0x180a521c6: mov r12, rcx
    r12 = v4542;

    // 0x180a521d7: xor rbx, rax
    rbx = v4562;

    // 0x180a521de: mov rcx, rbx
    rcx = v4571;

    // 0x180a521e5: mov rdi, rbx
    rdi = v4571;

    // 0x180a521f9: mov rax, rdi
    rax = v4611;

    // 0x180a521fc: sub rax, r14
    rax = v4618;

    // 0x180a521ff: sub rax, r11
    rax = v4620;

    // 0x180a52202: mov rsi, r11
    rsi = v4420;

    // 0x180a5221c: mov r10, qword ptr [rbp - 8]
    r10 = v3234;

    // 0x180a52220: mov r9, r10
    r9 = v4650;

    // 0x180a52223: xor r9, rax
    r9 = t1;

    // 0x180a52226: imul r9, rax
    r9 = t2;

    // 0x180a5222a: mov rcx, r9
    rcx = v4661;

    // 0x180a5222d: shr rcx, 0x3c
    rcx = t3;

    // 0x180a52231: mov rdx, r9
    rdx = v4661;

    // 0x180a52234: shr rdx, 0x20
    rdx = t4;

    // 0x180a52238: shr rdx, cl
    rdx = t5;

    // 0x180a5223b: xor rdx, r9
    rdx = t6;

    // 0x180a52248: mov r13, r10
    r13 = v4650;

    // 0x180a5224b: xor r13, rbx
    r13 = t7;

    // 0x180a5224e: imul r13, rbx
    r13 = t8;

    // 0x180a52252: mov rcx, r13
    rcx = v4708;

    // 0x180a52255: shr rcx, 0x3c
    rcx = t9;

    // 0x180a52259: mov r9, r13
    r9 = v4708;

    // 0x180a5225c: shr r9, 0x20
    r9 = t10;

    // 0x180a52260: shr r9, cl
    r9 = t11;

    // 0x180a52263: imul rdx, rax
    rdx = t12;

    // 0x180a52267: xor r9, r13
    r9 = t13;

    // 0x180a5226a: imul r9, rbx
    r9 = t14;

    // 0x180a5226e: xor r9, rdx
    r9 = t15;

    // 0x180a5227b: mov rbx, r10
    rbx = v4650;

    // 0x180a5227e: xor rbx, rax
    rbx = t16;

    // 0x180a52281: imul rbx, rax
    rbx = t17;

    // 0x180a52285: mov rcx, rbx
    rcx = v4770;

    // 0x180a52288: shr rcx, 0x3c
    rcx = t18;

    // 0x180a5228c: mov r13, rbx
    r13 = v4770;

    // 0x180a5228f: shr r13, 0x20
    r13 = t19;

    // 0x180a52293: shr r13, cl
    r13 = t20;

    // 0x180a522a0: xor rcx, r9
    rcx = t21;

    // 0x180a522a3: xor r13, rbx
    r13 = t22;

    // 0x180a522a6: imul r13, rax
    r13 = t23;

    // 0x180a522aa: xor r13, rdx
    r13 = t24;

    // 0x180a522b7: xor rbx, r13
    rbx = t25;

    // 0x180a522be: mov r11, qword ptr [rbp - 0x48]
    r11 = v3669;

    // 0x180a522cc: mov r12, rsi
    r12 = v4636;

    // 0x180a522cf: add r9, r14
    r9 = v4191;

    // 0x180a522dc: sub rsi, r9
    rsi = v4862;

    // 0x180a522eb: or rbx, rcx
    rbx = t26;

    // 0x180a522ee: sete r13b
    r13 = t27;

    // 0x180a522ff: mov rax, r10
    rax = v4650;

    // 0x180a52302: xor rax, rbx
    rax = t28;

    // 0x180a52305: imul rax, rbx
    rax = t29;

    // 0x180a52309: mov rcx, rax
    rcx = v4916;

    // 0x180a5230c: shr rcx, 0x3c
    rcx = t30;

    // 0x180a52310: mov r15, rax
    r15 = v4916;

    // 0x180a52313: shr r15, 0x20
    r15 = t31;

    // 0x180a52317: shr r15, cl
    r15 = t32;

    // 0x180a5231a: xor r15, rax
    r15 = t33;

    // 0x180a5231d: imul r15, rbx
    r15 = t34;

    // 0x180a52321: xor r15, rdx
    r15 = t35;

    // 0x180a52336: sete cl
    rcx = t36;

    // 0x180a5233f: mov r15, rcx
    r15 = v4979;

    // 0x180a5234c: mov rbx, r10
    rbx = v4650;

    // 0x180a5234f: xor rbx, rax
    rbx = t37;

    // 0x180a52352: imul rbx, rax
    rbx = t38;

    // 0x180a52356: mov rcx, rbx
    rcx = v4999;

    // 0x180a52359: shr rcx, 0x3c
    rcx = t39;

    // 0x180a5235d: mov r10, rbx
    r10 = v4999;

    // 0x180a52360: shr r10, 0x20
    r10 = t40;

    // 0x180a52364: shr r10, cl
    r10 = t41;

    // 0x180a52367: xor r10, rbx
    r10 = t42;

    // 0x180a5236a: imul r10, rax
    r10 = t43;

    // 0x180a5236e: xor r10, rdx
    r10 = t44;

    // 0x180a52375: mov rax, r10
    rax = v5039;

    // 0x180a52378: sub rax, r14
    rax = v5057;

    // 0x180a5237b: sub rax, r12
    rax = v5059;

    // 0x180a5237e: sub rax, r8
    rax = v5067;

    // 0x180a52381: sub rax, rsi
    rax = v5075;

    // 0x180a5238e: add rcx, rax
    rcx = t45;

    // 0x180a52391: add r9, qword ptr [rbp - 0x58]
    r9 = v3146;

    // 0x180a52395: add r9, rsi
    r9 = v5101;

    // 0x180a523ad: add rax, rcx
    rax = v5119;

    // 0x180a523b4: mov rax, qword ptr [rbp - 0x68]
    rax = v4023;

    // 0x180a523c1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3219;

    // 0x180a523c5: sub rsi, qword ptr [rbp - 0x50]
    rsi = t46;

    // 0x180a523d4: setne bl
    rbx = t47;

    // 0x180a523e8: mov r14, qword ptr [rbp - 0x88]
    r14 = v4087;

    // 0x180a523fd: sub r11, rax
    r11 = v5218;

    // 0x180a52400: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4403;

    // 0x180a52408: add r11, rax
    r11 = v5214;

    // 0x180a5240b: sub rdi, r11
    rdi = v4611;

    // 0x180a5241b: mov r12, qword ptr [rbp - 0x10]
    r12 = v4542;

    // 0x180a52427: or r12, rdx
    r12 = v5228;

    // 0x180a52434: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3176;

    // 0x180a5243c: mov rax, qword ptr [rbp - 0x30]
    rax = v3895;

    // 0x180a52440: or rdi, rax
    rdi = v5292;

    // 0x180a5244d: add r10, r8
    r10 = v5301;

    // 0x180a52454: or rdi, r14
    rdi = v5212;

    // 0x180a52457: sub r8, r10
    r8 = v5288;

    // 0x180a52464: add rdx, r8
    rdx = v5330;

    // 0x180a5246f: or bl, r9b
    rbx = t47;

    // 0x180a52472: and bl, cl
    rbx = t47;

    // 0x180a52474: sub r8, rdx
    r8 = v5322;

    // 0x180a52481: add rax, r8
    rax = v5377;

    // 0x180a5248c: sub r8, rax
    r8 = v5369;

    // 0x180a52499: add rax, r8
    rax = v5410;

    // 0x180a5249c: mov r14, qword ptr [rbp - 0x18]
    r14 = v4872;

    // 0x180a524a8: or r14, r15
    r14 = v4986;

    // 0x180a524ab: mov rcx, rdi
    rcx = v5315;

    // 0x180a524ae: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2792;

    // 0x180a524d1: mov r15, rcx
    r15 = v5448;

    // 0x180a524d8: add rax, rcx
    rax = v5454;

    // 0x180a524df: or r12, r14
    r12 = v5437;

    // 0x180a524e5: or rbx, r12
    rbx = v5485;

    // 0x180a524e8: imul rsi, rbx
    rsi = v5176;

    // 0x180a524ec: add rsi, qword ptr [rbp - 0x50]
    rsi = t48;

    // 0x180a524f0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2673;

    // 0x180a524f7: mov r13, qword ptr [rbp - 8]
    r13 = v5142;

    // 0x180a52524: add r15, rsi
    r15 = v5541;

    // 0x180a5252b: add r9, rcx
    r9 = v5559;

    // 0x180a5252e: add r15, rax
    r15 = v5551;

    // 0x180a52531: sub r9, rax
    r9 = v5563;

    // 0x180a52538: add r9, r15
    r9 = v5571;

    // 0x180a52542: mov r14, qword ptr [rbp - 0x98]
    r14 = v3080;

    // 0x180a52568: or rdi, r12
    rdi = v5478;

    // 0x180a5256b: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3247;

    // 0x180a52572: add rsi, r9
    rsi = v5633;

    // 0x180a52579: add rdi, rcx
    rdi = v5616;

    // 0x180a52583: mov r12, rdx
    r12 = v5506;

    // 0x180a52590: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3669;

    // 0x180a525bd: mov rsi, r9
    rsi = v5633;

    // 0x180a525c0: imul esi, edx
    rsi = t49;

    // 0x180a525c3: xor rsi, rcx
    rsi = t50;

    // 0x180a525c6: mov rcx, r14
    rcx = v5610;

    // 0x180a525c9: sub rcx, rsi
    rcx = t51;

    // 0x180a525cc: imul rcx, rbx
    rcx = v5729;

    // 0x180a525d0: add rcx, rsi
    rcx = t52;

    // 0x180a525db: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3262;

    // 0x180a525f2: imul rcx, rbx
    rcx = v5772;

    // 0x180a5260e: mov rax, qword ptr [rbp - 0x20]
    rax = v5039;

    // 0x180a52612: sub rax, r11
    rax = v5813;

    // 0x180a52615: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5262;

    // 0x180a52619: sub rax, rdx
    rax = v5815;

    // 0x180a5261c: mov rcx, rax
    rcx = v5825;

    // 0x180a52629: add rax, rcx
    rax = t53;

    // 0x180a5262c: add r11, qword ptr [rbp - 0x58]
    r11 = v3146;

    // 0x180a52630: add r11, rdx
    r11 = v5845;

    // 0x180a52640: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4986;

    // 0x180a52648: add rcx, rax
    rcx = v5863;

    // 0x180a52653: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5422;

    // 0x180a52657: sub r8, rcx
    r8 = v5402;

    // 0x180a52664: add r8, rax
    r8 = v5906;

    // 0x180a5266b: add r10, qword ptr [rbp - 0xb8]
    r10 = v3200;

    // 0x180a52672: add r10, qword ptr [rbp - 0x40]
    r10 = v5920;

    // 0x180a52676: add r10, qword ptr [rbp - 0x30]
    r10 = v5928;

    // 0x180a5267a: add r10, rcx
    r10 = v5936;

    // 0x180a5267d: add r10, r8
    r10 = v5944;

    // 0x180a52698: pop rbp
    rbp = v2057;

    // 0x180d7ec02: mov rbp, rsp
    rbp = v5991;

    // 0x180d7ec0c: mov rax, qword ptr [r12 + 0xc0]
    rax = v5591;

    // 0x180d7ec1b: mov r8, qword ptr [r12 + 0x198]
    r8 = v5877;

    // 0x180d7ec3b: mov rax, rdx
    rax = v6030;

    // 0x180d7ec3e: mov rdi, rdx
    rdi = v6030;

    // 0x180d7ec56: mov rsi, rax
    rsi = v6084;

    // 0x180d7ec60: mov rsi, rdi
    rsi = v6047;

    // 0x180d7ec87: or rcx, rdi
    rcx = v6157;

    // 0x180d7ecfb: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x180d7ed17: mov rbx, rdi
    rbx = v6290;

    // 0x180d7ed1a: mov r11, rdi
    r11 = v6290;

    // 0x180d7ed36: mov r8, r10
    r8 = v6358;

    // 0x180d7ed40: mov r8, r11
    r8 = v6316;

    // 0x180d7ed43: mov r13, r11
    r13 = v6316;

    // 0x180d7ed6f: or rax, r11
    rax = v6427;

    // 0x180d7ed76: mov r9, qword ptr [r12]
    r9 = v5508;

    // 0x180d7ed81: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x180d7ed8d: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x180d7ed96: mov r9, qword ptr [r12 + 0x80]
    r9 = v5498;

    // 0x180d7eda5: mov r9, qword ptr [r12 + 0xb8]
    r9 = v2054;

    // 0x180d7edb4: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2247;

    // 0x180d7edc3: mov r9, qword ptr [r12 + 0x120]
    r9 = v2058;

    // 0x180d7edd2: mov r9, qword ptr [r12 + 0x138]
    r9 = v5647;

    // 0x180d7ede1: mov rsi, qword ptr [r12 + 0x170]
    rsi = v5741;

    // 0x180d7edf0: mov r9, qword ptr [r12 + 0x190]
    r9 = v5794;

    // 0x180d7ee06: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x180d7ee0b: mov r9, qword ptr [r12 + 0xc8]
    r9 = v2051;

    // 0x180d7ee1e: mov rcx, r12
    rcx = v6599;

    // 0x180d7ee24: mov r10, r15
    r10 = v6274;

    // 0x180d7ee39: mov r15, qword ptr [rbp - 0x20]
    r15 = v6026;

    // 0x180d7ee44: mov rax, qword ptr [rbp - 0x88]
    rax = v6013;

    // 0x180d7ee4e: mov rsi, rax
    rsi = v6652;

    // 0x180d7ee70: add rdi, rax
    rdi = t54;

    // 0x180d7ee9f: add r9, rcx
    r9 = t55;

    // 0x180d7eebd: add r11, rax
    r11 = v6801;

    // 0x180d7ef13: or rax, rcx
    rax = v6935;

    // 0x180d7ef1a: mov rcx, r12
    rcx = v6599;

    // 0x180d7ef58: or rax, rcx
    rax = v7058;

    // 0x180d7ef62: mov rcx, r12
    rcx = v6599;

    // 0x180d7ef7d: mov rax, qword ptr [rbp - 0xa8]
    rax = v6556;

    // 0x180d7ef84: mov rdi, rax
    rdi = v7110;

    // 0x180d7ef87: xor rdi, rdx
    rdi = t56;

    // 0x180d7ef8a: imul rdi, rdx
    rdi = t57;

    // 0x180d7ef8e: mov rcx, rdi
    rcx = v7121;

    // 0x180d7ef91: shr rcx, 0x3c
    rcx = t58;

    // 0x180d7ef95: mov rsi, rdi
    rsi = v7121;

    // 0x180d7ef98: shr rsi, 0x20
    rsi = t59;

    // 0x180d7ef9c: shr rsi, cl
    rsi = t60;

    // 0x180d7efa9: mov r9, rax
    r9 = v7110;

    // 0x180d7efac: mov rbx, rax
    rbx = v7110;

    // 0x180d7efaf: xor r9, r8
    r9 = t61;

    // 0x180d7efb2: imul r9, r8
    r9 = t62;

    // 0x180d7efb6: mov rcx, r9
    rcx = v7163;

    // 0x180d7efb9: shr rcx, 0x3c
    rcx = t63;

    // 0x180d7efbd: mov rax, r9
    rax = v7163;

    // 0x180d7efc0: shr rax, 0x20
    rax = t64;

    // 0x180d7efc4: shr rax, cl
    rax = t65;

    // 0x180d7efc7: xor rsi, rdi
    rsi = t66;

    // 0x180d7efca: imul rsi, rdx
    rsi = t67;

    // 0x180d7efce: xor rax, r9
    rax = t68;

    // 0x180d7efd1: imul rax, r8
    rax = t69;

    // 0x180d7efd5: xor rsi, rax
    rsi = t70;

    // 0x180d7efe2: add rdx, rsi
    rdx = t71;

    // 0x180d7efef: mov rdi, rbx
    rdi = v7154;

    // 0x180d7eff2: xor rdi, rsi
    rdi = t72;

    // 0x180d7eff5: imul rdi, rsi
    rdi = t73;

    // 0x180d7eff9: mov rcx, rdi
    rcx = v7242;

    // 0x180d7effc: shr rcx, 0x3c
    rcx = t74;

    // 0x180d7f000: mov r8, rdi
    r8 = v7242;

    // 0x180d7f003: shr r8, 0x20
    r8 = t75;

    // 0x180d7f007: shr r8, cl
    r8 = t76;

    // 0x180d7f00a: xor r8, rdi
    r8 = t77;

    // 0x180d7f00d: imul r8, rsi
    r8 = t78;

    // 0x180d7f011: xor r8, rax
    r8 = t79;

    // 0x180d7f01e: xor rdi, r8
    rdi = t80;

    // 0x180d7f02b: mov r8, rbx
    r8 = v7154;

    // 0x180d7f02e: xor r8, rsi
    r8 = t81;

    // 0x180d7f031: imul r8, rsi
    r8 = t82;

    // 0x180d7f035: mov rcx, r8
    rcx = v7309;

    // 0x180d7f038: shr rcx, 0x3c
    rcx = t83;

    // 0x180d7f03c: mov r9, r8
    r9 = v7309;

    // 0x180d7f03f: shr r9, 0x20
    r9 = t84;

    // 0x180d7f043: shr r9, cl
    r9 = t85;

    // 0x180d7f046: xor r9, r8
    r9 = t86;

    // 0x180d7f049: imul r9, rsi
    r9 = t87;

    // 0x180d7f04d: xor r9, rax
    r9 = t88;

    // 0x180d7f05a: xor rcx, r9
    rcx = t89;

    // 0x180d7f05f: or rcx, rdi
    rcx = t90;

    // 0x180d7f062: sete sil
    rsi = t91;

    // 0x180d7f070: mov r8, rbx
    r8 = v7154;

    // 0x180d7f073: xor r8, rdi
    r8 = t92;

    // 0x180d7f076: imul r8, rdi
    r8 = t93;

    // 0x180d7f07a: mov rcx, r8
    rcx = v7392;

    // 0x180d7f07d: shr rcx, 0x3c
    rcx = t94;

    // 0x180d7f081: mov r10, r8
    r10 = v7392;

    // 0x180d7f084: shr r10, 0x20
    r10 = t95;

    // 0x180d7f088: shr r10, cl
    r10 = t96;

    // 0x180d7f08b: xor r10, r8
    r10 = t97;

    // 0x180d7f08e: imul r10, rdi
    r10 = t98;

    // 0x180d7f092: xor r10, rax
    r10 = t99;

    // 0x180d7f0a5: sete r11b
    r11 = t100;

    // 0x180d7f0a9: and r11d, esi
    r11 = t101;

    // 0x180d7f0ac: imul r11, rdx
    r11 = t102;

    // 0x180d7f0e3: mov rsi, rbx
    rsi = v7154;

    // 0x180d7f0e6: xor rsi, rdx
    rsi = t103;

    // 0x180d7f0e9: imul rsi, rdx
    rsi = t104;

    // 0x180d7f0ed: mov rcx, rsi
    rcx = v7530;

    // 0x180d7f0f0: shr rcx, 0x3c
    rcx = t105;

    // 0x180d7f0f4: mov rax, rsi
    rax = v7530;

    // 0x180d7f0f7: shr rax, 0x20
    rax = t106;

    // 0x180d7f0fb: shr rax, cl
    rax = t107;

    // 0x180d7f0fe: xor rax, rsi
    rax = t108;

    // 0x180d7f10b: mov r10, rbx
    r10 = v7154;

    // 0x180d7f10e: mov r13, rbx
    r13 = v7154;

    // 0x180d7f111: xor r10, r8
    r10 = t109;

    // 0x180d7f114: imul r10, r8
    r10 = t110;

    // 0x180d7f118: mov rcx, r10
    rcx = v7579;

    // 0x180d7f11b: shr rcx, 0x3c
    rcx = t111;

    // 0x180d7f11f: mov rsi, r10
    rsi = v7579;

    // 0x180d7f122: shr rsi, 0x20
    rsi = t112;

    // 0x180d7f126: shr rsi, cl
    rsi = t113;

    // 0x180d7f129: imul rax, rdx
    rax = t114;

    // 0x180d7f12d: xor rsi, r10
    rsi = t115;

    // 0x180d7f130: imul rsi, r8
    rsi = t116;

    // 0x180d7f134: xor rsi, rax
    rsi = t117;

    // 0x180d7f141: mov r8, rbx
    r8 = v7154;

    // 0x180d7f144: xor r8, rdx
    r8 = t118;

    // 0x180d7f147: imul r8, rdx
    r8 = t119;

    // 0x180d7f14b: mov rcx, r8
    rcx = v7641;

    // 0x180d7f14e: shr rcx, 0x3c
    rcx = t120;

    // 0x180d7f152: mov r10, r8
    r10 = v7641;

    // 0x180d7f155: shr r10, 0x20
    r10 = t121;

    // 0x180d7f159: shr r10, cl
    r10 = t122;

    // 0x180d7f166: xor rcx, rsi
    rcx = t123;

    // 0x180d7f169: xor r10, r8
    r10 = t124;

    // 0x180d7f16c: imul r10, rdx
    r10 = t125;

    // 0x180d7f170: xor r10, rax
    r10 = t126;

    // 0x180d7f17d: xor rdx, r10
    rdx = t127;

    // 0x180d7f196: sub r9, r11
    r9 = t128;

    // 0x180d7f199: add r9, 0x4080d
    r9 = t129;

    // 0x180d7f1a0: imul r9, rsi
    r9 = v7736;

    // 0x180d7f1a4: or rdx, rcx
    rdx = t130;

    // 0x180d7f1a7: sete dl
    rdx = t131;

    // 0x180d7f1b4: mov r10, rbx
    r10 = v7154;

    // 0x180d7f1b7: xor r10, rsi
    r10 = t132;

    // 0x180d7f1ba: imul r10, rsi
    r10 = t133;

    // 0x180d7f1be: mov rcx, r10
    rcx = v7768;

    // 0x180d7f1c1: shr rcx, 0x3c
    rcx = t134;

    // 0x180d7f1c5: mov rbx, r10
    rbx = v7768;

    // 0x180d7f1c8: shr rbx, 0x20
    rbx = t135;

    // 0x180d7f1cc: shr rbx, cl
    rbx = t136;

    // 0x180d7f1cf: xor rbx, r10
    rbx = t137;

    // 0x180d7f1d2: imul rbx, rsi
    rbx = t138;

    // 0x180d7f1d6: and dil, dl
    rdi = t139;

    // 0x180d7f1d9: xor rbx, rax
    rbx = t140;

    // 0x180d7f1eb: sete dl
    rdx = t141;

    // 0x180d7f1ee: mov r8, rdx
    r8 = v7839;

    // 0x180d7f1fb: mov rsi, r13
    rsi = v7570;

    // 0x180d7f1fe: xor rsi, rdx
    rsi = t142;

    // 0x180d7f201: imul rsi, rdx
    rsi = t143;

    // 0x180d7f205: mov rcx, rsi
    rcx = v7854;

    // 0x180d7f208: shr rcx, 0x3c
    rcx = t144;

    // 0x180d7f20c: mov r10, rsi
    r10 = v7854;

    // 0x180d7f20f: shr r10, 0x20
    r10 = t145;

    // 0x180d7f213: shr r10, cl
    r10 = t146;

    // 0x180d7f216: movzx ecx, dil
    rcx = t147;

    // 0x180d7f21a: and r8d, ecx
    r8 = t148;

    // 0x180d7f21d: mov r12, r8
    r12 = v7888;

    // 0x180d7f224: xor r10, rsi
    r10 = t149;

    // 0x180d7f227: imul r10, rdx
    r10 = t150;

    // 0x180d7f22b: xor r10, rax
    r10 = t151;

    // 0x180d7f235: mov rax, qword ptr [rbp - 0xc8]
    rax = v6452;

    // 0x180d7f23c: add rax, r11
    rax = t152;

    // 0x180d7f246: add r11, r9
    r11 = t153;

    // 0x180d7f249: mov rdx, r10
    rdx = v7919;

    // 0x180d7f24c: sub rdx, r11
    rdx = t154;

    // 0x180d7f26b: mov rdi, r14
    rdi = v7978;

    // 0x180d7f26e: xor rdi, rsi
    rdi = v7982;

    // 0x180d7f275: mov rcx, rdi
    rcx = v7993;

    // 0x180d7f27c: mov rax, rdi
    rax = v7993;

    // 0x180d7f290: add rbx, rdx
    rbx = t155;

    // 0x180d7f2a4: mov rsi, r14
    rsi = v7978;

    // 0x180d7f2a7: xor rsi, rdx
    rsi = v8043;

    // 0x180d7f2ae: mov rcx, rsi
    rcx = v8054;

    // 0x180d7f2b5: mov rdi, rsi
    rdi = v8054;

    // 0x180d7f2bc: shr rdi, cl
    rdi = v8069;

    // 0x180d7f2d6: mov r8, rcx
    r8 = v8103;

    // 0x180d7f2ea: mov rsi, r14
    rsi = v7978;

    // 0x180d7f2ed: xor rsi, rdx
    rsi = v8123;

    // 0x180d7f2f4: mov rcx, rsi
    rcx = v8134;

    // 0x180d7f2fb: mov rdi, rsi
    rdi = v8134;

    // 0x180d7f323: imul rbx, r12
    rbx = t156;

    // 0x180d7f331: add r11, rbx
    r11 = t157;

    // 0x180d7f33e: sub r10, r11
    r10 = t158;

    // 0x180d7f348: imul r10, rcx
    r10 = v8226;

    // 0x180d7f34c: mov rcx, r8
    rcx = v8110;

    // 0x180d7f35f: mov rdi, r14
    rdi = v7978;

    // 0x180d7f369: xor rdi, r8
    rdi = v8262;

    // 0x180d7f370: mov rcx, rdi
    rcx = v8284;

    // 0x180d7f377: mov r15, rdi
    r15 = v8284;

    // 0x180d7f3a7: mov r8, rcx
    r8 = v8365;

    // 0x180d7f3b4: xor r14, rdi
    r14 = v8369;

    // 0x180d7f3bb: mov rcx, r14
    rcx = v8378;

    // 0x180d7f3c2: mov rsi, r14
    rsi = v8378;

    // 0x180d7f3e0: sub rsi, r11
    rsi = t159;

    // 0x180d7f3e3: sub rsi, r10
    rsi = t160;

    // 0x180d7f3f0: mov r15, r13
    r15 = v7570;

    // 0x180d7f3f3: xor r15, r14
    r15 = t161;

    // 0x180d7f3f6: imul r15, r14
    r15 = t162;

    // 0x180d7f3fa: mov rcx, r15
    rcx = v8472;

    // 0x180d7f3fd: shr rcx, 0x3c
    rcx = t163;

    // 0x180d7f401: mov rdx, r15
    rdx = v8472;

    // 0x180d7f404: shr rdx, 0x20
    rdx = t164;

    // 0x180d7f408: shr rdx, cl
    rdx = t165;

    // 0x180d7f415: add rdi, rsi
    rdi = t166;

    // 0x180d7f41c: lea rax, [r10 + rdi]
    rax = v8247;

    // 0x180d7f431: sub rsi, r11
    rsi = t167;

    // 0x180d7f434: sub rsi, rax
    rsi = t168;

    // 0x180d7f437: xor rdx, r15
    rdx = t169;

    // 0x180d7f43a: imul rdx, r14
    rdx = t170;

    // 0x180d7f448: mov r12, r13
    r12 = v7570;

    // 0x180d7f44b: xor r12, r15
    r12 = t171;

    // 0x180d7f44e: imul r12, r15
    r12 = t172;

    // 0x180d7f452: mov rcx, r12
    rcx = v8568;

    // 0x180d7f455: shr rcx, 0x3c
    rcx = t173;

    // 0x180d7f459: mov r14, r12
    r14 = v8568;

    // 0x180d7f45c: shr r14, 0x20
    r14 = t174;

    // 0x180d7f460: shr r14, cl
    r14 = t175;

    // 0x180d7f463: xor r14, r12
    r14 = t176;

    // 0x180d7f466: imul r14, r15
    r14 = t177;

    // 0x180d7f46a: xor r14, rdx
    r14 = t178;

    // 0x180d7f477: mov r12, r13
    r12 = v7570;

    // 0x180d7f47a: mov r8, r13
    r8 = v7570;

    // 0x180d7f47d: xor r12, r15
    r12 = t179;

    // 0x180d7f480: imul r12, r15
    r12 = t180;

    // 0x180d7f484: mov rcx, r12
    rcx = v8628;

    // 0x180d7f487: shr rcx, 0x3c
    rcx = t181;

    // 0x180d7f48b: mov r13, r12
    r13 = v8628;

    // 0x180d7f48e: shr r13, 0x20
    r13 = t182;

    // 0x180d7f492: shr r13, cl
    r13 = t183;

    // 0x180d7f49f: xor rcx, r14
    rcx = t184;

    // 0x180d7f4a2: xor r13, r12
    r13 = t185;

    // 0x180d7f4a5: imul r13, r15
    r13 = t186;

    // 0x180d7f4a9: xor r13, rdx
    r13 = t187;

    // 0x180d7f4b6: xor r14, r13
    r14 = t188;

    // 0x180d7f4b9: mov rax, qword ptr [rbp - 0x20]
    rax = v6026;

    // 0x180d7f4d5: or r14, rcx
    r14 = t189;

    // 0x180d7f4d8: sete r15b
    r15 = t190;

    // 0x180d7f4e6: mov r12, r8
    r12 = v8619;

    // 0x180d7f4e9: xor r12, r14
    r12 = t191;

    // 0x180d7f4ec: imul r12, r14
    r12 = t192;

    // 0x180d7f4f0: mov rcx, r12
    rcx = v8743;

    // 0x180d7f4f3: shr rcx, 0x3c
    rcx = t193;

    // 0x180d7f4f7: mov r13, r12
    r13 = v8743;

    // 0x180d7f4fa: shr r13, 0x20
    r13 = t194;

    // 0x180d7f4fe: shr r13, cl
    r13 = t195;

    // 0x180d7f501: xor r13, r12
    r13 = t196;

    // 0x180d7f504: imul r13, r14
    r13 = t197;

    // 0x180d7f50b: xor r13, rdx
    r13 = t198;

    // 0x180d7f51e: mov rax, qword ptr [rbp - 0x38]
    rax = v6434;

    // 0x180d7f522: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6613;

    // 0x180d7f531: mov rax, qword ptr [rbp - 0x28]
    rax = v6942;

    // 0x180d7f535: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6970;

    // 0x180d7f544: sete r14b
    r14 = t199;

    // 0x180d7f548: mov r12, r14
    r12 = v8848;

    // 0x180d7f555: mov rax, r8
    rax = v8619;

    // 0x180d7f558: xor rax, r14
    rax = t200;

    // 0x180d7f55b: imul rax, r14
    rax = t201;

    // 0x180d7f55f: mov rcx, rax
    rcx = v8863;

    // 0x180d7f562: shr rcx, 0x3c
    rcx = t202;

    // 0x180d7f566: mov r13, rax
    r13 = v8863;

    // 0x180d7f569: shr r13, 0x20
    r13 = t203;

    // 0x180d7f56d: shr r13, cl
    r13 = t204;

    // 0x180d7f577: xor r13, rax
    r13 = t205;

    // 0x180d7f57a: imul r13, r14
    r13 = t206;

    // 0x180d7f57e: xor r13, rdx
    r13 = t207;

    // 0x180d7f581: sub r13, r11
    r13 = t208;

    // 0x180d7f584: sub r13, r10
    r13 = t209;

    // 0x180d7f587: sub r13, rdi
    r13 = v8927;

    // 0x180d7f58a: sub r13, rsi
    r13 = v8935;

    // 0x180d7f597: add rax, r13
    rax = t210;

    // 0x180d7f59a: add r9, qword ptr [rbp - 0xb8]
    r9 = t211;

    // 0x180d7f5a1: add r9, rbx
    r9 = t212;

    // 0x180d7f5a4: add r9, qword ptr [rbp - 0xe0]
    r9 = t213;

    // 0x180d7f5ab: add r9, rsi
    r9 = v8977;

    // 0x180d7f5b8: add rcx, r9
    rcx = t214;

    // 0x180d7f5bf: add rcx, rax
    rcx = v8995;

    // 0x180d7f5c6: mov rax, qword ptr [rbp - 0x120]
    rax = v7065;

    // 0x180d7f5cd: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7093;

    // 0x180d7f5d8: mov ecx, r8d
    rcx = t215;

    // 0x180d7f5df: mov rax, qword ptr [rbp - 0x128]
    rax = v6801;

    // 0x180d7f5e6: add rax, rcx
    rax = t216;

    // 0x180d7f5e9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7708;

    // 0x180d7f5f0: imul rax, rcx
    rax = v9048;

    // 0x180d7f5f4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6662;

    // 0x180d7f5f8: add rsi, qword ptr [rbp - 0xd8]
    rsi = t217;

    // 0x180d7f5ff: sub rsi, rax
    rsi = t218;

    // 0x180d7f60c: add rsi, rdx
    rsi = t219;

    // 0x180d7f60f: mov r9, qword ptr [rbp - 0x48]
    r9 = v6820;

    // 0x180d7f613: sub r9, rax
    r9 = t220;

    // 0x180d7f616: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6013;

    // 0x180d7f61d: mov r8, qword ptr [rbp - 0x50]
    r8 = v6632;

    // 0x180d7f624: add r8, rax
    r8 = t221;

    // 0x180d7f627: mov rdi, qword ptr [rbp - 8]
    rdi = v7888;

    // 0x180d7f62b: mov rax, rdi
    rax = v9120;

    // 0x180d7f62e: imul rax, rsi
    rax = t222;

    // 0x180d7f632: sub r9, rax
    r9 = t223;

    // 0x180d7f635: sub rsi, rax
    rsi = t224;

    // 0x180d7f638: add r8, rax
    r8 = t225;

    // 0x180d7f63b: mov rax, r9
    rax = v9128;

    // 0x180d7f63e: mov r11, qword ptr [rbp - 0x78]
    r11 = v8234;

    // 0x180d7f642: imul rax, r11
    rax = v9152;

    // 0x180d7f646: sub rsi, rax
    rsi = t226;

    // 0x180d7f649: add r8, rax
    r8 = t227;

    // 0x180d7f656: add rbx, r8
    rbx = t228;

    // 0x180d7f659: mov rax, r12
    rax = v8894;

    // 0x180d7f660: mov r10, qword ptr [rbp - 0x98]
    r10 = v8706;

    // 0x180d7f667: or rax, r10
    rax = v9199;

    // 0x180d7f66e: mov r9, qword ptr [rbp - 0x10]
    r9 = v8409;

    // 0x180d7f672: or rax, r9
    rax = v9219;

    // 0x180d7f679: mov r15, rax
    r15 = v9221;

    // 0x180d7f680: add rbx, rsi
    rbx = v9178;

    // 0x180d7f691: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6720;

    // 0x180d7f695: add rsi, rax
    rsi = t229;

    // 0x180d7f698: mov r8, rdi
    r8 = v9120;

    // 0x180d7f69b: mov rbx, rdi
    rbx = v9120;

    // 0x180d7f69e: or r8, rcx
    r8 = t230;

    // 0x180d7f6a5: mov rcx, r8
    rcx = v9280;

    // 0x180d7f6a8: imul rcx, rsi
    rcx = t231;

    // 0x180d7f6ac: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6701;

    // 0x180d7f6b0: add rdi, qword ptr [rbp - 0xd0]
    rdi = t232;

    // 0x180d7f6b7: sub rdi, rcx
    rdi = t233;

    // 0x180d7f6ba: add rdi, rax
    rdi = t234;

    // 0x180d7f6bd: sub rsi, rcx
    rsi = t235;

    // 0x180d7f6c0: mov rax, qword ptr [rbp - 0x68]
    rax = v6683;

    // 0x180d7f6c7: add rax, rcx
    rax = t236;

    // 0x180d7f6ca: imul rdi, r11
    rdi = v9322;

    // 0x180d7f6ce: sub rsi, rdi
    rsi = t237;

    // 0x180d7f6d1: add rax, rdi
    rax = t238;

    // 0x180d7f6de: add rcx, rax
    rcx = t239;

    // 0x180d7f6e5: add rcx, rsi
    rcx = v9378;

    // 0x180d7f6ec: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6026;

    // 0x180d7f6f4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6543;

    // 0x180d7f6fb: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6478;

    // 0x180d7f6ff: sub rdi, rdx
    rdi = v9417;

    // 0x180d7f70c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7487;

    // 0x180d7f710: or rcx, rax
    rcx = v9429;

    // 0x180d7f717: mov rax, rcx
    rax = v9449;

    // 0x180d7f71a: or rax, rbx
    rax = v9278;

    // 0x180d7f71d: imul rax, rdi
    rax = t240;

    // 0x180d7f721: lea rcx, [rdx + rax]
    rcx = v9476;

    // 0x180d7f725: mov r15, qword ptr [rbp - 0xe8]
    r15 = v8818;

    // 0x180d7f72c: sub r15, rcx
    r15 = t241;

    // 0x180d7f72f: imul r15, r11
    r15 = v9484;

    // 0x180d7f733: add rax, r15
    rax = t242;

    // 0x180d7f736: mov rdx, rdi
    rdx = v9419;

    // 0x180d7f739: sub rdx, rax
    rdx = t243;

    // 0x180d7f73c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v6504;

    // 0x180d7f743: mov rax, rdi
    rax = v9514;

    // 0x180d7f746: sub rax, rcx
    rax = t244;

    // 0x180d7f749: sub rax, r15
    rax = t245;

    // 0x180d7f74c: add r15, rcx
    r15 = t246;

    // 0x180d7f74f: mov rcx, rdx
    rcx = v9506;

    // 0x180d7f756: sub rax, rcx
    rax = v9526;

    // 0x180d7f759: sub rdx, rcx
    rdx = v9506;

    // 0x180d7f75c: add r15, rcx
    r15 = v9534;

    // 0x180d7f763: mov rcx, rdx
    rcx = v9556;

    // 0x180d7f766: sub rcx, rax
    rcx = v9576;

    // 0x180d7f769: add r15, rax
    r15 = v9564;

    // 0x180d7f770: add r15, rcx
    r15 = v9586;

    // 0x180d7f78d: add r14, r10
    r14 = v9617;

    // 0x180d7f794: mov eax, edi
    rax = t247;

    // 0x180d7f796: and eax, 0x347436
    rax = t248;

    // 0x180d7f79b: add eax, eax
    rax = t249;

    // 0x180d7f7a2: lea esi, [rdi + rcx]
    rsi = t250;

    // 0x180d7f7aa: and esi, edx
    rsi = t251;

    // 0x180d7f7ac: neg eax
    rax = t252;

    // 0x180d7f7ae: lea r14d, [rdi + rax]
    r14 = t253;

    // 0x180d7f7b2: add r14d, 0x1347436
    r14 = t254;

    // 0x180d7f7b9: mov r9, rdi
    r9 = v9514;

    // 0x180d7f7bc: and r14d, edx
    r14 = t255;

    // 0x180d7f7c5: mov rdx, rdi
    rdx = v9514;

    // 0x180d7f7c8: shr rdx, 0x19
    rdx = t256;

    // 0x180d7f7cc: mov rbx, rdi
    rbx = v9514;

    // 0x180d7f7cf: shr rbx, 0x18
    rbx = t257;

    // 0x180d7f7d3: and ebx, 0xcb1569
    rbx = t258;

    // 0x180d7f7de: setb r8b
    r8 = t259;

    // 0x180d7f7e7: seta dil
    rdi = t260;

    // 0x180d7f7eb: add edx, r8d
    rdx = t261;

    // 0x180d7f7f4: lea eax, [rdx + r13]
    rax = t262;

    // 0x180d7f7f8: mov esi, eax
    rsi = t262;

    // 0x180d7f7fa: and esi, r11d
    rsi = t263;

    // 0x180d7f7fd: sub eax, ebx
    rax = t264;

    // 0x180d7f7ff: sub eax, edi
    rax = t265;

    // 0x180d7f801: and r11d, eax
    r11 = t266;

    // 0x180d7f804: shl rax, 0x19
    rax = t267;

    // 0x180d7f808: or r14, rax
    r14 = t268;

    // 0x180d7f80b: mov rcx, r9
    rcx = v9700;

    // 0x180d7f80e: shr r9, 0x32
    r9 = t269;

    // 0x180d7f812: shr rcx, 0x31
    rcx = t270;

    // 0x180d7f816: and ecx, 0x3225
    rcx = t271;

    // 0x180d7f821: setb al
    rax = t272;

    // 0x180d7f82d: sete r13b
    r13 = t273;

    // 0x180d7f831: and r13d, r8d
    r13 = t274;

    // 0x180d7f834: or r13d, eax
    r13 = t275;

    // 0x180d7f837: add ebx, edi
    rbx = t276;

    // 0x180d7f839: neg ebx
    rbx = t277;

    // 0x180d7f843: sete al
    rax = t278;

    // 0x180d7f846: and eax, edi
    rax = t279;

    // 0x180d7f84d: seta dl
    rdx = t280;

    // 0x180d7f850: or edx, eax
    rdx = t281;

    // 0x180d7f852: add edx, ecx
    rdx = t282;

    // 0x180d7f854: add r13d, r9d
    r13 = t283;

    // 0x180d7f857: sub r13d, edx
    r13 = t284;

    // 0x180d7f864: and r14, rax
    r14 = t285;

    // 0x180d7f867: add r13d, 0x3912
    r13 = t286;

    // 0x180d7f86e: shl r13, 0x32
    r13 = t287;

    // 0x180d7f872: or r14, r13
    r14 = t288;

    // 0x180d7f875: lea rcx, [r10 + r14]
    rcx = t289;

    // 0x180d7f879: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7708;

    // 0x180d7f880: imul rcx, r11
    rcx = v10035;

    // 0x180d7f884: add r12, rcx
    r12 = t290;

    // 0x180d7f887: mov rdi, qword ptr [rbp - 0x140]
    rdi = v6491;

    // 0x180d7f88e: sub rdi, r12
    rdi = t291;

    // 0x180d7f89b: add rdi, rax
    rdi = t292;

    // 0x180d7f89e: mov rax, qword ptr [rbp - 8]
    rax = v7888;

    // 0x180d7f8a2: imul rax, rdi
    rax = t293;

    // 0x180d7f8a6: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9625;

    // 0x180d7f8aa: sub rsi, rax
    rsi = t294;

    // 0x180d7f8ad: sub rsi, rcx
    rsi = t295;

    // 0x180d7f8b0: imul rsi, qword ptr [rbp - 0x78]
    rsi = v10087;

    // 0x180d7f8b5: sub rdi, rax
    rdi = t296;

    // 0x180d7f8b8: sub rdi, rsi
    rdi = t297;

    // 0x180d7f8bb: add r10, qword ptr [rbp - 0xc0]
    r10 = t298;

    // 0x180d7f8c2: sub r10, rax
    r10 = t299;

    // 0x180d7f8c5: sub r10, rcx
    r10 = t300;

    // 0x180d7f8c8: mov rcx, rdi
    rcx = v10107;

    // 0x180d7f8cb: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8409;

    // 0x180d7f8d3: sub r10, rcx
    r10 = v10131;

    // 0x180d7f8d6: sub r10, rsi
    r10 = t301;

    // 0x180d7f8e1: add rax, r12
    rax = t302;

    // 0x180d7f8e4: add rax, rsi
    rax = t303;

    // 0x180d7f8e7: sub rdi, rcx
    rdi = v10107;

    // 0x180d7f8ea: add rax, rcx
    rax = v10175;

    // 0x180d7f8ed: sub rdi, r10
    rdi = v10183;

    // 0x180d7f8f0: add rax, r10
    rax = v10191;

    // 0x180d7f8fd: add rcx, rax
    rcx = t304;

    // 0x180d7f900: mov r9, qword ptr [rbp - 0x28]
    r9 = v8894;

    // 0x180d7f908: add rcx, rdi
    rcx = v10217;

    // 0x180d7f90b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8835;

    // 0x180d7f90f: mov r10, qword ptr [rbp - 0xb0]
    r10 = v6504;

    // 0x180d7f916: sub r10, rdi
    r10 = v10241;

    // 0x180d7f919: mov rdx, qword ptr [rbp - 0x158]
    rdx = v6254;

    // 0x180d7f920: mov rax, rdx
    rax = v10251;

    // 0x180d7f923: mov rsi, qword ptr [rbp - 0x70]
    rsi = v9429;

    // 0x180d7f927: or rax, rsi
    rax = v10255;

    // 0x180d7f92a: mov r8, qword ptr [rbp - 0x40]
    r8 = v9221;

    // 0x180d7f92e: or r8, rax
    r8 = v10257;

    // 0x180d7f935: add r8, rdi
    r8 = v10239;

    // 0x180d7f938: mov r10, r8
    r10 = v10277;

    // 0x180d7f93b: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8347;

    // 0x180d7f950: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5666;

    // 0x180d7f957: mov r8, qword ptr [rbp - 0x18]
    r8 = v9007;

    // 0x180d7f95e: mov r8, qword ptr [rbp - 0x48]
    r8 = v9245;

    // 0x180d7f966: mov r8, qword ptr [rbp - 0x68]
    r8 = v9390;

    // 0x180d7f980: mov r8, rdi
    r8 = v10303;

    // 0x180d7f983: setne cl
    rcx = t305;

    // 0x180d7f986: or cl, dl
    rcx = t305;

    // 0x180d7f99f: mov r13, qword ptr [rbp - 0x50]
    r13 = v9201;

    // 0x180d7f9a3: or rax, r13
    rax = v10403;

    // 0x180d7f9aa: add rcx, qword ptr [rbp - 0x160]
    rcx = v6030;

    // 0x180d7f9c9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8234;

    // 0x180d7f9cd: mov r12, rdi
    r12 = v10445;

    // 0x180d7f9d3: mov r15, r11
    r15 = v10037;

    // 0x180d7f9d6: mov rcx, qword ptr [rbp - 8]
    rcx = v7888;

    // 0x180d7f9da: or r12, rcx
    r12 = t306;

    // 0x180d7f9dd: or r12, r13
    r12 = v10460;

    // 0x180d7f9e0: or r12, rbx
    r12 = v10467;

    // 0x180d7f9e3: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6780;

    // 0x180d7f9ea: imul rdx, r12
    rdx = t307;

    // 0x180d7f9ee: add rdx, rax
    rdx = t308;

    // 0x180d7f9f8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v9449;

    // 0x180d7f9fc: or rdx, rdi
    rdx = v10445;

    // 0x180d7f9ff: mov r10, rdi
    r10 = v10445;

    // 0x180d7fa02: or rdx, rcx
    rdx = t309;

    // 0x180d7fa05: or rdx, r13
    rdx = v10517;

    // 0x180d7fa08: or rdx, rbx
    rdx = v10524;

    // 0x180d7fa0b: mov rdi, rdx
    rdi = v10531;

    // 0x180d7fa0e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6517;

    // 0x180d7fa15: sub rdx, r14
    rdx = t310;

    // 0x180d7fa18: imul rdx, rdi
    rdx = t311;

    // 0x180d7fa1c: add rdx, r14
    rdx = t312;

    // 0x180d7fa26: mov rdx, qword ptr [rbp - 0x178]
    rdx = v6199;

    // 0x180d7fa2d: or rdx, rsi
    rdx = v10573;

    // 0x180d7fa30: or rdx, r9
    rdx = v10575;

    // 0x180d7fa33: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6530;

    // 0x180d7fa3a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v9033;

    // 0x180d7fa3e: sub rsi, rcx
    rsi = t313;

    // 0x180d7fa41: imul rdx, rsi
    rdx = v10593;

    // 0x180d7fa45: add rdx, rcx
    rdx = t314;

    // 0x180d7fa4f: mov rcx, r8
    rcx = v10377;

    // 0x180d7fa5c: imul rsi, r11
    rsi = v10626;

    // 0x180d7fa6a: imul r15, rdx
    r15 = v10632;

    // 0x180d7fa7b: imul rdi, qword ptr [rbp - 8]
    rdi = t315;

    // 0x180d7fa80: sub r15, rdi
    r15 = t316;

    // 0x180d7fa8d: add r8, r15
    r8 = t317;

    // 0x180d7fa90: imul r8, r10
    r8 = v10662;

    // 0x180d7fa94: sub r15, r8
    r15 = t318;

    // 0x180d7faa1: add r9, r15
    r9 = t319;

    // 0x180d7faa8: mov rdx, rbx
    rdx = v10141;

    // 0x180d7faab: or rdx, r10
    rdx = v10515;

    // 0x180d7faae: mov r10, qword ptr [rbp - 0x168]
    r10 = v6761;

    // 0x180d7fab5: mov rbx, qword ptr [rbp - 0x130]
    rbx = v7978;

    // 0x180d7fabc: add rbx, r10
    rbx = v10705;

    // 0x180d7fabf: mov r11, qword ptr [rbp - 0x90]
    r11 = v6543;

    // 0x180d7fac6: add r10, r11
    r10 = v10705;

    // 0x180d7fac9: mov r14, qword ptr [rbp - 0x58]
    r14 = v9280;

    // 0x180d7facd: imul r14, r10
    r14 = t320;

    // 0x180d7fad1: sub rbx, r14
    rbx = t321;

    // 0x180d7fad4: imul rbx, rdx
    rbx = v10733;

    // 0x180d7fad8: sub r10, r14
    r10 = t322;

    // 0x180d7fadb: add r14, rax
    r14 = t323;

    // 0x180d7fade: sub r10, rbx
    r10 = t324;

    // 0x180d7fae1: add r14, rbx
    r14 = t325;

    // 0x180d7fae8: add r14, r10
    r14 = v10769;

    // 0x180d7fafc: mov r10, qword ptr [rbp - 0x20]
    r10 = v6026;

    // 0x180d7fb30: xor r11, rdx
    r11 = v10813;

    // 0x180d7fb33: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v6556;

    // 0x180d7fb3a: sub rdx, r11
    rdx = t326;

    // 0x180d7fb3d: imul rdx, r12
    rdx = t327;

    // 0x180d7fb41: add rdx, r11
    rdx = t328;

    // 0x180d7fb44: mov rbx, rcx
    rbx = v10624;

    // 0x180d7fb4e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6465;

    // 0x180d7fb55: mov r10, qword ptr [rbp - 0x180]
    r10 = v6569;

    // 0x180d7fb5c: sub r10, rdx
    r10 = t329;

    // 0x180d7fb5f: imul r10, r12
    r10 = t330;

    // 0x180d7fb63: add r10, rdx
    r10 = t331;

    // 0x180d7fb6d: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6452;

    // 0x180d7fb84: add rcx, qword ptr [rbp - 0x138]
    rcx = t332;

    // 0x180d7fb8b: imul rcx, qword ptr [rbp - 8]
    rcx = t333;

    // 0x180d7fb9d: add rdx, rcx
    rdx = t334;

    // 0x180d7fbb1: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6378;

    // 0x180d7fbbb: add rax, qword ptr [rbp - 0xb8]
    rax = t335;

    // 0x180d7fbc9: mov r12, rbx
    r12 = v10880;

    // 0x180d7fbcc: sub r15, r9
    r15 = v10674;

    // 0x180d7fbd9: add rax, r15
    rax = t336;

    // 0x180d7fbe3: add rsi, rdi
    rsi = t337;

    // 0x180d7fbe6: add rsi, r8
    rsi = t338;

    // 0x180d7fbe9: add rsi, r9
    rsi = v11060;

    // 0x180d7fbec: add rsi, rax
    rsi = v11068;

    // 0x180d7fbf9: add rax, rsi
    rax = t339;

    // 0x180d7fbfc: add rax, qword ptr [rbp - 0x18]
    rax = t340;

    // 0x180d7fc07: pop rbp
    rbp = v5986;

    // 0x1803946d4: mov rsp, r12
    rsp = v11020;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10318;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10331;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9598;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10231;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10285;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10487;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v10554;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10605;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v10781;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10872;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v10909;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18000fb79: mov r11, rdx
    r11 = v11144;

    // 0x18000fb7c: mov r9, rcx
    r9 = v11142;

    // 0x18000fb89: mov rdx, r8
    rdx = v11134;

    // 0x18000fb8c: imul rdx, rax
    rdx = t341;

    // 0x18000fb90: mov r10, rdx
    r10 = v11250;

    // 0x18000fb93: shr r10, 0x20
    r10 = t342;

    // 0x18000fb97: mov rcx, rdx
    rcx = v11250;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t343;

    // 0x18000fb9e: shr r10, cl
    r10 = t344;

    // 0x18000fba1: xor r10, rdx
    r10 = t345;

    // 0x18000fba4: imul r10, rax
    r10 = t346;

    // 0x18000fba8: xor r10, r8
    r10 = t347;

    // 0x18000fbb5: imul rax, r10
    rax = t348;

    // 0x18000fbc3: xor rcx, rax
    rcx = t349;

    // 0x18000fbd0: imul rax, r10
    rax = t350;

    // 0x18000fbde: xor r8, rax
    r8 = t351;

    // 0x18000fbeb: imul rax, r10
    rax = t352;

    // 0x18000fbf9: xor rsi, rax
    rsi = t353;

    // 0x18000fbfc: mov r10, rcx
    r10 = v11305;

    // 0x18000fc04: mov rax, r10
    rax = v11342;

    // 0x18000fc07: mul r9
    rax = t354;
    rdx = t355;

    // 0x18000fc0a: div r11
    rax = t356;
    rdx = t357;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t358;
    *(uint8_t*)0x7fff001fee4e = t359;
    *(uint8_t*)0x7fff001fee4d = t360;
    *(uint8_t*)0x7fff001fee4c = t361;
    *(uint8_t*)0x7fff001fee4b = t362;
    *(uint8_t*)0x7fff001fee4a = t363;
    *(uint8_t*)0x7fff001fee49 = t364;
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
    *(uint8_t*)0x7fff001fee7f = t365;
    *(uint8_t*)0x7fff001fee7e = t366;
    *(uint8_t*)0x7fff001fee7d = t367;
    *(uint8_t*)0x7fff001fee7c = t368;
    *(uint8_t*)0x7fff001fee7b = t369;
    *(uint8_t*)0x7fff001fee7a = t370;
    *(uint8_t*)0x7fff001fee79 = t371;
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
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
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
    *(uint8_t*)0x7fff001feebf = t379;
    *(uint8_t*)0x7fff001feebe = t380;
    *(uint8_t*)0x7fff001feebd = t381;
    *(uint8_t*)0x7fff001feebc = t382;
    *(uint8_t*)0x7fff001feebb = t383;
    *(uint8_t*)0x7fff001feeba = t384;
    *(uint8_t*)0x7fff001feeb9 = t385;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t386;
    *(uint8_t*)0x7fff001feec6 = t387;
    *(uint8_t*)0x7fff001feec5 = t388;
    *(uint8_t*)0x7fff001feec4 = t389;
    *(uint8_t*)0x7fff001feec3 = t390;
    *(uint8_t*)0x7fff001feec2 = t391;
    *(uint8_t*)0x7fff001feec1 = t392;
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
    *(uint8_t*)0x7fff001feee7 = t393;
    *(uint8_t*)0x7fff001feee6 = t394;
    *(uint8_t*)0x7fff001feee5 = t395;
    *(uint8_t*)0x7fff001feee4 = t396;
    *(uint8_t*)0x7fff001feee3 = t397;
    *(uint8_t*)0x7fff001feee2 = t398;
    *(uint8_t*)0x7fff001feee1 = t399;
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
    *(uint8_t*)0x7fff001feeff = t400;
    *(uint8_t*)0x7fff001feefe = t401;
    *(uint8_t*)0x7fff001feefd = t402;
    *(uint8_t*)0x7fff001feefc = t403;
    *(uint8_t*)0x7fff001feefb = t404;
    *(uint8_t*)0x7fff001feefa = t405;
    *(uint8_t*)0x7fff001feef9 = t406;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t407;
    *(uint8_t*)0x7fff001fef0e = t408;
    *(uint8_t*)0x7fff001fef0d = t409;
    *(uint8_t*)0x7fff001fef0c = t410;
    *(uint8_t*)0x7fff001fef0b = t411;
    *(uint8_t*)0x7fff001fef0a = t412;
    *(uint8_t*)0x7fff001fef09 = t413;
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
    *(uint8_t*)0x7fff001fef37 = t414;
    *(uint8_t*)0x7fff001fef36 = t415;
    *(uint8_t*)0x7fff001fef35 = t416;
    *(uint8_t*)0x7fff001fef34 = t417;
    *(uint8_t*)0x7fff001fef33 = t418;
    *(uint8_t*)0x7fff001fef32 = t419;
    *(uint8_t*)0x7fff001fef31 = t420;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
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
    *(uint8_t*)0x7fff001fef7f = t428;
    *(uint8_t*)0x7fff001fef7e = t429;
    *(uint8_t*)0x7fff001fef7d = t430;
    *(uint8_t*)0x7fff001fef7c = t431;
    *(uint8_t*)0x7fff001fef7b = t432;
    *(uint8_t*)0x7fff001fef7a = t433;
    *(uint8_t*)0x7fff001fef79 = t434;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t435;
    *(uint8_t*)0x7fff001fefbe = t436;
    *(uint8_t*)0x7fff001fefbd = t437;
    *(uint8_t*)0x7fff001fefbc = t438;
    *(uint8_t*)0x7fff001fefbb = t439;
    *(uint8_t*)0x7fff001fefba = t440;
    *(uint8_t*)0x7fff001fefb9 = t441;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039be6b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180dfd7cf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180dfd7e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a51b95: push rbp
    *(uint8_t*)0x7fff001fee37 = t435;
    *(uint8_t*)0x7fff001fee36 = t436;
    *(uint8_t*)0x7fff001fee35 = t437;
    *(uint8_t*)0x7fff001fee34 = t438;
    *(uint8_t*)0x7fff001fee33 = t439;
    *(uint8_t*)0x7fff001fee32 = t440;
    *(uint8_t*)0x7fff001fee31 = t441;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a51ba8: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180a51bcc: cmp r11, rax
    *(bytes<0>*)<sym> = 0x6352551d8bc809f2;

    // 0x180a51cf0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xd7f142be487d3e84;

    // 0x180a51cf7: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3146;

    // 0x180a51d00: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t442;
    *(uint8_t*)0x7fff001fede6 = t443;
    *(uint8_t*)0x7fff001fede5 = t444;
    *(uint8_t*)0x7fff001fede4 = t445;
    *(uint8_t*)0x7fff001fede3 = t446;
    *(uint8_t*)0x7fff001fede2 = t447;
    *(uint8_t*)0x7fff001fede1 = t448;
    *(uint64_t*)0x7fff001fede0 = v3159;

    // 0x180a51d1f: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3176;

    // 0x180a51d28: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3200;

    // 0x180a51d37: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t449;
    *(uint8_t*)0x7fff001fedfe = t450;
    *(uint8_t*)0x7fff001fedfd = t451;
    *(uint8_t*)0x7fff001fedfc = t452;
    *(uint8_t*)0x7fff001fedfb = t453;
    *(uint8_t*)0x7fff001fedfa = t454;
    *(uint8_t*)0x7fff001fedf9 = t455;
    *(uint64_t*)0x7fff001fedf8 = v3219;

    // 0x180a51d4b: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t456;
    *(uint8_t*)0x7fff001fee2e = t457;
    *(uint8_t*)0x7fff001fee2d = t458;
    *(uint8_t*)0x7fff001fee2c = t459;
    *(uint8_t*)0x7fff001fee2b = t460;
    *(uint8_t*)0x7fff001fee2a = t461;
    *(uint8_t*)0x7fff001fee29 = t462;
    *(uint64_t*)0x7fff001fee28 = v3234;

    // 0x180a51d57: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t463;
    *(uint8_t*)0x7fff001fed8e = t464;
    *(uint8_t*)0x7fff001fed8d = t465;
    *(uint8_t*)0x7fff001fed8c = t466;
    *(uint8_t*)0x7fff001fed8b = t467;
    *(uint8_t*)0x7fff001fed8a = t468;
    *(uint8_t*)0x7fff001fed89 = t469;
    *(uint64_t*)0x7fff001fed88 = v3247;

    // 0x180a51d6e: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v3262;

    // 0x180a51d75: mov qword ptr [rsi + r13], rcx
    *(uint8_t*)0x7fff001fed6f = t470;
    *(uint8_t*)0x7fff001fed6e = t471;
    *(uint8_t*)0x7fff001fed6d = t472;
    *(uint8_t*)0x7fff001fed6c = t473;
    *(uint8_t*)0x7fff001fed6b = t474;
    *(uint8_t*)0x7fff001fed6a = t475;
    *(uint8_t*)0x7fff001fed69 = t476;
    *(uint64_t*)0x7fff001fed68 = v3260;

    // 0x180a51db0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3324;

    // 0x180a51db8: mov qword ptr [rsi + r13], rdi
    *(uint64_t*)0x7fff001fed68 = v3324;

    // 0x180a51ddd: mov qword ptr [rsi + r13], r8
    *(uint8_t*)0x7fff001fed6f = t442;
    *(uint8_t*)0x7fff001fed6e = t443;
    *(uint8_t*)0x7fff001fed6d = t444;
    *(uint8_t*)0x7fff001fed6c = t445;
    *(uint8_t*)0x7fff001fed6b = t446;
    *(uint8_t*)0x7fff001fed6a = t447;
    *(uint8_t*)0x7fff001fed69 = t448;
    *(uint64_t*)0x7fff001fed68 = v3159;

    // 0x180a51e1c: mov qword ptr [rsi + r13], rdi
    *(uint64_t*)0x7fff001fed68 = v3438;

    // 0x180a51e77: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3528;

    // 0x180a51ebb: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3615;

    // 0x180a51ed1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf7f5b7de678d9229;

    // 0x180a51ee4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf7f5b7de678d922a;

    // 0x180a51f2e: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180a51f60: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3795;

    // 0x180a51fa0: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3875;

    // 0x180a51fa9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3895;

    // 0x180a51fd4: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v3080;

    // 0x180a5200f: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4023;

    // 0x180a52045: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4087;

    // 0x180a52056: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v4116;

    // 0x180a52084: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3669;

    // 0x180a52088: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe3a3a6dfd02b7556;

    // 0x180a5214b: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4403;

    // 0x180a52191: mov qword ptr [r10 + rcx], rdi
    *(uint64_t*)0x7fff001fed68 = v4473;

    // 0x180a52199: mov qword ptr [r13 + rcx], rdi
    *(uint64_t*)0x7fff001fed68 = v4488;

    // 0x180a521b5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1629ae7348b41085;

    // 0x180a521c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4542;

    // 0x180a522e3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4872;

    // 0x180a5232e: cmp r15, rax
    *(bytes<0>*)<sym> = t477;

    // 0x180a52371: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t478;
    *(uint8_t*)0x7fff001fee16 = t479;
    *(uint8_t*)0x7fff001fee15 = t480;
    *(uint8_t*)0x7fff001fee14 = t481;
    *(uint8_t*)0x7fff001fee13 = t482;
    *(uint8_t*)0x7fff001fee12 = t483;
    *(uint8_t*)0x7fff001fee11 = t484;
    *(uint64_t*)0x7fff001fee10 = v5039;

    // 0x180a523a9: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v4986;

    // 0x180a523b0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5142;

    // 0x180a52423: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5262;

    // 0x180a5246b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5340;

    // 0x180a52488: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5387;

    // 0x180a524a4: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v5422;

    // 0x180a524fb: mov qword ptr [rdx], r13
    *(uint64_t*)0x7fff001fee40 = v5508;

    // 0x180a524fe: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t485;
    *(uint8_t*)0x7fff001feec6 = t486;
    *(uint8_t*)0x7fff001feec5 = t487;
    *(uint8_t*)0x7fff001feec4 = t488;
    *(uint8_t*)0x7fff001feec3 = t489;
    *(uint8_t*)0x7fff001feec2 = t490;
    *(uint8_t*)0x7fff001feec1 = t491;
    *(uint64_t*)0x7fff001feec0 = v5498;

    // 0x180a5253b: mov qword ptr [rdx + 0xc0], r9
    *(uint64_t*)0x7fff001fef00 = v5591;

    // 0x180a5257c: mov qword ptr [rdx + 0x138], rdi
    *(uint64_t*)0x7fff001fef78 = v5647;

    // 0x180a525c0: imul esi, edx
    *(bytes<0>*)<sym> = t492;

    // 0x180a525d3: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t493;
    *(uint8_t*)0x7fff001fefb6 = t494;
    *(uint8_t*)0x7fff001fefb5 = t495;
    *(uint8_t*)0x7fff001fefb4 = t496;
    *(uint8_t*)0x7fff001fefb3 = t497;
    *(uint8_t*)0x7fff001fefb2 = t498;
    *(uint8_t*)0x7fff001fefb1 = t499;
    *(uint64_t*)0x7fff001fefb0 = v5741;

    // 0x180a52606: mov qword ptr [r12 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v5794;

    // 0x180a5264b: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v5877;

    // 0x180d7ec01: push rbp
    *(uint8_t*)0x7fff001fee37 = t500;
    *(uint8_t*)0x7fff001fee36 = t501;
    *(uint8_t*)0x7fff001fee35 = t502;
    *(uint8_t*)0x7fff001fee34 = t503;
    *(uint8_t*)0x7fff001fee33 = t504;
    *(uint8_t*)0x7fff001fee32 = t505;
    *(uint8_t*)0x7fff001fee31 = t506;
    *(uint64_t*)0x7fff001fee30 = v5986;

    // 0x180d7ec14: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x55;
    *(uint8_t*)0x7fff001fedae = 0xdf;
    *(uint8_t*)0x7fff001fedad = 0xf3;
    *(uint8_t*)0x7fff001fedac = 0x1c;
    *(uint8_t*)0x7fff001fedab = 0xa4;
    *(uint8_t*)0x7fff001fedaa = 0xe0;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v6013;

    // 0x180d7ec41: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v6030;

    // 0x180d7ec4e: cmp ecx, 0x40
    *(bytes<0>*)<sym> = 0x1ff000;

    // 0x180d7ec69: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x3fff80;

    // 0x180d7ec96: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0xd0;
    *(uint8_t*)0x7fff001fee16 = 0x37;
    *(uint8_t*)0x7fff001fee15 = 0x51;
    *(uint8_t*)0x7fff001fee14 = 0x46;
    *(uint8_t*)0x7fff001fee13 = 0x94;
    *(uint8_t*)0x7fff001fee12 = 0x45;
    *(uint8_t*)0x7fff001fee11 = 0x81;
    *(uint64_t*)0x7fff001fee10 = v6026;

    // 0x180d7ec9a: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf8f6148386ddbcd3;

    // 0x180d7eca0: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6199;

    // 0x180d7ecb1: cmp r8, rax
    *(bytes<0>*)<sym> = 0xf8f6148386ddbcd4;

    // 0x180d7ecc4: cmp r8, rax
    *(bytes<0>*)<sym> = 0x25bf3e5a0180034;

    // 0x180d7ecd5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x25bf3e5a0180033;

    // 0x180d7ece0: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v6254;

    // 0x180d7ed25: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0xbf;

    // 0x180d7ed2b: cmp eax, r8d
    *(bytes<0>*)<sym> = 0xffffb669;

    // 0x180d7ed4d: test r10d, 0x1ffffff
    *(bytes<0>*)<sym> = 0xc0;

    // 0x180d7ed72: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6434;

    // 0x180d7ed7a: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x94;
    *(uint8_t*)0x7fff001fed6e = 0xd8;
    *(uint8_t*)0x7fff001fed6d = 0x4a;
    *(uint8_t*)0x7fff001fed6c = 0x98;
    *(uint8_t*)0x7fff001fed6b = 0x4c;
    *(uint8_t*)0x7fff001fed6a = 0x3f;
    *(uint8_t*)0x7fff001fed69 = 0xf6;
    *(uint64_t*)0x7fff001fed68 = v6452;

    // 0x180d7ed86: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t507;
    *(uint8_t*)0x7fff001fed5e = t508;
    *(uint8_t*)0x7fff001fed5d = t509;
    *(uint8_t*)0x7fff001fed5c = t510;
    *(uint8_t*)0x7fff001fed5b = t511;
    *(uint8_t*)0x7fff001fed5a = t512;
    *(uint8_t*)0x7fff001fed59 = t513;
    *(uint64_t*)0x7fff001fed58 = v6465;

    // 0x180d7ed92: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t514;
    *(uint8_t*)0x7fff001fedc6 = t515;
    *(uint8_t*)0x7fff001fedc5 = t516;
    *(uint8_t*)0x7fff001fedc4 = t517;
    *(uint8_t*)0x7fff001fedc3 = t518;
    *(uint8_t*)0x7fff001fedc2 = t519;
    *(uint8_t*)0x7fff001fedc1 = t520;
    *(uint64_t*)0x7fff001fedc0 = v6478;

    // 0x180d7ed9e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t521;
    *(uint8_t*)0x7fff001fecf6 = t522;
    *(uint8_t*)0x7fff001fecf5 = t523;
    *(uint8_t*)0x7fff001fecf4 = t524;
    *(uint8_t*)0x7fff001fecf3 = t525;
    *(uint8_t*)0x7fff001fecf2 = t526;
    *(uint8_t*)0x7fff001fecf1 = t527;
    *(uint64_t*)0x7fff001fecf0 = v6491;

    // 0x180d7edad: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t528;
    *(uint8_t*)0x7fff001fed86 = t529;
    *(uint8_t*)0x7fff001fed85 = t530;
    *(uint8_t*)0x7fff001fed84 = t531;
    *(uint8_t*)0x7fff001fed83 = t532;
    *(uint8_t*)0x7fff001fed82 = t533;
    *(uint8_t*)0x7fff001fed81 = t534;
    *(uint64_t*)0x7fff001fed80 = v6504;

    // 0x180d7edbc: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t535;
    *(uint8_t*)0x7fff001fed76 = t536;
    *(uint8_t*)0x7fff001fed75 = t537;
    *(uint8_t*)0x7fff001fed74 = t538;
    *(uint8_t*)0x7fff001fed73 = t539;
    *(uint8_t*)0x7fff001fed72 = t540;
    *(uint8_t*)0x7fff001fed71 = t541;
    *(uint64_t*)0x7fff001fed70 = v6517;

    // 0x180d7edcb: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t542;
    *(uint8_t*)0x7fff001fed66 = t543;
    *(uint8_t*)0x7fff001fed65 = t544;
    *(uint8_t*)0x7fff001fed64 = t545;
    *(uint8_t*)0x7fff001fed63 = t546;
    *(uint8_t*)0x7fff001fed62 = t547;
    *(uint8_t*)0x7fff001fed61 = t548;
    *(uint64_t*)0x7fff001fed60 = v6530;

    // 0x180d7edda: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6543;

    // 0x180d7ede9: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t549;
    *(uint8_t*)0x7fff001fed8e = t550;
    *(uint8_t*)0x7fff001fed8d = t551;
    *(uint8_t*)0x7fff001fed8c = t552;
    *(uint8_t*)0x7fff001fed8b = t553;
    *(uint8_t*)0x7fff001fed8a = t554;
    *(uint8_t*)0x7fff001fed89 = t555;
    *(uint64_t*)0x7fff001fed88 = v6556;

    // 0x180d7edf8: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v5666;

    // 0x180d7edff: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6569;

    // 0x180d7ee2b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6613;

    // 0x180d7ee40: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6632;

    // 0x180d7ee54: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6662;

    // 0x180d7ee65: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6683;

    // 0x180d7ee6c: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6701;

    // 0x180d7ee73: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t556;
    *(uint8_t*)0x7fff001fedde = t557;
    *(uint8_t*)0x7fff001feddd = t558;
    *(uint8_t*)0x7fff001feddc = t559;
    *(uint8_t*)0x7fff001feddb = t560;
    *(uint8_t*)0x7fff001fedda = t561;
    *(uint8_t*)0x7fff001fedd9 = t562;
    *(uint64_t*)0x7fff001fedd8 = v6720;

    // 0x180d7ee84: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0xd6;
    *(uint8_t*)0x7fff001fecee = 0xe4;
    *(uint8_t*)0x7fff001feced = 0xc3;
    *(uint8_t*)0x7fff001fecec = 0xd6;
    *(uint8_t*)0x7fff001feceb = 0xdf;
    *(uint8_t*)0x7fff001fecea = 0xd3;
    *(uint8_t*)0x7fff001fece9 = 0x7e;
    *(uint64_t*)0x7fff001fece8 = v6741;

    // 0x180d7ee98: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0xbc;
    *(uint8_t*)0x7fff001fecce = 0x18;
    *(uint8_t*)0x7fff001feccd = 0xa5;
    *(uint8_t*)0x7fff001feccc = 0x47;
    *(uint8_t*)0x7fff001feccb = 0x25;
    *(uint8_t*)0x7fff001fecca = 0xd8;
    *(uint8_t*)0x7fff001fecc9 = 0xe;
    *(uint64_t*)0x7fff001fecc8 = v6761;

    // 0x180d7eea2: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t563;
    *(uint8_t*)0x7fff001fece6 = t564;
    *(uint8_t*)0x7fff001fece5 = t565;
    *(uint8_t*)0x7fff001fece4 = t566;
    *(uint8_t*)0x7fff001fece3 = t567;
    *(uint8_t*)0x7fff001fece2 = t568;
    *(uint8_t*)0x7fff001fece1 = t569;
    *(uint64_t*)0x7fff001fece0 = v6780;

    // 0x180d7eeb6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x66;
    *(uint8_t*)0x7fff001fed0e = 0x29;
    *(uint8_t*)0x7fff001fed0d = 0x63;
    *(uint8_t*)0x7fff001fed0c = 0x2b;
    *(uint8_t*)0x7fff001fed0b = 0x91;
    *(uint8_t*)0x7fff001fed0a = 0x36;
    *(uint8_t*)0x7fff001fed09 = 0xdd;
    *(uint64_t*)0x7fff001fed08 = v6801;

    // 0x180d7eec0: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v6820;

    // 0x180d7eec4: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x1;
    *(uint8_t*)0x7fff001fecc3 = 0x7f;
    *(uint8_t*)0x7fff001fecc2 = 0xff;
    *(uint8_t*)0x7fff001fecc1 = 0xb6;
    *(uint64_t*)0x7fff001fecc0 = v6378;

    // 0x180d7eed9: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfe335767;

    // 0x180d7eef5: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d7ef16: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6942;

    // 0x180d7ef24: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6970;

    // 0x180d7ef34: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfe3458ef;

    // 0x180d7ef45: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x1;

    // 0x180d7ef5b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x80;
    *(uint8_t*)0x7fff001fed12 = 0x34;
    *(uint8_t*)0x7fff001fed11 = 0xf;
    *(uint64_t*)0x7fff001fed10 = v7065;

    // 0x180d7ef6c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7093;

    // 0x180d7f0a2: cmp r10, rax
    *(bytes<0>*)<sym> = t570;

    // 0x180d7f0a9: and r11d, esi
    *(bytes<0>*)<sym> = t571;

    // 0x180d7f0bc: cmp r15, rax
    *(bytes<0>*)<sym> = 0x28e688d7bf7582ab;

    // 0x180d7f0c2: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7487;

    // 0x180d7f0d2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x28e688d7bf7582ac;

    // 0x180d7f185: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7708;

    // 0x180d7f1e8: cmp rbx, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x180d7f216: movzx ecx, dil
    *(bytes<0>*)<sym> = t573;
    *(bytes<0>*)<sym> = t574;

    // 0x180d7f21a: and r8d, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x180d7f220: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t576;
    *(uint8_t*)0x7fff001fee2e = t577;
    *(uint8_t*)0x7fff001fee2d = t578;
    *(uint8_t*)0x7fff001fee2c = t579;
    *(uint8_t*)0x7fff001fee2b = t580;
    *(uint8_t*)0x7fff001fee2a = t581;
    *(uint8_t*)0x7fff001fee29 = t582;
    *(uint64_t*)0x7fff001fee28 = v7888;

    // 0x180d7f22e: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = t583;
    *(uint8_t*)0x7fff001fecfe = t584;
    *(uint8_t*)0x7fff001fecfd = t585;
    *(uint8_t*)0x7fff001fecfc = t586;
    *(uint8_t*)0x7fff001fecfb = t587;
    *(uint8_t*)0x7fff001fecfa = t588;
    *(uint8_t*)0x7fff001fecf9 = t589;
    *(uint64_t*)0x7fff001fecf8 = v7919;

    // 0x180d7f23f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t590;
    *(uint8_t*)0x7fff001fed7e = t591;
    *(uint8_t*)0x7fff001fed7d = t592;
    *(uint8_t*)0x7fff001fed7c = t593;
    *(uint8_t*)0x7fff001fed7b = t594;
    *(uint8_t*)0x7fff001fed7a = t595;
    *(uint8_t*)0x7fff001fed79 = t596;
    *(uint64_t*)0x7fff001fed78 = v7939;

    // 0x180d7f2d9: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xaa;
    *(uint8_t*)0x7fff001fed2d = 0xd9;
    *(uint8_t*)0x7fff001fed2c = 0xd3;
    *(uint8_t*)0x7fff001fed2b = 0x4b;
    *(uint8_t*)0x7fff001fed2a = 0xb;
    *(uint8_t*)0x7fff001fed29 = 0xd5;
    *(uint64_t*)0x7fff001fed28 = v8103;

    // 0x180d7f31c: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0xf4;
    *(uint8_t*)0x7fff001fed26 = 0xa2;
    *(uint8_t*)0x7fff001fed25 = 0xbf;
    *(uint8_t*)0x7fff001fed24 = 0x69;
    *(uint8_t*)0x7fff001fed23 = 0x29;
    *(uint8_t*)0x7fff001fed22 = 0x98;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v8183;

    // 0x180d7f344: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8234;

    // 0x180d7f362: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v7978;

    // 0x180d7f39d: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x63;
    *(uint8_t*)0x7fff001fed3e = 0xa9;
    *(uint8_t*)0x7fff001fed3d = 0x52;
    *(uint8_t*)0x7fff001fed3c = 0x62;
    *(uint8_t*)0x7fff001fed3b = 0x25;
    *(uint8_t*)0x7fff001fed3a = 0x18;
    *(uint8_t*)0x7fff001fed39 = 0x96;
    *(uint64_t*)0x7fff001fed38 = v8347;

    // 0x180d7f3d2: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8409;

    // 0x180d7f420: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t597;
    *(uint8_t*)0x7fff001fed56 = t598;
    *(uint8_t*)0x7fff001fed55 = t599;
    *(uint8_t*)0x7fff001fed54 = t600;
    *(uint8_t*)0x7fff001fed53 = t601;
    *(uint8_t*)0x7fff001fed52 = t602;
    *(uint8_t*)0x7fff001fed51 = t603;
    *(uint64_t*)0x7fff001fed50 = v8515;

    // 0x180d7f4ca: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8706;

    // 0x180d7f51b: cmp r13, rcx
    *(bytes<0>*)<sym> = t604;

    // 0x180d7f52a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8818;

    // 0x180d7f540: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8835;

    // 0x180d7f5c2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t605;
    *(uint8_t*)0x7fff001fee1e = t606;
    *(uint8_t*)0x7fff001fee1d = t607;
    *(uint8_t*)0x7fff001fee1c = t608;
    *(uint8_t*)0x7fff001fee1b = t609;
    *(uint8_t*)0x7fff001fee1a = t610;
    *(uint8_t*)0x7fff001fee19 = t611;
    *(uint64_t*)0x7fff001fee18 = v9007;

    // 0x180d7f5d8: mov ecx, r8d
    *(bytes<0>*)<sym> = t612;

    // 0x180d7f5db: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t613;
    *(uint8_t*)0x7fff001fedfe = t614;
    *(uint8_t*)0x7fff001fedfd = t615;
    *(uint8_t*)0x7fff001fedfc = t616;
    *(uint8_t*)0x7fff001fedfb = t617;
    *(uint8_t*)0x7fff001fedfa = t618;
    *(uint8_t*)0x7fff001fedf9 = t619;
    *(uint64_t*)0x7fff001fedf8 = v9033;

    // 0x180d7f65c: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8894;

    // 0x180d7f66a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9201;

    // 0x180d7f67c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v9221;

    // 0x180d7f683: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t620;
    *(uint8_t*)0x7fff001fedee = t621;
    *(uint8_t*)0x7fff001feded = t622;
    *(uint8_t*)0x7fff001fedec = t623;
    *(uint8_t*)0x7fff001fedeb = t624;
    *(uint8_t*)0x7fff001fedea = t625;
    *(uint8_t*)0x7fff001fede9 = t626;
    *(uint64_t*)0x7fff001fede8 = v9245;

    // 0x180d7f6a1: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t627;
    *(uint8_t*)0x7fff001fedde = t628;
    *(uint8_t*)0x7fff001feddd = t629;
    *(uint8_t*)0x7fff001feddc = t630;
    *(uint8_t*)0x7fff001feddb = t631;
    *(uint8_t*)0x7fff001fedda = t632;
    *(uint8_t*)0x7fff001fedd9 = t633;
    *(uint64_t*)0x7fff001fedd8 = v9280;

    // 0x180d7f6e8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t634;
    *(uint8_t*)0x7fff001fedce = t635;
    *(uint8_t*)0x7fff001fedcd = t636;
    *(uint8_t*)0x7fff001fedcc = t637;
    *(uint8_t*)0x7fff001fedcb = t638;
    *(uint8_t*)0x7fff001fedca = t639;
    *(uint8_t*)0x7fff001fedc9 = t640;
    *(uint64_t*)0x7fff001fedc8 = v9390;

    // 0x180d7f708: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9429;

    // 0x180d7f713: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9449;

    // 0x180d7f790: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x43;
    *(uint8_t*)0x7fff001fedd6 = 0xe7;
    *(uint8_t*)0x7fff001fedd5 = 0x9a;
    *(uint8_t*)0x7fff001fedd4 = 0xc8;
    *(uint8_t*)0x7fff001fedd3 = 0xb9;
    *(uint8_t*)0x7fff001fedd2 = 0xe8;
    *(uint8_t*)0x7fff001fedd1 = 0xb2;
    *(uint64_t*)0x7fff001fedd0 = v9625;

    // 0x180d7f794: mov eax, edi
    *(bytes<0>*)<sym> = t641;

    // 0x180d7f796: and eax, 0x347436
    *(bytes<0>*)<sym> = t642;

    // 0x180d7f79b: add eax, eax
    *(bytes<0>*)<sym> = t643;

    // 0x180d7f7a2: lea esi, [rdi + rcx]
    *(bytes<0>*)<sym> = t644;

    // 0x180d7f7aa: and esi, edx
    *(bytes<0>*)<sym> = t645;

    // 0x180d7f7ac: neg eax
    *(bytes<0>*)<sym> = t646;

    // 0x180d7f7ae: lea r14d, [rdi + rax]
    *(bytes<0>*)<sym> = t647;

    // 0x180d7f7b2: add r14d, 0x1347436
    *(bytes<0>*)<sym> = t648;

    // 0x180d7f7bc: and r14d, edx
    *(bytes<0>*)<sym> = t649;

    // 0x180d7f7d3: and ebx, 0xcb1569
    *(bytes<0>*)<sym> = t650;

    // 0x180d7f7dc: cmp esi, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x180d7f7e4: cmp r14d, esi
    *(bytes<0>*)<sym> = t652;

    // 0x180d7f7eb: add edx, r8d
    *(bytes<0>*)<sym> = t653;

    // 0x180d7f7f4: lea eax, [rdx + r13]
    *(bytes<0>*)<sym> = t654;

    // 0x180d7f7fa: and esi, r11d
    *(bytes<0>*)<sym> = t655;

    // 0x180d7f7fd: sub eax, ebx
    *(bytes<0>*)<sym> = t656;

    // 0x180d7f7ff: sub eax, edi
    *(bytes<0>*)<sym> = t657;

    // 0x180d7f801: and r11d, eax
    *(bytes<0>*)<sym> = t658;

    // 0x180d7f816: and ecx, 0x3225
    *(bytes<0>*)<sym> = t659;

    // 0x180d7f81e: cmp esi, r13d
    *(bytes<0>*)<sym> = t660;

    // 0x180d7f827: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = t661;

    // 0x180d7f831: and r13d, r8d
    *(bytes<0>*)<sym> = t662;

    // 0x180d7f834: or r13d, eax
    *(bytes<0>*)<sym> = t663;

    // 0x180d7f837: add ebx, edi
    *(bytes<0>*)<sym> = t664;

    // 0x180d7f839: neg ebx
    *(bytes<0>*)<sym> = t665;

    // 0x180d7f83d: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t666;

    // 0x180d7f846: and eax, edi
    *(bytes<0>*)<sym> = t667;

    // 0x180d7f84a: cmp r11d, esi
    *(bytes<0>*)<sym> = t668;

    // 0x180d7f850: or edx, eax
    *(bytes<0>*)<sym> = t669;

    // 0x180d7f852: add edx, ecx
    *(bytes<0>*)<sym> = t670;

    // 0x180d7f854: add r13d, r9d
    *(bytes<0>*)<sym> = t671;

    // 0x180d7f857: sub r13d, edx
    *(bytes<0>*)<sym> = t672;

    // 0x180d7f867: add r13d, 0x3912
    *(bytes<0>*)<sym> = t673;

    // 0x180d7f95b: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t674;
    *(uint8_t*)0x7fff001fee46 = t675;
    *(uint8_t*)0x7fff001fee45 = t676;
    *(uint8_t*)0x7fff001fee44 = t677;
    *(uint8_t*)0x7fff001fee43 = t678;
    *(uint8_t*)0x7fff001fee42 = t679;
    *(uint8_t*)0x7fff001fee41 = t680;
    *(uint64_t*)0x7fff001fee40 = v10305;

    // 0x180d7f962: mov qword ptr [rdi + 8], r8
    *(uint8_t*)0x7fff001fee4f = t681;
    *(uint8_t*)0x7fff001fee4e = t682;
    *(uint8_t*)0x7fff001fee4d = t683;
    *(uint8_t*)0x7fff001fee4c = t684;
    *(uint8_t*)0x7fff001fee4b = t685;
    *(uint8_t*)0x7fff001fee4a = t686;
    *(uint8_t*)0x7fff001fee49 = t687;
    *(uint64_t*)0x7fff001fee48 = v10318;

    // 0x180d7f96a: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t688;
    *(uint8_t*)0x7fff001fee7e = t689;
    *(uint8_t*)0x7fff001fee7d = t690;
    *(uint8_t*)0x7fff001fee7c = t691;
    *(uint8_t*)0x7fff001fee7b = t692;
    *(uint8_t*)0x7fff001fee7a = t693;
    *(uint8_t*)0x7fff001fee79 = t694;
    *(uint64_t*)0x7fff001fee78 = v10331;

    // 0x180d7f96e: mov qword ptr [rdi + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t695;
    *(uint8_t*)0x7fff001feebe = t696;
    *(uint8_t*)0x7fff001feebd = t697;
    *(uint8_t*)0x7fff001feebc = t698;
    *(uint8_t*)0x7fff001feebb = t699;
    *(uint8_t*)0x7fff001feeba = t700;
    *(uint8_t*)0x7fff001feeb9 = t701;
    *(uint64_t*)0x7fff001feeb8 = v9598;

    // 0x180d7f972: mov qword ptr [rdi + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t702;
    *(uint8_t*)0x7fff001feec6 = t703;
    *(uint8_t*)0x7fff001feec5 = t704;
    *(uint8_t*)0x7fff001feec4 = t705;
    *(uint8_t*)0x7fff001feec3 = t706;
    *(uint8_t*)0x7fff001feec2 = t707;
    *(uint8_t*)0x7fff001feec1 = t708;
    *(uint64_t*)0x7fff001feec0 = v10231;

    // 0x180d7f979: mov qword ptr [rdi + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v10285;

    // 0x180d7f9b1: mov qword ptr [rdi + 0xc0], rcx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v10416;

    // 0x180d7f9f1: mov qword ptr [r8 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t709;
    *(uint8_t*)0x7fff001fef0e = t710;
    *(uint8_t*)0x7fff001fef0d = t711;
    *(uint8_t*)0x7fff001fef0c = t712;
    *(uint8_t*)0x7fff001fef0b = t713;
    *(uint8_t*)0x7fff001fef0a = t714;
    *(uint8_t*)0x7fff001fef09 = t715;
    *(uint64_t*)0x7fff001fef08 = v10487;

    // 0x180d7fa1f: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t716;
    *(uint8_t*)0x7fff001fef36 = t717;
    *(uint8_t*)0x7fff001fef35 = t718;
    *(uint8_t*)0x7fff001fef34 = t719;
    *(uint8_t*)0x7fff001fef33 = t720;
    *(uint8_t*)0x7fff001fef32 = t721;
    *(uint8_t*)0x7fff001fef31 = t722;
    *(uint64_t*)0x7fff001fef30 = v10554;

    // 0x180d7fa48: mov qword ptr [r8 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t723;
    *(uint8_t*)0x7fff001fef66 = t724;
    *(uint8_t*)0x7fff001fef65 = t725;
    *(uint8_t*)0x7fff001fef64 = t726;
    *(uint8_t*)0x7fff001fef63 = t727;
    *(uint8_t*)0x7fff001fef62 = t728;
    *(uint8_t*)0x7fff001fef61 = t729;
    *(uint64_t*)0x7fff001fef60 = v10605;

    // 0x180d7faeb: mov qword ptr [rcx + 0x138], r14
    *(uint8_t*)0x7fff001fef7f = t730;
    *(uint8_t*)0x7fff001fef7e = t731;
    *(uint8_t*)0x7fff001fef7d = t732;
    *(uint8_t*)0x7fff001fef7c = t733;
    *(uint8_t*)0x7fff001fef7b = t734;
    *(uint8_t*)0x7fff001fef7a = t735;
    *(uint8_t*)0x7fff001fef79 = t736;
    *(uint64_t*)0x7fff001fef78 = v10781;

    // 0x180d7fb47: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t737;
    *(uint8_t*)0x7fff001fefb6 = t738;
    *(uint8_t*)0x7fff001fefb5 = t739;
    *(uint8_t*)0x7fff001fefb4 = t740;
    *(uint8_t*)0x7fff001fefb3 = t741;
    *(uint8_t*)0x7fff001fefb2 = t742;
    *(uint8_t*)0x7fff001fefb1 = t743;
    *(uint64_t*)0x7fff001fefb0 = v10872;

    // 0x180d7fb66: mov qword ptr [rcx + 0x190], r10
    *(uint8_t*)0x7fff001fefd7 = t744;
    *(uint8_t*)0x7fff001fefd6 = t745;
    *(uint8_t*)0x7fff001fefd5 = t746;
    *(uint8_t*)0x7fff001fefd4 = t747;
    *(uint8_t*)0x7fff001fefd3 = t748;
    *(uint8_t*)0x7fff001fefd2 = t749;
    *(uint8_t*)0x7fff001fefd1 = t750;
    *(uint64_t*)0x7fff001fefd0 = v10909;

    // 0x180d7fba0: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t751;
    *(uint8_t*)0x7fff001fefde = t752;
    *(uint8_t*)0x7fff001fefdd = t753;
    *(uint8_t*)0x7fff001fefdc = t754;
    *(uint8_t*)0x7fff001fefdb = t755;
    *(uint8_t*)0x7fff001fefda = t756;
    *(uint8_t*)0x7fff001fefd9 = t757;
    *(uint64_t*)0x7fff001fefd8 = v10970;

    // 0x180d7fbc2: mov qword ptr [rbx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t758;
    *(uint8_t*)0x7fff001fefe6 = t759;
    *(uint8_t*)0x7fff001fefe5 = t760;
    *(uint8_t*)0x7fff001fefe4 = t761;
    *(uint8_t*)0x7fff001fefe3 = t762;
    *(uint8_t*)0x7fff001fefe2 = t763;
    *(uint8_t*)0x7fff001fefe1 = t764;
    *(uint64_t*)0x7fff001fefe0 = v11001;

    // 0x1803946d7: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1803946dc;

    // 0x1803946e4: call 0x18000fb76
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1803946e9;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feff7 = t765;
    *(uint8_t*)0x7fff001feff6 = t766;
    *(uint8_t*)0x7fff001feff5 = t767;
    *(uint8_t*)0x7fff001feff4 = t768;
    *(uint8_t*)0x7fff001feff3 = t769;
    *(uint8_t*)0x7fff001feff2 = t770;
    *(uint8_t*)0x7fff001feff1 = t771;
    *(uint64_t*)0x7fff001feff0 = v11170;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001fefef = t772;
    *(uint8_t*)0x7fff001fefee = t773;
    *(uint8_t*)0x7fff001fefed = t774;
    *(uint8_t*)0x7fff001fefec = t775;
    *(uint8_t*)0x7fff001fefeb = t776;
    *(uint8_t*)0x7fff001fefea = t777;
    *(uint8_t*)0x7fff001fefe9 = t778;
    *(uint64_t*)0x7fff001fefe8 = v11128;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001fefe7 = t779;
    *(uint8_t*)0x7fff001fefe6 = t780;
    *(uint8_t*)0x7fff001fefe5 = t781;
    *(uint8_t*)0x7fff001fefe4 = t782;
    *(uint8_t*)0x7fff001fefe3 = t783;
    *(uint8_t*)0x7fff001fefe2 = t784;
    *(uint8_t*)0x7fff001fefe1 = t785;
    *(uint64_t*)0x7fff001fefe0 = v11162;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t786;
```
