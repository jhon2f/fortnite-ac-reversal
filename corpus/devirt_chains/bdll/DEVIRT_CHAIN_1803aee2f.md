# Devirtualized pseudocode — chain bdll_1803aee2f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803aee2f` |
| seed | `0x4dcde358c64ef9d6` |
| insns_emulated | `4396` |
| expected_insns | `1164` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb854ebd74272e3db` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1785 |
| raw mem_writes | 7226 |
| stmts after lifting | 4329 |
| constant-only writes before fold | 2203 |
| constant-only writes after fold  | 2203 |
| byte-stores coalesced | 246 |
| stmts killed by DCE | 1657 |
| CSE duplicate RHS avoided | 116 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.31 |

## Final register state (meta.final_regs)

```
   rax = 0xb854ebd74272d141
   rcx = 0x0
   rdx = 0x0
   r12 = 0x62f63896cbb2ede2
   r13 = 0x0
   rsp = 0x7fff001fef08
   rip = 0xb854ebd74272e3dd
```

## CSE common sub-expressions

```
    t1 = (v4164 - v3565)
    t2 = (v4176 + v4166)
    t3 = (v4183 - v4158)
    t4 = (v4199 + v4191)
    t5 = (v4211 + v4158)
    t6 = (v4215 + v2795)
    t7 = (v4223 + 0xffffffffffffffa0)
    t8 = -(v4215)
    t9 = (v4326 + v4166)
   t10 = (v4333 - v4309)
   t11 = (v4349 + v4341)
   t12 = (v4359 + v4309)
   t13 = (v4363 + v2795)
   t14 = (v4371 + 0xffffffffffffffa0)
   t15 = -(v4363)
   t16 = (v4166 - v4692)
   t17 = (v4704 - v4162)
   t18 = (v5000 + v4696)
   t19 = (v5014 + v4692)
   t20 = (v5018 + v2795)
   t21 = (v5383 + 0xffffffffffffffa0)
   t22 = -(v5018)
   t23 = (v5584 ^ v5580)
   t24 = (v5586 * v5580)
   t25 = (v5597 >> 0x3c)
   t26 = (v5606 >> 0x20)
   t27 = (v5608 >> (zext<64>(extract<7:0>(v5599)) & 0x3f))
   t28 = (v5624 ^ v5622)
   t29 = (v5626 * v5622)
   t30 = (v5637 >> 0x3c)
   t31 = (v5646 >> 0x20)
   t32 = (v5648 >> (zext<64>(extract<7:0>(v5639)) & 0x3f))
   t33 = (v5615 ^ v5593)
   t34 = (v5662 * v5580)
   t35 = (v5655 ^ v5633)
   t36 = (v5673 * v5622)
   t37 = (v5680 ^ v5669)
   t38 = (v5691 ^ v5684)
   t39 = (v5715 ^ v5713)
   t40 = (v5717 * v5713)
   t41 = (v5728 >> 0x3c)
   t42 = (v5737 >> 0x20)
   t43 = (v5739 >> (zext<64>(extract<7:0>(v5730)) & 0x3f))
   t44 = (v5746 ^ v5724)
   t45 = (v5753 * v5713)
   t46 = (v5760 ^ v5669)
   t47 = (v5771 ^ v5764)
   t48 = (v5795 ^ v5793)
   t49 = (v5797 * v5793)
   t50 = (v5808 >> 0x3c)
   t51 = (v5817 >> 0x20)
   t52 = (v5819 >> (zext<64>(extract<7:0>(v5810)) & 0x3f))
   t53 = (v5826 ^ v5804)
   t54 = (v5833 * v5793)
   t55 = (v5840 ^ v5669)
   t56 = (v5851 ^ v5844)
   t57 = (v5909 | v5700)
   t58 = (v5911 | v5860)
   t59 = concat(0x0, ((v5930 == 1) ? 0x1 : 0x0))
   t60 = (v5938 ^ v5936)
   t61 = (v5940 * v5936)
   t62 = (v5951 >> 0x3c)
   t63 = (v5960 >> 0x20)
   t64 = (v5962 >> (zext<64>(extract<7:0>(v5953)) & 0x3f))
   t65 = zext<?>(v5976)
   t66 = (v5969 ^ v5947)
   t67 = (v5995 * v5936)
   t68 = (v6002 ^ v5669)
   t69 = (v6032 - v6024)
   t70 = (v6042 + v6034)
   t71 = (v6044 * v5977)
   t72 = (v6052 + v6024)
   t73 = (v6066 ^ v6064)
   t74 = (v6068 * v6064)
   t75 = (v6079 >> 0x3c)
   t76 = (v6088 >> 0x20)
   t77 = (v6090 >> (zext<64>(extract<7:0>(v6081)) & 0x3f))
   t78 = (v6097 ^ v6075)
   t79 = (v6113 ^ v6111)
   t80 = (v6115 * v6111)
   t81 = (v6126 >> 0x3c)
   t82 = (v6135 >> 0x20)
   t83 = (v6137 >> (zext<64>(extract<7:0>(v6128)) & 0x3f))
   t84 = (v6104 * v6064)
   t85 = (v6144 ^ v6122)
   t86 = (v6155 * v6111)
   t87 = (v6151 ^ v6162)
   t88 = (v6175 ^ v6173)
   t89 = (v6177 * v6173)
   t90 = (v6188 >> 0x3c)
   t91 = (v6197 >> 0x20)
   t92 = (v6199 >> (zext<64>(extract<7:0>(v6190)) & 0x3f))
   t93 = (v6213 ^ v6166)
   t94 = (v6206 ^ v6184)
   t95 = (v6222 * v6173)
   t96 = (v6233 - v6056)
   t97 = (v6229 ^ v6162)
   t98 = (v6250 ^ v6243)
   t99 = concat(0x0, ((v6264 == 1) ? 0x1 : 0x0))
  t100 = (v5582 ^ v6275)
  t101 = (v6277 * v6275)
  t102 = (v6288 >> 0x3c)
  t103 = (v6297 >> 0x20)
  t104 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
  t105 = (v6306 ^ v6284)
  t106 = (v6313 * v6275)
  t107 = (v6320 ^ v6162)
  t108 = (v6331 ^ v6324)
  t109 = (v6333 | v6215)
  t110 = (v6259 | v6340)
  t111 = concat(0x0, ((v6363 == 0) ? 0x1 : 0x0))
  t112 = zext<?>(v6371)
  t113 = (v6401 | v6379)
  t114 = (v6235 * v6414)
  t115 = (v6440 ^ v6436)
  t116 = (v6442 * v6436)
  t117 = (v6453 >> 0x3c)
  t118 = (v6462 >> 0x20)
  t119 = (v6464 >> (zext<64>(extract<7:0>(v6455)) & 0x3f))
  t120 = (v6478 - v6056)
  t121 = (v6480 - v6432)
  t122 = (v6471 ^ v6449)
  t123 = (v6496 * v6436)
  t124 = (v6509 ^ v6507)
  t125 = (v6511 * v6507)
  t126 = (v6522 >> 0x3c)
  t127 = (v6531 >> 0x20)
  t128 = (v6533 >> (zext<64>(extract<7:0>(v6524)) & 0x3f))
  t129 = (v6540 ^ v6518)
  t130 = (v6547 * v6507)
  t131 = (v6554 ^ v6503)
  t132 = (v6567 ^ v6565)
  t133 = (v6569 * v6565)
  t134 = (v6580 >> 0x3c)
  t135 = (v6589 >> 0x20)
  t136 = (v6591 >> (zext<64>(extract<7:0>(v6582)) & 0x3f))
  t137 = (v6605 ^ v6558)
  t138 = (v6598 ^ v6576)
  t139 = (v6614 * v6565)
  t140 = (v6621 ^ v6503)
  t141 = (v6632 ^ v6625)
  t142 = (v6634 | v6607)
  t143 = (v6650 ^ v6648)
  t144 = (v6652 * v6648)
  t145 = (v6663 >> 0x3c)
  t146 = (v6672 >> 0x20)
  t147 = (v6674 >> (zext<64>(extract<7:0>(v6665)) & 0x3f))
  t148 = (v6681 ^ v6659)
  t149 = (v6688 * v6648)
  t150 = (v6695 ^ v6503)
  t151 = (v6706 ^ v6699)
  t152 = (v6708 | v6641)
  t153 = concat(0x0, ((v6757 == 1) ? 0x1 : 0x0))
  t154 = (v6780 ^ v6778)
  t155 = (v6782 * v6778)
  t156 = (v6793 >> 0x3c)
  t157 = (v6802 >> 0x20)
  t158 = (v6804 >> (zext<64>(extract<7:0>(v6795)) & 0x3f))
  t159 = (v6811 ^ v6789)
  t160 = (v6842 * v6778)
  t161 = (v6849 ^ v6503)
  t162 = (v6860 - v6056)
  t163 = (v6862 - v6432)
  t164 = (v6886 + v6878)
  t165 = (v6056 + v2805)
  t166 = (v6896 + v6432)
  t167 = (v6932 | v5773)
  t168 = (v6941 - v6943)
  t169 = (v6934 | v5693)
  t170 = concat(extract<63:8>(v6966), ((v6971 == 0) ? 0x1 : 0x0))
  t171 = concat(extract<63:8>(v6966), (((v6971 == 0) ? 0x1 : 0x0) & 0xce))
  t172 = zext<?>(v6990)
  t173 = (v6991 | v6993)
  t174 = (v6945 * v6995)
  t175 = (v7019 - v6943)
  t176 = (v7013 + v6943)
  t177 = (v7021 - v7013)
  t178 = (v7086 - v7017)
  t179 = (v7088 * v6993)
  t180 = (v7017 + v7096)
  t181 = (v7108 - v7100)
  t182 = -(v7130)
  t183 = -(v6438)
  t184 = (v7186 * v7194)
  t185 = (v7200 >> 0x1b)
  t186 = (v7196 + v6438)
  t187 = (v7202 - v7209)
  t188 = (v7225 - v7209)
  t189 = (v7232 - v7219)
  t190 = (v7248 + v7240)
  t191 = (v7209 + v7219)
  t192 = (v7219 + v7196)
  t193 = -(v7288)
  t194 = (0x3e62a + (v7391 + v6924))
  t195 = -(v7486)
  t196 = (v7496 * v7194)
  t197 = zext<?>(v7527)
  t198 = (v7504 + v7486)
  t199 = (v7528 - v7535)
  t200 = (v7551 - v7535)
  t201 = (v7558 - v7545)
  t202 = (v7574 + v7566)
  t203 = (v7535 + v7545)
  t204 = (v7545 + v7504)
  t205 = -(v7614)
  t206 = (v7653 - v7655)
  t207 = (v7665 | v5977)
  t208 = (v7674 | v7667)
  t209 = (v7676 * v7657)
  t210 = (v7683 + v7655)
  t211 = (v7699 - v7687)
  t212 = (v7711 + v7703)
  t213 = (v7721 - v7687)
  t214 = (v7725 + v3729)
  t215 = (v7753 + v7745)
  t216 = (v7798 * v7806)
  t217 = (v7816 - v7808)
  t218 = (v7954 ^ v7962)
  t219 = (v7812 - v7964)
  t220 = concat(0x0, ((v7992 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v7996)
  t222 = zext<?>(v7999)
  t223 = zext<?>(v8029)
  t224 = (v8037 * v7971)
  t225 = (v8044 + v7964)
  t226 = (v8067 - v8069)
  t227 = (v8071 * v7806)
  t228 = (v8083 - v8069)
  t229 = (v8069 + v8079)
  t230 = (v8085 - v8079)
  t231 = (v8144 - v8146)
  t232 = (v8148 * v7806)
  t233 = (v8171 * v8164)
  t234 = (v8196 - v8146)
  t235 = (v8198 - v8160)
  t236 = (v8218 + v8146)
  t237 = zext<?>(v8253)
  t238 = (v8260 * v7667)
  t239 = -(v8272)
  t240 = (v8282 * v8290)
  t241 = (v8247 - v8272)
  t242 = (v8296 - v8292)
  t243 = (v8314 + v8306)
  t244 = (v8304 + v8292)
  t245 = (v8324 + v8268)
  t246 = -(v8356)
  t247 = (v8395 - v8397)
  t248 = (v8399 * v8164)
  t249 = (v8407 + v8397)
  t250 = (v6853 + v8430)
  t251 = (v8508 - v8501)
  t252 = (v8526 + v8518)
  t253 = (v8569 + v6006)
  t254 = (v8571 * v5977)
  t255 = (v8597 + v8579)
  t256 = (v8624 * v7667)
  t257 = (v8632 * v7667)
  t258 = (v8644 + v8640)
  t259 = (v8646 * v8290)
  t260 = (v8640 - v8654)
  t261 = (v8666 + v8658)
  t262 = (v8680 + v8688)
  t263 = (v8626 + v8583)
  t264 = (v8702 + v8654)
  t265 = (v8734 + v8726)
  t266 = (v8736 + v7393)
  t267 = (v8972 * v8970)
  t268 = (v8978 >> 0x20)
  t269 = (v8987 >> 0x3c)
  t270 = (v8980 >> (zext<64>(extract<7:0>(v8989)) & 0x3f))
  t271 = (v8996 ^ v8974)
  t272 = (v9005 * v8970)
  t273 = (v9012 ^ v8806)
  t274 = (v8960 << 0x1b)
  t275 = (v9034 | v8794)
  t276 = (v9003 * v9027)
  t277 = (v9106 ^ v8968)
  t278 = zext<?>(v9130)
  t279 = zext<?>(v9135)
  t280 = (v10485 ^ v9226)
  t281 = (v11186 - v11169)
  t282 = (v11209 + v11169)
  t283 = (v11324 ^ v11322)
  t284 = (v11326 * v11322)
  t285 = (v11337 >> 0x3c)
  t286 = (v11346 >> 0x20)
  t287 = (v11348 >> (zext<64>(extract<7:0>(v11339)) & 0x3f))
  t288 = (v11364 ^ v11362)
  t289 = (v11366 * v11362)
  t290 = (v11377 >> 0x3c)
  t291 = (v11386 >> 0x20)
  t292 = (v11388 >> (zext<64>(extract<7:0>(v11379)) & 0x3f))
  t293 = (v11355 ^ v11333)
  t294 = (v11402 * v11322)
  t295 = (v11395 ^ v11373)
  t296 = (v11413 * v11362)
  t297 = (v11420 ^ v11409)
  t298 = (v11431 ^ v11424)
  t299 = (v11455 ^ v11453)
  t300 = (v11457 * v11453)
  t301 = (v11468 >> 0x3c)
  t302 = (v11477 >> 0x20)
  t303 = (v11479 >> (zext<64>(extract<7:0>(v11470)) & 0x3f))
  t304 = (v11486 ^ v11464)
  t305 = (v11493 * v11453)
  t306 = (v11500 ^ v11409)
  t307 = (v11511 ^ v11504)
  t308 = (v11535 ^ v11533)
  t309 = (v11537 * v11533)
  t310 = (v11548 >> 0x3c)
  t311 = (v11557 >> 0x20)
  t312 = (v11559 >> (zext<64>(extract<7:0>(v11550)) & 0x3f))
  t313 = (v11566 ^ v11544)
  t314 = (v11573 * v11533)
  t315 = (v11580 ^ v11409)
  t316 = (v11591 ^ v11584)
  t317 = (v11669 | v11440)
  t318 = (v11671 | v11593)
  t319 = concat(0x0, ((v11690 == 1) ? 0x1 : 0x0))
  t320 = (v10544 ^ v11694)
  t321 = (v11696 * v11694)
  t322 = (v11707 >> 0x3c)
  t323 = (v11716 >> 0x20)
  t324 = (v11718 >> (zext<64>(extract<7:0>(v11709)) & 0x3f))
  t325 = zext<?>(v11732)
  t326 = (v11725 ^ v11703)
  t327 = (v11751 * v11694)
  t328 = (v11758 ^ v11409)
  t329 = (v11771 - v11665)
  t330 = (v11787 + v11779)
  t331 = (v11789 * v11733)
  t332 = (v11821 - v11815)
  t333 = (v11837 + v11829)
  t334 = (v11847 + v11815)
  t335 = (v11863 + v11855)
  t336 = (v11865 + v11882)
  t337 = (v11918 & v11943)
  t338 = (v11943 >> 0x2a)
  t339 = (v11983 - v11990)
  t340 = (v12000 + v11992)
  t341 = (v12010 + v11990)
  t342 = (v11945 - v12022)
  t343 = (v12032 + v12022)
  t344 = concat(extract<63:8>(v12022), 0x0)
  t345 = concat(extract<63:8>(v11733), 0x16)
  t346 = concat(extract<63:8>(v12022), 0x16)
  t347 = concat(extract<63:8>(v12022), 0x17)
  t348 = (v12071 + v11169)
  t349 = (v11593 | v11433)
  t350 = (v12124 | v11513)
  t351 = concat(extract<63:8>(v12014), ((v12149 == 0) ? 0x1 : 0x0))
  t352 = (v12232 + v11762)
  t353 = (v12250 - v12260)
  t354 = (v12272 + v12264)
  t355 = (v12274 * v12282)
  t356 = (v12282 | v12258)
  t357 = (v12297 * v12288)
  t358 = (v12309 * v12288)
  t359 = (v12288 * v12315)
  t360 = (v12321 + v12317)
  t361 = concat(extract<63:8>(v12014), (((v12149 == 0) ? 0x1 : 0x0) & 0x16))
  t362 = concat(0x0, (0x1 | (((v12149 == 0) ? 0x1 : 0x0) & 0x16)))
  t363 = zext<?>(v12359)
  t364 = (v12362 * v12360)
  t365 = (v12368 + v12364)
  t366 = (v12370 * v10629)
  t367 = (v12395 + v12305)
  t368 = (v12444 + v12284)
  t369 = (v12311 + v12230)
  t370 = (v12471 + v12345)
  t371 = (v12479 + v11886)
  t372 = (v12495 + v12487)
  t373 = zext<?>(v12722)
  t374 = (v12720 << 0x2a)
  t375 = (v12727 | v12547)
  t376 = (v12743 * v12741)
  t377 = (v12749 >> 0x20)
  t378 = (v12758 >> 0x3c)
  t379 = (v12751 >> (zext<64>(extract<7:0>(v12760)) & 0x3f))
  t380 = (v12767 ^ v12745)
  t381 = (v12774 * v12741)
  t382 = (v12781 ^ v12734)
  t383 = zext<?>(v12792)
  t384 = zext<?>(v12795)
  t385 = zext<?>(v12803)
  t386 = zext<?>(v12812)
  t387 = concat(extract<63:8>(v12813), (extract<7:0>(v12812) ^ 0x57))
  t388 = zext<?>(v12830)
  t389 = zext<?>(v12849)
  t390 = zext<?>(v12854)
  t391 = zext<?>(v12862)
  t392 = zext<?>(v12867)
  t393 = zext<?>(v12875)
  t394 = zext<?>(v12885)
  t395 = zext<?>(v12893)
  t396 = concat(extract<63:8>(v12894), (extract<7:0>(v12893) ^ 0xf4))
  t397 = zext<?>(v12907)
  t398 = zext<?>(v12915)
  t399 = zext<?>(v12920)
  t400 = zext<?>(v12928)
  t401 = zext<?>(v12933)
  t402 = zext<?>(v12945)
  t403 = zext<?>(v12953)
  t404 = zext<?>(v12961)
  t405 = zext<?>(v12969)
  t406 = zext<?>(v12974)
  t407 = zext<?>(v12982)
  t408 = zext<?>(v12990)
  t409 = zext<?>(v12998)
  t410 = zext<?>(v13003)
  t411 = zext<?>(v13011)
  t412 = zext<?>(v13019)
  t413 = concat(extract<63:8>(v13020), ~(extract<7:0>(v13019)))
  t414 = zext<?>(v13028)
  t415 = zext<?>(v13043)
  t416 = zext<?>(v13051)
  t417 = concat(extract<63:8>(v13052), (extract<7:0>(v13051) ^ 0xd2))
  t418 = zext<?>(v13063)
  t419 = zext<?>(v13071)
  t420 = zext<?>(v13079)
  t421 = zext<?>(v13087)
  t422 = zext<?>(v13092)
  t423 = zext<?>(v13115)
  t424 = zext<?>(v13120)
  t425 = zext<?>(v13136)
  t426 = zext<?>(v13141)
  t427 = zext<?>(v13150)
  t428 = (v13165 * v12785)
  t429 = -(v13167)
  t430 = (v13183 * v12785)
  t431 = -(v13185)
  t432 = (v13163 * v12785)
  t433 = -(v13218)
  t434 = (v13230 * v12785)
  t435 = (v13236 ^ v12734)
  t436 = (v13238 ^ v13232)
  t437 = (v13161 * v12785)
  t438 = (v13256 - v13252)
  t439 = extract<63:56>(v2059)
  t440 = extract<55:48>(v2059)
  t441 = extract<47:40>(v2059)
  t442 = extract<39:32>(v2059)
  t443 = extract<31:24>(v2059)
  t444 = extract<23:16>(v2059)
  t445 = extract<15:8>(v2059)
  t446 = extract<63:56>(v2050)
  t447 = extract<55:48>(v2050)
  t448 = extract<47:40>(v2050)
  t449 = extract<39:32>(v2050)
  t450 = extract<31:24>(v2050)
  t451 = extract<23:16>(v2050)
  t452 = extract<15:8>(v2050)
  t453 = extract<63:56>(v2056)
  t454 = extract<55:48>(v2056)
  t455 = extract<47:40>(v2056)
  t456 = extract<39:32>(v2056)
  t457 = extract<31:24>(v2056)
  t458 = extract<23:16>(v2056)
  t459 = extract<15:8>(v2056)
  t460 = extract<63:56>(v2048)
  t461 = extract<55:48>(v2048)
  t462 = extract<47:40>(v2048)
  t463 = extract<39:32>(v2048)
  t464 = extract<31:24>(v2048)
  t465 = extract<23:16>(v2048)
  t466 = extract<15:8>(v2048)
  t467 = extract<63:56>(v2049)
  t468 = extract<55:48>(v2049)
  t469 = extract<47:40>(v2049)
  t470 = extract<39:32>(v2049)
  t471 = extract<31:24>(v2049)
  t472 = extract<23:16>(v2049)
  t473 = extract<15:8>(v2049)
  t474 = extract<63:56>(v2055)
  t475 = extract<55:48>(v2055)
  t476 = extract<47:40>(v2055)
  t477 = extract<39:32>(v2055)
  t478 = extract<31:24>(v2055)
  t479 = extract<23:16>(v2055)
  t480 = extract<15:8>(v2055)
  t481 = extract<63:56>(v2054)
  t482 = extract<55:48>(v2054)
  t483 = extract<47:40>(v2054)
  t484 = extract<39:32>(v2054)
  t485 = extract<31:24>(v2054)
  t486 = extract<23:16>(v2054)
  t487 = extract<15:8>(v2054)
  t488 = extract<63:56>(v2051)
  t489 = extract<55:48>(v2051)
  t490 = extract<47:40>(v2051)
  t491 = extract<39:32>(v2051)
  t492 = extract<31:24>(v2051)
  t493 = extract<23:16>(v2051)
  t494 = extract<15:8>(v2051)
  t495 = extract<63:56>(v2247)
  t496 = extract<55:48>(v2247)
  t497 = extract<47:40>(v2247)
  t498 = extract<39:32>(v2247)
  t499 = extract<31:24>(v2247)
  t500 = extract<23:16>(v2247)
  t501 = extract<15:8>(v2247)
  t502 = extract<63:56>(v2058)
  t503 = extract<55:48>(v2058)
  t504 = extract<47:40>(v2058)
  t505 = extract<39:32>(v2058)
  t506 = extract<31:24>(v2058)
  t507 = extract<23:16>(v2058)
  t508 = extract<15:8>(v2058)
  t509 = extract<63:56>(v2053)
  t510 = extract<55:48>(v2053)
  t511 = extract<47:40>(v2053)
  t512 = extract<39:32>(v2053)
  t513 = extract<31:24>(v2053)
  t514 = extract<23:16>(v2053)
  t515 = extract<15:8>(v2053)
  t516 = extract<63:56>(v2057)
  t517 = extract<55:48>(v2057)
  t518 = extract<47:40>(v2057)
  t519 = extract<39:32>(v2057)
  t520 = extract<31:24>(v2057)
  t521 = extract<23:16>(v2057)
  t522 = extract<15:8>(v2057)
  t523 = extract<63:56>(v2818)
  t524 = extract<55:48>(v2818)
  t525 = extract<47:40>(v2818)
  t526 = extract<39:32>(v2818)
  t527 = extract<31:24>(v2818)
  t528 = extract<23:16>(v2818)
  t529 = extract<15:8>(v2818)
  t530 = extract<63:56>(v2831)
  t531 = extract<55:48>(v2831)
  t532 = extract<47:40>(v2831)
  t533 = extract<39:32>(v2831)
  t534 = extract<31:24>(v2831)
  t535 = extract<23:16>(v2831)
  t536 = extract<15:8>(v2831)
  t537 = extract<63:56>(v2857)
  t538 = extract<55:48>(v2857)
  t539 = extract<47:40>(v2857)
  t540 = extract<39:32>(v2857)
  t541 = extract<31:24>(v2857)
  t542 = extract<23:16>(v2857)
  t543 = extract<15:8>(v2857)
  t544 = extract<63:56>(v2941)
  t545 = extract<55:48>(v2941)
  t546 = extract<47:40>(v2941)
  t547 = extract<39:32>(v2941)
  t548 = extract<31:24>(v2941)
  t549 = extract<23:16>(v2941)
  t550 = extract<15:8>(v2941)
  t551 = extract<63:56>(v2958)
  t552 = extract<55:48>(v2958)
  t553 = extract<47:40>(v2958)
  t554 = extract<39:32>(v2958)
  t555 = extract<31:24>(v2958)
  t556 = extract<23:16>(v2958)
  t557 = extract<15:8>(v2958)
  t558 = extract<63:56>(v2971)
  t559 = extract<55:48>(v2971)
  t560 = extract<47:40>(v2971)
  t561 = extract<39:32>(v2971)
  t562 = extract<31:24>(v2971)
  t563 = extract<23:16>(v2971)
  t564 = extract<15:8>(v2971)
  t565 = extract<63:56>(v2984)
  t566 = extract<55:48>(v2984)
  t567 = extract<47:40>(v2984)
  t568 = extract<39:32>(v2984)
  t569 = extract<31:24>(v2984)
  t570 = extract<23:16>(v2984)
  t571 = extract<15:8>(v2984)
  t572 = extract<63:56>(v2997)
  t573 = extract<55:48>(v2997)
  t574 = extract<47:40>(v2997)
  t575 = extract<39:32>(v2997)
  t576 = extract<31:24>(v2997)
  t577 = extract<23:16>(v2997)
  t578 = extract<15:8>(v2997)
  t579 = extract<63:56>(v3023)
  t580 = extract<55:48>(v3023)
  t581 = extract<47:40>(v3023)
  t582 = extract<39:32>(v3023)
  t583 = extract<31:24>(v3023)
  t584 = extract<23:16>(v3023)
  t585 = extract<15:8>(v3023)
  t586 = extract<63:56>(v3049)
  t587 = extract<55:48>(v3049)
  t588 = extract<47:40>(v3049)
  t589 = extract<39:32>(v3049)
  t590 = extract<31:24>(v3049)
  t591 = extract<23:16>(v3049)
  t592 = extract<15:8>(v3049)
  t593 = extract<63:56>(v5385)
  t594 = extract<55:48>(v5385)
  t595 = extract<47:40>(v5385)
  t596 = extract<39:32>(v5385)
  t597 = extract<31:24>(v5385)
  t598 = extract<23:16>(v5385)
  t599 = extract<15:8>(v5385)
  t600 = extract<63:56>(v5693)
  t601 = extract<55:48>(v5693)
  t602 = extract<47:40>(v5693)
  t603 = extract<39:32>(v5693)
  t604 = extract<31:24>(v5693)
  t605 = extract<23:16>(v5693)
  t606 = extract<15:8>(v5693)
  t607 = extract<63:56>(v5773)
  t608 = extract<55:48>(v5773)
  t609 = extract<47:40>(v5773)
  t610 = extract<39:32>(v5773)
  t611 = extract<31:24>(v5773)
  t612 = extract<23:16>(v5773)
  t613 = extract<15:8>(v5773)
  t614 = extract<63:56>(v5853)
  t615 = extract<55:48>(v5853)
  t616 = extract<47:40>(v5853)
  t617 = extract<39:32>(v5853)
  t618 = extract<31:24>(v5853)
  t619 = extract<23:16>(v5853)
  t620 = extract<15:8>(v5853)
  t621 = (extract<31:0>(v5934) & 0x1)
  t622 = extract<63:56>(v5977)
  t623 = extract<55:48>(v5977)
  t624 = extract<47:40>(v5977)
  t625 = extract<39:32>(v5977)
  t626 = extract<31:24>(v5976)
  t627 = extract<23:16>(v5976)
  t628 = extract<15:8>(v5976)
  t629 = extract<63:56>(v6006)
  t630 = extract<55:48>(v6006)
  t631 = extract<47:40>(v6006)
  t632 = extract<39:32>(v6006)
  t633 = extract<31:24>(v6006)
  t634 = extract<23:16>(v6006)
  t635 = extract<15:8>(v6006)
  t636 = ((v6264 == 1) ? 0x1 : 0x0)
  t637 = extract<31:0>(v6266)
  t638 = extract<63:56>(v6340)
  t639 = extract<55:48>(v6340)
  t640 = extract<47:40>(v6340)
  t641 = extract<39:32>(v6340)
  t642 = extract<31:24>(v6340)
  t643 = extract<23:16>(v6340)
  t644 = extract<15:8>(v6340)
  t645 = (extract<31:0>(v6367) & 0x1)
  t646 = extract<63:56>(v6372)
  t647 = extract<55:48>(v6372)
  t648 = extract<47:40>(v6372)
  t649 = extract<39:32>(v6372)
  t650 = extract<31:24>(v6371)
  t651 = extract<23:16>(v6371)
  t652 = extract<15:8>(v6371)
  t653 = extract<63:56>(v6414)
  t654 = extract<55:48>(v6414)
  t655 = extract<47:40>(v6414)
  t656 = extract<39:32>(v6414)
  t657 = extract<31:24>(v6414)
  t658 = extract<23:16>(v6414)
  t659 = extract<15:8>(v6414)
  t660 = (((v6971 == 0) ? 0x1 : 0x0) & 0xce)
  t661 = zext<?>(v6989)
  t662 = extract<63:56>(v6995)
  t663 = extract<55:48>(v6995)
  t664 = extract<47:40>(v6995)
  t665 = extract<39:32>(v6995)
  t666 = extract<31:24>(v6995)
  t667 = extract<23:16>(v6995)
  t668 = extract<15:8>(v6995)
  t669 = extract<63:56>(v7393)
  t670 = extract<55:48>(v7393)
  t671 = extract<47:40>(v7393)
  t672 = extract<39:32>(v7393)
  t673 = extract<31:24>(v7393)
  t674 = extract<23:16>(v7393)
  t675 = extract<15:8>(v7393)
  t676 = extract<63:56>(v7078)
  t677 = extract<55:48>(v7078)
  t678 = extract<47:40>(v7078)
  t679 = extract<39:32>(v7078)
  t680 = extract<31:24>(v7078)
  t681 = extract<23:16>(v7078)
  t682 = extract<15:8>(v7078)
  t683 = extract<63:56>(v7150)
  t684 = extract<55:48>(v7150)
  t685 = extract<47:40>(v7150)
  t686 = extract<39:32>(v7150)
  t687 = extract<31:24>(v7150)
  t688 = extract<23:16>(v7150)
  t689 = extract<15:8>(v7150)
  t690 = extract<63:56>(v7310)
  t691 = extract<55:48>(v7310)
  t692 = extract<47:40>(v7310)
  t693 = extract<39:32>(v7310)
  t694 = extract<31:24>(v7310)
  t695 = extract<23:16>(v7310)
  t696 = extract<15:8>(v7310)
  t697 = (0x7ffffff & extract<31:0>(v2997))
  t698 = extract<63:56>(v7634)
  t699 = extract<55:48>(v7634)
  t700 = extract<47:40>(v7634)
  t701 = extract<39:32>(v7634)
  t702 = extract<31:24>(v7634)
  t703 = extract<23:16>(v7634)
  t704 = extract<15:8>(v7634)
  t705 = extract<63:56>(v7775)
  t706 = extract<55:48>(v7775)
  t707 = extract<47:40>(v7775)
  t708 = extract<39:32>(v7775)
  t709 = extract<31:24>(v7775)
  t710 = extract<23:16>(v7775)
  t711 = extract<15:8>(v7775)
  t712 = extract<63:56>(v7846)
  t713 = extract<55:48>(v7846)
  t714 = extract<47:40>(v7846)
  t715 = extract<39:32>(v7846)
  t716 = extract<31:24>(v7846)
  t717 = extract<23:16>(v7846)
  t718 = extract<15:8>(v7846)
  t719 = (v7996 & extract<31:0>(v7994))
  t720 = (0xfe & v7999)
  t721 = extract<63:56>(v8048)
  t722 = extract<55:48>(v8048)
  t723 = extract<47:40>(v8048)
  t724 = extract<39:32>(v8048)
  t725 = extract<31:24>(v8048)
  t726 = extract<23:16>(v8048)
  t727 = extract<15:8>(v8048)
  t728 = extract<63:56>(v8113)
  t729 = extract<55:48>(v8113)
  t730 = extract<47:40>(v8113)
  t731 = extract<39:32>(v8113)
  t732 = extract<31:24>(v8113)
  t733 = extract<23:16>(v8113)
  t734 = extract<15:8>(v8113)
  t735 = extract<63:56>(v8177)
  t736 = extract<55:48>(v8177)
  t737 = extract<47:40>(v8177)
  t738 = extract<39:32>(v8177)
  t739 = extract<31:24>(v8177)
  t740 = extract<23:16>(v8177)
  t741 = extract<15:8>(v8177)
  t742 = extract<63:56>(v8226)
  t743 = extract<55:48>(v8226)
  t744 = extract<47:40>(v8226)
  t745 = extract<39:32>(v8226)
  t746 = extract<31:24>(v8226)
  t747 = extract<23:16>(v8226)
  t748 = extract<15:8>(v8226)
  t749 = (extract<31:0>(v8251) * 0x1c2e3f9b)
  t750 = extract<63:56>(v8376)
  t751 = extract<55:48>(v8376)
  t752 = extract<47:40>(v8376)
  t753 = extract<39:32>(v8376)
  t754 = extract<31:24>(v8376)
  t755 = extract<23:16>(v8376)
  t756 = extract<15:8>(v8376)
  t757 = extract<63:56>(v8411)
  t758 = extract<55:48>(v8411)
  t759 = extract<47:40>(v8411)
  t760 = extract<39:32>(v8411)
  t761 = extract<31:24>(v8411)
  t762 = extract<23:16>(v8411)
  t763 = extract<15:8>(v8411)
  t764 = extract<63:56>(v8605)
  t765 = extract<55:48>(v8605)
  t766 = extract<47:40>(v8605)
  t767 = extract<39:32>(v8605)
  t768 = extract<31:24>(v8605)
  t769 = extract<23:16>(v8605)
  t770 = extract<15:8>(v8605)
  t771 = extract<63:56>(v8800)
  t772 = extract<55:48>(v8800)
  t773 = extract<47:40>(v8800)
  t774 = extract<39:32>(v8800)
  t775 = extract<31:24>(v8800)
  t776 = extract<23:16>(v8800)
  t777 = extract<15:8>(v8800)
  t778 = extract<63:56>(v8804)
  t779 = extract<55:48>(v8804)
  t780 = extract<47:40>(v8804)
  t781 = extract<39:32>(v8804)
  t782 = extract<31:24>(v8804)
  t783 = extract<23:16>(v8804)
  t784 = extract<15:8>(v8804)
  t785 = extract<63:56>(v8824)
  t786 = extract<55:48>(v8824)
  t787 = extract<47:40>(v8824)
  t788 = extract<39:32>(v8824)
  t789 = extract<31:24>(v8824)
  t790 = extract<23:16>(v8824)
  t791 = extract<15:8>(v8824)
  t792 = extract<63:56>(v8814)
  t793 = extract<55:48>(v8814)
  t794 = extract<47:40>(v8814)
  t795 = extract<39:32>(v8814)
  t796 = extract<31:24>(v8814)
  t797 = extract<23:16>(v8814)
  t798 = extract<15:8>(v8814)
  t799 = extract<63:56>(v8820)
  t800 = extract<55:48>(v8820)
  t801 = extract<47:40>(v8820)
  t802 = extract<39:32>(v8820)
  t803 = extract<31:24>(v8820)
  t804 = extract<23:16>(v8820)
  t805 = extract<15:8>(v8820)
  t806 = extract<63:56>(v8778)
  t807 = extract<55:48>(v8778)
  t808 = extract<47:40>(v8778)
  t809 = extract<39:32>(v8778)
  t810 = extract<31:24>(v8778)
  t811 = extract<23:16>(v8778)
  t812 = extract<15:8>(v8778)
  t813 = extract<63:56>(v8834)
  t814 = extract<55:48>(v8834)
  t815 = extract<47:40>(v8834)
  t816 = extract<39:32>(v8834)
  t817 = extract<31:24>(v8834)
  t818 = extract<23:16>(v8834)
  t819 = extract<15:8>(v8834)
  t820 = extract<63:56>(v8812)
  t821 = extract<55:48>(v8812)
  t822 = extract<47:40>(v8812)
  t823 = extract<39:32>(v8812)
  t824 = extract<31:24>(v8812)
  t825 = extract<23:16>(v8812)
  t826 = extract<15:8>(v8812)
  t827 = extract<63:56>(v8806)
  t828 = extract<55:48>(v8806)
  t829 = extract<47:40>(v8806)
  t830 = extract<39:32>(v8806)
  t831 = extract<31:24>(v8806)
  t832 = extract<23:16>(v8806)
  t833 = extract<15:8>(v8806)
  t834 = extract<63:56>(v8784)
  t835 = extract<55:48>(v8784)
  t836 = extract<47:40>(v8784)
  t837 = extract<39:32>(v8784)
  t838 = extract<31:24>(v8784)
  t839 = extract<23:16>(v8784)
  t840 = extract<15:8>(v8784)
  t841 = -(v9110)
  t842 = (extract<31:0>(v9027) * 0xe34d7424)
  t843 = (0x254e151d ^ v9130)
  t844 = extract<63:56>(v9223)
  t845 = extract<55:48>(v9223)
  t846 = extract<47:40>(v9223)
  t847 = extract<39:32>(v9223)
  t848 = extract<31:24>(v9223)
  t849 = extract<23:16>(v9223)
  t850 = extract<15:8>(v9223)
  t851 = extract<63:56>(v9207)
  t852 = extract<55:48>(v9207)
  t853 = extract<47:40>(v9207)
  t854 = extract<39:32>(v9207)
  t855 = extract<31:24>(v9207)
  t856 = extract<23:16>(v9207)
  t857 = extract<15:8>(v9207)
  t858 = extract<63:56>(v9306)
  t859 = extract<55:48>(v9306)
  t860 = extract<47:40>(v9306)
  t861 = extract<39:32>(v9306)
  t862 = extract<31:24>(v9306)
  t863 = extract<23:16>(v9306)
  t864 = extract<15:8>(v9306)
  t865 = extract<63:56>(v9217)
  t866 = extract<55:48>(v9217)
  t867 = extract<47:40>(v9217)
  t868 = extract<39:32>(v9217)
  t869 = extract<31:24>(v9217)
  t870 = extract<23:16>(v9217)
  t871 = extract<15:8>(v9217)
  t872 = extract<63:56>(v9152)
  t873 = extract<55:48>(v9152)
  t874 = extract<47:40>(v9152)
  t875 = extract<39:32>(v9152)
  t876 = extract<31:24>(v9152)
  t877 = extract<23:16>(v9152)
  t878 = extract<15:8>(v9152)
  t879 = extract<63:56>(v9154)
  t880 = extract<55:48>(v9154)
  t881 = extract<47:40>(v9154)
  t882 = extract<39:32>(v9154)
  t883 = extract<31:24>(v9154)
  t884 = extract<23:16>(v9154)
  t885 = extract<15:8>(v9154)
  t886 = extract<63:56>(v9238)
  t887 = extract<55:48>(v9238)
  t888 = extract<47:40>(v9238)
  t889 = extract<39:32>(v9238)
  t890 = extract<31:24>(v9238)
  t891 = extract<23:16>(v9238)
  t892 = extract<15:8>(v9238)
  t893 = extract<63:56>(v9235)
  t894 = extract<55:48>(v9235)
  t895 = extract<47:40>(v9235)
  t896 = extract<39:32>(v9235)
  t897 = extract<31:24>(v9235)
  t898 = extract<23:16>(v9235)
  t899 = extract<15:8>(v9235)
  t900 = extract<63:56>(v9433)
  t901 = extract<55:48>(v9433)
  t902 = extract<47:40>(v9433)
  t903 = extract<39:32>(v9433)
  t904 = extract<31:24>(v9433)
  t905 = extract<23:16>(v9433)
  t906 = extract<15:8>(v9433)
  t907 = extract<63:56>(v9430)
  t908 = extract<55:48>(v9430)
  t909 = extract<47:40>(v9430)
  t910 = extract<39:32>(v9430)
  t911 = extract<31:24>(v9430)
  t912 = extract<23:16>(v9430)
  t913 = extract<15:8>(v9430)
  t914 = extract<63:56>(v9229)
  t915 = extract<55:48>(v9229)
  t916 = extract<47:40>(v9229)
  t917 = extract<39:32>(v9229)
  t918 = extract<31:24>(v9229)
  t919 = extract<23:16>(v9229)
  t920 = extract<15:8>(v9229)
  t921 = extract<63:56>(v9226)
  t922 = extract<55:48>(v9226)
  t923 = extract<47:40>(v9226)
  t924 = extract<39:32>(v9226)
  t925 = extract<31:24>(v9226)
  t926 = extract<23:16>(v9226)
  t927 = extract<15:8>(v9226)
  t928 = extract<63:56>(v9232)
  t929 = extract<55:48>(v9232)
  t930 = extract<47:40>(v9232)
  t931 = extract<39:32>(v9232)
  t932 = extract<31:24>(v9232)
  t933 = extract<23:16>(v9232)
  t934 = extract<15:8>(v9232)
  t935 = extract<63:56>(v9594)
  t936 = extract<55:48>(v9594)
  t937 = extract<47:40>(v9594)
  t938 = extract<39:32>(v9594)
  t939 = extract<31:24>(v9594)
  t940 = extract<23:16>(v9594)
  t941 = extract<15:8>(v9594)
  t942 = extract<63:56>(v9220)
  t943 = extract<55:48>(v9220)
  t944 = extract<47:40>(v9220)
  t945 = extract<39:32>(v9220)
  t946 = extract<31:24>(v9220)
  t947 = extract<23:16>(v9220)
  t948 = extract<15:8>(v9220)
  t949 = extract<63:56>(v10546)
  t950 = extract<55:48>(v10546)
  t951 = extract<47:40>(v10546)
  t952 = extract<39:32>(v10546)
  t953 = extract<31:24>(v10546)
  t954 = extract<23:16>(v10546)
  t955 = extract<15:8>(v10546)
  t956 = extract<63:56>(v10577)
  t957 = extract<55:48>(v10577)
  t958 = extract<47:40>(v10577)
  t959 = extract<39:32>(v10577)
  t960 = extract<31:24>(v10577)
  t961 = extract<23:16>(v10577)
  t962 = extract<15:8>(v10577)
  t963 = extract<63:56>(v10590)
  t964 = extract<55:48>(v10590)
  t965 = extract<47:40>(v10590)
  t966 = extract<39:32>(v10590)
  t967 = extract<31:24>(v10590)
  t968 = extract<23:16>(v10590)
  t969 = extract<15:8>(v10590)
  t970 = extract<63:56>(v10603)
  t971 = extract<55:48>(v10603)
  t972 = extract<47:40>(v10603)
  t973 = extract<39:32>(v10603)
  t974 = extract<31:24>(v10603)
  t975 = extract<23:16>(v10603)
  t976 = extract<15:8>(v10603)
  t977 = extract<63:56>(v10629)
  t978 = extract<55:48>(v10629)
  t979 = extract<47:40>(v10629)
  t980 = extract<39:32>(v10629)
  t981 = extract<31:24>(v10629)
  t982 = extract<23:16>(v10629)
  t983 = extract<15:8>(v10629)
  t984 = extract<63:56>(v11169)
  t985 = extract<55:48>(v11169)
  t986 = extract<47:40>(v11169)
  t987 = extract<39:32>(v11169)
  t988 = extract<31:24>(v11169)
  t989 = extract<23:16>(v11169)
  t990 = extract<15:8>(v11169)
  t991 = extract<63:56>(v11188)
  t992 = extract<55:48>(v11188)
  t993 = extract<47:40>(v11188)
  t994 = extract<39:32>(v11188)
  t995 = extract<31:24>(v11188)
  t996 = extract<23:16>(v11188)
  t997 = extract<15:8>(v11188)
  t998 = extract<63:56>(v11213)
  t999 = extract<55:48>(v11213)
  t1000 = extract<47:40>(v11213)
  t1001 = extract<39:32>(v11213)
  t1002 = extract<31:24>(v11213)
  t1003 = extract<23:16>(v11213)
  t1004 = extract<15:8>(v11213)
  t1005 = extract<63:56>(v11433)
  t1006 = extract<55:48>(v11433)
  t1007 = extract<47:40>(v11433)
  t1008 = extract<39:32>(v11433)
  t1009 = extract<31:24>(v11433)
  t1010 = extract<23:16>(v11433)
  t1011 = extract<15:8>(v11433)
  t1012 = extract<63:56>(v11513)
  t1013 = extract<55:48>(v11513)
  t1014 = extract<47:40>(v11513)
  t1015 = extract<39:32>(v11513)
  t1016 = extract<31:24>(v11513)
  t1017 = extract<23:16>(v11513)
  t1018 = extract<15:8>(v11513)
  t1019 = (extract<31:0>(v11692) & 0x1)
  t1020 = extract<63:56>(v11733)
  t1021 = extract<55:48>(v11733)
  t1022 = extract<47:40>(v11733)
  t1023 = extract<39:32>(v11733)
  t1024 = extract<31:24>(v11732)
  t1025 = extract<23:16>(v11732)
  t1026 = extract<15:8>(v11732)
  t1027 = extract<63:56>(v11886)
  t1028 = extract<55:48>(v11886)
  t1029 = extract<47:40>(v11886)
  t1030 = extract<39:32>(v11886)
  t1031 = extract<31:24>(v11886)
  t1032 = extract<23:16>(v11886)
  t1033 = extract<15:8>(v11886)
  t1034 = extract<63:56>(v12151)
  t1035 = extract<55:48>(v12151)
  t1036 = extract<47:40>(v12151)
  t1037 = extract<39:32>(v12151)
  t1038 = extract<31:24>(v12151)
  t1039 = extract<23:16>(v12151)
  t1040 = extract<15:8>(v12151)
  t1041 = extract<63:56>(v11973)
  t1042 = extract<55:48>(v11973)
  t1043 = extract<47:40>(v11973)
  t1044 = extract<39:32>(v11973)
  t1045 = extract<31:24>(v11973)
  t1046 = extract<23:16>(v11973)
  t1047 = extract<15:8>(v11973)
  t1048 = extract<63:56>(v12014)
  t1049 = extract<55:48>(v12014)
  t1050 = extract<47:40>(v12014)
  t1051 = extract<39:32>(v12014)
  t1052 = extract<31:24>(v12014)
  t1053 = extract<23:16>(v12014)
  t1054 = extract<15:8>(v12014)
  t1055 = extract<63:56>(v12036)
  t1056 = extract<55:48>(v12036)
  t1057 = extract<47:40>(v12036)
  t1058 = extract<39:32>(v12036)
  t1059 = extract<31:24>(v12036)
  t1060 = extract<23:16>(v12036)
  t1061 = extract<15:8>(v12036)
  t1062 = extract<63:56>(v12075)
  t1063 = extract<55:48>(v12075)
  t1064 = extract<47:40>(v12075)
  t1065 = extract<39:32>(v12075)
  t1066 = extract<31:24>(v12075)
  t1067 = extract<23:16>(v12075)
  t1068 = extract<15:8>(v12075)
  t1069 = (0x1 | (((v12149 == 0) ? 0x1 : 0x0) & 0x16))
  t1070 = zext<?>(v12358)
  t1071 = extract<63:56>(v12378)
  t1072 = extract<55:48>(v12378)
  t1073 = extract<47:40>(v12378)
  t1074 = extract<39:32>(v12378)
  t1075 = extract<31:24>(v12378)
  t1076 = extract<23:16>(v12378)
  t1077 = extract<15:8>(v12378)
  t1078 = extract<63:56>(v12403)
  t1079 = extract<55:48>(v12403)
  t1080 = extract<47:40>(v12403)
  t1081 = extract<39:32>(v12403)
  t1082 = extract<31:24>(v12403)
  t1083 = extract<23:16>(v12403)
  t1084 = extract<15:8>(v12403)
  t1085 = extract<63:56>(v12452)
  t1086 = extract<55:48>(v12452)
  t1087 = extract<47:40>(v12452)
  t1088 = extract<39:32>(v12452)
  t1089 = extract<31:24>(v12452)
  t1090 = extract<23:16>(v12452)
  t1091 = extract<15:8>(v12452)
  t1092 = extract<63:56>(v12553)
  t1093 = extract<55:48>(v12553)
  t1094 = extract<47:40>(v12553)
  t1095 = extract<39:32>(v12553)
  t1096 = extract<31:24>(v12553)
  t1097 = extract<23:16>(v12553)
  t1098 = extract<15:8>(v12553)
  t1099 = extract<63:56>(v12557)
  t1100 = extract<55:48>(v12557)
  t1101 = extract<47:40>(v12557)
  t1102 = extract<39:32>(v12557)
  t1103 = extract<31:24>(v12557)
  t1104 = extract<23:16>(v12557)
  t1105 = extract<15:8>(v12557)
  t1106 = extract<63:56>(v12577)
  t1107 = extract<55:48>(v12577)
  t1108 = extract<47:40>(v12577)
  t1109 = extract<39:32>(v12577)
  t1110 = extract<31:24>(v12577)
  t1111 = extract<23:16>(v12577)
  t1112 = extract<15:8>(v12577)
  t1113 = extract<63:56>(v12567)
  t1114 = extract<55:48>(v12567)
  t1115 = extract<47:40>(v12567)
  t1116 = extract<39:32>(v12567)
  t1117 = extract<31:24>(v12567)
  t1118 = extract<23:16>(v12567)
  t1119 = extract<15:8>(v12567)
  t1120 = extract<63:56>(v12573)
  t1121 = extract<55:48>(v12573)
  t1122 = extract<47:40>(v12573)
  t1123 = extract<39:32>(v12573)
  t1124 = extract<31:24>(v12573)
  t1125 = extract<23:16>(v12573)
  t1126 = extract<15:8>(v12573)
  t1127 = extract<63:56>(v12531)
  t1128 = extract<55:48>(v12531)
  t1129 = extract<47:40>(v12531)
  t1130 = extract<39:32>(v12531)
  t1131 = extract<31:24>(v12531)
  t1132 = extract<23:16>(v12531)
  t1133 = extract<15:8>(v12531)
  t1134 = extract<63:56>(v12587)
  t1135 = extract<55:48>(v12587)
  t1136 = extract<47:40>(v12587)
  t1137 = extract<39:32>(v12587)
  t1138 = extract<31:24>(v12587)
  t1139 = extract<23:16>(v12587)
  t1140 = extract<15:8>(v12587)
  t1141 = extract<63:56>(v12565)
  t1142 = extract<55:48>(v12565)
  t1143 = extract<47:40>(v12565)
  t1144 = extract<39:32>(v12565)
  t1145 = extract<31:24>(v12565)
  t1146 = extract<23:16>(v12565)
  t1147 = extract<15:8>(v12565)
  t1148 = extract<31:0>(v12545)
  t1149 = extract<31:0>(v12785)
  t1150 = (v12792 << 0x5)
  t1151 = (v12795 - extract<31:0>(v12785))
  t1152 = (v12803 - extract<31:0>(v12785))
  t1153 = (v12722 >> (zext<32>((extract<7:0>(v12812) ^ 0x57)) & 0x1f))
  t1154 = (extract<31:0>(v12785) * 0x14781104)
  t1155 = (v12849 ^ 0x4142be84)
  t1156 = (extract<31:0>(v12785) * 0x2f3e9400)
  t1157 = (v12862 ^ 0xe4feb404)
  t1158 = (v12867 & v12830)
  t1159 = (v12830 & v12854)
  t1160 = (extract<31:0>(v12785) * 0xffffffbe)
  t1161 = (v12722 >> (zext<32>((extract<7:0>(v12893) ^ 0xf4)) & 0x1f))
  t1162 = (extract<31:0>(v12785) * 0xaf7c6fc3)
  t1163 = (v12915 ^ 0x157fa9f3)
  t1164 = (extract<31:0>(v12785) * 0x124bd7cd)
  t1165 = (v12928 ^ 0x78204004)
  t1166 = (v12722 >> (zext<32>(extract<7:0>(v12933)) & 0x1f))
  t1167 = (v12920 & v12907)
  t1168 = (v12953 | v12885)
  t1169 = (extract<31:0>(v12785) * 0x136707fe)
  t1170 = (v12969 ^ 0x4da8ed2e)
  t1171 = (v12974 & v12945)
  t1172 = (v12875 | v12982)
  t1173 = (extract<31:0>(v12785) * 0xbf1f52f6)
  t1174 = (v12998 ^ 0x43951ce6)
  t1175 = (v13003 & v12722)
  t1176 = (extract<31:0>(v12785) * 0x6d)
  t1177 = (v13011 >> (zext<32>(~(extract<7:0>(v13019))) & 0x1f))
  t1178 = extract<31:24>(v13028)
  t1179 = extract<23:16>(v13028)
  t1180 = extract<15:8>(v13028)
  t1181 = (v12990 | v12961)
  t1182 = (extract<31:0>(v12785) * 0x7c)
  t1183 = (v13011 >> (zext<32>((extract<7:0>(v13051) ^ 0xd2)) & 0x1f))
  t1184 = (v13063 | v13043)
  t1185 = (v13071 ^ v12854)
  t1186 = (extract<31:0>(v12785) * 0x52a6c610)
  t1187 = (v13087 ^ 0xb4584c90)
  t1188 = extract<31:24>(v12545)
  t1189 = extract<23:16>(v12545)
  t1190 = extract<15:8>(v12545)
  t1191 = (v12722 & v13092)
  t1192 = (extract<31:0>(v12785) * 0xaa75403a)
  t1193 = (v13115 ^ 0x431f71ca)
  t1194 = (0x40000000 & v13120)
  t1195 = (extract<31:0>(v12785) * 0x89f94019)
  t1196 = (v13136 ^ 0xd01cd741)
  t1197 = (v13079 | v13141)
  t1198 = extract<63:56>(v13201)
  t1199 = extract<55:48>(v13201)
  t1200 = extract<47:40>(v13201)
  t1201 = extract<39:32>(v13201)
  t1202 = extract<31:24>(v13201)
  t1203 = extract<23:16>(v13201)
  t1204 = extract<15:8>(v13201)
  t1205 = extract<63:56>(v13252)
  t1206 = extract<55:48>(v13252)
  t1207 = extract<47:40>(v13252)
  t1208 = extract<39:32>(v13252)
  t1209 = extract<31:24>(v13252)
  t1210 = extract<23:16>(v13252)
  t1211 = extract<15:8>(v13252)
  t1212 = extract<7:0>(v13269)
  t1213 = (0x2 * extract<7:0>(v13269))
  t1214 = (0x3 * extract<7:0>(v13269))
  t1215 = (0x4 * extract<7:0>(v13269))
  t1216 = (0x5 * extract<7:0>(v13269))
  t1217 = (0x6 * extract<7:0>(v13269))
  t1218 = (0x7 * extract<7:0>(v13269))
  t1219 = (0x8 * extract<7:0>(v13269))
  t1220 = (0x9 * extract<7:0>(v13269))
  t1221 = (0xa * extract<7:0>(v13269))
  t1222 = (0xb * extract<7:0>(v13269))
  t1223 = (0xc * extract<7:0>(v13269))
  t1224 = (0xd * extract<7:0>(v13269))
  t1225 = (0xe * extract<7:0>(v13269))
  t1226 = (0xf * extract<7:0>(v13269))
  t1227 = (0x10 * extract<7:0>(v13269))
  t1228 = (0x11 * extract<7:0>(v13269))
  t1229 = (0x12 * extract<7:0>(v13269))
  t1230 = (0x13 * extract<7:0>(v13269))
  t1231 = (0x14 * extract<7:0>(v13269))
  t1232 = (0x15 * extract<7:0>(v13269))
  t1233 = (0x16 * extract<7:0>(v13269))
  t1234 = (0x17 * extract<7:0>(v13269))
  t1235 = (0x18 * extract<7:0>(v13269))
  t1236 = (0x19 * extract<7:0>(v13269))
  t1237 = (0x1a * extract<7:0>(v13269))
  t1238 = (0x1b * extract<7:0>(v13269))
  t1239 = (0x1c * extract<7:0>(v13269))
  t1240 = (0x1d * extract<7:0>(v13269))
  t1241 = (0x1e * extract<7:0>(v13269))
  t1242 = (0x1f * extract<7:0>(v13269))
  t1243 = (0x20 * extract<7:0>(v13269))
  t1244 = (0x21 * extract<7:0>(v13269))
  t1245 = (0x22 * extract<7:0>(v13269))
  t1246 = (0x23 * extract<7:0>(v13269))
  t1247 = (0x24 * extract<7:0>(v13269))
  t1248 = (0x25 * extract<7:0>(v13269))
  t1249 = (0x26 * extract<7:0>(v13269))
  t1250 = (0x27 * extract<7:0>(v13269))
  t1251 = (0x28 * extract<7:0>(v13269))
  t1252 = (0x29 * extract<7:0>(v13269))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1812a0592: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1804c7a5a: mov rbp, rsp
    rbp = v2783;

    // 0x1804c7a64: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1804c7a6f: mov r15, qword ptr [r12 + 8]
    r15 = v2059;

    // 0x1804c7a78: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1804c7a84: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1804c7a90: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1804c7a9c: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x1804c7aa8: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2744;

    // 0x1804c7ae8: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1804c7afb: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x1804c7b0a: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x1804c7b16: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1804c7b25: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2247;

    // 0x1804c7b40: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1804c7b4f: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1804c7b5e: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1804c7b6d: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1804c7cab: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2844;

    // 0x1804c7cc9: mov r8, qword ptr [rbp - 0x40]
    r8 = v2870;

    // 0x1804c7d41: mov rax, r14
    rax = v2913;

    // 0x1804c7d44: mov rbx, r14
    rbx = v2913;

    // 0x1804c7d4a: mov r10, rax
    r10 = v3567;

    // 0x1804c7d9e: mov r15, r11
    r15 = v3659;

    // 0x1804c7dd7: imul r8, rcx
    r8 = v3587;

    // 0x1804c7e02: mov r15, qword ptr [rbp - 0x40]
    r15 = v2870;

    // 0x1804c7e10: add rdi, r14
    rdi = v3783;

    // 0x1804c7e44: mov r14, r9
    r14 = v2902;

    // 0x1804c7e47: add rsi, r10
    rsi = v3840;

    // 0x1804c7e65: mov rdi, rax
    rdi = v3567;

    // 0x1804c7e78: imul r8, rcx
    r8 = v3896;

    // 0x1804c7e8c: mov rsi, qword ptr [rdi + rsi]
    rsi = v3854;

    // 0x1804c7ea4: mov rdi, rax
    rdi = v3567;

    // 0x1804c7eb7: imul r8, rcx
    r8 = v3960;

    // 0x1804c7ecb: mov rsi, qword ptr [rdi + rsi]
    rsi = v3854;

    // 0x1804c7ee3: mov rdi, rax
    rdi = v3567;

    // 0x1804c7ef6: imul r8, rcx
    r8 = v4024;

    // 0x1804c7f0a: mov rsi, qword ptr [rdi + rsi]
    rsi = v3854;

    // 0x1804c7f32: imul rdi, rcx
    rdi = v4086;

    // 0x1804c7f46: mov rax, qword ptr [rax + rsi]
    rax = v3854;

    // 0x1804c7f6e: mov r9, r11
    r9 = v3691;

    // 0x1804c7f71: imul rcx, r11
    rcx = v4148;

    // 0x1804c7f75: mov r11, qword ptr [rbp - 0x38]
    r11 = v2997;

    // 0x1804c7f79: mov rax, r11
    rax = v4162;

    // 0x1804c7f7c: sub rax, rbx
    rax = t1;

    // 0x1804c7f8c: add rsi, rax
    rsi = t2;

    // 0x1804c7f8f: sub rsi, rcx
    rsi = t3;

    // 0x1804c7f9c: add rdi, rsi
    rdi = t4;

    // 0x1804c7f9f: mov r8, qword ptr [rbp - 0x10]
    r8 = v3659;

    // 0x1804c7fa3: imul rdi, r8
    rdi = v4201;

    // 0x1804c7fa7: add rdi, rcx
    rdi = t5;

    // 0x1804c7faa: lea rcx, [rdi + rbp]
    rcx = t6;

    // 0x1804c7fae: add rcx, -0x60
    rcx = t7;

    // 0x1804c7fb2: neg rdi
    rdi = t8;

    // 0x1804c7fd8: mov r10, r13
    r10 = v2915;

    // 0x1804c7fec: imul rsi, r9
    rsi = v4301;

    // 0x1804c8001: add rcx, rax
    rcx = t9;

    // 0x1804c8004: sub rcx, rsi
    rcx = t10;

    // 0x1804c8011: add rdi, rcx
    rdi = t11;

    // 0x1804c8014: imul rdi, r8
    rdi = v4351;

    // 0x1804c8018: add rdi, rsi
    rdi = t12;

    // 0x1804c801b: lea rcx, [rdi + rbp]
    rcx = t13;

    // 0x1804c801f: add rcx, -0x60
    rcx = t14;

    // 0x1804c8023: neg rdi
    rdi = t15;

    // 0x1804c8048: mov r14, r13
    r14 = v4393;

    // 0x1804c804b: xor r14, r10
    r14 = v4412;

    // 0x1804c8052: mov rcx, r14
    rcx = v4423;

    // 0x1804c8059: mov rsi, r14
    rsi = v4423;

    // 0x1804c8081: mov r10, r13
    r10 = v4393;

    // 0x1804c8084: xor r10, rdi
    r10 = v4473;

    // 0x1804c808b: mov rcx, r10
    rcx = v4484;

    // 0x1804c8092: mov r14, r10
    r14 = v4484;

    // 0x1804c80bd: mov r15, r13
    r15 = v4393;

    // 0x1804c80c0: xor r15, r14
    r15 = v4540;

    // 0x1804c80c7: mov rcx, r15
    rcx = v4551;

    // 0x1804c80ce: mov r10, r15
    r10 = v4551;

    // 0x1804c80ec: mov r15, r13
    r15 = v4393;

    // 0x1804c80ef: xor r15, r14
    r15 = v4598;

    // 0x1804c80f6: mov rcx, r15
    rcx = v4609;

    // 0x1804c8104: mov r12, r15
    r12 = v4609;

    // 0x1804c8135: imul r8, r9
    r8 = v4454;

    // 0x1804c8139: sub rax, r8
    rax = t16;

    // 0x1804c8143: sub r10, r11
    r10 = t17;

    // 0x1804c814c: mov rsi, r13
    rsi = v4393;

    // 0x1804c8153: mov rdi, r13
    rdi = v4393;

    // 0x1804c8166: mov r11, r13
    r11 = v4393;

    // 0x1804c81d9: mov rsi, r11
    rsi = v4753;

    // 0x1804c8200: imul r10, rcx
    r10 = v4706;

    // 0x1804c8204: add r10, rax
    r10 = t18;

    // 0x1804c8207: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3659;

    // 0x1804c820b: imul r10, rsi
    r10 = v5004;

    // 0x1804c820f: add r10, r8
    r10 = t19;

    // 0x1804c821f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2915;

    // 0x1804c8240: mov r12, rdx
    r12 = v2883;

    // 0x1804c824a: imul rcx, rsi
    rcx = v5047;

    // 0x1804c8265: mov r9, rcx
    r9 = v5118;

    // 0x1804c8272: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3010;

    // 0x1804c8279: mov rsi, rbx
    rsi = v5130;

    // 0x1804c8283: mov rcx, rsi
    rcx = v5141;

    // 0x1804c828a: mov rax, rsi
    rax = v5141;

    // 0x1804c82a1: mov r8, rbx
    r8 = v5130;

    // 0x1804c82ab: mov rcx, r8
    rcx = v5188;

    // 0x1804c82b2: mov rsi, r8
    rsi = v5188;

    // 0x1804c82d4: mov r8, rbx
    r8 = v5130;

    // 0x1804c82de: mov rcx, r8
    rcx = v5250;

    // 0x1804c82e5: mov r14, r8
    r14 = v5250;

    // 0x1804c831d: mov r8, rbx
    r8 = v5130;

    // 0x1804c8327: mov rcx, r8
    rcx = v5327;

    // 0x1804c832e: mov r14, r8
    r14 = v5327;

    // 0x1804c834f: lea rdi, [r10 + rbp]
    rdi = t20;

    // 0x1804c8353: add rdi, -0x60
    rdi = t21;

    // 0x1804c835b: neg r10
    r10 = t22;

    // 0x1804c835e: mov r8, qword ptr [rbp - 0x28]
    r8 = v3852;

    // 0x1804c8371: mov r9, qword ptr [rbp - 0x20]
    r9 = v3485;

    // 0x1804c8379: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4256;

    // 0x1804c8380: sub r9, rdi
    r9 = v5435;

    // 0x1804c8387: add r9, rdi
    r9 = v5443;

    // 0x1804c83a1: mov r8, rbx
    r8 = v5130;

    // 0x1804c83ab: mov rcx, r8
    rcx = v5503;

    // 0x1804c83b2: mov r14, r8
    r14 = v5503;

    // 0x1804c83e8: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2971;

    // 0x1804c83ec: mov rdi, rbx
    rdi = v5582;

    // 0x1804c83ef: xor rdi, rsi
    rdi = t23;

    // 0x1804c83f2: imul rdi, rsi
    rdi = t24;

    // 0x1804c83f6: mov rcx, rdi
    rcx = v5593;

    // 0x1804c83f9: shr rcx, 0x3c
    rcx = t25;

    // 0x1804c83fd: mov rdx, rdi
    rdx = v5593;

    // 0x1804c8400: shr rdx, 0x20
    rdx = t26;

    // 0x1804c8404: shr rdx, cl
    rdx = t27;

    // 0x1804c8411: mov r14, rbx
    r14 = v5582;

    // 0x1804c8414: xor r14, r8
    r14 = t28;

    // 0x1804c8417: imul r14, r8
    r14 = t29;

    // 0x1804c841b: mov rcx, r14
    rcx = v5633;

    // 0x1804c841e: shr rcx, 0x3c
    rcx = t30;

    // 0x1804c8422: mov r15, r14
    r15 = v5633;

    // 0x1804c8425: shr r15, 0x20
    r15 = t31;

    // 0x1804c8429: shr r15, cl
    r15 = t32;

    // 0x1804c842c: xor rdx, rdi
    rdx = t33;

    // 0x1804c842f: imul rdx, rsi
    rdx = t34;

    // 0x1804c8433: xor r15, r14
    r15 = t35;

    // 0x1804c8436: imul r15, r8
    r15 = t36;

    // 0x1804c843a: xor r15, rdx
    r15 = t37;

    // 0x1804c8447: xor rcx, r15
    rcx = t38;

    // 0x1804c844a: mov r9, rcx
    r9 = v5693;

    // 0x1804c845e: mov rdi, rbx
    rdi = v5582;

    // 0x1804c8461: xor rdi, rsi
    rdi = t39;

    // 0x1804c8464: imul rdi, rsi
    rdi = t40;

    // 0x1804c8468: mov rcx, rdi
    rcx = v5724;

    // 0x1804c846b: shr rcx, 0x3c
    rcx = t41;

    // 0x1804c846f: mov r8, rdi
    r8 = v5724;

    // 0x1804c8472: shr r8, 0x20
    r8 = t42;

    // 0x1804c8476: shr r8, cl
    r8 = t43;

    // 0x1804c8479: xor r8, rdi
    r8 = t44;

    // 0x1804c847c: imul r8, rsi
    r8 = t45;

    // 0x1804c8480: xor r8, rdx
    r8 = t46;

    // 0x1804c848d: xor rcx, r8
    rcx = t47;

    // 0x1804c8490: mov r8, rcx
    r8 = v5773;

    // 0x1804c84a4: mov rdi, rbx
    rdi = v5582;

    // 0x1804c84a7: xor rdi, rsi
    rdi = t48;

    // 0x1804c84aa: imul rdi, rsi
    rdi = t49;

    // 0x1804c84ae: mov rcx, rdi
    rcx = v5804;

    // 0x1804c84b1: shr rcx, 0x3c
    rcx = t50;

    // 0x1804c84b5: mov r14, rdi
    r14 = v5804;

    // 0x1804c84b8: shr r14, 0x20
    r14 = t51;

    // 0x1804c84bc: shr r14, cl
    r14 = t52;

    // 0x1804c84bf: xor r14, rdi
    r14 = t53;

    // 0x1804c84c2: imul r14, rsi
    r14 = t54;

    // 0x1804c84c6: xor r14, rdx
    r14 = t55;

    // 0x1804c84d3: xor rcx, r14
    rcx = t56;

    // 0x1804c84d6: mov r11, rcx
    r11 = v5853;

    // 0x1804c84e3: mov r15, qword ptr [rbp - 0x30]
    r15 = v4156;

    // 0x1804c84fb: sub rdi, rax
    rdi = v5895;

    // 0x1804c84fe: imul rdi, rcx
    rdi = v5897;

    // 0x1804c8502: mov rcx, r8
    rcx = v5780;

    // 0x1804c8505: or rcx, r9
    rcx = t57;

    // 0x1804c850a: or rcx, r11
    rcx = t58;

    // 0x1804c850d: sete sil
    rsi = t59;

    // 0x1804c8511: mov r8, rsi
    r8 = v5932;

    // 0x1804c851e: mov r14, rbx
    r14 = v5582;

    // 0x1804c8521: xor r14, rsi
    r14 = t60;

    // 0x1804c8524: imul r14, rsi
    r14 = t61;

    // 0x1804c8528: mov rcx, r14
    rcx = v5947;

    // 0x1804c852b: shr rcx, 0x3c
    rcx = t62;

    // 0x1804c852f: mov r11, r14
    r11 = v5947;

    // 0x1804c8532: shr r11, 0x20
    r11 = t63;

    // 0x1804c8536: shr r11, cl
    r11 = t64;

    // 0x1804c8539: and r8d, r15d
    r8 = t65;

    // 0x1804c8540: xor r11, r14
    r11 = t66;

    // 0x1804c8543: imul r11, rsi
    r11 = t67;

    // 0x1804c8547: xor r11, rdx
    r11 = t68;

    // 0x1804c8551: add rdi, rax
    rdi = v5905;

    // 0x1804c8554: mov rax, r11
    rax = v6006;

    // 0x1804c8557: sub rax, rdi
    rax = t69;

    // 0x1804c8564: add r12, rax
    r12 = t70;

    // 0x1804c8567: imul r12, r8
    r12 = t71;

    // 0x1804c856b: add r12, rdi
    r12 = t72;

    // 0x1804c8578: mov rax, rbx
    rax = v5582;

    // 0x1804c857b: xor rax, r13
    rax = t73;

    // 0x1804c857e: imul rax, r13
    rax = t74;

    // 0x1804c8582: mov rcx, rax
    rcx = v6075;

    // 0x1804c8585: shr rcx, 0x3c
    rcx = t75;

    // 0x1804c8589: mov rdx, rax
    rdx = v6075;

    // 0x1804c858c: shr rdx, 0x20
    rdx = t76;

    // 0x1804c8590: shr rdx, cl
    rdx = t77;

    // 0x1804c8593: xor rdx, rax
    rdx = t78;

    // 0x1804c85a0: mov r14, rbx
    r14 = v5582;

    // 0x1804c85a3: xor r14, rdi
    r14 = t79;

    // 0x1804c85a6: imul r14, rdi
    r14 = t80;

    // 0x1804c85aa: mov rcx, r14
    rcx = v6122;

    // 0x1804c85ad: shr rcx, 0x3c
    rcx = t81;

    // 0x1804c85b1: mov rsi, r14
    rsi = v6122;

    // 0x1804c85b4: shr rsi, 0x20
    rsi = t82;

    // 0x1804c85b8: shr rsi, cl
    rsi = t83;

    // 0x1804c85bb: imul rdx, r13
    rdx = t84;

    // 0x1804c85bf: xor rsi, r14
    rsi = t85;

    // 0x1804c85c2: imul rsi, rdi
    rsi = t86;

    // 0x1804c85c6: xor rdx, rsi
    rdx = t87;

    // 0x1804c85d3: mov rdi, rbx
    rdi = v5582;

    // 0x1804c85d6: xor rdi, rax
    rdi = t88;

    // 0x1804c85d9: imul rdi, rax
    rdi = t89;

    // 0x1804c85dd: mov rcx, rdi
    rcx = v6184;

    // 0x1804c85e0: shr rcx, 0x3c
    rcx = t90;

    // 0x1804c85e4: mov r13, rdi
    r13 = v6184;

    // 0x1804c85e7: shr r13, 0x20
    r13 = t91;

    // 0x1804c85eb: shr r13, cl
    r13 = t92;

    // 0x1804c85f8: xor r14, rdx
    r14 = t93;

    // 0x1804c85fb: xor r13, rdi
    r13 = t94;

    // 0x1804c85fe: imul r13, rax
    r13 = t95;

    // 0x1804c860c: sub r9, r12
    r9 = t96;

    // 0x1804c860f: xor r13, rsi
    r13 = t97;

    // 0x1804c861e: xor rdx, r13
    rdx = t98;

    // 0x1804c8621: sete al
    rax = t99;

    // 0x1804c8631: xor rbx, rdi
    rbx = t100;

    // 0x1804c8634: imul rbx, rdi
    rbx = t101;

    // 0x1804c8638: mov rcx, rbx
    rcx = v6284;

    // 0x1804c863b: shr rcx, 0x3c
    rcx = t102;

    // 0x1804c863f: mov r13, rbx
    r13 = v6284;

    // 0x1804c8642: shr r13, 0x20
    r13 = t103;

    // 0x1804c8646: shr r13, cl
    r13 = t104;

    // 0x1804c8649: xor r13, rbx
    r13 = t105;

    // 0x1804c864c: imul r13, rdi
    r13 = t106;

    // 0x1804c8650: xor r13, rsi
    r13 = t107;

    // 0x1804c865d: xor rax, r13
    rax = t108;

    // 0x1804c8660: or rax, r14
    rax = t109;

    // 0x1804c866a: or rdx, rax
    rdx = t110;

    // 0x1804c8672: setne al
    rax = t111;

    // 0x1804c8675: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3659;

    // 0x1804c8679: and eax, ecx
    rax = t112;

    // 0x1804c867b: mov rdx, rax
    rdx = v6372;

    // 0x1804c8685: mov rax, qword ptr [rbp - 0x98]
    rax = v4987;

    // 0x1804c8695: or rax, rdx
    rax = t113;

    // 0x1804c869c: imul r9, rax
    r9 = t114;

    // 0x1804c86aa: mov r14, qword ptr [rbp - 0xa0]
    r14 = v2857;

    // 0x1804c86b1: mov rdi, r14
    rdi = v6438;

    // 0x1804c86b4: xor rdi, rsi
    rdi = t115;

    // 0x1804c86b7: imul rdi, rsi
    rdi = t116;

    // 0x1804c86bb: mov rcx, rdi
    rcx = v6449;

    // 0x1804c86be: shr rcx, 0x3c
    rcx = t117;

    // 0x1804c86c2: mov rax, rdi
    rax = v6449;

    // 0x1804c86c5: shr rax, 0x20
    rax = t118;

    // 0x1804c86c9: shr rax, cl
    rax = t119;

    // 0x1804c86d6: sub r8, r12
    r8 = t120;

    // 0x1804c86d9: sub r8, r9
    r8 = t121;

    // 0x1804c86dc: xor rax, rdi
    rax = t122;

    // 0x1804c86df: imul rax, rsi
    rax = t123;

    // 0x1804c86ed: mov r11, r14
    r11 = v6438;

    // 0x1804c86f0: xor r11, rdi
    r11 = t124;

    // 0x1804c86f3: imul r11, rdi
    r11 = t125;

    // 0x1804c86f7: mov rcx, r11
    rcx = v6518;

    // 0x1804c86fa: shr rcx, 0x3c
    rcx = t126;

    // 0x1804c86fe: mov rsi, r11
    rsi = v6518;

    // 0x1804c8701: shr rsi, 0x20
    rsi = t127;

    // 0x1804c8705: shr rsi, cl
    rsi = t128;

    // 0x1804c8708: xor rsi, r11
    rsi = t129;

    // 0x1804c870b: imul rsi, rdi
    rsi = t130;

    // 0x1804c870f: xor rsi, rax
    rsi = t131;

    // 0x1804c871c: mov r11, r14
    r11 = v6438;

    // 0x1804c871f: xor r11, rdi
    r11 = t132;

    // 0x1804c8722: imul r11, rdi
    r11 = t133;

    // 0x1804c8726: mov rcx, r11
    rcx = v6576;

    // 0x1804c8729: shr rcx, 0x3c
    rcx = t134;

    // 0x1804c872d: mov r13, r11
    r13 = v6576;

    // 0x1804c8730: shr r13, 0x20
    r13 = t135;

    // 0x1804c8734: shr r13, cl
    r13 = t136;

    // 0x1804c8741: xor rcx, rsi
    rcx = t137;

    // 0x1804c8744: xor r13, r11
    r13 = t138;

    // 0x1804c8747: imul r13, rdi
    r13 = t139;

    // 0x1804c874b: xor r13, rax
    r13 = t140;

    // 0x1804c8758: xor rsi, r13
    rsi = t141;

    // 0x1804c875b: or rsi, rcx
    rsi = t142;

    // 0x1804c8768: mov r11, r14
    r11 = v6438;

    // 0x1804c876b: xor r11, rdi
    r11 = t143;

    // 0x1804c876e: imul r11, rdi
    r11 = t144;

    // 0x1804c8772: mov rcx, r11
    rcx = v6659;

    // 0x1804c8775: shr rcx, 0x3c
    rcx = t145;

    // 0x1804c8779: mov r13, r11
    r13 = v6659;

    // 0x1804c877c: shr r13, 0x20
    r13 = t146;

    // 0x1804c8780: shr r13, cl
    r13 = t147;

    // 0x1804c8783: xor r13, r11
    r13 = t148;

    // 0x1804c8786: imul r13, rdi
    r13 = t149;

    // 0x1804c878a: xor r13, rax
    r13 = t150;

    // 0x1804c8797: xor rcx, r13
    rcx = t151;

    // 0x1804c879a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3852;

    // 0x1804c87a0: mov r15, qword ptr [rbp - 0x58]
    r15 = v2883;

    // 0x1804c87b5: or rcx, rsi
    rcx = t152;

    // 0x1804c87b8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5385;

    // 0x1804c87c4: sete dil
    rdi = t153;

    // 0x1804c87c8: mov r10, rdi
    r10 = v6774;

    // 0x1804c87d5: mov rdi, r14
    rdi = v6438;

    // 0x1804c87d8: xor rdi, rsi
    rdi = t154;

    // 0x1804c87db: imul rdi, rsi
    rdi = t155;

    // 0x1804c87df: mov rcx, rdi
    rcx = v6789;

    // 0x1804c87e2: shr rcx, 0x3c
    rcx = t156;

    // 0x1804c87e6: mov r11, rdi
    r11 = v6789;

    // 0x1804c87e9: shr r11, 0x20
    r11 = t157;

    // 0x1804c87ed: shr r11, cl
    r11 = t158;

    // 0x1804c87f0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5089;

    // 0x1804c87f4: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5418;

    // 0x1804c87fb: mov r13, qword ptr [rbp - 0x20]
    r13 = v5457;

    // 0x1804c8806: xor r11, rdi
    r11 = t159;

    // 0x1804c8809: imul r11, rsi
    r11 = t160;

    // 0x1804c880d: xor r11, rax
    r11 = t161;

    // 0x1804c8810: mov rax, r11
    rax = v6853;

    // 0x1804c8813: sub rax, r12
    rax = t162;

    // 0x1804c8816: sub rax, r9
    rax = t163;

    // 0x1804c8819: sub rax, r8
    rax = v6870;

    // 0x1804c8826: add rcx, rax
    rcx = t164;

    // 0x1804c8829: add r12, qword ptr [rbp - 0xc0]
    r12 = t165;

    // 0x1804c8830: add r12, r9
    r12 = t166;

    // 0x1804c8833: add r12, r8
    r12 = v6904;

    // 0x1804c883a: add r12, rcx
    r12 = v6912;

    // 0x1804c883d: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5853;

    // 0x1804c8844: or rcx, qword ptr [rbp - 0xd8]
    rcx = t167;

    // 0x1804c884b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2818;

    // 0x1804c884f: mov rdi, qword ptr [rbp - 0x118]
    rdi = v4054;

    // 0x1804c8856: sub rdx, rdi
    rdx = t168;

    // 0x1804c8865: or rcx, qword ptr [rbp - 0xe0]
    rcx = t169;

    // 0x1804c886c: setne cl
    rcx = t170;

    // 0x1804c886f: or cl, sil
    rcx = t170;

    // 0x1804c8872: and cl, al
    rcx = t171;

    // 0x1804c8874: movzx eax, cl
    rax = t172;

    // 0x1804c8877: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6414;

    // 0x1804c887b: or rax, rsi
    rax = t173;

    // 0x1804c8882: imul rdx, rax
    rdx = t174;

    // 0x1804c8886: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2831;

    // 0x1804c888d: mov r8, rcx
    r8 = v7017;

    // 0x1804c8890: sub r8, rdi
    r8 = t175;

    // 0x1804c8893: lea rax, [rdx + rdi]
    rax = t176;

    // 0x1804c8897: sub r8, rdx
    r8 = t177;

    // 0x1804c889a: mov rdx, r10
    rdx = v6835;

    // 0x1804c889d: mov r9, r10
    r9 = v6835;

    // 0x1804c88a4: mov r10, qword ptr [rbp - 0x70]
    r10 = v6728;

    // 0x1804c88a8: or rdx, r10
    rdx = v7054;

    // 0x1804c88b3: add r8, rax
    r8 = v7029;

    // 0x1804c88b6: mov rax, qword ptr [rbp - 0xb0]
    rax = v2958;

    // 0x1804c88bd: sub rax, rcx
    rax = t178;

    // 0x1804c88c0: imul rax, rsi
    rax = t179;

    // 0x1804c88c4: add rcx, rax
    rcx = t180;

    // 0x1804c88d1: sub rdi, rcx
    rdi = t181;

    // 0x1804c88d8: add rcx, rdi
    rcx = v7100;

    // 0x1804c88db: add rdi, rax
    rdi = v7096;

    // 0x1804c88de: neg rdi
    rdi = t182;

    // 0x1804c88e5: add rdi, rcx
    rdi = v7122;

    // 0x1804c88f1: mov r9, qword ptr [rbp - 0x18]
    r9 = v6761;

    // 0x1804c88f5: mov rdx, r9
    rdx = v7175;

    // 0x1804c88fb: sub rdx, r14
    rdx = t183;

    // 0x1804c88fe: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v6372;

    // 0x1804c8905: imul rdx, rbx
    rdx = t184;

    // 0x1804c8909: mov rax, qword ptr [rbp - 0x38]
    rax = v2997;

    // 0x1804c890d: shr rax, cl
    rax = t185;

    // 0x1804c8910: lea rsi, [rdx + r14]
    rsi = t186;

    // 0x1804c8914: sub rax, rsi
    rax = t187;

    // 0x1804c8917: imul rax, qword ptr [rbp - 0x78]
    rax = v7211;

    // 0x1804c8929: sub r13, rsi
    r13 = t188;

    // 0x1804c892c: sub r13, rax
    r13 = t189;

    // 0x1804c8939: add rcx, r13
    rcx = t190;

    // 0x1804c893c: add rsi, rax
    rsi = t191;

    // 0x1804c893f: add rax, rdx
    rax = t192;

    // 0x1804c8946: mov r15, r10
    r15 = v7054;

    // 0x1804c8949: add rsi, rcx
    rsi = v7258;

    // 0x1804c894c: add rax, rcx
    rax = v7266;

    // 0x1804c894f: neg rax
    rax = t193;

    // 0x1804c8952: mov r10, qword ptr [rbp - 0x48]
    r10 = v6835;

    // 0x1804c895a: add rax, rsi
    rax = v7280;

    // 0x1804c8993: lea rcx, [rcx + r12 + 0x3e62a]
    rcx = t194;

    // 0x1804c899f: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1804c89cf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2941;

    // 0x1804c89d6: sub rax, rcx
    rax = t195;

    // 0x1804c89d9: add rax, rdx
    rax = v7488;

    // 0x1804c89dc: imul rax, rbx
    rax = t196;

    // 0x1804c89e0: mov r14, qword ptr [rbp - 0x58]
    r14 = v2883;

    // 0x1804c89f3: and edx, dword ptr [rbp - 0x38]
    rdx = t197;

    // 0x1804c89f6: lea rsi, [rax + rcx]
    rsi = t198;

    // 0x1804c89fa: sub rdx, rsi
    rdx = t199;

    // 0x1804c89fd: imul rdx, qword ptr [rbp - 0x78]
    rdx = v7537;

    // 0x1804c8a0f: sub rdi, rsi
    rdi = t200;

    // 0x1804c8a12: sub rdi, rdx
    rdi = t201;

    // 0x1804c8a1f: add r8, rdi
    r8 = t202;

    // 0x1804c8a22: add rsi, rdx
    rsi = t203;

    // 0x1804c8a25: add rdx, rax
    rdx = t204;

    // 0x1804c8a28: mov rcx, r15
    rcx = v7278;

    // 0x1804c8a2f: add rsi, r8
    rsi = v7584;

    // 0x1804c8a32: add rdx, r8
    rdx = v7592;

    // 0x1804c8a35: neg rdx
    rdx = t205;

    // 0x1804c8a3c: add rdx, rsi
    rdx = v7606;

    // 0x1804c8a47: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2958;

    // 0x1804c8a4e: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3062;

    // 0x1804c8a55: sub rdx, rsi
    rdx = t206;

    // 0x1804c8a58: mov r13, qword ptr [rbp - 0xf8]
    r13 = v5877;

    // 0x1804c8a5f: or r13, qword ptr [rbp - 0x30]
    r13 = t207;

    // 0x1804c8a63: mov rax, qword ptr [rbp - 0x10]
    rax = v6414;

    // 0x1804c8a67: or rax, r13
    rax = t208;

    // 0x1804c8a6a: imul rax, rdx
    rax = t209;

    // 0x1804c8a6e: add rax, rsi
    rax = t210;

    // 0x1804c8a7b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2870;

    // 0x1804c8a83: sub rdx, rax
    rdx = t211;

    // 0x1804c8a90: add rsi, rdx
    rsi = t212;

    // 0x1804c8a93: mov rdx, rdi
    rdx = v7697;

    // 0x1804c8a96: mov r9, rdi
    r9 = v7697;

    // 0x1804c8a99: sub rdx, rax
    rdx = t213;

    // 0x1804c8a9c: add rdx, qword ptr [rbp - 0x120]
    rdx = t214;

    // 0x1804c8aa7: sub rdx, rsi
    rdx = v7733;

    // 0x1804c8ab4: add rdi, rdx
    rdi = t215;

    // 0x1804c8ab7: add rsi, rax
    rsi = v7687;

    // 0x1804c8abe: add rsi, rdi
    rsi = v7763;

    // 0x1804c8ac9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2971;

    // 0x1804c8acd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4393;

    // 0x1804c8ad4: sub rsi, rdx
    rsi = v7794;

    // 0x1804c8ad7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6995;

    // 0x1804c8adb: imul rsi, rbx
    rsi = t216;

    // 0x1804c8adf: mov rdi, qword ptr [rbp - 0x150]
    rdi = v2984;

    // 0x1804c8ae6: mov rax, rdi
    rax = v7812;

    // 0x1804c8ae9: sub rax, rdx
    rax = v7814;

    // 0x1804c8aec: add rdx, rsi
    rdx = v7808;

    // 0x1804c8aef: sub rax, rsi
    rax = t217;

    // 0x1804c8af2: mov r15, qword ptr [rbp - 0x50]
    r15 = v7056;

    // 0x1804c8afa: add rax, rdx
    rax = v7824;

    // 0x1804c8b31: sub rax, rdx
    rax = v7887;

    // 0x1804c8b41: add rdx, r9
    rdx = v7723;

    // 0x1804c8b48: add rsi, rdx
    rsi = v7912;

    // 0x1804c8b6d: mov r8, qword ptr [rbp - 0x158]
    r8 = v3023;

    // 0x1804c8b74: xor rax, r8
    rax = t218;

    // 0x1804c8b77: sub rdi, rax
    rdi = t219;

    // 0x1804c8b84: sete dl
    rdx = t220;

    // 0x1804c8b87: mov ecx, dword ptr [rbp - 0x64]
    rcx = t221;

    // 0x1804c8b8a: and ecx, edx
    rcx = t222;

    // 0x1804c8b8f: or ecx, edx
    rcx = t222;

    // 0x1804c8b91: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4987;

    // 0x1804c8ba1: and edx, ecx
    rdx = t223;

    // 0x1804c8ba3: or rdx, r15
    rdx = v8030;

    // 0x1804c8ba6: imul rdx, rdi
    rdx = t224;

    // 0x1804c8baa: add rdx, rax
    rdx = t225;

    // 0x1804c8bb5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2997;

    // 0x1804c8bb9: mov rax, qword ptr [rbp - 0x138]
    rax = v3926;

    // 0x1804c8bc0: sub rsi, rax
    rsi = t226;

    // 0x1804c8bc3: imul rsi, rbx
    rsi = t227;

    // 0x1804c8bc7: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2941;

    // 0x1804c8bce: sub rdx, rax
    rdx = t228;

    // 0x1804c8bd1: add rax, rsi
    rax = t229;

    // 0x1804c8bd4: sub rdx, rsi
    rdx = t230;

    // 0x1804c8bdb: add rdx, rax
    rdx = v8093;

    // 0x1804c8be6: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3010;

    // 0x1804c8bed: mov r14, qword ptr [rbp - 0x90]
    r14 = v4256;

    // 0x1804c8bf4: sub rdx, r14
    rdx = v8132;

    // 0x1804c8bf7: mov rax, r8
    rax = v7962;

    // 0x1804c8bfa: mov rcx, qword ptr [rbp - 0x128]
    rcx = v4116;

    // 0x1804c8c01: sub rax, rcx
    rax = t231;

    // 0x1804c8c04: imul rax, rbx
    rax = t232;

    // 0x1804c8c08: mov rsi, rax
    rsi = v8156;

    // 0x1804c8c0b: mov r8, rbx
    r8 = v7806;

    // 0x1804c8c0e: or r8, r15
    r8 = v8162;

    // 0x1804c8c11: mov rax, rdx
    rax = v8136;

    // 0x1804c8c14: imul rax, r8
    rax = t233;

    // 0x1804c8c18: add rax, r14
    rax = v8173;

    // 0x1804c8c23: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2857;

    // 0x1804c8c2a: sub rdx, rcx
    rdx = t234;

    // 0x1804c8c2d: sub rdx, rsi
    rdx = t235;

    // 0x1804c8c34: add rdx, rsi
    rdx = v8160;

    // 0x1804c8c37: add rdx, rcx
    rdx = t236;

    // 0x1804c8c50: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3049;

    // 0x1804c8c57: imul edx, edi, 0x1c2e3f9b
    rdx = t237;

    // 0x1804c8c5d: mov rsi, qword ptr [rbp - 0x168]
    rsi = v3036;

    // 0x1804c8c64: sub rdx, rsi
    rdx = v8254;

    // 0x1804c8c67: imul rdx, r13
    rdx = t238;

    // 0x1804c8c6b: add rsi, rdx
    rsi = v8268;

    // 0x1804c8c6e: mov rcx, r14
    rcx = v8134;

    // 0x1804c8c71: sub rcx, rsi
    rcx = t239;

    // 0x1804c8c74: mov r9, qword ptr [rbp - 0x10]
    r9 = v6414;

    // 0x1804c8c78: imul rcx, r9
    rcx = t240;

    // 0x1804c8c7c: sub rax, rsi
    rax = t241;

    // 0x1804c8c7f: mov rbx, rsi
    rbx = v8272;

    // 0x1804c8c82: sub rax, rcx
    rax = t242;

    // 0x1804c8c8f: add rsi, rax
    rsi = t243;

    // 0x1804c8c92: mov rax, rcx
    rax = v8292;

    // 0x1804c8c95: add rbx, rcx
    rbx = t244;

    // 0x1804c8c98: add rax, rdx
    rax = t245;

    // 0x1804c8c9b: mov r14, qword ptr [rbp - 0x70]
    r14 = v6728;

    // 0x1804c8ca3: add rbx, rsi
    rbx = v8326;

    // 0x1804c8ca6: add rax, rsi
    rax = v8334;

    // 0x1804c8ca9: neg rax
    rax = t246;

    // 0x1804c8cb0: add rax, rbx
    rax = v8348;

    // 0x1804c8cbb: mov rax, rdi
    rax = v8251;

    // 0x1804c8cbe: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3990;

    // 0x1804c8cc5: sub rax, rcx
    rax = t247;

    // 0x1804c8cc8: imul rax, r8
    rax = t248;

    // 0x1804c8ccc: add rax, rcx
    rax = t249;

    // 0x1804c8cd7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2805;

    // 0x1804c8cde: mov rax, rsi
    rax = v8430;

    // 0x1804c8ce1: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6761;

    // 0x1804c8ce5: sub rax, rcx
    rax = v8432;

    // 0x1804c8cf9: add rdx, rcx
    rdx = v8434;

    // 0x1804c8d06: sub rax, rdx
    rax = v8466;

    // 0x1804c8d0d: add rax, rdx
    rax = v8458;

    // 0x1804c8d26: add r11, rsi
    r11 = t250;

    // 0x1804c8d29: mov r8, rsi
    r8 = v8430;

    // 0x1804c8d2c: sub r11, rax
    r11 = t251;

    // 0x1804c8d39: add rdx, r11
    rdx = t252;

    // 0x1804c8d4d: add rsi, rdx
    rsi = v8538;

    // 0x1804c8d62: add rax, qword ptr [rbp - 0x100]
    rax = t253;

    // 0x1804c8d69: imul rax, qword ptr [rbp - 0x30]
    rax = t254;

    // 0x1804c8d6e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2844;

    // 0x1804c8d75: mov rsi, r8
    rsi = v8516;

    // 0x1804c8d88: add rdx, rax
    rdx = t255;

    // 0x1804c8d9d: imul rax, r13
    rax = t256;

    // 0x1804c8db2: imul rcx, r13
    rcx = t257;

    // 0x1804c8dc0: add rdx, rcx
    rdx = t258;

    // 0x1804c8dc3: imul rdx, r9
    rdx = t259;

    // 0x1804c8dc7: sub rcx, rdx
    rcx = t260;

    // 0x1804c8dd4: add rsi, rcx
    rsi = t261;

    // 0x1804c8ddb: sub rcx, rsi
    rcx = v8658;

    // 0x1804c8de8: add rcx, r8
    rcx = t262;

    // 0x1804c8def: add rax, rdi
    rax = t263;

    // 0x1804c8df2: add rax, rdx
    rax = t264;

    // 0x1804c8df5: add rax, rsi
    rax = v8710;

    // 0x1804c8df8: add rax, rcx
    rax = v8718;

    // 0x1804c8e05: add rcx, rax
    rcx = t265;

    // 0x1804c8e08: add rcx, qword ptr [rbp - 0x20]
    rcx = t266;

    // 0x1804c8e13: pop rbp
    rbp = v2057;

    // 0x180408922: mov rsp, r12
    rsp = v7406;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7078;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7150;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7310;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7634;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7775;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7846;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8048;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8113;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8177;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8226;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8376;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8411;

    // 0x180011a82: mov r14, rcx
    r14 = v8792;

    // 0x180011a85: mov rbx, qword ptr [rsp + 0xb0]
    rbx = v6822;

    // 0x180011ab5: mov r10, r9
    r10 = v8806;

    // 0x180011ab8: imul r10, rsi
    r10 = t267;

    // 0x180011abc: mov r12, r10
    r12 = v8974;

    // 0x180011abf: shr r12, 0x20
    r12 = t268;

    // 0x180011ac3: mov rcx, r10
    rcx = v8974;

    // 0x180011ac6: shr rcx, 0x3c
    rcx = t269;

    // 0x180011aca: shr r12, cl
    r12 = t270;

    // 0x180011ad7: xor r12, r10
    r12 = t271;

    // 0x180011ada: imul r12, rsi
    r12 = t272;

    // 0x180011ae3: xor r12, r9
    r12 = t273;

    // 0x180011ae6: shl r14, 0x1b
    r14 = t274;

    // 0x180011aea: or r14, rdx
    r14 = t275;

    // 0x180011af5: mov rcx, rbp
    rcx = v9050;

    // 0x180011af8: sub rcx, r13
    rcx = v9052;

    // 0x180011c81: imul rdi, r12
    rdi = t276;

    // 0x180011c85: xor rdi, r11
    rdi = t277;

    // 0x180011c88: mov rsi, r8
    rsi = v8784;

    // 0x180011c98: lea rdx, [rsi + r13*2]
    rdx = v9117;

    // 0x180011c9c: imul r12d, r15d
    r12 = t278;

    // 0x180011ca0: xor eax, r12d
    rax = t279;

    // 0x180011ca3: mov ecx, eax
    rcx = t279;

    // 0x180011ca8: mov rcx, rdx
    rcx = v9128;

    // 0x180011cab: mov rdx, r14
    rdx = v9041;

    // 0x180011cae: mov r8, rbx
    r8 = v9145;

    // 0x180291f30: mov rax, rcx
    rax = v9152;

    // 0x180011cb6: mov rax, qword ptr [rsp + 0x28]
    rax = v9062;

    // 0x180011cc1: mov rsi, qword ptr [rsp + 0x30]
    rsi = v8784;

    // 0x180011d5b: mov rax, rsi
    rax = v9204;

    // 0x180011d62: pop rbx
    rbx = v8812;

    // 0x180011d63: pop rbp
    rbp = v8834;

    // 0x180011d64: pop rdi
    rdi = v8778;

    // 0x180011d65: pop rsi
    rsi = v8820;

    // 0x180011d66: pop r12
    r12 = v8814;

    // 0x180011d68: pop r13
    r13 = v8824;

    // 0x180011d6a: pop r14
    r14 = v8804;

    // 0x180011d6c: pop r15
    r15 = v8800;

    // 0x180390143: pop rax
    rax = v9207;

    // 0x18039025e: pop rbx
    rbx = v9217;

    // 0x18039025f: pop rax
    rax = v9306;

    // 0x1803901b4: pop rax
    rax = v9433;

    // 0x1816d8e77: mov rax, qword ptr [r12]
    rax = v9860;

    // 0x181322b61: mov rbp, rsp
    rbp = v9953;

    // 0x181322b6b: mov r9, qword ptr [r12 + 0x38]
    r9 = v9156;

    // 0x181322b70: mov rax, qword ptr [r12 + 0xc0]
    rax = v9581;

    // 0x181322b78: mov r15, qword ptr [r12 + 0x198]
    r15 = v9914;

    // 0x181322ba4: mov r13, rsi
    r13 = v10012;

    // 0x181322bbc: mov rdx, rax
    rdx = v9977;

    // 0x181322be0: mov rsi, r9
    rsi = v9975;

    // 0x181322be3: xor rsi, r8
    rsi = v10077;

    // 0x181322bea: mov rcx, rsi
    rcx = v10088;

    // 0x181322bf1: mov rdx, rsi
    rdx = v10088;

    // 0x181322c08: mov r10, r9
    r10 = v9975;

    // 0x181322c0b: mov r11, r9
    r11 = v9975;

    // 0x181322c0e: xor r10, rsi
    r10 = v10124;

    // 0x181322c15: mov rcx, r10
    rcx = v10137;

    // 0x181322c1c: mov r9, r10
    r9 = v10137;

    // 0x181322c3e: mov r10, r11
    r10 = v10128;

    // 0x181322c41: mov rbx, r11
    rbx = v10128;

    // 0x181322c44: xor r10, rsi
    r10 = v10188;

    // 0x181322c4b: mov rcx, r10
    rcx = v10201;

    // 0x181322c52: mov r11, r10
    r11 = v10201;

    // 0x181322c8a: mov r10, rbx
    r10 = v10192;

    // 0x181322c8d: mov r14, rbx
    r14 = v10192;

    // 0x181322c97: xor r10, r9
    r10 = v10267;

    // 0x181322c9e: mov rcx, r10
    rcx = v10291;

    // 0x181322ca5: mov r11, r10
    r11 = v10291;

    // 0x181322cc6: imul rdi, r13
    rdi = v10069;

    // 0x181322cdc: mov r9, r14
    r9 = v10271;

    // 0x181322cdf: xor r9, rsi
    r9 = v10367;

    // 0x181322ce6: mov rcx, r9
    rcx = v10378;

    // 0x181322ced: mov r10, r9
    r10 = v10378;

    // 0x181322d1c: mov rsi, rcx
    rsi = v10446;

    // 0x181322d6a: mov r11, qword ptr [r12 + 8]
    r11 = v9223;

    // 0x181322d6f: xor rdx, qword ptr [r12 + 0x120]
    rdx = t280;

    // 0x181322d7b: mov rax, qword ptr [r12 + 0x50]
    rax = v9417;

    // 0x181322d87: mov rax, qword ptr [r12 + 0x78]
    rax = v9152;

    // 0x181322d90: mov rax, qword ptr [r12 + 0x80]
    rax = v9154;

    // 0x181322d9f: mov rax, qword ptr [r12 + 0xa0]
    rax = v9238;

    // 0x181322dab: mov rax, qword ptr [r12 + 0xc8]
    rax = v9186;

    // 0x181322dba: mov rax, qword ptr [r12 + 0x178]
    rax = v9220;

    // 0x181322dc9: mov rdx, qword ptr [r12]
    rdx = v9893;

    // 0x181322dd5: mov rax, rdi
    rax = v10646;

    // 0x181322dee: sub r9, rdi
    r9 = v10667;

    // 0x181322df4: add rdx, rsi
    rdx = v10642;

    // 0x181322dfb: mov rcx, rdi
    rcx = v10646;

    // 0x181322e17: mov rdx, rdi
    rdx = v10646;

    // 0x181322e2e: mov r10, rdi
    r10 = v10646;

    // 0x181322e31: xor r10, r13
    r10 = v10791;

    // 0x181322e38: mov rcx, r10
    rcx = v10802;

    // 0x181322e3f: mov r15, r10
    r15 = v10802;

    // 0x181322e53: mov r9, rdi
    r9 = v10646;

    // 0x181322e56: xor r9, rsi
    r9 = v10831;

    // 0x181322e5d: mov rcx, r9
    rcx = v10842;

    // 0x181322e64: mov rax, r9
    rax = v10842;

    // 0x181322e96: mov r10, rdi
    r10 = v10646;

    // 0x181322e99: xor r10, r9
    r10 = v10909;

    // 0x181322ea0: mov rcx, r10
    rcx = v10920;

    // 0x181322ea7: mov r15, r10
    r15 = v10920;

    // 0x181322ed5: xor rdi, rsi
    rdi = v10983;

    // 0x181322edc: mov rcx, rdi
    rcx = v10992;

    // 0x181322ee3: mov r9, rdi
    r9 = v10992;

    // 0x181322f0d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10040;

    // 0x181322f2a: imul r14, rax
    r14 = v10536;

    // 0x181322f2e: mov r9, rax
    r9 = v11105;

    // 0x181322f42: mov r15, qword ptr [rbp - 0x48]
    r15 = v9979;

    // 0x181322f59: mov r13, qword ptr [rbp - 0x68]
    r13 = v10012;

    // 0x181322f5d: imul rcx, r13
    rcx = v11124;

    // 0x181322f65: mov r8, qword ptr [rcx + rsi]
    r8 = v2958;

    // 0x181322f6d: imul rdx, r13
    rdx = v11153;

    // 0x181322f71: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10603;

    // 0x181322f75: sub rcx, r8
    rcx = t281;

    // 0x181322f7c: mov rax, r9
    rax = v11111;

    // 0x181322f7f: imul rax, rcx
    rax = v11188;

    // 0x181322f83: add rax, r8
    rax = t282;

    // 0x181322f94: mov r14, r15
    r14 = v11134;

    // 0x181322faa: imul rcx, r13
    rcx = v11253;

    // 0x181322feb: mov rsi, r11
    rsi = v10544;

    // 0x181322fee: xor rsi, rax
    rsi = t283;

    // 0x181322ff1: imul rsi, rax
    rsi = t284;

    // 0x181322ff5: mov rcx, rsi
    rcx = v11333;

    // 0x181322ff8: shr rcx, 0x3c
    rcx = t285;

    // 0x181322ffc: mov rdx, rsi
    rdx = v11333;

    // 0x181322fff: shr rdx, 0x20
    rdx = t286;

    // 0x181323003: shr rdx, cl
    rdx = t287;

    // 0x181323010: mov r8, r11
    r8 = v10544;

    // 0x181323013: xor r8, rdi
    r8 = t288;

    // 0x181323016: imul r8, rdi
    r8 = t289;

    // 0x18132301a: mov rcx, r8
    rcx = v11373;

    // 0x18132301d: shr rcx, 0x3c
    rcx = t290;

    // 0x181323021: mov r9, r8
    r9 = v11373;

    // 0x181323024: shr r9, 0x20
    r9 = t291;

    // 0x181323028: shr r9, cl
    r9 = t292;

    // 0x18132302b: xor rdx, rsi
    rdx = t293;

    // 0x18132302e: imul rdx, rax
    rdx = t294;

    // 0x181323032: xor r9, r8
    r9 = t295;

    // 0x181323035: imul r9, rdi
    r9 = t296;

    // 0x181323039: xor r9, rdx
    r9 = t297;

    // 0x181323046: xor rax, r9
    rax = t298;

    // 0x181323049: mov r8, rax
    r8 = v11433;

    // 0x18132305a: mov rsi, r11
    rsi = v10544;

    // 0x18132305d: xor rsi, rax
    rsi = t299;

    // 0x181323060: imul rsi, rax
    rsi = t300;

    // 0x181323064: mov rcx, rsi
    rcx = v11464;

    // 0x181323067: shr rcx, 0x3c
    rcx = t301;

    // 0x18132306b: mov rdi, rsi
    rdi = v11464;

    // 0x18132306e: shr rdi, 0x20
    rdi = t302;

    // 0x181323072: shr rdi, cl
    rdi = t303;

    // 0x181323075: xor rdi, rsi
    rdi = t304;

    // 0x181323078: imul rdi, rax
    rdi = t305;

    // 0x18132307c: xor rdi, rdx
    rdi = t306;

    // 0x181323089: xor rax, rdi
    rax = t307;

    // 0x18132308c: mov r10, rax
    r10 = v11513;

    // 0x18132309d: mov rsi, r11
    rsi = v10544;

    // 0x1813230a0: xor rsi, rax
    rsi = t308;

    // 0x1813230a3: imul rsi, rax
    rsi = t309;

    // 0x1813230a7: mov rcx, rsi
    rcx = v11544;

    // 0x1813230aa: shr rcx, 0x3c
    rcx = t310;

    // 0x1813230ae: mov rdi, rsi
    rdi = v11544;

    // 0x1813230b1: shr rdi, 0x20
    rdi = t311;

    // 0x1813230b5: shr rdi, cl
    rdi = t312;

    // 0x1813230b8: xor rdi, rsi
    rdi = t313;

    // 0x1813230bb: imul rdi, rax
    rdi = t314;

    // 0x1813230bf: xor rdi, rdx
    rdi = t315;

    // 0x1813230cc: xor r9, rdi
    r9 = t316;

    // 0x1813230e0: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10446;

    // 0x1813230e4: mov r15, rcx
    r15 = v11633;

    // 0x1813230f4: sub rax, rcx
    rax = v11645;

    // 0x1813230f7: mov rsi, rcx
    rsi = v11633;

    // 0x181323100: imul rax, rdi
    rax = v11657;

    // 0x181323104: mov rcx, r10
    rcx = v11520;

    // 0x181323107: or rcx, r8
    rcx = t317;

    // 0x18132310c: or rcx, r9
    rcx = t318;

    // 0x18132310f: sete dil
    rdi = t319;

    // 0x18132311d: xor r11, r8
    r11 = t320;

    // 0x181323120: imul r11, r8
    r11 = t321;

    // 0x181323124: mov rcx, r11
    rcx = v11703;

    // 0x181323127: shr rcx, 0x3c
    rcx = t322;

    // 0x18132312b: mov r10, r11
    r10 = v11703;

    // 0x18132312e: shr r10, 0x20
    r10 = t323;

    // 0x181323132: shr r10, cl
    r10 = t324;

    // 0x181323135: and edi, ebx
    rdi = t325;

    // 0x18132313b: xor r10, r11
    r10 = t326;

    // 0x18132313e: imul r10, r8
    r10 = t327;

    // 0x181323142: xor r10, rdx
    r10 = t328;

    // 0x181323145: mov rcx, r10
    rcx = v11762;

    // 0x181323148: sub rcx, rsi
    rcx = v11769;

    // 0x18132314b: sub rcx, rax
    rcx = t329;

    // 0x181323158: add rdx, rcx
    rdx = t330;

    // 0x181323161: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11105;

    // 0x181323168: imul rdx, rdi
    rdx = t331;

    // 0x18132316c: mov r8, r15
    r8 = v11637;

    // 0x181323172: sub r8, rdx
    r8 = t332;

    // 0x18132317f: add r11, r8
    r11 = t333;

    // 0x181323186: add rax, rdx
    rax = t334;

    // 0x181323193: add rdx, rax
    rdx = t335;

    // 0x18132319d: imul r11, r8
    r11 = v11839;

    // 0x1813231a1: add rdx, r11
    rdx = t336;

    // 0x1813231b2: mov r13, r14
    r13 = v11234;

    // 0x1813231ce: mov r11, qword ptr [rbp - 0x78]
    r11 = v10546;

    // 0x1813231d2: and rdx, r11
    rdx = t337;

    // 0x1813231d5: shr r11, cl
    r11 = t338;

    // 0x1813231d8: mov rax, qword ptr [rbp - 0x98]
    rax = v10192;

    // 0x1813231df: sub r11, rax
    r11 = v11952;

    // 0x1813231e2: imul r11, r8
    r11 = v11961;

    // 0x1813231e6: add r11, rax
    r11 = v11969;

    // 0x1813231f6: mov rax, qword ptr [rbp - 0x80]
    rax = v10577;

    // 0x1813231fa: sub rbx, rax
    rbx = t339;

    // 0x181323207: add rcx, rbx
    rcx = t340;

    // 0x18132320a: imul rcx, r8
    rcx = v12002;

    // 0x18132320e: add rcx, rax
    rcx = t341;

    // 0x181323211: mov rax, qword ptr [rbp - 0x88]
    rax = v10590;

    // 0x181323218: sub rdx, rax
    rdx = t342;

    // 0x18132321b: imul rdx, r8
    rdx = v12024;

    // 0x18132321f: add rdx, rax
    rdx = t343;

    // 0x181323222: mov al, byte ptr [rbp - 2]
    rax = t344;

    // 0x181323225: mov dil, byte ptr [rbp - 0x10]
    rdi = t345;

    // 0x181323229: or al, dil
    rax = t346;

    // 0x18132322c: or al, sil
    rax = t347;

    // 0x181323235: imul rbx, qword ptr [rbp - 0x20]
    rbx = v11188;

    // 0x18132323a: add rbx, qword ptr [rbp - 0x70]
    rbx = t348;

    // 0x18132324b: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10616;

    // 0x181323262: imul rax, r8
    rax = v12104;

    // 0x181323269: or r9, qword ptr [rbp - 0x38]
    r9 = t349;

    // 0x181323271: or dil, r14b
    rdi = t345;

    // 0x181323278: or r9, qword ptr [rbp - 0x40]
    r9 = t350;

    // 0x18132327c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11886;

    // 0x1813232a6: setne cl
    rcx = t351;

    // 0x1813232b6: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v10564;

    // 0x1813232cd: add r15, r10
    r15 = t352;

    // 0x1813232d0: mov rsi, qword ptr [rbp - 0x60]
    rsi = v11615;

    // 0x1813232d4: imul r9, rsi
    r9 = v12242;

    // 0x1813232d8: sub r15, r9
    r15 = t353;

    // 0x1813232e5: add rdi, r15
    rdi = t354;

    // 0x1813232e8: mov rax, qword ptr [rbp - 0x50]
    rax = v11733;

    // 0x1813232ec: imul rdi, rax
    rdi = t355;

    // 0x1813232f0: or rax, rsi
    rax = t356;

    // 0x181323300: imul r10, rax
    r10 = t357;

    // 0x18132330e: imul rsi, rax
    rsi = t358;

    // 0x18132331c: imul rax, r11
    rax = t359;

    // 0x18132332a: add r11, rax
    r11 = t360;

    // 0x18132332d: or cl, r14b
    rcx = t351;

    // 0x181323330: and cl, byte ptr [rbp - 0x10]
    rcx = t361;

    // 0x181323333: imul r11, r8
    r11 = v12323;

    // 0x18132333a: or al, cl
    rax = t362;

    // 0x18132333c: movzx eax, al
    rax = t363;

    // 0x181323349: imul rcx, rax
    rcx = t364;

    // 0x181323357: add rax, rcx
    rax = t365;

    // 0x18132335a: imul rax, qword ptr [rbp - 0xa8]
    rax = t366;

    // 0x181323377: add rax, r10
    rax = t367;

    // 0x181323382: mov rax, qword ptr [rbp - 0x28]
    rax = v10684;

    // 0x18132338c: mov rdx, rax
    rdx = v12432;

    // 0x18132339c: add rax, rdi
    rax = t368;

    // 0x1813233a7: add rsi, rbx
    rsi = t369;

    // 0x1813233aa: add rsi, r11
    rsi = t370;

    // 0x1813233ad: add rsi, qword ptr [rbp - 0x18]
    rsi = t371;

    // 0x1813233bb: add rax, rsi
    rax = t372;

    // 0x1813233c5: pop rbp
    rbp = v9220;

    // 0x1803fdee9: mov rsp, r12
    rsp = v9856;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9223;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11973;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12014;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12036;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8968;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12075;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9235;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12116;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9430;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9229;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9226;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9232;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9594;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12378;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9172;

    // 0x18019c84d: mov r12, r8
    r12 = v12537;

    // 0x18019c850: mov edi, ecx
    rdi = t373;

    // 0x18019c859: shl r12, 0x2a
    r12 = t374;

    // 0x18019c85d: or r12, rdx
    r12 = t375;

    // 0x18019c86a: mov rdx, r12
    rdx = v12734;

    // 0x18019c86d: imul rdx, rax
    rdx = t376;

    // 0x18019c871: mov rsi, rdx
    rsi = v12745;

    // 0x18019c874: shr rsi, 0x20
    rsi = t377;

    // 0x18019c878: mov rcx, rdx
    rcx = v12745;

    // 0x18019c87b: shr rcx, 0x3c
    rcx = t378;

    // 0x18019c87f: shr rsi, cl
    rsi = t379;

    // 0x18019c882: xor rsi, rdx
    rsi = t380;

    // 0x18019c885: imul rsi, rax
    rsi = t381;

    // 0x18019c889: xor rsi, r12
    rsi = t382;

    // 0x18019c88c: mov ecx, esi
    rcx = t383;

    // 0x18019c88e: shl ecx, 5
    rcx = t384;

    // 0x18019c891: sub ecx, esi
    rcx = t385;

    // 0x18019c893: sub ecx, esi
    rcx = t386;

    // 0x18019c895: xor cl, 0x57
    rcx = t387;

    // 0x18019c898: mov eax, edi
    rax = t373;

    // 0x18019c89a: shr eax, cl
    rax = t388;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    rdx = t389;

    // 0x18019c8ab: xor edx, 0x4142be84
    rdx = t390;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    r8 = t391;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    r8 = t392;

    // 0x18019c8bf: and r8d, eax
    r8 = t393;

    // 0x18019c8c2: mov r9d, eax
    r9 = t388;

    // 0x18019c8c5: and r9d, edx
    r9 = t394;

    // 0x18019c8c8: imul ecx, esi, -0x42
    rcx = t395;

    // 0x18019c8cb: xor cl, 0xf4
    rcx = t396;

    // 0x18019c8ce: mov r10d, edi
    r10 = t373;

    // 0x18019c8d1: shr r10d, cl
    r10 = t397;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    r11 = t398;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    r11 = t399;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    rax = t400;

    // 0x18019c8e8: xor eax, 0x78204004
    rax = t401;

    // 0x18019c8ed: mov ebx, edi
    rbx = t373;

    // 0x18019c8ef: mov ecx, eax
    rcx = t401;

    // 0x18019c8f1: shr ebx, cl
    rbx = t402;

    // 0x18019c8f3: and r11d, r10d
    r11 = t403;

    // 0x18019c8f6: or r11d, r9d
    r11 = t404;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    rcx = t405;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    rcx = t406;

    // 0x18019c905: and ecx, ebx
    rcx = t407;

    // 0x18019c907: or r8d, ecx
    r8 = t408;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    r14 = t409;

    // 0x18019c911: xor r14d, 0x43951ce6
    r14 = t410;

    // 0x18019c918: and r14d, edi
    r14 = t411;

    // 0x18019c91b: imul ecx, esi, 0x6d
    rcx = t412;

    // 0x18019c91e: not cl
    rcx = t413;

    // 0x18019c920: mov r9d, r14d
    r9 = t411;

    // 0x18019c923: shr r9d, cl
    r9 = t414;

    // 0x18019c92b: or r8d, r11d
    r8 = t415;

    // 0x18019c92e: imul ecx, esi, 0x7c
    rcx = t416;

    // 0x18019c931: xor cl, 0xd2
    rcx = t417;

    // 0x18019c934: shr r14d, cl
    r14 = t418;

    // 0x18019c937: or r14d, r8d
    r14 = t419;

    // 0x18019c93a: xor r14d, edx
    r14 = t420;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    rcx = t421;

    // 0x18019c943: xor ecx, 0xb4584c90
    rcx = t422;

    // 0x18019c951: imul ecx, esi, 0xaa75403a
    rcx = t423;

    // 0x18019c957: xor ecx, 0x431f71ca
    rcx = t424;

    // 0x18019c961: imul eax, esi, 0x89f94019
    rax = t425;

    // 0x18019c967: xor eax, 0xd01cd741
    rax = t426;

    // 0x18019c979: or r14d, eax
    r14 = t427;

    // 0x18019c9ae: movabs rdi, 0xcf33f9fb56559535
    rdi = 0xcf33f9fb56559535;

    // 0x18019c9d6: imul rax, rsi
    rax = t428;

    // 0x18019c9e1: neg rax
    rax = t429;

    // 0x18019c9e4: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019c9f2: imul rax, rsi
    rax = t430;

    // 0x18019c9fd: neg rax
    rax = t431;

    // 0x18019ca00: mov rbp, qword ptr [rdx + rax]
    rbp = 0x0;

    // 0x18019ca04: imul r9, rsi
    r9 = t432;

    // 0x18019ca14: mov rdx, r9
    rdx = v13201;

    // 0x18019ca17: neg rdx
    rdx = t433;

    // 0x18019ca1a: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x18019ca28: imul rax, rsi
    rax = t434;

    // 0x18019ca36: xor r15, r12
    r15 = t435;

    // 0x18019ca39: xor r15, rax
    r15 = t436;

    // 0x18019ca3c: imul r8, rsi
    r8 = t437;

    // 0x18019ca4c: sub rax, r8
    rax = t438;

    // 0x18019ca4f: mov r8, r15
    r8 = v13245;

    // 0x18019ca52: call rax
    rsp = 0x7fff001fef08;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t439;
    *(uint8_t*)0x7fff001fee4e = t440;
    *(uint8_t*)0x7fff001fee4d = t441;
    *(uint8_t*)0x7fff001fee4c = t442;
    *(uint8_t*)0x7fff001fee4b = t443;
    *(uint8_t*)0x7fff001fee4a = t444;
    *(uint8_t*)0x7fff001fee49 = t445;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t446;
    *(uint8_t*)0x7fff001fee7e = t447;
    *(uint8_t*)0x7fff001fee7d = t448;
    *(uint8_t*)0x7fff001fee7c = t449;
    *(uint8_t*)0x7fff001fee7b = t450;
    *(uint8_t*)0x7fff001fee7a = t451;
    *(uint8_t*)0x7fff001fee79 = t452;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t453;
    *(uint8_t*)0x7fff001fee26 = t454;
    *(uint8_t*)0x7fff001fee25 = t455;
    *(uint8_t*)0x7fff001fee24 = t456;
    *(uint8_t*)0x7fff001fee23 = t457;
    *(uint8_t*)0x7fff001fee22 = t458;
    *(uint8_t*)0x7fff001fee21 = t459;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t460;
    *(uint8_t*)0x7fff001feebe = t461;
    *(uint8_t*)0x7fff001feebd = t462;
    *(uint8_t*)0x7fff001feebc = t463;
    *(uint8_t*)0x7fff001feebb = t464;
    *(uint8_t*)0x7fff001feeba = t465;
    *(uint8_t*)0x7fff001feeb9 = t466;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t467;
    *(uint8_t*)0x7fff001feec6 = t468;
    *(uint8_t*)0x7fff001feec5 = t469;
    *(uint8_t*)0x7fff001feec4 = t470;
    *(uint8_t*)0x7fff001feec3 = t471;
    *(uint8_t*)0x7fff001feec2 = t472;
    *(uint8_t*)0x7fff001feec1 = t473;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t474;
    *(uint8_t*)0x7fff001feee6 = t475;
    *(uint8_t*)0x7fff001feee5 = t476;
    *(uint8_t*)0x7fff001feee4 = t477;
    *(uint8_t*)0x7fff001feee3 = t478;
    *(uint8_t*)0x7fff001feee2 = t479;
    *(uint8_t*)0x7fff001feee1 = t480;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t481;
    *(uint8_t*)0x7fff001feefe = t482;
    *(uint8_t*)0x7fff001feefd = t483;
    *(uint8_t*)0x7fff001feefc = t484;
    *(uint8_t*)0x7fff001feefb = t485;
    *(uint8_t*)0x7fff001feefa = t486;
    *(uint8_t*)0x7fff001feef9 = t487;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t488;
    *(uint8_t*)0x7fff001fef0e = t489;
    *(uint8_t*)0x7fff001fef0d = t490;
    *(uint8_t*)0x7fff001fef0c = t491;
    *(uint8_t*)0x7fff001fef0b = t492;
    *(uint8_t*)0x7fff001fef0a = t493;
    *(uint8_t*)0x7fff001fef09 = t494;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t495;
    *(uint8_t*)0x7fff001fef36 = t496;
    *(uint8_t*)0x7fff001fef35 = t497;
    *(uint8_t*)0x7fff001fef34 = t498;
    *(uint8_t*)0x7fff001fef33 = t499;
    *(uint8_t*)0x7fff001fef32 = t500;
    *(uint8_t*)0x7fff001fef31 = t501;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t502;
    *(uint8_t*)0x7fff001fef66 = t503;
    *(uint8_t*)0x7fff001fef65 = t504;
    *(uint8_t*)0x7fff001fef64 = t505;
    *(uint8_t*)0x7fff001fef63 = t506;
    *(uint8_t*)0x7fff001fef62 = t507;
    *(uint8_t*)0x7fff001fef61 = t508;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t509;
    *(uint8_t*)0x7fff001fef7e = t510;
    *(uint8_t*)0x7fff001fef7d = t511;
    *(uint8_t*)0x7fff001fef7c = t512;
    *(uint8_t*)0x7fff001fef7b = t513;
    *(uint8_t*)0x7fff001fef7a = t514;
    *(uint8_t*)0x7fff001fef79 = t515;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t516;
    *(uint8_t*)0x7fff001fefbe = t517;
    *(uint8_t*)0x7fff001fefbd = t518;
    *(uint8_t*)0x7fff001fefbc = t519;
    *(uint8_t*)0x7fff001fefbb = t520;
    *(uint8_t*)0x7fff001fefba = t521;
    *(uint8_t*)0x7fff001fefb9 = t522;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803aee46: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1812a05a3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1812a05b1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1812a05c6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1804c7a59: push rbp
    *(uint8_t*)0x7fff001fee37 = t516;
    *(uint8_t*)0x7fff001fee36 = t517;
    *(uint8_t*)0x7fff001fee35 = t518;
    *(uint8_t*)0x7fff001fee34 = t519;
    *(uint8_t*)0x7fff001fee33 = t520;
    *(uint8_t*)0x7fff001fee32 = t521;
    *(uint8_t*)0x7fff001fee31 = t522;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1804c7a68: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x41;
    *(uint8_t*)0x7fff001fed76 = 0xd6;
    *(uint8_t*)0x7fff001fed75 = 0x89;
    *(uint8_t*)0x7fff001fed74 = 0xfc;
    *(uint8_t*)0x7fff001fed73 = 0x52;
    *(uint8_t*)0x7fff001fed72 = 0xda;
    *(uint8_t*)0x7fff001fed71 = 0xf1;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x1804c7a74: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t523;
    *(uint8_t*)0x7fff001fede6 = t524;
    *(uint8_t*)0x7fff001fede5 = t525;
    *(uint8_t*)0x7fff001fede4 = t526;
    *(uint8_t*)0x7fff001fede3 = t527;
    *(uint8_t*)0x7fff001fede2 = t528;
    *(uint8_t*)0x7fff001fede1 = t529;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1804c7a7d: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t530;
    *(uint8_t*)0x7fff001fed06 = t531;
    *(uint8_t*)0x7fff001fed05 = t532;
    *(uint8_t*)0x7fff001fed04 = t533;
    *(uint8_t*)0x7fff001fed03 = t534;
    *(uint8_t*)0x7fff001fed02 = t535;
    *(uint8_t*)0x7fff001fed01 = t536;
    *(uint64_t*)0x7fff001fed00 = v2831;

    // 0x1804c7a89: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xb6;
    *(uint64_t*)0x7fff001fed78 = v2844;

    // 0x1804c7a95: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t537;
    *(uint8_t*)0x7fff001fed96 = t538;
    *(uint8_t*)0x7fff001fed95 = t539;
    *(uint8_t*)0x7fff001fed94 = t540;
    *(uint8_t*)0x7fff001fed93 = t541;
    *(uint8_t*)0x7fff001fed92 = t542;
    *(uint8_t*)0x7fff001fed91 = t543;
    *(uint64_t*)0x7fff001fed90 = v2857;

    // 0x1804c7aa4: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v2870;

    // 0x1804c7abd: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xed1e6dec83536e62;

    // 0x1804c7af0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t544;
    *(uint8_t*)0x7fff001fed8e = t545;
    *(uint8_t*)0x7fff001fed8d = t546;
    *(uint8_t*)0x7fff001fed8c = t547;
    *(uint8_t*)0x7fff001fed8b = t548;
    *(uint8_t*)0x7fff001fed8a = t549;
    *(uint8_t*)0x7fff001fed89 = t550;
    *(uint64_t*)0x7fff001fed88 = v2941;

    // 0x1804c7b03: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t551;
    *(uint8_t*)0x7fff001fed86 = t552;
    *(uint8_t*)0x7fff001fed85 = t553;
    *(uint8_t*)0x7fff001fed84 = t554;
    *(uint8_t*)0x7fff001fed83 = t555;
    *(uint8_t*)0x7fff001fed82 = t556;
    *(uint8_t*)0x7fff001fed81 = t557;
    *(uint64_t*)0x7fff001fed80 = v2958;

    // 0x1804c7b12: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t558;
    *(uint8_t*)0x7fff001fedb6 = t559;
    *(uint8_t*)0x7fff001fedb5 = t560;
    *(uint8_t*)0x7fff001fedb4 = t561;
    *(uint8_t*)0x7fff001fedb3 = t562;
    *(uint8_t*)0x7fff001fedb2 = t563;
    *(uint8_t*)0x7fff001fedb1 = t564;
    *(uint64_t*)0x7fff001fedb0 = v2971;

    // 0x1804c7b1e: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t565;
    *(uint8_t*)0x7fff001fece6 = t566;
    *(uint8_t*)0x7fff001fece5 = t567;
    *(uint8_t*)0x7fff001fece4 = t568;
    *(uint8_t*)0x7fff001fece3 = t569;
    *(uint8_t*)0x7fff001fece2 = t570;
    *(uint8_t*)0x7fff001fece1 = t571;
    *(uint64_t*)0x7fff001fece0 = v2984;

    // 0x1804c7b2d: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t572;
    *(uint8_t*)0x7fff001fedfe = t573;
    *(uint8_t*)0x7fff001fedfd = t574;
    *(uint8_t*)0x7fff001fedfc = t575;
    *(uint8_t*)0x7fff001fedfb = t576;
    *(uint8_t*)0x7fff001fedfa = t577;
    *(uint8_t*)0x7fff001fedf9 = t578;
    *(uint64_t*)0x7fff001fedf8 = v2997;

    // 0x1804c7b39: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3010;

    // 0x1804c7b48: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t579;
    *(uint8_t*)0x7fff001fecde = t580;
    *(uint8_t*)0x7fff001fecdd = t581;
    *(uint8_t*)0x7fff001fecdc = t582;
    *(uint8_t*)0x7fff001fecdb = t583;
    *(uint8_t*)0x7fff001fecda = t584;
    *(uint8_t*)0x7fff001fecd9 = t585;
    *(uint64_t*)0x7fff001fecd8 = v3023;

    // 0x1804c7b57: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3036;

    // 0x1804c7b66: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t586;
    *(uint8_t*)0x7fff001fecd6 = t587;
    *(uint8_t*)0x7fff001fecd5 = t588;
    *(uint8_t*)0x7fff001fecd4 = t589;
    *(uint8_t*)0x7fff001fecd3 = t590;
    *(uint8_t*)0x7fff001fecd2 = t591;
    *(uint8_t*)0x7fff001fecd1 = t592;
    *(uint64_t*)0x7fff001fecd0 = v3049;

    // 0x1804c7b75: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x9f;
    *(uint8_t*)0x7fff001fecee = 0xc4;
    *(uint8_t*)0x7fff001feced = 0xd6;
    *(uint8_t*)0x7fff001fecec = 0x60;
    *(uint8_t*)0x7fff001feceb = 0x4a;
    *(uint8_t*)0x7fff001fecea = 0x16;
    *(uint8_t*)0x7fff001fece9 = 0xc9;
    *(uint64_t*)0x7fff001fece8 = v3062;

    // 0x1804c7b7c: mov qword ptr [rcx + r14], r11
    *(uint8_t*)0x7fff001fedd7 = t551;
    *(uint8_t*)0x7fff001fedd6 = t552;
    *(uint8_t*)0x7fff001fedd5 = t553;
    *(uint8_t*)0x7fff001fedd4 = t554;
    *(uint8_t*)0x7fff001fedd3 = t555;
    *(uint8_t*)0x7fff001fedd2 = t556;
    *(uint8_t*)0x7fff001fedd1 = t557;
    *(uint64_t*)0x7fff001fedd0 = v2958;

    // 0x1804c7ba1: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001fedd7 = t558;
    *(uint8_t*)0x7fff001fedd6 = t559;
    *(uint8_t*)0x7fff001fedd5 = t560;
    *(uint8_t*)0x7fff001fedd4 = t561;
    *(uint8_t*)0x7fff001fedd3 = t562;
    *(uint8_t*)0x7fff001fedd2 = t563;
    *(uint8_t*)0x7fff001fedd1 = t564;
    *(uint64_t*)0x7fff001fedd0 = v2971;

    // 0x1804c7bc6: mov qword ptr [rcx + r14], rsi
    *(uint64_t*)0x7fff001fedd0 = v3010;

    // 0x1804c7beb: mov qword ptr [rcx + r14], r8
    *(uint8_t*)0x7fff001fedd7 = t579;
    *(uint8_t*)0x7fff001fedd6 = t580;
    *(uint8_t*)0x7fff001fedd5 = t581;
    *(uint8_t*)0x7fff001fedd4 = t582;
    *(uint8_t*)0x7fff001fedd3 = t583;
    *(uint8_t*)0x7fff001fedd2 = t584;
    *(uint8_t*)0x7fff001fedd1 = t585;
    *(uint64_t*)0x7fff001fedd0 = v3023;

    // 0x1804c7c10: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001fedd7 = t523;
    *(uint8_t*)0x7fff001fedd6 = t524;
    *(uint8_t*)0x7fff001fedd5 = t525;
    *(uint8_t*)0x7fff001fedd4 = t526;
    *(uint8_t*)0x7fff001fedd3 = t527;
    *(uint8_t*)0x7fff001fedd2 = t528;
    *(uint8_t*)0x7fff001fedd1 = t529;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x1804c7c35: mov qword ptr [rcx + r14], rdi
    *(uint8_t*)0x7fff001fedd7 = t586;
    *(uint8_t*)0x7fff001fedd6 = t587;
    *(uint8_t*)0x7fff001fedd5 = t588;
    *(uint8_t*)0x7fff001fedd4 = t589;
    *(uint8_t*)0x7fff001fedd3 = t590;
    *(uint8_t*)0x7fff001fedd2 = t591;
    *(uint8_t*)0x7fff001fedd1 = t592;
    *(uint64_t*)0x7fff001fedd0 = v3049;

    // 0x1804c7c5a: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fedd7 = t572;
    *(uint8_t*)0x7fff001fedd6 = t573;
    *(uint8_t*)0x7fff001fedd5 = t574;
    *(uint8_t*)0x7fff001fedd4 = t575;
    *(uint8_t*)0x7fff001fedd3 = t576;
    *(uint8_t*)0x7fff001fedd2 = t577;
    *(uint8_t*)0x7fff001fedd1 = t578;
    *(uint64_t*)0x7fff001fedd0 = v2997;

    // 0x1804c7c9a: mov qword ptr [rcx + r14], rsi
    *(uint64_t*)0x7fff001fedd0 = v3368;

    // 0x1804c7cd0: mov qword ptr [rcx + r14], rax
    *(uint64_t*)0x7fff001fedd0 = v3436;

    // 0x1804c7d08: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3485;

    // 0x1804c7d13: mov qword ptr [rax + r14], rcx
    *(uint64_t*)0x7fff001fedd0 = v3466;

    // 0x1804c7d7f: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x235244604f3ece07;

    // 0x1804c7d86: mov dword ptr [rbp - 0x68], r14d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1804c7d97: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x235244604f3ece08;

    // 0x1804c7da1: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v3659;

    // 0x1804c7db2: cmp rdx, r14
    *(bytes<0>*)<sym> = 0x6540f69378eb505e;

    // 0x1804c7db9: mov word ptr [rcx + rbx], r10w
    *(uint16_t*)0x7fff001fedd0 = 0xfc8b;

    // 0x1804c7dc8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x6540f69378eb505d;

    // 0x1804c7de8: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0xc2;
    *(uint8_t*)0x7fff001fed16 = 0x75;
    *(uint8_t*)0x7fff001fed15 = 0x4e;
    *(uint8_t*)0x7fff001fed14 = 0x31;
    *(uint8_t*)0x7fff001fed13 = 0xd8;
    *(uint8_t*)0x7fff001fed12 = 0x66;
    *(uint8_t*)0x7fff001fed11 = 0xe5;
    *(uint64_t*)0x7fff001fed10 = v3729;

    // 0x1804c7e54: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fedd0 = v3854;

    // 0x1804c7e90: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x3e;
    *(uint8_t*)0x7fff001fecfe = 0x65;
    *(uint8_t*)0x7fff001fecfd = 0x50;
    *(uint8_t*)0x7fff001fecfc = 0x83;
    *(uint8_t*)0x7fff001fecfb = 0x65;
    *(uint8_t*)0x7fff001fecfa = 0x51;
    *(uint8_t*)0x7fff001fecf9 = 0x83;
    *(uint64_t*)0x7fff001fecf8 = v3926;

    // 0x1804c7ecf: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x3e;
    *(uint8_t*)0x7fff001fecf6 = 0x65;
    *(uint8_t*)0x7fff001fecf5 = 0x50;
    *(uint8_t*)0x7fff001fecf4 = 0x83;
    *(uint8_t*)0x7fff001fecf3 = 0x65;
    *(uint8_t*)0x7fff001fecf2 = 0x51;
    *(uint8_t*)0x7fff001fecf1 = 0x83;
    *(uint64_t*)0x7fff001fecf0 = v3990;

    // 0x1804c7f0e: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x3e;
    *(uint8_t*)0x7fff001fed1e = 0x65;
    *(uint8_t*)0x7fff001fed1d = 0x50;
    *(uint8_t*)0x7fff001fed1c = 0x83;
    *(uint8_t*)0x7fff001fed1b = 0x65;
    *(uint8_t*)0x7fff001fed1a = 0x51;
    *(uint8_t*)0x7fff001fed19 = 0x83;
    *(uint64_t*)0x7fff001fed18 = v4054;

    // 0x1804c7f4a: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x3e;
    *(uint8_t*)0x7fff001fed0e = 0x65;
    *(uint8_t*)0x7fff001fed0d = 0x50;
    *(uint8_t*)0x7fff001fed0c = 0x83;
    *(uint8_t*)0x7fff001fed0b = 0x65;
    *(uint8_t*)0x7fff001fed0a = 0x51;
    *(uint8_t*)0x7fff001fed09 = 0x83;
    *(uint64_t*)0x7fff001fed08 = v4116;

    // 0x1804c7fb5: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3852;

    // 0x1804c7fc1: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4256;

    // 0x1804c7fdb: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2915;

    // 0x1804c7ff0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4156;

    // 0x1804c80fd: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1804c8169: mov qword ptr [rbp - 0x110], r13
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4393;

    // 0x1804c817f: cmp r14d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c818a: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c81a3: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c81b7: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c81f9: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4987;

    // 0x1804c8243: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2883;

    // 0x1804c8251: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v5089;

    // 0x1804c8357: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t593;
    *(uint8_t*)0x7fff001fee1e = t594;
    *(uint8_t*)0x7fff001fee1d = t595;
    *(uint8_t*)0x7fff001fee1c = t596;
    *(uint8_t*)0x7fff001fee1b = t597;
    *(uint8_t*)0x7fff001fee1a = t598;
    *(uint8_t*)0x7fff001fee19 = t599;
    *(uint64_t*)0x7fff001fee18 = v5385;

    // 0x1804c836a: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5418;

    // 0x1804c838a: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v5457;

    // 0x1804c83d2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x76f542c8813327d4;

    // 0x1804c844d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t600;
    *(uint8_t*)0x7fff001fed56 = t601;
    *(uint8_t*)0x7fff001fed55 = t602;
    *(uint8_t*)0x7fff001fed54 = t603;
    *(uint8_t*)0x7fff001fed53 = t604;
    *(uint8_t*)0x7fff001fed52 = t605;
    *(uint8_t*)0x7fff001fed51 = t606;
    *(uint64_t*)0x7fff001fed50 = v5693;

    // 0x1804c8493: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t607;
    *(uint8_t*)0x7fff001fed5e = t608;
    *(uint8_t*)0x7fff001fed5d = t609;
    *(uint8_t*)0x7fff001fed5c = t610;
    *(uint8_t*)0x7fff001fed5b = t611;
    *(uint8_t*)0x7fff001fed5a = t612;
    *(uint8_t*)0x7fff001fed59 = t613;
    *(uint64_t*)0x7fff001fed58 = v5773;

    // 0x1804c84d9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t614;
    *(uint8_t*)0x7fff001fed66 = t615;
    *(uint8_t*)0x7fff001fed65 = t616;
    *(uint8_t*)0x7fff001fed64 = t617;
    *(uint8_t*)0x7fff001fed63 = t618;
    *(uint8_t*)0x7fff001fed62 = t619;
    *(uint8_t*)0x7fff001fed61 = t620;
    *(uint64_t*)0x7fff001fed60 = v5853;

    // 0x1804c84ea: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5877;

    // 0x1804c8539: and r8d, r15d
    *(bytes<0>*)<sym> = t621;

    // 0x1804c853c: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t622;
    *(uint8_t*)0x7fff001fee06 = t623;
    *(uint8_t*)0x7fff001fee05 = t624;
    *(uint8_t*)0x7fff001fee04 = t625;
    *(uint8_t*)0x7fff001fee03 = t626;
    *(uint8_t*)0x7fff001fee02 = t627;
    *(uint8_t*)0x7fff001fee01 = t628;
    *(uint64_t*)0x7fff001fee00 = v5977;

    // 0x1804c854a: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t629;
    *(uint8_t*)0x7fff001fed36 = t630;
    *(uint8_t*)0x7fff001fed35 = t631;
    *(uint8_t*)0x7fff001fed34 = t632;
    *(uint8_t*)0x7fff001fed33 = t633;
    *(uint8_t*)0x7fff001fed32 = t634;
    *(uint8_t*)0x7fff001fed31 = t635;
    *(uint64_t*)0x7fff001fed30 = v6006;

    // 0x1804c8624: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcc = t636;
    *(uint32_t*)0x7fff001fedcc = t637;

    // 0x1804c8663: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t638;
    *(uint8_t*)0x7fff001fed46 = t639;
    *(uint8_t*)0x7fff001fed45 = t640;
    *(uint8_t*)0x7fff001fed44 = t641;
    *(uint8_t*)0x7fff001fed43 = t642;
    *(uint8_t*)0x7fff001fed42 = t643;
    *(uint8_t*)0x7fff001fed41 = t644;
    *(uint64_t*)0x7fff001fed40 = v6340;

    // 0x1804c8679: and eax, ecx
    *(bytes<0>*)<sym> = t645;

    // 0x1804c867e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t646;
    *(uint8_t*)0x7fff001fed6e = t647;
    *(uint8_t*)0x7fff001fed6d = t648;
    *(uint8_t*)0x7fff001fed6c = t649;
    *(uint8_t*)0x7fff001fed6b = t650;
    *(uint8_t*)0x7fff001fed6a = t651;
    *(uint8_t*)0x7fff001fed69 = t652;
    *(uint64_t*)0x7fff001fed68 = v6372;

    // 0x1804c8691: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6401;

    // 0x1804c8698: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t653;
    *(uint8_t*)0x7fff001fee26 = t654;
    *(uint8_t*)0x7fff001fee25 = t655;
    *(uint8_t*)0x7fff001fee24 = t656;
    *(uint8_t*)0x7fff001fee23 = t657;
    *(uint8_t*)0x7fff001fee22 = t658;
    *(uint8_t*)0x7fff001fee21 = t659;
    *(uint64_t*)0x7fff001fee20 = v6414;

    // 0x1804c87ab: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v6728;

    // 0x1804c87c0: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6761;

    // 0x1804c87ff: mov qword ptr [rbx + rcx], r13
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6822;

    // 0x1804c8874: movzx eax, cl
    *(bytes<0>*)<sym> = t660;
    *(bytes<0>*)<sym> = t661;

    // 0x1804c887e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t662;
    *(uint8_t*)0x7fff001fee0e = t663;
    *(uint8_t*)0x7fff001fee0d = t664;
    *(uint8_t*)0x7fff001fee0c = t665;
    *(uint8_t*)0x7fff001fee0b = t666;
    *(uint8_t*)0x7fff001fee0a = t667;
    *(uint8_t*)0x7fff001fee09 = t668;
    *(uint64_t*)0x7fff001fee08 = v6995;

    // 0x1804c88a0: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v6835;

    // 0x1804c88ab: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7056;

    // 0x1804c8976: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x1804c8987: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804c899b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t669;
    *(uint8_t*)0x7fff001fee16 = t670;
    *(uint8_t*)0x7fff001fee15 = t671;
    *(uint8_t*)0x7fff001fee14 = t672;
    *(uint8_t*)0x7fff001fee13 = t673;
    *(uint8_t*)0x7fff001fee12 = t674;
    *(uint8_t*)0x7fff001fee11 = t675;
    *(uint64_t*)0x7fff001fee10 = v7393;

    // 0x1804c89a6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t669;
    *(uint8_t*)0x7fff001fee46 = t670;
    *(uint8_t*)0x7fff001fee45 = t671;
    *(uint8_t*)0x7fff001fee44 = t672;
    *(uint8_t*)0x7fff001fee43 = t673;
    *(uint8_t*)0x7fff001fee42 = t674;
    *(uint8_t*)0x7fff001fee41 = t675;
    *(uint64_t*)0x7fff001fee40 = v7393;

    // 0x1804c89aa: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t676;
    *(uint8_t*)0x7fff001fee4e = t677;
    *(uint8_t*)0x7fff001fee4d = t678;
    *(uint8_t*)0x7fff001fee4c = t679;
    *(uint8_t*)0x7fff001fee4b = t680;
    *(uint8_t*)0x7fff001fee4a = t681;
    *(uint8_t*)0x7fff001fee49 = t682;
    *(uint64_t*)0x7fff001fee48 = v7078;

    // 0x1804c89af: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t683;
    *(uint8_t*)0x7fff001fee7e = t684;
    *(uint8_t*)0x7fff001fee7d = t685;
    *(uint8_t*)0x7fff001fee7c = t686;
    *(uint8_t*)0x7fff001fee7b = t687;
    *(uint8_t*)0x7fff001fee7a = t688;
    *(uint8_t*)0x7fff001fee79 = t689;
    *(uint64_t*)0x7fff001fee78 = v7150;

    // 0x1804c89b4: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t690;
    *(uint8_t*)0x7fff001feebe = t691;
    *(uint8_t*)0x7fff001feebd = t692;
    *(uint8_t*)0x7fff001feebc = t693;
    *(uint8_t*)0x7fff001feebb = t694;
    *(uint8_t*)0x7fff001feeba = t695;
    *(uint8_t*)0x7fff001feeb9 = t696;
    *(uint64_t*)0x7fff001feeb8 = v7310;

    // 0x1804c89f3: and edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t697;

    // 0x1804c8a3f: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t698;
    *(uint8_t*)0x7fff001feec6 = t699;
    *(uint8_t*)0x7fff001feec5 = t700;
    *(uint8_t*)0x7fff001feec4 = t701;
    *(uint8_t*)0x7fff001feec3 = t702;
    *(uint8_t*)0x7fff001feec2 = t703;
    *(uint8_t*)0x7fff001feec1 = t704;
    *(uint64_t*)0x7fff001feec0 = v7634;

    // 0x1804c8ac1: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t705;
    *(uint8_t*)0x7fff001feee6 = t706;
    *(uint8_t*)0x7fff001feee5 = t707;
    *(uint8_t*)0x7fff001feee4 = t708;
    *(uint8_t*)0x7fff001feee3 = t709;
    *(uint8_t*)0x7fff001feee2 = t710;
    *(uint8_t*)0x7fff001feee1 = t711;
    *(uint64_t*)0x7fff001feee0 = v7775;

    // 0x1804c8afd: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t712;
    *(uint8_t*)0x7fff001feefe = t713;
    *(uint8_t*)0x7fff001feefd = t714;
    *(uint8_t*)0x7fff001feefc = t715;
    *(uint8_t*)0x7fff001feefb = t716;
    *(uint8_t*)0x7fff001feefa = t717;
    *(uint8_t*)0x7fff001feef9 = t718;
    *(uint64_t*)0x7fff001feef8 = v7846;

    // 0x1804c8b4b: mov qword ptr [r12 + 0xc0], rsi
    *(uint64_t*)0x7fff001fef00 = v7924;

    // 0x1804c8b7c: cmp qword ptr [rbp - 0xf0], 0
    *(bytes<0>*)<sym> = v6340;

    // 0x1804c8b87: mov ecx, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t637;

    // 0x1804c8b8a: and ecx, edx
    *(bytes<0>*)<sym> = t719;

    // 0x1804c8ba1: and edx, ecx
    *(bytes<0>*)<sym> = t720;

    // 0x1804c8bad: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t721;
    *(uint8_t*)0x7fff001fef0e = t722;
    *(uint8_t*)0x7fff001fef0d = t723;
    *(uint8_t*)0x7fff001fef0c = t724;
    *(uint8_t*)0x7fff001fef0b = t725;
    *(uint8_t*)0x7fff001fef0a = t726;
    *(uint8_t*)0x7fff001fef09 = t727;
    *(uint64_t*)0x7fff001fef08 = v8048;

    // 0x1804c8bde: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t728;
    *(uint8_t*)0x7fff001fef36 = t729;
    *(uint8_t*)0x7fff001fef35 = t730;
    *(uint8_t*)0x7fff001fef34 = t731;
    *(uint8_t*)0x7fff001fef33 = t732;
    *(uint8_t*)0x7fff001fef32 = t733;
    *(uint8_t*)0x7fff001fef31 = t734;
    *(uint64_t*)0x7fff001fef30 = v8113;

    // 0x1804c8c1b: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t735;
    *(uint8_t*)0x7fff001fef3e = t736;
    *(uint8_t*)0x7fff001fef3d = t737;
    *(uint8_t*)0x7fff001fef3c = t738;
    *(uint8_t*)0x7fff001fef3b = t739;
    *(uint8_t*)0x7fff001fef3a = t740;
    *(uint8_t*)0x7fff001fef39 = t741;
    *(uint64_t*)0x7fff001fef38 = v8177;

    // 0x1804c8c3a: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t742;
    *(uint8_t*)0x7fff001fef66 = t743;
    *(uint8_t*)0x7fff001fef65 = t744;
    *(uint8_t*)0x7fff001fef64 = t745;
    *(uint8_t*)0x7fff001fef63 = t746;
    *(uint8_t*)0x7fff001fef62 = t747;
    *(uint8_t*)0x7fff001fef61 = t748;
    *(uint64_t*)0x7fff001fef60 = v8226;

    // 0x1804c8c57: imul edx, edi, 0x1c2e3f9b
    *(bytes<0>*)<sym> = t749;

    // 0x1804c8cb3: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t750;
    *(uint8_t*)0x7fff001fefb6 = t751;
    *(uint8_t*)0x7fff001fefb5 = t752;
    *(uint8_t*)0x7fff001fefb4 = t753;
    *(uint8_t*)0x7fff001fefb3 = t754;
    *(uint8_t*)0x7fff001fefb2 = t755;
    *(uint8_t*)0x7fff001fefb1 = t756;
    *(uint64_t*)0x7fff001fefb0 = v8376;

    // 0x1804c8ccf: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t757;
    *(uint8_t*)0x7fff001fefbe = t758;
    *(uint8_t*)0x7fff001fefbd = t759;
    *(uint8_t*)0x7fff001fefbc = t760;
    *(uint8_t*)0x7fff001fefbb = t761;
    *(uint8_t*)0x7fff001fefba = t762;
    *(uint8_t*)0x7fff001fefb9 = t763;
    *(uint64_t*)0x7fff001fefb8 = v8411;

    // 0x1804c8d10: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8480;

    // 0x1804c8d50: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v8550;

    // 0x1804c8d8b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t764;
    *(uint8_t*)0x7fff001fefee = t765;
    *(uint8_t*)0x7fff001fefed = t766;
    *(uint8_t*)0x7fff001fefec = t767;
    *(uint8_t*)0x7fff001fefeb = t768;
    *(uint8_t*)0x7fff001fefea = t769;
    *(uint8_t*)0x7fff001fefe9 = t770;
    *(uint64_t*)0x7fff001fefe8 = v8605;

    // 0x180011a72: push r15
    *(uint8_t*)0x7fff001feff7 = t771;
    *(uint8_t*)0x7fff001feff6 = t772;
    *(uint8_t*)0x7fff001feff5 = t773;
    *(uint8_t*)0x7fff001feff4 = t774;
    *(uint8_t*)0x7fff001feff3 = t775;
    *(uint8_t*)0x7fff001feff2 = t776;
    *(uint8_t*)0x7fff001feff1 = t777;
    *(uint64_t*)0x7fff001feff0 = v8800;

    // 0x180011a74: push r14
    *(uint8_t*)0x7fff001fefef = t778;
    *(uint8_t*)0x7fff001fefee = t779;
    *(uint8_t*)0x7fff001fefed = t780;
    *(uint8_t*)0x7fff001fefec = t781;
    *(uint8_t*)0x7fff001fefeb = t782;
    *(uint8_t*)0x7fff001fefea = t783;
    *(uint8_t*)0x7fff001fefe9 = t784;
    *(uint64_t*)0x7fff001fefe8 = v8804;

    // 0x180011a76: push r13
    *(uint8_t*)0x7fff001fefe7 = t785;
    *(uint8_t*)0x7fff001fefe6 = t786;
    *(uint8_t*)0x7fff001fefe5 = t787;
    *(uint8_t*)0x7fff001fefe4 = t788;
    *(uint8_t*)0x7fff001fefe3 = t789;
    *(uint8_t*)0x7fff001fefe2 = t790;
    *(uint8_t*)0x7fff001fefe1 = t791;
    *(uint64_t*)0x7fff001fefe0 = v8824;

    // 0x180011a78: push r12
    *(uint8_t*)0x7fff001fefdf = t792;
    *(uint8_t*)0x7fff001fefde = t793;
    *(uint8_t*)0x7fff001fefdd = t794;
    *(uint8_t*)0x7fff001fefdc = t795;
    *(uint8_t*)0x7fff001fefdb = t796;
    *(uint8_t*)0x7fff001fefda = t797;
    *(uint8_t*)0x7fff001fefd9 = t798;
    *(uint64_t*)0x7fff001fefd8 = v8814;

    // 0x180011a7a: push rsi
    *(uint8_t*)0x7fff001fefd7 = t799;
    *(uint8_t*)0x7fff001fefd6 = t800;
    *(uint8_t*)0x7fff001fefd5 = t801;
    *(uint8_t*)0x7fff001fefd4 = t802;
    *(uint8_t*)0x7fff001fefd3 = t803;
    *(uint8_t*)0x7fff001fefd2 = t804;
    *(uint8_t*)0x7fff001fefd1 = t805;
    *(uint64_t*)0x7fff001fefd0 = v8820;

    // 0x180011a7b: push rdi
    *(uint8_t*)0x7fff001fefcf = t806;
    *(uint8_t*)0x7fff001fefce = t807;
    *(uint8_t*)0x7fff001fefcd = t808;
    *(uint8_t*)0x7fff001fefcc = t809;
    *(uint8_t*)0x7fff001fefcb = t810;
    *(uint8_t*)0x7fff001fefca = t811;
    *(uint8_t*)0x7fff001fefc9 = t812;
    *(uint64_t*)0x7fff001fefc8 = v8778;

    // 0x180011a7c: push rbp
    *(uint8_t*)0x7fff001fefc7 = t813;
    *(uint8_t*)0x7fff001fefc6 = t814;
    *(uint8_t*)0x7fff001fefc5 = t815;
    *(uint8_t*)0x7fff001fefc4 = t816;
    *(uint8_t*)0x7fff001fefc3 = t817;
    *(uint8_t*)0x7fff001fefc2 = t818;
    *(uint8_t*)0x7fff001fefc1 = t819;
    *(uint64_t*)0x7fff001fefc0 = v8834;

    // 0x180011a7d: push rbx
    *(uint8_t*)0x7fff001fefbf = t820;
    *(uint8_t*)0x7fff001fefbe = t821;
    *(uint8_t*)0x7fff001fefbd = t822;
    *(uint8_t*)0x7fff001fefbc = t823;
    *(uint8_t*)0x7fff001fefbb = t824;
    *(uint8_t*)0x7fff001fefba = t825;
    *(uint8_t*)0x7fff001fefb9 = t826;
    *(uint64_t*)0x7fff001fefb8 = v8812;

    // 0x180011ade: mov qword ptr [rsp + 0x40], r9
    *(uint8_t*)0x7fff001fefb7 = t827;
    *(uint8_t*)0x7fff001fefb6 = t828;
    *(uint8_t*)0x7fff001fefb5 = t829;
    *(uint8_t*)0x7fff001fefb4 = t830;
    *(uint8_t*)0x7fff001fefb3 = t831;
    *(uint8_t*)0x7fff001fefb2 = t832;
    *(uint8_t*)0x7fff001fefb1 = t833;
    *(uint64_t*)0x7fff001fefb0 = v8806;

    // 0x180011aff: cmp rbx, rcx
    *(bytes<0>*)<sym> = v8962;

    // 0x180011b02: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fefa7 = t834;
    *(uint8_t*)0x7fff001fefa6 = t835;
    *(uint8_t*)0x7fff001fefa5 = t836;
    *(uint8_t*)0x7fff001fefa4 = t837;
    *(uint8_t*)0x7fff001fefa3 = t838;
    *(uint8_t*)0x7fff001fefa2 = t839;
    *(uint8_t*)0x7fff001fefa1 = t840;
    *(uint64_t*)0x7fff001fefa0 = v8784;

    // 0x180011b07: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fef98 = v9062;

    // 0x180011c7d: mov qword ptr [r8 + 0x10], rdx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v9062;

    // 0x180011c8b: cmp rbp, rdi
    *(bytes<0>*)<sym> = t841;

    // 0x180011c9c: imul r12d, r15d
    *(bytes<0>*)<sym> = t842;

    // 0x180011ca0: xor eax, r12d
    *(bytes<0>*)<sym> = t843;

    // 0x180011cb1: call 0x180291f30
    *(uint64_t*)0x7fff001fef68 = 0x180011cb6;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x180011cbb: mov word ptr [rsi + rax*2], 0
    *(uint8_t*)0x1 = 0x0;
    *(uint8_t*)0x0 = 0x0;
    *(uint16_t*)0x0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t844;
    *(uint8_t*)0x7fff001fee4e = t845;
    *(uint8_t*)0x7fff001fee4d = t846;
    *(uint8_t*)0x7fff001fee4c = t847;
    *(uint8_t*)0x7fff001fee4b = t848;
    *(uint8_t*)0x7fff001fee4a = t849;
    *(uint8_t*)0x7fff001fee49 = t850;
    *(uint64_t*)0x7fff001fee48 = v9223;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t851;
    *(uint8_t*)0x7fff001fee36 = t852;
    *(uint8_t*)0x7fff001fee35 = t853;
    *(uint8_t*)0x7fff001fee34 = t854;
    *(uint8_t*)0x7fff001fee33 = t855;
    *(uint8_t*)0x7fff001fee32 = t856;
    *(uint8_t*)0x7fff001fee31 = t857;
    *(uint64_t*)0x7fff001fee30 = v9207;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9292;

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
    *(uint64_t*)0x7fff001fee78 = v9156;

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
    *(uint8_t*)0x7fff001fee2f = t858;
    *(uint8_t*)0x7fff001fee2e = t859;
    *(uint8_t*)0x7fff001fee2d = t860;
    *(uint8_t*)0x7fff001fee2c = t861;
    *(uint8_t*)0x7fff001fee2b = t862;
    *(uint8_t*)0x7fff001fee2a = t863;
    *(uint8_t*)0x7fff001fee29 = t864;
    *(uint64_t*)0x7fff001fee28 = v9306;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t865;
    *(uint8_t*)0x7fff001fee26 = t866;
    *(uint8_t*)0x7fff001fee25 = t867;
    *(uint8_t*)0x7fff001fee24 = t868;
    *(uint8_t*)0x7fff001fee23 = t869;
    *(uint8_t*)0x7fff001fee22 = t870;
    *(uint8_t*)0x7fff001fee21 = t871;
    *(uint64_t*)0x7fff001fee20 = v9217;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9417;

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
    *(uint8_t*)0x7fff001feebf = t872;
    *(uint8_t*)0x7fff001feebe = t873;
    *(uint8_t*)0x7fff001feebd = t874;
    *(uint8_t*)0x7fff001feebc = t875;
    *(uint8_t*)0x7fff001feebb = t876;
    *(uint8_t*)0x7fff001feeba = t877;
    *(uint8_t*)0x7fff001feeb9 = t878;
    *(uint64_t*)0x7fff001feeb8 = v9152;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t879;
    *(uint8_t*)0x7fff001feec6 = t880;
    *(uint8_t*)0x7fff001feec5 = t881;
    *(uint8_t*)0x7fff001feec4 = t882;
    *(uint8_t*)0x7fff001feec3 = t883;
    *(uint8_t*)0x7fff001feec2 = t884;
    *(uint8_t*)0x7fff001feec1 = t885;
    *(uint64_t*)0x7fff001feec0 = v9154;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0xcd;
    *(uint8_t*)0x7fff001feece = 0x44;
    *(uint8_t*)0x7fff001feecd = 0x19;
    *(uint8_t*)0x7fff001feecc = 0xf4;
    *(uint8_t*)0x7fff001feecb = 0x91;
    *(uint8_t*)0x7fff001feeca = 0x5f;
    *(uint8_t*)0x7fff001feec9 = 0x21;
    *(uint64_t*)0x7fff001feec8 = v8968;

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
    *(uint8_t*)0x7fff001feee7 = t886;
    *(uint8_t*)0x7fff001feee6 = t887;
    *(uint8_t*)0x7fff001feee5 = t888;
    *(uint8_t*)0x7fff001feee4 = t889;
    *(uint8_t*)0x7fff001feee3 = t890;
    *(uint8_t*)0x7fff001feee2 = t891;
    *(uint8_t*)0x7fff001feee1 = t892;
    *(uint64_t*)0x7fff001feee0 = v9238;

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
    *(uint8_t*)0x7fff001feeff = t893;
    *(uint8_t*)0x7fff001feefe = t894;
    *(uint8_t*)0x7fff001feefd = t895;
    *(uint8_t*)0x7fff001feefc = t896;
    *(uint8_t*)0x7fff001feefb = t897;
    *(uint8_t*)0x7fff001feefa = t898;
    *(uint8_t*)0x7fff001feef9 = t899;
    *(uint64_t*)0x7fff001feef8 = v9235;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t900;
    *(uint8_t*)0x7fff001fee36 = t901;
    *(uint8_t*)0x7fff001fee35 = t902;
    *(uint8_t*)0x7fff001fee34 = t903;
    *(uint8_t*)0x7fff001fee33 = t904;
    *(uint8_t*)0x7fff001fee32 = t905;
    *(uint8_t*)0x7fff001fee31 = t906;
    *(uint64_t*)0x7fff001fee30 = v9433;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9581;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v9186;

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
    *(uint8_t*)0x7fff001fef37 = t907;
    *(uint8_t*)0x7fff001fef36 = t908;
    *(uint8_t*)0x7fff001fef35 = t909;
    *(uint8_t*)0x7fff001fef34 = t910;
    *(uint8_t*)0x7fff001fef33 = t911;
    *(uint8_t*)0x7fff001fef32 = t912;
    *(uint8_t*)0x7fff001fef31 = t913;
    *(uint64_t*)0x7fff001fef30 = v9430;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t914;
    *(uint8_t*)0x7fff001fef3e = t915;
    *(uint8_t*)0x7fff001fef3d = t916;
    *(uint8_t*)0x7fff001fef3c = t917;
    *(uint8_t*)0x7fff001fef3b = t918;
    *(uint8_t*)0x7fff001fef3a = t919;
    *(uint8_t*)0x7fff001fef39 = t920;
    *(uint64_t*)0x7fff001fef38 = v9229;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t921;
    *(uint8_t*)0x7fff001fef66 = t922;
    *(uint8_t*)0x7fff001fef65 = t923;
    *(uint8_t*)0x7fff001fef64 = t924;
    *(uint8_t*)0x7fff001fef63 = t925;
    *(uint8_t*)0x7fff001fef62 = t926;
    *(uint8_t*)0x7fff001fef61 = t927;
    *(uint64_t*)0x7fff001fef60 = v9226;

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
    *(uint8_t*)0x7fff001fef7f = t928;
    *(uint8_t*)0x7fff001fef7e = t929;
    *(uint8_t*)0x7fff001fef7d = t930;
    *(uint8_t*)0x7fff001fef7c = t931;
    *(uint8_t*)0x7fff001fef7b = t932;
    *(uint8_t*)0x7fff001fef7a = t933;
    *(uint8_t*)0x7fff001fef79 = t934;
    *(uint64_t*)0x7fff001fef78 = v9232;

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
    *(uint8_t*)0x7fff001fefb7 = t935;
    *(uint8_t*)0x7fff001fefb6 = t936;
    *(uint8_t*)0x7fff001fefb5 = t937;
    *(uint8_t*)0x7fff001fefb4 = t938;
    *(uint8_t*)0x7fff001fefb3 = t939;
    *(uint8_t*)0x7fff001fefb2 = t940;
    *(uint8_t*)0x7fff001fefb1 = t941;
    *(uint64_t*)0x7fff001fefb0 = v9594;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t942;
    *(uint8_t*)0x7fff001fefbe = t943;
    *(uint8_t*)0x7fff001fefbd = t944;
    *(uint8_t*)0x7fff001fefbc = t945;
    *(uint8_t*)0x7fff001fefbb = t946;
    *(uint8_t*)0x7fff001fefba = t947;
    *(uint8_t*)0x7fff001fefb9 = t948;
    *(uint64_t*)0x7fff001fefb8 = v9220;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9172;

    // 0x18040894e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9860;

    // 0x1816d8e88: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9893;

    // 0x1816d8e99: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9914;

    // 0x181322b60: push rbp
    *(uint8_t*)0x7fff001fee37 = t942;
    *(uint8_t*)0x7fff001fee36 = t943;
    *(uint8_t*)0x7fff001fee35 = t944;
    *(uint8_t*)0x7fff001fee34 = t945;
    *(uint8_t*)0x7fff001fee33 = t946;
    *(uint8_t*)0x7fff001fee32 = t947;
    *(uint8_t*)0x7fff001fee31 = t948;
    *(uint64_t*)0x7fff001fee30 = v9220;

    // 0x181322b8a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4fb0504de4b3ad55;

    // 0x181322b8d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x181322b9d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4fb0504de4b3ad56;

    // 0x181322ba7: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10012;

    // 0x181322bc2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x2;
    *(uint64_t*)0x7fff001fee20 = v10040;

    // 0x181322c90: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10192;

    // 0x181322d0b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfca675b0053d375;

    // 0x181322d1f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v10446;

    // 0x181322d2d: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd6;
    *(uint8_t*)0x7fff001fedee = 0xc4;
    *(uint8_t*)0x7fff001feded = 0xda;
    *(uint8_t*)0x7fff001fedec = 0x3;
    *(uint8_t*)0x7fff001fedeb = 0xba;
    *(uint8_t*)0x7fff001fedea = 0x25;
    *(uint8_t*)0x7fff001fede9 = 0x6a;
    *(uint64_t*)0x7fff001fede8 = v9979;

    // 0x181322d77: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t949;
    *(uint8_t*)0x7fff001fedbe = t950;
    *(uint8_t*)0x7fff001fedbd = t951;
    *(uint8_t*)0x7fff001fedbc = t952;
    *(uint8_t*)0x7fff001fedbb = t953;
    *(uint8_t*)0x7fff001fedba = t954;
    *(uint8_t*)0x7fff001fedb9 = t955;
    *(uint64_t*)0x7fff001fedb8 = v10546;

    // 0x181322d80: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x7f;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v10564;

    // 0x181322d8c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t956;
    *(uint8_t*)0x7fff001fedb6 = t957;
    *(uint8_t*)0x7fff001fedb5 = t958;
    *(uint8_t*)0x7fff001fedb4 = t959;
    *(uint8_t*)0x7fff001fedb3 = t960;
    *(uint8_t*)0x7fff001fedb2 = t961;
    *(uint8_t*)0x7fff001fedb1 = t962;
    *(uint64_t*)0x7fff001fedb0 = v10577;

    // 0x181322d98: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t963;
    *(uint8_t*)0x7fff001fedae = t964;
    *(uint8_t*)0x7fff001fedad = t965;
    *(uint8_t*)0x7fff001fedac = t966;
    *(uint8_t*)0x7fff001fedab = t967;
    *(uint8_t*)0x7fff001fedaa = t968;
    *(uint8_t*)0x7fff001feda9 = t969;
    *(uint64_t*)0x7fff001feda8 = v10590;

    // 0x181322da7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t970;
    *(uint8_t*)0x7fff001fee16 = t971;
    *(uint8_t*)0x7fff001fee15 = t972;
    *(uint8_t*)0x7fff001fee14 = t973;
    *(uint8_t*)0x7fff001fee13 = t974;
    *(uint8_t*)0x7fff001fee12 = t975;
    *(uint8_t*)0x7fff001fee11 = t976;
    *(uint64_t*)0x7fff001fee10 = v10603;

    // 0x181322db3: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x80;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0x1f;
    *(uint64_t*)0x7fff001feda0 = v10616;

    // 0x181322dc2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t977;
    *(uint8_t*)0x7fff001fed8e = t978;
    *(uint8_t*)0x7fff001fed8d = t979;
    *(uint8_t*)0x7fff001fed8c = t980;
    *(uint8_t*)0x7fff001fed8b = t981;
    *(uint8_t*)0x7fff001fed8a = t982;
    *(uint8_t*)0x7fff001fed89 = t983;
    *(uint64_t*)0x7fff001fed88 = v10629;

    // 0x181322df7: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0xeb;
    *(uint8_t*)0x7fff001fee0e = 0xd4;
    *(uint8_t*)0x7fff001fee0d = 0xc7;
    *(uint8_t*)0x7fff001fee0c = 0x75;
    *(uint8_t*)0x7fff001fee0b = 0xbb;
    *(uint8_t*)0x7fff001fee0a = 0x79;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10684;

    // 0x181322e02: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x181322e09: cmp r9, rax
    *(bytes<0>*)<sym> = v10677;

    // 0x181322f31: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11105;

    // 0x181322f69: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t984;
    *(uint8_t*)0x7fff001fedc6 = t985;
    *(uint8_t*)0x7fff001fedc5 = t986;
    *(uint8_t*)0x7fff001fedc4 = t987;
    *(uint8_t*)0x7fff001fedc3 = t988;
    *(uint8_t*)0x7fff001fedc2 = t989;
    *(uint8_t*)0x7fff001fedc1 = t990;
    *(uint64_t*)0x7fff001fedc0 = v11169;

    // 0x181322f78: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t991;
    *(uint8_t*)0x7fff001fee16 = t992;
    *(uint8_t*)0x7fff001fee15 = t993;
    *(uint8_t*)0x7fff001fee14 = t994;
    *(uint8_t*)0x7fff001fee13 = t995;
    *(uint8_t*)0x7fff001fee12 = t996;
    *(uint8_t*)0x7fff001fee11 = t997;
    *(uint64_t*)0x7fff001fee10 = v11188;

    // 0x181322f86: mov qword ptr [rdx + rsi], rax
    *(uint8_t*)0x7fff001ff02f = t998;
    *(uint8_t*)0x7fff001ff02e = t999;
    *(uint8_t*)0x7fff001ff02d = t1000;
    *(uint8_t*)0x7fff001ff02c = t1001;
    *(uint8_t*)0x7fff001ff02b = t1002;
    *(uint8_t*)0x7fff001ff02a = t1003;
    *(uint8_t*)0x7fff001ff029 = t1004;
    *(uint64_t*)0x7fff001ff028 = v11213;

    // 0x181322fbb: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x40000000;

    // 0x181322fc8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6f35bcb3f3498ccf;

    // 0x181322fcb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181322fdb: cmp r15, rax
    *(bytes<0>*)<sym> = 0x6f35bcb3f3498cd0;

    // 0x18132304c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1005;
    *(uint8_t*)0x7fff001fedfe = t1006;
    *(uint8_t*)0x7fff001fedfd = t1007;
    *(uint8_t*)0x7fff001fedfc = t1008;
    *(uint8_t*)0x7fff001fedfb = t1009;
    *(uint8_t*)0x7fff001fedfa = t1010;
    *(uint8_t*)0x7fff001fedf9 = t1011;
    *(uint64_t*)0x7fff001fedf8 = v11433;

    // 0x18132308f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t1012;
    *(uint8_t*)0x7fff001fedf6 = t1013;
    *(uint8_t*)0x7fff001fedf5 = t1014;
    *(uint8_t*)0x7fff001fedf4 = t1015;
    *(uint8_t*)0x7fff001fedf3 = t1016;
    *(uint8_t*)0x7fff001fedf2 = t1017;
    *(uint8_t*)0x7fff001fedf1 = t1018;
    *(uint64_t*)0x7fff001fedf0 = v11513;

    // 0x1813230dc: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11615;

    // 0x181323135: and edi, ebx
    *(bytes<0>*)<sym> = t1019;

    // 0x181323137: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t1020;
    *(uint8_t*)0x7fff001fede6 = t1021;
    *(uint8_t*)0x7fff001fede5 = t1022;
    *(uint8_t*)0x7fff001fede4 = t1023;
    *(uint8_t*)0x7fff001fede3 = t1024;
    *(uint8_t*)0x7fff001fede2 = t1025;
    *(uint8_t*)0x7fff001fede1 = t1026;
    *(uint64_t*)0x7fff001fede0 = v11733;

    // 0x1813231a4: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t1027;
    *(uint8_t*)0x7fff001fee1e = t1028;
    *(uint8_t*)0x7fff001fee1d = t1029;
    *(uint8_t*)0x7fff001fee1c = t1030;
    *(uint8_t*)0x7fff001fee1b = t1031;
    *(uint8_t*)0x7fff001fee1a = t1032;
    *(uint8_t*)0x7fff001fee19 = t1033;
    *(uint64_t*)0x7fff001fee18 = v11886;

    // 0x181323280: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t1034;
    *(uint8_t*)0x7fff001fee46 = t1035;
    *(uint8_t*)0x7fff001fee45 = t1036;
    *(uint8_t*)0x7fff001fee44 = t1037;
    *(uint8_t*)0x7fff001fee43 = t1038;
    *(uint8_t*)0x7fff001fee42 = t1039;
    *(uint8_t*)0x7fff001fee41 = t1040;
    *(uint64_t*)0x7fff001fee40 = v12151;

    // 0x181323284: mov qword ptr [r12 + 0x38], r11
    *(uint8_t*)0x7fff001fee7f = t1041;
    *(uint8_t*)0x7fff001fee7e = t1042;
    *(uint8_t*)0x7fff001fee7d = t1043;
    *(uint8_t*)0x7fff001fee7c = t1044;
    *(uint8_t*)0x7fff001fee7b = t1045;
    *(uint8_t*)0x7fff001fee7a = t1046;
    *(uint8_t*)0x7fff001fee79 = t1047;
    *(uint64_t*)0x7fff001fee78 = v11973;

    // 0x181323289: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t1048;
    *(uint8_t*)0x7fff001feebe = t1049;
    *(uint8_t*)0x7fff001feebd = t1050;
    *(uint8_t*)0x7fff001feebc = t1051;
    *(uint8_t*)0x7fff001feebb = t1052;
    *(uint8_t*)0x7fff001feeba = t1053;
    *(uint8_t*)0x7fff001feeb9 = t1054;
    *(uint64_t*)0x7fff001feeb8 = v12014;

    // 0x18132328e: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t1055;
    *(uint8_t*)0x7fff001feec6 = t1056;
    *(uint8_t*)0x7fff001feec5 = t1057;
    *(uint8_t*)0x7fff001feec4 = t1058;
    *(uint8_t*)0x7fff001feec3 = t1059;
    *(uint8_t*)0x7fff001feec2 = t1060;
    *(uint8_t*)0x7fff001feec1 = t1061;
    *(uint64_t*)0x7fff001feec0 = v12036;

    // 0x181323296: mov qword ptr [r12 + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t1062;
    *(uint8_t*)0x7fff001feee6 = t1063;
    *(uint8_t*)0x7fff001feee5 = t1064;
    *(uint8_t*)0x7fff001feee4 = t1065;
    *(uint8_t*)0x7fff001feee3 = t1066;
    *(uint8_t*)0x7fff001feee2 = t1067;
    *(uint8_t*)0x7fff001feee1 = t1068;
    *(uint64_t*)0x7fff001feee0 = v12075;

    // 0x18132329e: mov qword ptr [r12 + 0xc8], rax
    *(uint64_t*)0x7fff001fef08 = v12116;

    // 0x18132333c: movzx eax, al
    *(bytes<0>*)<sym> = t1069;
    *(bytes<0>*)<sym> = t1070;

    // 0x181323362: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t1071;
    *(uint8_t*)0x7fff001fefbe = t1072;
    *(uint8_t*)0x7fff001fefbd = t1073;
    *(uint8_t*)0x7fff001fefbc = t1074;
    *(uint8_t*)0x7fff001fefbb = t1075;
    *(uint8_t*)0x7fff001fefba = t1076;
    *(uint8_t*)0x7fff001fefb9 = t1077;
    *(uint64_t*)0x7fff001fefb8 = v12378;

    // 0x18132337a: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1078;
    *(uint8_t*)0x7fff001fefde = t1079;
    *(uint8_t*)0x7fff001fefdd = t1080;
    *(uint8_t*)0x7fff001fefdc = t1081;
    *(uint8_t*)0x7fff001fefdb = t1082;
    *(uint8_t*)0x7fff001fefda = t1083;
    *(uint8_t*)0x7fff001fefd9 = t1084;
    *(uint64_t*)0x7fff001fefd8 = v12403;

    // 0x18132339f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1085;
    *(uint8_t*)0x7fff001fefe6 = t1086;
    *(uint8_t*)0x7fff001fefe5 = t1087;
    *(uint8_t*)0x7fff001fefe4 = t1088;
    *(uint8_t*)0x7fff001fefe3 = t1089;
    *(uint8_t*)0x7fff001fefe2 = t1090;
    *(uint8_t*)0x7fff001fefe1 = t1091;
    *(uint64_t*)0x7fff001fefe0 = v12452;

    // 0x1803fdeec: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xde;
    *(uint64_t*)0x7fff001fee38 = 0x1803fdef1;

    // 0x1803fdef9: call 0x18019c835
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x1803fdefe;

    // 0x18019c835: push r15
    *(uint8_t*)0x7fff001feff7 = t1092;
    *(uint8_t*)0x7fff001feff6 = t1093;
    *(uint8_t*)0x7fff001feff5 = t1094;
    *(uint8_t*)0x7fff001feff4 = t1095;
    *(uint8_t*)0x7fff001feff3 = t1096;
    *(uint8_t*)0x7fff001feff2 = t1097;
    *(uint8_t*)0x7fff001feff1 = t1098;
    *(uint64_t*)0x7fff001feff0 = v12553;

    // 0x18019c837: push r14
    *(uint8_t*)0x7fff001fefef = t1099;
    *(uint8_t*)0x7fff001fefee = t1100;
    *(uint8_t*)0x7fff001fefed = t1101;
    *(uint8_t*)0x7fff001fefec = t1102;
    *(uint8_t*)0x7fff001fefeb = t1103;
    *(uint8_t*)0x7fff001fefea = t1104;
    *(uint8_t*)0x7fff001fefe9 = t1105;
    *(uint64_t*)0x7fff001fefe8 = v12557;

    // 0x18019c839: push r13
    *(uint8_t*)0x7fff001fefe7 = t1106;
    *(uint8_t*)0x7fff001fefe6 = t1107;
    *(uint8_t*)0x7fff001fefe5 = t1108;
    *(uint8_t*)0x7fff001fefe4 = t1109;
    *(uint8_t*)0x7fff001fefe3 = t1110;
    *(uint8_t*)0x7fff001fefe2 = t1111;
    *(uint8_t*)0x7fff001fefe1 = t1112;
    *(uint64_t*)0x7fff001fefe0 = v12577;

    // 0x18019c83b: push r12
    *(uint8_t*)0x7fff001fefdf = t1113;
    *(uint8_t*)0x7fff001fefde = t1114;
    *(uint8_t*)0x7fff001fefdd = t1115;
    *(uint8_t*)0x7fff001fefdc = t1116;
    *(uint8_t*)0x7fff001fefdb = t1117;
    *(uint8_t*)0x7fff001fefda = t1118;
    *(uint8_t*)0x7fff001fefd9 = t1119;
    *(uint64_t*)0x7fff001fefd8 = v12567;

    // 0x18019c83d: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1120;
    *(uint8_t*)0x7fff001fefd6 = t1121;
    *(uint8_t*)0x7fff001fefd5 = t1122;
    *(uint8_t*)0x7fff001fefd4 = t1123;
    *(uint8_t*)0x7fff001fefd3 = t1124;
    *(uint8_t*)0x7fff001fefd2 = t1125;
    *(uint8_t*)0x7fff001fefd1 = t1126;
    *(uint64_t*)0x7fff001fefd0 = v12573;

    // 0x18019c83e: push rdi
    *(uint8_t*)0x7fff001fefcf = t1127;
    *(uint8_t*)0x7fff001fefce = t1128;
    *(uint8_t*)0x7fff001fefcd = t1129;
    *(uint8_t*)0x7fff001fefcc = t1130;
    *(uint8_t*)0x7fff001fefcb = t1131;
    *(uint8_t*)0x7fff001fefca = t1132;
    *(uint8_t*)0x7fff001fefc9 = t1133;
    *(uint64_t*)0x7fff001fefc8 = v12531;

    // 0x18019c83f: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1134;
    *(uint8_t*)0x7fff001fefc6 = t1135;
    *(uint8_t*)0x7fff001fefc5 = t1136;
    *(uint8_t*)0x7fff001fefc4 = t1137;
    *(uint8_t*)0x7fff001fefc3 = t1138;
    *(uint8_t*)0x7fff001fefc2 = t1139;
    *(uint8_t*)0x7fff001fefc1 = t1140;
    *(uint64_t*)0x7fff001fefc0 = v12587;

    // 0x18019c840: push rbx
    *(uint8_t*)0x7fff001fefbf = t1141;
    *(uint8_t*)0x7fff001fefbe = t1142;
    *(uint8_t*)0x7fff001fefbd = t1143;
    *(uint8_t*)0x7fff001fefbc = t1144;
    *(uint8_t*)0x7fff001fefbb = t1145;
    *(uint8_t*)0x7fff001fefba = t1146;
    *(uint8_t*)0x7fff001fefb9 = t1147;
    *(uint64_t*)0x7fff001fefb8 = v12565;

    // 0x18019c848: mov dword ptr [rsp + 0x34], r9d
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x2;
    *(uint32_t*)0x7fff001fef44 = 0x2;

    // 0x18019c850: mov edi, ecx
    *(bytes<0>*)<sym> = t1148;

    // 0x18019c88c: mov ecx, esi
    *(bytes<0>*)<sym> = t1149;

    // 0x18019c88e: shl ecx, 5
    *(bytes<0>*)<sym> = t1150;

    // 0x18019c891: sub ecx, esi
    *(bytes<0>*)<sym> = t1151;

    // 0x18019c893: sub ecx, esi
    *(bytes<0>*)<sym> = t1152;

    // 0x18019c89a: shr eax, cl
    *(bytes<0>*)<sym> = t1153;

    // 0x18019c89c: mov qword ptr [rsp + 0x50], 0
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = 0x0;

    // 0x18019c8a5: imul edx, esi, 0x14781104
    *(bytes<0>*)<sym> = t1154;

    // 0x18019c8ab: xor edx, 0x4142be84
    *(bytes<0>*)<sym> = t1155;

    // 0x18019c8b1: imul r8d, esi, 0x2f3e9400
    *(bytes<0>*)<sym> = t1156;

    // 0x18019c8b8: xor r8d, 0xe4feb404
    *(bytes<0>*)<sym> = t1157;

    // 0x18019c8bf: and r8d, eax
    *(bytes<0>*)<sym> = t1158;

    // 0x18019c8c5: and r9d, edx
    *(bytes<0>*)<sym> = t1159;

    // 0x18019c8c8: imul ecx, esi, -0x42
    *(bytes<0>*)<sym> = t1160;

    // 0x18019c8d1: shr r10d, cl
    *(bytes<0>*)<sym> = t1161;

    // 0x18019c8d4: imul r11d, esi, 0xaf7c6fc3
    *(bytes<0>*)<sym> = t1162;

    // 0x18019c8db: xor r11d, 0x157fa9f3
    *(bytes<0>*)<sym> = t1163;

    // 0x18019c8e2: imul eax, esi, 0x124bd7cd
    *(bytes<0>*)<sym> = t1164;

    // 0x18019c8e8: xor eax, 0x78204004
    *(bytes<0>*)<sym> = t1165;

    // 0x18019c8f1: shr ebx, cl
    *(bytes<0>*)<sym> = t1166;

    // 0x18019c8f3: and r11d, r10d
    *(bytes<0>*)<sym> = t1167;

    // 0x18019c8f6: or r11d, r9d
    *(bytes<0>*)<sym> = t1168;

    // 0x18019c8f9: imul ecx, esi, 0x136707fe
    *(bytes<0>*)<sym> = t1169;

    // 0x18019c8ff: xor ecx, 0x4da8ed2e
    *(bytes<0>*)<sym> = t1170;

    // 0x18019c905: and ecx, ebx
    *(bytes<0>*)<sym> = t1171;

    // 0x18019c907: or r8d, ecx
    *(bytes<0>*)<sym> = t1172;

    // 0x18019c90a: imul r14d, esi, 0xbf1f52f6
    *(bytes<0>*)<sym> = t1173;

    // 0x18019c911: xor r14d, 0x43951ce6
    *(bytes<0>*)<sym> = t1174;

    // 0x18019c918: and r14d, edi
    *(bytes<0>*)<sym> = t1175;

    // 0x18019c91b: imul ecx, esi, 0x6d
    *(bytes<0>*)<sym> = t1176;

    // 0x18019c923: shr r9d, cl
    *(bytes<0>*)<sym> = t1177;

    // 0x18019c926: mov dword ptr [rsp + 0x28], r9d
    *(uint8_t*)0x7fff001fef3b = t1178;
    *(uint8_t*)0x7fff001fef3a = t1179;
    *(uint8_t*)0x7fff001fef39 = t1180;
    *(uint32_t*)0x7fff001fef38 = v13028;

    // 0x18019c92b: or r8d, r11d
    *(bytes<0>*)<sym> = t1181;

    // 0x18019c92e: imul ecx, esi, 0x7c
    *(bytes<0>*)<sym> = t1182;

    // 0x18019c934: shr r14d, cl
    *(bytes<0>*)<sym> = t1183;

    // 0x18019c937: or r14d, r8d
    *(bytes<0>*)<sym> = t1184;

    // 0x18019c93a: xor r14d, edx
    *(bytes<0>*)<sym> = t1185;

    // 0x18019c93d: imul ecx, esi, 0x52a6c610
    *(bytes<0>*)<sym> = t1186;

    // 0x18019c943: xor ecx, 0xb4584c90
    *(bytes<0>*)<sym> = t1187;

    // 0x18019c949: mov dword ptr [rsp + 0x30], edi
    *(uint8_t*)0x7fff001fef43 = t1188;
    *(uint8_t*)0x7fff001fef42 = t1189;
    *(uint8_t*)0x7fff001fef41 = t1190;
    *(uint32_t*)0x7fff001fef40 = v12722;

    // 0x18019c94d: test edi, ecx
    *(bytes<0>*)<sym> = t1191;

    // 0x18019c951: imul ecx, esi, 0xaa75403a
    *(bytes<0>*)<sym> = t1192;

    // 0x18019c957: xor ecx, 0x431f71ca
    *(bytes<0>*)<sym> = t1193;

    // 0x18019c95d: test ebp, ecx
    *(bytes<0>*)<sym> = t1194;

    // 0x18019c961: imul eax, esi, 0x89f94019
    *(bytes<0>*)<sym> = t1195;

    // 0x18019c967: xor eax, 0xd01cd741
    *(bytes<0>*)<sym> = t1196;

    // 0x18019c979: or r14d, eax
    *(bytes<0>*)<sym> = t1197;

    // 0x18019ca0f: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef4f = t1198;
    *(uint8_t*)0x7fff001fef4e = t1199;
    *(uint8_t*)0x7fff001fef4d = t1200;
    *(uint8_t*)0x7fff001fef4c = t1201;
    *(uint8_t*)0x7fff001fef4b = t1202;
    *(uint8_t*)0x7fff001fef4a = t1203;
    *(uint8_t*)0x7fff001fef49 = t1204;
    *(uint64_t*)0x7fff001fef48 = v13201;

    // 0x18019ca47: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fef57 = t1205;
    *(uint8_t*)0x7fff001fef56 = t1206;
    *(uint8_t*)0x7fff001fef55 = t1207;
    *(uint8_t*)0x7fff001fef54 = t1208;
    *(uint8_t*)0x7fff001fef53 = t1209;
    *(uint8_t*)0x7fff001fef52 = t1210;
    *(uint8_t*)0x7fff001fef51 = t1211;
    *(uint64_t*)0x7fff001fef50 = v13252;

    // 0x18019ca52: call rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x19;
    *(uint8_t*)0x7fff001fef09 = 0xca;
    *(uint64_t*)0x7fff001fef08 = 0x18019ca54;

    // 0xb854ebd74272d141: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1212;
    *(uint8_t*)0xb854ebd74272d141 = t1212;

    // 0xb854ebd74272d143: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1213;
    *(uint8_t*)0xb854ebd74272d141 = t1213;

    // 0xb854ebd74272d145: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1214;
    *(uint8_t*)0xb854ebd74272d141 = t1214;

    // 0xb854ebd74272d147: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1215;
    *(uint8_t*)0xb854ebd74272d141 = t1215;

    // 0xb854ebd74272d149: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1216;
    *(uint8_t*)0xb854ebd74272d141 = t1216;

    // 0xb854ebd74272d14b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1217;
    *(uint8_t*)0xb854ebd74272d141 = t1217;

    // 0xb854ebd74272d14d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1218;
    *(uint8_t*)0xb854ebd74272d141 = t1218;

    // 0xb854ebd74272d14f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1219;
    *(uint8_t*)0xb854ebd74272d141 = t1219;

    // 0xb854ebd74272d151: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1220;
    *(uint8_t*)0xb854ebd74272d141 = t1220;

    // 0xb854ebd74272d153: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1221;
    *(uint8_t*)0xb854ebd74272d141 = t1221;

    // 0xb854ebd74272d155: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1222;
    *(uint8_t*)0xb854ebd74272d141 = t1222;

    // 0xb854ebd74272d157: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1223;
    *(uint8_t*)0xb854ebd74272d141 = t1223;

    // 0xb854ebd74272d159: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1224;
    *(uint8_t*)0xb854ebd74272d141 = t1224;

    // 0xb854ebd74272d15b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1225;
    *(uint8_t*)0xb854ebd74272d141 = t1225;

    // 0xb854ebd74272d15d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1226;
    *(uint8_t*)0xb854ebd74272d141 = t1226;

    // 0xb854ebd74272d15f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1227;
    *(uint8_t*)0xb854ebd74272d141 = t1227;

    // 0xb854ebd74272d161: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1228;
    *(uint8_t*)0xb854ebd74272d141 = t1228;

    // 0xb854ebd74272d163: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1229;
    *(uint8_t*)0xb854ebd74272d141 = t1229;

    // 0xb854ebd74272d165: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1230;
    *(uint8_t*)0xb854ebd74272d141 = t1230;

    // 0xb854ebd74272d167: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1231;
    *(uint8_t*)0xb854ebd74272d141 = t1231;

    // 0xb854ebd74272d169: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1232;
    *(uint8_t*)0xb854ebd74272d141 = t1232;

    // 0xb854ebd74272d16b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1233;
    *(uint8_t*)0xb854ebd74272d141 = t1233;

    // 0xb854ebd74272d16d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1234;
    *(uint8_t*)0xb854ebd74272d141 = t1234;

    // 0xb854ebd74272d16f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1235;
    *(uint8_t*)0xb854ebd74272d141 = t1235;

    // 0xb854ebd74272d171: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1236;
    *(uint8_t*)0xb854ebd74272d141 = t1236;

    // 0xb854ebd74272d173: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1237;
    *(uint8_t*)0xb854ebd74272d141 = t1237;

    // 0xb854ebd74272d175: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1238;
    *(uint8_t*)0xb854ebd74272d141 = t1238;

    // 0xb854ebd74272d177: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1239;
    *(uint8_t*)0xb854ebd74272d141 = t1239;

    // 0xb854ebd74272d179: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1240;
    *(uint8_t*)0xb854ebd74272d141 = t1240;

    // 0xb854ebd74272d17b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1241;
    *(uint8_t*)0xb854ebd74272d141 = t1241;

    // 0xb854ebd74272d17d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1242;
    *(uint8_t*)0xb854ebd74272d141 = t1242;

    // 0xb854ebd74272d17f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1243;
    *(uint8_t*)0xb854ebd74272d141 = t1243;

    // 0xb854ebd74272d181: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1244;
    *(uint8_t*)0xb854ebd74272d141 = t1244;

    // 0xb854ebd74272d183: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1245;
    *(uint8_t*)0xb854ebd74272d141 = t1245;

    // 0xb854ebd74272d185: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1246;
    *(uint8_t*)0xb854ebd74272d141 = t1246;

    // 0xb854ebd74272d187: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1247;
    *(uint8_t*)0xb854ebd74272d141 = t1247;

    // 0xb854ebd74272d189: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1248;
    *(uint8_t*)0xb854ebd74272d141 = t1248;

    // 0xb854ebd74272d18b: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1249;
    *(uint8_t*)0xb854ebd74272d141 = t1249;

    // 0xb854ebd74272d18d: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1250;
    *(uint8_t*)0xb854ebd74272d141 = t1250;

    // 0xb854ebd74272d18f: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1251;
    *(uint8_t*)0xb854ebd74272d141 = t1251;

    // 0xb854ebd74272d191: add byte ptr [rax], al
    *(uint8_t*)0xb854ebd74272d141 = t1252;
    *(uint8_t*)0xb854ebd74272d141 = t1252;
```
