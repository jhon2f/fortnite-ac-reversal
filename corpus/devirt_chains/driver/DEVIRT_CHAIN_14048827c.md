# Devirtualized pseudocode — chain driver_14048827c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048827c` |
| seed | `0x4bdf89376b703d8a` |
| insns_emulated | `3785` |
| expected_insns | `1129` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x88601ab30712a957` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1049 |
| raw mem_writes | 6609 |
| stmts after lifting | 2554 |
| constant-only writes before fold | 1282 |
| constant-only writes after fold  | 1282 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 711 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x88601ab307129513
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x88601ab30712a959
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v3098), 0x0)
    t2 = concat(extract<63:8>(v3098), 0x1)
    t3 = (v4730 ^ v4726)
    t4 = (v4732 * v4726)
    t5 = (v4743 >> 0x3c)
    t6 = (v4752 >> 0x20)
    t7 = (v4754 >> (zext<64>(extract<7:0>(v4745)) & 0x3f))
    t8 = (v4770 ^ v4768)
    t9 = (v4772 * v4768)
   t10 = (v4783 >> 0x3c)
   t11 = (v4792 >> 0x20)
   t12 = (v4794 >> (zext<64>(extract<7:0>(v4785)) & 0x3f))
   t13 = (v4761 ^ v4739)
   t14 = (v4808 * v4726)
   t15 = (v4801 ^ v4779)
   t16 = (v4819 * v4768)
   t17 = (v4826 ^ v4815)
   t18 = (v4837 + v4830)
   t19 = (v4849 ^ v4847)
   t20 = (v4851 * v4847)
   t21 = (v4862 >> 0x3c)
   t22 = (v4871 >> 0x20)
   t23 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t24 = (v4880 ^ v4858)
   t25 = (v4887 * v4847)
   t26 = (v4894 ^ v4815)
   t27 = (v4905 ^ v4898)
   t28 = (v4916 ^ v4914)
   t29 = (v4918 * v4914)
   t30 = (v4929 >> 0x3c)
   t31 = (v4938 >> 0x20)
   t32 = (v4940 >> (zext<64>(extract<7:0>(v4931)) & 0x3f))
   t33 = (v4947 ^ v4925)
   t34 = (v4954 * v4914)
   t35 = (v4961 ^ v4815)
   t36 = (v4972 ^ v4965)
   t37 = (v4974 | v4907)
   t38 = concat(0x0, ((v4993 == 1) ? 0x1 : 0x0))
   t39 = (v4728 ^ v4997)
   t40 = (v4999 * v4997)
   t41 = (v5010 >> 0x3c)
   t42 = (v5019 >> 0x20)
   t43 = (v5021 >> (zext<64>(extract<7:0>(v5012)) & 0x3f))
   t44 = (v5028 ^ v5006)
   t45 = (v5035 * v4997)
   t46 = (v5042 ^ v4815)
   t47 = concat(0x0, ((v5061 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v5152)
   t49 = (v5153 * v4839)
   t50 = -(v5390)
   t51 = (v5413 - v5164)
   t52 = (v5651 - v5436)
   t53 = (v5661 + v5653)
   t54 = (v5675 ^ v5671)
   t55 = (v5677 * v5671)
   t56 = (v5688 >> 0x3c)
   t57 = (v5697 >> 0x20)
   t58 = (v5699 >> (zext<64>(extract<7:0>(v5690)) & 0x3f))
   t59 = (v5715 ^ v5713)
   t60 = (v5719 * v5713)
   t61 = (v5730 >> 0x3c)
   t62 = (v5739 >> 0x20)
   t63 = (v5741 >> (zext<64>(extract<7:0>(v5732)) & 0x3f))
   t64 = (v5706 ^ v5684)
   t65 = (v5755 * v5671)
   t66 = (v5748 ^ v5726)
   t67 = (v5766 * v5713)
   t68 = (v5762 ^ v5773)
   t69 = (v5784 ^ v5777)
   t70 = (v5795 ^ v5793)
   t71 = (v5797 * v5793)
   t72 = (v5808 >> 0x3c)
   t73 = (v5817 >> 0x20)
   t74 = (v5819 >> (zext<64>(extract<7:0>(v5810)) & 0x3f))
   t75 = (v5826 ^ v5804)
   t76 = (v5833 * v5793)
   t77 = (v5840 ^ v5773)
   t78 = (v5851 ^ v5844)
   t79 = (v5862 ^ v5860)
   t80 = (v5864 * v5860)
   t81 = (v5875 >> 0x3c)
   t82 = (v5884 >> 0x20)
   t83 = (v5886 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
   t84 = (v5853 | v5786)
   t85 = (v5893 ^ v5871)
   t86 = (v5907 * v5860)
   t87 = (v5914 ^ v5773)
   t88 = (v5925 ^ v5918)
   t89 = (v5663 + v5638)
   t90 = (v5968 + v5164)
   t91 = (v5970 + v5436)
   t92 = (v5164 + v6008)
   t93 = (v6029 - v6016)
   t94 = (v5927 | v5900)
   t95 = concat(0x0, ((v6061 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6071)
   t97 = (v6094 ^ v6092)
   t98 = (v6096 * v6092)
   t99 = (v6107 >> 0x3c)
  t100 = (v6116 >> 0x20)
  t101 = (v6118 >> (zext<64>(extract<7:0>(v6109)) & 0x3f))
  t102 = (v6125 ^ v6103)
  t103 = (v6132 * v6092)
  t104 = (v6139 ^ v5773)
  t105 = (v6143 - v5164)
  t106 = (v6169 - v6008)
  t107 = (v6171 - v6052)
  t108 = (v6187 + v6179)
  t109 = (v6189 * v6079)
  t110 = (v6016 + v6052)
  t111 = (v6201 + v6197)
  t112 = (v6221 ^ v6217)
  t113 = (v6223 * v6217)
  t114 = (v6234 >> 0x3c)
  t115 = (v6243 >> 0x20)
  t116 = (v6245 >> (zext<64>(extract<7:0>(v6236)) & 0x3f))
  t117 = (v6259 - v6209)
  t118 = (v6252 ^ v6230)
  t119 = (v6269 * v6217)
  t120 = (v6282 ^ v6280)
  t121 = (v6284 * v6280)
  t122 = (v6295 >> 0x3c)
  t123 = (v6304 >> 0x20)
  t124 = (v6306 >> (zext<64>(extract<7:0>(v6297)) & 0x3f))
  t125 = (v6313 ^ v6291)
  t126 = (v6320 * v6280)
  t127 = (v6276 ^ v6327)
  t128 = (v6338 ^ v6331)
  t129 = (v6349 ^ v6347)
  t130 = (v6351 * v6347)
  t131 = (v6362 >> 0x3c)
  t132 = (v6371 >> 0x20)
  t133 = (v6373 >> (zext<64>(extract<7:0>(v6364)) & 0x3f))
  t134 = (v6380 ^ v6358)
  t135 = (v6387 * v6347)
  t136 = (v6394 ^ v6327)
  t137 = (v6407 ^ v6405)
  t138 = (v6409 * v6405)
  t139 = (v6420 >> 0x3c)
  t140 = (v6429 >> 0x20)
  t141 = (v6431 >> (zext<64>(extract<7:0>(v6422)) & 0x3f))
  t142 = (v6445 ^ v6398)
  t143 = (v6447 | v6340)
  t144 = (v6438 ^ v6416)
  t145 = (v6461 * v6405)
  t146 = (v6468 ^ v6327)
  t147 = (v6479 ^ v6472)
  t148 = (v6481 | v6454)
  t149 = concat(0x0, ((v6554 == 1) ? 0x1 : 0x0))
  t150 = (v6219 ^ v6558)
  t151 = (v6560 * v6558)
  t152 = (v6571 >> 0x3c)
  t153 = (v6580 >> 0x20)
  t154 = (v6582 >> (zext<64>(extract<7:0>(v6573)) & 0x3f))
  t155 = zext<?>(v6615)
  t156 = (v6589 ^ v6567)
  t157 = (v6623 * v6558)
  t158 = (v6630 ^ v6327)
  t159 = (v6634 - v5164)
  t160 = (v6660 - v6008)
  t161 = (v6662 - v6052)
  t162 = (v6670 - v6538)
  t163 = (v6678 - v6197)
  t164 = (v6694 + v6686)
  t165 = (v6704 + v5989)
  t166 = (v6714 + v6197)
  t167 = (v6722 + v6538)
  t168 = (v6696 * v6616)
  t169 = (v6730 + v6738)
  t170 = (v6793 - v6784)
  t171 = concat(extract<63:8>(v6008), 0xd6)
  t172 = zext<?>(v6805)
  t173 = concat(extract<63:8>(v6616), 0x0)
  t174 = concat(extract<63:8>(v6806), 0xd6)
  t175 = (v6828 * v6795)
  t176 = (v6835 + v6784)
  t177 = -(v6839)
  t178 = (v6839 + v6865)
  t179 = (v6869 - v6865)
  t180 = (v6885 * v6742)
  t181 = (v6893 + v6877)
  t182 = (v6918 & v6791)
  t183 = (v6920 + v6920)
  t184 = (v6791 + v6935)
  t185 = (v6937 - v6927)
  t186 = (v6939 & v6949)
  t187 = (v6958 >> 0x27)
  t188 = (v6967 >> 0x26)
  t189 = zext<?>(v6976)
  t190 = zext<?>(v6992)
  t191 = (v6941 & v6949)
  t192 = zext<?>(v7016)
  t193 = zext<?>(v7025)
  t194 = (v7026 << 0x27)
  t195 = (v7034 | v7001)
  t196 = concat(extract<63:8>(v7001), ((v6061 == 0) ? 0x1 : 0x0))
  t197 = concat(0x0, (0xd6 & ((v6061 == 0) ? 0x1 : 0x0)))
  t198 = (v7073 - v7041)
  t199 = (v6897 | v6863)
  t200 = zext<?>(v7102)
  t201 = (v7103 | v7083)
  t202 = (v7075 * v7105)
  t203 = (v7123 + v7041)
  t204 = concat(extract<63:8>(v6977), 0x0)
  t205 = zext<?>(v7163)
  t206 = concat(extract<63:8>(v6951), 0x1)
  t207 = (v7221 - v7219)
  t208 = (v7248 - v7219)
  t209 = (v7255 - v7231)
  t210 = (v7271 + v7263)
  t211 = (v7283 * v7281)
  t212 = (v7285 + v7289)
  t213 = (v7309 - v2794)
  t214 = (v7301 + v7311)
  t215 = concat(extract<63:8>(v6951), 0x0)
  t216 = (v7345 | v6039)
  t217 = (v7356 - v7354)
  t218 = (v7381 - v7354)
  t219 = (v7383 - v7366)
  t220 = (v7391 * v7347)
  t221 = (v7416 - v7414)
  t222 = (v7506 * v7347)
  t223 = (v7041 - v7414)
  t224 = (v7529 - v7426)
  t225 = (v7537 * v7347)
  t226 = (v7273 * v7347)
  t227 = (v7568 * v7553)
  t228 = (v7291 + v7570)
  t229 = (v7585 * v7347)
  t230 = (v7347 | v7608)
  t231 = (v7626 * v7619)
  t232 = (v7628 + v5116)
  t233 = (v7653 - v7655)
  t234 = (v7657 * v7619)
  t235 = (v7665 + v7655)
  t236 = (v7688 + v7366)
  t237 = (v7698 + v7690)
  t238 = -(v7690)
  t239 = (v7708 * v7608)
  t240 = (v7716 + v7700)
  t241 = (v7802 - v7795)
  t242 = (v7804 * v7812)
  t243 = (v7814 + v7795)
  t244 = -(v7865)
  t245 = (v7885 + v7875)
  t246 = (v7887 + v7875)
  t247 = (v7867 + v7907)
  t248 = (v7899 - v7907)
  t249 = (v7919 * v7927)
  t250 = (v7929 + v7911)
  t251 = (v7965 - v7963)
  t252 = (v7967 - v7956)
  t253 = (v7985 + v7983)
  t254 = (v7987 * v7812)
  t255 = (v8009 + v7995)
  t256 = (v7545 + v7426)
  t257 = (v8077 + v8069)
  t258 = -(v8069)
  t259 = (v8087 * v8095)
  t260 = (v8097 + v8079)
  t261 = (v7549 + v7231)
  t262 = (v8128 + v8120)
  t263 = -(v8120)
  t264 = (v8138 * v8095)
  t265 = (v8146 + v8130)
  t266 = (v8169 * v7553)
  t267 = (v8175 * v8177)
  t268 = (v8171 + v8179)
  t269 = (v8191 * v8177)
  t270 = (v8198 + v7570)
  t271 = (v8183 + v8210)
  t272 = (v8202 - v8210)
  t273 = (v8220 * v8095)
  t274 = (v8228 + v8212)
  t275 = (v8251 - v7441)
  t276 = (v8261 + v8253)
  t277 = (v8263 * v8271)
  t278 = (v8277 - v7441)
  t279 = (v8279 - v8273)
  t280 = (v8297 + v8295)
  t281 = (v7441 + v5970)
  t282 = (v8307 + v8273)
  t283 = (v8323 + v8315)
  t284 = (v8299 * v8048)
  t285 = (v8325 + v8333)
  t286 = (v8271 * v8465)
  t287 = (v8465 - v8473)
  t288 = (v8487 + v8477)
  t289 = (v8477 - v8497)
  t290 = (v8511 + v8509)
  t291 = (v8513 * v8048)
  t292 = (v8533 + v8485)
  t293 = (v8541 + v8497)
  t294 = (v8549 + v8521)
  t295 = (v8557 + v8420)
  t296 = (v8565 + v6744)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2054)
  t312 = extract<55:48>(v2054)
  t313 = extract<47:40>(v2054)
  t314 = extract<39:32>(v2054)
  t315 = extract<31:24>(v2054)
  t316 = extract<23:16>(v2054)
  t317 = extract<15:8>(v2054)
  t318 = extract<63:56>(v2058)
  t319 = extract<55:48>(v2058)
  t320 = extract<47:40>(v2058)
  t321 = extract<39:32>(v2058)
  t322 = extract<31:24>(v2058)
  t323 = extract<23:16>(v2058)
  t324 = extract<15:8>(v2058)
  t325 = extract<63:56>(v2056)
  t326 = extract<55:48>(v2056)
  t327 = extract<47:40>(v2056)
  t328 = extract<39:32>(v2056)
  t329 = extract<31:24>(v2056)
  t330 = extract<23:16>(v2056)
  t331 = extract<15:8>(v2056)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2053)
  t340 = extract<55:48>(v2053)
  t341 = extract<47:40>(v2053)
  t342 = extract<39:32>(v2053)
  t343 = extract<31:24>(v2053)
  t344 = extract<23:16>(v2053)
  t345 = extract<15:8>(v2053)
  t346 = extract<63:56>(v2055)
  t347 = extract<55:48>(v2055)
  t348 = extract<47:40>(v2055)
  t349 = extract<39:32>(v2055)
  t350 = extract<31:24>(v2055)
  t351 = extract<23:16>(v2055)
  t352 = extract<15:8>(v2055)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v2403)
  t361 = extract<55:48>(v2403)
  t362 = extract<47:40>(v2403)
  t363 = extract<39:32>(v2403)
  t364 = extract<31:24>(v2403)
  t365 = extract<23:16>(v2403)
  t366 = extract<15:8>(v2403)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2049)
  t375 = extract<55:48>(v2049)
  t376 = extract<47:40>(v2049)
  t377 = extract<39:32>(v2049)
  t378 = extract<31:24>(v2049)
  t379 = extract<23:16>(v2049)
  t380 = extract<15:8>(v2049)
  t381 = extract<63:56>(v2807)
  t382 = extract<55:48>(v2807)
  t383 = extract<47:40>(v2807)
  t384 = extract<39:32>(v2807)
  t385 = extract<31:24>(v2807)
  t386 = extract<23:16>(v2807)
  t387 = extract<15:8>(v2807)
  t388 = extract<63:56>(v2981)
  t389 = extract<55:48>(v2981)
  t390 = extract<47:40>(v2981)
  t391 = extract<39:32>(v2981)
  t392 = extract<31:24>(v2981)
  t393 = extract<23:16>(v2981)
  t394 = extract<15:8>(v2981)
  t395 = extract<63:56>(v3007)
  t396 = extract<55:48>(v3007)
  t397 = extract<47:40>(v3007)
  t398 = extract<39:32>(v3007)
  t399 = extract<31:24>(v3007)
  t400 = extract<23:16>(v3007)
  t401 = extract<15:8>(v3007)
  t402 = extract<63:56>(v3020)
  t403 = extract<55:48>(v3020)
  t404 = extract<47:40>(v3020)
  t405 = extract<39:32>(v3020)
  t406 = extract<31:24>(v3020)
  t407 = extract<23:16>(v3020)
  t408 = extract<15:8>(v3020)
  t409 = extract<63:56>(v3046)
  t410 = extract<55:48>(v3046)
  t411 = extract<47:40>(v3046)
  t412 = extract<39:32>(v3046)
  t413 = extract<31:24>(v3046)
  t414 = extract<23:16>(v3046)
  t415 = extract<15:8>(v3046)
  t416 = extract<63:56>(v3072)
  t417 = extract<55:48>(v3072)
  t418 = extract<47:40>(v3072)
  t419 = extract<39:32>(v3072)
  t420 = extract<31:24>(v3072)
  t421 = extract<23:16>(v3072)
  t422 = extract<15:8>(v3072)
  t423 = extract<63:56>(v3098)
  t424 = extract<55:48>(v3098)
  t425 = extract<47:40>(v3098)
  t426 = extract<39:32>(v3098)
  t427 = extract<31:24>(v3098)
  t428 = extract<23:16>(v3098)
  t429 = extract<15:8>(v3098)
  t430 = extract<63:56>(v3111)
  t431 = extract<55:48>(v3111)
  t432 = extract<47:40>(v3111)
  t433 = extract<39:32>(v3111)
  t434 = extract<31:24>(v3111)
  t435 = extract<23:16>(v3111)
  t436 = extract<15:8>(v3111)
  t437 = extract<63:56>(v3124)
  t438 = extract<55:48>(v3124)
  t439 = extract<47:40>(v3124)
  t440 = extract<39:32>(v3124)
  t441 = extract<31:24>(v3124)
  t442 = extract<23:16>(v3124)
  t443 = extract<15:8>(v3124)
  t444 = (v5046 - v5053)
  t445 = (extract<31:0>(v5150) & extract<31:0>(v4995))
  t446 = extract<63:56>(v5392)
  t447 = extract<55:48>(v5392)
  t448 = extract<47:40>(v5392)
  t449 = extract<39:32>(v5392)
  t450 = extract<31:24>(v5392)
  t451 = extract<23:16>(v5392)
  t452 = extract<15:8>(v5392)
  t453 = extract<63:56>(v5970)
  t454 = extract<55:48>(v5970)
  t455 = extract<47:40>(v5970)
  t456 = extract<39:32>(v5970)
  t457 = extract<31:24>(v5970)
  t458 = extract<23:16>(v5970)
  t459 = extract<15:8>(v5970)
  t460 = extract<63:56>(v5989)
  t461 = extract<55:48>(v5989)
  t462 = extract<47:40>(v5989)
  t463 = extract<39:32>(v5989)
  t464 = extract<31:24>(v5989)
  t465 = extract<23:16>(v5989)
  t466 = extract<15:8>(v5989)
  t467 = extract<63:56>(v5164)
  t468 = extract<55:48>(v5164)
  t469 = extract<47:40>(v5164)
  t470 = extract<39:32>(v5164)
  t471 = extract<31:24>(v5164)
  t472 = extract<23:16>(v5164)
  t473 = extract<15:8>(v5164)
  t474 = ((v6061 == 0) ? 0x1 : 0x0)
  t475 = (extract<31:0>(v6065) & 0x1)
  t476 = extract<63:56>(v6072)
  t477 = extract<55:48>(v6072)
  t478 = extract<47:40>(v6072)
  t479 = extract<39:32>(v6072)
  t480 = extract<31:24>(v6071)
  t481 = extract<23:16>(v6071)
  t482 = extract<15:8>(v6071)
  t483 = extract<63:56>(v6150)
  t484 = extract<55:48>(v6150)
  t485 = extract<47:40>(v6150)
  t486 = extract<39:32>(v6150)
  t487 = extract<31:24>(v6150)
  t488 = extract<23:16>(v6150)
  t489 = extract<15:8>(v6150)
  t490 = (extract<31:0>(v6613) & 0x1)
  t491 = extract<63:56>(v6641)
  t492 = extract<55:48>(v6641)
  t493 = extract<47:40>(v6641)
  t494 = extract<39:32>(v6641)
  t495 = extract<31:24>(v6641)
  t496 = extract<23:16>(v6641)
  t497 = extract<15:8>(v6641)
  t498 = extract<63:56>(v6744)
  t499 = extract<55:48>(v6744)
  t500 = extract<47:40>(v6744)
  t501 = extract<39:32>(v6744)
  t502 = extract<31:24>(v6744)
  t503 = extract<23:16>(v6744)
  t504 = extract<15:8>(v6744)
  t505 = extract<31:0>(v6803)
  t506 = extract<63:56>(v6742)
  t507 = extract<55:48>(v6742)
  t508 = extract<47:40>(v6742)
  t509 = extract<39:32>(v6742)
  t510 = extract<31:24>(v6615)
  t511 = extract<23:16>(v6615)
  t512 = extract<15:8>(v6615)
  t513 = (extract<31:0>(v6969) & 0xeefd95)
  t514 = (v6951 - v6935)
  t515 = (extract<31:0>(v6960) + zext<?>(v6986))
  t516 = (v6951 - v7001)
  t517 = (v6992 - (v6976 + zext<?>(v7010)))
  t518 = (v7016 + 0x777eca)
  t519 = extract<63:56>(v7083)
  t520 = extract<55:48>(v7083)
  t521 = extract<47:40>(v7083)
  t522 = extract<39:32>(v7083)
  t523 = extract<31:24>(v7083)
  t524 = extract<23:16>(v7083)
  t525 = extract<15:8>(v7083)
  t526 = (0xd6 & ((v6061 == 0) ? 0x1 : 0x0))
  t527 = zext<?>(v7101)
  t528 = extract<63:56>(v7105)
  t529 = extract<55:48>(v7105)
  t530 = extract<47:40>(v7105)
  t531 = extract<39:32>(v7105)
  t532 = extract<31:24>(v7105)
  t533 = extract<23:16>(v7105)
  t534 = extract<15:8>(v7105)
  t535 = extract<31:0>(v7156)
  t536 = extract<63:56>(v6910)
  t537 = extract<55:48>(v6910)
  t538 = extract<47:40>(v6910)
  t539 = extract<39:32>(v6910)
  t540 = extract<31:24>(v6910)
  t541 = extract<23:16>(v6910)
  t542 = extract<15:8>(v6910)
  t543 = extract<63:56>(v7127)
  t544 = extract<55:48>(v7127)
  t545 = extract<47:40>(v7127)
  t546 = extract<39:32>(v7127)
  t547 = extract<31:24>(v7127)
  t548 = extract<23:16>(v7127)
  t549 = extract<15:8>(v7127)
  t550 = extract<63:56>(v7231)
  t551 = extract<55:48>(v7231)
  t552 = extract<47:40>(v7231)
  t553 = extract<39:32>(v7231)
  t554 = extract<31:24>(v7231)
  t555 = extract<23:16>(v7231)
  t556 = extract<15:8>(v7231)
  t557 = extract<63:56>(v7366)
  t558 = extract<55:48>(v7366)
  t559 = extract<47:40>(v7366)
  t560 = extract<39:32>(v7366)
  t561 = extract<31:24>(v7366)
  t562 = extract<23:16>(v7366)
  t563 = extract<15:8>(v7366)
  t564 = extract<63:56>(v7399)
  t565 = extract<55:48>(v7399)
  t566 = extract<47:40>(v7399)
  t567 = extract<39:32>(v7399)
  t568 = extract<31:24>(v7399)
  t569 = extract<23:16>(v7399)
  t570 = extract<15:8>(v7399)
  t571 = extract<63:56>(v7426)
  t572 = extract<55:48>(v7426)
  t573 = extract<47:40>(v7426)
  t574 = extract<39:32>(v7426)
  t575 = extract<31:24>(v7426)
  t576 = extract<23:16>(v7426)
  t577 = extract<15:8>(v7426)
  t578 = extract<63:56>(v7514)
  t579 = extract<55:48>(v7514)
  t580 = extract<47:40>(v7514)
  t581 = extract<39:32>(v7514)
  t582 = extract<31:24>(v7514)
  t583 = extract<23:16>(v7514)
  t584 = extract<15:8>(v7514)
  t585 = extract<63:56>(v7553)
  t586 = extract<55:48>(v7553)
  t587 = extract<47:40>(v7553)
  t588 = extract<39:32>(v7553)
  t589 = extract<31:24>(v7553)
  t590 = extract<23:16>(v7553)
  t591 = extract<15:8>(v7553)
  t592 = extract<63:56>(v7570)
  t593 = extract<55:48>(v7570)
  t594 = extract<47:40>(v7570)
  t595 = extract<39:32>(v7570)
  t596 = extract<31:24>(v7570)
  t597 = extract<23:16>(v7570)
  t598 = extract<15:8>(v7570)
  t599 = extract<63:56>(v7593)
  t600 = extract<55:48>(v7593)
  t601 = extract<47:40>(v7593)
  t602 = extract<39:32>(v7593)
  t603 = extract<31:24>(v7593)
  t604 = extract<23:16>(v7593)
  t605 = extract<15:8>(v7593)
  t606 = extract<63:56>(v7632)
  t607 = extract<55:48>(v7632)
  t608 = extract<47:40>(v7632)
  t609 = extract<39:32>(v7632)
  t610 = extract<31:24>(v7632)
  t611 = extract<23:16>(v7632)
  t612 = extract<15:8>(v7632)
  t613 = extract<63:56>(v7669)
  t614 = extract<55:48>(v7669)
  t615 = extract<47:40>(v7669)
  t616 = extract<39:32>(v7669)
  t617 = extract<31:24>(v7669)
  t618 = extract<23:16>(v7669)
  t619 = extract<15:8>(v7669)
  t620 = extract<63:56>(v7720)
  t621 = extract<55:48>(v7720)
  t622 = extract<47:40>(v7720)
  t623 = extract<39:32>(v7720)
  t624 = extract<31:24>(v7720)
  t625 = extract<23:16>(v7720)
  t626 = extract<15:8>(v7720)
  t627 = extract<63:56>(v7818)
  t628 = extract<55:48>(v7818)
  t629 = extract<47:40>(v7818)
  t630 = extract<39:32>(v7818)
  t631 = extract<31:24>(v7818)
  t632 = extract<23:16>(v7818)
  t633 = extract<15:8>(v7818)
  t634 = extract<63:56>(v7933)
  t635 = extract<55:48>(v7933)
  t636 = extract<47:40>(v7933)
  t637 = extract<39:32>(v7933)
  t638 = extract<31:24>(v7933)
  t639 = extract<23:16>(v7933)
  t640 = extract<15:8>(v7933)
  t641 = extract<63:56>(v8017)
  t642 = extract<55:48>(v8017)
  t643 = extract<47:40>(v8017)
  t644 = extract<39:32>(v8017)
  t645 = extract<31:24>(v8017)
  t646 = extract<23:16>(v8017)
  t647 = extract<15:8>(v8017)
  t648 = extract<63:56>(v8101)
  t649 = extract<55:48>(v8101)
  t650 = extract<47:40>(v8101)
  t651 = extract<39:32>(v8101)
  t652 = extract<31:24>(v8101)
  t653 = extract<23:16>(v8101)
  t654 = extract<15:8>(v8101)
  t655 = extract<63:56>(v8150)
  t656 = extract<55:48>(v8150)
  t657 = extract<47:40>(v8150)
  t658 = extract<39:32>(v8150)
  t659 = extract<31:24>(v8150)
  t660 = extract<23:16>(v8150)
  t661 = extract<15:8>(v8150)
  t662 = extract<63:56>(v8232)
  t663 = extract<55:48>(v8232)
  t664 = extract<47:40>(v8232)
  t665 = extract<39:32>(v8232)
  t666 = extract<31:24>(v8232)
  t667 = extract<23:16>(v8232)
  t668 = extract<15:8>(v8232)
  t669 = extract<63:56>(v8337)
  t670 = extract<55:48>(v8337)
  t671 = extract<47:40>(v8337)
  t672 = extract<39:32>(v8337)
  t673 = extract<31:24>(v8337)
  t674 = extract<23:16>(v8337)
  t675 = extract<15:8>(v8337)
  t676 = extract<7:0>(v8641)
  t677 = (0x2 * extract<7:0>(v8641))
  t678 = (0x3 * extract<7:0>(v8641))
  t679 = (0x4 * extract<7:0>(v8641))
  t680 = (0x5 * extract<7:0>(v8641))
  t681 = (0x6 * extract<7:0>(v8641))
  t682 = (0x7 * extract<7:0>(v8641))
  t683 = (0x8 * extract<7:0>(v8641))
  t684 = (0x9 * extract<7:0>(v8641))
  t685 = (0xa * extract<7:0>(v8641))
  t686 = (0xb * extract<7:0>(v8641))
  t687 = (0xc * extract<7:0>(v8641))
  t688 = (0xd * extract<7:0>(v8641))
  t689 = (0xe * extract<7:0>(v8641))
  t690 = (0xf * extract<7:0>(v8641))
  t691 = (0x10 * extract<7:0>(v8641))
  t692 = (0x11 * extract<7:0>(v8641))
  t693 = (0x12 * extract<7:0>(v8641))
  t694 = (0x13 * extract<7:0>(v8641))
  t695 = (0x14 * extract<7:0>(v8641))
  t696 = (0x15 * extract<7:0>(v8641))
  t697 = (0x16 * extract<7:0>(v8641))
  t698 = (0x17 * extract<7:0>(v8641))
  t699 = (0x18 * extract<7:0>(v8641))
  t700 = (0x19 * extract<7:0>(v8641))
  t701 = (0x1a * extract<7:0>(v8641))
  t702 = (0x1b * extract<7:0>(v8641))
  t703 = (0x1c * extract<7:0>(v8641))
  t704 = (0x1d * extract<7:0>(v8641))
  t705 = (0x1e * extract<7:0>(v8641))
  t706 = (0x1f * extract<7:0>(v8641))
  t707 = (0x20 * extract<7:0>(v8641))
  t708 = (0x21 * extract<7:0>(v8641))
  t709 = (0x22 * extract<7:0>(v8641))
  t710 = (0x23 * extract<7:0>(v8641))
  t711 = (0x24 * extract<7:0>(v8641))
  t712 = (0x25 * extract<7:0>(v8641))
  t713 = (0x26 * extract<7:0>(v8641))
  t714 = (0x27 * extract<7:0>(v8641))
  t715 = (0x28 * extract<7:0>(v8641))
  t716 = (0x29 * extract<7:0>(v8641))
  t717 = (0x2a * extract<7:0>(v8641))
  t718 = (0x2b * extract<7:0>(v8641))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140131319: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd31ed: mov rbp, rsp
    rbp = v2770;

    // 0x140fd31f7: mov r8, r12
    r8 = v2673;

    // 0x140fd31fa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140fd3205: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140fd320e: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x140fd3216: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x140fd323e: mov rdi, rsi
    rdi = v2850;

    // 0x140fd327c: mov rsi, r13
    rsi = v2920;

    // 0x140fd3292: imul rdi, rcx
    rdi = v2940;

    // 0x140fd32a3: mov rsi, qword ptr [r8 + 0x30]
    rsi = v2050;

    // 0x140fd32b9: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x140fd32c4: mov r15, qword ptr [r8 + 0x88]
    r15 = v2058;

    // 0x140fd32d2: mov r9, qword ptr [r8 + 0xc0]
    r9 = v2390;

    // 0x140fd32e0: mov rsi, qword ptr [r8 + 0xe8]
    rsi = v2051;

    // 0x140fd32ee: mov rsi, qword ptr [r8 + 0xf0]
    rsi = v2406;

    // 0x140fd32fc: mov rdi, qword ptr [r8 + 0x100]
    rdi = v2055;

    // 0x140fd3318: mov rbx, qword ptr [r8 + 0x150]
    rbx = v2403;

    // 0x140fd3326: mov r14, qword ptr [r8 + 0x158]
    r14 = v2059;

    // 0x140fd3334: mov rsi, qword ptr [r8 + 0x170]
    rsi = v2049;

    // 0x140fd335d: mov rsi, r13
    rsi = v2920;

    // 0x140fd3370: imul rdi, rcx
    rdi = v3171;

    // 0x140fd3395: mov rsi, r13
    rsi = v2920;

    // 0x140fd33a8: imul rdi, rcx
    rdi = v3233;

    // 0x140fd33cd: mov rsi, r13
    rsi = v2920;

    // 0x140fd33e0: imul rdi, rcx
    rdi = v3295;

    // 0x140fd3405: mov rsi, r13
    rsi = v2920;

    // 0x140fd3418: imul rdi, rcx
    rdi = v3357;

    // 0x140fd343d: mov rsi, r13
    rsi = v2920;

    // 0x140fd3450: imul rdi, rcx
    rdi = v3419;

    // 0x140fd3475: mov rdx, r13
    rdx = v2920;

    // 0x140fd3488: imul rsi, rcx
    rsi = v3481;

    // 0x140fd34ce: setb bl
    rbx = t1;

    // 0x140fd34e6: mov rsi, r12
    rsi = v2822;

    // 0x140fd34ec: mov r10, rdx
    r10 = v3587;

    // 0x140fd34f3: mov rcx, r11
    rcx = v2820;

    // 0x140fd351e: imul r8, r10
    r8 = v3644;

    // 0x140fd3522: mov rdx, r9
    rdx = v3033;

    // 0x140fd3548: mov r14, qword ptr [rbp - 0x18]
    r14 = v2882;

    // 0x140fd354c: imul r12, r14
    r12 = v3693;

    // 0x140fd357d: imul r10, r14
    r10 = v3734;

    // 0x140fd3591: mov rdi, r13
    rdi = v2920;

    // 0x140fd35a4: or bl, r14b
    rbx = t2;

    // 0x140fd35a7: mov r10, r14
    r10 = v3701;

    // 0x140fd35ad: imul r8, rdi
    r8 = v3785;

    // 0x140fd35b1: mov rbx, r11
    rbx = v2820;

    // 0x140fd35cb: mov r8, r13
    r8 = v2920;

    // 0x140fd35de: imul r11, rdi
    r11 = v3858;

    // 0x140fd35e5: mov r15, rbx
    r15 = v3808;

    // 0x140fd35fc: mov r8, r13
    r8 = v2920;

    // 0x140fd360f: imul rbx, rdi
    rbx = v3920;

    // 0x140fd3641: imul r8, rdi
    r8 = v3989;

    // 0x140fd3655: mov r13, rsi
    r13 = v3585;

    // 0x140fd366b: mov r11, qword ptr [rbp - 0x10]
    r11 = v3587;

    // 0x140fd366f: imul rdi, r11
    rdi = v4038;

    // 0x140fd3693: imul rbx, r10
    rbx = v4079;

    // 0x140fd36c7: imul r8, r11
    r8 = v4118;

    // 0x140fd36db: imul rdi, r10
    rdi = v4157;

    // 0x140fd370f: imul rdx, r10
    rdx = v4196;

    // 0x140fd3727: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3059;

    // 0x140fd372e: mov rax, r10
    rax = v4260;

    // 0x140fd374a: mov r8, rax
    r8 = v4277;

    // 0x140fd374d: mov rcx, rdx
    rcx = v4278;

    // 0x140fd375d: mov rdx, r10
    rdx = v4260;

    // 0x140fd3788: mov r10, qword ptr [rbp - 0x40]
    r10 = v2850;

    // 0x140fd378c: imul r12, r10
    r12 = v4347;

    // 0x140fd379f: imul rbx, r10
    rbx = v4382;

    // 0x140fd37b2: imul rdi, r10
    rdi = v4415;

    // 0x140fd37b6: imul rsi, r10
    rsi = v4252;

    // 0x140fd37be: mov r11, r10
    r11 = v4355;

    // 0x140fd37ce: add rax, r8
    rax = v4282;

    // 0x140fd37e5: lea rcx, [rax + r8]
    rcx = v4491;

    // 0x140fd37ec: add r8, r8
    r8 = v4495;

    // 0x140fd37ef: mov rsi, rcx
    rsi = v4493;

    // 0x140fd37f2: sub rcx, r8
    rcx = v4493;

    // 0x140fd37f8: mov r15, rax
    r15 = v4453;

    // 0x140fd380c: mov r8, rax
    r8 = v4453;

    // 0x140fd3818: mov rdx, rax
    rdx = v4453;

    // 0x140fd3858: mov rcx, r15
    rcx = v4647;

    // 0x140fd3878: imul rdx, r11
    rdx = v4685;

    // 0x140fd388d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3007;

    // 0x140fd3894: mov rsi, rdx
    rsi = v4728;

    // 0x140fd3897: xor rsi, r10
    rsi = t3;

    // 0x140fd389a: imul rsi, r10
    rsi = t4;

    // 0x140fd389e: mov rcx, rsi
    rcx = v4739;

    // 0x140fd38a1: shr rcx, 0x3c
    rcx = t5;

    // 0x140fd38a5: mov rax, rsi
    rax = v4739;

    // 0x140fd38a8: shr rax, 0x20
    rax = t6;

    // 0x140fd38ac: shr rax, cl
    rax = t7;

    // 0x140fd38b9: mov r9, rdx
    r9 = v4728;

    // 0x140fd38bc: xor r9, r8
    r9 = t8;

    // 0x140fd38bf: imul r9, r8
    r9 = t9;

    // 0x140fd38c3: mov rcx, r9
    rcx = v4779;

    // 0x140fd38c6: shr rcx, 0x3c
    rcx = t10;

    // 0x140fd38ca: mov r15, r9
    r15 = v4779;

    // 0x140fd38cd: shr r15, 0x20
    r15 = t11;

    // 0x140fd38d1: shr r15, cl
    r15 = t12;

    // 0x140fd38d4: xor rax, rsi
    rax = t13;

    // 0x140fd38d7: imul rax, r10
    rax = t14;

    // 0x140fd38db: xor r15, r9
    r15 = t15;

    // 0x140fd38de: imul r15, r8
    r15 = t16;

    // 0x140fd38e2: xor r15, rax
    r15 = t17;

    // 0x140fd38ef: add r10, r15
    r10 = t18;

    // 0x140fd38fc: mov r8, rdx
    r8 = v4728;

    // 0x140fd38ff: xor r8, rsi
    r8 = t19;

    // 0x140fd3902: imul r8, rsi
    r8 = t20;

    // 0x140fd3906: mov rcx, r8
    rcx = v4858;

    // 0x140fd3909: shr rcx, 0x3c
    rcx = t21;

    // 0x140fd390d: mov r9, r8
    r9 = v4858;

    // 0x140fd3910: shr r9, 0x20
    r9 = t22;

    // 0x140fd3914: shr r9, cl
    r9 = t23;

    // 0x140fd3917: xor r9, r8
    r9 = t24;

    // 0x140fd391a: imul r9, rsi
    r9 = t25;

    // 0x140fd391e: xor r9, rax
    r9 = t26;

    // 0x140fd392b: xor r8, r9
    r8 = t27;

    // 0x140fd3938: mov r9, rdx
    r9 = v4728;

    // 0x140fd393b: xor r9, rsi
    r9 = t28;

    // 0x140fd393e: imul r9, rsi
    r9 = t29;

    // 0x140fd3942: mov rcx, r9
    rcx = v4925;

    // 0x140fd3945: shr rcx, 0x3c
    rcx = t30;

    // 0x140fd3949: mov r15, r9
    r15 = v4925;

    // 0x140fd394c: shr r15, 0x20
    r15 = t31;

    // 0x140fd3950: shr r15, cl
    r15 = t32;

    // 0x140fd3953: xor r15, r9
    r15 = t33;

    // 0x140fd3956: imul r15, rsi
    r15 = t34;

    // 0x140fd395a: xor r15, rax
    r15 = t35;

    // 0x140fd3967: xor rcx, r15
    rcx = t36;

    // 0x140fd396c: or rcx, r8
    rcx = t37;

    // 0x140fd396f: sete sil
    rsi = t38;

    // 0x140fd397d: xor rdx, r8
    rdx = t39;

    // 0x140fd3980: imul rdx, r8
    rdx = t40;

    // 0x140fd3984: mov rcx, rdx
    rcx = v5006;

    // 0x140fd3987: shr rcx, 0x3c
    rcx = t41;

    // 0x140fd398b: mov r15, rdx
    r15 = v5006;

    // 0x140fd398e: shr r15, 0x20
    r15 = t42;

    // 0x140fd3992: shr r15, cl
    r15 = t43;

    // 0x140fd3995: xor r15, rdx
    r15 = t44;

    // 0x140fd3998: imul r15, r8
    r15 = t45;

    // 0x140fd399c: xor r15, rax
    r15 = t46;

    // 0x140fd39b6: mov rax, qword ptr [rbp - 0x30]
    rax = v3818;

    // 0x140fd39ba: mov rcx, qword ptr [rcx + rax]
    rcx = v3756;

    // 0x140fd39cc: mov rax, qword ptr [rbp - 0x28]
    rax = v3880;

    // 0x140fd39d0: mov rcx, qword ptr [rcx + rax]
    rcx = v3756;

    // 0x140fd39e5: mov rax, qword ptr [rbp - 0x58]
    rax = v3951;

    // 0x140fd39e9: mov rcx, qword ptr [rcx + rax]
    rcx = v3756;

    // 0x140fd39fb: mov rcx, qword ptr [rcx + r14]
    rcx = v3756;

    // 0x140fd3a06: mov rax, qword ptr [rbp - 0x50]
    rax = v4363;

    // 0x140fd3a0a: mov rcx, qword ptr [rbx + rax]
    rcx = v3756;

    // 0x140fd3a12: mov rax, qword ptr [rbp - 0x48]
    rax = v4396;

    // 0x140fd3a16: mov r11, qword ptr [rdi + rax]
    r11 = v3756;

    // 0x140fd3a1f: sete al
    rax = t47;

    // 0x140fd3a22: and eax, esi
    rax = t48;

    // 0x140fd3a24: imul rax, r10
    rax = t49;

    // 0x140fd3a28: mov r15, rax
    r15 = v5160;

    // 0x140fd3a35: mov rdi, r11
    rdi = v5146;

    // 0x140fd3a3f: mov rcx, rdi
    rcx = v5177;

    // 0x140fd3a46: mov rdx, rdi
    rdx = v5177;

    // 0x140fd3a5d: mov r9, r11
    r9 = v5146;

    // 0x140fd3a67: mov rcx, r9
    rcx = v5224;

    // 0x140fd3a6e: mov rdi, r9
    rdi = v5224;

    // 0x140fd3a90: mov r8, r11
    r8 = v5146;

    // 0x140fd3a9a: mov rcx, r8
    rcx = v5286;

    // 0x140fd3aa1: mov r9, r8
    r9 = v5286;

    // 0x140fd3ab8: mov rbx, rax
    rbx = v5317;

    // 0x140fd3ad9: mov r8, rax
    r8 = v5357;

    // 0x140fd3ae3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3587;

    // 0x140fd3ae9: mov r12, r13
    r12 = v4019;

    // 0x140fd3aef: mov rsi, r15
    rsi = v5164;

    // 0x140fd3af2: neg rsi
    rsi = t50;

    // 0x140fd3af5: mov r10, rsi
    r10 = v5392;

    // 0x140fd3b09: sub r13, r15
    r13 = t51;

    // 0x140fd3b16: imul r13, rax
    r13 = v5415;

    // 0x140fd3b1a: mov rcx, rbx
    rcx = v5324;

    // 0x140fd3b34: mov rdi, r11
    rdi = v5146;

    // 0x140fd3b3e: mov rcx, rdi
    rcx = v5480;

    // 0x140fd3b45: mov r8, rdi
    r8 = v5480;

    // 0x140fd3b72: mov r8, rcx
    r8 = v5554;

    // 0x140fd3b7f: mov rdi, r11
    rdi = v5146;

    // 0x140fd3b89: mov rcx, rdi
    rcx = v5569;

    // 0x140fd3b90: mov r9, rdi
    r9 = v5569;

    // 0x140fd3ba0: mov rbx, r8
    rbx = v5600;

    // 0x140fd3bb1: mov r14, r9
    r14 = v5631;

    // 0x140fd3bbb: mov rcx, r10
    rcx = v5400;

    // 0x140fd3bbe: sub rcx, r13
    rcx = t52;

    // 0x140fd3bcb: add r8, rcx
    r8 = t53;

    // 0x140fd3bd8: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2807;

    // 0x140fd3bdc: mov r9, rsi
    r9 = v5673;

    // 0x140fd3bdf: xor r9, rdx
    r9 = t54;

    // 0x140fd3be2: imul r9, rdx
    r9 = t55;

    // 0x140fd3be6: mov rcx, r9
    rcx = v5684;

    // 0x140fd3be9: shr rcx, 0x3c
    rcx = t56;

    // 0x140fd3bed: mov rdi, r9
    rdi = v5684;

    // 0x140fd3bf0: shr rdi, 0x20
    rdi = t57;

    // 0x140fd3bf4: shr rdi, cl
    rdi = t58;

    // 0x140fd3c01: mov r11, rsi
    r11 = v5673;

    // 0x140fd3c04: mov rax, rsi
    rax = v5673;

    // 0x140fd3c07: xor r11, r10
    r11 = t59;

    // 0x140fd3c0a: imul r11, r10
    r11 = t60;

    // 0x140fd3c0e: mov rcx, r11
    rcx = v5726;

    // 0x140fd3c11: shr rcx, 0x3c
    rcx = t61;

    // 0x140fd3c15: mov rsi, r11
    rsi = v5726;

    // 0x140fd3c18: shr rsi, 0x20
    rsi = t62;

    // 0x140fd3c1c: shr rsi, cl
    rsi = t63;

    // 0x140fd3c1f: xor rdi, r9
    rdi = t64;

    // 0x140fd3c22: imul rdi, rdx
    rdi = t65;

    // 0x140fd3c26: xor rsi, r11
    rsi = t66;

    // 0x140fd3c29: imul rsi, r10
    rsi = t67;

    // 0x140fd3c2d: xor rdi, rsi
    rdi = t68;

    // 0x140fd3c3a: xor rdx, rdi
    rdx = t69;

    // 0x140fd3c47: mov r9, rax
    r9 = v5717;

    // 0x140fd3c4a: xor r9, rdi
    r9 = t70;

    // 0x140fd3c4d: imul r9, rdi
    r9 = t71;

    // 0x140fd3c51: mov rcx, r9
    rcx = v5804;

    // 0x140fd3c54: shr rcx, 0x3c
    rcx = t72;

    // 0x140fd3c58: mov r10, r9
    r10 = v5804;

    // 0x140fd3c5b: shr r10, 0x20
    r10 = t73;

    // 0x140fd3c5f: shr r10, cl
    r10 = t74;

    // 0x140fd3c62: xor r10, r9
    r10 = t75;

    // 0x140fd3c65: imul r10, rdi
    r10 = t76;

    // 0x140fd3c69: xor r10, rsi
    r10 = t77;

    // 0x140fd3c76: xor rdi, r10
    rdi = t78;

    // 0x140fd3c83: mov r10, rax
    r10 = v5717;

    // 0x140fd3c86: xor r10, r9
    r10 = t79;

    // 0x140fd3c89: imul r10, r9
    r10 = t80;

    // 0x140fd3c8d: mov rcx, r10
    rcx = v5871;

    // 0x140fd3c90: shr rcx, 0x3c
    rcx = t81;

    // 0x140fd3c94: mov r11, r10
    r11 = v5871;

    // 0x140fd3c97: shr r11, 0x20
    r11 = t82;

    // 0x140fd3c9b: shr r11, cl
    r11 = t83;

    // 0x140fd3c9e: or rdi, rdx
    rdi = t84;

    // 0x140fd3ca1: xor r11, r10
    r11 = t85;

    // 0x140fd3ca4: imul r11, r9
    r11 = t86;

    // 0x140fd3ca8: xor r11, rsi
    r11 = t87;

    // 0x140fd3cb5: xor rcx, r11
    rcx = t88;

    // 0x140fd3cb8: add r8, r14
    r8 = t89;

    // 0x140fd3cc6: mov r11, qword ptr [rbp - 0x18]
    r11 = v2882;

    // 0x140fd3cd0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2794;

    // 0x140fd3cd7: add rdx, r15
    rdx = t90;

    // 0x140fd3ce1: add rdx, r13
    rdx = t91;

    // 0x140fd3ceb: add r13, r8
    r13 = v5436;

    // 0x140fd3cee: lea r9, [r15 + r13]
    r9 = t92;

    // 0x140fd3d03: sub r8, r9
    r8 = t93;

    // 0x140fd3d0e: imul r8, r10
    r8 = v6031;

    // 0x140fd3d12: or rcx, rdi
    rcx = t94;

    // 0x140fd3d1a: sete cl
    rcx = t95;

    // 0x140fd3d21: and ecx, r11d
    rcx = t96;

    // 0x140fd3d24: mov r11, rcx
    r11 = v6072;

    // 0x140fd3d35: mov r10, rax
    r10 = v5717;

    // 0x140fd3d38: xor r10, rdi
    r10 = t97;

    // 0x140fd3d3b: imul r10, rdi
    r10 = t98;

    // 0x140fd3d3f: mov rcx, r10
    rcx = v6103;

    // 0x140fd3d42: shr rcx, 0x3c
    rcx = t99;

    // 0x140fd3d46: mov rbx, r10
    rbx = v6103;

    // 0x140fd3d49: shr rbx, 0x20
    rbx = t100;

    // 0x140fd3d4d: shr rbx, cl
    rbx = t101;

    // 0x140fd3d50: xor rbx, r10
    rbx = t102;

    // 0x140fd3d53: imul rbx, rdi
    rbx = t103;

    // 0x140fd3d57: xor rbx, rsi
    rbx = t104;

    // 0x140fd3d5a: sub rbx, r15
    rbx = t105;

    // 0x140fd3d64: mov rcx, rbx
    rcx = v6150;

    // 0x140fd3d67: sub rcx, r13
    rcx = t106;

    // 0x140fd3d6a: sub rcx, r8
    rcx = t107;

    // 0x140fd3d77: add rsi, rcx
    rsi = t108;

    // 0x140fd3d7a: imul rsi, r11
    rsi = t109;

    // 0x140fd3d7e: add r9, r8
    r9 = t110;

    // 0x140fd3d81: add r9, rsi
    r9 = t111;

    // 0x140fd3d8e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3020;

    // 0x140fd3d95: mov rbx, rax
    rbx = v6219;

    // 0x140fd3d98: xor rbx, r10
    rbx = t112;

    // 0x140fd3d9b: imul rbx, r10
    rbx = t113;

    // 0x140fd3d9f: mov rcx, rbx
    rcx = v6230;

    // 0x140fd3da2: shr rcx, 0x3c
    rcx = t114;

    // 0x140fd3da6: mov r11, rbx
    r11 = v6230;

    // 0x140fd3da9: shr r11, 0x20
    r11 = t115;

    // 0x140fd3dad: shr r11, cl
    r11 = t116;

    // 0x140fd3dba: sub rdi, r9
    rdi = t117;

    // 0x140fd3dbd: xor r11, rbx
    r11 = t118;

    // 0x140fd3dc0: imul r11, r10
    r11 = t119;

    // 0x140fd3dce: mov rbx, rax
    rbx = v6219;

    // 0x140fd3dd1: xor rbx, r10
    rbx = t120;

    // 0x140fd3dd4: imul rbx, r10
    rbx = t121;

    // 0x140fd3dd8: mov rcx, rbx
    rcx = v6291;

    // 0x140fd3ddb: shr rcx, 0x3c
    rcx = t122;

    // 0x140fd3ddf: mov r9, rbx
    r9 = v6291;

    // 0x140fd3de2: shr r9, 0x20
    r9 = t123;

    // 0x140fd3de6: shr r9, cl
    r9 = t124;

    // 0x140fd3de9: xor r9, rbx
    r9 = t125;

    // 0x140fd3dec: imul r9, r10
    r9 = t126;

    // 0x140fd3df0: xor r11, r9
    r11 = t127;

    // 0x140fd3dfd: xor r10, r11
    r10 = t128;

    // 0x140fd3e0a: mov r14, rax
    r14 = v6219;

    // 0x140fd3e0d: xor r14, rbx
    r14 = t129;

    // 0x140fd3e10: imul r14, rbx
    r14 = t130;

    // 0x140fd3e14: mov rcx, r14
    rcx = v6358;

    // 0x140fd3e17: shr rcx, 0x3c
    rcx = t131;

    // 0x140fd3e1b: mov r11, r14
    r11 = v6358;

    // 0x140fd3e1e: shr r11, 0x20
    r11 = t132;

    // 0x140fd3e22: shr r11, cl
    r11 = t133;

    // 0x140fd3e25: xor r11, r14
    r11 = t134;

    // 0x140fd3e28: imul r11, rbx
    r11 = t135;

    // 0x140fd3e2c: xor r11, r9
    r11 = t136;

    // 0x140fd3e39: mov r14, rax
    r14 = v6219;

    // 0x140fd3e3c: xor r14, rbx
    r14 = t137;

    // 0x140fd3e3f: imul r14, rbx
    r14 = t138;

    // 0x140fd3e43: mov rcx, r14
    rcx = v6416;

    // 0x140fd3e46: shr rcx, 0x3c
    rcx = t139;

    // 0x140fd3e4a: mov r15, r14
    r15 = v6416;

    // 0x140fd3e4d: shr r15, 0x20
    r15 = t140;

    // 0x140fd3e51: shr r15, cl
    r15 = t141;

    // 0x140fd3e5e: xor rcx, r11
    rcx = t142;

    // 0x140fd3e61: or rcx, r10
    rcx = t143;

    // 0x140fd3e64: xor r15, r14
    r15 = t144;

    // 0x140fd3e67: imul r15, rbx
    r15 = t145;

    // 0x140fd3e6b: xor r15, r9
    r15 = t146;

    // 0x140fd3e78: xor r10, r15
    r10 = t147;

    // 0x140fd3e7b: mov r11, r12
    r11 = v5381;

    // 0x140fd3e91: mov r14, qword ptr [rbp - 0x40]
    r14 = v2850;

    // 0x140fd3e9f: imul rdi, rdx
    rdi = v6261;

    // 0x140fd3ea5: or r10, rcx
    r10 = t148;

    // 0x140fd3ea8: sete dl
    rdx = t149;

    // 0x140fd3eb5: xor rax, r10
    rax = t150;

    // 0x140fd3eb8: imul rax, r10
    rax = t151;

    // 0x140fd3ebc: mov rcx, rax
    rcx = v6567;

    // 0x140fd3ebf: shr rcx, 0x3c
    rcx = t152;

    // 0x140fd3ec3: mov r12, rax
    r12 = v6567;

    // 0x140fd3ec6: shr r12, 0x20
    r12 = t153;

    // 0x140fd3eca: shr r12, cl
    r12 = t154;

    // 0x140fd3ed1: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4427;

    // 0x140fd3ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v4707;

    // 0x140fd3edd: mov rbx, rdx
    rbx = v6556;

    // 0x140fd3ee0: and ebx, r14d
    rbx = t155;

    // 0x140fd3ee3: xor r12, rax
    r12 = t156;

    // 0x140fd3ee6: imul r12, r10
    r12 = t157;

    // 0x140fd3eea: xor r12, r9
    r12 = t158;

    // 0x140fd3eed: sub r12, qword ptr [rbp - 0x118]
    r12 = t159;

    // 0x140fd3ef8: mov rax, r12
    rax = v6641;

    // 0x140fd3efb: sub rax, r13
    rax = t160;

    // 0x140fd3efe: sub rax, r8
    rax = t161;

    // 0x140fd3f01: sub rax, rdi
    rax = t162;

    // 0x140fd3f04: sub rax, rsi
    rax = t163;

    // 0x140fd3f11: add rcx, rax
    rcx = t164;

    // 0x140fd3f14: mov r11, r8
    r11 = v6052;

    // 0x140fd3f17: add r11, qword ptr [rbp - 0x120]
    r11 = t165;

    // 0x140fd3f1e: add r11, qword ptr [rbp - 0x128]
    r11 = v6706;

    // 0x140fd3f25: add r11, rsi
    r11 = t166;

    // 0x140fd3f28: add r11, rdi
    r11 = t167;

    // 0x140fd3f2b: imul rcx, rbx
    rcx = t168;

    // 0x140fd3f2f: mov r8, rbx
    r8 = v6616;

    // 0x140fd3f32: add r11, rcx
    r11 = t169;

    // 0x140fd3f39: mov rax, qword ptr [rbp - 0xa8]
    rax = v5381;

    // 0x140fd3f48: mov rdx, qword ptr [rbp - 0x58]
    rdx = v5131;

    // 0x140fd3f4f: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x140fd3f53: mov rcx, r12
    rcx = v6791;

    // 0x140fd3f56: sub rcx, rdx
    rcx = t170;

    // 0x140fd3f59: mov r13b, byte ptr [rbp - 1]
    r13 = t171;

    // 0x140fd3f5d: mov eax, r13d
    rax = t172;

    // 0x140fd3f60: mov bl, byte ptr [rbp - 0x98]
    rbx = t173;

    // 0x140fd3f66: or al, bl
    rax = t174;

    // 0x140fd3f70: or rsi, qword ptr [rbp - 0x18]
    rsi = v6072;

    // 0x140fd3f74: imul rsi, rcx
    rsi = t175;

    // 0x140fd3f78: add rsi, rdx
    rsi = t176;

    // 0x140fd3f85: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4453;

    // 0x140fd3f8d: sub rcx, rsi
    rcx = t177;

    // 0x140fd3f90: mov r14, qword ptr [rbp - 0x10]
    r14 = v6525;

    // 0x140fd3f94: imul rcx, r14
    rcx = v6855;

    // 0x140fd3f98: sub rdx, rsi
    rdx = t177;

    // 0x140fd3f9b: add rsi, rcx
    rsi = t178;

    // 0x140fd3f9e: sub rdx, rcx
    rdx = t179;

    // 0x140fd3fa1: imul rdx, r8
    rdx = t180;

    // 0x140fd3fa5: mov r15, r8
    r15 = v6742;

    // 0x140fd3fac: add rdx, rsi
    rdx = t181;

    // 0x140fd3fb9: and rsi, r12
    rsi = t182;

    // 0x140fd3fbc: add rsi, rsi
    rsi = t183;

    // 0x140fd3fc9: lea rcx, [r12 + r8]
    rcx = t184;

    // 0x140fd3fcd: mov r9, rcx
    r9 = v6937;

    // 0x140fd3fd0: sub rcx, rsi
    rcx = t185;

    // 0x140fd3fdd: and r9, rdi
    r9 = t186;

    // 0x140fd3fe0: mov r10, r12
    r10 = v6791;

    // 0x140fd3fe3: shr r10, 0x27
    r10 = t187;

    // 0x140fd3fe7: mov rsi, r12
    rsi = v6791;

    // 0x140fd3fea: shr rsi, 0x26
    rsi = t188;

    // 0x140fd3fee: and esi, 0xeefd95
    rsi = t189;

    // 0x140fd3ff7: adc r10d, 0
    r10 = t190;

    // 0x140fd3ffb: and rcx, rdi
    rcx = t191;

    // 0x140fd4001: sbb r10d, esi
    r10 = t192;

    // 0x140fd4004: add r10d, 0x777eca
    r10 = t193;

    // 0x140fd400b: shl r10, 0x27
    r10 = t194;

    // 0x140fd400f: or r10, rcx
    r10 = t195;

    // 0x140fd4012: mov r8, qword ptr [rbp - 0x130]
    r8 = v5536;

    // 0x140fd4020: mov cl, byte ptr [rbp - 2]
    rcx = t196;

    // 0x140fd4023: or cl, bl
    rcx = t196;

    // 0x140fd4025: and al, cl
    rax = t197;

    // 0x140fd4027: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2981;

    // 0x140fd402e: sub rcx, r10
    rcx = t198;

    // 0x140fd4031: or r15, r14
    r15 = t199;

    // 0x140fd4038: movzx eax, al
    rax = t200;

    // 0x140fd403b: or rax, r15
    rax = t201;

    // 0x140fd4045: imul rcx, rax
    rcx = t202;

    // 0x140fd4049: add rcx, r10
    rcx = t203;

    // 0x140fd404c: mov rax, qword ptr [rbp - 0xe0]
    rax = v5116;

    // 0x140fd405a: mov sil, byte ptr [rbp - 0x90]
    rsi = t204;

    // 0x140fd4061: or r13b, sil
    r13 = t171;

    // 0x140fd4064: mov r12d, r13d
    r12 = t205;

    // 0x140fd406e: mov rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x140fd4080: setne r9b
    r9 = t206;

    // 0x140fd4084: mov rdi, qword ptr [rbp - 0x148]
    rdi = v5423;

    // 0x140fd408b: or rdi, qword ptr [rbp - 0x50]
    rdi = v7210;

    // 0x140fd408f: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3111;

    // 0x140fd4096: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5084;

    // 0x140fd409d: sub rdx, rcx
    rdx = t207;

    // 0x140fd40a0: imul rdx, rdi
    rdx = v7223;

    // 0x140fd40bc: sub rax, rcx
    rax = t208;

    // 0x140fd40bf: sub rax, rdx
    rax = t209;

    // 0x140fd40cc: add r14, rax
    r14 = t210;

    // 0x140fd40d9: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3124;

    // 0x140fd40e0: imul r13, rbx
    r13 = t211;

    // 0x140fd40e4: mov rax, qword ptr [rbp - 0x80]
    rax = v5146;

    // 0x140fd40e8: add r13, rax
    r13 = t212;

    // 0x140fd40f8: mov rax, qword ptr [rbp - 0x88]
    rax = v5392;

    // 0x140fd40ff: sub rax, qword ptr [rbp - 0xd8]
    rax = t213;

    // 0x140fd4106: add r11, rax
    r11 = t214;

    // 0x140fd4109: or r9b, sil
    r9 = t206;

    // 0x140fd410c: and r9b, r12b
    r9 = t215;

    // 0x140fd4113: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6072;

    // 0x140fd4117: or rdx, qword ptr [rbp - 0x48]
    rdx = t216;

    // 0x140fd411b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3020;

    // 0x140fd4122: mov rax, qword ptr [rbp - 0x28]
    rax = v5101;

    // 0x140fd4126: sub rax, rcx
    rax = t217;

    // 0x140fd4129: imul rax, rdi
    rax = v7358;

    // 0x140fd4131: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2807;

    // 0x140fd4135: sub rsi, rcx
    rsi = t218;

    // 0x140fd4138: sub rsi, rax
    rsi = t219;

    // 0x140fd413b: imul rsi, rdx
    rsi = t220;

    // 0x140fd4143: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3098;

    // 0x140fd414a: mov r15, qword ptr [rbp - 0x30]
    r15 = v5067;

    // 0x140fd414e: sub r15, rsi
    r15 = t221;

    // 0x140fd4151: imul r15, rdi
    r15 = v7418;

    // 0x140fd4159: imul r11, rdi
    r11 = v7319;

    // 0x140fd4167: imul rcx, rdi
    rcx = v7445;

    // 0x140fd417b: imul rax, rdi
    rax = v7453;

    // 0x140fd4186: mov r8, rdi
    r8 = v7212;

    // 0x140fd4189: mov rax, qword ptr [rbp - 0xc0]
    rax = v3059;

    // 0x140fd41b0: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3522;

    // 0x140fd41b7: add r12, r9
    r12 = v7496;

    // 0x140fd41ba: add r12, rax
    r12 = v7498;

    // 0x140fd41bd: imul r12, rdx
    r12 = t222;

    // 0x140fd41c8: sub r10, rsi
    r10 = t223;

    // 0x140fd41cb: sub r10, r15
    r10 = t224;

    // 0x140fd41ce: imul r10, rdx
    r10 = t225;

    // 0x140fd41d2: imul r14, rdx
    r14 = t226;

    // 0x140fd41d6: imul r8, qword ptr [rbp - 0xd0]
    r8 = v3124;

    // 0x140fd41ec: imul rsi, r8
    rsi = t227;

    // 0x140fd41f7: add r13, rsi
    r13 = t228;

    // 0x140fd41fa: imul r13, rdx
    r13 = t229;

    // 0x140fd4205: mov r12, qword ptr [rbp - 0x20]
    r12 = v7083;

    // 0x140fd4209: or rdx, r12
    rdx = t230;

    // 0x140fd4211: or rdx, r13
    rdx = v7610;

    // 0x140fd421b: imul r13, rdx
    r13 = t231;

    // 0x140fd421f: add r13, qword ptr [rbp - 0xe0]
    r13 = t232;

    // 0x140fd4226: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2792;

    // 0x140fd4231: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3007;

    // 0x140fd4238: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5131;

    // 0x140fd423c: sub r13, rsi
    r13 = t233;

    // 0x140fd423f: imul r13, rdx
    r13 = t234;

    // 0x140fd4243: add r13, rsi
    r13 = t235;

    // 0x140fd424a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7399;

    // 0x140fd424e: add rdx, qword ptr [rbp - 0x28]
    rdx = t236;

    // 0x140fd4252: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3020;

    // 0x140fd4259: add r8, rdx
    r8 = t237;

    // 0x140fd425c: neg rdx
    rdx = t238;

    // 0x140fd425f: imul rdx, r12
    rdx = t239;

    // 0x140fd4263: add rdx, r8
    rdx = t240;

    // 0x140fd426d: mov r8, r15
    r8 = v7640;

    // 0x140fd4270: mov rdx, rsi
    rdx = v7655;

    // 0x140fd4289: mov r12, rsi
    r12 = v7655;

    // 0x140fd42a0: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3046;

    // 0x140fd42a7: sub rdx, r12
    rdx = t241;

    // 0x140fd42aa: mov r15, qword ptr [rbp - 0xa0]
    r15 = v7105;

    // 0x140fd42b1: imul rdx, r15
    rdx = t242;

    // 0x140fd42b5: add rdx, r12
    rdx = t243;

    // 0x140fd42df: add r12, rdx
    r12 = v7839;

    // 0x140fd42e2: add rax, r9
    rax = v7486;

    // 0x140fd42e5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7514;

    // 0x140fd42ec: add r12, rdx
    r12 = v7865;

    // 0x140fd42ef: sub rax, rdx
    rax = t244;

    // 0x140fd42fc: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4647;

    // 0x140fd4307: add rsi, rax
    rsi = t245;

    // 0x140fd430a: add rdx, rax
    rdx = t246;

    // 0x140fd430d: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7891;

    // 0x140fd4312: add r12, rsi
    r12 = t247;

    // 0x140fd4315: sub rdx, rsi
    rdx = t248;

    // 0x140fd4318: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6742;

    // 0x140fd431c: imul rdx, rdi
    rdx = t249;

    // 0x140fd4320: add rdx, r12
    rdx = t250;

    // 0x140fd4334: mov r13, qword ptr [rbp - 0xa8]
    r13 = v5381;

    // 0x140fd433e: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3878;

    // 0x140fd4345: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3072;

    // 0x140fd434c: sub rdx, rsi
    rdx = t251;

    // 0x140fd434f: sub rdx, rax
    rdx = t252;

    // 0x140fd4352: mov r9, rdx
    r9 = v7975;

    // 0x140fd435f: add rdx, r9
    rdx = t253;

    // 0x140fd4362: imul rdx, r15
    rdx = t254;

    // 0x140fd4376: add rsi, rdx
    rsi = t255;

    // 0x140fd438a: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3085;

    // 0x140fd4399: mov r12, rdi
    r12 = v7927;

    // 0x140fd439c: add rax, rdx
    rax = v8038;

    // 0x140fd43a6: add r10, qword ptr [rbp - 0x30]
    r10 = t256;

    // 0x140fd43aa: mov rax, qword ptr [rbp - 0x100]
    rax = v3098;

    // 0x140fd43b1: add rax, r10
    rax = t257;

    // 0x140fd43b4: neg r10
    r10 = t258;

    // 0x140fd43b7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7083;

    // 0x140fd43bb: imul r10, rdi
    r10 = t259;

    // 0x140fd43bf: add r10, rax
    r10 = t260;

    // 0x140fd43c9: add r14, qword ptr [rbp - 0xb0]
    r14 = t261;

    // 0x140fd43d0: mov rax, qword ptr [rbp - 0xf8]
    rax = v3111;

    // 0x140fd43d7: add rax, r14
    rax = t262;

    // 0x140fd43da: neg r14
    r14 = t263;

    // 0x140fd43dd: imul r14, rdi
    r14 = t264;

    // 0x140fd43e1: add r14, rax
    r14 = t265;

    // 0x140fd43f5: imul rax, qword ptr [rbp - 0x78]
    rax = t266;

    // 0x140fd4404: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3124;

    // 0x140fd440b: imul rdx, rsi
    rdx = t267;

    // 0x140fd440f: add rax, rdx
    rax = t268;

    // 0x140fd4415: imul rbx, rsi
    rbx = t269;

    // 0x140fd4419: add rbx, qword ptr [rbp - 0x90]
    rbx = t270;

    // 0x140fd4420: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7593;

    // 0x140fd4427: add rax, rdx
    rax = t271;

    // 0x140fd442a: sub rbx, rdx
    rbx = t272;

    // 0x140fd442d: imul rbx, rdi
    rbx = t273;

    // 0x140fd4431: add rbx, rax
    rbx = t274;

    // 0x140fd443b: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6150;

    // 0x140fd4442: sub rdx, r11
    rdx = t275;

    // 0x140fd444f: add rax, rdx
    rax = t276;

    // 0x140fd4452: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6072;

    // 0x140fd4456: imul rax, rsi
    rax = t277;

    // 0x140fd445a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6641;

    // 0x140fd445e: sub rdx, r11
    rdx = t278;

    // 0x140fd4461: sub rdx, rax
    rdx = t279;

    // 0x140fd4464: mov rdi, rdx
    rdi = v8287;

    // 0x140fd4471: add rdx, rdi
    rdx = t280;

    // 0x140fd4474: add r11, qword ptr [rbp - 0x158]
    r11 = t281;

    // 0x140fd447b: add r11, rax
    r11 = t282;

    // 0x140fd4488: add rax, r11
    rax = t283;

    // 0x140fd448b: imul rdx, r12
    rdx = t284;

    // 0x140fd448f: add rax, rdx
    rax = t285;

    // 0x140fd44d0: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v2794;

    // 0x140fd44d7: mov r9, qword ptr [rbp - 0x110]
    r9 = v3033;

    // 0x140fd44e1: add rdx, rax
    rdx = v8404;

    // 0x140fd4509: mov rdi, qword ptr [rbp - 0x98]
    rdi = v7461;

    // 0x140fd4513: imul rdx, qword ptr [rbp - 0x48]
    rdx = v8453;

    // 0x140fd451b: imul rsi, rdi
    rsi = t286;

    // 0x140fd451f: sub rdi, rsi
    rdi = t287;

    // 0x140fd4522: mov r11, rsi
    r11 = v8473;

    // 0x140fd452f: add rsi, rdi
    rsi = t288;

    // 0x140fd4532: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8489;

    // 0x140fd4537: sub rdi, rsi
    rdi = t289;

    // 0x140fd453a: mov r10, rdi
    r10 = v8501;

    // 0x140fd4547: add rdi, r10
    rdi = t290;

    // 0x140fd454a: imul rdi, r12
    rdi = t291;

    // 0x140fd4554: add rcx, r11
    rcx = t292;

    // 0x140fd4557: add rcx, rsi
    rcx = t293;

    // 0x140fd455a: add rcx, rdi
    rcx = t294;

    // 0x140fd455d: add rcx, rax
    rcx = t295;

    // 0x140fd4560: add rcx, qword ptr [rbp - 0x70]
    rcx = t296;

    // 0x140fd4564: mov r12, r8
    r12 = v7739;

    // 0x140fd456e: pop rbp
    rbp = v2057;

    // 0x1403dcd16: mov rsp, r12
    rsp = v8581;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6910;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7127;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7632;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7669;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7720;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7818;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7933;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8017;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8050;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8101;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8150;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8232;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dcd26: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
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
    *(uint8_t*)0x7fff001fee77 = t304;
    *(uint8_t*)0x7fff001fee76 = t305;
    *(uint8_t*)0x7fff001fee75 = t306;
    *(uint8_t*)0x7fff001fee74 = t307;
    *(uint8_t*)0x7fff001fee73 = t308;
    *(uint8_t*)0x7fff001fee72 = t309;
    *(uint8_t*)0x7fff001fee71 = t310;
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
    *(uint8_t*)0x7fff001fee97 = t311;
    *(uint8_t*)0x7fff001fee96 = t312;
    *(uint8_t*)0x7fff001fee95 = t313;
    *(uint8_t*)0x7fff001fee94 = t314;
    *(uint8_t*)0x7fff001fee93 = t315;
    *(uint8_t*)0x7fff001fee92 = t316;
    *(uint8_t*)0x7fff001fee91 = t317;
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
    *(uint8_t*)0x7fff001feecf = t318;
    *(uint8_t*)0x7fff001feece = t319;
    *(uint8_t*)0x7fff001feecd = t320;
    *(uint8_t*)0x7fff001feecc = t321;
    *(uint8_t*)0x7fff001feecb = t322;
    *(uint8_t*)0x7fff001feeca = t323;
    *(uint8_t*)0x7fff001feec9 = t324;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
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
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t339;
    *(uint8_t*)0x7fff001fef3e = t340;
    *(uint8_t*)0x7fff001fef3d = t341;
    *(uint8_t*)0x7fff001fef3c = t342;
    *(uint8_t*)0x7fff001fef3b = t343;
    *(uint8_t*)0x7fff001fef3a = t344;
    *(uint8_t*)0x7fff001fef39 = t345;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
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
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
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
    *(uint8_t*)0x7fff001fef97 = t360;
    *(uint8_t*)0x7fff001fef96 = t361;
    *(uint8_t*)0x7fff001fef95 = t362;
    *(uint8_t*)0x7fff001fef94 = t363;
    *(uint8_t*)0x7fff001fef93 = t364;
    *(uint8_t*)0x7fff001fef92 = t365;
    *(uint8_t*)0x7fff001fef91 = t366;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t367;
    *(uint8_t*)0x7fff001fef9e = t368;
    *(uint8_t*)0x7fff001fef9d = t369;
    *(uint8_t*)0x7fff001fef9c = t370;
    *(uint8_t*)0x7fff001fef9b = t371;
    *(uint8_t*)0x7fff001fef9a = t372;
    *(uint8_t*)0x7fff001fef99 = t373;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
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

    // 0x140488293: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14013132a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14013133b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd31ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd31fe: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x83;
    *(uint8_t*)0x7fff001fed5e = 0xa6;
    *(uint8_t*)0x7fff001fed5d = 0xa1;
    *(uint8_t*)0x7fff001fed5c = 0xbe;
    *(uint8_t*)0x7fff001fed5b = 0x18;
    *(uint8_t*)0x7fff001fed5a = 0x44;
    *(uint8_t*)0x7fff001fed59 = 0xc4;
    *(uint64_t*)0x7fff001fed58 = v2794;

    // 0x140fd320a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t381;
    *(uint8_t*)0x7fff001fedfe = t382;
    *(uint8_t*)0x7fff001fedfd = t383;
    *(uint8_t*)0x7fff001fedfc = t384;
    *(uint8_t*)0x7fff001fedfb = t385;
    *(uint8_t*)0x7fff001fedfa = t386;
    *(uint8_t*)0x7fff001fedf9 = t387;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x140fd3237: cmp r12, rax
    *(bytes<0>*)<sym> = 0x221f0b9b056bc180;

    // 0x140fd3241: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2850;

    // 0x140fd3251: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6583efac543baa18;

    // 0x140fd3258: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2882;

    // 0x140fd3266: cmp r12, rax
    *(bytes<0>*)<sym> = 0x6583efac543baa17;

    // 0x140fd329c: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x140fd32a7: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t388;
    *(uint8_t*)0x7fff001fed96 = t389;
    *(uint8_t*)0x7fff001fed95 = t390;
    *(uint8_t*)0x7fff001fed94 = t391;
    *(uint8_t*)0x7fff001fed93 = t392;
    *(uint8_t*)0x7fff001fed92 = t393;
    *(uint8_t*)0x7fff001fed91 = t394;
    *(uint64_t*)0x7fff001fed90 = v2981;

    // 0x140fd32b2: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v2994;

    // 0x140fd32bd: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t395;
    *(uint8_t*)0x7fff001fed4e = t396;
    *(uint8_t*)0x7fff001fed4d = t397;
    *(uint8_t*)0x7fff001fed4c = t398;
    *(uint8_t*)0x7fff001fed4b = t399;
    *(uint8_t*)0x7fff001fed4a = t400;
    *(uint8_t*)0x7fff001fed49 = t401;
    *(uint64_t*)0x7fff001fed48 = v3007;

    // 0x140fd32cb: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = t402;
    *(uint8_t*)0x7fff001fed7e = t403;
    *(uint8_t*)0x7fff001fed7d = t404;
    *(uint8_t*)0x7fff001fed7c = t405;
    *(uint8_t*)0x7fff001fed7b = t406;
    *(uint8_t*)0x7fff001fed7a = t407;
    *(uint8_t*)0x7fff001fed79 = t408;
    *(uint64_t*)0x7fff001fed78 = v3020;

    // 0x140fd32d9: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x3d;
    *(uint64_t*)0x7fff001fed20 = v3033;

    // 0x140fd32e7: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t409;
    *(uint8_t*)0x7fff001fecbe = t410;
    *(uint8_t*)0x7fff001fecbd = t411;
    *(uint8_t*)0x7fff001fecbc = t412;
    *(uint8_t*)0x7fff001fecbb = t413;
    *(uint8_t*)0x7fff001fecba = t414;
    *(uint8_t*)0x7fff001fecb9 = t415;
    *(uint64_t*)0x7fff001fecb8 = v3046;

    // 0x140fd32f5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3059;

    // 0x140fd3303: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t416;
    *(uint8_t*)0x7fff001fecb6 = t417;
    *(uint8_t*)0x7fff001fecb5 = t418;
    *(uint8_t*)0x7fff001fecb4 = t419;
    *(uint8_t*)0x7fff001fecb3 = t420;
    *(uint8_t*)0x7fff001fecb2 = t421;
    *(uint8_t*)0x7fff001fecb1 = t422;
    *(uint64_t*)0x7fff001fecb0 = v3072;

    // 0x140fd3311: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3085;

    // 0x140fd331f: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t423;
    *(uint8_t*)0x7fff001fed36 = t424;
    *(uint8_t*)0x7fff001fed35 = t425;
    *(uint8_t*)0x7fff001fed34 = t426;
    *(uint8_t*)0x7fff001fed33 = t427;
    *(uint8_t*)0x7fff001fed32 = t428;
    *(uint8_t*)0x7fff001fed31 = t429;
    *(uint64_t*)0x7fff001fed30 = v3098;

    // 0x140fd332d: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t430;
    *(uint8_t*)0x7fff001fed3e = t431;
    *(uint8_t*)0x7fff001fed3d = t432;
    *(uint8_t*)0x7fff001fed3c = t433;
    *(uint8_t*)0x7fff001fed3b = t434;
    *(uint8_t*)0x7fff001fed3a = t435;
    *(uint8_t*)0x7fff001fed39 = t436;
    *(uint64_t*)0x7fff001fed38 = v3111;

    // 0x140fd333b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t437;
    *(uint8_t*)0x7fff001fed66 = t438;
    *(uint8_t*)0x7fff001fed65 = t439;
    *(uint8_t*)0x7fff001fed64 = t440;
    *(uint8_t*)0x7fff001fed63 = t441;
    *(uint8_t*)0x7fff001fed62 = t442;
    *(uint8_t*)0x7fff001fed61 = t443;
    *(uint64_t*)0x7fff001fed60 = v3124;

    // 0x140fd334c: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fedd7 = t416;
    *(uint8_t*)0x7fff001fedd6 = t417;
    *(uint8_t*)0x7fff001fedd5 = t418;
    *(uint8_t*)0x7fff001fedd4 = t419;
    *(uint8_t*)0x7fff001fedd3 = t420;
    *(uint8_t*)0x7fff001fedd2 = t421;
    *(uint8_t*)0x7fff001fedd1 = t422;
    *(uint64_t*)0x7fff001fedd0 = v3072;

    // 0x140fd3384: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fedd7 = t395;
    *(uint8_t*)0x7fff001fedd6 = t396;
    *(uint8_t*)0x7fff001fedd5 = t397;
    *(uint8_t*)0x7fff001fedd4 = t398;
    *(uint8_t*)0x7fff001fedd3 = t399;
    *(uint8_t*)0x7fff001fedd2 = t400;
    *(uint8_t*)0x7fff001fedd1 = t401;
    *(uint64_t*)0x7fff001fedd0 = v3007;

    // 0x140fd33bc: mov qword ptr [rsi + rdx], r10
    *(uint64_t*)0x7fff001fedd0 = v2994;

    // 0x140fd33f4: mov qword ptr [rsi + rdx], r15
    *(uint8_t*)0x7fff001fedd7 = t402;
    *(uint8_t*)0x7fff001fedd6 = t403;
    *(uint8_t*)0x7fff001fedd5 = t404;
    *(uint8_t*)0x7fff001fedd4 = t405;
    *(uint8_t*)0x7fff001fedd3 = t406;
    *(uint8_t*)0x7fff001fedd2 = t407;
    *(uint8_t*)0x7fff001fedd1 = t408;
    *(uint64_t*)0x7fff001fedd0 = v3020;

    // 0x140fd342c: mov qword ptr [rsi + rdx], r14
    *(uint8_t*)0x7fff001fedd7 = t430;
    *(uint8_t*)0x7fff001fedd6 = t431;
    *(uint8_t*)0x7fff001fedd5 = t432;
    *(uint8_t*)0x7fff001fedd4 = t433;
    *(uint8_t*)0x7fff001fedd3 = t434;
    *(uint8_t*)0x7fff001fedd2 = t435;
    *(uint8_t*)0x7fff001fedd1 = t436;
    *(uint64_t*)0x7fff001fedd0 = v3111;

    // 0x140fd3464: mov qword ptr [rsi + rdx], rbx
    *(uint8_t*)0x7fff001fedd7 = t423;
    *(uint8_t*)0x7fff001fedd6 = t424;
    *(uint8_t*)0x7fff001fedd5 = t425;
    *(uint8_t*)0x7fff001fedd4 = t426;
    *(uint8_t*)0x7fff001fedd3 = t427;
    *(uint8_t*)0x7fff001fedd2 = t428;
    *(uint8_t*)0x7fff001fedd1 = t429;
    *(uint64_t*)0x7fff001fedd0 = v3098;

    // 0x140fd34b6: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3522;

    // 0x140fd34bd: mov qword ptr [rsi + rcx], rdx
    *(uint64_t*)0x7fff001fedd0 = v3504;

    // 0x140fd34cb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc96ee6e0851904ed;

    // 0x140fd34e3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc96ee6e0851904ee;

    // 0x140fd34ef: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3587;

    // 0x140fd34fa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3604;

    // 0x140fd35ba: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3818;

    // 0x140fd35eb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3880;

    // 0x140fd3616: mov qword ptr [rbp - 0x170], r15
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v3878;

    // 0x140fd3620: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3951;

    // 0x140fd3798: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4363;

    // 0x140fd37ab: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4396;

    // 0x140fd37ba: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4427;

    // 0x140fd37d1: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4453;

    // 0x140fd37d7: mov qword ptr [r12 + r15], r9
    *(uint8_t*)0x7fff001fedd7 = 0x42;
    *(uint8_t*)0x7fff001fedd6 = 0x20;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0xe0;
    *(uint8_t*)0x7fff001fedd3 = 0x9f;
    *(uint8_t*)0x7fff001fedd2 = 0x96;
    *(uint8_t*)0x7fff001fedd1 = 0xc4;
    *(uint64_t*)0x7fff001fedd0 = v3756;

    // 0x140fd3828: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd3832: cmp rsi, r8
    *(bytes<0>*)<sym> = v4554;

    // 0x140fd384a: mov qword ptr [rbp - 0x168], r15
    *(uint8_t*)0x7fff001feccf = 0x88;
    *(uint8_t*)0x7fff001fecce = 0x60;
    *(uint8_t*)0x7fff001feccd = 0x1a;
    *(uint8_t*)0x7fff001feccc = 0xb3;
    *(uint8_t*)0x7fff001feccb = 0x7;
    *(uint8_t*)0x7fff001fecca = 0x12;
    *(uint8_t*)0x7fff001fecc9 = 0x95;
    *(uint64_t*)0x7fff001fecc8 = v4647;

    // 0x140fd387f: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4707;

    // 0x140fd39a9: cmp r15, rcx
    *(bytes<0>*)<sym> = t444;

    // 0x140fd39be: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5067;

    // 0x140fd39d4: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5084;

    // 0x140fd39ed: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5101;

    // 0x140fd39ff: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x42;
    *(uint8_t*)0x7fff001fed56 = 0x20;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0xe0;
    *(uint8_t*)0x7fff001fed53 = 0x9f;
    *(uint8_t*)0x7fff001fed52 = 0x96;
    *(uint8_t*)0x7fff001fed51 = 0xc4;
    *(uint64_t*)0x7fff001fed50 = v5116;

    // 0x140fd3a0e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x42;
    *(uint8_t*)0x7fff001fedde = 0x20;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0xe0;
    *(uint8_t*)0x7fff001feddb = 0x9f;
    *(uint8_t*)0x7fff001fedda = 0x96;
    *(uint8_t*)0x7fff001fedd9 = 0xc4;
    *(uint64_t*)0x7fff001fedd8 = v5131;

    // 0x140fd3a22: and eax, esi
    *(bytes<0>*)<sym> = t445;

    // 0x140fd3abb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xb3;
    *(uint8_t*)0x7fff001fecfe = 0xa0;
    *(uint8_t*)0x7fff001fecfd = 0xf8;
    *(uint8_t*)0x7fff001fecfc = 0x28;
    *(uint8_t*)0x7fff001fecfb = 0xd6;
    *(uint8_t*)0x7fff001fecfa = 0xe8;
    *(uint8_t*)0x7fff001fecf9 = 0x40;
    *(uint64_t*)0x7fff001fecf8 = v5317;

    // 0x140fd3adc: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xaa;
    *(uint8_t*)0x7fff001fecf6 = 0xa;
    *(uint8_t*)0x7fff001fecf5 = 0x47;
    *(uint8_t*)0x7fff001fecf4 = 0xb2;
    *(uint8_t*)0x7fff001fecf3 = 0x2;
    *(uint8_t*)0x7fff001fecf2 = 0x75;
    *(uint8_t*)0x7fff001fecf1 = 0x1d;
    *(uint64_t*)0x7fff001fecf0 = v5357;

    // 0x140fd3af8: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t446;
    *(uint8_t*)0x7fff001fedae = t447;
    *(uint8_t*)0x7fff001fedad = t448;
    *(uint8_t*)0x7fff001fedac = t449;
    *(uint8_t*)0x7fff001fedab = t450;
    *(uint8_t*)0x7fff001fedaa = t451;
    *(uint8_t*)0x7fff001feda9 = t452;
    *(uint64_t*)0x7fff001feda8 = v5392;

    // 0x140fd3b0f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5423;

    // 0x140fd3b30: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x42;
    *(uint8_t*)0x7fff001fedb6 = 0x20;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xe0;
    *(uint8_t*)0x7fff001fedb3 = 0x9f;
    *(uint8_t*)0x7fff001fedb2 = 0x96;
    *(uint8_t*)0x7fff001fedb1 = 0xc4;
    *(uint64_t*)0x7fff001fedb0 = v5146;

    // 0x140fd3b68: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xf3;
    *(uint8_t*)0x7fff001fed06 = 0xdd;
    *(uint8_t*)0x7fff001fed05 = 0xeb;
    *(uint8_t*)0x7fff001fed04 = 0x2;
    *(uint8_t*)0x7fff001fed03 = 0xcd;
    *(uint8_t*)0x7fff001fed02 = 0x94;
    *(uint8_t*)0x7fff001fed01 = 0xde;
    *(uint64_t*)0x7fff001fed00 = v5536;

    // 0x140fd3ba3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5600;

    // 0x140fd3bb4: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xf6;
    *(uint8_t*)0x7fff001fecd6 = 0x4f;
    *(uint8_t*)0x7fff001fecd5 = 0xf4;
    *(uint8_t*)0x7fff001fecd4 = 0x73;
    *(uint8_t*)0x7fff001fecd3 = 0xf;
    *(uint8_t*)0x7fff001fecd2 = 0xd7;
    *(uint8_t*)0x7fff001fecd1 = 0xa5;
    *(uint64_t*)0x7fff001fecd0 = v5631;

    // 0x140fd3cbf: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5942;

    // 0x140fd3cda: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t453;
    *(uint8_t*)0x7fff001fecde = t454;
    *(uint8_t*)0x7fff001fecdd = t455;
    *(uint8_t*)0x7fff001fecdc = t456;
    *(uint8_t*)0x7fff001fecdb = t457;
    *(uint8_t*)0x7fff001fecda = t458;
    *(uint8_t*)0x7fff001fecd9 = t459;
    *(uint64_t*)0x7fff001fecd8 = v5970;

    // 0x140fd3ce4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t460;
    *(uint8_t*)0x7fff001fed16 = t461;
    *(uint8_t*)0x7fff001fed15 = t462;
    *(uint8_t*)0x7fff001fed14 = t463;
    *(uint8_t*)0x7fff001fed13 = t464;
    *(uint8_t*)0x7fff001fed12 = t465;
    *(uint8_t*)0x7fff001fed11 = t466;
    *(uint64_t*)0x7fff001fed10 = v5989;

    // 0x140fd3cf2: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t467;
    *(uint8_t*)0x7fff001fed1e = t468;
    *(uint8_t*)0x7fff001fed1d = t469;
    *(uint8_t*)0x7fff001fed1c = t470;
    *(uint8_t*)0x7fff001fed1b = t471;
    *(uint8_t*)0x7fff001fed1a = t472;
    *(uint8_t*)0x7fff001fed19 = t473;
    *(uint64_t*)0x7fff001fed18 = v5164;

    // 0x140fd3d0a: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6039;

    // 0x140fd3d1d: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t474;
    *(uint8_t*)0x7fff001fee2e = t474;

    // 0x140fd3d21: and ecx, r11d
    *(bytes<0>*)<sym> = t475;

    // 0x140fd3d27: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t476;
    *(uint8_t*)0x7fff001fee1e = t477;
    *(uint8_t*)0x7fff001fee1d = t478;
    *(uint8_t*)0x7fff001fee1c = t479;
    *(uint8_t*)0x7fff001fee1b = t480;
    *(uint8_t*)0x7fff001fee1a = t481;
    *(uint8_t*)0x7fff001fee19 = t482;
    *(uint64_t*)0x7fff001fee18 = v6072;

    // 0x140fd3d5d: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t483;
    *(uint8_t*)0x7fff001fece6 = t484;
    *(uint8_t*)0x7fff001fece5 = t485;
    *(uint8_t*)0x7fff001fece4 = t486;
    *(uint8_t*)0x7fff001fece3 = t487;
    *(uint8_t*)0x7fff001fece2 = t488;
    *(uint8_t*)0x7fff001fece1 = t489;
    *(uint64_t*)0x7fff001fece0 = v6150;

    // 0x140fd3e7e: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0xfd;
    *(uint8_t*)0x7fff001fed8e = 0xc8;
    *(uint8_t*)0x7fff001fed8d = 0x8b;
    *(uint8_t*)0x7fff001fed8c = 0x48;
    *(uint8_t*)0x7fff001fed8b = 0x27;
    *(uint8_t*)0x7fff001fed8a = 0x2b;
    *(uint8_t*)0x7fff001fed89 = 0x74;
    *(uint64_t*)0x7fff001fed88 = v5381;

    // 0x140fd3e8b: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xd6;

    // 0x140fd3e9b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6525;

    // 0x140fd3ed9: mov qword ptr [rbx + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0x88;
    *(uint8_t*)0x7fff001ff00e = 0x60;
    *(uint8_t*)0x7fff001ff00d = 0x1a;
    *(uint8_t*)0x7fff001ff00c = 0xb3;
    *(uint8_t*)0x7fff001ff00b = 0x7;
    *(uint8_t*)0x7fff001ff00a = 0x12;
    *(uint8_t*)0x7fff001ff009 = 0x95;
    *(uint64_t*)0x7fff001ff008 = v6600;

    // 0x140fd3ee0: and ebx, r14d
    *(bytes<0>*)<sym> = t490;

    // 0x140fd3ef4: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t491;
    *(uint8_t*)0x7fff001fedf6 = t492;
    *(uint8_t*)0x7fff001fedf5 = t493;
    *(uint8_t*)0x7fff001fedf4 = t494;
    *(uint8_t*)0x7fff001fedf3 = t495;
    *(uint8_t*)0x7fff001fedf2 = t496;
    *(uint8_t*)0x7fff001fedf1 = t497;
    *(uint64_t*)0x7fff001fedf0 = v6641;

    // 0x140fd3f35: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t498;
    *(uint8_t*)0x7fff001fedc6 = t499;
    *(uint8_t*)0x7fff001fedc5 = t500;
    *(uint8_t*)0x7fff001fedc4 = t501;
    *(uint8_t*)0x7fff001fedc3 = t502;
    *(uint8_t*)0x7fff001fedc2 = t503;
    *(uint8_t*)0x7fff001fedc1 = t504;
    *(uint64_t*)0x7fff001fedc0 = v6744;

    // 0x140fd3f5d: mov eax, r13d
    *(bytes<0>*)<sym> = t505;

    // 0x140fd3fa8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t506;
    *(uint8_t*)0x7fff001fedce = t507;
    *(uint8_t*)0x7fff001fedcd = t508;
    *(uint8_t*)0x7fff001fedcc = t509;
    *(uint8_t*)0x7fff001fedcb = t510;
    *(uint8_t*)0x7fff001fedca = t511;
    *(uint8_t*)0x7fff001fedc9 = t512;
    *(uint64_t*)0x7fff001fedc8 = v6742;

    // 0x140fd3fee: and esi, 0xeefd95
    *(bytes<0>*)<sym> = t513;

    // 0x140fd3ff4: cmp r9, r8
    *(bytes<0>*)<sym> = t514;

    // 0x140fd3ff7: adc r10d, 0
    *(bytes<0>*)<sym> = t515;

    // 0x140fd3ffe: cmp r9, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x140fd4001: sbb r10d, esi
    *(bytes<0>*)<sym> = t517;

    // 0x140fd4004: add r10d, 0x777eca
    *(bytes<0>*)<sym> = t518;

    // 0x140fd4034: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t519;
    *(uint8_t*)0x7fff001fee16 = t520;
    *(uint8_t*)0x7fff001fee15 = t521;
    *(uint8_t*)0x7fff001fee14 = t522;
    *(uint8_t*)0x7fff001fee13 = t523;
    *(uint8_t*)0x7fff001fee12 = t524;
    *(uint8_t*)0x7fff001fee11 = t525;
    *(uint64_t*)0x7fff001fee10 = v7083;

    // 0x140fd4038: movzx eax, al
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x140fd403e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t528;
    *(uint8_t*)0x7fff001fed96 = t529;
    *(uint8_t*)0x7fff001fed95 = t530;
    *(uint8_t*)0x7fff001fed94 = t531;
    *(uint8_t*)0x7fff001fed93 = t532;
    *(uint8_t*)0x7fff001fed92 = t533;
    *(uint8_t*)0x7fff001fed91 = t534;
    *(uint64_t*)0x7fff001fed90 = v7105;

    // 0x140fd4053: sub qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xbd;
    *(uint8_t*)0x7fff001fed2e = 0xe0;
    *(uint8_t*)0x7fff001fed2d = 0x5f;
    *(uint8_t*)0x7fff001fed2c = 0x1f;
    *(uint8_t*)0x7fff001fed2b = 0x60;
    *(uint8_t*)0x7fff001fed2a = 0x69;
    *(uint8_t*)0x7fff001fed29 = 0x3f;
    *(uint64_t*)0x7fff001fed28 = 0xbde05f1f60693f2c;

    // 0x140fd4064: mov r12d, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x140fd4075: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t498;
    *(uint8_t*)0x7fff001fee46 = t499;
    *(uint8_t*)0x7fff001fee45 = t500;
    *(uint8_t*)0x7fff001fee44 = t501;
    *(uint8_t*)0x7fff001fee43 = t502;
    *(uint8_t*)0x7fff001fee42 = t503;
    *(uint8_t*)0x7fff001fee41 = t504;
    *(uint64_t*)0x7fff001fee40 = v6744;

    // 0x140fd4078: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
    *(uint64_t*)0x7fff001fee48 = v6910;

    // 0x140fd407c: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t543;
    *(uint8_t*)0x7fff001fee76 = t544;
    *(uint8_t*)0x7fff001fee75 = t545;
    *(uint8_t*)0x7fff001fee74 = t546;
    *(uint8_t*)0x7fff001fee73 = t547;
    *(uint8_t*)0x7fff001fee72 = t548;
    *(uint8_t*)0x7fff001fee71 = t549;
    *(uint64_t*)0x7fff001fee70 = v7127;

    // 0x140fd40a4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t550;
    *(uint8_t*)0x7fff001fed86 = t551;
    *(uint8_t*)0x7fff001fed85 = t552;
    *(uint8_t*)0x7fff001fed84 = t553;
    *(uint8_t*)0x7fff001fed83 = t554;
    *(uint8_t*)0x7fff001fed82 = t555;
    *(uint8_t*)0x7fff001fed81 = t556;
    *(uint64_t*)0x7fff001fed80 = v7231;

    // 0x140fd412d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t557;
    *(uint8_t*)0x7fff001fee0e = t558;
    *(uint8_t*)0x7fff001fee0d = t559;
    *(uint8_t*)0x7fff001fee0c = t560;
    *(uint8_t*)0x7fff001fee0b = t561;
    *(uint8_t*)0x7fff001fee0a = t562;
    *(uint8_t*)0x7fff001fee09 = t563;
    *(uint64_t*)0x7fff001fee08 = v7366;

    // 0x140fd413f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t564;
    *(uint8_t*)0x7fff001fedfe = t565;
    *(uint8_t*)0x7fff001fedfd = t566;
    *(uint8_t*)0x7fff001fedfc = t567;
    *(uint8_t*)0x7fff001fedfb = t568;
    *(uint8_t*)0x7fff001fedfa = t569;
    *(uint8_t*)0x7fff001fedf9 = t570;
    *(uint64_t*)0x7fff001fedf8 = v7399;

    // 0x140fd4155: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = t571;
    *(uint8_t*)0x7fff001fee06 = t572;
    *(uint8_t*)0x7fff001fee05 = t573;
    *(uint8_t*)0x7fff001fee04 = t574;
    *(uint8_t*)0x7fff001fee03 = t575;
    *(uint8_t*)0x7fff001fee02 = t576;
    *(uint8_t*)0x7fff001fee01 = t577;
    *(uint64_t*)0x7fff001fee00 = v7426;

    // 0x140fd417f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xcf;
    *(uint8_t*)0x7fff001fed9e = 0x20;
    *(uint8_t*)0x7fff001fed9d = 0x6a;
    *(uint8_t*)0x7fff001fed9c = 0x6b;
    *(uint8_t*)0x7fff001fed9b = 0xa;
    *(uint8_t*)0x7fff001fed9a = 0x2b;
    *(uint8_t*)0x7fff001fed99 = 0x84;
    *(uint64_t*)0x7fff001fed98 = v7461;

    // 0x140fd41c1: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t578;
    *(uint8_t*)0x7fff001fed6e = t579;
    *(uint8_t*)0x7fff001fed6d = t580;
    *(uint8_t*)0x7fff001fed6c = t581;
    *(uint8_t*)0x7fff001fed6b = t582;
    *(uint8_t*)0x7fff001fed6a = t583;
    *(uint8_t*)0x7fff001fed69 = t584;
    *(uint64_t*)0x7fff001fed68 = v7514;

    // 0x140fd41de: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t585;
    *(uint8_t*)0x7fff001fedbe = t586;
    *(uint8_t*)0x7fff001fedbd = t587;
    *(uint8_t*)0x7fff001fedbc = t588;
    *(uint8_t*)0x7fff001fedbb = t589;
    *(uint8_t*)0x7fff001fedba = t590;
    *(uint8_t*)0x7fff001fedb9 = t591;
    *(uint64_t*)0x7fff001fedb8 = v7553;

    // 0x140fd41f0: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t592;
    *(uint8_t*)0x7fff001feda6 = t593;
    *(uint8_t*)0x7fff001feda5 = t594;
    *(uint8_t*)0x7fff001feda4 = t595;
    *(uint8_t*)0x7fff001feda3 = t596;
    *(uint8_t*)0x7fff001feda2 = t597;
    *(uint8_t*)0x7fff001feda1 = t598;
    *(uint64_t*)0x7fff001feda0 = v7570;

    // 0x140fd41fe: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = t599;
    *(uint8_t*)0x7fff001fedae = t600;
    *(uint8_t*)0x7fff001fedad = t601;
    *(uint8_t*)0x7fff001fedac = t602;
    *(uint8_t*)0x7fff001fedab = t603;
    *(uint8_t*)0x7fff001fedaa = t604;
    *(uint8_t*)0x7fff001feda9 = t605;
    *(uint64_t*)0x7fff001feda8 = v7593;

    // 0x140fd422d: mov qword ptr [r15 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t606;
    *(uint8_t*)0x7fff001fee8e = t607;
    *(uint8_t*)0x7fff001fee8d = t608;
    *(uint8_t*)0x7fff001fee8c = t609;
    *(uint8_t*)0x7fff001fee8b = t610;
    *(uint8_t*)0x7fff001fee8a = t611;
    *(uint8_t*)0x7fff001fee89 = t612;
    *(uint64_t*)0x7fff001fee88 = v7632;

    // 0x140fd4246: mov qword ptr [r15 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t613;
    *(uint8_t*)0x7fff001fee96 = t614;
    *(uint8_t*)0x7fff001fee95 = t615;
    *(uint8_t*)0x7fff001fee94 = t616;
    *(uint8_t*)0x7fff001fee93 = t617;
    *(uint8_t*)0x7fff001fee92 = t618;
    *(uint8_t*)0x7fff001fee91 = t619;
    *(uint64_t*)0x7fff001fee90 = v7669;

    // 0x140fd4266: mov qword ptr [r15 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t620;
    *(uint8_t*)0x7fff001feece = t621;
    *(uint8_t*)0x7fff001feecd = t622;
    *(uint8_t*)0x7fff001feecc = t623;
    *(uint8_t*)0x7fff001feecb = t624;
    *(uint8_t*)0x7fff001feeca = t625;
    *(uint8_t*)0x7fff001feec9 = t626;
    *(uint64_t*)0x7fff001feec8 = v7720;

    // 0x140fd42b8: mov qword ptr [r8 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t627;
    *(uint8_t*)0x7fff001fef2e = t628;
    *(uint8_t*)0x7fff001fef2d = t629;
    *(uint8_t*)0x7fff001fef2c = t630;
    *(uint8_t*)0x7fff001fef2b = t631;
    *(uint8_t*)0x7fff001fef2a = t632;
    *(uint8_t*)0x7fff001fef29 = t633;
    *(uint64_t*)0x7fff001fef28 = v7818;

    // 0x140fd4323: mov qword ptr [r8 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t634;
    *(uint8_t*)0x7fff001fef36 = t635;
    *(uint8_t*)0x7fff001fef35 = t636;
    *(uint8_t*)0x7fff001fef34 = t637;
    *(uint8_t*)0x7fff001fef33 = t638;
    *(uint8_t*)0x7fff001fef32 = t639;
    *(uint8_t*)0x7fff001fef31 = t640;
    *(uint64_t*)0x7fff001fef30 = v7933;

    // 0x140fd4379: mov qword ptr [r8 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t641;
    *(uint8_t*)0x7fff001fef46 = t642;
    *(uint8_t*)0x7fff001fef45 = t643;
    *(uint8_t*)0x7fff001fef44 = t644;
    *(uint8_t*)0x7fff001fef43 = t645;
    *(uint8_t*)0x7fff001fef42 = t646;
    *(uint8_t*)0x7fff001fef41 = t647;
    *(uint64_t*)0x7fff001fef40 = v8017;

    // 0x140fd439f: mov qword ptr [r8 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8050;

    // 0x140fd43c2: mov qword ptr [r8 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t648;
    *(uint8_t*)0x7fff001fef96 = t649;
    *(uint8_t*)0x7fff001fef95 = t650;
    *(uint8_t*)0x7fff001fef94 = t651;
    *(uint8_t*)0x7fff001fef93 = t652;
    *(uint8_t*)0x7fff001fef92 = t653;
    *(uint8_t*)0x7fff001fef91 = t654;
    *(uint64_t*)0x7fff001fef90 = v8101;

    // 0x140fd43e4: mov qword ptr [r8 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t655;
    *(uint8_t*)0x7fff001fef9e = t656;
    *(uint8_t*)0x7fff001fef9d = t657;
    *(uint8_t*)0x7fff001fef9c = t658;
    *(uint8_t*)0x7fff001fef9b = t659;
    *(uint8_t*)0x7fff001fef9a = t660;
    *(uint8_t*)0x7fff001fef99 = t661;
    *(uint64_t*)0x7fff001fef98 = v8150;

    // 0x140fd4434: mov qword ptr [r8 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t662;
    *(uint8_t*)0x7fff001fefb6 = t663;
    *(uint8_t*)0x7fff001fefb5 = t664;
    *(uint8_t*)0x7fff001fefb4 = t665;
    *(uint8_t*)0x7fff001fefb3 = t666;
    *(uint8_t*)0x7fff001fefb2 = t667;
    *(uint8_t*)0x7fff001fefb1 = t668;
    *(uint64_t*)0x7fff001fefb0 = v8232;

    // 0x140fd4492: mov qword ptr [r8 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t669;
    *(uint8_t*)0x7fff001fefde = t670;
    *(uint8_t*)0x7fff001fefdd = t671;
    *(uint8_t*)0x7fff001fefdc = t672;
    *(uint8_t*)0x7fff001fefdb = t673;
    *(uint8_t*)0x7fff001fefda = t674;
    *(uint8_t*)0x7fff001fefd9 = t675;
    *(uint64_t*)0x7fff001fefd8 = v8337;

    // 0x140fd44b3: mov qword ptr [r8 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0x57;
    *(uint8_t*)0x7fff001fefe5 = 0x6;
    *(uint8_t*)0x7fff001fefe4 = 0xb1;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0xb9;
    *(uint8_t*)0x7fff001fefe1 = 0x7d;
    *(uint64_t*)0x7fff001fefe0 = v8367;

    // 0x140fd44f8: mov qword ptr [r8 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x42;
    *(uint8_t*)0x7fff001fefe9 = 0x8a;
    *(uint64_t*)0x7fff001fefe8 = v8430;

    // 0x1403dcd19: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x1403dcd1e;

    // 0x1403dcd26: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x1403dcd2a;

    // 0x88601ab307129513: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t676;
    *(uint8_t*)0x88601ab307129513 = t676;

    // 0x88601ab307129515: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t677;
    *(uint8_t*)0x88601ab307129513 = t677;

    // 0x88601ab307129517: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t678;
    *(uint8_t*)0x88601ab307129513 = t678;

    // 0x88601ab307129519: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t679;
    *(uint8_t*)0x88601ab307129513 = t679;

    // 0x88601ab30712951b: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t680;
    *(uint8_t*)0x88601ab307129513 = t680;

    // 0x88601ab30712951d: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t681;
    *(uint8_t*)0x88601ab307129513 = t681;

    // 0x88601ab30712951f: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t682;
    *(uint8_t*)0x88601ab307129513 = t682;

    // 0x88601ab307129521: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t683;
    *(uint8_t*)0x88601ab307129513 = t683;

    // 0x88601ab307129523: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t684;
    *(uint8_t*)0x88601ab307129513 = t684;

    // 0x88601ab307129525: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t685;
    *(uint8_t*)0x88601ab307129513 = t685;

    // 0x88601ab307129527: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t686;
    *(uint8_t*)0x88601ab307129513 = t686;

    // 0x88601ab307129529: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t687;
    *(uint8_t*)0x88601ab307129513 = t687;

    // 0x88601ab30712952b: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t688;
    *(uint8_t*)0x88601ab307129513 = t688;

    // 0x88601ab30712952d: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t689;
    *(uint8_t*)0x88601ab307129513 = t689;

    // 0x88601ab30712952f: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t690;
    *(uint8_t*)0x88601ab307129513 = t690;

    // 0x88601ab307129531: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t691;
    *(uint8_t*)0x88601ab307129513 = t691;

    // 0x88601ab307129533: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t692;
    *(uint8_t*)0x88601ab307129513 = t692;

    // 0x88601ab307129535: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t693;
    *(uint8_t*)0x88601ab307129513 = t693;

    // 0x88601ab307129537: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t694;
    *(uint8_t*)0x88601ab307129513 = t694;

    // 0x88601ab307129539: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t695;
    *(uint8_t*)0x88601ab307129513 = t695;

    // 0x88601ab30712953b: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t696;
    *(uint8_t*)0x88601ab307129513 = t696;

    // 0x88601ab30712953d: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t697;
    *(uint8_t*)0x88601ab307129513 = t697;

    // 0x88601ab30712953f: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t698;
    *(uint8_t*)0x88601ab307129513 = t698;

    // 0x88601ab307129541: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t699;
    *(uint8_t*)0x88601ab307129513 = t699;

    // 0x88601ab307129543: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t700;
    *(uint8_t*)0x88601ab307129513 = t700;

    // 0x88601ab307129545: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t701;
    *(uint8_t*)0x88601ab307129513 = t701;

    // 0x88601ab307129547: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t702;
    *(uint8_t*)0x88601ab307129513 = t702;

    // 0x88601ab307129549: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t703;
    *(uint8_t*)0x88601ab307129513 = t703;

    // 0x88601ab30712954b: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t704;
    *(uint8_t*)0x88601ab307129513 = t704;

    // 0x88601ab30712954d: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t705;
    *(uint8_t*)0x88601ab307129513 = t705;

    // 0x88601ab30712954f: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t706;
    *(uint8_t*)0x88601ab307129513 = t706;

    // 0x88601ab307129551: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t707;
    *(uint8_t*)0x88601ab307129513 = t707;

    // 0x88601ab307129553: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t708;
    *(uint8_t*)0x88601ab307129513 = t708;

    // 0x88601ab307129555: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t709;
    *(uint8_t*)0x88601ab307129513 = t709;

    // 0x88601ab307129557: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t710;
    *(uint8_t*)0x88601ab307129513 = t710;

    // 0x88601ab307129559: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t711;
    *(uint8_t*)0x88601ab307129513 = t711;

    // 0x88601ab30712955b: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t712;
    *(uint8_t*)0x88601ab307129513 = t712;

    // 0x88601ab30712955d: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t713;
    *(uint8_t*)0x88601ab307129513 = t713;

    // 0x88601ab30712955f: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t714;
    *(uint8_t*)0x88601ab307129513 = t714;

    // 0x88601ab307129561: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t715;
    *(uint8_t*)0x88601ab307129513 = t715;

    // 0x88601ab307129563: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t716;
    *(uint8_t*)0x88601ab307129513 = t716;

    // 0x88601ab307129565: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t717;
    *(uint8_t*)0x88601ab307129513 = t717;

    // 0x88601ab307129567: add byte ptr [rax], al
    *(uint8_t*)0x88601ab307129513 = t718;
    *(uint8_t*)0x88601ab307129513 = t718;
```
