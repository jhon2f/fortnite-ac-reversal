# Devirtualized pseudocode — chain driver_140411b99

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140411b99` |
| seed | `0xda6e042a03b8ae51` |
| insns_emulated | `1531` |
| expected_insns | `1344` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1396 |
| raw mem_writes | 1448 |
| stmts after lifting | 2844 |
| constant-only writes before fold | 1607 |
| constant-only writes after fold  | 1607 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 1038 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc7ac1462e6ef78ba
   r13 = 0x8681c1b2370bded3
   rsp = 0x7fff001fee70
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v4706 ^ v4702)
    t2 = (v4708 * v4702)
    t3 = (v4719 >> 0x3c)
    t4 = (v4728 >> 0x20)
    t5 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
    t6 = (v4737 ^ v4715)
    t7 = (v4755 * v4702)
    t8 = (v4768 ^ v4766)
    t9 = (v4770 * v4766)
   t10 = (v4781 >> 0x3c)
   t11 = (v4790 >> 0x20)
   t12 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t13 = (v4799 ^ v4777)
   t14 = (v4806 * v4766)
   t15 = (v4813 ^ v4762)
   t16 = (v4824 ^ v4817)
   t17 = (v4835 ^ v4833)
   t18 = (v4837 * v4833)
   t19 = (v4848 >> 0x3c)
   t20 = (v4857 >> 0x20)
   t21 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t22 = (v4866 ^ v4844)
   t23 = (v4873 * v4833)
   t24 = (v4880 ^ v4762)
   t25 = (v4891 ^ v4884)
   t26 = (v4893 | v4826)
   t27 = concat(extract<63:8>(v4826), ((v4973 == 1) ? 0x1 : 0x0))
   t28 = (v4979 ^ v4977)
   t29 = (v4981 * v4977)
   t30 = (v4992 >> 0x3c)
   t31 = (v5001 >> 0x20)
   t32 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t33 = (v5010 ^ v4988)
   t34 = (v5017 * v4977)
   t35 = (v5024 ^ v4762)
   t36 = concat(0x0, ((v5057 == 1) ? 0x1 : 0x0))
   t37 = (v5067 ^ v5065)
   t38 = (v5069 * v5065)
   t39 = (v5080 >> 0x3c)
   t40 = (v5089 >> 0x20)
   t41 = (v5091 >> (zext<64>(extract<7:0>(v5082)) & 0x3f))
   t42 = (v5098 ^ v5076)
   t43 = (v5125 * v5065)
   t44 = (v5132 ^ v4762)
   t45 = (v5160 ^ v5156)
   t46 = (v5162 * v5156)
   t47 = (v5173 >> 0x3c)
   t48 = (v5182 >> 0x20)
   t49 = (v5184 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
   t50 = (v5200 ^ v5198)
   t51 = (v5202 * v5198)
   t52 = (v5213 >> 0x3c)
   t53 = (v5222 >> 0x20)
   t54 = (v5224 >> (zext<64>(extract<7:0>(v5215)) & 0x3f))
   t55 = (v5191 ^ v5169)
   t56 = (v5238 * v5156)
   t57 = (v5231 ^ v5209)
   t58 = (v5249 * v5198)
   t59 = (v5245 ^ v5256)
   t60 = (v5267 ^ v5260)
   t61 = (v5278 ^ v5276)
   t62 = (v5280 * v5276)
   t63 = (v5291 >> 0x3c)
   t64 = (v5300 >> 0x20)
   t65 = (v5302 >> (zext<64>(extract<7:0>(v5293)) & 0x3f))
   t66 = (v5309 ^ v5287)
   t67 = (v5316 * v5276)
   t68 = (v5323 ^ v5256)
   t69 = (v5334 ^ v5327)
   t70 = (v5353 + v5143)
   t71 = (v5336 | v5269)
   t72 = concat(extract<63:8>(v5269), ((v5426 == 1) ? 0x1 : 0x0))
   t73 = concat(extract<63:8>(v5269), 0x0)
   t74 = (v5441 ^ v5437)
   t75 = (v5443 * v5437)
   t76 = (v5454 >> 0x3c)
   t77 = (v5463 >> 0x20)
   t78 = (v5465 >> (zext<64>(extract<7:0>(v5456)) & 0x3f))
   t79 = (v5472 ^ v5450)
   t80 = (v5479 * v5437)
   t81 = (v5486 ^ v5256)
   t82 = concat(0x0, ((v5512 == 1) ? 0x1 : 0x0))
   t83 = (v5520 ^ v5518)
   t84 = (v5522 * v5518)
   t85 = (v5533 >> 0x3c)
   t86 = (v5542 >> 0x20)
   t87 = (v5544 >> (zext<64>(extract<7:0>(v5535)) & 0x3f))
   t88 = (v5551 ^ v5529)
   t89 = (v5578 * v5518)
   t90 = (v5585 ^ v5256)
   t91 = (v5617 + v5609)
   t92 = (v5658 ^ v5654)
   t93 = (v5660 * v5654)
   t94 = (v5671 >> 0x3c)
   t95 = (v5680 >> 0x20)
   t96 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t97 = (v5689 ^ v5667)
   t98 = (v5706 * v5654)
   t99 = (v5719 ^ v5717)
  t100 = (v5723 * v5717)
  t101 = (v5734 >> 0x3c)
  t102 = (v5743 >> 0x20)
  t103 = (v5745 >> (zext<64>(extract<7:0>(v5736)) & 0x3f))
  t104 = (v5752 ^ v5730)
  t105 = (v5759 * v5717)
  t106 = (v5713 ^ v5766)
  t107 = (v5779 ^ v5777)
  t108 = (v5781 * v5777)
  t109 = (v5792 >> 0x3c)
  t110 = (v5801 >> 0x20)
  t111 = (v5803 >> (zext<64>(extract<7:0>(v5794)) & 0x3f))
  t112 = (v5817 ^ v5770)
  t113 = (v5810 ^ v5788)
  t114 = (v5826 * v5777)
  t115 = (v5833 ^ v5766)
  t116 = (v5844 ^ v5837)
  t117 = (v5846 | v5819)
  t118 = (v5862 ^ v5860)
  t119 = (v5864 * v5860)
  t120 = (v5875 >> 0x3c)
  t121 = (v5884 >> 0x20)
  t122 = (v5886 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
  t123 = (v5893 ^ v5871)
  t124 = (v5900 * v5860)
  t125 = (v5907 ^ v5766)
  t126 = (v5918 ^ v5911)
  t127 = (v5920 | v5853)
  t128 = concat(0x0, ((v5960 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v5964)
  t130 = (v6182 - v6189)
  t131 = (v6199 + v6191)
  t132 = (v6215 - v6189)
  t133 = (v6238 + v6230)
  t134 = (v6268 - v6270)
  t135 = concat(extract<63:8>(v6260), 0x0)
  t136 = concat(extract<63:8>(v6304), 0x0)
  t137 = (v6480 - v6615)
  t138 = (v6640 - v6615)
  t139 = (v6693 - v6700)
  t140 = (v6710 + v6702)
  t141 = (v6766 + v5136)
  t142 = (v6806 + v6798)
  t143 = (v6988 + v5589)
  t144 = (v7376 ^ v7668)
  t145 = (v7672 * v7668)
  t146 = (v7683 >> 0x3c)
  t147 = (v7692 >> 0x20)
  t148 = (v7694 >> (zext<64>(extract<7:0>(v7685)) & 0x3f))
  t149 = (v7710 ^ v7708)
  t150 = (v7712 * v7708)
  t151 = (v7723 >> 0x3c)
  t152 = (v7732 >> 0x20)
  t153 = (v7734 >> (zext<64>(extract<7:0>(v7725)) & 0x3f))
  t154 = (v7701 ^ v7679)
  t155 = (v7748 * v7668)
  t156 = (v7741 ^ v7719)
  t157 = (v7759 * v7708)
  t158 = (v7766 ^ v7755)
  t159 = (v7777 + v7770)
  t160 = (v7789 ^ v7787)
  t161 = (v7791 * v7787)
  t162 = (v7802 >> 0x3c)
  t163 = (v7811 >> 0x20)
  t164 = (v7813 >> (zext<64>(extract<7:0>(v7804)) & 0x3f))
  t165 = (v7820 ^ v7798)
  t166 = (v7827 * v7787)
  t167 = (v7834 ^ v7755)
  t168 = (v7845 ^ v7838)
  t169 = (v7856 ^ v7854)
  t170 = (v7869 * v7854)
  t171 = (v7880 >> 0x3c)
  t172 = (v7889 >> 0x20)
  t173 = (v7891 >> (zext<64>(extract<7:0>(v7882)) & 0x3f))
  t174 = (v7898 ^ v7876)
  t175 = (v7905 * v7854)
  t176 = (v7912 ^ v7755)
  t177 = (v7923 ^ v7916)
  t178 = (v7925 | v7847)
  t179 = concat(0x0, ((v7990 == 1) ? 0x1 : 0x0))
  t180 = (v8011 ^ v8009)
  t181 = (v8013 * v8009)
  t182 = (v8024 >> 0x3c)
  t183 = (v8033 >> 0x20)
  t184 = (v8035 >> (zext<64>(extract<7:0>(v8026)) & 0x3f))
  t185 = (v8042 ^ v8020)
  t186 = (v8069 * v8009)
  t187 = (v8076 ^ v7755)
  t188 = concat(0x0, ((v8102 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v8106)
  t190 = (v8107 * v7779)
  t191 = (v8143 ^ v8139)
  t192 = (v8145 * v8139)
  t193 = (v8156 >> 0x3c)
  t194 = (v8165 >> 0x20)
  t195 = (v8167 >> (zext<64>(extract<7:0>(v8158)) & 0x3f))
  t196 = (v8174 ^ v8152)
  t197 = (v8196 * v8139)
  t198 = (v8209 ^ v8207)
  t199 = (v8213 * v8207)
  t200 = (v8224 >> 0x3c)
  t201 = (v8233 >> 0x20)
  t202 = (v8235 >> (zext<64>(extract<7:0>(v8226)) & 0x3f))
  t203 = (v8242 ^ v8220)
  t204 = (v8249 * v8207)
  t205 = (v8256 ^ v8203)
  t206 = (v8267 ^ v8260)
  t207 = (v8278 ^ v8276)
  t208 = (v8280 * v8276)
  t209 = (v8291 >> 0x3c)
  t210 = (v8300 >> 0x20)
  t211 = (v8302 >> (zext<64>(extract<7:0>(v8293)) & 0x3f))
  t212 = (v8309 ^ v8287)
  t213 = (v8316 * v8276)
  t214 = (v8323 ^ v8203)
  t215 = (v8336 ^ v8334)
  t216 = (v8338 * v8334)
  t217 = (v8349 >> 0x3c)
  t218 = (v8358 >> 0x20)
  t219 = (v8360 >> (zext<64>(extract<7:0>(v8351)) & 0x3f))
  t220 = (v8374 ^ v8327)
  t221 = (v8376 | v8269)
  t222 = (v8367 ^ v8345)
  t223 = (v8390 * v8334)
  t224 = (v8397 ^ v8203)
  t225 = (v8408 ^ v8401)
  t226 = (v8428 - v8114)
  t227 = (v8430 + v8438)
  t228 = (v8410 | v8383)
  t229 = concat(0x0, ((v8457 == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v8463)
  t231 = (v8486 ^ v8484)
  t232 = (v8488 * v8484)
  t233 = (v8499 >> 0x3c)
  t234 = (v8519 >> 0x20)
  t235 = (v8521 >> (zext<64>(extract<7:0>(v8501)) & 0x3f))
  t236 = (v8528 ^ v8495)
  t237 = (v8535 * v8484)
  t238 = (v8542 ^ v8203)
  t239 = (v8448 + v8114)
  t240 = (v8561 - v8553)
  t241 = (v8571 + v8563)
  t242 = (v8583 ^ v8581)
  t243 = (v8585 * v8581)
  t244 = (v8596 >> 0x3c)
  t245 = (v8605 >> 0x20)
  t246 = (v8607 >> (zext<64>(extract<7:0>(v8598)) & 0x3f))
  t247 = (v8614 ^ v8592)
  t248 = (v8630 ^ v8628)
  t249 = (v8632 * v8628)
  t250 = (v8643 >> 0x3c)
  t251 = (v8652 >> 0x20)
  t252 = (v8654 >> (zext<64>(extract<7:0>(v8645)) & 0x3f))
  t253 = (v8621 * v8581)
  t254 = (v8661 ^ v8639)
  t255 = (v8672 * v8628)
  t256 = (v8668 ^ v8679)
  t257 = (v8692 ^ v8690)
  t258 = (v8694 * v8690)
  t259 = (v8705 >> 0x3c)
  t260 = (v8714 >> 0x20)
  t261 = (v8716 >> (zext<64>(extract<7:0>(v8707)) & 0x3f))
  t262 = (v8730 ^ v8683)
  t263 = (v8723 ^ v8701)
  t264 = (v8739 * v8690)
  t265 = (v8746 ^ v8679)
  t266 = (v8757 ^ v8750)
  t267 = (v8759 | v8732)
  t268 = (v8775 ^ v8773)
  t269 = (v8777 * v8773)
  t270 = (v8788 >> 0x3c)
  t271 = (v8797 >> 0x20)
  t272 = (v8799 >> (zext<64>(extract<7:0>(v8790)) & 0x3f))
  t273 = (v8806 ^ v8784)
  t274 = (v8813 * v8773)
  t275 = (v8820 ^ v8679)
  t276 = (v8831 ^ v8824)
  t277 = (v8573 * v8471)
  t278 = (v8553 + v8840)
  t279 = (v8857 - v8855)
  t280 = (v8833 | v8766)
  t281 = concat(0x0, ((v8885 == 1) ? 0x1 : 0x0))
  t282 = (v8891 ^ v8889)
  t283 = (v8893 * v8889)
  t284 = (v8904 >> 0x3c)
  t285 = (v8913 >> 0x20)
  t286 = (v8915 >> (zext<64>(extract<7:0>(v8906)) & 0x3f))
  t287 = zext<?>(v8929)
  t288 = (v8922 ^ v8900)
  t289 = (v8937 * v8889)
  t290 = (v8944 ^ v8679)
  t291 = (v8948 - v8553)
  t292 = (v8955 - v8840)
  t293 = (v8963 - v8869)
  t294 = (v8979 + v8971)
  t295 = (v8855 + v8989)
  t296 = (v8991 + v8869)
  t297 = (v8981 * v8930)
  t298 = (v8999 + v9011)
  t299 = (v9013 + v9007)
  t300 = (v8930 | v8867)
  t301 = (v9038 - v9036)
  t302 = (v9040 * v9029)
  t303 = (v9048 + v9036)
  t304 = (v8421 | v9105)
  t305 = (v9086 * v9107)
  t306 = (v9114 + v9118)
  t307 = (v9118 - v9128)
  t308 = (v9130 + v9098)
  t309 = (v9146 + v9138)
  t310 = (v9148 * v9029)
  t311 = (v9156 + v9128)
  t312 = (v9181 - v9183)
  t313 = (v9193 | v9107)
  t314 = (v9195 * v9185)
  t315 = (v9202 + v9183)
  t316 = (v9227 - v9234)
  t317 = (v9244 + v9236)
  t318 = (v9246 * v9029)
  t319 = (v9254 + v9234)
  t320 = (v9298 * v9107)
  t321 = -(v9306)
  t322 = (v9320 * v9029)
  t323 = (v9328 + v9306)
  t324 = (v9359 - v9361)
  t325 = (v9363 * v9029)
  t326 = (v9371 + v9361)
  t327 = (v9407 + v8546)
  t328 = (v9409 * v9105)
  t329 = (v9423 + v9417)
  t330 = (v9107 * v9452)
  t331 = (v9458 + v9454)
  t332 = (v9460 * v9029)
  t333 = (v9120 + v9468)
  t334 = (v9480 + v9472)
  t335 = (v9482 + v9021)
  t336 = extract<63:56>(v2048)
  t337 = extract<55:48>(v2048)
  t338 = extract<47:40>(v2048)
  t339 = extract<39:32>(v2048)
  t340 = extract<31:24>(v2048)
  t341 = extract<23:16>(v2048)
  t342 = extract<15:8>(v2048)
  t343 = extract<63:56>(v2050)
  t344 = extract<55:48>(v2050)
  t345 = extract<47:40>(v2050)
  t346 = extract<39:32>(v2050)
  t347 = extract<31:24>(v2050)
  t348 = extract<23:16>(v2050)
  t349 = extract<15:8>(v2050)
  t350 = extract<63:56>(v2054)
  t351 = extract<55:48>(v2054)
  t352 = extract<47:40>(v2054)
  t353 = extract<39:32>(v2054)
  t354 = extract<31:24>(v2054)
  t355 = extract<23:16>(v2054)
  t356 = extract<15:8>(v2054)
  t357 = extract<63:56>(v2058)
  t358 = extract<55:48>(v2058)
  t359 = extract<47:40>(v2058)
  t360 = extract<39:32>(v2058)
  t361 = extract<31:24>(v2058)
  t362 = extract<23:16>(v2058)
  t363 = extract<15:8>(v2058)
  t364 = extract<63:56>(v2056)
  t365 = extract<55:48>(v2056)
  t366 = extract<47:40>(v2056)
  t367 = extract<39:32>(v2056)
  t368 = extract<31:24>(v2056)
  t369 = extract<23:16>(v2056)
  t370 = extract<15:8>(v2056)
  t371 = extract<63:56>(v2051)
  t372 = extract<55:48>(v2051)
  t373 = extract<47:40>(v2051)
  t374 = extract<39:32>(v2051)
  t375 = extract<31:24>(v2051)
  t376 = extract<23:16>(v2051)
  t377 = extract<15:8>(v2051)
  t378 = extract<63:56>(v2053)
  t379 = extract<55:48>(v2053)
  t380 = extract<47:40>(v2053)
  t381 = extract<39:32>(v2053)
  t382 = extract<31:24>(v2053)
  t383 = extract<23:16>(v2053)
  t384 = extract<15:8>(v2053)
  t385 = extract<63:56>(v2055)
  t386 = extract<55:48>(v2055)
  t387 = extract<47:40>(v2055)
  t388 = extract<39:32>(v2055)
  t389 = extract<31:24>(v2055)
  t390 = extract<23:16>(v2055)
  t391 = extract<15:8>(v2055)
  t392 = extract<63:56>(v2057)
  t393 = extract<55:48>(v2057)
  t394 = extract<47:40>(v2057)
  t395 = extract<39:32>(v2057)
  t396 = extract<31:24>(v2057)
  t397 = extract<23:16>(v2057)
  t398 = extract<15:8>(v2057)
  t399 = extract<63:56>(v2403)
  t400 = extract<55:48>(v2403)
  t401 = extract<47:40>(v2403)
  t402 = extract<39:32>(v2403)
  t403 = extract<31:24>(v2403)
  t404 = extract<23:16>(v2403)
  t405 = extract<15:8>(v2403)
  t406 = extract<63:56>(v2059)
  t407 = extract<55:48>(v2059)
  t408 = extract<47:40>(v2059)
  t409 = extract<39:32>(v2059)
  t410 = extract<31:24>(v2059)
  t411 = extract<23:16>(v2059)
  t412 = extract<15:8>(v2059)
  t413 = extract<63:56>(v2049)
  t414 = extract<55:48>(v2049)
  t415 = extract<47:40>(v2049)
  t416 = extract<39:32>(v2049)
  t417 = extract<31:24>(v2049)
  t418 = extract<23:16>(v2049)
  t419 = extract<15:8>(v2049)
  t420 = extract<63:56>(v2805)
  t421 = extract<55:48>(v2805)
  t422 = extract<47:40>(v2805)
  t423 = extract<39:32>(v2805)
  t424 = extract<31:24>(v2805)
  t425 = extract<23:16>(v2805)
  t426 = extract<15:8>(v2805)
  t427 = extract<63:56>(v2818)
  t428 = extract<55:48>(v2818)
  t429 = extract<47:40>(v2818)
  t430 = extract<39:32>(v2818)
  t431 = extract<31:24>(v2818)
  t432 = extract<23:16>(v2818)
  t433 = extract<15:8>(v2818)
  t434 = extract<63:56>(v2932)
  t435 = extract<55:48>(v2932)
  t436 = extract<47:40>(v2932)
  t437 = extract<39:32>(v2932)
  t438 = extract<31:24>(v2932)
  t439 = extract<23:16>(v2932)
  t440 = extract<15:8>(v2932)
  t441 = extract<63:56>(v2949)
  t442 = extract<55:48>(v2949)
  t443 = extract<47:40>(v2949)
  t444 = extract<39:32>(v2949)
  t445 = extract<31:24>(v2949)
  t446 = extract<23:16>(v2949)
  t447 = extract<15:8>(v2949)
  t448 = (v5035 - v5042)
  t449 = extract<63:56>(v5136)
  t450 = extract<55:48>(v5136)
  t451 = extract<47:40>(v5136)
  t452 = extract<39:32>(v5136)
  t453 = extract<31:24>(v5136)
  t454 = extract<23:16>(v5136)
  t455 = extract<15:8>(v5136)
  t456 = (v5490 - v5497)
  t457 = extract<63:56>(v5589)
  t458 = extract<55:48>(v5589)
  t459 = extract<47:40>(v5589)
  t460 = extract<39:32>(v5589)
  t461 = extract<31:24>(v5589)
  t462 = extract<23:16>(v5589)
  t463 = extract<15:8>(v5589)
  t464 = extract<31:0>(v5962)
  t465 = extract<63:56>(v6260)
  t466 = extract<55:48>(v6260)
  t467 = extract<47:40>(v6260)
  t468 = extract<39:32>(v6260)
  t469 = extract<31:24>(v6260)
  t470 = extract<23:16>(v6260)
  t471 = extract<15:8>(v6260)
  t472 = extract<63:56>(v6304)
  t473 = extract<55:48>(v6304)
  t474 = extract<47:40>(v6304)
  t475 = extract<39:32>(v6304)
  t476 = extract<31:24>(v6304)
  t477 = extract<23:16>(v6304)
  t478 = extract<15:8>(v6304)
  t479 = extract<63:56>(v6670)
  t480 = extract<55:48>(v6670)
  t481 = extract<47:40>(v6670)
  t482 = extract<39:32>(v6670)
  t483 = extract<31:24>(v6670)
  t484 = extract<23:16>(v6670)
  t485 = extract<15:8>(v6670)
  t486 = extract<63:56>(v6724)
  t487 = extract<55:48>(v6724)
  t488 = extract<47:40>(v6724)
  t489 = extract<39:32>(v6724)
  t490 = extract<31:24>(v6724)
  t491 = extract<23:16>(v6724)
  t492 = extract<15:8>(v6724)
  t493 = extract<63:56>(v7177)
  t494 = extract<55:48>(v7177)
  t495 = extract<47:40>(v7177)
  t496 = extract<39:32>(v7177)
  t497 = extract<31:24>(v7177)
  t498 = extract<23:16>(v7177)
  t499 = extract<15:8>(v7177)
  t500 = extract<63:56>(v7217)
  t501 = extract<55:48>(v7217)
  t502 = extract<47:40>(v7217)
  t503 = extract<39:32>(v7217)
  t504 = extract<31:24>(v7217)
  t505 = extract<23:16>(v7217)
  t506 = extract<15:8>(v7217)
  t507 = extract<63:56>(v7230)
  t508 = extract<55:48>(v7230)
  t509 = extract<47:40>(v7230)
  t510 = extract<39:32>(v7230)
  t511 = extract<31:24>(v7230)
  t512 = extract<23:16>(v7230)
  t513 = extract<15:8>(v7230)
  t514 = extract<63:56>(v7243)
  t515 = extract<55:48>(v7243)
  t516 = extract<47:40>(v7243)
  t517 = extract<39:32>(v7243)
  t518 = extract<31:24>(v7243)
  t519 = extract<23:16>(v7243)
  t520 = extract<15:8>(v7243)
  t521 = extract<63:56>(v7283)
  t522 = extract<55:48>(v7283)
  t523 = extract<47:40>(v7283)
  t524 = extract<39:32>(v7283)
  t525 = extract<31:24>(v7283)
  t526 = extract<23:16>(v7283)
  t527 = extract<15:8>(v7283)
  t528 = extract<63:56>(v7378)
  t529 = extract<55:48>(v7378)
  t530 = extract<47:40>(v7378)
  t531 = extract<39:32>(v7378)
  t532 = extract<31:24>(v7378)
  t533 = extract<23:16>(v7378)
  t534 = extract<15:8>(v7378)
  t535 = extract<63:56>(v7670)
  t536 = extract<55:48>(v7670)
  t537 = extract<47:40>(v7670)
  t538 = extract<39:32>(v7670)
  t539 = extract<31:24>(v7670)
  t540 = extract<23:16>(v7670)
  t541 = extract<15:8>(v7670)
  t542 = (v8080 - v8087)
  t543 = (extract<31:0>(v8104) & extract<31:0>(v8007))
  t544 = (extract<31:0>(v8461) & 0x1)
  t545 = extract<63:56>(v8464)
  t546 = extract<55:48>(v8464)
  t547 = extract<47:40>(v8464)
  t548 = extract<39:32>(v8464)
  t549 = extract<31:24>(v8463)
  t550 = extract<23:16>(v8463)
  t551 = extract<15:8>(v8463)
  t552 = (extract<31:0>(v8887) & 0x1)
  t553 = extract<63:56>(v9021)
  t554 = extract<55:48>(v9021)
  t555 = extract<47:40>(v9021)
  t556 = extract<39:32>(v9021)
  t557 = extract<31:24>(v9021)
  t558 = extract<23:16>(v9021)
  t559 = extract<15:8>(v9021)
  t560 = extract<63:56>(v9052)
  t561 = extract<55:48>(v9052)
  t562 = extract<47:40>(v9052)
  t563 = extract<39:32>(v9052)
  t564 = extract<31:24>(v9052)
  t565 = extract<23:16>(v9052)
  t566 = extract<15:8>(v9052)
  t567 = extract<63:56>(v9160)
  t568 = extract<55:48>(v9160)
  t569 = extract<47:40>(v9160)
  t570 = extract<39:32>(v9160)
  t571 = extract<31:24>(v9160)
  t572 = extract<23:16>(v9160)
  t573 = extract<15:8>(v9160)
  t574 = extract<63:56>(v9206)
  t575 = extract<55:48>(v9206)
  t576 = extract<47:40>(v9206)
  t577 = extract<39:32>(v9206)
  t578 = extract<31:24>(v9206)
  t579 = extract<23:16>(v9206)
  t580 = extract<15:8>(v9206)
  t581 = extract<63:56>(v9258)
  t582 = extract<55:48>(v9258)
  t583 = extract<47:40>(v9258)
  t584 = extract<39:32>(v9258)
  t585 = extract<31:24>(v9258)
  t586 = extract<23:16>(v9258)
  t587 = extract<15:8>(v9258)
  t588 = extract<63:56>(v9340)
  t589 = extract<55:48>(v9340)
  t590 = extract<47:40>(v9340)
  t591 = extract<39:32>(v9340)
  t592 = extract<31:24>(v9340)
  t593 = extract<23:16>(v9340)
  t594 = extract<15:8>(v9340)
  t595 = extract<63:56>(v9375)
  t596 = extract<55:48>(v9375)
  t597 = extract<47:40>(v9375)
  t598 = extract<39:32>(v9375)
  t599 = extract<31:24>(v9375)
  t600 = extract<23:16>(v9375)
  t601 = extract<15:8>(v9375)
  t602 = extract<63:56>(v9431)
  t603 = extract<55:48>(v9431)
  t604 = extract<47:40>(v9431)
  t605 = extract<39:32>(v9431)
  t606 = extract<31:24>(v9431)
  t607 = extract<23:16>(v9431)
  t608 = extract<15:8>(v9431)
  t609 = extract<63:56>(v9560)
  t610 = extract<55:48>(v9560)
  t611 = extract<47:40>(v9560)
  t612 = extract<39:32>(v9560)
  t613 = extract<31:24>(v9560)
  t614 = extract<23:16>(v9560)
  t615 = extract<15:8>(v9560)
  t616 = extract<63:56>(v9536)
  t617 = extract<55:48>(v9536)
  t618 = extract<47:40>(v9536)
  t619 = extract<39:32>(v9536)
  t620 = extract<31:24>(v9536)
  t621 = extract<23:16>(v9536)
  t622 = extract<15:8>(v9536)
  t623 = extract<63:56>(v9558)
  t624 = extract<55:48>(v9558)
  t625 = extract<47:40>(v9558)
  t626 = extract<39:32>(v9558)
  t627 = extract<31:24>(v9558)
  t628 = extract<23:16>(v9558)
  t629 = extract<15:8>(v9558)
  t630 = extract<63:56>(v9544)
  t631 = extract<55:48>(v9544)
  t632 = extract<47:40>(v9544)
  t633 = extract<39:32>(v9544)
  t634 = extract<31:24>(v9544)
  t635 = extract<23:16>(v9544)
  t636 = extract<15:8>(v9544)
  t637 = extract<63:56>(v9576)
  t638 = extract<55:48>(v9576)
  t639 = extract<47:40>(v9576)
  t640 = extract<39:32>(v9576)
  t641 = extract<31:24>(v9576)
  t642 = extract<23:16>(v9576)
  t643 = extract<15:8>(v9576)
  t644 = extract<63:56>(v9566)
  t645 = extract<55:48>(v9566)
  t646 = extract<47:40>(v9566)
  t647 = extract<39:32>(v9566)
  t648 = extract<31:24>(v9566)
  t649 = extract<23:16>(v9566)
  t650 = extract<15:8>(v9566)
  t651 = extract<63:56>(v9574)
  t652 = extract<55:48>(v9574)
  t653 = extract<47:40>(v9574)
  t654 = extract<39:32>(v9574)
  t655 = extract<31:24>(v9574)
  t656 = extract<23:16>(v9574)
  t657 = extract<15:8>(v9574)
  t658 = extract<63:56>(v9580)
  t659 = extract<55:48>(v9580)
  t660 = extract<47:40>(v9580)
  t661 = extract<39:32>(v9580)
  t662 = extract<31:24>(v9580)
  t663 = extract<23:16>(v9580)
  t664 = extract<15:8>(v9580)
  t665 = extract<63:56>(v9708)
  t666 = extract<55:48>(v9708)
  t667 = extract<47:40>(v9708)
  t668 = extract<39:32>(v9708)
  t669 = extract<31:24>(v9708)
  t670 = extract<23:16>(v9708)
  t671 = extract<15:8>(v9708)
  t672 = extract<63:56>(v9706)
  t673 = extract<55:48>(v9706)
  t674 = extract<47:40>(v9706)
  t675 = extract<39:32>(v9706)
  t676 = extract<31:24>(v9706)
  t677 = extract<23:16>(v9706)
  t678 = extract<15:8>(v9706)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400dc90b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c450f8: mov rbp, rsp
    rbp = v2770;

    // 0x140c45102: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c4510a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c45113: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140c45122: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140c4512a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140c45136: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c45142: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140c4514a: mov r10, r12
    r10 = v2673;

    // 0x140c4517c: mov r8, r14
    r8 = v2831;

    // 0x140c45192: mov r11, qword ptr [r10 + 0x158]
    r11 = v2059;

    // 0x140c451a1: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x140c451f2: mov r9, rsi
    r9 = v3034;

    // 0x140c4520f: mov rcx, r9
    rcx = v3042;

    // 0x140c45231: mov rsi, rdi
    rsi = v2833;

    // 0x140c4524f: mov r10, rax
    r10 = v2902;

    // 0x140c452c7: mov r9, rcx
    r9 = v3255;

    // 0x140c452ca: mov r13, rcx
    r13 = v3255;

    // 0x140c452d4: mov rcx, r9
    rcx = v3270;

    // 0x140c452db: mov r15, r9
    r15 = v3270;

    // 0x140c452ef: mov r11, r13
    r11 = v3261;

    // 0x140c452f9: mov rcx, r11
    rcx = v3310;

    // 0x140c45300: mov rbx, r11
    rbx = v3310;

    // 0x140c45332: mov r10, r13
    r10 = v3261;

    // 0x140c4533c: mov rcx, r10
    rcx = v3388;

    // 0x140c45343: mov r11, r10
    r11 = v3388;

    // 0x140c4537f: mov r10, r13
    r10 = v3261;

    // 0x140c45389: mov rcx, r10
    rcx = v3486;

    // 0x140c45390: mov r11, r10
    r11 = v3486;

    // 0x140c453c9: mov rbx, r13
    rbx = v3261;

    // 0x140c453d3: mov r10, r13
    r10 = v3261;

    // 0x140c453dd: mov rcx, r10
    rcx = v3589;

    // 0x140c453e4: mov r9, r10
    r9 = v3589;

    // 0x140c453ff: mov rcx, rbx
    rcx = v3627;

    // 0x140c45406: mov r15, rbx
    r15 = v3627;

    // 0x140c4544d: mov rsi, r14
    rsi = v2831;

    // 0x140c4545f: mov r10, rsi
    r10 = v3726;

    // 0x140c45466: mov r15, r10
    r15 = v3762;

    // 0x140c45470: mov r10, rcx
    r10 = v3707;

    // 0x140c4549f: mov r13, r10
    r13 = v3853;

    // 0x140c454a9: mov r13, rsi
    r13 = v3726;

    // 0x140c45507: mov rbx, qword ptr [rbp - 8]
    rbx = v3547;

    // 0x140c4550f: mov r15, rax
    r15 = v3455;

    // 0x140c45512: sub r8, rax
    r8 = v2906;

    // 0x140c45515: lea r14, [r8 + rcx]
    r14 = v4027;

    // 0x140c45554: mov r8, rdx
    r8 = v2859;

    // 0x140c4556f: add r11, r9
    r11 = v4110;

    // 0x140c45583: add rdi, r11
    rdi = v4132;

    // 0x140c4558d: add r15, rax
    r15 = v4152;

    // 0x140c455a0: mov rcx, rax
    rcx = v4171;

    // 0x140c455c3: imul r9, rcx
    r9 = v4191;

    // 0x140c455e8: mov r13, r8
    r13 = v4090;

    // 0x140c455fb: imul r8, rcx
    r8 = v4284;

    // 0x140c45616: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2846;

    // 0x140c4561a: mov rax, rdx
    rax = v4325;

    // 0x140c4561d: xor rax, r8
    rax = v4323;

    // 0x140c45624: mov rcx, rax
    rcx = v4336;

    // 0x140c4562b: mov r9, rax
    r9 = v4336;

    // 0x140c45642: mov r11, rdx
    r11 = v4325;

    // 0x140c45645: xor r11, r10
    r11 = v4372;

    // 0x140c4564c: mov rcx, r11
    rcx = v4383;

    // 0x140c45653: mov rax, r11
    rax = v4383;

    // 0x140c45675: mov r11, rdx
    r11 = v4325;

    // 0x140c45678: xor r11, r10
    r11 = v4434;

    // 0x140c4567f: mov rcx, r11
    rcx = v4445;

    // 0x140c45686: mov rbx, r11
    rbx = v4445;

    // 0x140c456be: mov r11, rdx
    r11 = v4325;

    // 0x140c456c1: xor r11, r10
    r11 = v4511;

    // 0x140c456c8: mov rcx, r11
    rcx = v4522;

    // 0x140c456cf: mov rbx, r11
    rbx = v4522;

    // 0x140c45706: mov r10, rdx
    r10 = v4325;

    // 0x140c45709: xor r10, r9
    r10 = v4598;

    // 0x140c45710: mov rcx, r10
    rcx = v4609;

    // 0x140c45717: mov r11, r10
    r11 = v4609;

    // 0x140c45746: mov r11, rax
    r11 = v4677;

    // 0x140c45765: mov r10, qword ptr [rbp - 0x28]
    r10 = v2805;

    // 0x140c45769: mov r9, r10
    r9 = v4704;

    // 0x140c4576c: xor r9, r8
    r9 = t1;

    // 0x140c4576f: imul r9, r8
    r9 = t2;

    // 0x140c45773: mov rcx, r9
    rcx = v4715;

    // 0x140c45776: shr rcx, 0x3c
    rcx = t3;

    // 0x140c4577a: mov rax, r9
    rax = v4715;

    // 0x140c4577d: shr rax, 0x20
    rax = t4;

    // 0x140c45781: shr rax, cl
    rax = t5;

    // 0x140c45788: xor rax, r9
    rax = t6;

    // 0x140c4578b: imul rax, r8
    rax = t7;

    // 0x140c45799: mov rsi, r10
    rsi = v4704;

    // 0x140c4579c: xor rsi, rdx
    rsi = t8;

    // 0x140c4579f: imul rsi, rdx
    rsi = t9;

    // 0x140c457a3: mov rcx, rsi
    rcx = v4777;

    // 0x140c457a6: shr rcx, 0x3c
    rcx = t10;

    // 0x140c457aa: mov rdi, rsi
    rdi = v4777;

    // 0x140c457ad: shr rdi, 0x20
    rdi = t11;

    // 0x140c457b1: shr rdi, cl
    rdi = t12;

    // 0x140c457b4: xor rdi, rsi
    rdi = t13;

    // 0x140c457b7: imul rdi, rdx
    rdi = t14;

    // 0x140c457bb: xor rdi, rax
    rdi = t15;

    // 0x140c457c8: xor rdx, rdi
    rdx = t16;

    // 0x140c457d5: mov rdi, r10
    rdi = v4704;

    // 0x140c457d8: xor rdi, rsi
    rdi = t17;

    // 0x140c457db: imul rdi, rsi
    rdi = t18;

    // 0x140c457df: mov rcx, rdi
    rcx = v4844;

    // 0x140c457e2: shr rcx, 0x3c
    rcx = t19;

    // 0x140c457e6: mov r8, rdi
    r8 = v4844;

    // 0x140c457e9: shr r8, 0x20
    r8 = t20;

    // 0x140c457ed: shr r8, cl
    r8 = t21;

    // 0x140c457f0: xor r8, rdi
    r8 = t22;

    // 0x140c457f3: imul r8, rsi
    r8 = t23;

    // 0x140c457f7: xor r8, rax
    r8 = t24;

    // 0x140c45804: xor rcx, r8
    rcx = t25;

    // 0x140c45817: mov rsi, r11
    rsi = v4681;

    // 0x140c4581d: mov r14, rsi
    r14 = v4933;

    // 0x140c45831: sub r15, r11
    r15 = v4954;

    // 0x140c45838: or rcx, rdx
    rcx = t26;

    // 0x140c4583b: sete dl
    rdx = t27;

    // 0x140c45848: mov rdi, r10
    rdi = v4704;

    // 0x140c4584b: xor rdi, rsi
    rdi = t28;

    // 0x140c4584e: imul rdi, rsi
    rdi = t29;

    // 0x140c45852: mov rcx, rdi
    rcx = v4988;

    // 0x140c45855: shr rcx, 0x3c
    rcx = t30;

    // 0x140c45859: mov r8, rdi
    r8 = v4988;

    // 0x140c4585c: shr r8, 0x20
    r8 = t31;

    // 0x140c45860: shr r8, cl
    r8 = t32;

    // 0x140c45863: xor r8, rdi
    r8 = t33;

    // 0x140c45866: imul r8, rsi
    r8 = t34;

    // 0x140c4586c: xor r8, rax
    r8 = t35;

    // 0x140c4587e: sete dl
    rdx = t36;

    // 0x140c45881: mov r8, rdx
    r8 = v5059;

    // 0x140c45891: mov rdi, r10
    rdi = v4704;

    // 0x140c45894: xor rdi, rsi
    rdi = t37;

    // 0x140c45897: imul rdi, rsi
    rdi = t38;

    // 0x140c4589b: mov rcx, rdi
    rcx = v5076;

    // 0x140c4589e: shr rcx, 0x3c
    rcx = t39;

    // 0x140c458a2: mov r9, rdi
    r9 = v5076;

    // 0x140c458a5: shr r9, 0x20
    r9 = t40;

    // 0x140c458a9: shr r9, cl
    r9 = t41;

    // 0x140c458af: mov rbx, r8
    rbx = v5105;

    // 0x140c458b9: xor r9, rdi
    r9 = t42;

    // 0x140c458bc: imul r9, rsi
    r9 = t43;

    // 0x140c458c0: xor r9, rax
    r9 = t44;

    // 0x140c458c3: mov r12, r9
    r12 = v5136;

    // 0x140c458d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v2932;

    // 0x140c458d8: mov rdi, r10
    rdi = v5158;

    // 0x140c458db: xor rdi, rdx
    rdi = t45;

    // 0x140c458de: imul rdi, rdx
    rdi = t46;

    // 0x140c458e2: mov rcx, rdi
    rcx = v5169;

    // 0x140c458e5: shr rcx, 0x3c
    rcx = t47;

    // 0x140c458e9: mov rsi, rdi
    rsi = v5169;

    // 0x140c458ec: shr rsi, 0x20
    rsi = t48;

    // 0x140c458f0: shr rsi, cl
    rsi = t49;

    // 0x140c458fd: mov r9, r10
    r9 = v5158;

    // 0x140c45900: xor r9, r8
    r9 = t50;

    // 0x140c45903: imul r9, r8
    r9 = t51;

    // 0x140c45907: mov rcx, r9
    rcx = v5209;

    // 0x140c4590a: shr rcx, 0x3c
    rcx = t52;

    // 0x140c4590e: mov rax, r9
    rax = v5209;

    // 0x140c45911: shr rax, 0x20
    rax = t53;

    // 0x140c45915: shr rax, cl
    rax = t54;

    // 0x140c45918: xor rsi, rdi
    rsi = t55;

    // 0x140c4591b: imul rsi, rdx
    rsi = t56;

    // 0x140c4591f: xor rax, r9
    rax = t57;

    // 0x140c45922: imul rax, r8
    rax = t58;

    // 0x140c45926: xor rsi, rax
    rsi = t59;

    // 0x140c45933: xor rdx, rsi
    rdx = t60;

    // 0x140c45940: mov rdi, r10
    rdi = v5158;

    // 0x140c45943: xor rdi, rsi
    rdi = t61;

    // 0x140c45946: imul rdi, rsi
    rdi = t62;

    // 0x140c4594a: mov rcx, rdi
    rcx = v5287;

    // 0x140c4594d: shr rcx, 0x3c
    rcx = t63;

    // 0x140c45951: mov r8, rdi
    r8 = v5287;

    // 0x140c45954: shr r8, 0x20
    r8 = t64;

    // 0x140c45958: shr r8, cl
    r8 = t65;

    // 0x140c4595b: xor r8, rdi
    r8 = t66;

    // 0x140c4595e: imul r8, rsi
    r8 = t67;

    // 0x140c45962: xor r8, rax
    r8 = t68;

    // 0x140c4596f: xor rcx, r8
    rcx = t69;

    // 0x140c45972: mov r11, r14
    r11 = v4941;

    // 0x140c45975: sub r11, r15
    r11 = v5343;

    // 0x140c45982: add r14, r12
    r14 = t70;

    // 0x140c45985: add r14, r11
    r14 = v5355;

    // 0x140c4598f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3215;

    // 0x140c45996: sub r11, r14
    r11 = v5345;

    // 0x140c459a3: add r12, r11
    r12 = v5394;

    // 0x140c459b1: or rcx, rdx
    rcx = t71;

    // 0x140c459b4: sete dl
    rdx = t72;

    // 0x140c459b7: and dl, sil
    rdx = t73;

    // 0x140c459c4: mov r9, r10
    r9 = v5158;

    // 0x140c459c7: mov rdi, r10
    rdi = v5158;

    // 0x140c459ca: xor rdi, rsi
    rdi = t74;

    // 0x140c459cd: imul rdi, rsi
    rdi = t75;

    // 0x140c459d1: mov rcx, rdi
    rcx = v5450;

    // 0x140c459d4: shr rcx, 0x3c
    rcx = t76;

    // 0x140c459d8: mov r10, rdi
    r10 = v5450;

    // 0x140c459db: shr r10, 0x20
    r10 = t77;

    // 0x140c459df: shr r10, cl
    r10 = t78;

    // 0x140c459e2: xor r10, rdi
    r10 = t79;

    // 0x140c459e5: imul r10, rsi
    r10 = t80;

    // 0x140c459e9: xor r10, rax
    r10 = t81;

    // 0x140c459fb: sete sil
    rsi = t82;

    // 0x140c459ff: mov r8, rsi
    r8 = v5514;

    // 0x140c45a0c: mov rdi, r9
    rdi = v5439;

    // 0x140c45a0f: xor rdi, rsi
    rdi = t83;

    // 0x140c45a12: imul rdi, rsi
    rdi = t84;

    // 0x140c45a16: mov rcx, rdi
    rcx = v5529;

    // 0x140c45a19: shr rcx, 0x3c
    rcx = t85;

    // 0x140c45a1d: mov r9, rdi
    r9 = v5529;

    // 0x140c45a20: shr r9, 0x20
    r9 = t86;

    // 0x140c45a24: shr r9, cl
    r9 = t87;

    // 0x140c45a31: xor r9, rdi
    r9 = t88;

    // 0x140c45a34: imul r9, rsi
    r9 = t89;

    // 0x140c45a38: xor r9, rax
    r9 = t90;

    // 0x140c45a3f: lea rax, [r11 + r9]
    rax = v5589;

    // 0x140c45a43: sub rax, r12
    rax = v5607;

    // 0x140c45a50: add r9, rax
    r9 = t91;

    // 0x140c45a5f: mov rsi, r11
    rsi = v5386;

    // 0x140c45a62: sub rsi, rax
    rsi = v5644;

    // 0x140c45a6f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2949;

    // 0x140c45a73: mov rax, rdi
    rax = v5656;

    // 0x140c45a76: xor rax, r10
    rax = t92;

    // 0x140c45a79: imul rax, r10
    rax = t93;

    // 0x140c45a7d: mov rcx, rax
    rcx = v5667;

    // 0x140c45a80: shr rcx, 0x3c
    rcx = t94;

    // 0x140c45a84: mov rdx, rax
    rdx = v5667;

    // 0x140c45a87: shr rdx, 0x20
    rdx = t95;

    // 0x140c45a8b: shr rdx, cl
    rdx = t96;

    // 0x140c45a98: add r8, rsi
    r8 = v5696;

    // 0x140c45a9b: xor rdx, rax
    rdx = t97;

    // 0x140c45a9e: imul rdx, r10
    rdx = t98;

    // 0x140c45aac: mov r10, rdi
    r10 = v5656;

    // 0x140c45aaf: mov rbx, rdi
    rbx = v5656;

    // 0x140c45ab2: xor r10, rax
    r10 = t99;

    // 0x140c45ab5: imul r10, rax
    r10 = t100;

    // 0x140c45ab9: mov rcx, r10
    rcx = v5730;

    // 0x140c45abc: shr rcx, 0x3c
    rcx = t101;

    // 0x140c45ac0: mov rsi, r10
    rsi = v5730;

    // 0x140c45ac3: shr rsi, 0x20
    rsi = t102;

    // 0x140c45ac7: shr rsi, cl
    rsi = t103;

    // 0x140c45aca: xor rsi, r10
    rsi = t104;

    // 0x140c45acd: imul rsi, rax
    rsi = t105;

    // 0x140c45ad1: xor rdx, rsi
    rdx = t106;

    // 0x140c45ade: mov rax, rbx
    rax = v5721;

    // 0x140c45ae1: xor rax, rdi
    rax = t107;

    // 0x140c45ae4: imul rax, rdi
    rax = t108;

    // 0x140c45ae8: mov rcx, rax
    rcx = v5788;

    // 0x140c45aeb: shr rcx, 0x3c
    rcx = t109;

    // 0x140c45aef: mov r10, rax
    r10 = v5788;

    // 0x140c45af2: shr r10, 0x20
    r10 = t110;

    // 0x140c45af6: shr r10, cl
    r10 = t111;

    // 0x140c45b03: xor rcx, rdx
    rcx = t112;

    // 0x140c45b06: xor r10, rax
    r10 = t113;

    // 0x140c45b09: imul r10, rdi
    r10 = t114;

    // 0x140c45b0d: xor r10, rsi
    r10 = t115;

    // 0x140c45b1a: xor rax, r10
    rax = t116;

    // 0x140c45b1d: or rax, rcx
    rax = t117;

    // 0x140c45b2a: mov rdi, rbx
    rdi = v5721;

    // 0x140c45b2d: xor rdi, rdx
    rdi = t118;

    // 0x140c45b30: imul rdi, rdx
    rdi = t119;

    // 0x140c45b34: mov rcx, rdi
    rcx = v5871;

    // 0x140c45b37: shr rcx, 0x3c
    rcx = t120;

    // 0x140c45b3b: mov r10, rdi
    r10 = v5871;

    // 0x140c45b3e: shr r10, 0x20
    r10 = t121;

    // 0x140c45b42: shr r10, cl
    r10 = t122;

    // 0x140c45b45: xor r10, rdi
    r10 = t123;

    // 0x140c45b48: imul r10, rdx
    r10 = t124;

    // 0x140c45b4c: xor r10, rsi
    r10 = t125;

    // 0x140c45b59: xor rcx, r10
    rcx = t126;

    // 0x140c45b5c: mov rsi, r13
    rsi = v4272;

    // 0x140c45b61: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2891;

    // 0x140c45b72: mov r10, rdx
    r10 = v5940;

    // 0x140c45b78: or rcx, rax
    rcx = t127;

    // 0x140c45b7b: sete r13b
    r13 = t128;

    // 0x140c45b7f: or r13d, dword ptr [rbp - 8]
    r13 = t129;

    // 0x140c45b90: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3261;

    // 0x140c45b9e: mov rcx, rdi
    rcx = v5990;

    // 0x140c45ba5: mov rdx, rdi
    rdx = v5990;

    // 0x140c45bba: add rdx, r11
    rdx = v6030;

    // 0x140c45bbd: sub rdx, r12
    rdx = v6037;

    // 0x140c45bc0: sub rdx, r9
    rdx = v6045;

    // 0x140c45bc3: sub rdx, r8
    rdx = v6053;

    // 0x140c45bd3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x140c45bd7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4681;

    // 0x140c45bdb: add rcx, rdx
    rcx = v6079;

    // 0x140c45be2: add r15, rcx
    r15 = v6083;

    // 0x140c45be5: add r15, r14
    r15 = v6102;

    // 0x140c45be8: add r15, qword ptr [rbp - 0x60]
    r15 = v6110;

    // 0x140c45bec: add r15, r8
    r15 = v6118;

    // 0x140c45c00: add rcx, rax
    rcx = v6136;

    // 0x140c45c11: mov rdx, rsi
    rdx = v5927;

    // 0x140c45c1b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2805;

    // 0x140c45c1f: sub rax, rsi
    rax = t130;

    // 0x140c45c2c: add rcx, rax
    rcx = t131;

    // 0x140c45c40: sub rax, rsi
    rax = t132;

    // 0x140c45c43: sub rax, rcx
    rax = v6222;

    // 0x140c45c50: add rdi, rax
    rdi = t133;

    // 0x140c45c53: add rcx, rsi
    rcx = v6189;

    // 0x140c45c5a: add rdi, rcx
    rdi = v6248;

    // 0x140c45c5d: mov r9, rbx
    r9 = v5721;

    // 0x140c45c60: mov rax, qword ptr [rbp - 0xf0]
    rax = v2818;

    // 0x140c45c67: sub r9, rax
    r9 = t134;

    // 0x140c45c6a: mov rbx, r13
    rbx = v5972;

    // 0x140c45c71: or rbx, r10
    rbx = v5946;

    // 0x140c45c78: add r9, rax
    r9 = v6270;

    // 0x140c45c7b: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3042;

    // 0x140c45c82: mov rax, qword ptr [rbp - 0x30]
    rax = v2846;

    // 0x140c45c86: sub r11, rax
    r11 = v6312;

    // 0x140c45c8d: add r11, rax
    r11 = v6314;

    // 0x140c45cb9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3726;

    // 0x140c45cc7: mov r10, rax
    r10 = v6347;

    // 0x140c45ce3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3762;

    // 0x140c45d11: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4244;

    // 0x140c45d18: mov rcx, qword ptr [rcx + rdx]
    rcx = v4144;

    // 0x140c45d26: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4304;

    // 0x140c45d2d: mov r10, qword ptr [r10 + rdx]
    r10 = v4144;

    // 0x140c45d31: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x140c45d38: mov rdx, qword ptr [rbp - 8]
    rdx = v6148;

    // 0x140c45d4d: seta dil
    rdi = t135;

    // 0x140c45d57: sete r9b
    r9 = t136;

    // 0x140c45d79: sub r8, r11
    r8 = v6560;

    // 0x140c45d83: add r8, r11
    r8 = v6328;

    // 0x140c45d8e: mov rax, qword ptr [rbp - 0x38]
    rax = v2932;

    // 0x140c45d92: sub rcx, rax
    rcx = t137;

    // 0x140c45d95: mov r11, qword ptr [rbp - 0x78]
    r11 = v5404;

    // 0x140c45d99: mov r15, qword ptr [rbp - 0x70]
    r15 = v5560;

    // 0x140c45d9d: or r11, r15
    r11 = v6627;

    // 0x140c45da4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2805;

    // 0x140c45da8: sub rdi, rax
    rdi = t138;

    // 0x140c45dab: add rax, rcx
    rax = v6615;

    // 0x140c45dae: sub rdi, rcx
    rdi = v6642;

    // 0x140c45db5: add rdi, rax
    rdi = v6650;

    // 0x140c45dca: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5927;

    // 0x140c45dd1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2949;

    // 0x140c45dd5: sub rax, rdx
    rax = t139;

    // 0x140c45de2: add rcx, rax
    rcx = t140;

    // 0x140c45de9: add rcx, rdx
    rcx = v6700;

    // 0x140c45e0e: mov r14, qword ptr [rbp - 0x48]
    r14 = v2833;

    // 0x140c45e12: mov rdx, r14
    rdx = v6762;

    // 0x140c45e15: sub rdx, qword ptr [rbp - 0x10]
    rdx = v6764;

    // 0x140c45e26: add rdx, qword ptr [rbp - 0x80]
    rdx = t141;

    // 0x140c45e2a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4902;

    // 0x140c45e35: sub rdx, rax
    rdx = v6784;

    // 0x140c45e42: add rdi, rdx
    rdi = t142;

    // 0x140c45e45: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5105;

    // 0x140c45e50: or rdx, rsi
    rdx = v6792;

    // 0x140c45e57: sub r10, rcx
    r10 = v6486;

    // 0x140c45e71: add r9, rcx
    r9 = v6851;

    // 0x140c45e78: add r9, r8
    r9 = v6853;

    // 0x140c45e90: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4933;

    // 0x140c45e97: sub rsi, rax
    rsi = v6893;

    // 0x140c45e9a: add rsi, rcx
    rsi = v6886;

    // 0x140c45e9d: mov r9, qword ptr [rbp - 0x50]
    r9 = v2792;

    // 0x140c45ea1: sub rsi, rdi
    rsi = v6903;

    // 0x140c45eb4: add rax, qword ptr [rbp - 0x20]
    rax = v6083;

    // 0x140c45eb8: add rax, rdi
    rax = v6939;

    // 0x140c45ecc: add rdi, rcx
    rdi = v6957;

    // 0x140c45ee1: add rax, qword ptr [rbp - 0x18]
    rax = t143;

    // 0x140c45ee9: mov rdi, r9
    rdi = v6911;

    // 0x140c45efc: add rcx, rax
    rcx = v7014;

    // 0x140c45f34: add rcx, rsi
    rcx = v7061;

    // 0x140c45f3b: sub rsi, rcx
    rsi = v7057;

    // 0x140c45f48: add rdx, rsi
    rdx = v7083;

    // 0x140c45f50: sub rsi, rdx
    rsi = v7075;

    // 0x140c45f5d: add rdi, rsi
    rdi = v7105;

    // 0x140c45f64: add rax, r14
    rax = v6762;

    // 0x140c45f67: add rax, rcx
    rax = v7119;

    // 0x140c45f6a: add rax, rdx
    rax = v7127;

    // 0x140c45f6d: add rax, rdi
    rax = v7135;

    // 0x140c45f88: pop rbp
    rbp = v2057;

    // 0x1421500e1: mov rbp, rsp
    rbp = v7182;

    // 0x1421500eb: mov rax, qword ptr [r12]
    rax = v6490;

    // 0x1421500f3: mov rax, qword ptr [r12 + 8]
    rax = v6260;

    // 0x1421500fc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142150105: mov rax, qword ptr [r12 + 0x88]
    rax = v6304;

    // 0x142150111: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142150119: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142150121: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v6969;

    // 0x14215013b: mov r9, rdx
    r9 = v7279;

    // 0x14215013e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14215015b: mov rdx, rsi
    rdx = v7258;

    // 0x14215015e: mov r11, rsi
    r11 = v7258;

    // 0x142150178: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v6596;

    // 0x142150184: imul rax, r9
    rax = v7340;

    // 0x14215018c: mov rbx, qword ptr [r12 + 0x158]
    rbx = v6670;

    // 0x142150194: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6724;

    // 0x1421501a0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6865;

    // 0x1421501ea: imul rdx, r9
    rdx = v7435;

    // 0x1421501fc: mov r8, rdi
    r8 = v7260;

    // 0x142150287: mov rsi, rax
    rsi = v7609;

    // 0x1421502b9: mov rdx, rbx
    rdx = v7376;

    // 0x1421502bc: xor rbx, r11
    rbx = t144;

    // 0x1421502bf: imul rbx, r11
    rbx = t145;

    // 0x1421502c3: mov rcx, rbx
    rcx = v7679;

    // 0x1421502c6: shr rcx, 0x3c
    rcx = t146;

    // 0x1421502ca: mov rdi, rbx
    rdi = v7679;

    // 0x1421502cd: shr rdi, 0x20
    rdi = t147;

    // 0x1421502d1: shr rdi, cl
    rdi = t148;

    // 0x1421502de: mov rax, rdx
    rax = v7670;

    // 0x1421502e1: xor rax, r14
    rax = t149;

    // 0x1421502e4: imul rax, r14
    rax = t150;

    // 0x1421502e8: mov rcx, rax
    rcx = v7719;

    // 0x1421502eb: shr rcx, 0x3c
    rcx = t151;

    // 0x1421502ef: mov r13, rax
    r13 = v7719;

    // 0x1421502f2: shr r13, 0x20
    r13 = t152;

    // 0x1421502f6: shr r13, cl
    r13 = t153;

    // 0x1421502f9: xor rdi, rbx
    rdi = t154;

    // 0x1421502fc: imul rdi, r11
    rdi = t155;

    // 0x142150300: xor r13, rax
    r13 = t156;

    // 0x142150303: imul r13, r14
    r13 = t157;

    // 0x142150307: xor r13, rdi
    r13 = t158;

    // 0x142150314: add r14, r13
    r14 = t159;

    // 0x142150321: mov r11, rdx
    r11 = v7670;

    // 0x142150324: xor r11, rax
    r11 = t160;

    // 0x142150327: imul r11, rax
    r11 = t161;

    // 0x14215032b: mov rcx, r11
    rcx = v7798;

    // 0x14215032e: shr rcx, 0x3c
    rcx = t162;

    // 0x142150332: mov rbx, r11
    rbx = v7798;

    // 0x142150335: shr rbx, 0x20
    rbx = t163;

    // 0x142150339: shr rbx, cl
    rbx = t164;

    // 0x14215033c: xor rbx, r11
    rbx = t165;

    // 0x14215033f: imul rbx, rax
    rbx = t166;

    // 0x142150343: xor rbx, rdi
    rbx = t167;

    // 0x142150350: xor r11, rbx
    r11 = t168;

    // 0x14215035d: mov rbx, rdx
    rbx = v7670;

    // 0x142150364: xor rbx, rax
    rbx = t169;

    // 0x142150367: imul rbx, rax
    rbx = t170;

    // 0x14215036b: mov rcx, rbx
    rcx = v7876;

    // 0x14215036e: shr rcx, 0x3c
    rcx = t171;

    // 0x142150372: mov r13, rbx
    r13 = v7876;

    // 0x142150375: shr r13, 0x20
    r13 = t172;

    // 0x142150379: shr r13, cl
    r13 = t173;

    // 0x14215037c: xor r13, rbx
    r13 = t174;

    // 0x14215037f: imul r13, rax
    r13 = t175;

    // 0x142150383: xor r13, rdi
    r13 = t176;

    // 0x142150390: xor rax, r13
    rax = t177;

    // 0x142150393: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7281;

    // 0x142150397: imul r9, rcx
    r9 = v7498;

    // 0x14215039b: imul r15, rcx
    r15 = v7555;

    // 0x14215039f: imul r10, rcx
    r10 = v7582;

    // 0x1421503b4: imul rsi, rcx
    rsi = v7617;

    // 0x1421503be: or rax, r11
    rax = t178;

    // 0x1421503c1: mov rax, qword ptr [rbp - 0x30]
    rax = v7517;

    // 0x1421503cd: sete bl
    rbx = t179;

    // 0x1421503da: mov r9, rdx
    r9 = v7670;

    // 0x1421503dd: xor r9, rsi
    r9 = t180;

    // 0x1421503e0: imul r9, rsi
    r9 = t181;

    // 0x1421503e4: mov rcx, r9
    rcx = v8020;

    // 0x1421503e7: shr rcx, 0x3c
    rcx = t182;

    // 0x1421503eb: mov r11, r9
    r11 = v8020;

    // 0x1421503ee: shr r11, 0x20
    r11 = t183;

    // 0x1421503f2: shr r11, cl
    r11 = t184;

    // 0x1421503fd: mov rdx, r8
    rdx = v7994;

    // 0x142150400: xor r11, r9
    r11 = t185;

    // 0x142150403: imul r11, rsi
    r11 = t186;

    // 0x142150407: xor r11, rdi
    r11 = t187;

    // 0x142150419: sete al
    rax = t188;

    // 0x14215041c: and eax, ebx
    rax = t189;

    // 0x14215041e: imul rax, r14
    rax = t190;

    // 0x14215042f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v7260;

    // 0x142150444: mov r11, qword ptr [rbp - 0x20]
    r11 = v7243;

    // 0x142150448: mov r9, r11
    r9 = v8141;

    // 0x14215044b: xor r9, r8
    r9 = t191;

    // 0x14215044e: imul r9, r8
    r9 = t192;

    // 0x142150452: mov rcx, r9
    rcx = v8152;

    // 0x142150455: shr rcx, 0x3c
    rcx = t193;

    // 0x142150459: mov rdi, r9
    rdi = v8152;

    // 0x14215045c: shr rdi, 0x20
    rdi = t194;

    // 0x142150460: shr rdi, cl
    rdi = t195;

    // 0x142150463: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7649;

    // 0x142150467: mov rsi, qword ptr [rbp - 8]
    rsi = v7963;

    // 0x14215046f: xor rdi, r9
    rdi = t196;

    // 0x142150472: imul rdi, r8
    rdi = t197;

    // 0x142150480: mov rsi, r11
    rsi = v8141;

    // 0x142150483: mov r15, r11
    r15 = v8141;

    // 0x142150486: xor rsi, rdx
    rsi = t198;

    // 0x142150489: imul rsi, rdx
    rsi = t199;

    // 0x14215048d: mov rcx, rsi
    rcx = v8220;

    // 0x142150490: shr rcx, 0x3c
    rcx = t200;

    // 0x142150494: mov r8, rsi
    r8 = v8220;

    // 0x142150497: shr r8, 0x20
    r8 = t201;

    // 0x14215049b: shr r8, cl
    r8 = t202;

    // 0x14215049e: xor r8, rsi
    r8 = t203;

    // 0x1421504a1: imul r8, rdx
    r8 = t204;

    // 0x1421504a5: xor r8, rdi
    r8 = t205;

    // 0x1421504b2: xor rdx, r8
    rdx = t206;

    // 0x1421504bf: mov r9, r11
    r9 = v8141;

    // 0x1421504c2: xor r9, r8
    r9 = t207;

    // 0x1421504c5: imul r9, r8
    r9 = t208;

    // 0x1421504c9: mov rcx, r9
    rcx = v8287;

    // 0x1421504cc: shr rcx, 0x3c
    rcx = t209;

    // 0x1421504d0: mov rsi, r9
    rsi = v8287;

    // 0x1421504d3: shr rsi, 0x20
    rsi = t210;

    // 0x1421504d7: shr rsi, cl
    rsi = t211;

    // 0x1421504da: xor rsi, r9
    rsi = t212;

    // 0x1421504dd: imul rsi, r8
    rsi = t213;

    // 0x1421504e1: xor rsi, rdi
    rsi = t214;

    // 0x1421504ee: mov r9, r11
    r9 = v8141;

    // 0x1421504f1: xor r9, r8
    r9 = t215;

    // 0x1421504f4: imul r9, r8
    r9 = t216;

    // 0x1421504f8: mov rcx, r9
    rcx = v8345;

    // 0x1421504fb: shr rcx, 0x3c
    rcx = t217;

    // 0x1421504ff: mov r11, r9
    r11 = v8345;

    // 0x142150502: shr r11, 0x20
    r11 = t218;

    // 0x142150506: shr r11, cl
    r11 = t219;

    // 0x142150513: xor rcx, rsi
    rcx = t220;

    // 0x142150516: or rcx, rdx
    rcx = t221;

    // 0x142150519: xor r11, r9
    r11 = t222;

    // 0x14215051c: imul r11, r8
    r11 = t223;

    // 0x142150520: xor r11, rdi
    r11 = t224;

    // 0x14215052d: xor rdx, r11
    rdx = t225;

    // 0x142150533: mov r11, rbx
    r11 = v8127;

    // 0x142150543: sub r8, rax
    r8 = t226;

    // 0x14215054b: add r8, rsi
    r8 = t227;

    // 0x14215054e: imul r8, r13
    r8 = v8440;

    // 0x142150552: or rdx, rcx
    rdx = t228;

    // 0x14215055a: sete cl
    rcx = t229;

    // 0x14215055d: and ecx, r10d
    rcx = t230;

    // 0x142150560: mov r10, rcx
    r10 = v8464;

    // 0x142150571: mov rsi, r15
    rsi = v8211;

    // 0x142150574: xor rsi, rdx
    rsi = t231;

    // 0x142150577: imul rsi, rdx
    rsi = t232;

    // 0x14215057b: mov rcx, rsi
    rcx = v8495;

    // 0x14215057e: shr rcx, 0x3c
    rcx = t233;

    // 0x142150586: mov r12, rsi
    r12 = v8495;

    // 0x142150589: shr r12, 0x20
    r12 = t234;

    // 0x14215058d: shr r12, cl
    r12 = t235;

    // 0x142150590: xor r12, rsi
    r12 = t236;

    // 0x142150593: imul r12, rdx
    r12 = t237;

    // 0x142150597: xor r12, rdi
    r12 = t238;

    // 0x14215059a: add r8, rax
    r8 = t239;

    // 0x14215059d: mov rax, r12
    rax = v8546;

    // 0x1421505a0: sub rax, r8
    rax = t240;

    // 0x1421505ad: add r14, rax
    r14 = t241;

    // 0x1421505ba: mov rax, r15
    rax = v8211;

    // 0x1421505bd: xor rax, rbx
    rax = t242;

    // 0x1421505c0: imul rax, rbx
    rax = t243;

    // 0x1421505c4: mov rcx, rax
    rcx = v8592;

    // 0x1421505c7: shr rcx, 0x3c
    rcx = t244;

    // 0x1421505cb: mov rdx, rax
    rdx = v8592;

    // 0x1421505ce: shr rdx, 0x20
    rdx = t245;

    // 0x1421505d2: shr rdx, cl
    rdx = t246;

    // 0x1421505d5: xor rdx, rax
    rdx = t247;

    // 0x1421505e2: mov r9, r15
    r9 = v8211;

    // 0x1421505e5: xor r9, rdi
    r9 = t248;

    // 0x1421505e8: imul r9, rdi
    r9 = t249;

    // 0x1421505ec: mov rcx, r9
    rcx = v8639;

    // 0x1421505ef: shr rcx, 0x3c
    rcx = t250;

    // 0x1421505f3: mov rsi, r9
    rsi = v8639;

    // 0x1421505f6: shr rsi, 0x20
    rsi = t251;

    // 0x1421505fa: shr rsi, cl
    rsi = t252;

    // 0x1421505fd: imul rdx, rbx
    rdx = t253;

    // 0x142150601: xor rsi, r9
    rsi = t254;

    // 0x142150604: imul rsi, rdi
    rsi = t255;

    // 0x142150608: xor rdx, rsi
    rdx = t256;

    // 0x142150615: mov rdi, r15
    rdi = v8211;

    // 0x142150618: xor rdi, rax
    rdi = t257;

    // 0x14215061b: imul rdi, rax
    rdi = t258;

    // 0x14215061f: mov rcx, rdi
    rcx = v8701;

    // 0x142150622: shr rcx, 0x3c
    rcx = t259;

    // 0x142150626: mov r9, rdi
    r9 = v8701;

    // 0x142150629: shr r9, 0x20
    r9 = t260;

    // 0x14215062d: shr r9, cl
    r9 = t261;

    // 0x14215063a: xor rcx, rdx
    rcx = t262;

    // 0x14215063d: xor r9, rdi
    r9 = t263;

    // 0x142150640: imul r9, rax
    r9 = t264;

    // 0x142150644: xor r9, rsi
    r9 = t265;

    // 0x142150651: xor rax, r9
    rax = t266;

    // 0x142150654: or rax, rcx
    rax = t267;

    // 0x142150661: mov rdi, r15
    rdi = v8211;

    // 0x142150664: xor rdi, rdx
    rdi = t268;

    // 0x142150667: imul rdi, rdx
    rdi = t269;

    // 0x14215066b: mov rcx, rdi
    rcx = v8784;

    // 0x14215066e: shr rcx, 0x3c
    rcx = t270;

    // 0x142150672: mov r9, rdi
    r9 = v8784;

    // 0x142150675: shr r9, 0x20
    r9 = t271;

    // 0x142150679: shr r9, cl
    r9 = t272;

    // 0x14215067c: xor r9, rdi
    r9 = t273;

    // 0x14215067f: imul r9, rdx
    r9 = t274;

    // 0x142150683: xor r9, rsi
    r9 = t275;

    // 0x142150690: xor rcx, r9
    rcx = t276;

    // 0x142150693: imul r14, r10
    r14 = t277;

    // 0x142150697: mov r9, qword ptr [rbp - 0x28]
    r9 = v7281;

    // 0x1421506a1: lea r11, [r8 + r14]
    r11 = t278;

    // 0x1421506af: sub rdx, r11
    rdx = t279;

    // 0x1421506b5: imul rdx, rbx
    rdx = v8859;

    // 0x1421506bb: or rcx, rax
    rcx = t280;

    // 0x1421506be: sete dil
    rdi = t281;

    // 0x1421506cc: mov rax, r15
    rax = v8211;

    // 0x1421506cf: xor rax, r10
    rax = t282;

    // 0x1421506d2: imul rax, r10
    rax = t283;

    // 0x1421506d6: mov rcx, rax
    rcx = v8900;

    // 0x1421506d9: shr rcx, 0x3c
    rcx = t284;

    // 0x1421506dd: mov r15, rax
    r15 = v8900;

    // 0x1421506e0: shr r15, 0x20
    r15 = t285;

    // 0x1421506e4: shr r15, cl
    r15 = t286;

    // 0x1421506e7: and edi, r9d
    rdi = t287;

    // 0x1421506ea: xor r15, rax
    r15 = t288;

    // 0x1421506ed: imul r15, r10
    r15 = t289;

    // 0x1421506f1: xor r15, rsi
    r15 = t290;

    // 0x1421506f4: sub r15, r8
    r15 = t291;

    // 0x1421506f7: sub r15, r14
    r15 = t292;

    // 0x1421506fa: sub r15, rdx
    r15 = t293;

    // 0x142150707: add rax, r15
    rax = t294;

    // 0x14215070a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7204;

    // 0x14215070e: add r11, rsi
    r11 = t295;

    // 0x142150711: add r11, rdx
    r11 = t296;

    // 0x142150714: imul rax, rdi
    rax = t297;

    // 0x142150722: add r11, rcx
    r11 = t298;

    // 0x142150725: add r11, rax
    r11 = t299;

    // 0x142150728: or rdi, rbx
    rdi = t300;

    // 0x14215072b: mov rax, qword ptr [rbp - 0x50]
    rax = v7217;

    // 0x14215072f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7670;

    // 0x142150733: sub rdx, rax
    rdx = t301;

    // 0x142150736: imul rdx, rdi
    rdx = t302;

    // 0x14215073a: add rdx, rax
    rdx = t303;

    // 0x14215073d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6488;

    // 0x14215075a: mov r10, qword ptr [rbp - 0x18]
    r10 = v7260;

    // 0x142150761: mov r9, qword ptr [rbp - 8]
    r9 = v8464;

    // 0x142150765: or r13, r9
    r13 = t304;

    // 0x142150768: imul rcx, r13
    rcx = t305;

    // 0x14215076c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7258;

    // 0x142150770: add rcx, rdx
    rcx = t306;

    // 0x142150773: mov r8, qword ptr [rbp - 0x68]
    r8 = v7230;

    // 0x142150777: sub rdx, r8
    rdx = t307;

    // 0x14215077a: add rdx, rax
    rdx = t308;

    // 0x142150787: add rax, rdx
    rax = t309;

    // 0x14215078a: imul rax, rdi
    rax = t310;

    // 0x14215078e: add rax, r8
    rax = t311;

    // 0x142150795: mov r14, qword ptr [rbp - 0x20]
    r14 = v7243;

    // 0x142150799: mov rax, r14
    rax = v9179;

    // 0x14215079c: mov r8, qword ptr [rbp - 0x58]
    r8 = v7391;

    // 0x1421507a0: sub rax, r8
    rax = t312;

    // 0x1421507a3: mov rdx, rdi
    rdx = v9029;

    // 0x1421507a6: or rdx, r13
    rdx = t313;

    // 0x1421507a9: imul rdx, rax
    rdx = t314;

    // 0x1421507ad: add rdx, r8
    rdx = t315;

    // 0x1421507c4: mov r8, qword ptr [rbp - 0x78]
    r8 = v7283;

    // 0x1421507c8: sub rax, r8
    rax = t316;

    // 0x1421507d5: add rdx, rax
    rdx = t317;

    // 0x1421507d8: imul rdx, rdi
    rdx = t318;

    // 0x1421507dc: add rdx, r8
    rdx = t319;

    // 0x1421507f3: mov r8, qword ptr [rbp - 0x60]
    r8 = v7348;

    // 0x1421507f7: sub rax, r8
    rax = v9279;

    // 0x142150807: imul rdx, r13
    rdx = t320;

    // 0x14215080b: mov r10, qword ptr [rbp - 0x30]
    r10 = v7517;

    // 0x14215080f: sub r10, r8
    r10 = v9310;

    // 0x142150812: sub r10, rdx
    r10 = t321;

    // 0x142150815: imul r10, rdi
    r10 = t322;

    // 0x142150819: add r10, rdx
    r10 = t323;

    // 0x14215081c: add r10, r8
    r10 = v9332;

    // 0x142150826: mov rax, r14
    rax = v9179;

    // 0x142150829: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7378;

    // 0x14215082d: sub rax, rdx
    rax = t324;

    // 0x142150830: imul rax, rdi
    rax = t325;

    // 0x142150834: add rax, rdx
    rax = t326;

    // 0x142150859: add rax, r12
    rax = t327;

    // 0x14215085c: imul rax, r9
    rax = t328;

    // 0x14215086d: add rdx, rax
    rdx = t329;

    // 0x142150877: mov r12, rbx
    r12 = v9060;

    // 0x142150884: imul r13, rax
    r13 = t330;

    // 0x142150892: add rax, r13
    rax = t331;

    // 0x142150895: imul rax, rdi
    rax = t332;

    // 0x142150899: add rcx, rax
    rcx = t333;

    // 0x1421508a6: add rax, rcx
    rax = t334;

    // 0x1421508a9: add rax, r11
    rax = t335;

    // 0x1421508b3: pop rbp
    rbp = v7177;

    // 0x1403de4bb: mov rsp, r12
    rsp = v9450;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9052;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9160;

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
    rsi = v9206;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9258;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9340;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6670;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9375;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v9554;

    // 0x1401c07ec: mov rsi, r8
    rsi = v9530;

    // 0x1401c07f4: mov r15, rcx
    r15 = v9524;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7454;

    // 0x1401c0824: mov r8, rbx
    r8 = v9725;

    // 0x1401c082b: mov r13, r8
    r13 = v9735;

    // 0x1401c0832: mov rcx, r8
    rcx = v9735;

    // 0x1401c0843: xor r13, rbx
    r13 = 0x8681c1b2370bded3;

    // 0x1401c0861: imul r14, rax
    r14 = 0x6b49d200;

    // 0x1401c08b8: xor rbp, rax
    rbp = 0x6e0ef6515c7010d0;

    // 0x1401c08bb: mov r9, rcx
    r9 = v9817;

    // 0x1401c08c5: imul r12, r13
    r12 = 0xc7ac1462e6ef78ba;

    // 0x1401c08d3: mov r8, rbp
    r8 = v9852;

    // 0x14014ff78: mov rsi, r8
    rsi = v9889;

    // 0x14014ff7b: mov rax, rcx
    rax = v9868;

    // 0x14014ff88: mov r10, rsi
    r10 = v9959;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9967;

    // 0x14014ff96: mov rcx, r10
    rcx = v9967;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9835;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x16e1723a0c476b42;

    // 0x14014ffb1: or rax, r9
    rax = v9861;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x140150006: mov rdx, rax
    rdx = v10023;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee70;

    // 0x140097d91: mov r9, rdx
    r9 = v10086;

    // 0x140097d94: mov rax, rcx
    rax = v10063;

    // 0x140097da1: mov r10, rcx
    r10 = v10063;

    // 0x140097da8: mov rsi, r10
    rsi = v10144;

    // 0x140097daf: mov rcx, r10
    rcx = v10144;

    // 0x140097db6: shr rsi, cl
    rsi = v10150;

    // 0x140097ddb: xor rcx, rax
    rcx = 0x1;

    // 0x140097df6: xor r11, rax
    r11 = 0x3;

    // 0x140097e11: xor rsi, rax
    rsi = 0x2;

    // 0x140097e14: mov r10, rcx
    r10 = v10199;

    // 0x140097e1c: mov rax, r10
    rax = v10236;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t336;
    *(uint8_t*)0x7fff001fee4e = t337;
    *(uint8_t*)0x7fff001fee4d = t338;
    *(uint8_t*)0x7fff001fee4c = t339;
    *(uint8_t*)0x7fff001fee4b = t340;
    *(uint8_t*)0x7fff001fee4a = t341;
    *(uint8_t*)0x7fff001fee49 = t342;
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
    *(uint8_t*)0x7fff001fee77 = t343;
    *(uint8_t*)0x7fff001fee76 = t344;
    *(uint8_t*)0x7fff001fee75 = t345;
    *(uint8_t*)0x7fff001fee74 = t346;
    *(uint8_t*)0x7fff001fee73 = t347;
    *(uint8_t*)0x7fff001fee72 = t348;
    *(uint8_t*)0x7fff001fee71 = t349;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t350;
    *(uint8_t*)0x7fff001fee96 = t351;
    *(uint8_t*)0x7fff001fee95 = t352;
    *(uint8_t*)0x7fff001fee94 = t353;
    *(uint8_t*)0x7fff001fee93 = t354;
    *(uint8_t*)0x7fff001fee92 = t355;
    *(uint8_t*)0x7fff001fee91 = t356;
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
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t357;
    *(uint8_t*)0x7fff001feece = t358;
    *(uint8_t*)0x7fff001feecd = t359;
    *(uint8_t*)0x7fff001feecc = t360;
    *(uint8_t*)0x7fff001feecb = t361;
    *(uint8_t*)0x7fff001feeca = t362;
    *(uint8_t*)0x7fff001feec9 = t363;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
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
    *(uint8_t*)0x7fff001fee27 = t364;
    *(uint8_t*)0x7fff001fee26 = t365;
    *(uint8_t*)0x7fff001fee25 = t366;
    *(uint8_t*)0x7fff001fee24 = t367;
    *(uint8_t*)0x7fff001fee23 = t368;
    *(uint8_t*)0x7fff001fee22 = t369;
    *(uint8_t*)0x7fff001fee21 = t370;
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
    *(uint8_t*)0x7fff001fef2f = t371;
    *(uint8_t*)0x7fff001fef2e = t372;
    *(uint8_t*)0x7fff001fef2d = t373;
    *(uint8_t*)0x7fff001fef2c = t374;
    *(uint8_t*)0x7fff001fef2b = t375;
    *(uint8_t*)0x7fff001fef2a = t376;
    *(uint8_t*)0x7fff001fef29 = t377;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t378;
    *(uint8_t*)0x7fff001fef3e = t379;
    *(uint8_t*)0x7fff001fef3d = t380;
    *(uint8_t*)0x7fff001fef3c = t381;
    *(uint8_t*)0x7fff001fef3b = t382;
    *(uint8_t*)0x7fff001fef3a = t383;
    *(uint8_t*)0x7fff001fef39 = t384;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t385;
    *(uint8_t*)0x7fff001fef46 = t386;
    *(uint8_t*)0x7fff001fef45 = t387;
    *(uint8_t*)0x7fff001fef44 = t388;
    *(uint8_t*)0x7fff001fef43 = t389;
    *(uint8_t*)0x7fff001fef42 = t390;
    *(uint8_t*)0x7fff001fef41 = t391;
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
    *(uint8_t*)0x7fff001fef67 = t392;
    *(uint8_t*)0x7fff001fef66 = t393;
    *(uint8_t*)0x7fff001fef65 = t394;
    *(uint8_t*)0x7fff001fef64 = t395;
    *(uint8_t*)0x7fff001fef63 = t396;
    *(uint8_t*)0x7fff001fef62 = t397;
    *(uint8_t*)0x7fff001fef61 = t398;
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
    *(uint8_t*)0x7fff001fef97 = t399;
    *(uint8_t*)0x7fff001fef96 = t400;
    *(uint8_t*)0x7fff001fef95 = t401;
    *(uint8_t*)0x7fff001fef94 = t402;
    *(uint8_t*)0x7fff001fef93 = t403;
    *(uint8_t*)0x7fff001fef92 = t404;
    *(uint8_t*)0x7fff001fef91 = t405;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t406;
    *(uint8_t*)0x7fff001fef9e = t407;
    *(uint8_t*)0x7fff001fef9d = t408;
    *(uint8_t*)0x7fff001fef9c = t409;
    *(uint8_t*)0x7fff001fef9b = t410;
    *(uint8_t*)0x7fff001fef9a = t411;
    *(uint8_t*)0x7fff001fef99 = t412;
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
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140411bb0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400dc91c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400dc92d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c450f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t392;
    *(uint8_t*)0x7fff001fee36 = t393;
    *(uint8_t*)0x7fff001fee35 = t394;
    *(uint8_t*)0x7fff001fee34 = t395;
    *(uint8_t*)0x7fff001fee33 = t396;
    *(uint8_t*)0x7fff001fee32 = t397;
    *(uint8_t*)0x7fff001fee31 = t398;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c45106: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x140c4510f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t420;
    *(uint8_t*)0x7fff001fee0e = t421;
    *(uint8_t*)0x7fff001fee0d = t422;
    *(uint8_t*)0x7fff001fee0c = t423;
    *(uint8_t*)0x7fff001fee0b = t424;
    *(uint8_t*)0x7fff001fee0a = t425;
    *(uint8_t*)0x7fff001fee09 = t426;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x140c4511b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t427;
    *(uint8_t*)0x7fff001fed46 = t428;
    *(uint8_t*)0x7fff001fed45 = t429;
    *(uint8_t*)0x7fff001fed44 = t430;
    *(uint8_t*)0x7fff001fed43 = t431;
    *(uint8_t*)0x7fff001fed42 = t432;
    *(uint8_t*)0x7fff001fed41 = t433;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x140c45132: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x140c4513e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x140c4514d: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140c45161: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x360a707f5026258e;

    // 0x140c45199: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t434;
    *(uint8_t*)0x7fff001fedfe = t435;
    *(uint8_t*)0x7fff001fedfd = t436;
    *(uint8_t*)0x7fff001fedfc = t437;
    *(uint8_t*)0x7fff001fedfb = t438;
    *(uint8_t*)0x7fff001fedfa = t439;
    *(uint8_t*)0x7fff001fedf9 = t440;
    *(uint64_t*)0x7fff001fedf8 = v2932;

    // 0x140c451a8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t441;
    *(uint8_t*)0x7fff001fedf6 = t442;
    *(uint8_t*)0x7fff001fedf5 = t443;
    *(uint8_t*)0x7fff001fedf4 = t444;
    *(uint8_t*)0x7fff001fedf3 = t445;
    *(uint8_t*)0x7fff001fedf2 = t446;
    *(uint8_t*)0x7fff001fedf1 = t447;
    *(uint64_t*)0x7fff001fedf0 = v2949;

    // 0x140c451ac: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed3f = t427;
    *(uint8_t*)0x7fff001fed3e = t428;
    *(uint8_t*)0x7fff001fed3d = t429;
    *(uint8_t*)0x7fff001fed3c = t430;
    *(uint8_t*)0x7fff001fed3b = t431;
    *(uint8_t*)0x7fff001fed3a = t432;
    *(uint8_t*)0x7fff001fed39 = t433;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x140c451d1: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001fed3f = t434;
    *(uint8_t*)0x7fff001fed3e = t435;
    *(uint8_t*)0x7fff001fed3d = t436;
    *(uint8_t*)0x7fff001fed3c = t437;
    *(uint8_t*)0x7fff001fed3b = t438;
    *(uint8_t*)0x7fff001fed3a = t439;
    *(uint8_t*)0x7fff001fed39 = t440;
    *(uint64_t*)0x7fff001fed38 = v2932;

    // 0x140c45212: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x69;
    *(uint8_t*)0x7fff001fed4e = 0xa8;
    *(uint8_t*)0x7fff001fed4d = 0x80;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0xb8;
    *(uint8_t*)0x7fff001fed4a = 0xb1;
    *(uint8_t*)0x7fff001fed49 = 0x92;
    *(uint64_t*)0x7fff001fed48 = v3042;

    // 0x140c45220: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed38 = v3055;

    // 0x140c4524b: mov qword ptr [rdi + rax], r9
    *(uint64_t*)0x7fff001fed38 = v3042;

    // 0x140c4527d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7052aaa9566f5bf3;

    // 0x140c45290: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x7052aaa9566f5bf4;

    // 0x140c45297: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3215;

    // 0x140c45354: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3346;

    // 0x140c453ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5d1bfa7d571a6d8d;

    // 0x140c453bb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3547;

    // 0x140c453cc: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3261;

    // 0x140c45421: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0xdc;
    *(uint8_t*)0x7fff001fed56 = 0xcc;
    *(uint8_t*)0x7fff001fed55 = 0xb9;
    *(uint8_t*)0x7fff001fed54 = 0xad;
    *(uint8_t*)0x7fff001fed53 = 0x82;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0x58;
    *(uint64_t*)0x7fff001fed50 = v3678;

    // 0x140c45469: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v3762;

    // 0x140c45480: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x140c45496: cmp edi, 8
    *(bytes<0>*)<sym> = 0x18aff935;

    // 0x140c454b0: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3879;

    // 0x140c454be: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140c454c5: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x140c454d6: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x722ae290;

    // 0x140c455b9: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2891;

    // 0x140c455ca: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3726;

    // 0x140c455d4: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xc7;
    *(uint8_t*)0x7fff001fed7e = 0x8e;
    *(uint8_t*)0x7fff001fed7d = 0x1c;
    *(uint8_t*)0x7fff001fed7c = 0x74;
    *(uint8_t*)0x7fff001fed7b = 0x94;
    *(uint8_t*)0x7fff001fed7a = 0xa9;
    *(uint8_t*)0x7fff001fed79 = 0x7c;
    *(uint64_t*)0x7fff001fed78 = v4244;

    // 0x140c45605: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xb5;
    *(uint8_t*)0x7fff001fed86 = 0x6a;
    *(uint8_t*)0x7fff001fed85 = 0x61;
    *(uint8_t*)0x7fff001fed84 = 0x73;
    *(uint8_t*)0x7fff001fed83 = 0x2a;
    *(uint8_t*)0x7fff001fed82 = 0x48;
    *(uint8_t*)0x7fff001fed81 = 0x44;
    *(uint64_t*)0x7fff001fed80 = v4304;

    // 0x140c45735: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa0fa81069b1b6cdd;

    // 0x140c45755: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf47b5484e417c92a;

    // 0x140c45784: mov qword ptr [r14 + r15], rdi
    *(uint8_t*)0x7fff001fed3f = 0xa2;
    *(uint8_t*)0x7fff001fed3e = 0xb7;
    *(uint8_t*)0x7fff001fed3d = 0x3c;
    *(uint8_t*)0x7fff001fed3c = 0x91;
    *(uint8_t*)0x7fff001fed3b = 0x3b;
    *(uint8_t*)0x7fff001fed3a = 0xfd;
    *(uint8_t*)0x7fff001fed39 = 0x1f;
    *(uint64_t*)0x7fff001fed38 = v4144;

    // 0x140c4580c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4902;

    // 0x140c45813: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4681;

    // 0x140c45820: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4933;

    // 0x140c4587b: cmp r8, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x140c458b2: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5105;

    // 0x140c458c6: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t449;
    *(uint8_t*)0x7fff001fedb6 = t450;
    *(uint8_t*)0x7fff001fedb5 = t451;
    *(uint8_t*)0x7fff001fedb4 = t452;
    *(uint8_t*)0x7fff001fedb3 = t453;
    *(uint8_t*)0x7fff001fedb2 = t454;
    *(uint8_t*)0x7fff001fedb1 = t455;
    *(uint64_t*)0x7fff001fedb0 = v5136;

    // 0x140c459a9: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5404;

    // 0x140c459f8: cmp r10, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x140c45a2d: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v5560;

    // 0x140c45a3b: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t457;
    *(uint8_t*)0x7fff001fee1e = t458;
    *(uint8_t*)0x7fff001fee1d = t459;
    *(uint8_t*)0x7fff001fee1c = t460;
    *(uint8_t*)0x7fff001fee1b = t461;
    *(uint8_t*)0x7fff001fee1a = t462;
    *(uint8_t*)0x7fff001fee19 = t463;
    *(uint64_t*)0x7fff001fee18 = v5589;

    // 0x140c45a5b: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5631;

    // 0x140c45b7f: or r13d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t464;

    // 0x140c45bde: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6083;

    // 0x140c45c03: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6148;

    // 0x140c45c14: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5927;

    // 0x140c45c6d: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v5946;

    // 0x140c45cdc: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x140c45d04: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140c45d3c: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v6490;

    // 0x140c45d40: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t465;
    *(uint8_t*)0x7fff001fee4e = t466;
    *(uint8_t*)0x7fff001fee4d = t467;
    *(uint8_t*)0x7fff001fee4c = t468;
    *(uint8_t*)0x7fff001fee4b = t469;
    *(uint8_t*)0x7fff001fee4a = t470;
    *(uint8_t*)0x7fff001fee49 = t471;
    *(uint64_t*)0x7fff001fee48 = v6260;

    // 0x140c45d45: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t472;
    *(uint8_t*)0x7fff001feece = t473;
    *(uint8_t*)0x7fff001feecd = t474;
    *(uint8_t*)0x7fff001feecc = t475;
    *(uint8_t*)0x7fff001feecb = t476;
    *(uint8_t*)0x7fff001feeca = t477;
    *(uint8_t*)0x7fff001feec9 = t478;
    *(uint64_t*)0x7fff001feec8 = v6304;

    // 0x140c45d51: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x140c45d86: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6596;

    // 0x140c45db8: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t479;
    *(uint8_t*)0x7fff001fef9e = t480;
    *(uint8_t*)0x7fff001fef9d = t481;
    *(uint8_t*)0x7fff001fef9c = t482;
    *(uint8_t*)0x7fff001fef9b = t483;
    *(uint8_t*)0x7fff001fef9a = t484;
    *(uint8_t*)0x7fff001fef99 = t485;
    *(uint64_t*)0x7fff001fef98 = v6670;

    // 0x140c45dec: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t486;
    *(uint8_t*)0x7fff001fefb6 = t487;
    *(uint8_t*)0x7fff001fefb5 = t488;
    *(uint8_t*)0x7fff001fefb4 = t489;
    *(uint8_t*)0x7fff001fefb3 = t490;
    *(uint8_t*)0x7fff001fefb2 = t491;
    *(uint8_t*)0x7fff001fefb1 = t492;
    *(uint64_t*)0x7fff001fefb0 = v6724;

    // 0x140c45e7b: mov qword ptr [r12 + 0x198], r9
    *(uint64_t*)0x7fff001fefd8 = v6865;

    // 0x140c45ecf: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v6969;

    // 0x140c45eff: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7022;

    // 0x1421500e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t493;
    *(uint8_t*)0x7fff001fee36 = t494;
    *(uint8_t*)0x7fff001fee35 = t495;
    *(uint8_t*)0x7fff001fee34 = t496;
    *(uint8_t*)0x7fff001fee33 = t497;
    *(uint8_t*)0x7fff001fee32 = t498;
    *(uint8_t*)0x7fff001fee31 = t499;
    *(uint64_t*)0x7fff001fee30 = v7177;

    // 0x1421500ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xf7;
    *(uint8_t*)0x7fff001fedee = 0xd6;
    *(uint8_t*)0x7fff001feded = 0x4c;
    *(uint8_t*)0x7fff001fedec = 0xef;
    *(uint8_t*)0x7fff001fedeb = 0xd;
    *(uint8_t*)0x7fff001fedea = 0xb1;
    *(uint8_t*)0x7fff001fede9 = 0xef;
    *(uint64_t*)0x7fff001fede8 = v7204;

    // 0x1421500f8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t500;
    *(uint8_t*)0x7fff001fede6 = t501;
    *(uint8_t*)0x7fff001fede5 = t502;
    *(uint8_t*)0x7fff001fede4 = t503;
    *(uint8_t*)0x7fff001fede3 = t504;
    *(uint8_t*)0x7fff001fede2 = t505;
    *(uint8_t*)0x7fff001fede1 = t506;
    *(uint64_t*)0x7fff001fede0 = v7217;

    // 0x142150101: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v7230;

    // 0x14215010d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t514;
    *(uint8_t*)0x7fff001fee16 = t515;
    *(uint8_t*)0x7fff001fee15 = t516;
    *(uint8_t*)0x7fff001fee14 = t517;
    *(uint8_t*)0x7fff001fee13 = t518;
    *(uint8_t*)0x7fff001fee12 = t519;
    *(uint8_t*)0x7fff001fee11 = t520;
    *(uint64_t*)0x7fff001fee10 = v7243;

    // 0x142150135: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x16f2e6cb52a3d36a;

    // 0x142150146: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t521;
    *(uint8_t*)0x7fff001fedbe = t522;
    *(uint8_t*)0x7fff001fedbd = t523;
    *(uint8_t*)0x7fff001fedbc = t524;
    *(uint8_t*)0x7fff001fedbb = t525;
    *(uint8_t*)0x7fff001fedba = t526;
    *(uint8_t*)0x7fff001fedb9 = t527;
    *(uint64_t*)0x7fff001fedb8 = v7283;

    // 0x142150161: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v7258;

    // 0x142150180: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7348;

    // 0x142150188: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7281;

    // 0x14215019c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t528;
    *(uint8_t*)0x7fff001fedc6 = t529;
    *(uint8_t*)0x7fff001fedc5 = t530;
    *(uint8_t*)0x7fff001fedc4 = t531;
    *(uint8_t*)0x7fff001fedc3 = t532;
    *(uint8_t*)0x7fff001fedc2 = t533;
    *(uint8_t*)0x7fff001fedc1 = t534;
    *(uint64_t*)0x7fff001fedc0 = v7378;

    // 0x1421501a8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xde;
    *(uint8_t*)0x7fff001fedde = 0xb8;
    *(uint8_t*)0x7fff001feddd = 0xce;
    *(uint8_t*)0x7fff001feddc = 0xf;
    *(uint8_t*)0x7fff001feddb = 0xfe;
    *(uint8_t*)0x7fff001fedda = 0x54;
    *(uint8_t*)0x7fff001fedd9 = 0xe4;
    *(uint64_t*)0x7fff001fedd8 = v7391;

    // 0x1421501ac: mov byte ptr [rax + r8], sil
    *(uint8_t*)0x140331f80 = 0x0;

    // 0x1421501ee: mov qword ptr [rdx + r8], rsi
    *(uint8_t*)0x7fff001ff03f = 0xc;
    *(uint8_t*)0x7fff001ff03e = 0x3c;
    *(uint8_t*)0x7fff001ff03d = 0xf7;
    *(uint8_t*)0x7fff001ff03c = 0xb1;
    *(uint8_t*)0x7fff001ff03b = 0x36;
    *(uint8_t*)0x7fff001ff03a = 0x9b;
    *(uint8_t*)0x7fff001ff039 = 0xd7;
    *(uint64_t*)0x7fff001ff038 = v7454;

    // 0x14215022c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7517;

    // 0x142150297: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0xcd;
    *(uint8_t*)0x7fff001fee1e = 0xc2;
    *(uint8_t*)0x7fff001fee1d = 0xc7;
    *(uint8_t*)0x7fff001fee1c = 0x3b;
    *(uint8_t*)0x7fff001fee1b = 0x9d;
    *(uint8_t*)0x7fff001fee1a = 0x3f;
    *(uint8_t*)0x7fff001fee19 = 0x44;
    *(uint64_t*)0x7fff001fee18 = v7260;

    // 0x1421502ab: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7649;

    // 0x142150360: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t535;
    *(uint8_t*)0x7fff001fedfe = t536;
    *(uint8_t*)0x7fff001fedfd = t537;
    *(uint8_t*)0x7fff001fedfc = t538;
    *(uint8_t*)0x7fff001fedfb = t539;
    *(uint8_t*)0x7fff001fedfa = t540;
    *(uint8_t*)0x7fff001fedf9 = t541;
    *(uint64_t*)0x7fff001fedf8 = v7670;

    // 0x1421503b8: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7963;

    // 0x1421503c9: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v7992;

    // 0x1421503f5: mov qword ptr [r15 + r8], rax
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v7992;

    // 0x1421503f9: mov dword ptr [r10 + r8], r13d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x2;
    *(uint8_t*)0x7fff001ff021 = 0xbf;
    *(uint8_t*)0x7fff001ff020 = 0x20;
    *(uint32_t*)0x7fff001ff020 = 0x2bf20;

    // 0x142150416: cmp r11, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x14215041c: and eax, ebx
    *(bytes<0>*)<sym> = t543;

    // 0x142150433: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x29bf1d8f2b023ad4;

    // 0x14215046b: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v8181;

    // 0x14215055d: and ecx, r10d
    *(bytes<0>*)<sym> = t544;

    // 0x142150563: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t545;
    *(uint8_t*)0x7fff001fee2e = t546;
    *(uint8_t*)0x7fff001fee2d = t547;
    *(uint8_t*)0x7fff001fee2c = t548;
    *(uint8_t*)0x7fff001fee2b = t549;
    *(uint8_t*)0x7fff001fee2a = t550;
    *(uint8_t*)0x7fff001fee29 = t551;
    *(uint64_t*)0x7fff001fee28 = v8464;

    // 0x142150582: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xee;
    *(uint64_t*)0x7fff001fee20 = v6488;

    // 0x1421506e7: and edi, r9d
    *(bytes<0>*)<sym> = t552;

    // 0x142150741: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001fee47 = t553;
    *(uint8_t*)0x7fff001fee46 = t554;
    *(uint8_t*)0x7fff001fee45 = t555;
    *(uint8_t*)0x7fff001fee44 = t556;
    *(uint8_t*)0x7fff001fee43 = t557;
    *(uint8_t*)0x7fff001fee42 = t558;
    *(uint8_t*)0x7fff001fee41 = t559;
    *(uint64_t*)0x7fff001fee40 = v9021;

    // 0x142150744: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t560;
    *(uint8_t*)0x7fff001fee4e = t561;
    *(uint8_t*)0x7fff001fee4d = t562;
    *(uint8_t*)0x7fff001fee4c = t563;
    *(uint8_t*)0x7fff001fee4b = t564;
    *(uint8_t*)0x7fff001fee4a = t565;
    *(uint8_t*)0x7fff001fee49 = t566;
    *(uint64_t*)0x7fff001fee48 = v9052;

    // 0x142150791: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t567;
    *(uint8_t*)0x7fff001fee76 = t568;
    *(uint8_t*)0x7fff001fee75 = t569;
    *(uint8_t*)0x7fff001fee74 = t570;
    *(uint8_t*)0x7fff001fee73 = t571;
    *(uint8_t*)0x7fff001fee72 = t572;
    *(uint8_t*)0x7fff001fee71 = t573;
    *(uint64_t*)0x7fff001fee70 = v9160;

    // 0x1421507b0: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t574;
    *(uint8_t*)0x7fff001feece = t575;
    *(uint8_t*)0x7fff001feecd = t576;
    *(uint8_t*)0x7fff001feecc = t577;
    *(uint8_t*)0x7fff001feecb = t578;
    *(uint8_t*)0x7fff001feeca = t579;
    *(uint8_t*)0x7fff001feec9 = t580;
    *(uint64_t*)0x7fff001feec8 = v9206;

    // 0x1421507df: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t581;
    *(uint8_t*)0x7fff001fef2e = t582;
    *(uint8_t*)0x7fff001fef2d = t583;
    *(uint8_t*)0x7fff001fef2c = t584;
    *(uint8_t*)0x7fff001fef2b = t585;
    *(uint8_t*)0x7fff001fef2a = t586;
    *(uint8_t*)0x7fff001fef29 = t587;
    *(uint64_t*)0x7fff001fef28 = v9258;

    // 0x14215081f: mov qword ptr [rbx + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t588;
    *(uint8_t*)0x7fff001fef36 = t589;
    *(uint8_t*)0x7fff001fef35 = t590;
    *(uint8_t*)0x7fff001fef34 = t591;
    *(uint8_t*)0x7fff001fef33 = t592;
    *(uint8_t*)0x7fff001fef32 = t593;
    *(uint8_t*)0x7fff001fef31 = t594;
    *(uint64_t*)0x7fff001fef30 = v9340;

    // 0x142150837: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t595;
    *(uint8_t*)0x7fff001fefb6 = t596;
    *(uint8_t*)0x7fff001fefb5 = t597;
    *(uint8_t*)0x7fff001fefb4 = t598;
    *(uint8_t*)0x7fff001fefb3 = t599;
    *(uint8_t*)0x7fff001fefb2 = t600;
    *(uint8_t*)0x7fff001fefb1 = t601;
    *(uint64_t*)0x7fff001fefb0 = v9375;

    // 0x142150848: mov qword ptr [rbx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9394;

    // 0x142150870: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t602;
    *(uint8_t*)0x7fff001fefe6 = t603;
    *(uint8_t*)0x7fff001fefe5 = t604;
    *(uint8_t*)0x7fff001fefe4 = t605;
    *(uint8_t*)0x7fff001fefe3 = t606;
    *(uint8_t*)0x7fff001fefe2 = t607;
    *(uint8_t*)0x7fff001fefe1 = t608;
    *(uint64_t*)0x7fff001fefe0 = v9431;

    // 0x1403de4be: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x1403de4c3;

    // 0x1403de4cb: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x1403de4cf;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t609;
    *(uint8_t*)0x7fff001feff6 = t610;
    *(uint8_t*)0x7fff001feff5 = t611;
    *(uint8_t*)0x7fff001feff4 = t612;
    *(uint8_t*)0x7fff001feff3 = t613;
    *(uint8_t*)0x7fff001feff2 = t614;
    *(uint8_t*)0x7fff001feff1 = t615;
    *(uint64_t*)0x7fff001feff0 = v9560;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t616;
    *(uint8_t*)0x7fff001fefee = t617;
    *(uint8_t*)0x7fff001fefed = t618;
    *(uint8_t*)0x7fff001fefec = t619;
    *(uint8_t*)0x7fff001fefeb = t620;
    *(uint8_t*)0x7fff001fefea = t621;
    *(uint8_t*)0x7fff001fefe9 = t622;
    *(uint64_t*)0x7fff001fefe8 = v9536;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t623;
    *(uint8_t*)0x7fff001fefe6 = t624;
    *(uint8_t*)0x7fff001fefe5 = t625;
    *(uint8_t*)0x7fff001fefe4 = t626;
    *(uint8_t*)0x7fff001fefe3 = t627;
    *(uint8_t*)0x7fff001fefe2 = t628;
    *(uint8_t*)0x7fff001fefe1 = t629;
    *(uint64_t*)0x7fff001fefe0 = v9558;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9534;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t630;
    *(uint8_t*)0x7fff001fefd6 = t631;
    *(uint8_t*)0x7fff001fefd5 = t632;
    *(uint8_t*)0x7fff001fefd4 = t633;
    *(uint8_t*)0x7fff001fefd3 = t634;
    *(uint8_t*)0x7fff001fefd2 = t635;
    *(uint8_t*)0x7fff001fefd1 = t636;
    *(uint64_t*)0x7fff001fefd0 = v9544;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t637;
    *(uint8_t*)0x7fff001fefce = t638;
    *(uint8_t*)0x7fff001fefcd = t639;
    *(uint8_t*)0x7fff001fefcc = t640;
    *(uint8_t*)0x7fff001fefcb = t641;
    *(uint8_t*)0x7fff001fefca = t642;
    *(uint8_t*)0x7fff001fefc9 = t643;
    *(uint64_t*)0x7fff001fefc8 = v9576;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t644;
    *(uint8_t*)0x7fff001fefc6 = t645;
    *(uint8_t*)0x7fff001fefc5 = t646;
    *(uint8_t*)0x7fff001fefc4 = t647;
    *(uint8_t*)0x7fff001fefc3 = t648;
    *(uint8_t*)0x7fff001fefc2 = t649;
    *(uint8_t*)0x7fff001fefc1 = t650;
    *(uint64_t*)0x7fff001fefc0 = v9566;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t651;
    *(uint8_t*)0x7fff001fefbe = t652;
    *(uint8_t*)0x7fff001fefbd = t653;
    *(uint8_t*)0x7fff001fefbc = t654;
    *(uint8_t*)0x7fff001fefbb = t655;
    *(uint8_t*)0x7fff001fefba = t656;
    *(uint8_t*)0x7fff001fefb9 = t657;
    *(uint64_t*)0x7fff001fefb8 = v9574;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t658;
    *(uint8_t*)0x7fff001fef16 = t659;
    *(uint8_t*)0x7fff001fef15 = t660;
    *(uint8_t*)0x7fff001fef14 = t661;
    *(uint8_t*)0x7fff001fef13 = t662;
    *(uint8_t*)0x7fff001fef12 = t663;
    *(uint8_t*)0x7fff001fef11 = t664;
    *(uint64_t*)0x7fff001fef10 = v9580;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x6b;
    *(uint8_t*)0x7fff001feed2 = 0x49;
    *(uint8_t*)0x7fff001feed1 = 0xd2;
    *(uint64_t*)0x7fff001feed0 = v9797;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001feecf = t665;
    *(uint8_t*)0x7fff001feece = t666;
    *(uint8_t*)0x7fff001feecd = t667;
    *(uint8_t*)0x7fff001feecc = t668;
    *(uint8_t*)0x7fff001feecb = t669;
    *(uint8_t*)0x7fff001feeca = t670;
    *(uint8_t*)0x7fff001feec9 = t671;
    *(uint64_t*)0x7fff001feec8 = v9708;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001feec7 = t672;
    *(uint8_t*)0x7fff001feec6 = t673;
    *(uint8_t*)0x7fff001feec5 = t674;
    *(uint8_t*)0x7fff001feec4 = t675;
    *(uint8_t*)0x7fff001feec3 = t676;
    *(uint8_t*)0x7fff001feec2 = t677;
    *(uint8_t*)0x7fff001feec1 = t678;
    *(uint64_t*)0x7fff001feec0 = v9706;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001feebf = 0xc;
    *(uint8_t*)0x7fff001feebe = 0x3c;
    *(uint8_t*)0x7fff001feebd = 0xf7;
    *(uint8_t*)0x7fff001feebc = 0xb1;
    *(uint8_t*)0x7fff001feebb = 0x36;
    *(uint8_t*)0x7fff001feeba = 0x9b;
    *(uint8_t*)0x7fff001feeb9 = 0xd7;
    *(uint64_t*)0x7fff001feeb8 = v9725;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x15;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee87 = 0x6e;
    *(uint8_t*)0x7fff001fee86 = 0xe;
    *(uint8_t*)0x7fff001fee85 = 0xf6;
    *(uint8_t*)0x7fff001fee84 = 0x51;
    *(uint8_t*)0x7fff001fee83 = 0x5c;
    *(uint8_t*)0x7fff001fee82 = 0x70;
    *(uint8_t*)0x7fff001fee81 = 0x10;
    *(uint64_t*)0x7fff001fee80 = v9959;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v9996;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee77 = 0x16;
    *(uint8_t*)0x7fff001fee76 = 0xe1;
    *(uint8_t*)0x7fff001fee75 = 0x72;
    *(uint8_t*)0x7fff001fee74 = 0x3a;
    *(uint8_t*)0x7fff001fee73 = 0xc;
    *(uint8_t*)0x7fff001fee72 = 0x47;
    *(uint8_t*)0x7fff001fee71 = 0x6b;
    *(uint64_t*)0x7fff001fee70 = v10009;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = 0x1;
```
