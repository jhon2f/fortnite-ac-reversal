# Devirtualized pseudocode — chain driver_1403e29f9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e29f9` |
| seed | `0xb95d2af91a00d3cb` |
| insns_emulated | `4000` |
| expected_insns | `1546` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25878` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1495 |
| raw mem_writes | 6091 |
| stmts after lifting | 2956 |
| constant-only writes before fold | 1583 |
| constant-only writes after fold  | 1583 |
| byte-stores coalesced | 138 |
| stmts killed by DCE | 1045 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2587a
```

## CSE common sub-expressions

```
    t1 = (v4501 ^ v4499)
    t2 = (v4503 * v4499)
    t3 = (v4514 >> 0x3c)
    t4 = (v4523 >> 0x20)
    t5 = (v4525 >> (zext<64>(extract<7:0>(v4516)) & 0x3f))
    t6 = (v4532 ^ v4510)
    t7 = (v4548 ^ v4546)
    t8 = (v4550 * v4546)
    t9 = (v4561 >> 0x3c)
   t10 = (v4570 >> 0x20)
   t11 = (v4572 >> (zext<64>(extract<7:0>(v4563)) & 0x3f))
   t12 = (v4539 * v4499)
   t13 = (v4579 ^ v4557)
   t14 = (v4590 * v4546)
   t15 = (v4597 ^ v4586)
   t16 = (v4610 ^ v4608)
   t17 = (v4612 * v4608)
   t18 = (v4623 >> 0x3c)
   t19 = (v4632 >> 0x20)
   t20 = (v4634 >> (zext<64>(extract<7:0>(v4625)) & 0x3f))
   t21 = (v4648 ^ v4601)
   t22 = (v4641 ^ v4619)
   t23 = (v4657 * v4608)
   t24 = (v4664 ^ v4586)
   t25 = (v4675 ^ v4668)
   t26 = (v4677 | v4650)
   t27 = concat(0xcc3cf8, ((v4744 == 1) ? 0x1 : 0x0))
   t28 = (v4750 ^ v4748)
   t29 = (v4763 * v4748)
   t30 = (v4774 >> 0x3c)
   t31 = (v4783 >> 0x20)
   t32 = (v4785 >> (zext<64>(extract<7:0>(v4776)) & 0x3f))
   t33 = (v4792 ^ v4770)
   t34 = (v4857 * v4748)
   t35 = (v4864 ^ v4586)
   t36 = concat(0x0, ((v4890 == 1) ? 0x1 : 0x0))
   t37 = (v4497 ^ v4918)
   t38 = (v4920 * v4918)
   t39 = (v4931 >> 0x3c)
   t40 = (v4940 >> 0x20)
   t41 = (v4942 >> (zext<64>(extract<7:0>(v4933)) & 0x3f))
   t42 = (v4949 ^ v4927)
   t43 = (v4956 * v4918)
   t44 = (v4963 ^ v4586)
   t45 = (v4993 - v4489)
   t46 = (v5011 + v5003)
   t47 = (v5043 ^ v5039)
   t48 = (v5045 * v5039)
   t49 = (v5056 >> 0x3c)
   t50 = (v5065 >> 0x20)
   t51 = (v5067 >> (zext<64>(extract<7:0>(v5058)) & 0x3f))
   t52 = (v5074 ^ v5052)
   t53 = (v5091 * v5039)
   t54 = (v5104 ^ v5102)
   t55 = (v5106 * v5102)
   t56 = (v5117 >> 0x3c)
   t57 = (v5126 >> 0x20)
   t58 = (v5128 >> (zext<64>(extract<7:0>(v5119)) & 0x3f))
   t59 = (v5135 ^ v5113)
   t60 = (v5142 * v5102)
   t61 = (v5098 ^ v5149)
   t62 = (v5160 ^ v5153)
   t63 = (v5171 ^ v5169)
   t64 = (v5175 * v5169)
   t65 = (v5186 >> 0x3c)
   t66 = (v5195 >> 0x20)
   t67 = (v5197 >> (zext<64>(extract<7:0>(v5188)) & 0x3f))
   t68 = (v5204 ^ v5182)
   t69 = (v5211 * v5169)
   t70 = (v5218 ^ v5149)
   t71 = (v5229 ^ v5222)
   t72 = (v5231 | v5162)
   t73 = concat(0x0, ((v5273 == 1) ? 0x1 : 0x0))
   t74 = (v5286 ^ v5284)
   t75 = (v5288 * v5284)
   t76 = (v5299 >> 0x3c)
   t77 = (v5308 >> 0x20)
   t78 = (v5310 >> (zext<64>(extract<7:0>(v5301)) & 0x3f))
   t79 = (v5317 ^ v5295)
   t80 = (v5324 * v5284)
   t81 = (v5331 ^ v5149)
   t82 = concat(0x0, ((v5357 == 1) ? 0x1 : 0x0))
   t83 = (v5365 ^ v5363)
   t84 = (v5367 * v5363)
   t85 = (v5378 >> 0x3c)
   t86 = (v5387 >> 0x20)
   t87 = (v5389 >> (zext<64>(extract<7:0>(v5380)) & 0x3f))
   t88 = (v5396 ^ v5374)
   t89 = (v5412 * v5363)
   t90 = (v5419 ^ v5149)
   t91 = (v5440 - v4489)
   t92 = (v5474 + v5466)
   t93 = (v5584 - v5582)
   t94 = (v5610 + v5582)
   t95 = -(v6109)
   t96 = (v6248 - v6121)
   t97 = (v6344 - v6310)
   t98 = (v6362 + v6354)
   t99 = (v6464 + v6268)
  t100 = -(v6268)
  t101 = (v5432 - v6310)
  t102 = (v6531 + v6523)
  t103 = (v6909 - v6771)
  t104 = (v6924 + v6902)
  t105 = (v6940 + v6932)
  t106 = (v6963 - v6950)
  t107 = (v6979 + v6971)
  t108 = (v6950 + v7341)
  t109 = zext<?>(v7492)
  t110 = (v7497 ^ v7495)
  t111 = (v7499 * v7495)
  t112 = (v7510 >> 0x3c)
  t113 = (v7519 >> 0x20)
  t114 = (v7521 >> (zext<64>(extract<7:0>(v7512)) & 0x3f))
  t115 = (v7537 ^ v7535)
  t116 = (v7539 * v7535)
  t117 = (v7550 >> 0x3c)
  t118 = (v7559 >> 0x20)
  t119 = (v7561 >> (zext<64>(extract<7:0>(v7552)) & 0x3f))
  t120 = (v7528 ^ v7506)
  t121 = (v7575 * v7495)
  t122 = (v7568 ^ v7546)
  t123 = (v7586 * v7535)
  t124 = (v7593 ^ v7582)
  t125 = (v7604 ^ v7597)
  t126 = (v7615 ^ v7613)
  t127 = (v7617 * v7613)
  t128 = (v7628 >> 0x3c)
  t129 = (v7637 >> 0x20)
  t130 = (v7639 >> (zext<64>(extract<7:0>(v7630)) & 0x3f))
  t131 = (v7646 ^ v7624)
  t132 = (v7653 * v7613)
  t133 = (v7660 ^ v7582)
  t134 = (v7671 ^ v7664)
  t135 = (v7673 | v7606)
  t136 = concat(0x0, ((v7696 == 1) ? 0x1 : 0x0))
  t137 = (v7702 ^ v7700)
  t138 = (v7704 * v7700)
  t139 = (v7715 >> 0x3c)
  t140 = (v7724 >> 0x20)
  t141 = (v7726 >> (zext<64>(extract<7:0>(v7717)) & 0x3f))
  t142 = (v7733 ^ v7711)
  t143 = (v7740 * v7700)
  t144 = (v7747 ^ v7582)
  t145 = concat(0x0, ((v7773 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v7891)
  t147 = (v7493 ^ v7912)
  t148 = (v7914 * v7912)
  t149 = (v7925 >> 0x3c)
  t150 = (v7934 >> 0x20)
  t151 = (v7936 >> (zext<64>(extract<7:0>(v7927)) & 0x3f))
  t152 = (v7943 ^ v7921)
  t153 = (v7950 * v7912)
  t154 = (v7957 ^ v7582)
  t155 = (v7989 + v7981)
  t156 = (v7991 * v7899)
  t157 = (v8044 - v8003)
  t158 = zext<?>(v8060)
  t159 = zext<?>(v8063)
  t160 = zext<?>(v8071)
  t161 = zext<?>(v8074)
  t162 = (v8082 >> 0x19)
  t163 = zext<?>(v8091)
  t164 = zext<?>(v8094)
  t165 = zext<?>(v8147)
  t166 = zext<?>(v8156)
  t167 = (v8148 << 0x19)
  t168 = (v8075 | v8164)
  t169 = (v7853 >> 0x32)
  t170 = zext<?>(v8194)
  t171 = (v8258 & v8171)
  t172 = (v8250 << 0x32)
  t173 = (v8260 | v8267)
  t174 = (v8283 ^ v8281)
  t175 = (v8287 * v8281)
  t176 = (v8298 >> 0x3c)
  t177 = (v8307 >> 0x20)
  t178 = (v8309 >> (zext<64>(extract<7:0>(v8300)) & 0x3f))
  t179 = (v8316 ^ v8294)
  t180 = (v8323 * v8281)
  t181 = (v8336 ^ v8334)
  t182 = (v8338 * v8334)
  t183 = (v8349 >> 0x3c)
  t184 = (v8358 >> 0x20)
  t185 = (v8360 >> (zext<64>(extract<7:0>(v8351)) & 0x3f))
  t186 = (v8367 ^ v8345)
  t187 = (v8374 * v8334)
  t188 = (v8330 ^ v8381)
  t189 = (v8392 ^ v8385)
  t190 = concat(0x0, ((v8406 == 0) ? 0x1 : 0x0))
  t191 = (v8423 ^ v8421)
  t192 = (v8425 * v8421)
  t193 = (v8436 >> 0x3c)
  t194 = (v8445 >> 0x20)
  t195 = (v8447 >> (zext<64>(extract<7:0>(v8438)) & 0x3f))
  t196 = (v8454 ^ v8432)
  t197 = (v8461 * v8421)
  t198 = (v8468 ^ v8381)
  t199 = (v8479 ^ v8472)
  t200 = concat(0x0, ((v8493 == 0) ? 0x1 : 0x0))
  t201 = (v8488 | v8401)
  t202 = concat(extract<63:8>(v8195), ((v8513 == 1) ? 0x1 : 0x0))
  t203 = (v8530 ^ v8517)
  t204 = (v8532 * v8517)
  t205 = (v8543 >> 0x3c)
  t206 = (v8552 >> 0x20)
  t207 = (v8554 >> (zext<64>(extract<7:0>(v8545)) & 0x3f))
  t208 = (v8561 ^ v8539)
  t209 = (v8568 * v8517)
  t210 = concat(0x0, (0x1 & ((v8513 == 1) ? 0x1 : 0x0)))
  t211 = (v8575 ^ v8381)
  t212 = concat(0x0, ((v8610 == 0) ? 0x1 : 0x0))
  t213 = concat(0x0, ((v8610 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v8630)
  t215 = zext<?>(v8633)
  t216 = (v8656 ^ v8654)
  t217 = (v8658 * v8654)
  t218 = (v8669 >> 0x3c)
  t219 = (v8678 >> 0x20)
  t220 = (v8680 >> (zext<64>(extract<7:0>(v8671)) & 0x3f))
  t221 = (v8687 ^ v8665)
  t222 = (v8694 * v8654)
  t223 = (v8701 ^ v8381)
  t224 = (v8734 + v8054)
  t225 = (v8738 - v8736)
  t226 = (v8748 + v8740)
  t227 = (v8760 ^ v8758)
  t228 = (v8762 * v8758)
  t229 = (v8773 >> 0x3c)
  t230 = (v8782 >> 0x20)
  t231 = (v8784 >> (zext<64>(extract<7:0>(v8775)) & 0x3f))
  t232 = (v8791 ^ v8769)
  t233 = (v8807 ^ v8805)
  t234 = (v8809 * v8805)
  t235 = (v8820 >> 0x3c)
  t236 = (v8829 >> 0x20)
  t237 = (v8831 >> (zext<64>(extract<7:0>(v8822)) & 0x3f))
  t238 = (v8798 * v8758)
  t239 = (v8838 ^ v8816)
  t240 = (v8849 * v8805)
  t241 = (v8845 ^ v8856)
  t242 = (v8869 ^ v8867)
  t243 = (v8871 * v8867)
  t244 = (v8882 >> 0x3c)
  t245 = (v8891 >> 0x20)
  t246 = (v8893 >> (zext<64>(extract<7:0>(v8884)) & 0x3f))
  t247 = (v8907 ^ v8860)
  t248 = (v8900 ^ v8878)
  t249 = (v8916 * v8867)
  t250 = (v8923 ^ v8856)
  t251 = (v8934 ^ v8927)
  t252 = (v8936 | v8909)
  t253 = (v8952 ^ v8950)
  t254 = (v8954 * v8950)
  t255 = (v8965 >> 0x3c)
  t256 = (v8974 >> 0x20)
  t257 = (v8976 >> (zext<64>(extract<7:0>(v8967)) & 0x3f))
  t258 = (v8983 ^ v8961)
  t259 = (v8990 * v8950)
  t260 = (v8997 ^ v8856)
  t261 = (v9008 ^ v9001)
  t262 = (v8750 * v8641)
  t263 = (v9010 | v8943)
  t264 = concat(0x0, ((v9033 == 1) ? 0x1 : 0x0))
  t265 = (v7838 ^ v9039)
  t266 = (v9041 * v9039)
  t267 = (v9052 >> 0x3c)
  t268 = (v9061 >> 0x20)
  t269 = (v9063 >> (zext<64>(extract<7:0>(v9054)) & 0x3f))
  t270 = zext<?>(v9094)
  t271 = (v9070 ^ v9048)
  t272 = (v9115 * v9039)
  t273 = (v9122 ^ v8856)
  t274 = (v9133 - v8734)
  t275 = (v9135 - v8054)
  t276 = (v9143 - v9017)
  t277 = (v9159 + v9151)
  t278 = (v9161 * v9102)
  t279 = (v8736 + v9017)
  t280 = (v9371 + v9354)
  t281 = (v9387 - v9379)
  t282 = (v9553 - v8003)
  t283 = (v9560 - v8054)
  t284 = (v9568 - v9017)
  t285 = (v9576 - v9354)
  t286 = (v9584 - v9399)
  t287 = (v9600 + v9592)
  t288 = (v9379 + v9610)
  t289 = (v9612 + v9399)
  t290 = (v9628 + v9620)
  t291 = -(v9687)
  t292 = (v9706 + v9687)
  t293 = (v9744 - v9746)
  t294 = (v9756 + v9746)
  t295 = -(v9889)
  t296 = (v9907 + v9889)
  t297 = (v9930 | v8612)
  t298 = (v9943 | v9697)
  t299 = (v9950 | v8495)
  t300 = (v9957 | v9932)
  t301 = (v9971 * v9964)
  t302 = (v9979 + v9973)
  t303 = (v10004 * v9977)
  t304 = (v10010 + v10006)
  t305 = (v10012 * v9742)
  t306 = (v10035 * v10037)
  t307 = (v10043 * v10037)
  t308 = (v10049 * v10037)
  t309 = (v10039 - v10055)
  t310 = (v10055 + v10067)
  t311 = (v10045 - v10071)
  t312 = (v10079 * v10087)
  t313 = (v10051 - v10071)
  t314 = (v10071 + v10089)
  t315 = (v10093 - v10089)
  t316 = (v10089 + v10067)
  t317 = (v10109 * v9941)
  t318 = (v10101 + v10125)
  t319 = (v10117 + v10125)
  t320 = -(v10137)
  t321 = (v10153 + v10129)
  t322 = -(v10176)
  t323 = (v10188 + v10176)
  t324 = (v10211 + v7961)
  t325 = (v10213 * v10221)
  t326 = (v10227 - v10223)
  t327 = (v10223 + v9610)
  t328 = (v10243 + v10237)
  t329 = (v10259 - v10251)
  t330 = (v10261 * v10087)
  t331 = (v10269 + v10251)
  t332 = (v10281 - v10273)
  t333 = (v10291 + v10273)
  t334 = (v10283 * v9941)
  t335 = (v10293 + v10301)
  t336 = (v10326 + v9126)
  t337 = (v10334 * v9941)
  t338 = (v10346 + v10342)
  t339 = (v10369 + v8705)
  t340 = (v10412 * v10221)
  t341 = -(v10420)
  t342 = (v10432 + v10424)
  t343 = (v10424 - v10442)
  t344 = (v10454 + v10446)
  t345 = (v10456 * v10087)
  t346 = (v10446 - v10464)
  t347 = (v10476 + v10468)
  t348 = (v10478 * v9941)
  t349 = (v10468 - v10486)
  t350 = (v10498 + v10490)
  t351 = (v10490 - v10508)
  t352 = (v10520 + v10512)
  t353 = (v10534 + v10420)
  t354 = (v10542 + v10442)
  t355 = (v10550 + v10464)
  t356 = (v10558 + v10486)
  t357 = (v10566 + v10508)
  t358 = (v10582 + v9653)
  t359 = (v10598 + v10590)
  t360 = (v10776 * v10774)
  t361 = (v10782 >> 0x20)
  t362 = (v10791 >> 0x3c)
  t363 = (v10784 >> (zext<64>(extract<7:0>(v10793)) & 0x3f))
  t364 = (v10800 ^ v10778)
  t365 = (v10809 * v10774)
  t366 = (v10816 ^ v10770)
  t367 = (v10772 << 0x30)
  t368 = (v10827 | v10666)
  t369 = (v10841 * v10820)
  t370 = -(v10843)
  t371 = (v10859 * v10820)
  t372 = (v10865 ^ v10770)
  t373 = (v10867 ^ v10861)
  t374 = (v10881 * v10820)
  t375 = (v10887 - v10883)
  t376 = extract<63:56>(v2048)
  t377 = extract<55:48>(v2048)
  t378 = extract<47:40>(v2048)
  t379 = extract<39:32>(v2048)
  t380 = extract<31:24>(v2048)
  t381 = extract<23:16>(v2048)
  t382 = extract<15:8>(v2048)
  t383 = extract<63:56>(v2050)
  t384 = extract<55:48>(v2050)
  t385 = extract<47:40>(v2050)
  t386 = extract<39:32>(v2050)
  t387 = extract<31:24>(v2050)
  t388 = extract<23:16>(v2050)
  t389 = extract<15:8>(v2050)
  t390 = extract<63:56>(v2054)
  t391 = extract<55:48>(v2054)
  t392 = extract<47:40>(v2054)
  t393 = extract<39:32>(v2054)
  t394 = extract<31:24>(v2054)
  t395 = extract<23:16>(v2054)
  t396 = extract<15:8>(v2054)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2056)
  t405 = extract<55:48>(v2056)
  t406 = extract<47:40>(v2056)
  t407 = extract<39:32>(v2056)
  t408 = extract<31:24>(v2056)
  t409 = extract<23:16>(v2056)
  t410 = extract<15:8>(v2056)
  t411 = extract<63:56>(v2051)
  t412 = extract<55:48>(v2051)
  t413 = extract<47:40>(v2051)
  t414 = extract<39:32>(v2051)
  t415 = extract<31:24>(v2051)
  t416 = extract<23:16>(v2051)
  t417 = extract<15:8>(v2051)
  t418 = extract<63:56>(v2053)
  t419 = extract<55:48>(v2053)
  t420 = extract<47:40>(v2053)
  t421 = extract<39:32>(v2053)
  t422 = extract<31:24>(v2053)
  t423 = extract<23:16>(v2053)
  t424 = extract<15:8>(v2053)
  t425 = extract<63:56>(v2055)
  t426 = extract<55:48>(v2055)
  t427 = extract<47:40>(v2055)
  t428 = extract<39:32>(v2055)
  t429 = extract<31:24>(v2055)
  t430 = extract<23:16>(v2055)
  t431 = extract<15:8>(v2055)
  t432 = extract<63:56>(v2057)
  t433 = extract<55:48>(v2057)
  t434 = extract<47:40>(v2057)
  t435 = extract<39:32>(v2057)
  t436 = extract<31:24>(v2057)
  t437 = extract<23:16>(v2057)
  t438 = extract<15:8>(v2057)
  t439 = extract<63:56>(v2403)
  t440 = extract<55:48>(v2403)
  t441 = extract<47:40>(v2403)
  t442 = extract<39:32>(v2403)
  t443 = extract<31:24>(v2403)
  t444 = extract<23:16>(v2403)
  t445 = extract<15:8>(v2403)
  t446 = extract<63:56>(v2059)
  t447 = extract<55:48>(v2059)
  t448 = extract<47:40>(v2059)
  t449 = extract<39:32>(v2059)
  t450 = extract<31:24>(v2059)
  t451 = extract<23:16>(v2059)
  t452 = extract<15:8>(v2059)
  t453 = extract<63:56>(v2049)
  t454 = extract<55:48>(v2049)
  t455 = extract<47:40>(v2049)
  t456 = extract<39:32>(v2049)
  t457 = extract<31:24>(v2049)
  t458 = extract<23:16>(v2049)
  t459 = extract<15:8>(v2049)
  t460 = extract<63:56>(v4497)
  t461 = extract<55:48>(v4497)
  t462 = extract<47:40>(v4497)
  t463 = extract<39:32>(v4497)
  t464 = extract<31:24>(v4497)
  t465 = extract<23:16>(v4497)
  t466 = extract<15:8>(v4497)
  t467 = extract<63:56>(v4814)
  t468 = extract<55:48>(v4814)
  t469 = extract<47:40>(v4814)
  t470 = extract<39:32>(v4814)
  t471 = extract<31:24>(v4814)
  t472 = extract<23:16>(v4814)
  t473 = extract<15:8>(v4814)
  t474 = extract<63:56>(v4827)
  t475 = extract<55:48>(v4827)
  t476 = extract<47:40>(v4827)
  t477 = extract<39:32>(v4827)
  t478 = extract<31:24>(v4827)
  t479 = extract<23:16>(v4827)
  t480 = extract<15:8>(v4827)
  t481 = (v4875 - v4882)
  t482 = extract<63:56>(v4974)
  t483 = extract<55:48>(v4974)
  t484 = extract<47:40>(v4974)
  t485 = extract<39:32>(v4974)
  t486 = extract<31:24>(v4974)
  t487 = extract<23:16>(v4974)
  t488 = extract<15:8>(v4974)
  t489 = (v5335 - v5342)
  t490 = extract<63:56>(v5614)
  t491 = extract<55:48>(v5614)
  t492 = extract<47:40>(v5614)
  t493 = extract<39:32>(v5614)
  t494 = extract<31:24>(v5614)
  t495 = extract<23:16>(v5614)
  t496 = extract<15:8>(v5614)
  t497 = extract<63:56>(v6486)
  t498 = extract<55:48>(v6486)
  t499 = extract<47:40>(v6486)
  t500 = extract<39:32>(v6486)
  t501 = extract<31:24>(v6486)
  t502 = extract<23:16>(v6486)
  t503 = extract<15:8>(v6486)
  t504 = extract<63:56>(v6717)
  t505 = extract<55:48>(v6717)
  t506 = extract<47:40>(v6717)
  t507 = extract<39:32>(v6717)
  t508 = extract<31:24>(v6717)
  t509 = extract<23:16>(v6717)
  t510 = extract<15:8>(v6717)
  t511 = extract<63:56>(v6748)
  t512 = extract<55:48>(v6748)
  t513 = extract<47:40>(v6748)
  t514 = extract<39:32>(v6748)
  t515 = extract<31:24>(v6748)
  t516 = extract<23:16>(v6748)
  t517 = extract<15:8>(v6748)
  t518 = extract<7:0>(v6911)
  t519 = zext<?>(v7491)
  t520 = (v7751 - v7758)
  t521 = extract<63:56>(v7799)
  t522 = extract<55:48>(v7799)
  t523 = extract<47:40>(v7799)
  t524 = extract<39:32>(v7799)
  t525 = extract<31:24>(v7799)
  t526 = extract<23:16>(v7799)
  t527 = extract<15:8>(v7799)
  t528 = extract<63:56>(v7812)
  t529 = extract<55:48>(v7812)
  t530 = extract<47:40>(v7812)
  t531 = extract<39:32>(v7812)
  t532 = extract<31:24>(v7812)
  t533 = extract<23:16>(v7812)
  t534 = extract<15:8>(v7812)
  t535 = extract<63:56>(v7840)
  t536 = extract<55:48>(v7840)
  t537 = extract<47:40>(v7840)
  t538 = extract<39:32>(v7840)
  t539 = extract<31:24>(v7840)
  t540 = extract<23:16>(v7840)
  t541 = extract<15:8>(v7840)
  t542 = extract<63:56>(v7855)
  t543 = extract<55:48>(v7855)
  t544 = extract<47:40>(v7855)
  t545 = extract<39:32>(v7855)
  t546 = extract<31:24>(v7855)
  t547 = extract<23:16>(v7855)
  t548 = extract<15:8>(v7855)
  t549 = extract<63:56>(v7868)
  t550 = extract<55:48>(v7868)
  t551 = extract<47:40>(v7868)
  t552 = extract<39:32>(v7868)
  t553 = extract<31:24>(v7868)
  t554 = extract<23:16>(v7868)
  t555 = extract<15:8>(v7868)
  t556 = (extract<31:0>(v7889) & extract<31:0>(v7698))
  t557 = extract<63:56>(v7892)
  t558 = extract<55:48>(v7892)
  t559 = extract<47:40>(v7892)
  t560 = extract<39:32>(v7892)
  t561 = extract<31:24>(v7891)
  t562 = extract<23:16>(v7891)
  t563 = extract<15:8>(v7891)
  t564 = extract<63:56>(v7961)
  t565 = extract<55:48>(v7961)
  t566 = extract<47:40>(v7961)
  t567 = extract<39:32>(v7961)
  t568 = extract<31:24>(v7961)
  t569 = extract<23:16>(v7961)
  t570 = extract<15:8>(v7961)
  t571 = extract<63:56>(v8003)
  t572 = extract<55:48>(v8003)
  t573 = extract<47:40>(v8003)
  t574 = extract<39:32>(v8003)
  t575 = extract<31:24>(v8003)
  t576 = extract<23:16>(v8003)
  t577 = extract<15:8>(v8003)
  t578 = extract<31:0>(v7853)
  t579 = (v8060 & 0x1ffffff)
  t580 = (v8071 & 0x1ffffff)
  t581 = extract<31:0>(v8084)
  t582 = (v8091 & 0x1ffffff)
  t583 = (0x1ffffff & v8147)
  t584 = extract<31:0>(v8187)
  t585 = extract<63:56>(v8285)
  t586 = extract<55:48>(v8285)
  t587 = extract<47:40>(v8285)
  t588 = extract<39:32>(v8285)
  t589 = extract<31:24>(v8285)
  t590 = extract<23:16>(v8285)
  t591 = extract<15:8>(v8285)
  t592 = (v8588 - v8595)
  t593 = (0x1 & ((v8513 == 1) ? 0x1 : 0x0))
  t594 = zext<?>(v8629)
  t595 = (extract<31:0>(v8627) & v8630)
  t596 = extract<63:56>(v8634)
  t597 = extract<55:48>(v8634)
  t598 = extract<47:40>(v8634)
  t599 = extract<39:32>(v8634)
  t600 = extract<31:24>(v8633)
  t601 = extract<23:16>(v8633)
  t602 = extract<15:8>(v8633)
  t603 = extract<63:56>(v8705)
  t604 = extract<55:48>(v8705)
  t605 = extract<47:40>(v8705)
  t606 = extract<39:32>(v8705)
  t607 = extract<31:24>(v8705)
  t608 = extract<23:16>(v8705)
  t609 = extract<15:8>(v8705)
  t610 = extract<63:56>(v8054)
  t611 = extract<55:48>(v8054)
  t612 = extract<47:40>(v8054)
  t613 = extract<39:32>(v8054)
  t614 = extract<31:24>(v8054)
  t615 = extract<23:16>(v8054)
  t616 = extract<15:8>(v8054)
  t617 = (extract<31:0>(v9037) & 0x1)
  t618 = extract<63:56>(v9095)
  t619 = extract<55:48>(v9095)
  t620 = extract<47:40>(v9095)
  t621 = extract<39:32>(v9095)
  t622 = extract<31:24>(v9094)
  t623 = extract<23:16>(v9094)
  t624 = extract<15:8>(v9094)
  t625 = extract<63:56>(v9653)
  t626 = extract<55:48>(v9653)
  t627 = extract<47:40>(v9653)
  t628 = extract<39:32>(v9653)
  t629 = extract<31:24>(v9653)
  t630 = extract<23:16>(v9653)
  t631 = extract<15:8>(v9653)
  t632 = extract<63:56>(v9710)
  t633 = extract<55:48>(v9710)
  t634 = extract<47:40>(v9710)
  t635 = extract<39:32>(v9710)
  t636 = extract<31:24>(v9710)
  t637 = extract<23:16>(v9710)
  t638 = extract<15:8>(v9710)
  t639 = extract<63:56>(v9760)
  t640 = extract<55:48>(v9760)
  t641 = extract<47:40>(v9760)
  t642 = extract<39:32>(v9760)
  t643 = extract<31:24>(v9760)
  t644 = extract<23:16>(v9760)
  t645 = extract<15:8>(v9760)
  t646 = extract<63:56>(v9911)
  t647 = extract<55:48>(v9911)
  t648 = extract<47:40>(v9911)
  t649 = extract<39:32>(v9911)
  t650 = extract<31:24>(v9911)
  t651 = extract<23:16>(v9911)
  t652 = extract<15:8>(v9911)
  t653 = extract<63:56>(v10020)
  t654 = extract<55:48>(v10020)
  t655 = extract<47:40>(v10020)
  t656 = extract<39:32>(v10020)
  t657 = extract<31:24>(v10020)
  t658 = extract<23:16>(v10020)
  t659 = extract<15:8>(v10020)
  t660 = extract<63:56>(v10157)
  t661 = extract<55:48>(v10157)
  t662 = extract<47:40>(v10157)
  t663 = extract<39:32>(v10157)
  t664 = extract<31:24>(v10157)
  t665 = extract<23:16>(v10157)
  t666 = extract<15:8>(v10157)
  t667 = extract<63:56>(v10192)
  t668 = extract<55:48>(v10192)
  t669 = extract<47:40>(v10192)
  t670 = extract<39:32>(v10192)
  t671 = extract<31:24>(v10192)
  t672 = extract<23:16>(v10192)
  t673 = extract<15:8>(v10192)
  t674 = extract<63:56>(v10305)
  t675 = extract<55:48>(v10305)
  t676 = extract<47:40>(v10305)
  t677 = extract<39:32>(v10305)
  t678 = extract<31:24>(v10305)
  t679 = extract<23:16>(v10305)
  t680 = extract<15:8>(v10305)
  t681 = extract<63:56>(v10348)
  t682 = extract<55:48>(v10348)
  t683 = extract<47:40>(v10348)
  t684 = extract<39:32>(v10348)
  t685 = extract<31:24>(v10348)
  t686 = extract<23:16>(v10348)
  t687 = extract<15:8>(v10348)
  t688 = extract<63:56>(v10377)
  t689 = extract<55:48>(v10377)
  t690 = extract<47:40>(v10377)
  t691 = extract<39:32>(v10377)
  t692 = extract<31:24>(v10377)
  t693 = extract<23:16>(v10377)
  t694 = extract<15:8>(v10377)
  t695 = extract<63:56>(v10648)
  t696 = extract<55:48>(v10648)
  t697 = extract<47:40>(v10648)
  t698 = extract<39:32>(v10648)
  t699 = extract<31:24>(v10648)
  t700 = extract<23:16>(v10648)
  t701 = extract<15:8>(v10648)
  t702 = extract<63:56>(v10656)
  t703 = extract<55:48>(v10656)
  t704 = extract<47:40>(v10656)
  t705 = extract<39:32>(v10656)
  t706 = extract<31:24>(v10656)
  t707 = extract<23:16>(v10656)
  t708 = extract<15:8>(v10656)
  t709 = extract<63:56>(v10688)
  t710 = extract<55:48>(v10688)
  t711 = extract<47:40>(v10688)
  t712 = extract<39:32>(v10688)
  t713 = extract<31:24>(v10688)
  t714 = extract<23:16>(v10688)
  t715 = extract<15:8>(v10688)
  t716 = extract<63:56>(v10686)
  t717 = extract<55:48>(v10686)
  t718 = extract<47:40>(v10686)
  t719 = extract<39:32>(v10686)
  t720 = extract<31:24>(v10686)
  t721 = extract<23:16>(v10686)
  t722 = extract<15:8>(v10686)
  t723 = extract<7:0>(v10834)
  t724 = (0x2 * extract<7:0>(v10834))
  t725 = (0x3 * extract<7:0>(v10834))
  t726 = (0x4 * extract<7:0>(v10834))
  t727 = (0x5 * extract<7:0>(v10834))
  t728 = (0x6 * extract<7:0>(v10834))
  t729 = (0x7 * extract<7:0>(v10834))
  t730 = (0x8 * extract<7:0>(v10834))
  t731 = (0x9 * extract<7:0>(v10834))
  t732 = (0xa * extract<7:0>(v10834))
  t733 = (0xb * extract<7:0>(v10834))
  t734 = (0xc * extract<7:0>(v10834))
  t735 = (0xd * extract<7:0>(v10834))
  t736 = (0xe * extract<7:0>(v10834))
  t737 = (0xf * extract<7:0>(v10834))
  t738 = (0x10 * extract<7:0>(v10834))
  t739 = (0x11 * extract<7:0>(v10834))
  t740 = (0x12 * extract<7:0>(v10834))
  t741 = (0x13 * extract<7:0>(v10834))
  t742 = (0x14 * extract<7:0>(v10834))
  t743 = (0x15 * extract<7:0>(v10834))
  t744 = (0x16 * extract<7:0>(v10834))
  t745 = (0x17 * extract<7:0>(v10834))
  t746 = (0x18 * extract<7:0>(v10834))
  t747 = (0x19 * extract<7:0>(v10834))
  t748 = (0x1a * extract<7:0>(v10834))
  t749 = (0x1b * extract<7:0>(v10834))
  t750 = (0x1c * extract<7:0>(v10834))
  t751 = (0x1d * extract<7:0>(v10834))
  t752 = (0x1e * extract<7:0>(v10834))
  t753 = (0x1f * extract<7:0>(v10834))
  t754 = (0x20 * extract<7:0>(v10834))
  t755 = (0x21 * extract<7:0>(v10834))
  t756 = (0x22 * extract<7:0>(v10834))
  t757 = (0x23 * extract<7:0>(v10834))
  t758 = (0x24 * extract<7:0>(v10834))
  t759 = (0x25 * extract<7:0>(v10834))
  t760 = (0x26 * extract<7:0>(v10834))
  t761 = (0x27 * extract<7:0>(v10834))
  t762 = (0x28 * extract<7:0>(v10834))
  t763 = (0x29 * extract<7:0>(v10834))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b75ac3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140899ab5: mov rbp, rsp
    rbp = v2770;

    // 0x140899abf: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140899ac7: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140899acf: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140899b19: mov rcx, r11
    rcx = v2853;

    // 0x140899b2c: imul rax, rdx
    rax = v2884;

    // 0x140899b53: mov rsi, rdx
    rsi = v2927;

    // 0x140899b84: add rdi, rdx
    rdi = v2989;

    // 0x140899b99: mov rcx, r8
    rcx = v2794;

    // 0x140899baa: mov rax, rcx
    rax = v3031;

    // 0x140899bb0: mov rsi, rax
    rsi = v3042;

    // 0x140899bd8: mov r8, rdx
    r8 = v3080;

    // 0x140899bdb: add rax, rsi
    rax = v3047;

    // 0x140899c09: mov r12, rax
    r12 = v3086;

    // 0x140899c10: mov rsi, rax
    rsi = v3086;

    // 0x140899c50: mov rdx, rax
    rdx = v3086;

    // 0x140899ceb: add rax, rcx
    rax = v3522;

    // 0x140899cf5: mov r15, qword ptr [rbp - 0x40]
    r15 = v2838;

    // 0x140899d06: imul rax, rcx
    rax = v3560;

    // 0x140899d0a: mov rbx, rcx
    rbx = v3553;

    // 0x140899d11: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x140899d6a: add rdx, rax
    rdx = v3669;

    // 0x140899d7e: mov rax, qword ptr [rbp - 0x38]
    rax = v2794;

    // 0x140899d82: mov rdi, rax
    rdi = v3698;

    // 0x140899d85: xor rdi, rdx
    rdi = v3696;

    // 0x140899d8c: mov rcx, rdi
    rcx = v3709;

    // 0x140899d93: mov rsi, rdi
    rsi = v3709;

    // 0x140899da7: mov r9, rax
    r9 = v3698;

    // 0x140899daa: mov r10, rax
    r10 = v3698;

    // 0x140899dad: xor r9, r8
    r9 = v3738;

    // 0x140899db4: mov rcx, r9
    rcx = v3751;

    // 0x140899dbb: mov rax, r9
    rax = v3751;

    // 0x140899ded: mov rdi, r10
    rdi = v3742;

    // 0x140899df0: xor rdi, rsi
    rdi = v3819;

    // 0x140899df7: mov rcx, rdi
    rcx = v3830;

    // 0x140899dfe: mov r8, rdi
    r8 = v3830;

    // 0x140899e29: mov r8, r10
    r8 = v3742;

    // 0x140899e2c: xor r8, rsi
    r8 = v3886;

    // 0x140899e33: mov rcx, r8
    rcx = v3897;

    // 0x140899e3a: mov r9, r8
    r9 = v3897;

    // 0x140899e6e: mov r8, r10
    r8 = v3742;

    // 0x140899e71: xor r8, rdi
    r8 = v3969;

    // 0x140899e78: mov rcx, r8
    rcx = v3980;

    // 0x140899e7f: mov r9, r8
    r9 = v3980;

    // 0x140899eae: mov r10, rax
    r10 = v4048;

    // 0x140899ebf: mov rdx, rax
    rdx = v4054;

    // 0x140899ec9: mov rcx, rdx
    rcx = v4067;

    // 0x140899ed0: mov rsi, rdx
    rsi = v4067;

    // 0x140899ee7: mov r9, rax
    r9 = v4054;

    // 0x140899ef1: mov rcx, r9
    rcx = v4114;

    // 0x140899ef8: mov rdx, r9
    rdx = v4114;

    // 0x140899f1a: mov r8, rax
    r8 = v4054;

    // 0x140899f24: mov rcx, r8
    rcx = v4176;

    // 0x140899f2b: mov r9, r8
    r9 = v4176;

    // 0x140899f59: mov rsi, r10
    rsi = v4052;

    // 0x140899f5f: mov r11, rsi
    r11 = v4243;

    // 0x140899f73: sub rsi, r10
    rsi = v4264;

    // 0x140899f76: imul rsi, rbx
    rsi = v4266;

    // 0x140899f8a: mov r8, rax
    r8 = v4054;

    // 0x140899f94: mov rcx, r8
    rcx = v4298;

    // 0x140899f9b: mov r9, r8
    r9 = v4298;

    // 0x140899fac: mov r8, r15
    r8 = v3551;

    // 0x140899fd1: mov r9, rdi
    r9 = v4370;

    // 0x140899fec: mov rcx, rax
    rcx = v4399;

    // 0x140899ff3: mov r8, rax
    r8 = v4399;

    // 0x14089a00e: mov rax, r11
    rax = v4251;

    // 0x14089a028: add rdx, rsi
    rdx = v4274;

    // 0x14089a02b: mov r15, qword ptr [r14 + 0x88]
    r15 = v2058;

    // 0x14089a03c: mov rdi, r15
    rdi = v4497;

    // 0x14089a03f: xor rdi, rax
    rdi = t1;

    // 0x14089a042: imul rdi, rax
    rdi = t2;

    // 0x14089a046: mov rcx, rdi
    rcx = v4510;

    // 0x14089a049: shr rcx, 0x3c
    rcx = t3;

    // 0x14089a04d: mov rsi, rdi
    rsi = v4510;

    // 0x14089a050: shr rsi, 0x20
    rsi = t4;

    // 0x14089a054: shr rsi, cl
    rsi = t5;

    // 0x14089a057: xor rsi, rdi
    rsi = t6;

    // 0x14089a064: mov r9, r15
    r9 = v4497;

    // 0x14089a067: xor r9, r8
    r9 = t7;

    // 0x14089a06a: imul r9, r8
    r9 = t8;

    // 0x14089a06e: mov rcx, r9
    rcx = v4557;

    // 0x14089a071: shr rcx, 0x3c
    rcx = t9;

    // 0x14089a075: mov rdi, r9
    rdi = v4557;

    // 0x14089a078: shr rdi, 0x20
    rdi = t10;

    // 0x14089a07c: shr rdi, cl
    rdi = t11;

    // 0x14089a07f: imul rsi, rax
    rsi = t12;

    // 0x14089a083: xor rdi, r9
    rdi = t13;

    // 0x14089a086: imul rdi, r8
    rdi = t14;

    // 0x14089a08a: xor rdi, rsi
    rdi = t15;

    // 0x14089a097: mov r8, r15
    r8 = v4497;

    // 0x14089a09a: xor r8, rax
    r8 = t16;

    // 0x14089a09d: imul r8, rax
    r8 = t17;

    // 0x14089a0a1: mov rcx, r8
    rcx = v4619;

    // 0x14089a0a4: shr rcx, 0x3c
    rcx = t18;

    // 0x14089a0a8: mov r9, r8
    r9 = v4619;

    // 0x14089a0ab: shr r9, 0x20
    r9 = t19;

    // 0x14089a0af: shr r9, cl
    r9 = t20;

    // 0x14089a0bc: xor rcx, rdi
    rcx = t21;

    // 0x14089a0bf: xor r9, r8
    r9 = t22;

    // 0x14089a0c2: imul r9, rax
    r9 = t23;

    // 0x14089a0c6: xor r9, rsi
    r9 = t24;

    // 0x14089a0d3: xor rdi, r9
    rdi = t25;

    // 0x14089a0d6: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x14089a0e1: mov r9, r10
    r9 = v4052;

    // 0x14089a0e8: lea r11, [rdx + r10]
    r11 = v4489;

    // 0x14089a105: or rdi, rcx
    rdi = t26;

    // 0x14089a108: sete bl
    rbx = t27;

    // 0x14089a115: mov r8, r15
    r8 = v4497;

    // 0x14089a11c: xor r8, rdi
    r8 = t28;

    // 0x14089a11f: imul r8, rdi
    r8 = t29;

    // 0x14089a123: mov rcx, r8
    rcx = v4770;

    // 0x14089a126: shr rcx, 0x3c
    rcx = t30;

    // 0x14089a12a: mov r10, r8
    r10 = v4770;

    // 0x14089a12d: shr r10, 0x20
    r10 = t31;

    // 0x14089a131: shr r10, cl
    r10 = t32;

    // 0x14089a134: mov rcx, r14
    rcx = v3579;

    // 0x14089a137: mov r14, qword ptr [r14]
    r14 = v2710;

    // 0x14089a13e: mov r14, qword ptr [rcx + 8]
    r14 = v2048;

    // 0x14089a146: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x14089a15b: mov r14, qword ptr [rbp - 0x28]
    r14 = v2997;

    // 0x14089a15f: mov r12, qword ptr [rbp - 0x50]
    r12 = v3530;

    // 0x14089a167: xor r10, r8
    r10 = t33;

    // 0x14089a16a: imul r10, rdi
    r10 = t34;

    // 0x14089a170: xor r10, rsi
    r10 = t35;

    // 0x14089a185: sete dil
    rdi = t36;

    // 0x14089a18e: mov rax, rdi
    rax = v4898;

    // 0x14089a19f: xor r15, rdi
    r15 = t37;

    // 0x14089a1a2: imul r15, rdi
    r15 = t38;

    // 0x14089a1a6: mov rcx, r15
    rcx = v4927;

    // 0x14089a1a9: shr rcx, 0x3c
    rcx = t39;

    // 0x14089a1ad: mov r10, r15
    r10 = v4927;

    // 0x14089a1b0: shr r10, 0x20
    r10 = t40;

    // 0x14089a1b4: shr r10, cl
    r10 = t41;

    // 0x14089a1b7: xor r10, r15
    r10 = t42;

    // 0x14089a1ba: imul r10, rdi
    r10 = t43;

    // 0x14089a1be: xor r10, rsi
    r10 = t44;

    // 0x14089a1c1: sub r10, r9
    r10 = v4967;

    // 0x14089a1c8: mov rcx, r10
    rcx = v4974;

    // 0x14089a1cb: sub rcx, rdx
    rcx = t45;

    // 0x14089a1ce: sub rcx, r13
    rcx = v4995;

    // 0x14089a1db: add rdi, rcx
    rdi = t46;

    // 0x14089a1e6: mov r9, r13
    r9 = v4735;

    // 0x14089a1e9: add r11, rax
    r11 = v4710;

    // 0x14089a1ec: mov r13, rax
    r13 = v5025;

    // 0x14089a1f9: mov r14, qword ptr [rbp - 0x18]
    r14 = v4827;

    // 0x14089a1fd: mov rbx, r14
    rbx = v5041;

    // 0x14089a200: xor rbx, r10
    rbx = t47;

    // 0x14089a203: imul rbx, r10
    rbx = t48;

    // 0x14089a207: mov rcx, rbx
    rcx = v5052;

    // 0x14089a20a: shr rcx, 0x3c
    rcx = t49;

    // 0x14089a20e: mov r8, rbx
    r8 = v5052;

    // 0x14089a211: shr r8, 0x20
    r8 = t50;

    // 0x14089a215: shr r8, cl
    r8 = t51;

    // 0x14089a225: xor r8, rbx
    r8 = t52;

    // 0x14089a228: imul r8, r10
    r8 = t53;

    // 0x14089a236: mov rbx, r14
    rbx = v5041;

    // 0x14089a239: xor rbx, r10
    rbx = t54;

    // 0x14089a23c: imul rbx, r10
    rbx = t55;

    // 0x14089a240: mov rcx, rbx
    rcx = v5113;

    // 0x14089a243: shr rcx, 0x3c
    rcx = t56;

    // 0x14089a247: mov rax, rbx
    rax = v5113;

    // 0x14089a24a: shr rax, 0x20
    rax = t57;

    // 0x14089a24e: shr rax, cl
    rax = t58;

    // 0x14089a251: xor rax, rbx
    rax = t59;

    // 0x14089a254: imul rax, r10
    rax = t60;

    // 0x14089a258: xor r8, rax
    r8 = t61;

    // 0x14089a265: xor r10, r8
    r10 = t62;

    // 0x14089a272: mov rbx, r14
    rbx = v5041;

    // 0x14089a275: mov r15, r14
    r15 = v5041;

    // 0x14089a278: xor rbx, r8
    rbx = t63;

    // 0x14089a27b: imul rbx, r8
    rbx = t64;

    // 0x14089a27f: mov rcx, rbx
    rcx = v5182;

    // 0x14089a282: shr rcx, 0x3c
    rcx = t65;

    // 0x14089a286: mov r14, rbx
    r14 = v5182;

    // 0x14089a289: shr r14, 0x20
    r14 = t66;

    // 0x14089a28d: shr r14, cl
    r14 = t67;

    // 0x14089a290: xor r14, rbx
    r14 = t68;

    // 0x14089a293: imul r14, r8
    r14 = t69;

    // 0x14089a297: xor r14, rax
    r14 = t70;

    // 0x14089a2a4: xor rcx, r14
    rcx = t71;

    // 0x14089a2a7: mov r8, qword ptr [rbp - 0x30]
    r8 = v2796;

    // 0x14089a2ae: mov r14, qword ptr [rbp - 0x10]
    r14 = v2927;

    // 0x14089a2c1: or rcx, r10
    rcx = t72;

    // 0x14089a2c4: sete r8b
    r8 = t73;

    // 0x14089a2d5: mov r14, r15
    r14 = v5173;

    // 0x14089a2d8: xor r14, r10
    r14 = t74;

    // 0x14089a2db: imul r14, r10
    r14 = t75;

    // 0x14089a2df: mov rcx, r14
    rcx = v5295;

    // 0x14089a2e2: shr rcx, 0x3c
    rcx = t76;

    // 0x14089a2e6: mov r12, r14
    r12 = v5295;

    // 0x14089a2e9: shr r12, 0x20
    r12 = t77;

    // 0x14089a2ed: shr r12, cl
    r12 = t78;

    // 0x14089a2f0: xor r12, r14
    r12 = t79;

    // 0x14089a2f3: imul r12, r10
    r12 = t80;

    // 0x14089a2f7: xor r12, rax
    r12 = t81;

    // 0x14089a30a: sete r10b
    r10 = t82;

    // 0x14089a30e: mov r14, r10
    r14 = v5359;

    // 0x14089a31b: mov r12, r15
    r12 = v5173;

    // 0x14089a31e: xor r12, r10
    r12 = t83;

    // 0x14089a321: imul r12, r10
    r12 = t84;

    // 0x14089a325: mov rcx, r12
    rcx = v5374;

    // 0x14089a328: shr rcx, 0x3c
    rcx = t85;

    // 0x14089a32c: mov r15, r12
    r15 = v5374;

    // 0x14089a32f: shr r15, 0x20
    r15 = t86;

    // 0x14089a333: shr r15, cl
    r15 = t87;

    // 0x14089a33d: xor r15, r12
    r15 = t88;

    // 0x14089a340: imul r15, r10
    r15 = t89;

    // 0x14089a344: xor r15, rax
    r15 = t90;

    // 0x14089a347: mov r8, qword ptr [rbp - 0x20]
    r8 = v4052;

    // 0x14089a34b: sub r15, r8
    r15 = v5423;

    // 0x14089a34e: mov rax, r15
    rax = v5432;

    // 0x14089a351: sub rax, rdx
    rax = t91;

    // 0x14089a354: sub rax, r9
    rax = v5442;

    // 0x14089a357: sub rax, rdi
    rax = v5450;

    // 0x14089a35a: sub rax, rsi
    rax = v5458;

    // 0x14089a367: add rcx, rax
    rcx = t92;

    // 0x14089a36a: mov rax, qword ptr [rbp - 0x40]
    rax = v4801;

    // 0x14089a36e: add rax, r8
    rax = v5484;

    // 0x14089a378: add rdx, r13
    rdx = v5505;

    // 0x14089a37b: add rdx, rsi
    rdx = v5513;

    // 0x14089a393: add rax, rcx
    rax = v5531;

    // 0x14089a39f: mov r13, qword ptr [rbp - 0x60]
    r13 = v4497;

    // 0x14089a3a3: mov rax, qword ptr [rbp - 0x68]
    rax = v4814;

    // 0x14089a3a7: sub rax, r13
    rax = t93;

    // 0x14089a3b0: or rdi, r14
    rdi = v5596;

    // 0x14089a3b3: imul rdi, rax
    rdi = v5586;

    // 0x14089a3b7: add rdi, r13
    rdi = t94;

    // 0x14089a3ba: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2794;

    // 0x14089a3be: mov rax, rdx
    rax = v5622;

    // 0x14089a3e0: mov r13, rdx
    r13 = v5622;

    // 0x14089a3f1: add rsi, rcx
    rsi = v5635;

    // 0x14089a41d: mov rax, rsi
    rax = v5656;

    // 0x14089a424: mov r9, rsi
    r9 = v5656;

    // 0x14089a468: mov r10, rsi
    r10 = v5656;

    // 0x14089a4b2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3677;

    // 0x14089a4bd: mov r11, qword ptr [rbp - 0x48]
    r11 = v2673;

    // 0x14089a4c1: mov r8, qword ptr [rbp - 0x10]
    r8 = v5554;

    // 0x14089a50d: add r13, r11
    r13 = v6061;

    // 0x14089a517: mov rax, qword ptr [rbp - 0x28]
    rax = v4898;

    // 0x14089a51b: mov r10, qword ptr [rbp - 0x78]
    r10 = v4722;

    // 0x14089a51f: or rax, r10
    rax = v6083;

    // 0x14089a534: mov r14, qword ptr [rbp - 0x18]
    r14 = v4827;

    // 0x14089a538: sub r9, r14
    r9 = t95;

    // 0x14089a53b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3553;

    // 0x14089a53f: imul r9, rcx
    r9 = v6111;

    // 0x14089a54d: sub rdx, qword ptr [rbp - 0x20]
    rdx = v6125;

    // 0x14089a551: imul rdx, rcx
    rdx = v6127;

    // 0x14089a566: imul rbx, rcx
    rbx = v6141;

    // 0x14089a56a: mov r8, qword ptr [rbp - 0x88]
    r8 = v4370;

    // 0x14089a571: or rcx, r8
    rcx = v6119;

    // 0x14089a574: or rcx, rax
    rcx = v6155;

    // 0x14089a577: imul rcx, r13
    rcx = v6065;

    // 0x14089a584: mov rax, qword ptr [rbp - 0x30]
    rax = v5251;

    // 0x14089a58c: add rsi, r11
    rsi = v6199;

    // 0x14089a58f: mov rcx, r13
    rcx = v6189;

    // 0x14089a592: sub rcx, r11
    rcx = v6211;

    // 0x14089a595: mov r13, qword ptr [rbp - 0x70]
    r13 = v5405;

    // 0x14089a59d: add rcx, rsi
    rcx = v6203;

    // 0x14089a5a0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2673;

    // 0x14089a5ab: sub rdi, r14
    rdi = t95;

    // 0x14089a5ae: sub rdi, r9
    rdi = t96;

    // 0x14089a5b5: add rdi, r9
    rdi = v6121;

    // 0x14089a5b8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4243;

    // 0x14089a5c2: mov r12, qword ptr [rbp - 0x40]
    r12 = v4801;

    // 0x14089a5da: add rsi, rdx
    rsi = v6135;

    // 0x14089a5dd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4052;

    // 0x14089a5e1: add rdx, rsi
    rdx = v6310;

    // 0x14089a5f1: mov r11, r10
    r11 = v6083;

    // 0x14089a5f8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4974;

    // 0x14089a5fc: sub rdx, rsi
    rdx = t97;

    // 0x14089a5ff: sub rdx, rcx
    rdx = v6346;

    // 0x14089a60c: add r10, rdx
    r10 = t98;

    // 0x14089a620: sub rbx, rdx
    rbx = v6149;

    // 0x14089a634: mov r14, qword ptr [rbp - 0x28]
    r14 = v4898;

    // 0x14089a63c: sub rbx, r9
    rbx = v6386;

    // 0x14089a643: sub rbx, r14
    rbx = v6414;

    // 0x14089a657: mov r11, rax
    r11 = v6197;

    // 0x14089a65a: or r11, r13
    r11 = v6221;

    // 0x14089a65d: or r11, qword ptr [rbp - 0x38]
    r11 = v6085;

    // 0x14089a661: mov rax, qword ptr [rbp - 0x18]
    rax = v4827;

    // 0x14089a665: add rax, rdi
    rax = t99;

    // 0x14089a668: neg rdi
    rdi = t100;

    // 0x14089a66f: add rdi, rax
    rdi = v6466;

    // 0x14089a672: mov r11, qword ptr [rbp - 0x48]
    r11 = v2673;

    // 0x14089a67d: sub r15, rsi
    r15 = t101;

    // 0x14089a680: sub r15, rcx
    r15 = v6507;

    // 0x14089a683: sub r15, r10
    r15 = v6515;

    // 0x14089a690: add rax, r15
    rax = t102;

    // 0x14089a697: add rsi, rcx
    rsi = v6541;

    // 0x14089a69a: add rsi, r10
    rsi = v6549;

    // 0x14089a6ae: add rcx, rax
    rcx = v6567;

    // 0x14089a6d3: mov r12, r11
    r12 = v6494;

    // 0x14089a6d6: sub rbx, r8
    rbx = v6426;

    // 0x14089a6ea: add rdx, qword ptr [rbp - 0xb0]
    rdx = v3581;

    // 0x14089a6f1: add rdx, r9
    rdx = v6651;

    // 0x14089a6f4: add rdx, r14
    rdx = v6659;

    // 0x14089a6f7: add rdx, r8
    rdx = v6667;

    // 0x14089a6fa: add rdx, rax
    rdx = v6675;

    // 0x14089a715: pop rbp
    rbp = v2057;

    // 0x14113e909: mov rbp, rsp
    rbp = v6722;

    // 0x14113e913: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14113e91b: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x14113e923: mov r8, qword ptr [r12 + 0x158]
    r8 = v6486;

    // 0x14113e92b: mov r10, qword ptr [r12 + 0x198]
    r10 = v6579;

    // 0x14113e94b: mov rcx, rdx
    rcx = v6746;

    // 0x14113e94e: mov r9, rdx
    r9 = v6746;

    // 0x14113e978: imul rsi, r13
    rsi = v6815;

    // 0x14113e9ad: mov rbx, rdi
    rbx = v6885;

    // 0x14113e9c1: mov rdi, r8
    rdi = v6748;

    // 0x14113e9c4: mov r14, r8
    r14 = v6748;

    // 0x14113e9ce: sub rdi, r11
    rdi = t103;

    // 0x14113e9d1: add rdi, rdx
    rdi = t104;

    // 0x14113e9de: add rsi, rdi
    rsi = t105;

    // 0x14113e9e1: imul rsi, rbx
    rsi = v6942;

    // 0x14113e9f5: sub r8, rsi
    r8 = t106;

    // 0x14113ea02: add rdi, r8
    rdi = t107;

    // 0x14113ea4a: mov rax, qword ptr [r12 + 0xf0]
    rax = v6227;

    // 0x14113ea5c: mov r10, rax
    r10 = v7073;

    // 0x14113ea5f: mov r15, rax
    r15 = v7073;

    // 0x14113ea62: xor r10, r8
    r10 = v7075;

    // 0x14113ea69: mov rcx, r10
    rcx = v7088;

    // 0x14113ea70: mov r9, r10
    r9 = v7088;

    // 0x14113ea84: mov rbx, rax
    rbx = v7073;

    // 0x14113ea87: xor rbx, r11
    rbx = v7117;

    // 0x14113ea8e: mov rcx, rbx
    rcx = v7128;

    // 0x14113ea95: mov rax, rbx
    rax = v7128;

    // 0x14113eac7: mov r10, r15
    r10 = v7079;

    // 0x14113eaca: xor r10, r9
    r10 = v7196;

    // 0x14113ead1: mov rcx, r10
    rcx = v7207;

    // 0x14113ead8: mov r11, r10
    r11 = v7207;

    // 0x14113eb03: mov r11, r15
    r11 = v7079;

    // 0x14113eb0d: xor r11, r10
    r11 = v7263;

    // 0x14113eb14: mov rcx, r11
    rcx = v7285;

    // 0x14113eb1b: mov rbx, r11
    rbx = v7285;

    // 0x14113eb40: add rsi, r10
    rsi = t108;

    // 0x14113eb4a: imul rdi, r13
    rdi = v6981;

    // 0x14113eb4e: imul rdx, r13
    rdx = v7027;

    // 0x14113eb68: mov r10, r15
    r10 = v7079;

    // 0x14113eb6b: xor r10, r9
    r10 = v7397;

    // 0x14113eb72: mov rcx, r10
    rcx = v7408;

    // 0x14113eb79: mov r11, r10
    r11 = v7408;

    // 0x14113eba4: mov r13, r12
    r13 = v6627;

    // 0x14113eba7: mov r12, rax
    r12 = v7469;

    // 0x14113ebb1: movzx r10d, r14b
    r10 = t109;

    // 0x14113ebbf: mov r9, r10
    r9 = v7493;

    // 0x14113ebc2: xor r9, rax
    r9 = t110;

    // 0x14113ebc5: imul r9, rax
    r9 = t111;

    // 0x14113ebc9: mov rcx, r9
    rcx = v7506;

    // 0x14113ebcc: shr rcx, 0x3c
    rcx = t112;

    // 0x14113ebd0: mov r11, r9
    r11 = v7506;

    // 0x14113ebd3: shr r11, 0x20
    r11 = t113;

    // 0x14113ebd7: shr r11, cl
    r11 = t114;

    // 0x14113ebe4: mov r14, r10
    r14 = v7493;

    // 0x14113ebe7: xor r14, rbx
    r14 = t115;

    // 0x14113ebea: imul r14, rbx
    r14 = t116;

    // 0x14113ebee: mov rcx, r14
    rcx = v7546;

    // 0x14113ebf1: shr rcx, 0x3c
    rcx = t117;

    // 0x14113ebf5: mov r15, r14
    r15 = v7546;

    // 0x14113ebf8: shr r15, 0x20
    r15 = t118;

    // 0x14113ebfc: shr r15, cl
    r15 = t119;

    // 0x14113ebff: xor r11, r9
    r11 = t120;

    // 0x14113ec02: imul r11, rax
    r11 = t121;

    // 0x14113ec06: xor r15, r14
    r15 = t122;

    // 0x14113ec09: imul r15, rbx
    r15 = t123;

    // 0x14113ec0d: xor r15, r11
    r15 = t124;

    // 0x14113ec1a: xor rax, r15
    rax = t125;

    // 0x14113ec27: mov rbx, r10
    rbx = v7493;

    // 0x14113ec2a: xor rbx, r9
    rbx = t126;

    // 0x14113ec2d: imul rbx, r9
    rbx = t127;

    // 0x14113ec31: mov rcx, rbx
    rcx = v7624;

    // 0x14113ec34: shr rcx, 0x3c
    rcx = t128;

    // 0x14113ec38: mov r14, rbx
    r14 = v7624;

    // 0x14113ec3b: shr r14, 0x20
    r14 = t129;

    // 0x14113ec3f: shr r14, cl
    r14 = t130;

    // 0x14113ec42: xor r14, rbx
    r14 = t131;

    // 0x14113ec45: imul r14, r9
    r14 = t132;

    // 0x14113ec49: xor r14, r11
    r14 = t133;

    // 0x14113ec56: xor rcx, r14
    rcx = t134;

    // 0x14113ec60: or rcx, rax
    rcx = t135;

    // 0x14113ec63: sete r14b
    r14 = t136;

    // 0x14113ec71: mov r9, r10
    r9 = v7493;

    // 0x14113ec74: xor r9, rax
    r9 = t137;

    // 0x14113ec77: imul r9, rax
    r9 = t138;

    // 0x14113ec7b: mov rcx, r9
    rcx = v7711;

    // 0x14113ec7e: shr rcx, 0x3c
    rcx = t139;

    // 0x14113ec82: mov rbx, r9
    rbx = v7711;

    // 0x14113ec85: shr rbx, 0x20
    rbx = t140;

    // 0x14113ec89: shr rbx, cl
    rbx = t141;

    // 0x14113ec8c: xor rbx, r9
    rbx = t142;

    // 0x14113ec8f: imul rbx, rax
    rbx = t143;

    // 0x14113ec93: xor rbx, r11
    rbx = t144;

    // 0x14113eca9: mov rax, qword ptr [r13]
    rax = v5966;

    // 0x14113ecb1: mov rax, qword ptr [r13 + 8]
    rax = v5614;

    // 0x14113ecb9: mov rax, qword ptr [r13 + 0x30]
    rax = v2050;

    // 0x14113eccf: mov rax, qword ptr [r13 + 0x88]
    rax = v2058;

    // 0x14113ecd6: mov r9, qword ptr [r13 + 0xe8]
    r9 = v2051;

    // 0x14113ece4: mov rbx, qword ptr [r13 + 0x120]
    rbx = v2057;

    // 0x14113eceb: mov rdx, qword ptr [r13 + 0x150]
    rdx = v2403;

    // 0x14113ecf9: mov r9, qword ptr [r13 + 0x170]
    r9 = v2049;

    // 0x14113ed0b: mov r9, qword ptr [rbp - 8]
    r9 = v6823;

    // 0x14113ed17: sete cl
    rcx = t145;

    // 0x14113ed1a: and ecx, r14d
    rcx = t146;

    // 0x14113ed1d: mov rsi, rcx
    rsi = v7892;

    // 0x14113ed31: xor r10, rdx
    r10 = t147;

    // 0x14113ed34: imul r10, rdx
    r10 = t148;

    // 0x14113ed38: mov rcx, r10
    rcx = v7921;

    // 0x14113ed3b: shr rcx, 0x3c
    rcx = t149;

    // 0x14113ed3f: mov r9, r10
    r9 = v7921;

    // 0x14113ed42: shr r9, 0x20
    r9 = t150;

    // 0x14113ed46: shr r9, cl
    r9 = t151;

    // 0x14113ed49: xor r9, r10
    r9 = t152;

    // 0x14113ed4c: imul r9, rdx
    r9 = t153;

    // 0x14113ed50: xor r9, r11
    r9 = t154;

    // 0x14113ed5a: mov rcx, r9
    rcx = v7961;

    // 0x14113ed5d: sub rcx, r8
    rcx = v7979;

    // 0x14113ed6a: add rdx, rcx
    rdx = t155;

    // 0x14113ed6d: imul rdx, rsi
    rdx = t156;

    // 0x14113ed71: add rdx, r8
    rdx = v7999;

    // 0x14113ed78: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6750;

    // 0x14113ed7c: mov r14, qword ptr [rbp - 0x10]
    r14 = v6885;

    // 0x14113ed94: sub r13, rdx
    r13 = t157;

    // 0x14113ed97: imul r13, rcx
    r13 = v8046;

    // 0x14113eda0: mov r10d, ebx
    r10 = t158;

    // 0x14113eda3: and r10d, edx
    r10 = t159;

    // 0x14113eda6: lea ecx, [rdi + rbx]
    rcx = t160;

    // 0x14113eda9: and ecx, edx
    rcx = t161;

    // 0x14113edab: mov r11, rbx
    r11 = v7853;

    // 0x14113edae: shr r11, 0x19
    r11 = t162;

    // 0x14113edb2: mov r8d, r11d
    r8 = t163;

    // 0x14113edb5: and r8d, edx
    r8 = t164;

    // 0x14113edb8: mov r9, rdi
    r9 = v7887;

    // 0x14113edd1: add r11d, edi
    r11 = t165;

    // 0x14113edd4: and edx, r11d
    rdx = t166;

    // 0x14113edd7: shl r11, 0x19
    r11 = t167;

    // 0x14113eddb: or rcx, r11
    rcx = t168;

    // 0x14113edde: mov r10, r9
    r10 = v8102;

    // 0x14113ede5: shr rbx, 0x32
    rbx = t169;

    // 0x14113ede9: add ebx, r10d
    rbx = t170;

    // 0x14113ee06: add edx, ebx
    rdx = t170;

    // 0x14113ee12: and rsi, rcx
    rsi = t171;

    // 0x14113ee15: shl rdx, 0x32
    rdx = t172;

    // 0x14113ee19: or rsi, rdx
    rsi = t173;

    // 0x14113ee26: mov rdi, rsi
    rdi = v8274;

    // 0x14113ee29: mov r9, rsi
    r9 = v8274;

    // 0x14113ee2c: xor rdi, rdx
    rdi = t174;

    // 0x14113ee2f: imul rdi, rdx
    rdi = t175;

    // 0x14113ee33: mov rcx, rdi
    rcx = v8294;

    // 0x14113ee36: shr rcx, 0x3c
    rcx = t176;

    // 0x14113ee3a: mov rsi, rdi
    rsi = v8294;

    // 0x14113ee3d: shr rsi, 0x20
    rsi = t177;

    // 0x14113ee41: shr rsi, cl
    rsi = t178;

    // 0x14113ee44: xor rsi, rdi
    rsi = t179;

    // 0x14113ee47: imul rsi, rdx
    rsi = t180;

    // 0x14113ee55: mov r8, r9
    r8 = v8285;

    // 0x14113ee58: xor r8, rdi
    r8 = t181;

    // 0x14113ee5b: imul r8, rdi
    r8 = t182;

    // 0x14113ee5f: mov rcx, r8
    rcx = v8345;

    // 0x14113ee62: shr rcx, 0x3c
    rcx = t183;

    // 0x14113ee66: mov rdx, r8
    rdx = v8345;

    // 0x14113ee69: shr rdx, 0x20
    rdx = t184;

    // 0x14113ee6d: shr rdx, cl
    rdx = t185;

    // 0x14113ee70: xor rdx, r8
    rdx = t186;

    // 0x14113ee73: imul rdx, rdi
    rdx = t187;

    // 0x14113ee77: xor rsi, rdx
    rsi = t188;

    // 0x14113ee86: xor rdi, rsi
    rdi = t189;

    // 0x14113ee89: setne cl
    rcx = t190;

    // 0x14113ee9a: mov r8, r9
    r8 = v8285;

    // 0x14113ee9d: xor r8, rsi
    r8 = t191;

    // 0x14113eea0: imul r8, rsi
    r8 = t192;

    // 0x14113eea4: mov rcx, r8
    rcx = v8432;

    // 0x14113eea7: shr rcx, 0x3c
    rcx = t193;

    // 0x14113eeab: mov r10, r8
    r10 = v8432;

    // 0x14113eeae: shr r10, 0x20
    r10 = t194;

    // 0x14113eeb2: shr r10, cl
    r10 = t195;

    // 0x14113eeb5: xor r10, r8
    r10 = t196;

    // 0x14113eeb8: imul r10, rsi
    r10 = t197;

    // 0x14113eebc: xor r10, rdx
    r10 = t198;

    // 0x14113eecb: xor rcx, r10
    rcx = t199;

    // 0x14113eece: setne sil
    rsi = t200;

    // 0x14113eed6: or rcx, rdi
    rcx = t201;

    // 0x14113eed9: sete bl
    rbx = t202;

    // 0x14113eeea: mov rdi, r9
    rdi = v8285;

    // 0x14113eeed: xor rdi, rsi
    rdi = t203;

    // 0x14113eef0: imul rdi, rsi
    rdi = t204;

    // 0x14113eef4: mov rcx, rdi
    rcx = v8539;

    // 0x14113eef7: shr rcx, 0x3c
    rcx = t205;

    // 0x14113eefb: mov r8, rdi
    r8 = v8539;

    // 0x14113eefe: shr r8, 0x20
    r8 = t206;

    // 0x14113ef02: shr r8, cl
    r8 = t207;

    // 0x14113ef05: xor r8, rdi
    r8 = t208;

    // 0x14113ef08: imul r8, rsi
    r8 = t209;

    // 0x14113ef0f: and cl, bl
    rcx = t210;

    // 0x14113ef11: xor r8, rdx
    r8 = t211;

    // 0x14113ef23: setne dil
    rdi = t212;

    // 0x14113ef30: sete sil
    rsi = t213;

    // 0x14113ef34: movzx ecx, cl
    rcx = t214;

    // 0x14113ef37: and esi, ecx
    rsi = t215;

    // 0x14113ef39: mov r10, rsi
    r10 = v8634;

    // 0x14113ef4a: mov rdi, r9
    rdi = v8285;

    // 0x14113ef4d: xor rdi, rsi
    rdi = t216;

    // 0x14113ef50: imul rdi, rsi
    rdi = t217;

    // 0x14113ef54: mov rcx, rdi
    rcx = v8665;

    // 0x14113ef57: shr rcx, 0x3c
    rcx = t218;

    // 0x14113ef5b: mov r8, rdi
    r8 = v8665;

    // 0x14113ef5e: shr r8, 0x20
    r8 = t219;

    // 0x14113ef62: shr r8, cl
    r8 = t220;

    // 0x14113ef65: xor r8, rdi
    r8 = t221;

    // 0x14113ef68: imul r8, rsi
    r8 = t222;

    // 0x14113ef6c: xor r8, rdx
    r8 = t223;

    // 0x14113ef77: mov rbx, qword ptr [rbp - 8]
    rbx = v8003;

    // 0x14113ef7b: lea r9, [rbx + r13]
    r9 = t224;

    // 0x14113ef7f: mov rcx, r8
    rcx = v8705;

    // 0x14113ef82: sub rcx, r9
    rcx = t225;

    // 0x14113ef8f: add r12, rcx
    r12 = t226;

    // 0x14113ef9c: mov rdx, rax
    rdx = v7838;

    // 0x14113ef9f: xor rdx, r8
    rdx = t227;

    // 0x14113efa2: imul rdx, r8
    rdx = t228;

    // 0x14113efa6: mov rcx, rdx
    rcx = v8769;

    // 0x14113efa9: shr rcx, 0x3c
    rcx = t229;

    // 0x14113efad: mov rsi, rdx
    rsi = v8769;

    // 0x14113efb0: shr rsi, 0x20
    rsi = t230;

    // 0x14113efb4: shr rsi, cl
    rsi = t231;

    // 0x14113efb7: xor rsi, rdx
    rsi = t232;

    // 0x14113efc4: mov r14, rax
    r14 = v7838;

    // 0x14113efc7: xor r14, r11
    r14 = t233;

    // 0x14113efca: imul r14, r11
    r14 = t234;

    // 0x14113efce: mov rcx, r14
    rcx = v8816;

    // 0x14113efd1: shr rcx, 0x3c
    rcx = t235;

    // 0x14113efd5: mov rdx, r14
    rdx = v8816;

    // 0x14113efd8: shr rdx, 0x20
    rdx = t236;

    // 0x14113efdc: shr rdx, cl
    rdx = t237;

    // 0x14113efdf: imul rsi, r8
    rsi = t238;

    // 0x14113efe3: xor rdx, r14
    rdx = t239;

    // 0x14113efe6: imul rdx, r11
    rdx = t240;

    // 0x14113efea: xor rsi, rdx
    rsi = t241;

    // 0x14113eff7: mov r11, rax
    r11 = v7838;

    // 0x14113effa: xor r11, r8
    r11 = t242;

    // 0x14113effd: imul r11, r8
    r11 = t243;

    // 0x14113f001: mov rcx, r11
    rcx = v8878;

    // 0x14113f004: shr rcx, 0x3c
    rcx = t244;

    // 0x14113f008: mov r14, r11
    r14 = v8878;

    // 0x14113f00b: shr r14, 0x20
    r14 = t245;

    // 0x14113f00f: shr r14, cl
    r14 = t246;

    // 0x14113f01c: xor rcx, rsi
    rcx = t247;

    // 0x14113f01f: xor r14, r11
    r14 = t248;

    // 0x14113f022: imul r14, r8
    r14 = t249;

    // 0x14113f026: xor r14, rdx
    r14 = t250;

    // 0x14113f033: xor rsi, r14
    rsi = t251;

    // 0x14113f036: or rsi, rcx
    rsi = t252;

    // 0x14113f043: mov r11, rax
    r11 = v7838;

    // 0x14113f046: xor r11, r8
    r11 = t253;

    // 0x14113f049: imul r11, r8
    r11 = t254;

    // 0x14113f04d: mov rcx, r11
    rcx = v8961;

    // 0x14113f050: shr rcx, 0x3c
    rcx = t255;

    // 0x14113f054: mov r14, r11
    r14 = v8961;

    // 0x14113f057: shr r14, 0x20
    r14 = t256;

    // 0x14113f05b: shr r14, cl
    r14 = t257;

    // 0x14113f05e: xor r14, r11
    r14 = t258;

    // 0x14113f061: imul r14, r8
    r14 = t259;

    // 0x14113f065: xor r14, rdx
    r14 = t260;

    // 0x14113f072: xor rcx, r14
    rcx = t261;

    // 0x14113f075: imul r12, r10
    r12 = t262;

    // 0x14113f07b: or rcx, rsi
    rcx = t263;

    // 0x14113f07e: sete dil
    rdi = t264;

    // 0x14113f082: mov r11, rdi
    r11 = v9035;

    // 0x14113f08f: xor rax, rsi
    rax = t265;

    // 0x14113f092: imul rax, rsi
    rax = t266;

    // 0x14113f096: mov rcx, rax
    rcx = v9048;

    // 0x14113f099: shr rcx, 0x3c
    rcx = t267;

    // 0x14113f09d: mov r10, rax
    r10 = v9048;

    // 0x14113f0a0: shr r10, 0x20
    r10 = t268;

    // 0x14113f0a4: shr r10, cl
    r10 = t269;

    // 0x14113f0a7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7054;

    // 0x14113f0ab: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7366;

    // 0x14113f0b7: and r11d, dword ptr [rbp - 0x10]
    r11 = t270;

    // 0x14113f0bb: mov r14, r11
    r14 = v9095;

    // 0x14113f0c2: xor r10, rax
    r10 = t271;

    // 0x14113f0c5: imul r10, rsi
    r10 = t272;

    // 0x14113f0c9: xor r10, rdx
    r10 = t273;

    // 0x14113f0cc: mov rax, r10
    rax = v9126;

    // 0x14113f0cf: sub rax, rbx
    rax = t274;

    // 0x14113f0d2: sub rax, r13
    rax = t275;

    // 0x14113f0d5: sub rax, r12
    rax = t276;

    // 0x14113f0e2: add r8, rax
    r8 = t277;

    // 0x14113f0ef: mov rax, r15
    rax = v7885;

    // 0x14113f0f2: xor rax, r11
    rax = v9169;

    // 0x14113f0f9: mov rcx, rax
    rcx = v9180;

    // 0x14113f100: mov rdx, rax
    rdx = v9180;

    // 0x14113f117: mov rax, r15
    rax = v7885;

    // 0x14113f11a: xor rax, rdi
    rax = v9216;

    // 0x14113f121: mov rcx, rax
    rcx = v9227;

    // 0x14113f128: mov rsi, rax
    rsi = v9227;

    // 0x14113f14a: mov rdi, r15
    rdi = v7885;

    // 0x14113f14d: xor rdi, rax
    rdi = v9278;

    // 0x14113f154: mov rcx, rdi
    rcx = v9289;

    // 0x14113f15b: mov r11, rdi
    r11 = v9289;

    // 0x14113f189: imul r8, r14
    r8 = t278;

    // 0x14113f18d: mov r13, qword ptr [rbp - 0x28]
    r13 = v6750;

    // 0x14113f194: mov r11, qword ptr [rbp - 0xa0]
    r11 = v6769;

    // 0x14113f19e: add r9, r12
    r9 = t279;

    // 0x14113f1a1: add r9, r8
    r9 = t280;

    // 0x14113f1ae: sub rdx, r9
    rdx = t281;

    // 0x14113f1b5: imul rdx, rdi
    rdx = v9389;

    // 0x14113f1b9: mov rbx, rdi
    rbx = v9397;

    // 0x14113f1cf: mov r14, r15
    r14 = v7885;

    // 0x14113f1d2: xor r14, rdi
    r14 = v9421;

    // 0x14113f1d9: mov rcx, r14
    rcx = v9432;

    // 0x14113f1e0: mov r11, r14
    r11 = v9432;

    // 0x14113f21b: mov rdi, r15
    rdi = v7885;

    // 0x14113f21e: xor rdi, rax
    rdi = v9502;

    // 0x14113f225: mov rcx, rdi
    rcx = v9513;

    // 0x14113f22c: mov r11, rdi
    r11 = v9513;

    // 0x14113f240: sub r11, qword ptr [rbp - 8]
    r11 = t282;

    // 0x14113f244: sub r11, qword ptr [rbp - 0x30]
    r11 = t283;

    // 0x14113f248: sub r11, r12
    r11 = t284;

    // 0x14113f24b: sub r11, r8
    r11 = t285;

    // 0x14113f24e: sub r11, rdx
    r11 = t286;

    // 0x14113f25b: add rax, r11
    rax = t287;

    // 0x14113f25e: mov r11, qword ptr [rbp - 0x70]
    r11 = v7786;

    // 0x14113f262: add r9, r11
    r9 = t288;

    // 0x14113f265: add r9, rdx
    r9 = t289;

    // 0x14113f272: add rdx, r9
    rdx = t290;

    // 0x14113f27d: add rdx, rax
    rdx = v9630;

    // 0x14113f288: mov rsi, r15
    rsi = v7885;

    // 0x14113f291: mov rax, qword ptr [rbp - 0x80]
    rax = v7799;

    // 0x14113f295: sub rsi, rax
    rsi = t291;

    // 0x14113f298: or r14, rbx
    r14 = v9403;

    // 0x14113f29b: mov r12, rbx
    r12 = v9403;

    // 0x14113f29e: imul rsi, r14
    rsi = v9689;

    // 0x14113f2a2: add rsi, rax
    rsi = t292;

    // 0x14113f2a5: mov r13, qword ptr [rbp - 0x78]
    r13 = v7476;

    // 0x14113f2b1: mov r9, qword ptr [rbp - 0x88]
    r9 = v7855;

    // 0x14113f2b8: mov rcx, r9
    rcx = v9742;

    // 0x14113f2bb: mov rax, qword ptr [rbp - 0x90]
    rax = v7812;

    // 0x14113f2c2: sub rcx, rax
    rcx = t293;

    // 0x14113f2c5: imul rcx, r14
    rcx = v9748;

    // 0x14113f2c9: add rcx, rax
    rcx = t294;

    // 0x14113f2d0: mov rsi, r15
    rsi = v7885;

    // 0x14113f2d3: mov rax, qword ptr [rbp - 0x98]
    rax = v7825;

    // 0x14113f2da: or rsi, rax
    rsi = v9781;

    // 0x14113f2dd: lea rcx, [r15 + rax]
    rcx = v9781;

    // 0x14113f2e1: mov rdi, rcx
    rdi = v9790;

    // 0x14113f2f1: mov r8, rax
    r8 = v9781;

    // 0x14113f31a: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7840;

    // 0x14113f321: sub rcx, rsi
    rcx = t295;

    // 0x14113f324: add rcx, r15
    rcx = v9891;

    // 0x14113f327: imul rcx, r14
    rcx = v9899;

    // 0x14113f32b: add rcx, rsi
    rcx = t296;

    // 0x14113f335: mov rax, qword ptr [rbp - 0x58]
    rax = v8408;

    // 0x14113f339: or rax, qword ptr [rbp - 0x40]
    rax = t297;

    // 0x14113f33d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v6855;

    // 0x14113f344: mov r15, qword ptr [rbp - 0x18]
    r15 = v9095;

    // 0x14113f348: or rsi, r15
    rsi = v9941;

    // 0x14113f34b: or rsi, r14
    rsi = t298;

    // 0x14113f34e: or rsi, qword ptr [rbp - 0x50]
    rsi = t299;

    // 0x14113f352: or rsi, rax
    rsi = t300;

    // 0x14113f35f: imul rcx, rsi
    rcx = t301;

    // 0x14113f363: mov rdi, rsi
    rdi = v9964;

    // 0x14113f370: add rsi, rcx
    rsi = t302;

    // 0x14113f38c: imul rcx, rdi
    rcx = t303;

    // 0x14113f39a: add rsi, rcx
    rsi = t304;

    // 0x14113f39d: imul rsi, r9
    rsi = t305;

    // 0x14113f3b2: mov rax, qword ptr [rbp - 0x48]
    rax = v8285;

    // 0x14113f3b6: imul rsi, rax
    rsi = t306;

    // 0x14113f3c4: imul rcx, rax
    rcx = t307;

    // 0x14113f3d2: imul rdi, rax
    rdi = t308;

    // 0x14113f3d6: mov r8, qword ptr [rbp - 0xd8]
    r8 = v6748;

    // 0x14113f3dd: sub rsi, r8
    rsi = t309;

    // 0x14113f3e0: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8026;

    // 0x14113f3e7: imul rsi, r9
    rsi = v10057;

    // 0x14113f3eb: add r8, rsi
    r8 = t310;

    // 0x14113f3ee: sub rcx, r8
    rcx = t311;

    // 0x14113f3f1: mov rbx, qword ptr [rbp - 0x38]
    rbx = v8634;

    // 0x14113f3f5: imul rcx, rbx
    rcx = t312;

    // 0x14113f3f9: sub rdi, r8
    rdi = t313;

    // 0x14113f3fc: add r8, rcx
    r8 = t314;

    // 0x14113f3ff: sub rdi, rcx
    rdi = t315;

    // 0x14113f402: add rcx, rsi
    rcx = t316;

    // 0x14113f405: imul rdi, r15
    rdi = t317;

    // 0x14113f409: add r8, rdi
    r8 = t318;

    // 0x14113f40c: add rcx, rdi
    rcx = t319;

    // 0x14113f40f: neg rcx
    rcx = t320;

    // 0x14113f412: imul rcx, r14
    rcx = v10145;

    // 0x14113f416: add rcx, r8
    rcx = t321;

    // 0x14113f420: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7868;

    // 0x14113f427: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v7887;

    // 0x14113f42e: sub rsi, rcx
    rsi = t322;

    // 0x14113f431: imul rsi, r14
    rsi = v10180;

    // 0x14113f435: add rsi, rcx
    rsi = t323;

    // 0x14113f449: add rax, qword ptr [rbp - 0xc8]
    rax = t324;

    // 0x14113f450: mov r8, qword ptr [rbp - 0xc0]
    r8 = v7892;

    // 0x14113f457: imul rax, r8
    rax = t325;

    // 0x14113f465: sub rcx, rax
    rcx = t326;

    // 0x14113f468: imul rcx, r9
    rcx = v10229;

    // 0x14113f46c: mov rdi, r11
    rdi = v9610;

    // 0x14113f46f: add rax, r11
    rax = t327;

    // 0x14113f472: add rax, rcx
    rax = t328;

    // 0x14113f47f: sub rcx, rax
    rcx = t329;

    // 0x14113f482: imul rcx, rbx
    rcx = t330;

    // 0x14113f486: add rcx, rax
    rcx = t331;

    // 0x14113f493: sub rax, rcx
    rax = t332;

    // 0x14113f4a0: add rsi, rcx
    rsi = t333;

    // 0x14113f4a3: imul rax, r15
    rax = t334;

    // 0x14113f4a7: add rsi, rax
    rsi = t335;

    // 0x14113f4be: add rax, r10
    rax = t336;

    // 0x14113f4c1: imul rax, r15
    rax = t337;

    // 0x14113f4cf: add rcx, rax
    rcx = t338;

    // 0x14113f4e6: add rax, qword ptr [rbp - 0x68]
    rax = t339;

    // 0x14113f4fb: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7469;

    // 0x14113f51e: add rcx, rsi
    rcx = v10410;

    // 0x14113f521: imul rcx, r8
    rcx = t340;

    // 0x14113f525: sub rsi, rcx
    rsi = t341;

    // 0x14113f532: add rdi, rsi
    rdi = t342;

    // 0x14113f535: imul rdi, r9
    rdi = v10434;

    // 0x14113f539: sub rsi, rdi
    rsi = t343;

    // 0x14113f546: add r8, rsi
    r8 = t344;

    // 0x14113f549: imul r8, rbx
    r8 = t345;

    // 0x14113f54d: sub rsi, r8
    rsi = t346;

    // 0x14113f55a: add r9, rsi
    r9 = t347;

    // 0x14113f55d: imul r9, r15
    r9 = t348;

    // 0x14113f561: sub rsi, r9
    rsi = t349;

    // 0x14113f56e: add r10, rsi
    r10 = t350;

    // 0x14113f571: imul r10, r12
    r10 = v10500;

    // 0x14113f575: sub rsi, r10
    rsi = t351;

    // 0x14113f582: add r11, rsi
    r11 = t352;

    // 0x14113f58a: add rax, qword ptr [rbp - 0xf8]
    rax = v6746;

    // 0x14113f591: add rax, rcx
    rax = t353;

    // 0x14113f594: add rax, rdi
    rax = t354;

    // 0x14113f597: add rax, r8
    rax = t355;

    // 0x14113f59a: add rax, r9
    rax = t356;

    // 0x14113f59d: add rax, r10
    rax = t357;

    // 0x14113f5a0: add rax, r11
    rax = v10574;

    // 0x14113f5a3: add rax, rdx
    rax = t358;

    // 0x14113f5b0: add rcx, rax
    rcx = t359;

    // 0x14113f5b3: mov r12, r13
    r12 = v9718;

    // 0x14113f5bd: pop rbp
    rbp = v6717;

    // 0x1403a32ce: mov rsp, r12
    rsp = v10608;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9710;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9760;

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
    r9 = v9911;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9989;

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
    rbx = v10020;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10157;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10192;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10642;

    // 0x14014ff7b: mov rax, rcx
    rax = v10636;

    // 0x14014ff88: mov r10, rsi
    r10 = v10770;

    // 0x14014ff8b: imul r10, r8
    r10 = t360;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10778;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t361;

    // 0x14014ff96: mov rcx, r10
    rcx = v10778;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t362;

    // 0x14014ff9d: shr rbx, cl
    rbx = t363;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10692;

    // 0x14014ffa3: xor rbx, r10
    rbx = t364;

    // 0x14014ffa6: imul rbx, r8
    rbx = t365;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t366;

    // 0x14014ffad: shl rax, 0x30
    rax = t367;

    // 0x14014ffb1: or rax, r9
    rax = t368;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t369;

    // 0x14014ffc9: neg rcx
    rcx = t370;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t371;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t372;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t373;

    // 0x14014fff8: imul rdx, rbx
    rdx = t374;

    // 0x140150003: sub r9, rdx
    r9 = t375;

    // 0x140150006: mov rdx, rax
    rdx = v10834;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t376;
    *(uint8_t*)0x7fff001fee4e = t377;
    *(uint8_t*)0x7fff001fee4d = t378;
    *(uint8_t*)0x7fff001fee4c = t379;
    *(uint8_t*)0x7fff001fee4b = t380;
    *(uint8_t*)0x7fff001fee4a = t381;
    *(uint8_t*)0x7fff001fee49 = t382;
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
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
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
    *(uint8_t*)0x7fff001fee97 = t390;
    *(uint8_t*)0x7fff001fee96 = t391;
    *(uint8_t*)0x7fff001fee95 = t392;
    *(uint8_t*)0x7fff001fee94 = t393;
    *(uint8_t*)0x7fff001fee93 = t394;
    *(uint8_t*)0x7fff001fee92 = t395;
    *(uint8_t*)0x7fff001fee91 = t396;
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
    *(uint8_t*)0x7fff001feecf = t397;
    *(uint8_t*)0x7fff001feece = t398;
    *(uint8_t*)0x7fff001feecd = t399;
    *(uint8_t*)0x7fff001feecc = t400;
    *(uint8_t*)0x7fff001feecb = t401;
    *(uint8_t*)0x7fff001feeca = t402;
    *(uint8_t*)0x7fff001feec9 = t403;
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
    *(uint8_t*)0x7fff001fee27 = t404;
    *(uint8_t*)0x7fff001fee26 = t405;
    *(uint8_t*)0x7fff001fee25 = t406;
    *(uint8_t*)0x7fff001fee24 = t407;
    *(uint8_t*)0x7fff001fee23 = t408;
    *(uint8_t*)0x7fff001fee22 = t409;
    *(uint8_t*)0x7fff001fee21 = t410;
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
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t418;
    *(uint8_t*)0x7fff001fef3e = t419;
    *(uint8_t*)0x7fff001fef3d = t420;
    *(uint8_t*)0x7fff001fef3c = t421;
    *(uint8_t*)0x7fff001fef3b = t422;
    *(uint8_t*)0x7fff001fef3a = t423;
    *(uint8_t*)0x7fff001fef39 = t424;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t425;
    *(uint8_t*)0x7fff001fef46 = t426;
    *(uint8_t*)0x7fff001fef45 = t427;
    *(uint8_t*)0x7fff001fef44 = t428;
    *(uint8_t*)0x7fff001fef43 = t429;
    *(uint8_t*)0x7fff001fef42 = t430;
    *(uint8_t*)0x7fff001fef41 = t431;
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
    *(uint8_t*)0x7fff001fef67 = t432;
    *(uint8_t*)0x7fff001fef66 = t433;
    *(uint8_t*)0x7fff001fef65 = t434;
    *(uint8_t*)0x7fff001fef64 = t435;
    *(uint8_t*)0x7fff001fef63 = t436;
    *(uint8_t*)0x7fff001fef62 = t437;
    *(uint8_t*)0x7fff001fef61 = t438;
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
    *(uint8_t*)0x7fff001fef97 = t439;
    *(uint8_t*)0x7fff001fef96 = t440;
    *(uint8_t*)0x7fff001fef95 = t441;
    *(uint8_t*)0x7fff001fef94 = t442;
    *(uint8_t*)0x7fff001fef93 = t443;
    *(uint8_t*)0x7fff001fef92 = t444;
    *(uint8_t*)0x7fff001fef91 = t445;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t446;
    *(uint8_t*)0x7fff001fef9e = t447;
    *(uint8_t*)0x7fff001fef9d = t448;
    *(uint8_t*)0x7fff001fef9c = t449;
    *(uint8_t*)0x7fff001fef9b = t450;
    *(uint8_t*)0x7fff001fef9a = t451;
    *(uint8_t*)0x7fff001fef99 = t452;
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
    *(uint8_t*)0x7fff001fefb7 = t453;
    *(uint8_t*)0x7fff001fefb6 = t454;
    *(uint8_t*)0x7fff001fefb5 = t455;
    *(uint8_t*)0x7fff001fefb4 = t456;
    *(uint8_t*)0x7fff001fefb3 = t457;
    *(uint8_t*)0x7fff001fefb2 = t458;
    *(uint8_t*)0x7fff001fefb1 = t459;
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

    // 0x1403e2a10: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b75ad4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b75ae5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140899ab4: push rbp
    *(uint8_t*)0x7fff001fee37 = t432;
    *(uint8_t*)0x7fff001fee36 = t433;
    *(uint8_t*)0x7fff001fee35 = t434;
    *(uint8_t*)0x7fff001fee34 = t435;
    *(uint8_t*)0x7fff001fee33 = t436;
    *(uint8_t*)0x7fff001fee32 = t437;
    *(uint8_t*)0x7fff001fee31 = t438;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140899aee: cmp r10, rax
    *(bytes<0>*)<sym> = 0x43491d7614717975;

    // 0x140899b01: cmp r10, rax
    *(bytes<0>*)<sym> = 0x43491d7614717976;

    // 0x140899b07: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2838;

    // 0x140899b15: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2792;

    // 0x140899b3a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc28abb5b597242bd;

    // 0x140899b4d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc28abb5b597242be;

    // 0x140899b56: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2927;

    // 0x140899b87: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x140899b95: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x140899c05: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140899c20: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899c29: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899c6a: test r12d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899c80: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899c8c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140899cc2: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3480;

    // 0x140899cee: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3530;

    // 0x140899d0d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3553;

    // 0x140899d1c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3581;

    // 0x140899d2d: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x140899d3e: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe884a635f4aa4cae;

    // 0x140899d6d: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3677;

    // 0x140899e9d: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7863aeea56ff7d15;

    // 0x140899f62: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v4243;

    // 0x140899fbf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3e08e28d2fb2a5e2;

    // 0x140899fd4: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4370;

    // 0x14089a007: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v4439;

    // 0x14089a0e4: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4052;

    // 0x14089a0fd: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4722;

    // 0x14089a118: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t460;
    *(uint8_t*)0x7fff001fedd6 = t461;
    *(uint8_t*)0x7fff001fedd5 = t462;
    *(uint8_t*)0x7fff001fedd4 = t463;
    *(uint8_t*)0x7fff001fedd3 = t464;
    *(uint8_t*)0x7fff001fedd2 = t465;
    *(uint8_t*)0x7fff001fedd1 = t466;
    *(uint64_t*)0x7fff001fedd0 = v4497;

    // 0x14089a13a: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v4801;

    // 0x14089a142: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = t467;
    *(uint8_t*)0x7fff001fedce = t468;
    *(uint8_t*)0x7fff001fedcd = t469;
    *(uint8_t*)0x7fff001fedcc = t470;
    *(uint8_t*)0x7fff001fedcb = t471;
    *(uint8_t*)0x7fff001fedca = t472;
    *(uint8_t*)0x7fff001fedc9 = t473;
    *(uint64_t*)0x7fff001fedc8 = v4814;

    // 0x14089a14d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t474;
    *(uint8_t*)0x7fff001fee1e = t475;
    *(uint8_t*)0x7fff001fee1d = t476;
    *(uint8_t*)0x7fff001fee1c = t477;
    *(uint8_t*)0x7fff001fee1b = t478;
    *(uint8_t*)0x7fff001fee1a = t479;
    *(uint8_t*)0x7fff001fee19 = t480;
    *(uint64_t*)0x7fff001fee18 = v4827;

    // 0x14089a163: mov qword ptr [rcx + r14], r12
    *(uint64_t*)0x7fff001fed78 = v4844;

    // 0x14089a17d: cmp r10, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x14089a191: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4898;

    // 0x14089a1c4: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t482;
    *(uint8_t*)0x7fff001fede6 = t483;
    *(uint8_t*)0x7fff001fede5 = t484;
    *(uint8_t*)0x7fff001fede4 = t485;
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint64_t*)0x7fff001fede0 = v4974;

    // 0x14089a2b9: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v5251;

    // 0x14089a307: cmp r12, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x14089a371: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5486;

    // 0x14089a38b: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v5405;

    // 0x14089a396: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5554;

    // 0x14089a434: cmp r10d, 0xd2424a
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a440: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a47b: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a487: cmp r11d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a497: test r9d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a4a5: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14089a4c5: mov qword ptr [r11], r8
    *(uint64_t*)0x7fff001fee40 = v5966;

    // 0x14089a4c8: mov qword ptr [r11 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t490;
    *(uint8_t*)0x7fff001fee4e = t491;
    *(uint8_t*)0x7fff001fee4d = t492;
    *(uint8_t*)0x7fff001fee4c = t493;
    *(uint8_t*)0x7fff001fee4b = t494;
    *(uint8_t*)0x7fff001fee4a = t495;
    *(uint8_t*)0x7fff001fee49 = t496;
    *(uint64_t*)0x7fff001fee48 = v5614;

    // 0x14089a522: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6085;

    // 0x14089a5a4: mov qword ptr [rsi + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6227;

    // 0x14089a676: mov qword ptr [r11 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t497;
    *(uint8_t*)0x7fff001fef9e = t498;
    *(uint8_t*)0x7fff001fef9d = t499;
    *(uint8_t*)0x7fff001fef9c = t500;
    *(uint8_t*)0x7fff001fef9b = t501;
    *(uint8_t*)0x7fff001fef9a = t502;
    *(uint8_t*)0x7fff001fef99 = t503;
    *(uint64_t*)0x7fff001fef98 = v6486;

    // 0x14089a6b1: mov qword ptr [r11 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6579;

    // 0x14089a6cc: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6608;

    // 0x14113e908: push rbp
    *(uint8_t*)0x7fff001fee37 = t504;
    *(uint8_t*)0x7fff001fee36 = t505;
    *(uint8_t*)0x7fff001fee35 = t506;
    *(uint8_t*)0x7fff001fee34 = t507;
    *(uint8_t*)0x7fff001fee33 = t508;
    *(uint8_t*)0x7fff001fee32 = t509;
    *(uint8_t*)0x7fff001fee31 = t510;
    *(uint64_t*)0x7fff001fee30 = v6717;

    // 0x14113e940: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4c54ecb93796d0a6;

    // 0x14113e951: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v6746;

    // 0x14113e97c: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6823;

    // 0x14113e98c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x7480d5678f61352f;

    // 0x14113e993: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6855;

    // 0x14113e9a6: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x7480d5678f613530;

    // 0x14113e9b0: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v6885;

    // 0x14113e9c7: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t511;
    *(uint8_t*)0x7fff001fed5e = t512;
    *(uint8_t*)0x7fff001fed5d = t513;
    *(uint8_t*)0x7fff001fed5c = t514;
    *(uint8_t*)0x7fff001fed5b = t515;
    *(uint8_t*)0x7fff001fed5a = t516;
    *(uint8_t*)0x7fff001fed59 = t517;
    *(uint64_t*)0x7fff001fed58 = v6748;

    // 0x14113ea0f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xca;
    *(uint8_t*)0x7fff001fee0e = 0xc;
    *(uint8_t*)0x7fff001fee0d = 0xe2;
    *(uint8_t*)0x7fff001fee0c = 0xa2;
    *(uint8_t*)0x7fff001fee0b = 0xb2;
    *(uint8_t*)0x7fff001fee0a = 0x1a;
    *(uint8_t*)0x7fff001fee09 = 0xce;
    *(uint64_t*)0x7fff001fee08 = v6750;

    // 0x14113ea46: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7054;

    // 0x14113eb06: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7079;

    // 0x14113eb43: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6769;

    // 0x14113eb52: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x1;
    *(uint64_t*)0x7fff001fedd0 = v7366;

    // 0x14113eb97: cmp r11, rax
    *(bytes<0>*)<sym> = 0xff2b640eeede6be0;

    // 0x14113ebaa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7469;

    // 0x14113ebb1: movzx r10d, r14b
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x14113eca2: cmp rbx, rax
    *(bytes<0>*)<sym> = t520;

    // 0x14113eca5: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v7476;

    // 0x14113ecad: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x87;
    *(uint8_t*)0x7fff001fedc6 = 0x3f;
    *(uint8_t*)0x7fff001fedc5 = 0x18;
    *(uint8_t*)0x7fff001fedc4 = 0x28;
    *(uint8_t*)0x7fff001fedc3 = 0x96;
    *(uint8_t*)0x7fff001fedc2 = 0x31;
    *(uint8_t*)0x7fff001fedc1 = 0xcd;
    *(uint64_t*)0x7fff001fedc0 = v7786;

    // 0x14113ecb5: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t521;
    *(uint8_t*)0x7fff001fedb6 = t522;
    *(uint8_t*)0x7fff001fedb5 = t523;
    *(uint8_t*)0x7fff001fedb4 = t524;
    *(uint8_t*)0x7fff001fedb3 = t525;
    *(uint8_t*)0x7fff001fedb2 = t526;
    *(uint8_t*)0x7fff001fedb1 = t527;
    *(uint64_t*)0x7fff001fedb0 = v7799;

    // 0x14113ecbd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t528;
    *(uint8_t*)0x7fff001feda6 = t529;
    *(uint8_t*)0x7fff001feda5 = t530;
    *(uint8_t*)0x7fff001feda4 = t531;
    *(uint8_t*)0x7fff001feda3 = t532;
    *(uint8_t*)0x7fff001feda2 = t533;
    *(uint8_t*)0x7fff001feda1 = t534;
    *(uint64_t*)0x7fff001feda0 = v7812;

    // 0x14113ecc8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v7825;

    // 0x14113ecdd: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t535;
    *(uint8_t*)0x7fff001fed8e = t536;
    *(uint8_t*)0x7fff001fed8d = t537;
    *(uint8_t*)0x7fff001fed8c = t538;
    *(uint8_t*)0x7fff001fed8b = t539;
    *(uint8_t*)0x7fff001fed8a = t540;
    *(uint8_t*)0x7fff001fed89 = t541;
    *(uint64_t*)0x7fff001fed88 = v7840;

    // 0x14113ecf2: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t542;
    *(uint8_t*)0x7fff001fedae = t543;
    *(uint8_t*)0x7fff001fedad = t544;
    *(uint8_t*)0x7fff001fedac = t545;
    *(uint8_t*)0x7fff001fedab = t546;
    *(uint8_t*)0x7fff001fedaa = t547;
    *(uint8_t*)0x7fff001feda9 = t548;
    *(uint64_t*)0x7fff001feda8 = v7855;

    // 0x14113ed00: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = t549;
    *(uint8_t*)0x7fff001fed66 = t550;
    *(uint8_t*)0x7fff001fed65 = t551;
    *(uint8_t*)0x7fff001fed64 = t552;
    *(uint8_t*)0x7fff001fed63 = t553;
    *(uint8_t*)0x7fff001fed62 = t554;
    *(uint8_t*)0x7fff001fed61 = t555;
    *(uint64_t*)0x7fff001fed60 = v7868;

    // 0x14113ed1a: and ecx, r14d
    *(bytes<0>*)<sym> = t556;

    // 0x14113ed20: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t557;
    *(uint8_t*)0x7fff001fed76 = t558;
    *(uint8_t*)0x7fff001fed75 = t559;
    *(uint8_t*)0x7fff001fed74 = t560;
    *(uint8_t*)0x7fff001fed73 = t561;
    *(uint8_t*)0x7fff001fed72 = t562;
    *(uint8_t*)0x7fff001fed71 = t563;
    *(uint64_t*)0x7fff001fed70 = v7892;

    // 0x14113ed53: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t564;
    *(uint8_t*)0x7fff001fed6e = t565;
    *(uint8_t*)0x7fff001fed6d = t566;
    *(uint8_t*)0x7fff001fed6c = t567;
    *(uint8_t*)0x7fff001fed6b = t568;
    *(uint8_t*)0x7fff001fed6a = t569;
    *(uint8_t*)0x7fff001fed69 = t570;
    *(uint64_t*)0x7fff001fed68 = v7961;

    // 0x14113ed74: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t571;
    *(uint8_t*)0x7fff001fee2e = t572;
    *(uint8_t*)0x7fff001fee2d = t573;
    *(uint8_t*)0x7fff001fee2c = t574;
    *(uint8_t*)0x7fff001fee2b = t575;
    *(uint8_t*)0x7fff001fee2a = t576;
    *(uint8_t*)0x7fff001fee29 = t577;
    *(uint64_t*)0x7fff001fee28 = v8003;

    // 0x14113ed83: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8026;

    // 0x14113eda0: mov r10d, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x14113eda3: and r10d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x14113eda6: lea ecx, [rdi + rbx]
    *(bytes<0>*)<sym> = t578;

    // 0x14113eda9: and ecx, edx
    *(bytes<0>*)<sym> = t580;

    // 0x14113edb2: mov r8d, r11d
    *(bytes<0>*)<sym> = t581;

    // 0x14113edb5: and r8d, edx
    *(bytes<0>*)<sym> = t582;

    // 0x14113edbb: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7887;

    // 0x14113edc8: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113edd1: add r11d, edi
    *(bytes<0>*)<sym> = t581;

    // 0x14113edd4: and edx, r11d
    *(bytes<0>*)<sym> = t583;

    // 0x14113ede9: add ebx, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x14113edef: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113edf8: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113ee8c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v8408;

    // 0x14113eed2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8495;

    // 0x14113eee6: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t585;
    *(uint8_t*)0x7fff001fedee = t586;
    *(uint8_t*)0x7fff001feded = t587;
    *(uint8_t*)0x7fff001fedec = t588;
    *(uint8_t*)0x7fff001fedeb = t589;
    *(uint8_t*)0x7fff001fedea = t590;
    *(uint8_t*)0x7fff001fede9 = t591;
    *(uint64_t*)0x7fff001fede8 = v8285;

    // 0x14113ef20: cmp r8, rsi
    *(bytes<0>*)<sym> = t592;

    // 0x14113ef27: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8612;

    // 0x14113ef34: movzx ecx, cl
    *(bytes<0>*)<sym> = t593;
    *(bytes<0>*)<sym> = t594;

    // 0x14113ef37: and esi, ecx
    *(bytes<0>*)<sym> = t595;

    // 0x14113ef3c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t596;
    *(uint8_t*)0x7fff001fedfe = t597;
    *(uint8_t*)0x7fff001fedfd = t598;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint8_t*)0x7fff001fedfb = t600;
    *(uint8_t*)0x7fff001fedfa = t601;
    *(uint8_t*)0x7fff001fedf9 = t602;
    *(uint64_t*)0x7fff001fedf8 = v8634;

    // 0x14113ef6f: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t603;
    *(uint8_t*)0x7fff001fedce = t604;
    *(uint8_t*)0x7fff001fedcd = t605;
    *(uint8_t*)0x7fff001fedcc = t606;
    *(uint8_t*)0x7fff001fedcb = t607;
    *(uint8_t*)0x7fff001fedca = t608;
    *(uint8_t*)0x7fff001fedc9 = t609;
    *(uint64_t*)0x7fff001fedc8 = v8705;

    // 0x14113ef73: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t610;
    *(uint8_t*)0x7fff001fee06 = t611;
    *(uint8_t*)0x7fff001fee05 = t612;
    *(uint8_t*)0x7fff001fee04 = t613;
    *(uint8_t*)0x7fff001fee03 = t614;
    *(uint8_t*)0x7fff001fee02 = t615;
    *(uint8_t*)0x7fff001fee01 = t616;
    *(uint64_t*)0x7fff001fee00 = v8054;

    // 0x14113f0b3: mov qword ptr [rdi + r8], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9077;

    // 0x14113f0b7: and r11d, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t617;

    // 0x14113f0be: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t618;
    *(uint8_t*)0x7fff001fee1e = t619;
    *(uint8_t*)0x7fff001fee1d = t620;
    *(uint8_t*)0x7fff001fee1c = t621;
    *(uint8_t*)0x7fff001fee1b = t622;
    *(uint8_t*)0x7fff001fee1a = t623;
    *(uint8_t*)0x7fff001fee19 = t624;
    *(uint64_t*)0x7fff001fee18 = v9095;

    // 0x14113f1fe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3a2064f91d49bb87;

    // 0x14113f275: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9495;

    // 0x14113f2a9: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t625;
    *(uint8_t*)0x7fff001fee46 = t626;
    *(uint8_t*)0x7fff001fee45 = t627;
    *(uint8_t*)0x7fff001fee44 = t628;
    *(uint8_t*)0x7fff001fee43 = t629;
    *(uint8_t*)0x7fff001fee42 = t630;
    *(uint8_t*)0x7fff001fee41 = t631;
    *(uint64_t*)0x7fff001fee40 = v9653;

    // 0x14113f2ad: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t632;
    *(uint8_t*)0x7fff001fee4e = t633;
    *(uint8_t*)0x7fff001fee4d = t634;
    *(uint8_t*)0x7fff001fee4c = t635;
    *(uint8_t*)0x7fff001fee4b = t636;
    *(uint8_t*)0x7fff001fee4a = t637;
    *(uint8_t*)0x7fff001fee49 = t638;
    *(uint64_t*)0x7fff001fee48 = v9710;

    // 0x14113f2cc: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t639;
    *(uint8_t*)0x7fff001fee76 = t640;
    *(uint8_t*)0x7fff001fee75 = t641;
    *(uint8_t*)0x7fff001fee74 = t642;
    *(uint8_t*)0x7fff001fee73 = t643;
    *(uint8_t*)0x7fff001fee72 = t644;
    *(uint8_t*)0x7fff001fee71 = t645;
    *(uint64_t*)0x7fff001fee70 = v9760;

    // 0x14113f307: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14113f310: cmp rdi, rcx
    *(bytes<0>*)<sym> = v9813;

    // 0x14113f32e: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t646;
    *(uint8_t*)0x7fff001fef2e = t647;
    *(uint8_t*)0x7fff001fef2d = t648;
    *(uint8_t*)0x7fff001fef2c = t649;
    *(uint8_t*)0x7fff001fef2b = t650;
    *(uint8_t*)0x7fff001fef2a = t651;
    *(uint8_t*)0x7fff001fef29 = t652;
    *(uint64_t*)0x7fff001fef28 = v9911;

    // 0x14113f37b: mov qword ptr [r13 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9989;

    // 0x14113f3a1: mov qword ptr [r13 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t653;
    *(uint8_t*)0x7fff001fef96 = t654;
    *(uint8_t*)0x7fff001fef95 = t655;
    *(uint8_t*)0x7fff001fef94 = t656;
    *(uint8_t*)0x7fff001fef93 = t657;
    *(uint8_t*)0x7fff001fef92 = t658;
    *(uint8_t*)0x7fff001fef91 = t659;
    *(uint64_t*)0x7fff001fef90 = v10020;

    // 0x14113f419: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t660;
    *(uint8_t*)0x7fff001fef9e = t661;
    *(uint8_t*)0x7fff001fef9d = t662;
    *(uint8_t*)0x7fff001fef9c = t663;
    *(uint8_t*)0x7fff001fef9b = t664;
    *(uint8_t*)0x7fff001fef9a = t665;
    *(uint8_t*)0x7fff001fef99 = t666;
    *(uint64_t*)0x7fff001fef98 = v10157;

    // 0x14113f438: mov qword ptr [r13 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t667;
    *(uint8_t*)0x7fff001fefb6 = t668;
    *(uint8_t*)0x7fff001fefb5 = t669;
    *(uint8_t*)0x7fff001fefb4 = t670;
    *(uint8_t*)0x7fff001fefb3 = t671;
    *(uint8_t*)0x7fff001fefb2 = t672;
    *(uint8_t*)0x7fff001fefb1 = t673;
    *(uint64_t*)0x7fff001fefb0 = v10192;

    // 0x14113f4aa: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t674;
    *(uint8_t*)0x7fff001fefde = t675;
    *(uint8_t*)0x7fff001fefdd = t676;
    *(uint8_t*)0x7fff001fefdc = t677;
    *(uint8_t*)0x7fff001fefdb = t678;
    *(uint8_t*)0x7fff001fefda = t679;
    *(uint8_t*)0x7fff001fefd9 = t680;
    *(uint64_t*)0x7fff001fefd8 = v10305;

    // 0x14113f4d2: mov qword ptr [r13 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t681;
    *(uint8_t*)0x7fff001fefe6 = t682;
    *(uint8_t*)0x7fff001fefe5 = t683;
    *(uint8_t*)0x7fff001fefe4 = t684;
    *(uint8_t*)0x7fff001fefe3 = t685;
    *(uint8_t*)0x7fff001fefe2 = t686;
    *(uint8_t*)0x7fff001fefe1 = t687;
    *(uint64_t*)0x7fff001fefe0 = v10348;

    // 0x14113f4ea: mov qword ptr [r13 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t688;
    *(uint8_t*)0x7fff001fefee = t689;
    *(uint8_t*)0x7fff001fefed = t690;
    *(uint8_t*)0x7fff001fefec = t691;
    *(uint8_t*)0x7fff001fefeb = t692;
    *(uint8_t*)0x7fff001fefea = t693;
    *(uint8_t*)0x7fff001fefe9 = t694;
    *(uint64_t*)0x7fff001fefe8 = v10377;

    // 0x1403a32d1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x32;
    *(uint64_t*)0x7fff001fee38 = 0x1403a32d6;

    // 0x1403a32de: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x32;
    *(uint64_t*)0x7fff001feff8 = 0x1403a32e2;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t695;
    *(uint8_t*)0x7fff001feff6 = t696;
    *(uint8_t*)0x7fff001feff5 = t697;
    *(uint8_t*)0x7fff001feff4 = t698;
    *(uint8_t*)0x7fff001feff3 = t699;
    *(uint8_t*)0x7fff001feff2 = t700;
    *(uint8_t*)0x7fff001feff1 = t701;
    *(uint64_t*)0x7fff001feff0 = v10648;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t702;
    *(uint8_t*)0x7fff001fefee = t703;
    *(uint8_t*)0x7fff001fefed = t704;
    *(uint8_t*)0x7fff001fefec = t705;
    *(uint8_t*)0x7fff001fefeb = t706;
    *(uint8_t*)0x7fff001fefea = t707;
    *(uint8_t*)0x7fff001fefe9 = t708;
    *(uint64_t*)0x7fff001fefe8 = v10656;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t709;
    *(uint8_t*)0x7fff001fefe6 = t710;
    *(uint8_t*)0x7fff001fefe5 = t711;
    *(uint8_t*)0x7fff001fefe4 = t712;
    *(uint8_t*)0x7fff001fefe3 = t713;
    *(uint8_t*)0x7fff001fefe2 = t714;
    *(uint8_t*)0x7fff001fefe1 = t715;
    *(uint64_t*)0x7fff001fefe0 = v10688;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t716;
    *(uint8_t*)0x7fff001fefde = t717;
    *(uint8_t*)0x7fff001fefdd = t718;
    *(uint8_t*)0x7fff001fefdc = t719;
    *(uint8_t*)0x7fff001fefdb = t720;
    *(uint8_t*)0x7fff001fefda = t721;
    *(uint8_t*)0x7fff001fefd9 = t722;
    *(uint64_t*)0x7fff001fefd8 = v10686;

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
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;
```
