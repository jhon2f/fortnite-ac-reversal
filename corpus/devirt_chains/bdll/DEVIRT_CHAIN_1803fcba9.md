# Devirtualized pseudocode — chain bdll_1803fcba9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803fcba9` |
| seed | `0xc817971b18b2d502` |
| insns_emulated | `4000` |
| expected_insns | `1633` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1202` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1494 |
| raw mem_writes | 6415 |
| stmts after lifting | 7909 |
| constant-only writes before fold | 6600 |
| constant-only writes after fold  | 6600 |
| byte-stores coalesced | 187 |
| stmts killed by DCE | 5885 |
| CSE duplicate RHS avoided | 33 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1204
```

## CSE common sub-expressions

```
    t1 = (v4904 - v4896)
    t2 = (v4914 + v4906)
    t3 = (v4933 - v4896)
    t4 = (v4935 + v4926)
    t5 = (v4951 * v4953)
    t6 = (v4943 - v5131)
    t7 = (v5143 + v5135)
    t8 = (v4916 - v5131)
    t9 = (v5131 + v4896)
   t10 = (v5189 + v5181)
   t11 = -(v5268)
   t12 = (v5025 - v5268)
   t13 = (v5376 - v5368)
   t14 = (v5378 + v5386)
   t15 = (v5400 - v5396)
   t16 = (v5408 + v5386)
   t17 = (v5388 - v5396)
   t18 = (v5396 + v5368)
   t19 = (v5460 + v5452)
   t20 = (v5550 & 0xffffffffffffff00)
   t21 = (v5559 | v5552)
   t22 = (v5568 * v5561)
   t23 = (v5570 - v5548)
   t24 = (v5588 * v5548)
   t25 = (v5633 | v5552)
   t26 = (v5642 * v5635)
   t27 = (v5608 + v5548)
   t28 = -(v5608)
   t29 = (v5658 - v5548)
   t30 = (v5660 + v5644)
   t31 = (v6768 * v6359)
   t32 = (v6775 - v6456)
   t33 = (v6789 * v6577)
   t34 = (v6791 + v6779)
   t35 = (v7275 * v7282)
   t36 = (v7318 * v6590)
   t37 = (v7651 ^ v7649)
   t38 = (v7653 * v7649)
   t39 = (v7664 >> 0x3c)
   t40 = (v7673 >> 0x20)
   t41 = (v7675 >> (zext<64>(extract<7:0>(v7666)) & 0x3f))
   t42 = (v7691 ^ v7689)
   t43 = (v7693 * v7689)
   t44 = (v7704 >> 0x3c)
   t45 = (v7713 >> 0x20)
   t46 = (v7715 >> (zext<64>(extract<7:0>(v7706)) & 0x3f))
   t47 = (v7682 ^ v7660)
   t48 = (v7729 * v7649)
   t49 = (v7722 ^ v7700)
   t50 = (v7740 * v7689)
   t51 = (v7736 ^ v7747)
   t52 = zext<?>(v7819)
   t53 = concat(0x0, ((v7813 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v7835)
   t55 = (v7849 ^ v7845)
   t56 = (v7851 * v7845)
   t57 = (v7862 >> 0x3c)
   t58 = (v7871 >> 0x20)
   t59 = (v7873 >> (zext<64>(extract<7:0>(v7864)) & 0x3f))
   t60 = (v7880 ^ v7858)
   t61 = (v7917 * v7845)
   t62 = (v7924 ^ v7747)
   t63 = concat(0x0, ((v7959 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v7963)
   t65 = (v7975 ^ v7973)
   t66 = (v7977 * v7973)
   t67 = (v7988 >> 0x3c)
   t68 = (v7997 >> 0x20)
   t69 = (v7999 >> (zext<64>(extract<7:0>(v7990)) & 0x3f))
   t70 = (v8006 ^ v7984)
   t71 = (v8013 * v7973)
   t72 = (v8020 ^ v7747)
   t73 = concat(0x0, ((v8039 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v8054)
   t75 = (v8066 ^ v8064)
   t76 = (v8068 * v8064)
   t77 = (v8079 >> 0x3c)
   t78 = (v8088 >> 0x20)
   t79 = (v8090 >> (zext<64>(extract<7:0>(v8081)) & 0x3f))
   t80 = (v8097 ^ v8075)
   t81 = (v8122 * v8064)
   t82 = (v8129 ^ v7747)
   t83 = (v8169 + v8161)
   t84 = (v8218 ^ v8214)
   t85 = (v8220 * v8214)
   t86 = (v8231 >> 0x3c)
   t87 = (v8240 >> 0x20)
   t88 = (v8242 >> (zext<64>(extract<7:0>(v8233)) & 0x3f))
   t89 = (v8258 ^ v8256)
   t90 = (v8260 * v8256)
   t91 = (v8271 >> 0x3c)
   t92 = (v8280 >> 0x20)
   t93 = (v8282 >> (zext<64>(extract<7:0>(v8273)) & 0x3f))
   t94 = (v8249 ^ v8227)
   t95 = (v8296 * v8214)
   t96 = (v8289 ^ v8267)
   t97 = (v8307 * v8256)
   t98 = (v8314 ^ v8303)
   t99 = concat(0x0, ((v8397 == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v8401)
  t101 = (v8413 ^ v8411)
  t102 = (v8415 * v8411)
  t103 = (v8426 >> 0x3c)
  t104 = (v8435 >> 0x20)
  t105 = (v8437 >> (zext<64>(extract<7:0>(v8428)) & 0x3f))
  t106 = (v8444 ^ v8422)
  t107 = (v8468 * v8411)
  t108 = (v8475 ^ v8303)
  t109 = concat(0x0, ((v8501 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v8505)
  t111 = (v8517 ^ v8515)
  t112 = (v8519 * v8515)
  t113 = (v8530 >> 0x3c)
  t114 = (v8539 >> 0x20)
  t115 = (v8541 >> (zext<64>(extract<7:0>(v8532)) & 0x3f))
  t116 = (v8548 ^ v8526)
  t117 = (v8579 * v8515)
  t118 = (v8586 ^ v8303)
  t119 = concat(0x0, ((v8605 == 1) ? 0x1 : 0x0))
  t120 = concat(extract<63:8>(v8618), (((v8501 == 1) ? 0x1 : 0x0) & ((v8397 == 1) ? 0x1 : 0x0)))
  t121 = zext<?>(v8635)
  t122 = (v8660 ^ v8658)
  t123 = (v8662 * v8658)
  t124 = (v8673 >> 0x3c)
  t125 = (v8682 >> 0x20)
  t126 = (v8684 >> (zext<64>(extract<7:0>(v8675)) & 0x3f))
  t127 = (v8691 ^ v8669)
  t128 = (v8698 * v8658)
  t129 = (v8705 ^ v8303)
  t130 = (v8745 + v8737)
  t131 = (v8757 ^ v8755)
  t132 = (v8759 * v8755)
  t133 = (v8770 >> 0x3c)
  t134 = (v8779 >> 0x20)
  t135 = (v8781 >> (zext<64>(extract<7:0>(v8772)) & 0x3f))
  t136 = (v8788 ^ v8766)
  t137 = (v8804 ^ v8802)
  t138 = (v8806 * v8802)
  t139 = (v8817 >> 0x3c)
  t140 = (v8826 >> 0x20)
  t141 = (v8828 >> (zext<64>(extract<7:0>(v8819)) & 0x3f))
  t142 = (v8795 * v8755)
  t143 = (v8835 ^ v8813)
  t144 = (v8846 * v8802)
  t145 = (v8853 ^ v8842)
  t146 = (v8932 ^ v8930)
  t147 = (v8934 * v8930)
  t148 = (v8945 >> 0x3c)
  t149 = (v8954 >> 0x20)
  t150 = (v8956 >> (zext<64>(extract<7:0>(v8947)) & 0x3f))
  t151 = (v8963 ^ v8941)
  t152 = (v8983 * v8930)
  t153 = (v8990 ^ v8842)
  t154 = concat(0xc7e199, ((v9009 == 1) ? 0x1 : 0x0))
  t155 = (v9019 ^ v9017)
  t156 = (v9021 * v9017)
  t157 = (v9032 >> 0x3c)
  t158 = (v9041 >> 0x20)
  t159 = (v9043 >> (zext<64>(extract<7:0>(v9034)) & 0x3f))
  t160 = (v9050 ^ v9028)
  t161 = (v9057 * v9017)
  t162 = (v9064 ^ v8842)
  t163 = concat(extract<63:8>(v9028), ((v9083 == 1) ? 0x1 : 0x0))
  t164 = (v8555 ^ v9091)
  t165 = (v9093 * v9091)
  t166 = (v9104 >> 0x3c)
  t167 = (v9113 >> 0x20)
  t168 = (v9115 >> (zext<64>(extract<7:0>(v9106)) & 0x3f))
  t169 = (v9122 ^ v9100)
  t170 = (v9129 * v9091)
  t171 = (v9136 ^ v8842)
  t172 = (v9181 + v9173)
  t173 = zext<?>(v9217)
  t174 = concat(0xc7e199, ((v8924 == 1) ? 0x1 : 0x0))
  t175 = concat(extract<63:8>(v9218), (((v9009 == 1) ? 0x1 : 0x0) & ((v8924 == 1) ? 0x1 : 0x0)))
  t176 = concat(extract<63:8>(v9218), ((((v9009 == 1) ? 0x1 : 0x0) & ((v8924 == 1) ? 0x1 : 0x0)) & ((v9083 == 1) ? 0x1 : 0x0)))
  t177 = zext<?>(v9237)
  t178 = (v9290 * v9288)
  t179 = (v9353 - v9355)
  t180 = (v9487 - v9485)
  t181 = (v9522 - v9520)
  t182 = (v9524 + v9532)
  t183 = (v9567 * v9569)
  t184 = (v9593 * v9569)
  t185 = (v9667 * v9665)
  t186 = (v9698 * v9696)
  t187 = zext<?>(v9776)
  t188 = concat(extract<63:8>(v9777), (((v8039 == 1) ? 0x1 : 0x0) & v7842))
  t189 = concat(extract<63:8>(v9777), ((v9083 == 1) ? 0x1 : 0x0))
  t190 = concat(extract<63:8>(v9777), (((v9083 == 1) ? 0x1 : 0x0) & ((v8924 == 1) ? 0x1 : 0x0)))
  t191 = concat(extract<63:8>(v9777), ((((v9083 == 1) ? 0x1 : 0x0) & ((v8924 == 1) ? 0x1 : 0x0)) & ((v9009 == 1) ? 0x1 : 0x0)))
  t192 = zext<?>(v9812)
  t193 = zext<?>(v9887)
  t194 = zext<?>(v9892)
  t195 = concat(extract<63:8>(v9890), (((v8605 == 1) ? 0x1 : 0x0) & ((v8397 == 1) ? 0x1 : 0x0)))
  t196 = concat(extract<63:8>(v9890), ((((v8605 == 1) ? 0x1 : 0x0) & ((v8397 == 1) ? 0x1 : 0x0)) & v8512))
  t197 = zext<?>(v9910)
  t198 = (v10085 * v10083)
  t199 = zext<?>(v10222)
  t200 = zext<?>(v10232)
  t201 = zext<?>(v10235)
  t202 = zext<?>(v10259)
  t203 = zext<?>(v10262)
  t204 = concat(0x3d95412adb5811, ((v9083 == 1) ? 0x1 : 0x0))
  t205 = concat(0x3d95412adb5811, (((v9083 == 1) ? 0x1 : 0x0) & ((v9009 == 1) ? 0x1 : 0x0)))
  t206 = concat(0x3d95412adb5811, ((((v9083 == 1) ? 0x1 : 0x0) & ((v9009 == 1) ? 0x1 : 0x0)) & ((v8924 == 1) ? 0x1 : 0x0)))
  t207 = zext<?>(v10327)
  t208 = (v10348 + v9140)
  t209 = zext<?>(v10368)
  t210 = zext<?>(v10421)
  t211 = (v10466 + v8709)
  t212 = zext<?>(v10532)
  t213 = (v10474 >> 0x20)
  t214 = zext<?>(v10599)
  t215 = (v10356 >> 0x20)
  t216 = zext<?>(v10791)
  t217 = (v10915 - v10913)
  t218 = (v10925 + v10917)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2050)
  t227 = extract<55:48>(v2050)
  t228 = extract<47:40>(v2050)
  t229 = extract<39:32>(v2050)
  t230 = extract<31:24>(v2050)
  t231 = extract<23:16>(v2050)
  t232 = extract<15:8>(v2050)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2048)
  t241 = extract<55:48>(v2048)
  t242 = extract<47:40>(v2048)
  t243 = extract<39:32>(v2048)
  t244 = extract<31:24>(v2048)
  t245 = extract<23:16>(v2048)
  t246 = extract<15:8>(v2048)
  t247 = extract<63:56>(v2049)
  t248 = extract<55:48>(v2049)
  t249 = extract<47:40>(v2049)
  t250 = extract<39:32>(v2049)
  t251 = extract<31:24>(v2049)
  t252 = extract<23:16>(v2049)
  t253 = extract<15:8>(v2049)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2054)
  t262 = extract<55:48>(v2054)
  t263 = extract<47:40>(v2054)
  t264 = extract<39:32>(v2054)
  t265 = extract<31:24>(v2054)
  t266 = extract<23:16>(v2054)
  t267 = extract<15:8>(v2054)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2247)
  t276 = extract<55:48>(v2247)
  t277 = extract<47:40>(v2247)
  t278 = extract<39:32>(v2247)
  t279 = extract<31:24>(v2247)
  t280 = extract<23:16>(v2247)
  t281 = extract<15:8>(v2247)
  t282 = extract<63:56>(v2058)
  t283 = extract<55:48>(v2058)
  t284 = extract<47:40>(v2058)
  t285 = extract<39:32>(v2058)
  t286 = extract<31:24>(v2058)
  t287 = extract<23:16>(v2058)
  t288 = extract<15:8>(v2058)
  t289 = extract<63:56>(v2053)
  t290 = extract<55:48>(v2053)
  t291 = extract<47:40>(v2053)
  t292 = extract<39:32>(v2053)
  t293 = extract<31:24>(v2053)
  t294 = extract<23:16>(v2053)
  t295 = extract<15:8>(v2053)
  t296 = extract<63:56>(v2057)
  t297 = extract<55:48>(v2057)
  t298 = extract<47:40>(v2057)
  t299 = extract<39:32>(v2057)
  t300 = extract<31:24>(v2057)
  t301 = extract<23:16>(v2057)
  t302 = extract<15:8>(v2057)
  t303 = extract<63:56>(v3170)
  t304 = extract<55:48>(v3170)
  t305 = extract<47:40>(v3170)
  t306 = extract<39:32>(v3170)
  t307 = extract<31:24>(v3170)
  t308 = extract<23:16>(v3170)
  t309 = extract<15:8>(v3170)
  t310 = extract<63:56>(v3196)
  t311 = extract<55:48>(v3196)
  t312 = extract<47:40>(v3196)
  t313 = extract<39:32>(v3196)
  t314 = extract<31:24>(v3196)
  t315 = extract<23:16>(v3196)
  t316 = extract<15:8>(v3196)
  t317 = extract<63:56>(v3209)
  t318 = extract<55:48>(v3209)
  t319 = extract<47:40>(v3209)
  t320 = extract<39:32>(v3209)
  t321 = extract<31:24>(v3209)
  t322 = extract<23:16>(v3209)
  t323 = extract<15:8>(v3209)
  t324 = extract<63:56>(v3222)
  t325 = extract<55:48>(v3222)
  t326 = extract<47:40>(v3222)
  t327 = extract<39:32>(v3222)
  t328 = extract<31:24>(v3222)
  t329 = extract<23:16>(v3222)
  t330 = extract<15:8>(v3222)
  t331 = extract<63:56>(v3235)
  t332 = extract<55:48>(v3235)
  t333 = extract<47:40>(v3235)
  t334 = extract<39:32>(v3235)
  t335 = extract<31:24>(v3235)
  t336 = extract<23:16>(v3235)
  t337 = extract<15:8>(v3235)
  t338 = extract<63:56>(v5035)
  t339 = extract<55:48>(v5035)
  t340 = extract<47:40>(v5035)
  t341 = extract<39:32>(v5035)
  t342 = extract<31:24>(v5035)
  t343 = extract<23:16>(v5035)
  t344 = extract<15:8>(v5035)
  t345 = extract<63:56>(v5214)
  t346 = extract<55:48>(v5214)
  t347 = extract<47:40>(v5214)
  t348 = extract<39:32>(v5214)
  t349 = extract<31:24>(v5214)
  t350 = extract<23:16>(v5214)
  t351 = extract<15:8>(v5214)
  t352 = extract<63:56>(v5318)
  t353 = extract<55:48>(v5318)
  t354 = extract<47:40>(v5318)
  t355 = extract<39:32>(v5318)
  t356 = extract<31:24>(v5318)
  t357 = extract<23:16>(v5318)
  t358 = extract<15:8>(v5318)
  t359 = extract<63:56>(v5474)
  t360 = extract<55:48>(v5474)
  t361 = extract<47:40>(v5474)
  t362 = extract<39:32>(v5474)
  t363 = extract<31:24>(v5474)
  t364 = extract<23:16>(v5474)
  t365 = extract<15:8>(v5474)
  t366 = extract<63:56>(v5739)
  t367 = extract<55:48>(v5739)
  t368 = extract<47:40>(v5739)
  t369 = extract<39:32>(v5739)
  t370 = extract<31:24>(v5739)
  t371 = extract<23:16>(v5739)
  t372 = extract<15:8>(v5739)
  t373 = extract<63:56>(v6319)
  t374 = extract<55:48>(v6319)
  t375 = extract<47:40>(v6319)
  t376 = extract<39:32>(v6319)
  t377 = extract<31:24>(v6319)
  t378 = extract<23:16>(v6319)
  t379 = extract<15:8>(v6319)
  t380 = extract<63:56>(v6359)
  t381 = extract<55:48>(v6359)
  t382 = extract<47:40>(v6359)
  t383 = extract<39:32>(v6359)
  t384 = extract<31:24>(v6359)
  t385 = extract<23:16>(v6359)
  t386 = extract<15:8>(v6359)
  t387 = extract<63:56>(v6372)
  t388 = extract<55:48>(v6372)
  t389 = extract<47:40>(v6372)
  t390 = extract<39:32>(v6372)
  t391 = extract<31:24>(v6372)
  t392 = extract<23:16>(v6372)
  t393 = extract<15:8>(v6372)
  t394 = extract<63:56>(v6476)
  t395 = extract<55:48>(v6476)
  t396 = extract<47:40>(v6476)
  t397 = extract<39:32>(v6476)
  t398 = extract<31:24>(v6476)
  t399 = extract<23:16>(v6476)
  t400 = extract<15:8>(v6476)
  t401 = extract<63:56>(v6512)
  t402 = extract<55:48>(v6512)
  t403 = extract<47:40>(v6512)
  t404 = extract<39:32>(v6512)
  t405 = extract<31:24>(v6512)
  t406 = extract<23:16>(v6512)
  t407 = extract<15:8>(v6512)
  t408 = extract<63:56>(v6525)
  t409 = extract<55:48>(v6525)
  t410 = extract<47:40>(v6525)
  t411 = extract<39:32>(v6525)
  t412 = extract<31:24>(v6525)
  t413 = extract<23:16>(v6525)
  t414 = extract<15:8>(v6525)
  t415 = extract<63:56>(v6538)
  t416 = extract<55:48>(v6538)
  t417 = extract<47:40>(v6538)
  t418 = extract<39:32>(v6538)
  t419 = extract<31:24>(v6538)
  t420 = extract<23:16>(v6538)
  t421 = extract<15:8>(v6538)
  t422 = extract<63:56>(v6551)
  t423 = extract<55:48>(v6551)
  t424 = extract<47:40>(v6551)
  t425 = extract<39:32>(v6551)
  t426 = extract<31:24>(v6551)
  t427 = extract<23:16>(v6551)
  t428 = extract<15:8>(v6551)
  t429 = extract<63:56>(v6577)
  t430 = extract<55:48>(v6577)
  t431 = extract<47:40>(v6577)
  t432 = extract<39:32>(v6577)
  t433 = extract<31:24>(v6577)
  t434 = extract<23:16>(v6577)
  t435 = extract<15:8>(v6577)
  t436 = extract<63:56>(v6590)
  t437 = extract<55:48>(v6590)
  t438 = extract<47:40>(v6590)
  t439 = extract<39:32>(v6590)
  t440 = extract<31:24>(v6590)
  t441 = extract<23:16>(v6590)
  t442 = extract<15:8>(v6590)
  t443 = extract<63:56>(v6642)
  t444 = extract<55:48>(v6642)
  t445 = extract<47:40>(v6642)
  t446 = extract<39:32>(v6642)
  t447 = extract<31:24>(v6642)
  t448 = extract<23:16>(v6642)
  t449 = extract<15:8>(v6642)
  t450 = extract<63:56>(v7284)
  t451 = extract<55:48>(v7284)
  t452 = extract<47:40>(v7284)
  t453 = extract<39:32>(v7284)
  t454 = extract<31:24>(v7284)
  t455 = extract<23:16>(v7284)
  t456 = extract<15:8>(v7284)
  t457 = (v7791 - v7798)
  t458 = extract<31:0>(v3170)
  t459 = extract<63:56>(v7820)
  t460 = extract<55:48>(v7820)
  t461 = extract<47:40>(v7820)
  t462 = extract<39:32>(v7820)
  t463 = extract<31:0>(v7833)
  t464 = ((v7813 == 1) ? 0x1 : 0x0)
  t465 = extract<63:56>(v7891)
  t466 = extract<55:48>(v7891)
  t467 = extract<47:40>(v7891)
  t468 = extract<39:32>(v7891)
  t469 = extract<31:24>(v7891)
  t470 = extract<23:16>(v7891)
  t471 = extract<15:8>(v7891)
  t472 = extract<63:56>(v7320)
  t473 = extract<55:48>(v7320)
  t474 = extract<47:40>(v7320)
  t475 = extract<39:32>(v7320)
  t476 = extract<31:24>(v7320)
  t477 = extract<23:16>(v7320)
  t478 = extract<15:8>(v7320)
  t479 = (v7937 - v7944)
  t480 = extract<31:0>(v7961)
  t481 = (v8024 - v8031)
  t482 = extract<31:0>(v8043)
  t483 = (v7963 & extract<31:0>(v8043))
  t484 = extract<63:56>(v8133)
  t485 = extract<55:48>(v8133)
  t486 = extract<47:40>(v8133)
  t487 = extract<39:32>(v8133)
  t488 = extract<31:24>(v8133)
  t489 = extract<23:16>(v8133)
  t490 = extract<15:8>(v8133)
  t491 = (v8375 - v8382)
  t492 = extract<31:0>(v8399)
  t493 = (v8479 - v8486)
  t494 = extract<31:0>(v8503)
  t495 = extract<63:56>(v8555)
  t496 = extract<55:48>(v8555)
  t497 = extract<47:40>(v8555)
  t498 = extract<39:32>(v8555)
  t499 = extract<31:24>(v8555)
  t500 = extract<23:16>(v8555)
  t501 = extract<15:8>(v8555)
  t502 = (v8590 - v8597)
  t503 = extract<31:0>(v8609)
  t504 = (((v8501 == 1) ? 0x1 : 0x0) & ((v8397 == 1) ? 0x1 : 0x0))
  t505 = zext<?>(v8634)
  t506 = extract<63:56>(v8709)
  t507 = extract<55:48>(v8709)
  t508 = extract<47:40>(v8709)
  t509 = extract<39:32>(v8709)
  t510 = extract<31:24>(v8709)
  t511 = extract<23:16>(v8709)
  t512 = extract<15:8>(v8709)
  t513 = (v8909 - v8916)
  t514 = ((v8924 == 1) ? 0x1 : 0x0)
  t515 = (v8994 - v9001)
  t516 = (v9068 - v9075)
  t517 = ((v9083 == 1) ? 0x1 : 0x0)
  t518 = extract<31:0>(v9011)
  t519 = ((((v9009 == 1) ? 0x1 : 0x0) & ((v8924 == 1) ? 0x1 : 0x0)) & ((v9083 == 1) ? 0x1 : 0x0))
  t520 = zext<?>(v9236)
  t521 = extract<63:56>(v9300)
  t522 = extract<55:48>(v9300)
  t523 = extract<47:40>(v9300)
  t524 = extract<39:32>(v9300)
  t525 = extract<31:24>(v9300)
  t526 = extract<23:16>(v9300)
  t527 = extract<15:8>(v9300)
  t528 = extract<63:56>(v9369)
  t529 = extract<55:48>(v9369)
  t530 = extract<47:40>(v9369)
  t531 = extract<39:32>(v9369)
  t532 = extract<31:24>(v9369)
  t533 = extract<23:16>(v9369)
  t534 = extract<15:8>(v9369)
  t535 = extract<63:56>(v9501)
  t536 = extract<55:48>(v9501)
  t537 = extract<47:40>(v9501)
  t538 = extract<39:32>(v9501)
  t539 = extract<31:24>(v9501)
  t540 = extract<23:16>(v9501)
  t541 = extract<15:8>(v9501)
  t542 = extract<63:56>(v9546)
  t543 = extract<55:48>(v9546)
  t544 = extract<47:40>(v9546)
  t545 = extract<39:32>(v9546)
  t546 = extract<31:24>(v9546)
  t547 = extract<23:16>(v9546)
  t548 = extract<15:8>(v9546)
  t549 = extract<63:56>(v9615)
  t550 = extract<55:48>(v9615)
  t551 = extract<47:40>(v9615)
  t552 = extract<39:32>(v9615)
  t553 = extract<31:24>(v9615)
  t554 = extract<23:16>(v9615)
  t555 = extract<15:8>(v9615)
  t556 = extract<63:56>(v9677)
  t557 = extract<55:48>(v9677)
  t558 = extract<47:40>(v9677)
  t559 = extract<39:32>(v9677)
  t560 = extract<31:24>(v9677)
  t561 = extract<23:16>(v9677)
  t562 = extract<15:8>(v9677)
  t563 = extract<63:56>(v9708)
  t564 = extract<55:48>(v9708)
  t565 = extract<47:40>(v9708)
  t566 = extract<39:32>(v9708)
  t567 = extract<31:24>(v9708)
  t568 = extract<23:16>(v9708)
  t569 = extract<15:8>(v9708)
  t570 = ((((v9083 == 1) ? 0x1 : 0x0) & ((v8924 == 1) ? 0x1 : 0x0)) & ((v9009 == 1) ? 0x1 : 0x0))
  t571 = zext<?>(v9811)
  t572 = ((((v8605 == 1) ? 0x1 : 0x0) & ((v8397 == 1) ? 0x1 : 0x0)) & v8512)
  t573 = zext<?>(v9909)
  t574 = extract<63:56>(v10095)
  t575 = extract<55:48>(v10095)
  t576 = extract<47:40>(v10095)
  t577 = extract<39:32>(v10095)
  t578 = extract<31:24>(v10095)
  t579 = extract<23:16>(v10095)
  t580 = extract<15:8>(v10095)
  t581 = (v10232 & extract<31:0>(v7833))
  t582 = (v10259 & extract<31:0>(v8609))
  t583 = ((((v9083 == 1) ? 0x1 : 0x0) & ((v9009 == 1) ? 0x1 : 0x0)) & ((v8924 == 1) ? 0x1 : 0x0))
  t584 = zext<?>(v10326)
  t585 = (extract<31:0>(v10366) + 0x4db9083b)
  t586 = extract<31:0>((v10356 + v10390))
  t587 = extract<31:0>((v10474 + v10518))
  t588 = (extract<31:0>(v10592) + 0x7223dd9e)
  t589 = (extract<31:0>(v10784) + 0x31780246)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1808729f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181518e2c: mov rbp, rsp
    rbp = v2770;

    // 0x181518e36: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x181518e3e: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x181518e6b: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x181518e93: mov rax, rsi
    rax = v2862;

    // 0x181518eb1: mov rdi, r9
    rdi = v2792;

    // 0x181518eb4: mov r13, r9
    r13 = v2792;

    // 0x181518ece: add rcx, rdx
    rcx = v2929;

    // 0x181518f32: sub rdi, rdx
    rdi = v3039;

    // 0x181518f35: add rdx, r9
    rdx = v2951;

    // 0x181518f3f: add r10, r11
    r10 = v3067;

    // 0x181518f42: imul rdi, r8
    rdi = v3047;

    // 0x181518f64: mov rdi, r14
    rdi = v2827;

    // 0x181518f6b: add rdx, rsi
    rdx = v3124;

    // 0x181518f6e: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x181518f76: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x181518f82: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x181518f8b: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x181518f94: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x181518fa3: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181518fb2: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x181518ff8: mov rcx, r14
    rcx = v3280;

    // 0x181518ffb: sub rcx, r13
    rcx = v3282;

    // 0x181518ffe: mov r15, rbx
    r15 = v2853;

    // 0x181519005: sub rax, r13
    rax = v2894;

    // 0x181519008: sub rax, rcx
    rax = v3298;

    // 0x18151900b: sub r14, rsi
    r14 = v3280;

    // 0x18151900e: sub rsi, r13
    rsi = v3274;

    // 0x181519020: add r14, rsi
    r14 = v3322;

    // 0x181519023: sub r14, rcx
    r14 = v3356;

    // 0x181519026: add rcx, r13
    rcx = v3278;

    // 0x181519029: imul rax, r8
    rax = v3306;

    // 0x18151902d: add rcx, rax
    rcx = v3380;

    // 0x181519041: mov rsi, r13
    rsi = v3278;

    // 0x181519044: xor rsi, rax
    rsi = v3411;

    // 0x18151904b: mov rcx, rsi
    rcx = v3422;

    // 0x181519052: mov rdx, rsi
    rdx = v3422;

    // 0x181519069: mov r10, r13
    r10 = v3278;

    // 0x18151906c: xor r10, r9
    r10 = v3458;

    // 0x181519073: mov rcx, r10
    rcx = v3469;

    // 0x18151907a: mov rsi, r10
    rsi = v3469;

    // 0x181519081: shr rsi, cl
    rsi = v3484;

    // 0x18151909c: mov r10, r13
    r10 = v3278;

    // 0x18151909f: xor r10, r9
    r10 = v3520;

    // 0x1815190a6: mov rcx, r10
    rcx = v3531;

    // 0x1815190ad: mov r11, r10
    r11 = v3531;

    // 0x1815190e5: mov r10, r13
    r10 = v3278;

    // 0x1815190e8: xor r10, rsi
    r10 = v3597;

    // 0x1815190ef: mov rcx, r10
    rcx = v3608;

    // 0x1815190f6: mov r11, r10
    r11 = v3608;

    // 0x181519132: mov r10, r13
    r10 = v3278;

    // 0x181519135: xor r10, r9
    r10 = v3695;

    // 0x18151913c: mov rcx, r10
    rcx = v3706;

    // 0x181519143: mov r11, r10
    r11 = v3706;

    // 0x181519180: sub r8, rax
    r8 = v3789;

    // 0x18151918d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2829;

    // 0x181519191: mov r10, rbx
    r10 = v3801;

    // 0x181519194: xor r10, r9
    r10 = v3799;

    // 0x18151919b: mov rcx, r10
    rcx = v3812;

    // 0x1815191a2: mov rdx, r10
    rdx = v3812;

    // 0x1815191b0: add r8, rax
    r8 = v3785;

    // 0x1815191c4: mov r9, rbx
    r9 = v3801;

    // 0x1815191c7: xor r9, rax
    r9 = v3864;

    // 0x1815191ce: mov rcx, r9
    rcx = v3875;

    // 0x1815191d5: mov r10, r9
    r10 = v3875;

    // 0x1815191e6: mov r14, qword ptr [rbp - 0x40]
    r14 = v2794;

    // 0x1815191ed: mov r15, qword ptr [rbp - 0x60]
    r15 = v3002;

    // 0x181519209: sub r12, r8
    r12 = v3950;

    // 0x18151920c: imul r12, rax
    r12 = v3952;

    // 0x181519225: mov rsi, rcx
    rsi = v3988;

    // 0x181519239: mov r9, rbx
    r9 = v3801;

    // 0x18151923c: xor r9, rax
    r9 = v4003;

    // 0x181519243: mov rcx, r9
    rcx = v4014;

    // 0x18151924a: mov r10, r9
    r10 = v4014;

    // 0x18151927f: mov r9, rbx
    r9 = v3801;

    // 0x181519282: xor r9, rax
    r9 = v4089;

    // 0x181519289: mov rcx, r9
    rcx = v4100;

    // 0x181519290: mov r10, r9
    r10 = v4100;

    // 0x1815192ce: mov r10, rbx
    r10 = v3801;

    // 0x1815192d1: xor r10, r9
    r10 = v4191;

    // 0x1815192d8: mov rcx, r10
    rcx = v4202;

    // 0x1815192df: mov r11, r10
    r11 = v4202;

    // 0x1815192e6: shr r11, cl
    r11 = v4217;

    // 0x1815192f3: sub r11, r8
    r11 = v4242;

    // 0x181519316: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2827;

    // 0x18151931d: lea rcx, [r12 + r10]
    rcx = v3960;

    // 0x181519328: lea r15, [r8 + rcx]
    r15 = v4310;

    // 0x181519347: add r15, r11
    r15 = v4323;

    // 0x181519354: mov rax, r13
    rax = v3278;

    // 0x181519357: xor rax, rdi
    rax = v4360;

    // 0x18151935e: mov rcx, rax
    rcx = v4371;

    // 0x181519365: mov rdx, rax
    rdx = v4371;

    // 0x18151938d: mov rdi, r13
    rdi = v3278;

    // 0x181519390: xor rdi, rax
    rdi = v4421;

    // 0x181519397: mov rcx, rdi
    rcx = v4432;

    // 0x18151939e: mov r15, rdi
    r15 = v4432;

    // 0x1815193bc: mov rbx, r13
    rbx = v3278;

    // 0x1815193bf: xor rbx, rax
    rbx = v4479;

    // 0x1815193c6: mov rcx, rbx
    rcx = v4490;

    // 0x1815193cd: mov rdi, rbx
    rdi = v4490;

    // 0x1815193fd: mov r14, qword ptr [rbp - 0x30]
    r14 = v2853;

    // 0x181519422: mov r15, r13
    r15 = v3278;

    // 0x181519425: xor r15, rdi
    r15 = v4592;

    // 0x18151942c: mov rcx, r15
    rcx = v4603;

    // 0x181519433: mov rbx, r15
    rbx = v4603;

    // 0x181519447: mov r15, rsi
    r15 = v4301;

    // 0x18151945a: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3384;

    // 0x18151945e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3664;

    // 0x181519477: mov rsi, rcx
    rsi = v4692;

    // 0x18151948b: mov rdi, r13
    rdi = v3278;

    // 0x18151948e: xor rdi, rax
    rdi = v4712;

    // 0x181519495: mov rcx, rdi
    rcx = v4723;

    // 0x18151949c: mov rbx, rdi
    rbx = v4723;

    // 0x1815194b0: sub rbx, r8
    rbx = v4763;

    // 0x1815194b6: sub rbx, r10
    rbx = v4778;

    // 0x1815194b9: sub rbx, r11
    rbx = v4786;

    // 0x1815194bc: sub rbx, r9
    rbx = v4794;

    // 0x1815194cc: add r8, qword ptr [rbp - 0x80]
    r8 = v3157;

    // 0x1815194d7: add r8, r11
    r8 = v4828;

    // 0x1815194da: add r8, r9
    r8 = v4836;

    // 0x1815194ee: add rcx, rax
    rcx = v4854;

    // 0x1815194ff: mov r10, qword ptr [rbp - 0x40]
    r10 = v2794;

    // 0x18151950a: mov rax, qword ptr [rbp - 0xb0]
    rax = v3170;

    // 0x181519511: sub rax, rdx
    rax = t1;

    // 0x18151951e: add rcx, rax
    rcx = t2;

    // 0x18151952e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3235;

    // 0x181519535: sub r11, rdx
    r11 = t3;

    // 0x181519538: add r11, rax
    r11 = t4;

    // 0x181519545: mov r8, qword ptr [rbp - 0x20]
    r8 = v3196;

    // 0x181519549: imul rax, r8
    rax = t5;

    // 0x181519554: sub r8, r13
    r8 = v4953;

    // 0x181519557: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3767;

    // 0x18151955b: mov rsi, rdi
    rsi = v4978;

    // 0x181519562: sub rax, r13
    rax = v4955;

    // 0x181519565: sub rax, rsi
    rax = v4986;

    // 0x181519568: mov rbx, r14
    rbx = v4557;

    // 0x18151956f: add rax, rsi
    rax = v4982;

    // 0x181519572: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4277;

    // 0x181519576: or rsi, qword ptr [rbp - 0x68]
    rsi = v3921;

    // 0x18151957a: sub r8, rax
    r8 = v4970;

    // 0x18151957d: mov r9, r8
    r9 = v5025;

    // 0x181519580: imul r9, rsi
    r9 = v5033;

    // 0x181519592: mov rbx, r15
    rbx = v4650;

    // 0x181519595: mov r13, r10
    r13 = v4887;

    // 0x18151959b: or rbx, r9
    rbx = v5054;

    // 0x1815195a2: mov r12, qword ptr [rbp - 0xa0]
    r12 = v4566;

    // 0x1815195a9: or r9, r12
    r9 = v5054;

    // 0x1815195ac: mov r14, qword ptr [rbp - 0xa8]
    r14 = v4335;

    // 0x1815195b3: or r9, r14
    r9 = v5092;

    // 0x1815195b9: or rsi, qword ptr [rbp - 0x30]
    rsi = v5018;

    // 0x1815195bd: or rsi, rdi
    rsi = v5115;

    // 0x1815195c0: mov rdi, rsi
    rdi = v5122;

    // 0x1815195c3: imul rdi, rcx
    rdi = v4916;

    // 0x1815195c7: sub r11, rdi
    r11 = t6;

    // 0x1815195d4: add rbx, r11
    rbx = t7;

    // 0x1815195d7: sub rcx, rdi
    rcx = t8;

    // 0x1815195da: add rdi, rdx
    rdi = t9;

    // 0x1815195e1: sub rcx, rbx
    rcx = v5153;

    // 0x1815195e4: add rdi, rbx
    rdi = v5161;

    // 0x1815195f1: add rbx, rdi
    rbx = t10;

    // 0x1815195f4: mov r10, qword ptr [rbp - 0x98]
    r10 = v4692;

    // 0x1815195fb: mov rdx, r10
    rdx = v5199;

    // 0x1815195fe: or rdx, r12
    rdx = v5090;

    // 0x181519605: add rbx, rcx
    rbx = v5191;

    // 0x181519608: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2673;

    // 0x18151960f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4866;

    // 0x18151961a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3322;

    // 0x181519621: sub rcx, rax
    rcx = v5248;

    // 0x181519624: mov r15, qword ptr [rbp - 0x90]
    r15 = v3278;

    // 0x18151962b: add rax, r15
    rax = v5258;

    // 0x18151962e: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5035;

    // 0x181519632: add rax, rdi
    rax = v5268;

    // 0x181519635: sub rcx, rdi
    rcx = t11;

    // 0x181519638: sub r8, rdi
    r8 = t12;

    // 0x18151963f: add rax, rcx
    rax = v5270;

    // 0x181519642: sub r8, rcx
    r8 = v5286;

    // 0x181519649: add r8, rax
    r8 = v5298;

    // 0x181519665: mov r8, r13
    r8 = v5063;

    // 0x181519671: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v3209;

    // 0x181519678: sub rbx, rdi
    rbx = t13;

    // 0x181519685: add rbx, rax
    rbx = t14;

    // 0x181519688: imul rsi, rbx
    rsi = v5388;

    // 0x18151968f: sub r15, rsi
    r15 = t15;

    // 0x181519692: add r15, rax
    r15 = t16;

    // 0x181519695: sub rbx, rsi
    rbx = t17;

    // 0x181519698: add rsi, rdi
    rsi = t18;

    // 0x18151969f: sub rbx, r15
    rbx = v5424;

    // 0x1815196a2: add rsi, r15
    rsi = v5432;

    // 0x1815196af: add rax, rsi
    rax = t19;

    // 0x1815196b6: add rax, rbx
    rax = v5462;

    // 0x1815196c0: or r9, r10
    r9 = v5108;

    // 0x1815196cd: imul rax, r9
    rax = v5500;

    // 0x1815196de: imul rsi, qword ptr [rbp - 0x78]
    rsi = v2792;

    // 0x1815196f1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3222;

    // 0x1815196f8: mov rsi, r9
    rsi = v5548;

    // 0x1815196fb: and rsi, 0xffffffffffffff00
    rsi = t20;

    // 0x181519705: or rax, rsi
    rax = t21;

    // 0x181519712: imul rdi, rax
    rdi = t22;

    // 0x181519716: sub rdi, r9
    rdi = t23;

    // 0x181519719: mov r15, qword ptr [rbp - 0x30]
    r15 = v2853;

    // 0x18151972b: imul rax, r9
    rax = t24;

    // 0x18151972f: sub rax, rdi
    rax = v5590;

    // 0x181519732: mov r13, qword ptr [rbp - 0x68]
    r13 = v3921;

    // 0x181519736: imul rax, r13
    rax = v5594;

    // 0x18151973a: add rax, rdi
    rax = v5604;

    // 0x181519749: or rdi, rsi
    rdi = t25;

    // 0x181519756: imul rsi, rdi
    rsi = t26;

    // 0x18151975a: lea rdi, [rax + r9]
    rdi = t27;

    // 0x18151975e: neg rax
    rax = t28;

    // 0x181519761: mov r8, rax
    r8 = v5650;

    // 0x181519764: sub r8, r9
    r8 = t29;

    // 0x181519767: add r8, rsi
    r8 = t30;

    // 0x18151976a: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4277;

    // 0x18151976e: mov rsi, rbx
    rsi = v5676;

    // 0x181519771: or rsi, r14
    rsi = v5099;

    // 0x181519778: add rdi, rsi
    rdi = v5648;

    // 0x18151977b: sub r8, rsi
    r8 = v5668;

    // 0x18151977e: sub rax, rsi
    rax = v5650;

    // 0x181519785: add rdi, r8
    rdi = v5691;

    // 0x181519788: sub rax, r8
    rax = v5707;

    // 0x18151978f: add rax, rdi
    rax = v5719;

    // 0x18151979c: or rcx, rdx
    rcx = v5758;

    // 0x18151979f: mov rax, qword ptr [rbp - 0x58]
    rax = v2829;

    // 0x1815197a3: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4673;

    // 0x1815197a7: sub rax, rdx
    rax = v5772;

    // 0x1815197ae: add rcx, rdx
    rcx = v5774;

    // 0x1815197b1: mov rax, r12
    rax = v5090;

    // 0x1815197b4: or rax, r13
    rax = v5602;

    // 0x1815197c1: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3988;

    // 0x1815197cd: or rdx, rax
    rdx = v5805;

    // 0x1815197d0: or rdx, r10
    rdx = v5837;

    // 0x1815197dd: imul rsi, rdx
    rsi = v5851;

    // 0x1815197e1: mov rax, rdx
    rax = v5844;

    // 0x1815197ee: mul rdx
    rax = v5859;

    // 0x1815197f1: add rdx, rsi
    rdx = v5853;

    // 0x181519815: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3261;

    // 0x181519820: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3248;

    // 0x18151982e: add rdx, rcx
    rdx = v5913;

    // 0x181519831: add rdx, rsi
    rdx = v5907;

    // 0x18151984c: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3157;

    // 0x181519853: imul rax, r13
    rax = v5964;

    // 0x181519878: add rdx, rcx
    rdx = v5996;

    // 0x18151989a: add rcx, rax
    rcx = v6033;

    // 0x1815198bf: add rax, rcx
    rax = v6056;

    // 0x1815198da: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3767;

    // 0x1815198ec: add rax, r9
    rax = v6105;

    // 0x1815198f3: sub r9, rax
    r9 = v6101;

    // 0x181519900: add rcx, r9
    rcx = v6127;

    // 0x181519903: imul rcx, r13
    rcx = v6129;

    // 0x181519929: sub r9, rsi
    r9 = v6141;

    // 0x181519933: sub r9, rdi
    r9 = v6169;

    // 0x181519947: sub r9, r8
    r9 = v6189;

    // 0x18151994a: mov rbx, r9
    rbx = v6211;

    // 0x18151995e: add rdx, qword ptr [rbp - 0x70]
    rdx = v3183;

    // 0x181519962: add rdx, rax
    rdx = v6235;

    // 0x181519968: add rdx, rsi
    rdx = v6251;

    // 0x18151996b: add rdx, rdi
    rdx = v6259;

    // 0x18151996e: add rdx, r8
    rdx = v6267;

    // 0x181519971: add rdx, r9
    rdx = v6275;

    // 0x181519985: mov r12, r11
    r12 = v5222;

    // 0x18151998f: pop rbp
    rbp = v2057;

    // 0x1816abd0a: mov rbp, rsp
    rbp = v6324;

    // 0x1816abd14: mov rax, qword ptr [r12]
    rax = v5224;

    // 0x1816abd1f: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x1816abd2b: mov rax, qword ptr [r12 + 0x38]
    rax = v5214;

    // 0x1816abd37: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1816abd43: mov rax, qword ptr [r12 + 0xc0]
    rax = v5516;

    // 0x1816abd4b: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6070;

    // 0x1816abd8e: mov rdx, rsi
    rdx = v6452;

    // 0x1816abd91: mov r9, rsi
    r9 = v6452;

    // 0x1816abda4: mov rdx, qword ptr [r12 + 0x78]
    rdx = v5318;

    // 0x1816abdb8: add rsi, rcx
    rsi = v6444;

    // 0x1816abdbb: mov rcx, qword ptr [r12 + 0x80]
    rcx = v5474;

    // 0x1816abdca: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1816abdd9: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816abde8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v5739;

    // 0x1816abe06: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x1816abe15: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x1816abe42: mov rcx, qword ptr [r12 + 0x170]
    rcx = v5788;

    // 0x1816abe51: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1816abe60: mov rcx, qword ptr [r12 + 0x188]
    rcx = v5930;

    // 0x1816abe6f: mov rcx, qword ptr [r12 + 0x180]
    rcx = v5917;

    // 0x1816abe7e: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v6035;

    // 0x1816abe8d: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6008;

    // 0x1816abeaa: mov rcx, r9
    rcx = v6456;

    // 0x1816abead: sub rcx, rbx
    rcx = v6711;

    // 0x1816abedf: imul rdx, r10
    rdx = t31;

    // 0x1816abee3: sub rdx, r9
    rdx = t32;

    // 0x1816abef4: imul r11, r8
    r11 = t33;

    // 0x1816abef8: add r11, rdx
    r11 = t34;

    // 0x1816abfa0: mov rdi, r13
    rdi = v6963;

    // 0x1816abfa3: xor rdi, rsi
    rdi = v6982;

    // 0x1816abfaa: mov rcx, rdi
    rcx = v6993;

    // 0x1816abfb1: mov r8, rdi
    r8 = v6993;

    // 0x1816abfd9: mov rsi, r13
    rsi = v6963;

    // 0x1816abfdc: xor rsi, rdx
    rsi = v7043;

    // 0x1816abfe3: mov rcx, rsi
    rcx = v7054;

    // 0x1816abfea: mov r15, rsi
    r15 = v7054;

    // 0x1816ac001: mov r10, r13
    r10 = v6963;

    // 0x1816ac004: xor r10, rdi
    r10 = v7090;

    // 0x1816ac00b: mov rcx, r10
    rcx = v7101;

    // 0x1816ac012: mov rsi, r10
    rsi = v7101;

    // 0x1816ac019: shr rsi, cl
    rsi = v7116;

    // 0x1816ac034: mov rdi, r13
    rdi = v6963;

    // 0x1816ac03e: xor rdi, rdx
    rdi = v7152;

    // 0x1816ac045: mov rcx, rdi
    rcx = v7174;

    // 0x1816ac04c: mov r10, rdi
    r10 = v7174;

    // 0x1816ac07a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6753;

    // 0x1816ac086: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6830;

    // 0x1816ac09f: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6642;

    // 0x1816ac0a6: imul rsi, r11
    rsi = t35;

    // 0x1816ac0ae: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6868;

    // 0x1816ac0c8: imul rbx, qword ptr [rbp - 0xe8]
    rbx = t36;

    // 0x1816ac0d0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6906;

    // 0x1816ac0ff: mov rsi, r14
    rsi = v6400;

    // 0x1816ac124: mov rax, qword ptr [rbp - 0x30]
    rax = v6944;

    // 0x1816ac148: mov r9, rsi
    r9 = v7367;

    // 0x1816ac15c: mov rax, r8
    rax = v7039;

    // 0x1816ac189: xor r13, rdx
    r13 = v7550;

    // 0x1816ac190: mov rcx, r13
    rcx = v7559;

    // 0x1816ac19e: mov r12, r13
    r12 = v7559;

    // 0x1816ac1db: mov r12, r11
    r12 = v7282;

    // 0x1816ac1de: xor r12, r8
    r12 = t37;

    // 0x1816ac1e1: imul r12, r8
    r12 = t38;

    // 0x1816ac1e5: mov rcx, r12
    rcx = v7660;

    // 0x1816ac1e8: shr rcx, 0x3c
    rcx = t39;

    // 0x1816ac1ec: mov r15, r12
    r15 = v7660;

    // 0x1816ac1ef: shr r15, 0x20
    r15 = t40;

    // 0x1816ac1f3: shr r15, cl
    r15 = t41;

    // 0x1816ac200: mov rax, r11
    rax = v7282;

    // 0x1816ac203: xor rax, rsi
    rax = t42;

    // 0x1816ac206: imul rax, rsi
    rax = t43;

    // 0x1816ac20a: mov rcx, rax
    rcx = v7700;

    // 0x1816ac20d: shr rcx, 0x3c
    rcx = t44;

    // 0x1816ac211: mov rdx, rax
    rdx = v7700;

    // 0x1816ac214: shr rdx, 0x20
    rdx = t45;

    // 0x1816ac218: shr rdx, cl
    rdx = t46;

    // 0x1816ac21b: xor r15, r12
    r15 = t47;

    // 0x1816ac21e: imul r15, r8
    r15 = t48;

    // 0x1816ac222: xor rdx, rax
    rdx = t49;

    // 0x1816ac225: imul rdx, rsi
    rdx = t50;

    // 0x1816ac230: mov r8, qword ptr [rbp - 0x58]
    r8 = v6442;

    // 0x1816ac248: sub rax, r10
    rax = v7777;

    // 0x1816ac24f: xor r15, rdx
    r15 = t51;

    // 0x1816ac268: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7241;

    // 0x1816ac26c: mov ecx, dword ptr [rcx + r9]
    rcx = t52;

    // 0x1816ac277: sete sil
    rsi = t53;

    // 0x1816ac27b: mov r15d, esi
    r15 = t54;

    // 0x1816ac28b: mov r13, r11
    r13 = v7282;

    // 0x1816ac28e: mov rdi, r11
    rdi = v7282;

    // 0x1816ac291: xor rdi, rsi
    rdi = t55;

    // 0x1816ac294: imul rdi, rsi
    rdi = t56;

    // 0x1816ac298: mov rcx, rdi
    rcx = v7858;

    // 0x1816ac29b: shr rcx, 0x3c
    rcx = t57;

    // 0x1816ac29f: mov r11, rdi
    r11 = v7858;

    // 0x1816ac2a2: shr r11, 0x20
    r11 = t58;

    // 0x1816ac2a6: shr r11, cl
    r11 = t59;

    // 0x1816ac2a9: mov rcx, r9
    rcx = v7815;

    // 0x1816ac2ac: mov r9, qword ptr [rbp - 0x10]
    r9 = v7258;

    // 0x1816ac2b0: mov r12, qword ptr [rbp - 0x50]
    r12 = v7284;

    // 0x1816ac2b8: mov r9, qword ptr [rbp - 0x20]
    r9 = v7301;

    // 0x1816ac2c0: xor r11, rdi
    r11 = t60;

    // 0x1816ac2c3: imul r11, rsi
    r11 = t61;

    // 0x1816ac2c7: mov edi, r15d
    rdi = t54;

    // 0x1816ac2cd: xor r11, rdx
    r11 = t62;

    // 0x1816ac2df: sete sil
    rsi = t63;

    // 0x1816ac2e3: mov ebx, esi
    rbx = t64;

    // 0x1816ac2f2: mov r9, r13
    r9 = v7847;

    // 0x1816ac2f5: xor r9, rsi
    r9 = t65;

    // 0x1816ac2f8: imul r9, rsi
    r9 = t66;

    // 0x1816ac2fc: mov rcx, r9
    rcx = v7984;

    // 0x1816ac2ff: shr rcx, 0x3c
    rcx = t67;

    // 0x1816ac303: mov r11, r9
    r11 = v7984;

    // 0x1816ac306: shr r11, 0x20
    r11 = t68;

    // 0x1816ac30a: shr r11, cl
    r11 = t69;

    // 0x1816ac30d: xor r11, r9
    r11 = t70;

    // 0x1816ac310: imul r11, rsi
    r11 = t71;

    // 0x1816ac314: xor r11, rdx
    r11 = t72;

    // 0x1816ac329: sete sil
    rsi = t73;

    // 0x1816ac330: mov ecx, ebx
    rcx = t64;

    // 0x1816ac332: and ecx, esi
    rcx = t74;

    // 0x1816ac334: mov r11, rcx
    r11 = v8055;

    // 0x1816ac341: mov r9, r13
    r9 = v7847;

    // 0x1816ac344: xor r9, rsi
    r9 = t75;

    // 0x1816ac347: imul r9, rsi
    r9 = t76;

    // 0x1816ac34b: mov rcx, r9
    rcx = v8075;

    // 0x1816ac34e: shr rcx, 0x3c
    rcx = t77;

    // 0x1816ac352: mov r8, r9
    r8 = v8075;

    // 0x1816ac355: shr r8, 0x20
    r8 = t78;

    // 0x1816ac359: shr r8, cl
    r8 = t79;

    // 0x1816ac366: xor r8, r9
    r8 = t80;

    // 0x1816ac369: imul r8, rsi
    r8 = t81;

    // 0x1816ac36d: xor r8, rdx
    r8 = t82;

    // 0x1816ac377: add rax, r10
    rax = v7751;

    // 0x1816ac37a: mov rcx, r8
    rcx = v8133;

    // 0x1816ac37d: sub rcx, rax
    rcx = v8159;

    // 0x1816ac38a: add r8, rcx
    r8 = t83;

    // 0x1816ac39d: mov r10, qword ptr [rbp - 0x38]
    r10 = v7367;

    // 0x1816ac3a9: add r8, rax
    r8 = v8151;

    // 0x1816ac3b6: mov r12, qword ptr [rbp - 0xb8]
    r12 = v6476;

    // 0x1816ac3bd: mov rdx, r12
    rdx = v8216;

    // 0x1816ac3c0: xor rdx, rax
    rdx = t84;

    // 0x1816ac3c3: imul rdx, rax
    rdx = t85;

    // 0x1816ac3c7: mov rcx, rdx
    rcx = v8227;

    // 0x1816ac3ca: shr rcx, 0x3c
    rcx = t86;

    // 0x1816ac3ce: mov rdi, rdx
    rdi = v8227;

    // 0x1816ac3d1: shr rdi, 0x20
    rdi = t87;

    // 0x1816ac3d5: shr rdi, cl
    rdi = t88;

    // 0x1816ac3e2: mov r9, r12
    r9 = v8216;

    // 0x1816ac3e5: xor r9, rsi
    r9 = t89;

    // 0x1816ac3e8: imul r9, rsi
    r9 = t90;

    // 0x1816ac3ec: mov rcx, r9
    rcx = v8267;

    // 0x1816ac3ef: shr rcx, 0x3c
    rcx = t91;

    // 0x1816ac3f3: mov r11, r9
    r11 = v8267;

    // 0x1816ac3f6: shr r11, 0x20
    r11 = t92;

    // 0x1816ac3fa: shr r11, cl
    r11 = t93;

    // 0x1816ac3fd: xor rdi, rdx
    rdi = t94;

    // 0x1816ac400: imul rdi, rax
    rdi = t95;

    // 0x1816ac404: xor r11, r9
    r11 = t96;

    // 0x1816ac407: imul r11, rsi
    r11 = t97;

    // 0x1816ac415: sub r9, r8
    r9 = v8318;

    // 0x1816ac430: xor r11, rdi
    r11 = t98;

    // 0x1816ac442: sete cl
    rcx = t99;

    // 0x1816ac445: mov r11d, ecx
    r11 = t100;

    // 0x1816ac455: mov rdx, r12
    rdx = v8216;

    // 0x1816ac458: xor rdx, rax
    rdx = t101;

    // 0x1816ac45b: imul rdx, rax
    rdx = t102;

    // 0x1816ac45f: mov rcx, rdx
    rcx = v8422;

    // 0x1816ac462: shr rcx, 0x3c
    rcx = t103;

    // 0x1816ac466: mov rsi, rdx
    rsi = v8422;

    // 0x1816ac469: shr rsi, 0x20
    rsi = t104;

    // 0x1816ac46d: shr rsi, cl
    rsi = t105;

    // 0x1816ac470: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7326;

    // 0x1816ac474: mov r10, qword ptr [rbp - 0x80]
    r10 = v7350;

    // 0x1816ac483: xor rsi, rdx
    rsi = t106;

    // 0x1816ac486: imul rsi, rax
    rsi = t107;

    // 0x1816ac48a: xor rsi, rdi
    rsi = t108;

    // 0x1816ac49c: sete cl
    rcx = t109;

    // 0x1816ac49f: mov r15d, ecx
    r15 = t110;

    // 0x1816ac4af: mov rdx, r12
    rdx = v8216;

    // 0x1816ac4b2: xor rdx, rax
    rdx = t111;

    // 0x1816ac4b5: imul rdx, rax
    rdx = t112;

    // 0x1816ac4b9: mov rcx, rdx
    rcx = v8526;

    // 0x1816ac4bc: shr rcx, 0x3c
    rcx = t113;

    // 0x1816ac4c0: mov rsi, rdx
    rsi = v8526;

    // 0x1816ac4c3: shr rsi, 0x20
    rsi = t114;

    // 0x1816ac4c7: shr rsi, cl
    rsi = t115;

    // 0x1816ac4ca: mov r10, qword ptr [rbp - 0x88]
    r10 = v6525;

    // 0x1816ac4d1: mov rcx, qword ptr [rbp - 0x78]
    rcx = v7405;

    // 0x1816ac4d9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7422;

    // 0x1816ac4e1: xor rsi, rdx
    rsi = t116;

    // 0x1816ac4e4: imul rsi, rax
    rsi = t117;

    // 0x1816ac4e8: xor rsi, rdi
    rsi = t118;

    // 0x1816ac4fd: sete cl
    rcx = t119;

    // 0x1816ac503: mov eax, r15d
    rax = t110;

    // 0x1816ac506: and al, r11b
    rax = t120;

    // 0x1816ac50b: movzx eax, al
    rax = t121;

    // 0x1816ac510: mov r14, rcx
    r14 = v8638;

    // 0x1816ac521: mov rdx, r12
    rdx = v8216;

    // 0x1816ac524: xor rdx, rax
    rdx = t122;

    // 0x1816ac527: imul rdx, rax
    rdx = t123;

    // 0x1816ac52b: mov rcx, rdx
    rcx = v8669;

    // 0x1816ac52e: shr rcx, 0x3c
    rcx = t124;

    // 0x1816ac532: mov rsi, rdx
    rsi = v8669;

    // 0x1816ac535: shr rsi, 0x20
    rsi = t125;

    // 0x1816ac539: shr rsi, cl
    rsi = t126;

    // 0x1816ac53c: xor rsi, rdx
    rsi = t127;

    // 0x1816ac53f: imul rsi, rax
    rsi = t128;

    // 0x1816ac543: xor rsi, rdi
    rsi = t129;

    // 0x1816ac54d: mov rax, rsi
    rax = v8709;

    // 0x1816ac550: sub rax, r8
    rax = v8727;

    // 0x1816ac553: sub rax, r9
    rax = v8729;

    // 0x1816ac560: add rdi, rax
    rdi = t130;

    // 0x1816ac56d: mov rsi, r10
    rsi = v8555;

    // 0x1816ac570: xor rsi, rdx
    rsi = t131;

    // 0x1816ac573: imul rsi, rdx
    rsi = t132;

    // 0x1816ac577: mov rcx, rsi
    rcx = v8766;

    // 0x1816ac57a: shr rcx, 0x3c
    rcx = t133;

    // 0x1816ac57e: mov rax, rsi
    rax = v8766;

    // 0x1816ac581: shr rax, 0x20
    rax = t134;

    // 0x1816ac585: shr rax, cl
    rax = t135;

    // 0x1816ac588: xor rax, rsi
    rax = t136;

    // 0x1816ac595: mov r11, r10
    r11 = v8555;

    // 0x1816ac598: xor r11, rsi
    r11 = t137;

    // 0x1816ac59b: imul r11, rsi
    r11 = t138;

    // 0x1816ac59f: mov rcx, r11
    rcx = v8813;

    // 0x1816ac5a2: shr rcx, 0x3c
    rcx = t139;

    // 0x1816ac5a6: mov rbx, r11
    rbx = v8813;

    // 0x1816ac5a9: shr rbx, 0x20
    rbx = t140;

    // 0x1816ac5ad: shr rbx, cl
    rbx = t141;

    // 0x1816ac5b0: imul rax, rdx
    rax = t142;

    // 0x1816ac5b4: xor rbx, r11
    rbx = t143;

    // 0x1816ac5b7: imul rbx, rsi
    rbx = t144;

    // 0x1816ac5bf: mov r15, qword ptr [rbp - 0x40]
    r15 = v6753;

    // 0x1816ac5cd: add r14, r8
    r14 = v8206;

    // 0x1816ac5da: sub rdx, r14
    rdx = v8882;

    // 0x1816ac5e8: xor rbx, rax
    rbx = t145;

    // 0x1816ac606: mov r11, r10
    r11 = v8555;

    // 0x1816ac609: xor r11, rsi
    r11 = t146;

    // 0x1816ac60c: imul r11, rsi
    r11 = t147;

    // 0x1816ac610: mov rcx, r11
    rcx = v8941;

    // 0x1816ac613: shr rcx, 0x3c
    rcx = t148;

    // 0x1816ac617: mov rbx, r11
    rbx = v8941;

    // 0x1816ac61a: shr rbx, 0x20
    rbx = t149;

    // 0x1816ac61e: shr rbx, cl
    rbx = t150;

    // 0x1816ac621: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7452;

    // 0x1816ac634: xor rbx, r11
    rbx = t151;

    // 0x1816ac637: imul rbx, rsi
    rbx = t152;

    // 0x1816ac63b: xor rbx, rax
    rbx = t153;

    // 0x1816ac64b: sete r13b
    r13 = t154;

    // 0x1816ac65d: mov r11, r10
    r11 = v8555;

    // 0x1816ac660: xor r11, rsi
    r11 = t155;

    // 0x1816ac663: imul r11, rsi
    r11 = t156;

    // 0x1816ac667: mov rcx, r11
    rcx = v9028;

    // 0x1816ac66a: shr rcx, 0x3c
    rcx = t157;

    // 0x1816ac66e: mov rbx, r11
    rbx = v9028;

    // 0x1816ac671: shr rbx, 0x20
    rbx = t158;

    // 0x1816ac675: shr rbx, cl
    rbx = t159;

    // 0x1816ac678: xor rbx, r11
    rbx = t160;

    // 0x1816ac67b: imul rbx, rsi
    rbx = t161;

    // 0x1816ac67f: xor rbx, rax
    rbx = t162;

    // 0x1816ac68f: sete r11b
    r11 = t163;

    // 0x1816ac6a1: xor r10, rsi
    r10 = t164;

    // 0x1816ac6a4: imul r10, rsi
    r10 = t165;

    // 0x1816ac6a8: mov rcx, r10
    rcx = v9100;

    // 0x1816ac6ab: shr rcx, 0x3c
    rcx = t166;

    // 0x1816ac6af: mov rbx, r10
    rbx = v9100;

    // 0x1816ac6b2: shr rbx, 0x20
    rbx = t167;

    // 0x1816ac6b6: shr rbx, cl
    rbx = t168;

    // 0x1816ac6b9: xor rbx, r10
    rbx = t169;

    // 0x1816ac6bc: imul rbx, rsi
    rbx = t170;

    // 0x1816ac6c0: xor rbx, rax
    rbx = t171;

    // 0x1816ac6c3: mov rax, rbx
    rax = v9140;

    // 0x1816ac6c6: sub rax, r8
    rax = v9147;

    // 0x1816ac6c9: sub rax, r9
    rax = v9149;

    // 0x1816ac6cc: sub rax, rdi
    rax = v9157;

    // 0x1816ac6cf: sub rax, rdx
    rax = v9165;

    // 0x1816ac6dc: add rcx, rax
    rcx = t172;

    // 0x1816ac6df: add r14, qword ptr [rbp - 0xa0]
    r14 = v6346;

    // 0x1816ac6e6: add r14, rdx
    r14 = v9191;

    // 0x1816ac6f6: mov eax, r13d
    rax = t173;

    // 0x1816ac6f9: mov r13b, byte ptr [rbp - 1]
    r13 = t174;

    // 0x1816ac6fd: and al, r13b
    rax = t175;

    // 0x1816ac700: and al, r11b
    rax = t176;

    // 0x1816ac703: movzx r14d, al
    r14 = t177;

    // 0x1816ac715: add rdx, rcx
    rdx = v9209;

    // 0x1816ac71f: or r14, qword ptr [rbp - 0x28]
    r14 = v8892;

    // 0x1816ac723: mov rax, qword ptr [rbp - 0x130]
    rax = v6359;

    // 0x1816ac734: imul rcx, rax
    rcx = t178;

    // 0x1816ac73c: add rcx, rax
    rcx = v9288;

    // 0x1816ac73f: mov r9, qword ptr [rbp - 0xc0]
    r9 = v6309;

    // 0x1816ac757: mov r12, qword ptr [rbp - 0x38]
    r12 = v7367;

    // 0x1816ac76b: mov rax, rcx
    rax = v9345;

    // 0x1816ac76e: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6372;

    // 0x1816ac775: sub rax, rdx
    rax = t179;

    // 0x1816ac77c: add rax, rdx
    rax = v9355;

    // 0x1816ac783: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6709;

    // 0x1816ac78a: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v6476;

    // 0x1816ac791: sub rdi, rsi
    rdi = v9390;

    // 0x1816ac794: mov rax, qword ptr [rbp - 0x90]
    rax = v7759;

    // 0x1816ac79b: or rax, qword ptr [rbp - 0x20]
    rax = v8353;

    // 0x1816ac79f: mov r15, qword ptr [rbp - 0xd0]
    r15 = v8104;

    // 0x1816ac7a6: or r15, qword ptr [rbp - 0x30]
    r15 = v8638;

    // 0x1816ac7aa: or rax, r15
    rax = v9411;

    // 0x1816ac7ad: mov rdx, rax
    rdx = v9418;

    // 0x1816ac7b0: or rdx, qword ptr [rbp - 0x98]
    rdx = v7631;

    // 0x1816ac7bb: sub rcx, rsi
    rcx = v9345;

    // 0x1816ac7be: add rsi, rdx
    rsi = v9434;

    // 0x1816ac7c1: sub rcx, rdx
    rcx = v9438;

    // 0x1816ac7c8: add rcx, rsi
    rcx = v9446;

    // 0x1816ac7cf: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6512;

    // 0x1816ac7d6: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7820;

    // 0x1816ac7dd: sub rdx, rcx
    rdx = t180;

    // 0x1816ac7e4: add rdx, rcx
    rdx = v9485;

    // 0x1816ac7ee: mov rcx, qword ptr [rbp - 0x140]
    rcx = v6538;

    // 0x1816ac7f5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v7369;

    // 0x1816ac7fc: sub rdx, rcx
    rdx = t181;

    // 0x1816ac809: add rdx, rsi
    rdx = t182;

    // 0x1816ac810: add rdx, rcx
    rdx = v9520;

    // 0x1816ac828: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6551;

    // 0x1816ac82f: imul rdx, rdi
    rdx = t183;

    // 0x1816ac845: add rsi, rdx
    rsi = v9571;

    // 0x1816ac852: imul rdx, rdi
    rdx = t184;

    // 0x1816ac85a: add rax, rdx
    rax = v9595;

    // 0x1816ac861: add rax, rsi
    rax = v9585;

    // 0x1816ac86b: mov rax, qword ptr [rbp - 0xe0]
    rax = v6564;

    // 0x1816ac884: add rcx, rax
    rcx = v9634;

    // 0x1816ac88e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v6577;

    // 0x1816ac89f: imul rax, rcx
    rax = t185;

    // 0x1816ac8a7: add rax, rcx
    rax = v9665;

    // 0x1816ac8b1: mov rax, qword ptr [rbp - 0xe8]
    rax = v6590;

    // 0x1816ac8c2: imul rcx, rax
    rcx = t186;

    // 0x1816ac8ca: add rcx, rax
    rcx = v9696;

    // 0x1816ac8da: mov rax, qword ptr [rbp - 0x160]
    rax = v6616;

    // 0x1816ac8ee: mov r11, qword ptr [rbp - 0x168]
    r11 = v6603;

    // 0x1816ac90f: mov eax, dword ptr [rbp - 0x60]
    rax = t187;

    // 0x1816ac912: and al, byte ptr [rbp - 0x64]
    rax = t188;

    // 0x1816ac915: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6442;

    // 0x1816ac91b: mov al, byte ptr [rbp - 0x14]
    rax = t189;

    // 0x1816ac91e: and al, r13b
    rax = t190;

    // 0x1816ac921: and al, byte ptr [rbp - 0x70]
    rax = t191;

    // 0x1816ac924: movzx esi, al
    rsi = t192;

    // 0x1816ac927: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6753;

    // 0x1816ac933: or rax, rsi
    rax = v9817;

    // 0x1816ac94d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8353;

    // 0x1816ac951: or rcx, rdi
    rcx = v9864;

    // 0x1816ac954: or rcx, rsi
    rcx = v9873;

    // 0x1816ac957: mov edx, dword ptr [rbp - 0x78]
    rdx = t193;

    // 0x1816ac95a: mov esi, edx
    rsi = t193;

    // 0x1816ac95c: mov r13d, dword ptr [rbp - 0x48]
    r13 = t194;

    // 0x1816ac960: and sil, r13b
    rsi = t195;

    // 0x1816ac963: and sil, byte ptr [rbp - 0x80]
    rsi = t196;

    // 0x1816ac967: movzx esi, sil
    rsi = t197;

    // 0x1816ac96e: or rcx, rsi
    rcx = v9880;

    // 0x1816ac971: or rcx, rax
    rcx = v9920;

    // 0x1816ac974: mov rax, rcx
    rax = v9927;

    // 0x1816ac977: mul r10
    rax = v9749;

    // 0x1816ac97a: imul r11, rcx
    r11 = v9757;

    // 0x1816ac97e: add rdx, r11
    rdx = v9941;

    // 0x1816ac9b9: or rdi, qword ptr [rbp - 0x28]
    rdi = v8892;

    // 0x1816ac9bd: or rdi, qword ptr [rbp - 0x90]
    rdi = v7759;

    // 0x1816ac9c4: or rdi, r15
    rdi = v9411;

    // 0x1816ac9c7: mov rdx, qword ptr [rbp - 0x170]
    rdx = v6629;

    // 0x1816ac9ce: mov rsi, qword ptr [rbp - 0x128]
    rsi = v6963;

    // 0x1816ac9d5: sub rdx, rsi
    rdx = v10034;

    // 0x1816ac9d8: or rdi, qword ptr [rbp - 0x88]
    rdi = v9240;

    // 0x1816ac9df: or rdi, qword ptr [rbp - 0x98]
    rdi = v7631;

    // 0x1816ac9ea: add rdi, rsi
    rdi = v10036;

    // 0x1816ac9f4: mov rax, qword ptr [rbp - 0xc8]
    rax = v6642;

    // 0x1816aca05: imul rdx, rax
    rdx = t198;

    // 0x1816aca0d: add rdx, rax
    rdx = v10083;

    // 0x1816aca21: mov rdx, qword ptr [rbp - 0x178]
    rdx = v6668;

    // 0x1816aca2b: mov r11, qword ptr [rbp - 0xf0]
    r11 = v6694;

    // 0x1816aca35: or rsi, rax
    rsi = v10127;

    // 0x1816aca3b: mov r8, qword ptr [rbp - 0x180]
    r8 = v6655;

    // 0x1816aca42: mov rdi, r8
    rdi = v10144;

    // 0x1816aca48: imul rdi, rcx
    rdi = v10148;

    // 0x1816aca4c: mov rax, rcx
    rax = v9927;

    // 0x1816aca4f: mul rdx
    rax = v10136;

    // 0x1816aca52: add rdx, rdi
    rdx = v10156;

    // 0x1816aca69: mov rax, qword ptr [rbp - 0x58]
    rax = v6442;

    // 0x1816aca70: mov ecx, dword ptr [rbp - 0x60]
    rcx = t199;

    // 0x1816aca75: mov eax, dword ptr [rbp - 0x10]
    rax = t200;

    // 0x1816aca78: and eax, dword ptr [rbp - 0x64]
    rax = t201;

    // 0x1816aca83: mov ecx, dword ptr [rbp - 0x80]
    rcx = t202;

    // 0x1816aca86: and ecx, dword ptr [rbp - 0x78]
    rcx = t203;

    // 0x1816acaaf: mov al, byte ptr [rbp - 0x14]
    rax = t204;

    // 0x1816acab2: and al, byte ptr [rbp - 0x70]
    rax = t205;

    // 0x1816acab5: and al, byte ptr [rbp - 1]
    rax = t206;

    // 0x1816acab8: movzx eax, al
    rax = t207;

    // 0x1816acacb: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6346;

    // 0x1816acad5: add rdi, rbx
    rdi = t208;

    // 0x1816acadd: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6577;

    // 0x1816acae4: add edx, eax
    rdx = t209;

    // 0x1816acb05: lea r13d, [rdi + rax]
    r13 = t210;

    // 0x1816acb09: sub r13d, r9d
    r13 = t210;

    // 0x1816acb0f: mov rax, qword ptr [rbp - 0xf8]
    rax = v6385;

    // 0x1816acb3f: add rbx, qword ptr [rbp - 0x118]
    rbx = t211;

    // 0x1816acb64: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6681;

    // 0x1816acb73: lea esi, [rbx + rax]
    rsi = t212;

    // 0x1816acb97: shr rbx, 0x20
    rbx = t213;

    // 0x1816acb9b: add ebx, eax
    rbx = t214;

    // 0x1816acba4: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8353;

    // 0x1816acbac: sub esi, r14d
    rsi = t212;

    // 0x1816acbaf: sub esi, r15d
    rsi = t212;

    // 0x1816acbbc: sub ebx, r11d
    rbx = t214;

    // 0x1816acbca: sub r13d, ecx
    r13 = t210;

    // 0x1816acbe1: mov r13, qword ptr [rbp - 0xc0]
    r13 = v6309;

    // 0x1816acbf4: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v6694;

    // 0x1816acc17: shr rdi, 0x20
    rdi = t215;

    // 0x1816acc1b: add edi, r8d
    rdi = t216;

    // 0x1816acc1e: sub edi, ecx
    rdi = t216;

    // 0x1816acc20: sub edi, r10d
    rdi = t216;

    // 0x1816acc34: mov r12, r13
    r12 = v10715;

    // 0x1816acc6c: mov rcx, qword ptr [rbp - 0x188]
    rcx = v7506;

    // 0x1816acc73: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8133;

    // 0x1816acc7a: sub rdx, rcx
    rdx = t217;

    // 0x1816acc87: add rax, rdx
    rax = t218;

    // 0x1816acc91: mov rdx, rcx
    rdx = v10935;

    // 0x1816acca1: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v8104;

    // 0x1816accac: add rcx, rax
    rcx = v10947;

    // 0x1816accc0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7631;

    // 0x1816acce3: add rcx, rdx
    rcx = v10994;

    // 0x1816accee: sub rdx, rcx
    rdx = v10990;

    // 0x1816accfb: add rsi, rdx
    rsi = v11016;

    // 0x1816acd02: mov r8, qword ptr [rbp - 0x30]
    r8 = v8638;

    // 0x1816acd06: or r8, qword ptr [rbp - 0x20]
    r8 = v8353;

    // 0x1816acd0a: sub rdx, rsi
    rdx = v11008;

    // 0x1816acd17: add rdi, rdx
    rdi = v11047;

    // 0x1816acd1e: sub rdx, rdi
    rdx = v11039;

    // 0x1816acd2b: add r8, rdx
    r8 = v11069;

    // 0x1816acd33: sub rdx, r8
    rdx = v11061;

    // 0x1816acd40: add r9, rdx
    r9 = v11091;

    // 0x1816acd4b: add rax, qword ptr [rbp - 0xf8]
    rax = v6385;

    // 0x1816acd52: add rax, rcx
    rax = v11105;

    // 0x1816acd55: add rax, rsi
    rax = v11113;

    // 0x1816acd58: add rax, rdi
    rax = v11121;

    // 0x1816acd5b: add rax, r8
    rax = v11129;

    // 0x1816acd5e: add rax, r9
    rax = v11137;

    // 0x1816acd7c: pop rbp
    rbp = v6319;

    // 0x1803b461c: mov rsp, r12
    rsp = v10846;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v9300;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9369;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9466;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9501;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9546;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9615;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9646;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9677;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9708;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10064;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v10095;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803b462c: call qword ptr [rax + 0x10]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t219;
    *(uint8_t*)0x7fff001fee4e = t220;
    *(uint8_t*)0x7fff001fee4d = t221;
    *(uint8_t*)0x7fff001fee4c = t222;
    *(uint8_t*)0x7fff001fee4b = t223;
    *(uint8_t*)0x7fff001fee4a = t224;
    *(uint8_t*)0x7fff001fee49 = t225;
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
    *(uint8_t*)0x7fff001fee7f = t226;
    *(uint8_t*)0x7fff001fee7e = t227;
    *(uint8_t*)0x7fff001fee7d = t228;
    *(uint8_t*)0x7fff001fee7c = t229;
    *(uint8_t*)0x7fff001fee7b = t230;
    *(uint8_t*)0x7fff001fee7a = t231;
    *(uint8_t*)0x7fff001fee79 = t232;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001feebf = t240;
    *(uint8_t*)0x7fff001feebe = t241;
    *(uint8_t*)0x7fff001feebd = t242;
    *(uint8_t*)0x7fff001feebc = t243;
    *(uint8_t*)0x7fff001feebb = t244;
    *(uint8_t*)0x7fff001feeba = t245;
    *(uint8_t*)0x7fff001feeb9 = t246;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t247;
    *(uint8_t*)0x7fff001feec6 = t248;
    *(uint8_t*)0x7fff001feec5 = t249;
    *(uint8_t*)0x7fff001feec4 = t250;
    *(uint8_t*)0x7fff001feec3 = t251;
    *(uint8_t*)0x7fff001feec2 = t252;
    *(uint8_t*)0x7fff001feec1 = t253;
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
    *(uint8_t*)0x7fff001feee7 = t254;
    *(uint8_t*)0x7fff001feee6 = t255;
    *(uint8_t*)0x7fff001feee5 = t256;
    *(uint8_t*)0x7fff001feee4 = t257;
    *(uint8_t*)0x7fff001feee3 = t258;
    *(uint8_t*)0x7fff001feee2 = t259;
    *(uint8_t*)0x7fff001feee1 = t260;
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
    *(uint8_t*)0x7fff001feeff = t261;
    *(uint8_t*)0x7fff001feefe = t262;
    *(uint8_t*)0x7fff001feefd = t263;
    *(uint8_t*)0x7fff001feefc = t264;
    *(uint8_t*)0x7fff001feefb = t265;
    *(uint8_t*)0x7fff001feefa = t266;
    *(uint8_t*)0x7fff001feef9 = t267;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t268;
    *(uint8_t*)0x7fff001fef0e = t269;
    *(uint8_t*)0x7fff001fef0d = t270;
    *(uint8_t*)0x7fff001fef0c = t271;
    *(uint8_t*)0x7fff001fef0b = t272;
    *(uint8_t*)0x7fff001fef0a = t273;
    *(uint8_t*)0x7fff001fef09 = t274;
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
    *(uint8_t*)0x7fff001fef37 = t275;
    *(uint8_t*)0x7fff001fef36 = t276;
    *(uint8_t*)0x7fff001fef35 = t277;
    *(uint8_t*)0x7fff001fef34 = t278;
    *(uint8_t*)0x7fff001fef33 = t279;
    *(uint8_t*)0x7fff001fef32 = t280;
    *(uint8_t*)0x7fff001fef31 = t281;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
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
    *(uint8_t*)0x7fff001fef7f = t289;
    *(uint8_t*)0x7fff001fef7e = t290;
    *(uint8_t*)0x7fff001fef7d = t291;
    *(uint8_t*)0x7fff001fef7c = t292;
    *(uint8_t*)0x7fff001fef7b = t293;
    *(uint8_t*)0x7fff001fef7a = t294;
    *(uint8_t*)0x7fff001fef79 = t295;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t296;
    *(uint8_t*)0x7fff001fefbe = t297;
    *(uint8_t*)0x7fff001fefbd = t298;
    *(uint8_t*)0x7fff001fefbc = t299;
    *(uint8_t*)0x7fff001fefbb = t300;
    *(uint8_t*)0x7fff001fefba = t301;
    *(uint8_t*)0x7fff001fefb9 = t302;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803fcbc0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180872a01: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180872a12: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181518e2b: push rbp
    *(uint8_t*)0x7fff001fee37 = t296;
    *(uint8_t*)0x7fff001fee36 = t297;
    *(uint8_t*)0x7fff001fee35 = t298;
    *(uint8_t*)0x7fff001fee34 = t299;
    *(uint8_t*)0x7fff001fee33 = t300;
    *(uint8_t*)0x7fff001fee32 = t301;
    *(uint8_t*)0x7fff001fee31 = t302;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181518e50: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf39a908ae6c88561;

    // 0x181518e64: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf39a908ae6c88562;

    // 0x181518e73: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2829;

    // 0x181518eb7: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x181518f04: cmp r15, r10
    *(bytes<0>*)<sym> = 0x3081bb5f04cdef10;

    // 0x181518f07: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x181518f46: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3002;

    // 0x181518f67: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x181518f72: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v3157;

    // 0x181518f7b: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t303;
    *(uint8_t*)0x7fff001fed86 = t304;
    *(uint8_t*)0x7fff001fed85 = t305;
    *(uint8_t*)0x7fff001fed84 = t306;
    *(uint8_t*)0x7fff001fed83 = t307;
    *(uint8_t*)0x7fff001fed82 = t308;
    *(uint8_t*)0x7fff001fed81 = t309;
    *(uint64_t*)0x7fff001fed80 = v3170;

    // 0x181518f87: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3183;

    // 0x181518f90: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t310;
    *(uint8_t*)0x7fff001fee16 = t311;
    *(uint8_t*)0x7fff001fee15 = t312;
    *(uint8_t*)0x7fff001fee14 = t313;
    *(uint8_t*)0x7fff001fee13 = t314;
    *(uint8_t*)0x7fff001fee12 = t315;
    *(uint8_t*)0x7fff001fee11 = t316;
    *(uint64_t*)0x7fff001fee10 = v3196;

    // 0x181518f9c: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t317;
    *(uint8_t*)0x7fff001fed5e = t318;
    *(uint8_t*)0x7fff001fed5d = t319;
    *(uint8_t*)0x7fff001fed5c = t320;
    *(uint8_t*)0x7fff001fed5b = t321;
    *(uint8_t*)0x7fff001fed5a = t322;
    *(uint8_t*)0x7fff001fed59 = t323;
    *(uint64_t*)0x7fff001fed58 = v3209;

    // 0x181518fab: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t324;
    *(uint8_t*)0x7fff001fed56 = t325;
    *(uint8_t*)0x7fff001fed55 = t326;
    *(uint8_t*)0x7fff001fed54 = t327;
    *(uint8_t*)0x7fff001fed53 = t328;
    *(uint8_t*)0x7fff001fed52 = t329;
    *(uint8_t*)0x7fff001fed51 = t330;
    *(uint64_t*)0x7fff001fed50 = v3222;

    // 0x181518fba: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t331;
    *(uint8_t*)0x7fff001fed7e = t332;
    *(uint8_t*)0x7fff001fed7d = t333;
    *(uint8_t*)0x7fff001fed7c = t334;
    *(uint8_t*)0x7fff001fed7b = t335;
    *(uint8_t*)0x7fff001fed7a = t336;
    *(uint8_t*)0x7fff001fed79 = t337;
    *(uint64_t*)0x7fff001fed78 = v3235;

    // 0x181518fc9: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v3248;

    // 0x181518fd8: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3261;

    // 0x181519011: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v3322;

    // 0x18151901c: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2853;

    // 0x181519030: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3384;

    // 0x18151911b: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3664;

    // 0x181519161: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x19b3a1a323a2303;

    // 0x18151916e: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3767;

    // 0x1815191f4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3921;

    // 0x1815191f8: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x18151921f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb9237cda228eb81f;

    // 0x181519228: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3988;

    // 0x18151926a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x54b36de330504b8e;

    // 0x1815192ba: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x59736c079f40b681;

    // 0x1815192c1: mov dword ptr [rbp - 0x34], esi
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x18151930b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4277;

    // 0x181519321: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4310;

    // 0x18151933c: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4335;

    // 0x181519407: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v4566;

    // 0x181519457: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xea570f4e12f7938e;

    // 0x181519466: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4673;

    // 0x18151947a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4692;

    // 0x1815194f1: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4866;

    // 0x18151954d: mov qword ptr [rbp - 0x90], r13
    *(uint64_t*)0x7fff001feda0 = v3278;

    // 0x181519584: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t338;
    *(uint8_t*)0x7fff001fee16 = t339;
    *(uint8_t*)0x7fff001fee15 = t340;
    *(uint8_t*)0x7fff001fee14 = t341;
    *(uint8_t*)0x7fff001fee13 = t342;
    *(uint8_t*)0x7fff001fee12 = t343;
    *(uint8_t*)0x7fff001fee11 = t344;
    *(uint64_t*)0x7fff001fee10 = v5035;

    // 0x18151959e: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5072;

    // 0x181519613: mov qword ptr [r11], rcx
    *(uint64_t*)0x7fff001fee40 = v5224;

    // 0x181519616: mov qword ptr [r11 + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t345;
    *(uint8_t*)0x7fff001fee7e = t346;
    *(uint8_t*)0x7fff001fee7d = t347;
    *(uint8_t*)0x7fff001fee7c = t348;
    *(uint8_t*)0x7fff001fee7b = t349;
    *(uint8_t*)0x7fff001fee7a = t350;
    *(uint8_t*)0x7fff001fee79 = t351;
    *(uint64_t*)0x7fff001fee78 = v5214;

    // 0x18151964c: mov qword ptr [r11 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t352;
    *(uint8_t*)0x7fff001feebe = t353;
    *(uint8_t*)0x7fff001feebd = t354;
    *(uint8_t*)0x7fff001feebc = t355;
    *(uint8_t*)0x7fff001feebb = t356;
    *(uint8_t*)0x7fff001feeba = t357;
    *(uint8_t*)0x7fff001feeb9 = t358;
    *(uint64_t*)0x7fff001feeb8 = v5318;

    // 0x1815196b9: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t359;
    *(uint8_t*)0x7fff001feec6 = t360;
    *(uint8_t*)0x7fff001feec5 = t361;
    *(uint8_t*)0x7fff001feec4 = t362;
    *(uint8_t*)0x7fff001feec3 = t363;
    *(uint8_t*)0x7fff001feec2 = t364;
    *(uint8_t*)0x7fff001feec1 = t365;
    *(uint64_t*)0x7fff001feec0 = v5474;

    // 0x1815196e3: mov qword ptr [r11 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v5516;

    // 0x181519792: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t366;
    *(uint8_t*)0x7fff001fef36 = t367;
    *(uint8_t*)0x7fff001fef35 = t368;
    *(uint8_t*)0x7fff001fef34 = t369;
    *(uint8_t*)0x7fff001fef33 = t370;
    *(uint8_t*)0x7fff001fef32 = t371;
    *(uint8_t*)0x7fff001fef31 = t372;
    *(uint64_t*)0x7fff001fef30 = v5739;

    // 0x18151980e: mov qword ptr [r11 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5788;

    // 0x181519834: mov qword ptr [r11 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v5917;

    // 0x18151983b: mov qword ptr [r11 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v5930;

    // 0x18151987b: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6008;

    // 0x18151989d: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6035;

    // 0x1815198c2: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6070;

    // 0x1816abd09: push rbp
    *(uint8_t*)0x7fff001fee37 = t373;
    *(uint8_t*)0x7fff001fee36 = t374;
    *(uint8_t*)0x7fff001fee35 = t375;
    *(uint8_t*)0x7fff001fee34 = t376;
    *(uint8_t*)0x7fff001fee33 = t377;
    *(uint8_t*)0x7fff001fee32 = t378;
    *(uint8_t*)0x7fff001fee31 = t379;
    *(uint64_t*)0x7fff001fee30 = v6319;

    // 0x1816abd18: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x2a;
    *(uint8_t*)0x7fff001fed96 = 0xc0;
    *(uint8_t*)0x7fff001fed95 = 0xa3;
    *(uint8_t*)0x7fff001fed94 = 0xe3;
    *(uint8_t*)0x7fff001fed93 = 0x14;
    *(uint8_t*)0x7fff001fed92 = 0x67;
    *(uint8_t*)0x7fff001fed91 = 0xf9;
    *(uint64_t*)0x7fff001fed90 = v6346;

    // 0x1816abd24: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = t380;
    *(uint8_t*)0x7fff001fed06 = t381;
    *(uint8_t*)0x7fff001fed05 = t382;
    *(uint8_t*)0x7fff001fed04 = t383;
    *(uint8_t*)0x7fff001fed03 = t384;
    *(uint8_t*)0x7fff001fed02 = t385;
    *(uint8_t*)0x7fff001fed01 = t386;
    *(uint64_t*)0x7fff001fed00 = v6359;

    // 0x1816abd30: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t387;
    *(uint8_t*)0x7fff001fece6 = t388;
    *(uint8_t*)0x7fff001fece5 = t389;
    *(uint8_t*)0x7fff001fece4 = t390;
    *(uint8_t*)0x7fff001fece3 = t391;
    *(uint8_t*)0x7fff001fece2 = t392;
    *(uint8_t*)0x7fff001fece1 = t393;
    *(uint64_t*)0x7fff001fece0 = v6372;

    // 0x1816abd3c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v6385;

    // 0x1816abd6a: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd2aa2c139d01f873;

    // 0x1816abd6d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1816abd7d: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd2aa2c139d01f874;

    // 0x1816abda9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t394;
    *(uint8_t*)0x7fff001fed7e = t395;
    *(uint8_t*)0x7fff001fed7d = t396;
    *(uint8_t*)0x7fff001fed7c = t397;
    *(uint8_t*)0x7fff001fed7b = t398;
    *(uint8_t*)0x7fff001fed7a = t399;
    *(uint8_t*)0x7fff001fed79 = t400;
    *(uint64_t*)0x7fff001fed78 = v6476;

    // 0x1816abdb0: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v6442;

    // 0x1816abdc3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t401;
    *(uint8_t*)0x7fff001fecfe = t402;
    *(uint8_t*)0x7fff001fecfd = t403;
    *(uint8_t*)0x7fff001fecfc = t404;
    *(uint8_t*)0x7fff001fecfb = t405;
    *(uint8_t*)0x7fff001fecfa = t406;
    *(uint8_t*)0x7fff001fecf9 = t407;
    *(uint64_t*)0x7fff001fecf8 = v6512;

    // 0x1816abdd2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t408;
    *(uint8_t*)0x7fff001fedae = t409;
    *(uint8_t*)0x7fff001fedad = t410;
    *(uint8_t*)0x7fff001fedac = t411;
    *(uint8_t*)0x7fff001fedab = t412;
    *(uint8_t*)0x7fff001fedaa = t413;
    *(uint8_t*)0x7fff001feda9 = t414;
    *(uint64_t*)0x7fff001feda8 = v6525;

    // 0x1816abde1: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t415;
    *(uint8_t*)0x7fff001fecf6 = t416;
    *(uint8_t*)0x7fff001fecf5 = t417;
    *(uint8_t*)0x7fff001fecf4 = t418;
    *(uint8_t*)0x7fff001fecf3 = t419;
    *(uint8_t*)0x7fff001fecf2 = t420;
    *(uint8_t*)0x7fff001fecf1 = t421;
    *(uint64_t*)0x7fff001fecf0 = v6538;

    // 0x1816abdf0: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t422;
    *(uint8_t*)0x7fff001fecee = t423;
    *(uint8_t*)0x7fff001feced = t424;
    *(uint8_t*)0x7fff001fecec = t425;
    *(uint8_t*)0x7fff001feceb = t426;
    *(uint8_t*)0x7fff001fecea = t427;
    *(uint8_t*)0x7fff001fece9 = t428;
    *(uint64_t*)0x7fff001fece8 = v6551;

    // 0x1816abdff: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v6564;

    // 0x1816abe0e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t429;
    *(uint8_t*)0x7fff001fed5e = t430;
    *(uint8_t*)0x7fff001fed5d = t431;
    *(uint8_t*)0x7fff001fed5c = t432;
    *(uint8_t*)0x7fff001fed5b = t433;
    *(uint8_t*)0x7fff001fed5a = t434;
    *(uint8_t*)0x7fff001fed59 = t435;
    *(uint64_t*)0x7fff001fed58 = v6577;

    // 0x1816abe1d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t436;
    *(uint8_t*)0x7fff001fed4e = t437;
    *(uint8_t*)0x7fff001fed4d = t438;
    *(uint8_t*)0x7fff001fed4c = t439;
    *(uint8_t*)0x7fff001fed4b = t440;
    *(uint8_t*)0x7fff001fed4a = t441;
    *(uint8_t*)0x7fff001fed49 = t442;
    *(uint64_t*)0x7fff001fed48 = v6590;

    // 0x1816abe2c: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6603;

    // 0x1816abe3b: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v6616;

    // 0x1816abe4a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6629;

    // 0x1816abe59: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t443;
    *(uint8_t*)0x7fff001fed6e = t444;
    *(uint8_t*)0x7fff001fed6d = t445;
    *(uint8_t*)0x7fff001fed6c = t446;
    *(uint8_t*)0x7fff001fed6b = t447;
    *(uint8_t*)0x7fff001fed6a = t448;
    *(uint8_t*)0x7fff001fed69 = t449;
    *(uint64_t*)0x7fff001fed68 = v6642;

    // 0x1816abe68: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6655;

    // 0x1816abe77: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6668;

    // 0x1816abe86: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v6681;

    // 0x1816abe95: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xe7;
    *(uint8_t*)0x7fff001fed46 = 0xe9;
    *(uint8_t*)0x7fff001fed45 = 0x7c;
    *(uint8_t*)0x7fff001fed44 = 0x6a;
    *(uint8_t*)0x7fff001fed43 = 0xf7;
    *(uint8_t*)0x7fff001fed42 = 0x16;
    *(uint8_t*)0x7fff001fed41 = 0xcc;
    *(uint64_t*)0x7fff001fed40 = v6694;

    // 0x1816abeb0: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6709;

    // 0x1816abec7: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x470cfd31b4cb6418;

    // 0x1816abece: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6753;

    // 0x1816abf1b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6830;

    // 0x1816abf3c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6868;

    // 0x1816abf5d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6906;

    // 0x1816abf7e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6944;

    // 0x1816ac037: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6963;

    // 0x1816ac082: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7241;

    // 0x1816ac08e: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7258;

    // 0x1816ac0aa: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t450;
    *(uint8_t*)0x7fff001fede6 = t451;
    *(uint8_t*)0x7fff001fede5 = t452;
    *(uint8_t*)0x7fff001fede4 = t453;
    *(uint8_t*)0x7fff001fede3 = t454;
    *(uint8_t*)0x7fff001fede2 = t455;
    *(uint8_t*)0x7fff001fede1 = t456;
    *(uint64_t*)0x7fff001fede0 = v7284;

    // 0x1816ac0b6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7301;

    // 0x1816ac0d8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7326;

    // 0x1816ac0f1: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0xd9;
    *(uint8_t*)0x7fff001fedb6 = 0x9b;
    *(uint8_t*)0x7fff001fedb5 = 0xb2;
    *(uint8_t*)0x7fff001fedb4 = 0x57;
    *(uint64_t*)0x7fff001fedb0 = v7350;

    // 0x1816ac105: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x2a;
    *(uint8_t*)0x7fff001fed2e = 0x19;
    *(uint8_t*)0x7fff001fed2d = 0x31;
    *(uint8_t*)0x7fff001fed2c = 0x64;
    *(uint8_t*)0x7fff001fed2b = 0x39;
    *(uint8_t*)0x7fff001fed2a = 0x48;
    *(uint8_t*)0x7fff001fed29 = 0x16;
    *(uint64_t*)0x7fff001fed28 = v7369;

    // 0x1816ac120: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7405;

    // 0x1816ac12c: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v7422;

    // 0x1816ac142: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7452;

    // 0x1816ac14b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x2a;
    *(uint8_t*)0x7fff001fedfe = 0x4;
    *(uint8_t*)0x7fff001fedfd = 0x5;
    *(uint8_t*)0x7fff001fedfc = 0xec;
    *(uint64_t*)0x7fff001fedf8 = v7367;

    // 0x1816ac159: mov dword ptr [rbp - 0x14], eax
    *(uint8_t*)0x7fff001fee1f = 0xc7;
    *(uint8_t*)0x7fff001fee1e = 0xe1;
    *(uint8_t*)0x7fff001fee1d = 0x99;
    *(uint32_t*)0x7fff001fee1c = 0xc7e199e2;

    // 0x1816ac162: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x71;
    *(uint8_t*)0x7fff001fecae = 0xc0;
    *(uint8_t*)0x7fff001fecad = 0x6f;
    *(uint8_t*)0x7fff001fecac = 0x21;
    *(uint8_t*)0x7fff001fecab = 0x50;
    *(uint8_t*)0x7fff001fecaa = 0x5;
    *(uint8_t*)0x7fff001feca9 = 0xfc;
    *(uint64_t*)0x7fff001feca8 = v7506;

    // 0x1816ac197: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v6309;

    // 0x1816ac1bc: cmp r12, rax
    *(bytes<0>*)<sym> = 0x1b8acdac08a6fdb3;

    // 0x1816ac1ca: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7631;

    // 0x1816ac237: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7759;

    // 0x1816ac25e: cmp r15, rcx
    *(bytes<0>*)<sym> = t457;

    // 0x1816ac26c: mov ecx, dword ptr [rcx + r9]
    *(bytes<0>*)<sym> = t458;

    // 0x1816ac270: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t459;
    *(uint8_t*)0x7fff001fed36 = t460;
    *(uint8_t*)0x7fff001fed35 = t461;
    *(uint8_t*)0x7fff001fed34 = t462;
    *(uint8_t*)0x7fff001fed33 = t307;
    *(uint8_t*)0x7fff001fed32 = t308;
    *(uint8_t*)0x7fff001fed31 = t309;
    *(uint64_t*)0x7fff001fed30 = v7820;

    // 0x1816ac27b: mov r15d, esi
    *(bytes<0>*)<sym> = t463;

    // 0x1816ac27e: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = t464;
    *(uint32_t*)0x7fff001fedcc = t463;

    // 0x1816ac2b4: mov qword ptr [r9 + rcx], r12
    *(uint8_t*)0x7fff001fed87 = t465;
    *(uint8_t*)0x7fff001fed86 = t466;
    *(uint8_t*)0x7fff001fed85 = t467;
    *(uint8_t*)0x7fff001fed84 = t468;
    *(uint8_t*)0x7fff001fed83 = t469;
    *(uint8_t*)0x7fff001fed82 = t470;
    *(uint8_t*)0x7fff001fed81 = t471;
    *(uint64_t*)0x7fff001fed80 = v7891;

    // 0x1816ac2bc: mov qword ptr [r9 + rcx], rbx
    *(uint8_t*)0x7fff001fed87 = t472;
    *(uint8_t*)0x7fff001fed86 = t473;
    *(uint8_t*)0x7fff001fed85 = t474;
    *(uint8_t*)0x7fff001fed84 = t475;
    *(uint8_t*)0x7fff001fed83 = t476;
    *(uint8_t*)0x7fff001fed82 = t477;
    *(uint8_t*)0x7fff001fed81 = t478;
    *(uint64_t*)0x7fff001fed80 = v7320;

    // 0x1816ac2dc: cmp r11, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x1816ac2e3: mov ebx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1816ac2e5: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = t480;

    // 0x1816ac321: cmp r11, rcx
    *(bytes<0>*)<sym> = t481;

    // 0x1816ac32d: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = t482;

    // 0x1816ac332: and ecx, esi
    *(bytes<0>*)<sym> = t483;

    // 0x1816ac35f: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8104;

    // 0x1816ac370: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t484;
    *(uint8_t*)0x7fff001fecde = t485;
    *(uint8_t*)0x7fff001fecdd = t486;
    *(uint8_t*)0x7fff001fecdc = t487;
    *(uint8_t*)0x7fff001fecdb = t488;
    *(uint8_t*)0x7fff001fecda = t489;
    *(uint8_t*)0x7fff001fecd9 = t490;
    *(uint64_t*)0x7fff001fecd8 = v8133;

    // 0x1816ac3a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa00fc24129533828;

    // 0x1816ac421: mov dword ptr [rbp - 0x5c], ebx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x1816ac428: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8353;

    // 0x1816ac43f: cmp r11, rax
    *(bytes<0>*)<sym> = t491;

    // 0x1816ac445: mov r11d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1816ac448: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = t492;

    // 0x1816ac47f: mov qword ptr [rcx + r13], r10
    *(uint64_t*)0x7fff001fed80 = v8453;

    // 0x1816ac499: cmp rsi, rax
    *(bytes<0>*)<sym> = t493;

    // 0x1816ac49f: mov r15d, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x1816ac4a2: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t494;

    // 0x1816ac4d5: mov qword ptr [rcx + r13], r10
    *(uint8_t*)0x7fff001fed87 = t495;
    *(uint8_t*)0x7fff001fed86 = t496;
    *(uint8_t*)0x7fff001fed85 = t497;
    *(uint8_t*)0x7fff001fed84 = t498;
    *(uint8_t*)0x7fff001fed83 = t499;
    *(uint8_t*)0x7fff001fed82 = t500;
    *(uint8_t*)0x7fff001fed81 = t501;
    *(uint64_t*)0x7fff001fed80 = v8555;

    // 0x1816ac4f5: cmp rsi, rax
    *(bytes<0>*)<sym> = t502;

    // 0x1816ac500: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = t503;

    // 0x1816ac50b: movzx eax, al
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x1816ac513: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8638;

    // 0x1816ac546: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t506;
    *(uint8_t*)0x7fff001fed1e = t507;
    *(uint8_t*)0x7fff001fed1d = t508;
    *(uint8_t*)0x7fff001fed1c = t509;
    *(uint8_t*)0x7fff001fed1b = t510;
    *(uint8_t*)0x7fff001fed1a = t511;
    *(uint8_t*)0x7fff001fed19 = t512;
    *(uint64_t*)0x7fff001fed18 = v8709;

    // 0x1816ac5e0: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8892;

    // 0x1816ac5f5: cmp rbx, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1816ac5f8: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t514;
    *(uint8_t*)0x7fff001fee2f = t514;

    // 0x1816ac630: mov dword ptr [rcx + r12], r13d
    *(uint8_t*)0x7fff001fed83 = 0xc7;
    *(uint8_t*)0x7fff001fed82 = 0xe1;
    *(uint8_t*)0x7fff001fed81 = 0x99;
    *(uint32_t*)0x7fff001fed80 = 0xc7e199e2;

    // 0x1816ac648: cmp rbx, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x1816ac68c: cmp rbx, rcx
    *(bytes<0>*)<sym> = t516;

    // 0x1816ac693: mov byte ptr [rbp - 0x14], r11b
    *(uint8_t*)0x7fff001fee1c = t517;
    *(uint8_t*)0x7fff001fee1c = t517;

    // 0x1816ac6f6: mov eax, r13d
    *(bytes<0>*)<sym> = t518;

    // 0x1816ac703: movzx r14d, al
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x1816ac70a: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9240;

    // 0x1816ac718: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x1a;
    *(uint8_t*)0x7fff001fed26 = 0xec;
    *(uint8_t*)0x7fff001fed25 = 0xac;
    *(uint8_t*)0x7fff001fed24 = 0x87;
    *(uint8_t*)0x7fff001fed23 = 0x46;
    *(uint8_t*)0x7fff001fed22 = 0x3c;
    *(uint8_t*)0x7fff001fed21 = 0xbc;
    *(uint64_t*)0x7fff001fed20 = v9262;

    // 0x1816ac746: mov qword ptr [r9], rdx
    *(uint8_t*)0x7fff001fee47 = 0x1a;
    *(uint8_t*)0x7fff001fee46 = 0xec;
    *(uint8_t*)0x7fff001fee45 = 0xac;
    *(uint8_t*)0x7fff001fee44 = 0x87;
    *(uint8_t*)0x7fff001fee43 = 0x46;
    *(uint8_t*)0x7fff001fee42 = 0x3c;
    *(uint8_t*)0x7fff001fee41 = 0xbc;
    *(uint64_t*)0x7fff001fee40 = v9262;

    // 0x1816ac749: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t521;
    *(uint8_t*)0x7fff001fee4e = t522;
    *(uint8_t*)0x7fff001fee4d = t523;
    *(uint8_t*)0x7fff001fee4c = t524;
    *(uint8_t*)0x7fff001fee4b = t525;
    *(uint8_t*)0x7fff001fee4a = t526;
    *(uint8_t*)0x7fff001fee49 = t527;
    *(uint64_t*)0x7fff001fee48 = v9300;

    // 0x1816ac77f: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t528;
    *(uint8_t*)0x7fff001fee7e = t529;
    *(uint8_t*)0x7fff001fee7d = t530;
    *(uint8_t*)0x7fff001fee7c = t531;
    *(uint8_t*)0x7fff001fee7b = t532;
    *(uint8_t*)0x7fff001fee7a = t533;
    *(uint8_t*)0x7fff001fee79 = t534;
    *(uint64_t*)0x7fff001fee78 = v9369;

    // 0x1816ac7cb: mov qword ptr [r9 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v9466;

    // 0x1816ac7e7: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t535;
    *(uint8_t*)0x7fff001feec6 = t536;
    *(uint8_t*)0x7fff001feec5 = t537;
    *(uint8_t*)0x7fff001feec4 = t538;
    *(uint8_t*)0x7fff001feec3 = t539;
    *(uint8_t*)0x7fff001feec2 = t540;
    *(uint8_t*)0x7fff001feec1 = t541;
    *(uint64_t*)0x7fff001feec0 = v9501;

    // 0x1816ac813: mov qword ptr [r9 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t542;
    *(uint8_t*)0x7fff001fef0e = t543;
    *(uint8_t*)0x7fff001fef0d = t544;
    *(uint8_t*)0x7fff001fef0c = t545;
    *(uint8_t*)0x7fff001fef0b = t546;
    *(uint8_t*)0x7fff001fef0a = t547;
    *(uint8_t*)0x7fff001fef09 = t548;
    *(uint64_t*)0x7fff001fef08 = v9546;

    // 0x1816ac864: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t549;
    *(uint8_t*)0x7fff001fef36 = t550;
    *(uint8_t*)0x7fff001fef35 = t551;
    *(uint8_t*)0x7fff001fef34 = t552;
    *(uint8_t*)0x7fff001fef33 = t553;
    *(uint8_t*)0x7fff001fef32 = t554;
    *(uint8_t*)0x7fff001fef31 = t555;
    *(uint64_t*)0x7fff001fef30 = v9615;

    // 0x1816ac887: mov qword ptr [r9 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9646;

    // 0x1816ac8aa: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t556;
    *(uint8_t*)0x7fff001fef66 = t557;
    *(uint8_t*)0x7fff001fef65 = t558;
    *(uint8_t*)0x7fff001fef64 = t559;
    *(uint8_t*)0x7fff001fef63 = t560;
    *(uint8_t*)0x7fff001fef62 = t561;
    *(uint8_t*)0x7fff001fef61 = t562;
    *(uint64_t*)0x7fff001fef60 = v9677;

    // 0x1816ac908: mov qword ptr [r9 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t563;
    *(uint8_t*)0x7fff001fef7e = t564;
    *(uint8_t*)0x7fff001fef7d = t565;
    *(uint8_t*)0x7fff001fef7c = t566;
    *(uint8_t*)0x7fff001fef7b = t567;
    *(uint8_t*)0x7fff001fef7a = t568;
    *(uint8_t*)0x7fff001fef79 = t569;
    *(uint64_t*)0x7fff001fef78 = v9708;

    // 0x1816ac90f: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t482;

    // 0x1816ac924: movzx esi, al
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x1816ac957: mov edx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t503;

    // 0x1816ac95c: mov r13d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t492;

    // 0x1816ac967: movzx esi, sil
    *(bytes<0>*)<sym> = t572;
    *(bytes<0>*)<sym> = t573;

    // 0x1816ac9ab: mov qword ptr [r9 + 0x140], rsi
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v9973;

    // 0x1816ac9b2: mov qword ptr [r9 + 0x148], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v9983;

    // 0x1816ac9ed: mov qword ptr [r9 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v10064;

    // 0x1816aca10: mov qword ptr [r9 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t574;
    *(uint8_t*)0x7fff001fefbe = t575;
    *(uint8_t*)0x7fff001fefbd = t576;
    *(uint8_t*)0x7fff001fefbc = t577;
    *(uint8_t*)0x7fff001fefbb = t578;
    *(uint8_t*)0x7fff001fefba = t579;
    *(uint8_t*)0x7fff001fefb9 = t580;
    *(uint64_t*)0x7fff001fefb8 = v10095;

    // 0x1816aca5b: mov qword ptr [r9 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v10175;

    // 0x1816aca62: mov qword ptr [r9 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v10183;

    // 0x1816aca70: mov ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t482;

    // 0x1816aca75: mov eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t480;

    // 0x1816aca78: and eax, dword ptr [rbp - 0x64]
    *(bytes<0>*)<sym> = t581;

    // 0x1816aca80: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1816aca83: mov ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t494;

    // 0x1816aca86: and ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t582;

    // 0x1816aca90: mov dword ptr [rbp - 0x48], r13d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1816acab8: movzx eax, al
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x1816acabe: mov dword ptr [rbp - 0x40], eax
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x1816acae4: add edx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x1816acaed: mov dword ptr [rbp - 0x50], r12d
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1816acb02: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = 0xd2;
    *(uint8_t*)0x7fff001fedfa = 0x10;
    *(uint8_t*)0x7fff001fedf9 = 0xf4;
    *(uint32_t*)0x7fff001fedf8 = 0xd210f4f9;

    // 0x1816acb05: lea r13d, [rdi + rax]
    *(bytes<0>*)<sym> = t586;

    // 0x1816acb5e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v10503;

    // 0x1816acb73: lea esi, [rbx + rax]
    *(bytes<0>*)<sym> = t587;

    // 0x1816acb87: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10554;

    // 0x1816acb9b: add ebx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x1816acbe8: mov dword ptr [r13 + 0x198], r9d
    *(uint8_t*)0x7fff001fefdb = 0xb2;
    *(uint8_t*)0x7fff001fefda = 0x46;
    *(uint8_t*)0x7fff001fefd9 = 0xf7;
    *(uint32_t*)0x7fff001fefd8 = 0xb246f7c5;

    // 0x1816acc1b: add edi, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x1816acc37: mov dword ptr [r13 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = 0xce;
    *(uint8_t*)0x7fff001fefde = 0x87;
    *(uint8_t*)0x7fff001fefdd = 0xfd;
    *(uint8_t*)0x7fff001fefdc = 0xba;
    *(uint32_t*)0x7fff001fefdc = 0xce87fdba;

    // 0x1816acc4e: mov dword ptr [r13 + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = 0x37;
    *(uint8_t*)0x7fff001fefe2 = 0xed;
    *(uint8_t*)0x7fff001fefe1 = 0xe2;
    *(uint32_t*)0x7fff001fefe0 = 0x37ede2d1;

    // 0x1816acc65: mov dword ptr [r13 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0xdc;
    *(uint8_t*)0x7fff001fefe5 = 0x22;
    *(uint8_t*)0x7fff001fefe4 = 0x62;
    *(uint32_t*)0x7fff001fefe4 = 0x8ddc2262;

    // 0x1816accaf: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x4a;
    *(uint8_t*)0x7fff001fefee = 0x99;
    *(uint8_t*)0x7fff001fefed = 0x44;
    *(uint8_t*)0x7fff001fefec = 0xd;
    *(uint8_t*)0x7fff001fefeb = 0x36;
    *(uint8_t*)0x7fff001fefea = 0x56;
    *(uint8_t*)0x7fff001fefe9 = 0x5c;
    *(uint64_t*)0x7fff001fefe8 = v10961;

    // 0x1803b461f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x46;
    *(uint64_t*)0x7fff001fee38 = 0x1803b4624;

    // 0x1803b462c: call qword ptr [rax + 0x10]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x46;
    *(uint64_t*)0x7fff001feff8 = 0x1803b462f;

    // 0x1202: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
