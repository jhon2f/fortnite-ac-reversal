# Devirtualized pseudocode — chain bdll_1803f1ff3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f1ff3` |
| seed | `0xa14702c61b9f9f0b` |
| insns_emulated | `4000` |
| expected_insns | `1204` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb0298e54db681183` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2337 |
| raw mem_writes | 5567 |
| stmts after lifting | 5256 |
| constant-only writes before fold | 3193 |
| constant-only writes after fold  | 3193 |
| byte-stores coalesced | 296 |
| stmts killed by DCE | 2471 |
| CSE duplicate RHS avoided | 125 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.91 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x1076e07c237d7c81
   rdx = 0x4
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0xb0298e54db681185
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2247), 0x1)
    t2 = concat(extract<63:8>(v2247), 0x9)
    t3 = (v4208 - v3987)
    t4 = (v4218 - v4153)
    t5 = (v4228 + v4220)
    t6 = concat(extract<63:8>(v4220), 0x0)
    t7 = concat(extract<63:8>(v4220), 0x1)
    t8 = (v4153 + v3987)
    t9 = (v4253 + v4249)
   t10 = (v4282 - v4275)
   t11 = (v4292 + v4284)
   t12 = (v4275 + v3987)
   t13 = (v4306 + v4302)
   t14 = (v4210 - v4350)
   t15 = (v4382 + v4374)
   t16 = (v4392 + v3987)
   t17 = (v4396 + v4350)
   t18 = (v5172 - v5174)
   t19 = (v5176 - v5165)
   t20 = (v5153 + v5184)
   t21 = (v5202 + v5184)
   t22 = (v5209 - v5219)
   t23 = (v5231 + v5223)
   t24 = (v5219 + v5165)
   t25 = (v5255 - v5241)
   t26 = (v5257 - v5174)
   t27 = (v5267 - v5251)
   t28 = (v5285 + v5283)
   t29 = (v5241 + v5265)
   t30 = (v5295 + v5251)
   t31 = (v5596 ^ v5592)
   t32 = (v5598 * v5592)
   t33 = (v5609 >> 0x3c)
   t34 = (v5618 >> 0x20)
   t35 = (v5620 >> (zext<64>(extract<7:0>(v5611)) & 0x3f))
   t36 = (v5627 ^ v5605)
   t37 = (v5642 * v5592)
   t38 = (v5655 ^ v5653)
   t39 = (v5657 * v5653)
   t40 = (v5668 >> 0x3c)
   t41 = (v5677 >> 0x20)
   t42 = (v5679 >> (zext<64>(extract<7:0>(v5670)) & 0x3f))
   t43 = (v5686 ^ v5664)
   t44 = (v5693 * v5653)
   t45 = (v5649 ^ v5700)
   t46 = (v5711 + v5704)
   t47 = (v5723 ^ v5721)
   t48 = (v5725 * v5721)
   t49 = (v5736 >> 0x3c)
   t50 = (v5745 >> 0x20)
   t51 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
   t52 = (v5754 ^ v5732)
   t53 = (v5761 * v5721)
   t54 = (v5768 ^ v5700)
   t55 = (v5781 ^ v5779)
   t56 = (v5783 * v5779)
   t57 = (v5794 >> 0x3c)
   t58 = (v5803 >> 0x20)
   t59 = (v5805 >> (zext<64>(extract<7:0>(v5796)) & 0x3f))
   t60 = (v5819 ^ v5772)
   t61 = (v5812 ^ v5790)
   t62 = (v5828 * v5779)
   t63 = (v5835 ^ v5700)
   t64 = (v5846 ^ v5839)
   t65 = (v5848 | v5821)
   t66 = concat(0x0, ((v5884 == 1) ? 0x1 : 0x0))
   t67 = (v5890 ^ v5888)
   t68 = (v5892 * v5888)
   t69 = (v5903 >> 0x3c)
   t70 = (v5912 >> 0x20)
   t71 = (v5914 >> (zext<64>(extract<7:0>(v5905)) & 0x3f))
   t72 = (v5921 ^ v5899)
   t73 = (v5928 * v5888)
   t74 = (v5935 ^ v5700)
   t75 = concat(0x0, ((v5961 == 1) ? 0x1 : 0x0))
   t76 = zext<?>(v6015)
   t77 = (v5713 * v6016)
   t78 = (v6192 - v6179)
   t79 = (v6204 + v6179)
   t80 = (v6395 - v6387)
   t81 = (v6405 + v6397)
   t82 = (v6627 - v6461)
   t83 = (v6824 - v6461)
   t84 = (v6826 - v6650)
   t85 = (v6842 + v6834)
   t86 = (v6963 + v6461)
   t87 = (v6939 - v6461)
   t88 = (v6973 - v6650)
   t89 = (v6997 - v6965)
   t90 = (v7034 + v7026)
   t91 = (v6965 + v3287)
   t92 = (v7060 + v7052)
   t93 = (v7104 * v7106)
   t94 = zext<?>(v7112)
   t95 = (v7106 - v7113)
   t96 = (v7108 - v7113)
   t97 = (v7131 - v7127)
   t98 = (v7115 - v7127)
   t99 = (v7127 + v7113)
  t100 = (v7243 + v7180)
  t101 = (v7259 & v7255)
  t102 = (v7261 + v7261)
  t103 = (v7255 + v7257)
  t104 = (v7276 - v7268)
  t105 = (v7296 & v7294)
  t106 = (v7284 & v7294)
  t107 = (v7312 >> 0x26)
  t108 = (v7321 >> 0x25)
  t109 = zext<?>(v7330)
  t110 = (v7286 & v7294)
  t111 = concat(0x0, (((~(v7354) & ~(v7358)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v7362)
  t113 = zext<?>(v7391)
  t114 = zext<?>(v7411)
  t115 = zext<?>(v7420)
  t116 = (v7421 << 0x26)
  t117 = (v7429 | v7338)
  t118 = (v7443 - v7436)
  t119 = (v7461 - v7436)
  t120 = (v7463 - v7457)
  t121 = (v7445 - v7457)
  t122 = (v7457 + v7436)
  t123 = (v7501 + v7525)
  t124 = (v7517 - v7525)
  t125 = (v7838 * v7840)
  t126 = (v7842 + v7848)
  t127 = (v7856 - v7834)
  t128 = (v7872 + v7848)
  t129 = (v7874 - v7834)
  t130 = (v7848 + v7840)
  t131 = (v7890 - v7834)
  t132 = (v7926 - v7942)
  t133 = (v7934 + v7942)
  t134 = (v7962 + v7954)
  t135 = -(v7436)
  t136 = (v8009 - v7436)
  t137 = (v8005 + v7436)
  t138 = (v8011 - v8005)
  t139 = (v8038 + v8019)
  t140 = (v8083 + v3378)
  t141 = (v8101 - v8109)
  t142 = (v8166 - v8168)
  t143 = (v8202 - v7840)
  t144 = (v8227 * v6016)
  t145 = (v8233 + v8229)
  t146 = (v8251 - v8168)
  t147 = (v8247 + v8168)
  t148 = (v8253 - v8247)
  t149 = (v8170 - v8247)
  t150 = (v8229 - v8243)
  t151 = (v8311 + v8303)
  t152 = (v8331 + v8357)
  t153 = (v8347 - v8357)
  t154 = concat(extract<63:8>(v8263), 0x0)
  t155 = concat(extract<63:8>(v8263), 0x8)
  t156 = (v8418 * v8420)
  t157 = (v8420 - v8402)
  t158 = (v8426 + v8434)
  t159 = (v8466 - v8402)
  t160 = (v8474 + v8434)
  t161 = (v8614 - v8616)
  t162 = (v8616 + v8626)
  t163 = (v8618 - v8626)
  t164 = (v8644 + v8628)
  t165 = (v8850 * v6016)
  t166 = (v8864 + v8856)
  t167 = (v8856 - v8874)
  t168 = (v8886 + v8878)
  t169 = (v8908 + v8900)
  t170 = (v8852 + v3326)
  t171 = (v8922 + v8243)
  t172 = (v8938 + v8874)
  t173 = (v8970 + v8962)
  t174 = (v8972 + v7085)
  t175 = (v9206 * v9204)
  t176 = (v9212 >> 0x20)
  t177 = (v9221 >> 0x3c)
  t178 = (v9214 >> (zext<64>(extract<7:0>(v9223)) & 0x3f))
  t179 = concat(extract<63:8>(v9467), 0x1)
  t180 = concat(extract<63:8>(v9467), 0x6b)
  t181 = (v11428 - v11207)
  t182 = (v11438 - v11373)
  t183 = (v11448 + v11440)
  t184 = concat(extract<63:8>(v11440), 0x0)
  t185 = (v11373 + v11207)
  t186 = (v11502 - v11495)
  t187 = (v11512 + v11504)
  t188 = (v11495 + v11207)
  t189 = (v11430 - v11570)
  t190 = (v11602 + v11594)
  t191 = (v11616 + v11570)
  t192 = (v12392 - v12394)
  t193 = (v12396 - v12385)
  t194 = (v12373 + v12404)
  t195 = (v12422 + v12404)
  t196 = (v12429 - v12439)
  t197 = (v12451 + v12443)
  t198 = (v12439 + v12385)
  t199 = (v12475 - v12461)
  t200 = (v12477 - v12394)
  t201 = (v12505 + v12503)
  t202 = (v12461 + v12485)
  t203 = (v12816 ^ v12812)
  t204 = (v12818 * v12812)
  t205 = (v12829 >> 0x3c)
  t206 = (v12838 >> 0x20)
  t207 = (v12840 >> (zext<64>(extract<7:0>(v12831)) & 0x3f))
  t208 = (v12847 ^ v12825)
  t209 = (v12862 * v12812)
  t210 = (v12875 ^ v12873)
  t211 = (v12877 * v12873)
  t212 = (v12888 >> 0x3c)
  t213 = (v12897 >> 0x20)
  t214 = (v12899 >> (zext<64>(extract<7:0>(v12890)) & 0x3f))
  t215 = (v12906 ^ v12884)
  t216 = (v12913 * v12873)
  t217 = (v12869 ^ v12920)
  t218 = (v12931 + v12924)
  t219 = (v12943 ^ v12941)
  t220 = (v12945 * v12941)
  t221 = (v12956 >> 0x3c)
  t222 = (v12965 >> 0x20)
  t223 = (v12967 >> (zext<64>(extract<7:0>(v12958)) & 0x3f))
  t224 = (v12974 ^ v12952)
  t225 = (v12981 * v12941)
  t226 = (v12988 ^ v12920)
  t227 = (v13001 ^ v12999)
  t228 = (v13003 * v12999)
  t229 = (v13014 >> 0x3c)
  t230 = (v13023 >> 0x20)
  t231 = (v13025 >> (zext<64>(extract<7:0>(v13016)) & 0x3f))
  t232 = (v13039 ^ v12992)
  t233 = (v13032 ^ v13010)
  t234 = (v13048 * v12999)
  t235 = (v13055 ^ v12920)
  t236 = (v13066 ^ v13059)
  t237 = (v13068 | v13041)
  t238 = concat(0x0, ((v13104 == 1) ? 0x1 : 0x0))
  t239 = (v13110 ^ v13108)
  t240 = (v13112 * v13108)
  t241 = (v13123 >> 0x3c)
  t242 = (v13132 >> 0x20)
  t243 = (v13134 >> (zext<64>(extract<7:0>(v13125)) & 0x3f))
  t244 = (v13141 ^ v13119)
  t245 = (v13148 * v13108)
  t246 = (v13155 ^ v12920)
  t247 = concat(0x0, ((v13181 == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v13235)
  t249 = (v12933 * v13236)
  t250 = (v13412 - v13399)
  t251 = (v13424 + v13399)
  t252 = (v13615 - v13607)
  t253 = (v13625 + v13617)
  t254 = (v13847 - v13681)
  t255 = (v14044 - v13681)
  t256 = (v14062 + v14054)
  t257 = (v14159 - v13681)
  t258 = (v14217 - v14185)
  t259 = (v14254 + v14246)
  t260 = (v14185 + v10507)
  t261 = (v14280 + v14272)
  t262 = (v14324 * v14326)
  t263 = zext<?>(v14332)
  t264 = (v14326 - v14333)
  t265 = (v14328 - v14333)
  t266 = (v14351 - v14347)
  t267 = (v14335 - v14347)
  t268 = (v14347 + v14333)
  t269 = (v14658 - v14651)
  t270 = (v14676 - v14651)
  t271 = (v14678 - v14672)
  t272 = (v14660 - v14672)
  t273 = (v14672 + v14651)
  t274 = (v15087 + v15063)
  t275 = (v15089 - v15049)
  t276 = (v15224 - v14651)
  t277 = (v15226 - v15220)
  t278 = (v15298 + v10598)
  t279 = (v15316 - v15324)
  t280 = (v15381 - v15383)
  t281 = (v15442 * v13236)
  t282 = (v15448 + v15444)
  t283 = (v15466 - v15383)
  t284 = (v15462 + v15383)
  t285 = (v15468 - v15462)
  t286 = (v15385 - v15462)
  t287 = (v15444 - v15458)
  t288 = (v15526 + v15518)
  t289 = concat(extract<63:8>(v15478), 0x1)
  t290 = concat(extract<63:8>(v15478), 0x6b)
  t291 = (v15829 - v15831)
  t292 = (v15833 - v15841)
  t293 = (v16065 * v13236)
  t294 = (v16079 + v16071)
  t295 = (v16101 + v16093)
  t296 = (v16123 + v16115)
  t297 = (v16067 + v10546)
  t298 = (v16137 + v15458)
  t299 = (v16185 + v16177)
  t300 = (v16187 + v14305)
  t301 = (v16421 * v16419)
  t302 = (v16427 >> 0x20)
  t303 = (v16436 >> 0x3c)
  t304 = (v16429 >> (zext<64>(extract<7:0>(v16438)) & 0x3f))
  t305 = (v16423 ^ v16445)
  t306 = (v16483 * v16419)
  t307 = (v16490 ^ v16257)
  t308 = (v16545 * v16494)
  t309 = (v16551 ^ v16547)
  t310 = zext<?>(v16573)
  t311 = (v16583 * v16494)
  t312 = (v16589 ^ v16585)
  t313 = (((~(v16638) & ~(v16642)) == 1) ? v16591 : v16634)
  t314 = (v16646 * v16494)
  t315 = (v16652 ^ v16257)
  t316 = (v16665 ^ v16648)
  t317 = (v16679 * v16494)
  t318 = (v16685 - v16681)
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2054)
  t362 = extract<55:48>(v2054)
  t363 = extract<47:40>(v2054)
  t364 = extract<39:32>(v2054)
  t365 = extract<31:24>(v2054)
  t366 = extract<23:16>(v2054)
  t367 = extract<15:8>(v2054)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2247)
  t376 = extract<55:48>(v2247)
  t377 = extract<47:40>(v2247)
  t378 = extract<39:32>(v2247)
  t379 = extract<31:24>(v2247)
  t380 = extract<23:16>(v2247)
  t381 = extract<15:8>(v2247)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2053)
  t390 = extract<55:48>(v2053)
  t391 = extract<47:40>(v2053)
  t392 = extract<39:32>(v2053)
  t393 = extract<31:24>(v2053)
  t394 = extract<23:16>(v2053)
  t395 = extract<15:8>(v2053)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v3300)
  t404 = extract<55:48>(v3300)
  t405 = extract<47:40>(v3300)
  t406 = extract<39:32>(v3300)
  t407 = extract<31:24>(v3300)
  t408 = extract<23:16>(v3300)
  t409 = extract<15:8>(v3300)
  t410 = extract<63:56>(v3313)
  t411 = extract<55:48>(v3313)
  t412 = extract<47:40>(v3313)
  t413 = extract<39:32>(v3313)
  t414 = extract<31:24>(v3313)
  t415 = extract<23:16>(v3313)
  t416 = extract<15:8>(v3313)
  t417 = extract<63:56>(v3339)
  t418 = extract<55:48>(v3339)
  t419 = extract<47:40>(v3339)
  t420 = extract<39:32>(v3339)
  t421 = extract<31:24>(v3339)
  t422 = extract<23:16>(v3339)
  t423 = extract<15:8>(v3339)
  t424 = extract<63:56>(v3352)
  t425 = extract<55:48>(v3352)
  t426 = extract<47:40>(v3352)
  t427 = extract<39:32>(v3352)
  t428 = extract<31:24>(v3352)
  t429 = extract<23:16>(v3352)
  t430 = extract<15:8>(v3352)
  t431 = extract<63:56>(v3365)
  t432 = extract<55:48>(v3365)
  t433 = extract<47:40>(v3365)
  t434 = extract<39:32>(v3365)
  t435 = extract<31:24>(v3365)
  t436 = extract<23:16>(v3365)
  t437 = extract<15:8>(v3365)
  t438 = extract<63:56>(v3378)
  t439 = extract<55:48>(v3378)
  t440 = extract<47:40>(v3378)
  t441 = extract<39:32>(v3378)
  t442 = extract<31:24>(v3378)
  t443 = extract<23:16>(v3378)
  t444 = extract<15:8>(v3378)
  t445 = extract<63:56>(v3391)
  t446 = extract<55:48>(v3391)
  t447 = extract<47:40>(v3391)
  t448 = extract<39:32>(v3391)
  t449 = extract<31:24>(v3391)
  t450 = extract<23:16>(v3391)
  t451 = extract<15:8>(v3391)
  t452 = extract<63:56>(v3404)
  t453 = extract<55:48>(v3404)
  t454 = extract<47:40>(v3404)
  t455 = extract<39:32>(v3404)
  t456 = extract<31:24>(v3404)
  t457 = extract<23:16>(v3404)
  t458 = extract<15:8>(v3404)
  t459 = extract<63:56>(v3430)
  t460 = extract<55:48>(v3430)
  t461 = extract<47:40>(v3430)
  t462 = extract<39:32>(v3430)
  t463 = extract<31:24>(v3430)
  t464 = extract<23:16>(v3430)
  t465 = extract<15:8>(v3430)
  t466 = extract<63:56>(v3443)
  t467 = extract<55:48>(v3443)
  t468 = extract<47:40>(v3443)
  t469 = extract<39:32>(v3443)
  t470 = extract<31:24>(v3443)
  t471 = extract<23:16>(v3443)
  t472 = extract<15:8>(v3443)
  t473 = extract<63:56>(v3456)
  t474 = extract<55:48>(v3456)
  t475 = extract<47:40>(v3456)
  t476 = extract<39:32>(v3456)
  t477 = extract<31:24>(v3456)
  t478 = extract<23:16>(v3456)
  t479 = extract<15:8>(v3456)
  t480 = extract<63:56>(v3923)
  t481 = extract<55:48>(v3923)
  t482 = extract<47:40>(v3923)
  t483 = extract<39:32>(v3923)
  t484 = extract<31:24>(v3923)
  t485 = extract<23:16>(v3923)
  t486 = extract<15:8>(v3923)
  t487 = extract<63:56>(v3987)
  t488 = extract<55:48>(v3987)
  t489 = extract<47:40>(v3987)
  t490 = extract<39:32>(v3987)
  t491 = extract<31:24>(v3987)
  t492 = extract<23:16>(v3987)
  t493 = extract<15:8>(v3987)
  t494 = extract<63:56>(v4051)
  t495 = extract<55:48>(v4051)
  t496 = extract<47:40>(v4051)
  t497 = extract<39:32>(v4051)
  t498 = extract<31:24>(v4051)
  t499 = extract<23:16>(v4051)
  t500 = extract<15:8>(v4051)
  t501 = extract<63:56>(v5530)
  t502 = extract<55:48>(v5530)
  t503 = extract<47:40>(v5530)
  t504 = extract<39:32>(v5530)
  t505 = extract<31:24>(v5530)
  t506 = extract<23:16>(v5530)
  t507 = extract<15:8>(v5530)
  t508 = (v5939 - v5946)
  t509 = (extract<31:0>(v5965) & extract<31:0>(v5886))
  t510 = extract<63:56>(v6016)
  t511 = extract<55:48>(v6016)
  t512 = extract<47:40>(v6016)
  t513 = extract<39:32>(v6016)
  t514 = extract<31:24>(v6015)
  t515 = extract<23:16>(v6015)
  t516 = extract<15:8>(v6015)
  t517 = extract<63:56>(v7085)
  t518 = extract<55:48>(v7085)
  t519 = extract<47:40>(v7085)
  t520 = extract<39:32>(v7085)
  t521 = extract<31:24>(v7085)
  t522 = extract<23:16>(v7085)
  t523 = extract<15:8>(v7085)
  t524 = extract<31:0>(v3339)
  t525 = extract<63:56>(v7113)
  t526 = extract<55:48>(v7113)
  t527 = extract<47:40>(v7113)
  t528 = extract<39:32>(v7113)
  t529 = (extract<31:0>(v7323) & 0x3050e50)
  t530 = (v7338 - v7305)
  t531 = (extract<31:0>(v7360) | v7330)
  t532 = (v7305 - v7298)
  t533 = (extract<31:0>(v7314) + zext<?>(v7372))
  t534 = extract<63:56>(v7247)
  t535 = extract<55:48>(v7247)
  t536 = extract<47:40>(v7247)
  t537 = extract<39:32>(v7247)
  t538 = extract<31:24>(v7247)
  t539 = extract<23:16>(v7247)
  t540 = extract<15:8>(v7247)
  t541 = (v7391 - v7362)
  t542 = (v7411 + 0x3828728)
  t543 = extract<63:56>(v7551)
  t544 = extract<55:48>(v7551)
  t545 = extract<47:40>(v7551)
  t546 = extract<39:32>(v7551)
  t547 = extract<31:24>(v7551)
  t548 = extract<23:16>(v7551)
  t549 = extract<15:8>(v7551)
  t550 = extract<63:56>(v7976)
  t551 = extract<55:48>(v7976)
  t552 = extract<47:40>(v7976)
  t553 = extract<39:32>(v7976)
  t554 = extract<31:24>(v7976)
  t555 = extract<23:16>(v7976)
  t556 = extract<15:8>(v7976)
  t557 = extract<63:56>(v8053)
  t558 = extract<55:48>(v8053)
  t559 = extract<47:40>(v8053)
  t560 = extract<39:32>(v8053)
  t561 = extract<31:24>(v8053)
  t562 = extract<23:16>(v8053)
  t563 = extract<15:8>(v8053)
  t564 = extract<63:56>(v8145)
  t565 = extract<55:48>(v8145)
  t566 = extract<47:40>(v8145)
  t567 = extract<39:32>(v8145)
  t568 = extract<31:24>(v8145)
  t569 = extract<23:16>(v8145)
  t570 = extract<15:8>(v8145)
  t571 = extract<63:56>(v8212)
  t572 = extract<55:48>(v8212)
  t573 = extract<47:40>(v8212)
  t574 = extract<39:32>(v8212)
  t575 = extract<31:24>(v8212)
  t576 = extract<23:16>(v8212)
  t577 = extract<15:8>(v8212)
  t578 = extract<63:56>(v8381)
  t579 = extract<55:48>(v8381)
  t580 = extract<47:40>(v8381)
  t581 = extract<39:32>(v8381)
  t582 = extract<31:24>(v8381)
  t583 = extract<23:16>(v8381)
  t584 = extract<15:8>(v8381)
  t585 = extract<63:56>(v8648)
  t586 = extract<55:48>(v8648)
  t587 = extract<47:40>(v8648)
  t588 = extract<39:32>(v8648)
  t589 = extract<31:24>(v8648)
  t590 = extract<23:16>(v8648)
  t591 = extract<15:8>(v8648)
  t592 = extract<63:56>(v9036)
  t593 = extract<55:48>(v9036)
  t594 = extract<47:40>(v9036)
  t595 = extract<39:32>(v9036)
  t596 = extract<31:24>(v9036)
  t597 = extract<23:16>(v9036)
  t598 = extract<15:8>(v9036)
  t599 = extract<63:56>(v9040)
  t600 = extract<55:48>(v9040)
  t601 = extract<47:40>(v9040)
  t602 = extract<39:32>(v9040)
  t603 = extract<31:24>(v9040)
  t604 = extract<23:16>(v9040)
  t605 = extract<15:8>(v9040)
  t606 = extract<63:56>(v9060)
  t607 = extract<55:48>(v9060)
  t608 = extract<47:40>(v9060)
  t609 = extract<39:32>(v9060)
  t610 = extract<31:24>(v9060)
  t611 = extract<23:16>(v9060)
  t612 = extract<15:8>(v9060)
  t613 = extract<63:56>(v9014)
  t614 = extract<55:48>(v9014)
  t615 = extract<47:40>(v9014)
  t616 = extract<39:32>(v9014)
  t617 = extract<31:24>(v9014)
  t618 = extract<23:16>(v9014)
  t619 = extract<15:8>(v9014)
  t620 = extract<63:56>(v9070)
  t621 = extract<55:48>(v9070)
  t622 = extract<47:40>(v9070)
  t623 = extract<39:32>(v9070)
  t624 = extract<31:24>(v9070)
  t625 = extract<23:16>(v9070)
  t626 = extract<15:8>(v9070)
  t627 = extract<63:56>(v9048)
  t628 = extract<55:48>(v9048)
  t629 = extract<47:40>(v9048)
  t630 = extract<39:32>(v9048)
  t631 = extract<31:24>(v9048)
  t632 = extract<23:16>(v9048)
  t633 = extract<15:8>(v9048)
  t634 = extract<63:56>(v9260)
  t635 = extract<55:48>(v9260)
  t636 = extract<47:40>(v9260)
  t637 = extract<39:32>(v9260)
  t638 = extract<31:24>(v9260)
  t639 = extract<23:16>(v9260)
  t640 = extract<15:8>(v9260)
  t641 = extract<63:56>(v9230)
  t642 = extract<55:48>(v9230)
  t643 = extract<47:40>(v9230)
  t644 = extract<39:32>(v9230)
  t645 = extract<31:24>(v9230)
  t646 = extract<23:16>(v9230)
  t647 = extract<15:8>(v9230)
  t648 = extract<63:56>(v9254)
  t649 = extract<55:48>(v9254)
  t650 = extract<47:40>(v9254)
  t651 = extract<39:32>(v9254)
  t652 = extract<31:24>(v9254)
  t653 = extract<23:16>(v9254)
  t654 = extract<15:8>(v9254)
  t655 = extract<63:56>(v9223)
  t656 = extract<55:48>(v9223)
  t657 = extract<47:40>(v9223)
  t658 = extract<39:32>(v9223)
  t659 = extract<31:24>(v9223)
  t660 = extract<23:16>(v9223)
  t661 = extract<15:8>(v9223)
  t662 = extract<63:56>(v9275)
  t663 = extract<55:48>(v9275)
  t664 = extract<47:40>(v9275)
  t665 = extract<39:32>(v9275)
  t666 = extract<31:24>(v9275)
  t667 = extract<23:16>(v9275)
  t668 = extract<15:8>(v9275)
  t669 = extract<63:56>(v9272)
  t670 = extract<55:48>(v9272)
  t671 = extract<47:40>(v9272)
  t672 = extract<39:32>(v9272)
  t673 = extract<31:24>(v9272)
  t674 = extract<23:16>(v9272)
  t675 = extract<15:8>(v9272)
  t676 = extract<63:56>(v9042)
  t677 = extract<55:48>(v9042)
  t678 = extract<47:40>(v9042)
  t679 = extract<39:32>(v9042)
  t680 = extract<31:24>(v9042)
  t681 = extract<23:16>(v9042)
  t682 = extract<15:8>(v9042)
  t683 = extract<63:56>(v9467)
  t684 = extract<55:48>(v9467)
  t685 = extract<47:40>(v9467)
  t686 = extract<39:32>(v9467)
  t687 = extract<31:24>(v9467)
  t688 = extract<23:16>(v9467)
  t689 = extract<15:8>(v9467)
  t690 = extract<63:56>(v9269)
  t691 = extract<55:48>(v9269)
  t692 = extract<47:40>(v9269)
  t693 = extract<39:32>(v9269)
  t694 = extract<31:24>(v9269)
  t695 = extract<23:16>(v9269)
  t696 = extract<15:8>(v9269)
  t697 = extract<63:56>(v9257)
  t698 = extract<55:48>(v9257)
  t699 = extract<47:40>(v9257)
  t700 = extract<39:32>(v9257)
  t701 = extract<31:24>(v9257)
  t702 = extract<23:16>(v9257)
  t703 = extract<15:8>(v9257)
  t704 = extract<63:56>(v10520)
  t705 = extract<55:48>(v10520)
  t706 = extract<47:40>(v10520)
  t707 = extract<39:32>(v10520)
  t708 = extract<31:24>(v10520)
  t709 = extract<23:16>(v10520)
  t710 = extract<15:8>(v10520)
  t711 = extract<63:56>(v10533)
  t712 = extract<55:48>(v10533)
  t713 = extract<47:40>(v10533)
  t714 = extract<39:32>(v10533)
  t715 = extract<31:24>(v10533)
  t716 = extract<23:16>(v10533)
  t717 = extract<15:8>(v10533)
  t718 = extract<63:56>(v10559)
  t719 = extract<55:48>(v10559)
  t720 = extract<47:40>(v10559)
  t721 = extract<39:32>(v10559)
  t722 = extract<31:24>(v10559)
  t723 = extract<23:16>(v10559)
  t724 = extract<15:8>(v10559)
  t725 = extract<63:56>(v10585)
  t726 = extract<55:48>(v10585)
  t727 = extract<47:40>(v10585)
  t728 = extract<39:32>(v10585)
  t729 = extract<31:24>(v10585)
  t730 = extract<23:16>(v10585)
  t731 = extract<15:8>(v10585)
  t732 = extract<63:56>(v10598)
  t733 = extract<55:48>(v10598)
  t734 = extract<47:40>(v10598)
  t735 = extract<39:32>(v10598)
  t736 = extract<31:24>(v10598)
  t737 = extract<23:16>(v10598)
  t738 = extract<15:8>(v10598)
  t739 = extract<63:56>(v10611)
  t740 = extract<55:48>(v10611)
  t741 = extract<47:40>(v10611)
  t742 = extract<39:32>(v10611)
  t743 = extract<31:24>(v10611)
  t744 = extract<23:16>(v10611)
  t745 = extract<15:8>(v10611)
  t746 = extract<63:56>(v10624)
  t747 = extract<55:48>(v10624)
  t748 = extract<47:40>(v10624)
  t749 = extract<39:32>(v10624)
  t750 = extract<31:24>(v10624)
  t751 = extract<23:16>(v10624)
  t752 = extract<15:8>(v10624)
  t753 = extract<63:56>(v10663)
  t754 = extract<55:48>(v10663)
  t755 = extract<47:40>(v10663)
  t756 = extract<39:32>(v10663)
  t757 = extract<31:24>(v10663)
  t758 = extract<23:16>(v10663)
  t759 = extract<15:8>(v10663)
  t760 = extract<63:56>(v10676)
  t761 = extract<55:48>(v10676)
  t762 = extract<47:40>(v10676)
  t763 = extract<39:32>(v10676)
  t764 = extract<31:24>(v10676)
  t765 = extract<23:16>(v10676)
  t766 = extract<15:8>(v10676)
  t767 = extract<63:56>(v11143)
  t768 = extract<55:48>(v11143)
  t769 = extract<47:40>(v11143)
  t770 = extract<39:32>(v11143)
  t771 = extract<31:24>(v11143)
  t772 = extract<23:16>(v11143)
  t773 = extract<15:8>(v11143)
  t774 = extract<63:56>(v11207)
  t775 = extract<55:48>(v11207)
  t776 = extract<47:40>(v11207)
  t777 = extract<39:32>(v11207)
  t778 = extract<31:24>(v11207)
  t779 = extract<23:16>(v11207)
  t780 = extract<15:8>(v11207)
  t781 = extract<63:56>(v11271)
  t782 = extract<55:48>(v11271)
  t783 = extract<47:40>(v11271)
  t784 = extract<39:32>(v11271)
  t785 = extract<31:24>(v11271)
  t786 = extract<23:16>(v11271)
  t787 = extract<15:8>(v11271)
  t788 = (v13159 - v13166)
  t789 = (extract<31:0>(v13185) & extract<31:0>(v13106))
  t790 = extract<63:56>(v13236)
  t791 = extract<55:48>(v13236)
  t792 = extract<47:40>(v13236)
  t793 = extract<39:32>(v13236)
  t794 = extract<31:24>(v13235)
  t795 = extract<23:16>(v13235)
  t796 = extract<15:8>(v13235)
  t797 = extract<63:56>(v14305)
  t798 = extract<55:48>(v14305)
  t799 = extract<47:40>(v14305)
  t800 = extract<39:32>(v14305)
  t801 = extract<31:24>(v14305)
  t802 = extract<23:16>(v14305)
  t803 = extract<15:8>(v14305)
  t804 = extract<31:0>(v10559)
  t805 = extract<63:56>(v14333)
  t806 = extract<55:48>(v14333)
  t807 = extract<47:40>(v14333)
  t808 = extract<39:32>(v14333)
  t809 = extract<63:56>(v14467)
  t810 = extract<55:48>(v14467)
  t811 = extract<47:40>(v14467)
  t812 = extract<39:32>(v14467)
  t813 = extract<31:24>(v14467)
  t814 = extract<23:16>(v14467)
  t815 = extract<15:8>(v14467)
  t816 = extract<63:56>(v14766)
  t817 = extract<55:48>(v14766)
  t818 = extract<47:40>(v14766)
  t819 = extract<39:32>(v14766)
  t820 = extract<31:24>(v14766)
  t821 = extract<23:16>(v14766)
  t822 = extract<15:8>(v14766)
  t823 = extract<63:56>(v15596)
  t824 = extract<55:48>(v15596)
  t825 = extract<47:40>(v15596)
  t826 = extract<39:32>(v15596)
  t827 = extract<31:24>(v15596)
  t828 = extract<23:16>(v15596)
  t829 = extract<15:8>(v15596)
  t830 = extract<63:56>(v16275)
  t831 = extract<55:48>(v16275)
  t832 = extract<47:40>(v16275)
  t833 = extract<39:32>(v16275)
  t834 = extract<31:24>(v16275)
  t835 = extract<23:16>(v16275)
  t836 = extract<15:8>(v16275)
  t837 = extract<63:56>(v16229)
  t838 = extract<55:48>(v16229)
  t839 = extract<47:40>(v16229)
  t840 = extract<39:32>(v16229)
  t841 = extract<31:24>(v16229)
  t842 = extract<23:16>(v16229)
  t843 = extract<15:8>(v16229)
  t844 = extract<63:56>(v16263)
  t845 = extract<55:48>(v16263)
  t846 = extract<47:40>(v16263)
  t847 = extract<39:32>(v16263)
  t848 = extract<31:24>(v16263)
  t849 = extract<23:16>(v16263)
  t850 = extract<15:8>(v16263)
  t851 = extract<63:56>(v16411)
  t852 = extract<55:48>(v16411)
  t853 = extract<47:40>(v16411)
  t854 = extract<39:32>(v16411)
  t855 = extract<31:24>(v16411)
  t856 = extract<23:16>(v16411)
  t857 = extract<15:8>(v16411)
  t858 = extract<31:0>(v16553)
  t859 = -(v16600)
  t860 = extract<63:56>(v16257)
  t861 = extract<55:48>(v16257)
  t862 = extract<47:40>(v16257)
  t863 = extract<39:32>(v16257)
  t864 = extract<31:24>(v16257)
  t865 = extract<23:16>(v16257)
  t866 = extract<15:8>(v16257)
  t867 = extract<7:0>(v16681)
  t868 = (0x2 * extract<7:0>(v16681))
  t869 = (0x3 * extract<7:0>(v16681))
  t870 = (0x4 * extract<7:0>(v16681))
  t871 = (0x5 * extract<7:0>(v16681))
  t872 = (0x6 * extract<7:0>(v16681))
  t873 = (0x7 * extract<7:0>(v16681))
  t874 = (0x8 * extract<7:0>(v16681))
  t875 = (0x9 * extract<7:0>(v16681))
  t876 = (0xa * extract<7:0>(v16681))
  t877 = (0xb * extract<7:0>(v16681))
  t878 = (0xc * extract<7:0>(v16681))
  t879 = (0xd * extract<7:0>(v16681))
  t880 = (0xe * extract<7:0>(v16681))
  t881 = (0xf * extract<7:0>(v16681))
  t882 = (0x10 * extract<7:0>(v16681))
  t883 = (0x11 * extract<7:0>(v16681))
  t884 = (0x12 * extract<7:0>(v16681))
  t885 = (0x13 * extract<7:0>(v16681))
  t886 = (0x14 * extract<7:0>(v16681))
  t887 = (0x15 * extract<7:0>(v16681))
  t888 = (0x16 * extract<7:0>(v16681))
  t889 = (0x17 * extract<7:0>(v16681))
  t890 = (0x18 * extract<7:0>(v16681))
  t891 = (0x19 * extract<7:0>(v16681))
  t892 = (0x1a * extract<7:0>(v16681))
  t893 = (0x1b * extract<7:0>(v16681))
  t894 = (0x1c * extract<7:0>(v16681))
  t895 = (0x1d * extract<7:0>(v16681))
  t896 = (0x1e * extract<7:0>(v16681))
  t897 = (0x1f * extract<7:0>(v16681))
  t898 = (0x20 * extract<7:0>(v16681))
  t899 = (0x21 * extract<7:0>(v16681))
  t900 = (0x22 * extract<7:0>(v16681))
  t901 = (0x23 * extract<7:0>(v16681))
  t902 = (0x24 * extract<7:0>(v16681))
  t903 = (0x25 * extract<7:0>(v16681))
  t904 = (0x26 * extract<7:0>(v16681))
  t905 = (0x27 * extract<7:0>(v16681))
  t906 = (0x28 * extract<7:0>(v16681))
  t907 = (0x29 * extract<7:0>(v16681))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180036afa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180c48373: mov rbp, rsp
    rbp = v2770;

    // 0x180c4837d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180c483b5: mov rsi, rcx
    rsi = v2834;

    // 0x180c483bc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180c483e6: imul rcx, rsi
    rcx = v2893;

    // 0x180c48406: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180c4841b: setb bl
    rbx = t1;

    // 0x180c48428: mov rdi, rcx
    rdi = v2951;

    // 0x180c4842b: mov rdx, rcx
    rdx = v2951;

    // 0x180c4842e: xor rdi, rsi
    rdi = v2965;

    // 0x180c48435: mov rcx, rdi
    rcx = v2978;

    // 0x180c4843c: mov rax, rdi
    rax = v2978;

    // 0x180c48457: mov rdi, rdx
    rdi = v2969;

    // 0x180c4845a: mov r10, rdx
    r10 = v2969;

    // 0x180c4845d: xor rdi, rsi
    rdi = v3018;

    // 0x180c48464: mov rcx, rdi
    rcx = v3031;

    // 0x180c4846b: mov rdx, rdi
    rdx = v3031;

    // 0x180c484ad: mov rsi, r10
    rsi = v3022;

    // 0x180c484b0: mov r15, r10
    r15 = v3022;

    // 0x180c484ba: xor rsi, rax
    rsi = v3119;

    // 0x180c484c1: mov rcx, rsi
    rcx = v3143;

    // 0x180c484c8: mov rdi, rsi
    rdi = v3143;

    // 0x180c484ff: mov rsi, r15
    rsi = v3123;

    // 0x180c48502: xor rsi, rax
    rsi = v3217;

    // 0x180c48509: mov rcx, rsi
    rcx = v3228;

    // 0x180c48510: mov rdi, rsi
    rdi = v3228;

    // 0x180c48517: shr rdi, cl
    rdi = v3243;

    // 0x180c4853a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180c48545: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c4854e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180c4855a: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180c48566: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180c48572: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180c48581: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x180c48590: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180c4859f: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180c485ae: mov rax, qword ptr [r12 + 0xf0]
    rax = v2247;

    // 0x180c485c6: mov r13, qword ptr [r12 + 0x120]
    r13 = v2058;

    // 0x180c485d5: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180c485e4: mov rax, qword ptr [r12 + 0x178]
    rax = v2057;

    // 0x180c48625: or bl, r11b
    rbx = t2;

    // 0x180c4863c: or rsi, rax
    rsi = v3521;

    // 0x180c48649: imul rax, rsi
    rax = v3560;

    // 0x180c48657: imul rdi, rsi
    rdi = v3566;

    // 0x180c48668: mov r8, rsi
    r8 = v3574;

    // 0x180c48693: mov r11, qword ptr [rbp - 0x20]
    r11 = v2864;

    // 0x180c48697: mov rsi, r11
    rsi = v3625;

    // 0x180c486aa: mov r10, qword ptr [rbp - 0x30]
    r10 = v2834;

    // 0x180c486ae: imul rdi, r10
    rdi = v3639;

    // 0x180c486b2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2849;

    // 0x180c486d7: mov rsi, r11
    rsi = v3625;

    // 0x180c486ea: imul rdi, r10
    rdi = v3705;

    // 0x180c4870f: mov rsi, r11
    rsi = v3625;

    // 0x180c48722: imul rdi, r10
    rdi = v3767;

    // 0x180c48736: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3417;

    // 0x180c4874b: mov rcx, r11
    rcx = v3625;

    // 0x180c4875e: imul rsi, r10
    rsi = v3831;

    // 0x180c48783: mov rcx, r11
    rcx = v3625;

    // 0x180c48796: imul rsi, r10
    rsi = v3893;

    // 0x180c487aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3300;

    // 0x180c487bf: mov rcx, r11
    rcx = v3625;

    // 0x180c487d2: imul rsi, r10
    rsi = v3957;

    // 0x180c487e6: mov r14, qword ptr [rbp - 0x58]
    r14 = v3456;

    // 0x180c487fb: mov rcx, r11
    rcx = v3625;

    // 0x180c4880e: imul rsi, r10
    rsi = v4021;

    // 0x180c48822: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3404;

    // 0x180c48837: mov rcx, r11
    rcx = v3625;

    // 0x180c4884a: imul rsi, r10
    rsi = v4085;

    // 0x180c48851: mov r10, rbx
    r10 = v3653;

    // 0x180c4889d: mov r8, r9
    r8 = v2792;

    // 0x180c488a3: mov rdx, rcx
    rdx = v4193;

    // 0x180c488b1: sub rax, r14
    rax = t3;

    // 0x180c488b4: mov rcx, rax
    rcx = v4210;

    // 0x180c488b7: sub rcx, rsi
    rcx = t4;

    // 0x180c488c4: add rdi, rcx
    rdi = t5;

    // 0x180c488c7: mov cl, byte ptr [rbp - 0x38]
    rcx = t6;

    // 0x180c488ca: or cl, dl
    rcx = t7;

    // 0x180c488d0: imul rdi, r9
    rdi = v4230;

    // 0x180c488d4: add rsi, r14
    rsi = t8;

    // 0x180c488d7: add rsi, rdi
    rsi = t9;

    // 0x180c488f4: mov rdx, rax
    rdx = v4210;

    // 0x180c488f7: sub rdx, rcx
    rdx = t10;

    // 0x180c48904: add rsi, rdx
    rsi = t11;

    // 0x180c48907: imul rsi, r9
    rsi = v4294;

    // 0x180c4890b: add rcx, r14
    rcx = t12;

    // 0x180c4890e: add rcx, rsi
    rcx = t13;

    // 0x180c4893a: mov r15, r9
    r15 = v4247;

    // 0x180c4893d: imul r15, rax
    r15 = v4210;

    // 0x180c48941: sub rax, rdx
    rax = t14;

    // 0x180c4894e: add rcx, rax
    rcx = t15;

    // 0x180c48951: imul rcx, r9
    rcx = v4384;

    // 0x180c48955: add rcx, r14
    rcx = t16;

    // 0x180c48958: add rcx, rdx
    rcx = t17;

    // 0x180c48976: mov rax, r11
    rax = v3625;

    // 0x180c48993: imul rcx, r9
    rcx = v4437;

    // 0x180c489a9: mov r8, rdi
    r8 = v4271;

    // 0x180c48a49: mov rax, qword ptr [rbp - 0x58]
    rax = v3456;

    // 0x180c48a6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2864;

    // 0x180c48a81: imul r15, r9
    r15 = v4816;

    // 0x180c48b41: mov r15, qword ptr [rbp - 0x50]
    r15 = v4191;

    // 0x180c48b48: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3404;

    // 0x180c48b4c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3326;

    // 0x180c48b53: sub rdx, rdi
    rdx = t18;

    // 0x180c48b56: sub rdx, rcx
    rdx = t19;

    // 0x180c48b59: add rax, rdx
    rax = t20;

    // 0x180c48b69: add rsi, rdx
    rsi = t21;

    // 0x180c48b6c: mov r12, qword ptr [rbp - 0x30]
    r12 = v2834;

    // 0x180c48b70: imul rax, r12
    rax = v5192;

    // 0x180c48b74: sub rsi, rax
    rsi = t22;

    // 0x180c48b81: add rdx, rsi
    rdx = t23;

    // 0x180c48b84: add rax, rcx
    rax = t24;

    // 0x180c48b87: mov r8, qword ptr [rbp - 0x18]
    r8 = v4193;

    // 0x180c48b8b: imul rdx, r8
    rdx = v5233;

    // 0x180c48b96: sub rcx, rax
    rcx = t25;

    // 0x180c48b99: mov rsi, rdi
    rsi = v5174;

    // 0x180c48b9c: sub rcx, rdi
    rcx = t26;

    // 0x180c48b9f: sub rcx, rdx
    rcx = t27;

    // 0x180c48ba2: mov rdi, rcx
    rdi = v5275;

    // 0x180c48baf: add rcx, rdi
    rcx = t28;

    // 0x180c48bb2: add rax, rsi
    rax = t29;

    // 0x180c48bb5: add rax, rdx
    rax = t30;

    // 0x180c48bb8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2938;

    // 0x180c48bc0: add rax, rcx
    rax = v5303;

    // 0x180c48c02: imul rax, r12
    rax = v5368;

    // 0x180c48c26: imul rdx, r8
    rdx = v5407;

    // 0x180c48c2a: mov r10, qword ptr [rbp - 0x20]
    r10 = v2864;

    // 0x180c48c2e: mov rcx, r10
    rcx = v5419;

    // 0x180c48c44: mov r14, qword ptr [rbp - 0x10]
    r14 = v2849;

    // 0x180c48c52: add rax, r8
    rax = v5459;

    // 0x180c48c5e: mov rdx, r9
    rdx = v5327;

    // 0x180c48c68: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3430;

    // 0x180c48c6f: sub rcx, rdx
    rcx = v5516;

    // 0x180c48c72: imul rcx, r12
    rcx = v5518;

    // 0x180c48c76: add rcx, rdx
    rcx = v5526;

    // 0x180c48c94: mov rcx, r10
    rcx = v5419;

    // 0x180c48caa: imul rax, r12
    rax = v5572;

    // 0x180c48cb8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3391;

    // 0x180c48cbf: mov r9, rsi
    r9 = v5594;

    // 0x180c48cc2: xor r9, r8
    r9 = t31;

    // 0x180c48cc5: imul r9, r8
    r9 = t32;

    // 0x180c48cc9: mov rcx, r9
    rcx = v5605;

    // 0x180c48ccc: shr rcx, 0x3c
    rcx = t33;

    // 0x180c48cd0: mov rdx, r9
    rdx = v5605;

    // 0x180c48cd3: shr rdx, 0x20
    rdx = t34;

    // 0x180c48cd7: shr rdx, cl
    rdx = t35;

    // 0x180c48cdd: xor rdx, r9
    rdx = t36;

    // 0x180c48ce0: imul rdx, r8
    rdx = t37;

    // 0x180c48cee: mov r9, rsi
    r9 = v5594;

    // 0x180c48cf1: xor r9, r8
    r9 = t38;

    // 0x180c48cf4: imul r9, r8
    r9 = t39;

    // 0x180c48cf8: mov rcx, r9
    rcx = v5664;

    // 0x180c48cfb: shr rcx, 0x3c
    rcx = t40;

    // 0x180c48cff: mov rax, r9
    rax = v5664;

    // 0x180c48d02: shr rax, 0x20
    rax = t41;

    // 0x180c48d06: shr rax, cl
    rax = t42;

    // 0x180c48d09: xor rax, r9
    rax = t43;

    // 0x180c48d0c: imul rax, r8
    rax = t44;

    // 0x180c48d10: xor rdx, rax
    rdx = t45;

    // 0x180c48d1d: add r14, rdx
    r14 = t46;

    // 0x180c48d2a: mov r8, rsi
    r8 = v5594;

    // 0x180c48d2d: xor r8, rdx
    r8 = t47;

    // 0x180c48d30: imul r8, rdx
    r8 = t48;

    // 0x180c48d34: mov rcx, r8
    rcx = v5732;

    // 0x180c48d37: shr rcx, 0x3c
    rcx = t49;

    // 0x180c48d3b: mov r9, r8
    r9 = v5732;

    // 0x180c48d3e: shr r9, 0x20
    r9 = t50;

    // 0x180c48d42: shr r9, cl
    r9 = t51;

    // 0x180c48d45: xor r9, r8
    r9 = t52;

    // 0x180c48d48: imul r9, rdx
    r9 = t53;

    // 0x180c48d4c: xor r9, rax
    r9 = t54;

    // 0x180c48d59: mov r8, rsi
    r8 = v5594;

    // 0x180c48d5c: xor r8, rdx
    r8 = t55;

    // 0x180c48d5f: imul r8, rdx
    r8 = t56;

    // 0x180c48d63: mov rcx, r8
    rcx = v5790;

    // 0x180c48d66: shr rcx, 0x3c
    rcx = t57;

    // 0x180c48d6a: mov r10, r8
    r10 = v5790;

    // 0x180c48d6d: shr r10, 0x20
    r10 = t58;

    // 0x180c48d71: shr r10, cl
    r10 = t59;

    // 0x180c48d7e: xor rcx, r9
    rcx = t60;

    // 0x180c48d81: xor r10, r8
    r10 = t61;

    // 0x180c48d84: imul r10, rdx
    r10 = t62;

    // 0x180c48d88: xor r10, rax
    r10 = t63;

    // 0x180c48d95: xor r8, r10
    r8 = t64;

    // 0x180c48da5: or r8, rcx
    r8 = t65;

    // 0x180c48da8: sete dl
    rdx = t66;

    // 0x180c48db5: mov r9, rsi
    r9 = v5594;

    // 0x180c48db8: xor r9, r8
    r9 = t67;

    // 0x180c48dbb: imul r9, r8
    r9 = t68;

    // 0x180c48dbf: mov rcx, r9
    rcx = v5899;

    // 0x180c48dc2: shr rcx, 0x3c
    rcx = t69;

    // 0x180c48dc6: mov rbx, r9
    rbx = v5899;

    // 0x180c48dc9: shr rbx, 0x20
    rbx = t70;

    // 0x180c48dcd: shr rbx, cl
    rbx = t71;

    // 0x180c48dd0: xor rbx, r9
    rbx = t72;

    // 0x180c48dd3: imul rbx, r8
    rbx = t73;

    // 0x180c48dd7: xor rbx, rax
    rbx = t74;

    // 0x180c48de9: sete cl
    rcx = t75;

    // 0x180c48dec: mov rsi, rcx
    rsi = v5963;

    // 0x180c48df9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4271;

    // 0x180c48dfd: mov r8, rdi
    r8 = v5969;

    // 0x180c48e00: xor r8, rax
    r8 = v5967;

    // 0x180c48e07: mov rcx, r8
    rcx = v5980;

    // 0x180c48e0e: mov r9, r8
    r9 = v5980;

    // 0x180c48e26: and esi, edx
    rsi = t76;

    // 0x180c48e3d: mov rdx, rdi
    rdx = v5969;

    // 0x180c48e40: xor rdx, rax
    rdx = v6045;

    // 0x180c48e47: mov rcx, rdx
    rcx = v6056;

    // 0x180c48e4e: mov r8, rdx
    r8 = v6056;

    // 0x180c48e6c: mov rdx, rdi
    rdx = v5969;

    // 0x180c48e6f: xor rdx, rax
    rdx = v6103;

    // 0x180c48e76: mov rcx, rdx
    rcx = v6114;

    // 0x180c48e7d: mov r10, rdx
    r10 = v6114;

    // 0x180c48eab: imul r14, rsi
    r14 = t77;

    // 0x180c48ebf: sub rax, r14
    rax = t78;

    // 0x180c48ec5: imul rax, rsi
    rax = v6194;

    // 0x180c48ec9: mov r11, rsi
    r11 = v6202;

    // 0x180c48edf: mov r10, rdi
    r10 = v5969;

    // 0x180c48ee2: xor r10, r8
    r10 = v6226;

    // 0x180c48ee9: mov rcx, r10
    rcx = v6237;

    // 0x180c48ef0: mov rbx, r10
    rbx = v6237;

    // 0x180c48f1f: mov r10, rsi
    r10 = v6300;

    // 0x180c48f30: xor rdi, rdx
    rdi = v6320;

    // 0x180c48f37: mov rcx, rdi
    rcx = v6329;

    // 0x180c48f3e: mov rsi, rdi
    rsi = v6329;

    // 0x180c48f56: add rax, r14
    rax = t79;

    // 0x180c48f59: mov rcx, rsi
    rcx = v6369;

    // 0x180c48f5c: sub rcx, rax
    rcx = t80;

    // 0x180c48f69: add rbx, rcx
    rbx = t81;

    // 0x180c48f76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3022;

    // 0x180c48f7d: mov r9, rsi
    r9 = v6417;

    // 0x180c48f80: xor r9, r8
    r9 = v6415;

    // 0x180c48f87: mov rcx, r9
    rcx = v6428;

    // 0x180c48f8e: mov rdx, r9
    rdx = v6428;

    // 0x180c48f9c: add rbx, rax
    rbx = v6387;

    // 0x180c48fb0: mov r8, rsi
    r8 = v6417;

    // 0x180c48fb3: xor r8, rax
    r8 = v6480;

    // 0x180c48fba: mov rcx, r8
    rcx = v6491;

    // 0x180c48fc1: mov r10, r8
    r10 = v6491;

    // 0x180c48fdf: mov r8, rsi
    r8 = v6417;

    // 0x180c48fe2: mov rdi, rsi
    rdi = v6417;

    // 0x180c48fe5: xor r8, rax
    r8 = v6538;

    // 0x180c48fec: mov rcx, r8
    rcx = v6551;

    // 0x180c48ff3: mov r9, r8
    r9 = v6551;

    // 0x180c49024: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4193;

    // 0x180c49035: sub rax, rbx
    rax = t82;

    // 0x180c49040: imul rax, r8
    rax = v6629;

    // 0x180c49057: mov r9, rdi
    r9 = v6542;

    // 0x180c4905a: mov r12, rdi
    r12 = v6542;

    // 0x180c4905d: xor r9, r8
    r9 = v6670;

    // 0x180c49064: mov rcx, r9
    rcx = v6683;

    // 0x180c4906b: mov r14, r9
    r14 = v6683;

    // 0x180c4909a: mov rdi, rsi
    rdi = v6746;

    // 0x180c490a7: mov r8, r12
    r8 = v6674;

    // 0x180c490aa: xor r8, rdx
    r8 = v6755;

    // 0x180c490b1: mov rcx, r8
    rcx = v6766;

    // 0x180c490b8: mov rsi, r8
    rsi = v6766;

    // 0x180c490d0: mov rcx, rsi
    rcx = v6806;

    // 0x180c490d3: sub rcx, rbx
    rcx = t83;

    // 0x180c490d6: sub rcx, rax
    rcx = t84;

    // 0x180c490e3: add rdx, rcx
    rdx = t85;

    // 0x180c490f0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2938;

    // 0x180c49104: xor r12, r14
    r12 = v6879;

    // 0x180c4910b: mov rcx, r12
    rcx = v6888;

    // 0x180c49112: mov r10, r12
    r10 = v6888;

    // 0x180c49120: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3499;

    // 0x180c49134: mov r14, rdi
    r14 = v6753;

    // 0x180c49142: lea rcx, [rax + rdx]
    rcx = v6650;

    // 0x180c49146: add rcx, rbx
    rcx = t86;

    // 0x180c49149: sub r10, rbx
    r10 = t87;

    // 0x180c4914c: sub r10, rax
    r10 = t88;

    // 0x180c4914f: sub r10, rdx
    r10 = v6981;

    // 0x180c4915c: sub rax, rcx
    rax = t89;

    // 0x180c49167: mov r8, rdx
    r8 = v7007;

    // 0x180c4916e: sub r10, rax
    r10 = v6989;

    // 0x180c4917b: add rdx, r10
    rdx = t90;

    // 0x180c4917e: add rcx, qword ptr [rbp - 0xc0]
    rcx = t91;

    // 0x180c49185: add rcx, rax
    rcx = v7044;

    // 0x180c49192: add rbx, rcx
    rbx = t92;

    // 0x180c491a0: add rbx, rdx
    rbx = v7062;

    // 0x180c491b1: mov r10, qword ptr [rbp - 0x48]
    r10 = v3300;

    // 0x180c491b5: imul rax, r10
    rax = t93;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    rdx = t94;

    // 0x180c491bf: sub r10, rdx
    r10 = t95;

    // 0x180c491c2: mov r9, r11
    r9 = v6208;

    // 0x180c491c5: mov rcx, r11
    rcx = v6208;

    // 0x180c491c8: imul rcx, r10
    rcx = v7115;

    // 0x180c491cc: sub rax, rdx
    rax = t96;

    // 0x180c491d3: sub rax, rcx
    rax = t97;

    // 0x180c491d6: sub r10, rcx
    r10 = t98;

    // 0x180c491d9: add rcx, rdx
    rcx = t99;

    // 0x180c491dc: mov r11, qword ptr [rbp - 0x30]
    r11 = v6300;

    // 0x180c491e4: add rcx, rax
    rcx = v7166;

    // 0x180c491e7: sub r10, rax
    r10 = v7158;

    // 0x180c491ea: or r14, r8
    r14 = v7013;

    // 0x180c491f1: or r14, rsi
    r14 = v6921;

    // 0x180c491f4: mov rax, r14
    rax = v7214;

    // 0x180c491f7: mov r15, qword ptr [rbp - 0x10]
    r15 = v6637;

    // 0x180c491fb: or rax, r15
    rax = v7223;

    // 0x180c49202: imul r10, rax
    r10 = v7188;

    // 0x180c49206: add r10, rcx
    r10 = t100;

    // 0x180c49213: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3352;

    // 0x180c4921a: mov rax, rcx
    rax = v7257;

    // 0x180c4921d: and rax, rdx
    rax = t101;

    // 0x180c49220: add rax, rax
    rax = t102;

    // 0x180c49223: add rdx, rcx
    rdx = t103;

    // 0x180c49226: mov r8, rdx
    r8 = v7276;

    // 0x180c49229: sub rdx, rax
    rdx = t104;

    // 0x180c49236: mov r12, rcx
    r12 = v7257;

    // 0x180c49239: and r12, rsi
    r12 = t105;

    // 0x180c4923c: and r8, rsi
    r8 = t106;

    // 0x180c4923f: mov rdi, rcx
    rdi = v7257;

    // 0x180c49242: shr rdi, 0x26
    rdi = t107;

    // 0x180c49246: mov rax, rcx
    rax = v7257;

    // 0x180c49249: shr rax, 0x25
    rax = t108;

    // 0x180c4924d: and eax, 0x3050e50
    rax = t109;

    // 0x180c49252: and rdx, rsi
    rdx = t110;

    // 0x180c4925a: seta cl
    rcx = t111;

    // 0x180c4925d: or ecx, eax
    rcx = t112;

    // 0x180c49262: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2673;

    // 0x180c4926d: adc edi, 0
    rdi = t113;

    // 0x180c49274: sub edi, ecx
    rdi = t114;

    // 0x180c49276: add edi, 0x3828728
    rdi = t115;

    // 0x180c4927c: shl rdi, 0x26
    rdi = t116;

    // 0x180c49280: or rdi, rdx
    rdi = t117;

    // 0x180c49283: mov r8, qword ptr [rbp - 0x40]
    r8 = v3404;

    // 0x180c49287: sub r8, rdi
    r8 = t118;

    // 0x180c4928a: mov r12, r9
    r12 = v7123;

    // 0x180c4928d: mov rax, r9
    rax = v7123;

    // 0x180c49290: imul rax, r8
    rax = v7445;

    // 0x180c49294: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3313;

    // 0x180c4929b: sub rdx, rdi
    rdx = t119;

    // 0x180c4929e: sub rdx, rax
    rdx = t120;

    // 0x180c492a1: sub r8, rax
    r8 = t121;

    // 0x180c492a4: add rax, rdi
    rax = t122;

    // 0x180c492a7: mov rcx, r11
    rcx = v7174;

    // 0x180c492ae: add rax, rcx
    rax = v7487;

    // 0x180c492b1: sub r8, rcx
    r8 = v7479;

    // 0x180c492b4: sub rdx, rcx
    rdx = v7471;

    // 0x180c492b7: imul r8, r15
    r8 = v7509;

    // 0x180c492bb: add rax, r8
    rax = t123;

    // 0x180c492be: sub rdx, r8
    rdx = t124;

    // 0x180c492c1: mov rbx, r14
    rbx = v7214;

    // 0x180c492c8: add rdx, rax
    rdx = v7529;

    // 0x180c492cf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5327;

    // 0x180c492d6: mov rax, r9
    rax = v7570;

    // 0x180c492ea: and r8, rsi
    r8 = v7294;

    // 0x180c4930a: or r10, rsi
    r10 = v7626;

    // 0x180c4930d: mov rsi, r9
    rsi = v7570;

    // 0x180c49310: sub rsi, r10
    rsi = v7671;

    // 0x180c49313: mov rax, rsi
    rax = v7673;

    // 0x180c4931a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3339;

    // 0x180c49321: sub rdx, r10
    rdx = v7687;

    // 0x180c49328: sub rdx, rax
    rdx = v7689;

    // 0x180c4932b: sub rsi, rax
    rsi = v7673;

    // 0x180c4932e: mov rax, rdx
    rax = v7699;

    // 0x180c49331: mov r14, r11
    r14 = v7174;

    // 0x180c49338: add rcx, rax
    rcx = v7719;

    // 0x180c4933b: sub rsi, rax
    rsi = v7707;

    // 0x180c4933e: sub rdx, rax
    rdx = v7699;

    // 0x180c49341: mov r10, r15
    r10 = v7223;

    // 0x180c49348: add rcx, rsi
    rcx = v7749;

    // 0x180c4934b: sub rdx, rsi
    rdx = v7739;

    // 0x180c49359: add rdx, rcx
    rdx = v7753;

    // 0x180c4936a: mov r9, qword ptr [rbp - 0x50]
    r9 = v4191;

    // 0x180c49371: mov rax, qword ptr [rbp - 0xf8]
    rax = v4445;

    // 0x180c49388: imul rcx, r12
    rcx = v7826;

    // 0x180c49396: mov r15, qword ptr [rbp - 0x90]
    r15 = v3352;

    // 0x180c4939d: imul r8, r15
    r8 = t125;

    // 0x180c493ae: add r8, rdx
    r8 = t126;

    // 0x180c493b1: sub r8, rcx
    r8 = t127;

    // 0x180c493b4: mov rax, qword ptr [rbp - 0x58]
    rax = v3456;

    // 0x180c493b8: add rax, rdx
    rax = t128;

    // 0x180c493bb: sub rax, rcx
    rax = t129;

    // 0x180c493be: add rdx, r15
    rdx = t130;

    // 0x180c493c1: sub rdx, rcx
    rdx = t131;

    // 0x180c493cb: sub rax, r8
    rax = v7882;

    // 0x180c493ce: sub rdx, r8
    rdx = v7898;

    // 0x180c493d1: add rcx, r8
    rcx = v7906;

    // 0x180c493d4: imul rax, r10
    rax = v7918;

    // 0x180c493d8: sub rdx, rax
    rdx = t132;

    // 0x180c493db: add rcx, rax
    rcx = t133;

    // 0x180c493e8: add rax, rcx
    rax = t134;

    // 0x180c493ef: add rax, rdx
    rax = v7964;

    // 0x180c493f9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4764;

    // 0x180c49400: sub rdx, rdi
    rdx = t135;

    // 0x180c49403: imul rdx, r12
    rdx = v7997;

    // 0x180c49407: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3365;

    // 0x180c4940e: sub rcx, rdi
    rcx = t136;

    // 0x180c49411: lea rax, [rdx + rdi]
    rax = t137;

    // 0x180c49415: sub rcx, rdx
    rcx = t138;

    // 0x180c49418: mov rdx, r14
    rdx = v7717;

    // 0x180c4941b: or rdx, qword ptr [rbp - 0x28]
    rdx = v7225;

    // 0x180c4941f: imul rcx, rdx
    rcx = v8021;

    // 0x180c49427: add rcx, rax
    rcx = t139;

    // 0x180c4944b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5126;

    // 0x180c49452: add r8, rcx
    r8 = v8083;

    // 0x180c49455: add rcx, qword ptr [rbp - 0x110]
    rcx = t140;

    // 0x180c4945c: imul r8, r12
    r8 = v8093;

    // 0x180c49460: mov rdi, r12
    rdi = v7453;

    // 0x180c49463: sub rcx, r8
    rcx = t141;

    // 0x180c49476: imul rcx, rdx
    rcx = v8115;

    // 0x180c4947a: add rax, rcx
    rax = v8141;

    // 0x180c49484: mov rsi, r13
    rsi = v7378;

    // 0x180c49487: mov r13, qword ptr [rbp - 0x108]
    r13 = v3443;

    // 0x180c4948e: mov r9, qword ptr [rbp - 0x70]
    r9 = v7113;

    // 0x180c49492: sub r13, r9
    r13 = t142;

    // 0x180c4949f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3022;

    // 0x180c494aa: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5498;

    // 0x180c494ae: sub rdx, rbx
    rdx = v8180;

    // 0x180c494b1: mov r8, rdx
    r8 = v8188;

    // 0x180c494b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4838;

    // 0x180c494bc: sub rcx, r15
    rcx = t143;

    // 0x180c494bf: imul rcx, r12
    rcx = v8204;

    // 0x180c494d1: imul rcx, qword ptr [rbp - 0x20]
    rcx = t144;

    // 0x180c494e0: add r10, rcx
    r10 = t145;

    // 0x180c494e3: imul r10, r12
    r10 = v8235;

    // 0x180c494e7: imul rdi, r13
    rdi = v8170;

    // 0x180c494eb: mov r12, qword ptr [rbp - 0x98]
    r12 = v3391;

    // 0x180c494f2: sub r12, r9
    r12 = t146;

    // 0x180c494f5: lea r15, [rdi + r9]
    r15 = t147;

    // 0x180c494f9: sub r12, rdi
    r12 = t148;

    // 0x180c494fc: sub r13, rdi
    r13 = t149;

    // 0x180c494ff: sub rax, rbx
    rax = v8182;

    // 0x180c49502: mov r9, rbx
    r9 = v8186;

    // 0x180c49505: sub rax, r8
    rax = v8279;

    // 0x180c49508: mov r11, qword ptr [rbp - 0x30]
    r11 = v6300;

    // 0x180c49510: sub rcx, r10
    rcx = t150;

    // 0x180c4951d: add r14, rcx
    r14 = t151;

    // 0x180c49524: mov rdi, r12
    rdi = v8263;

    // 0x180c4952b: add r15, r11
    r15 = v8261;

    // 0x180c4952e: sub r13, r11
    r13 = v8271;

    // 0x180c49531: sub rdi, r11
    rdi = v8325;

    // 0x180c49534: mov r11, r13
    r11 = v8339;

    // 0x180c49537: imul r11, qword ptr [rbp - 0x10]
    r11 = v8355;

    // 0x180c4953c: add r15, r11
    r15 = t152;

    // 0x180c4953f: sub rdi, r11
    rdi = t153;

    // 0x180c4954a: add rdi, r15
    rdi = v8361;

    // 0x180c49562: mov r12b, byte ptr [rbp - 1]
    r12 = t154;

    // 0x180c49566: or r12b, byte ptr [rbp - 2]
    r12 = t155;

    // 0x180c49574: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v3430;

    // 0x180c4957b: imul r11, rbx
    r11 = t156;

    // 0x180c4957f: sub rbx, rdi
    rbx = t157;

    // 0x180c4958c: add rbx, r15
    rbx = t158;

    // 0x180c49597: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6753;

    // 0x180c4959e: or r12, r13
    r12 = v8453;

    // 0x180c495a5: sub r11, r12
    r11 = v8422;

    // 0x180c495a8: sub r11, rdi
    r11 = t159;

    // 0x180c495ab: add r11, r15
    r11 = t160;

    // 0x180c495ae: mov r15, qword ptr [rbp - 0x78]
    r15 = v7007;

    // 0x180c495b6: sub rbx, r11
    rbx = v8436;

    // 0x180c495b9: sub rbx, r12
    rbx = v8496;

    // 0x180c495bc: add r12, rdi
    r12 = v8402;

    // 0x180c495bf: add r12, r11
    r12 = v8512;

    // 0x180c495cf: mov r11, qword ptr [rbp - 0x88]
    r11 = v6921;

    // 0x180c495da: add rdi, rbx
    rdi = v8530;

    // 0x180c495dd: mov r12, rsi
    r12 = v8164;

    // 0x180c495eb: sub rdx, r8
    rdx = v8188;

    // 0x180c495ee: add rdi, rax
    rdi = v8299;

    // 0x180c495f1: sub rdx, rax
    rdx = v8567;

    // 0x180c495f9: add rdx, rdi
    rdx = v8575;

    // 0x180c49603: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3456;

    // 0x180c49607: mov rax, qword ptr [rbp - 0x90]
    rax = v3352;

    // 0x180c4960e: sub rdx, rax
    rdx = t161;

    // 0x180c49611: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8212;

    // 0x180c49615: add rax, rsi
    rax = t162;

    // 0x180c49618: sub rdx, rsi
    rdx = t163;

    // 0x180c4961b: imul rdx, qword ptr [rbp - 0x40]
    rdx = v8636;

    // 0x180c49620: add rdx, rax
    rdx = t164;

    // 0x180c4962b: mov rax, qword ptr [rbp - 0x120]
    rax = v3574;

    // 0x180c49632: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3469;

    // 0x180c4963c: mov r8, qword ptr [rbp - 0x130]
    r8 = v3597;

    // 0x180c49647: add rdx, r8
    rdx = v8678;

    // 0x180c4964a: add rdx, qword ptr [rbp - 0x128]
    rdx = v4136;

    // 0x180c4966b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3287;

    // 0x180c4968a: sub rdi, rax
    rdi = v8722;

    // 0x180c496a8: add rdi, rax
    rdi = v8776;

    // 0x180c496ab: add rdi, r8
    rdi = v8778;

    // 0x180c496f0: imul rax, qword ptr [rbp - 0x20]
    rax = t165;

    // 0x180c496f5: sub rcx, r14
    rcx = v8303;

    // 0x180c49702: add rdx, rcx
    rdx = t166;

    // 0x180c49705: imul rdx, qword ptr [rbp - 0x10]
    rdx = v8866;

    // 0x180c4970a: sub rcx, rdx
    rcx = t167;

    // 0x180c49717: add rdi, rcx
    rdi = t168;

    // 0x180c4971f: sub rcx, rdi
    rcx = v8878;

    // 0x180c4972c: add r8, rcx
    r8 = t169;

    // 0x180c49733: add rax, qword ptr [rbp - 0xb0]
    rax = t170;

    // 0x180c4973a: add rax, r10
    rax = t171;

    // 0x180c4973d: add rax, r14
    rax = v8930;

    // 0x180c49740: add rax, rdx
    rax = t172;

    // 0x180c49743: add rax, rdi
    rax = v8946;

    // 0x180c49746: add rax, r8
    rax = v8954;

    // 0x180c49753: add rcx, rax
    rcx = t173;

    // 0x180c49756: add rcx, qword ptr [rbp - 0x80]
    rcx = t174;

    // 0x180c49761: pop rbp
    rbp = v2057;

    // 0x1803a6e59: mov rsp, r12
    rsp = v8552;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7247;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7551;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7784;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7976;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8053;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8145;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8381;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8544;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v8595;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v8648;

    // 0x180019c50: mov r15, r8
    r15 = v9020;

    // 0x180019c53: mov rbp, rdx
    rbp = v9030;

    // 0x180019c56: mov rsi, rcx
    rsi = v9028;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v5530;

    // 0x180019c6b: mov rdi, r9
    rdi = v9042;

    // 0x180019c6e: imul rdi, rdx
    rdi = t175;

    // 0x180019c72: mov r8, rdi
    r8 = v9208;

    // 0x180019c75: shr r8, 0x20
    r8 = t176;

    // 0x180019c79: mov rcx, rdi
    rcx = v9208;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t177;

    // 0x180019c80: shr r8, cl
    r8 = t178;

    // 0x180019e8d: pop rbx
    rbx = v9048;

    // 0x180019e8e: pop rbp
    rbp = v9070;

    // 0x180019e8f: pop rdi
    rdi = v9014;

    // 0x180019e90: pop rsi
    rsi = v9056;

    // 0x180019e91: pop r12
    r12 = v9050;

    // 0x180019e93: pop r13
    r13 = v9060;

    // 0x180019e95: pop r14
    r14 = v9040;

    // 0x180019e97: pop r15
    r15 = v9036;

    // 0x180390143: pop rax
    rax = v9068;

    // 0x18039025e: pop rbx
    rbx = v9254;

    // 0x18039025f: pop rax
    rax = v9343;

    // 0x1803901b4: pop rax
    rax = v9470;

    // 0x180cf55a2: mov rax, qword ptr [r12]
    rax = v9897;

    // 0x180c48373: mov rbp, rsp
    rbp = v9990;

    // 0x180c4837d: mov r9, qword ptr [r12 + 0x198]
    r9 = v9951;

    // 0x180c483b5: mov rsi, rcx
    rsi = v10054;

    // 0x180c483bc: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v9618;

    // 0x180c483e6: imul rcx, rsi
    rcx = v10113;

    // 0x180c48406: mov rcx, qword ptr [r12 + 0x170]
    rcx = v9631;

    // 0x180c4841b: setb bl
    rbx = t179;

    // 0x180c48428: mov rdi, rcx
    rdi = v10171;

    // 0x180c4842b: mov rdx, rcx
    rdx = v10171;

    // 0x180c4842e: xor rdi, rsi
    rdi = v10185;

    // 0x180c48435: mov rcx, rdi
    rcx = v10198;

    // 0x180c4843c: mov rax, rdi
    rax = v10198;

    // 0x180c48457: mov rdi, rdx
    rdi = v10189;

    // 0x180c4845a: mov r10, rdx
    r10 = v10189;

    // 0x180c4845d: xor rdi, rsi
    rdi = v10238;

    // 0x180c48464: mov rcx, rdi
    rcx = v10251;

    // 0x180c4846b: mov rdx, rdi
    rdx = v10251;

    // 0x180c484ad: mov rsi, r10
    rsi = v10242;

    // 0x180c484b0: mov r15, r10
    r15 = v10242;

    // 0x180c484ba: xor rsi, rax
    rsi = v10339;

    // 0x180c484c1: mov rcx, rsi
    rcx = v10363;

    // 0x180c484c8: mov rdi, rsi
    rdi = v10363;

    // 0x180c484ff: mov rsi, r15
    rsi = v10343;

    // 0x180c48502: xor rsi, rax
    rsi = v10437;

    // 0x180c48509: mov rcx, rsi
    rcx = v10448;

    // 0x180c48510: mov rdi, rsi
    rdi = v10448;

    // 0x180c48517: shr rdi, cl
    rdi = v10463;

    // 0x180c4853a: mov rax, qword ptr [r12]
    rax = v9930;

    // 0x180c48545: mov rax, qword ptr [r12 + 8]
    rax = v9260;

    // 0x180c4854e: mov rax, qword ptr [r12 + 0x38]
    rax = v9230;

    // 0x180c4855a: mov rax, qword ptr [r12 + 0x50]
    rax = v9454;

    // 0x180c48566: mov rax, qword ptr [r12 + 0x78]
    rax = v9223;

    // 0x180c48572: mov rax, qword ptr [r12 + 0x80]
    rax = v9204;

    // 0x180c48581: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v9275;

    // 0x180c48590: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v9272;

    // 0x180c4859f: mov rax, qword ptr [r12 + 0xc8]
    rax = v9042;

    // 0x180c485ae: mov rax, qword ptr [r12 + 0xf0]
    rax = v9467;

    // 0x180c485ba: mov rax, qword ptr [r12 + 0xf8]
    rax = v9266;

    // 0x180c485c6: mov r13, qword ptr [r12 + 0x120]
    r13 = v9263;

    // 0x180c485d5: mov rdx, qword ptr [r12 + 0x138]
    rdx = v9269;

    // 0x180c485e4: mov rax, qword ptr [r12 + 0x178]
    rax = v9257;

    // 0x180c48625: or bl, r11b
    rbx = t180;

    // 0x180c4863c: or rsi, rax
    rsi = v10741;

    // 0x180c48649: imul rax, rsi
    rax = v10780;

    // 0x180c48657: imul rdi, rsi
    rdi = v10786;

    // 0x180c48668: mov r8, rsi
    r8 = v10794;

    // 0x180c48693: mov r11, qword ptr [rbp - 0x20]
    r11 = v10084;

    // 0x180c48697: mov rsi, r11
    rsi = v10845;

    // 0x180c486aa: mov r10, qword ptr [rbp - 0x30]
    r10 = v10054;

    // 0x180c486ae: imul rdi, r10
    rdi = v10859;

    // 0x180c486b2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10069;

    // 0x180c486d7: mov rsi, r11
    rsi = v10845;

    // 0x180c486ea: imul rdi, r10
    rdi = v10925;

    // 0x180c4870f: mov rsi, r11
    rsi = v10845;

    // 0x180c48722: imul rdi, r10
    rdi = v10987;

    // 0x180c48736: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10637;

    // 0x180c4874b: mov rcx, r11
    rcx = v10845;

    // 0x180c4875e: imul rsi, r10
    rsi = v11051;

    // 0x180c48783: mov rcx, r11
    rcx = v10845;

    // 0x180c48796: imul rsi, r10
    rsi = v11113;

    // 0x180c487aa: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10520;

    // 0x180c487bf: mov rcx, r11
    rcx = v10845;

    // 0x180c487d2: imul rsi, r10
    rsi = v11177;

    // 0x180c487e6: mov r14, qword ptr [rbp - 0x58]
    r14 = v10676;

    // 0x180c487fb: mov rcx, r11
    rcx = v10845;

    // 0x180c4880e: imul rsi, r10
    rsi = v11241;

    // 0x180c48822: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10624;

    // 0x180c48837: mov rcx, r11
    rcx = v10845;

    // 0x180c4884a: imul rsi, r10
    rsi = v11305;

    // 0x180c48851: mov r10, rbx
    r10 = v10873;

    // 0x180c4889d: mov r8, r9
    r8 = v10012;

    // 0x180c488a3: mov rdx, rcx
    rdx = v11413;

    // 0x180c488b1: sub rax, r14
    rax = t181;

    // 0x180c488b4: mov rcx, rax
    rcx = v11430;

    // 0x180c488b7: sub rcx, rsi
    rcx = t182;

    // 0x180c488c4: add rdi, rcx
    rdi = t183;

    // 0x180c488c7: mov cl, byte ptr [rbp - 0x38]
    rcx = t184;

    // 0x180c488ca: or cl, dl
    rcx = t184;

    // 0x180c488d4: add rsi, r14
    rsi = t185;

    // 0x180c488d7: add rsi, rdi
    rsi = v11473;

    // 0x180c488f4: mov rdx, rax
    rdx = v11430;

    // 0x180c488f7: sub rdx, rcx
    rdx = t186;

    // 0x180c48904: add rsi, rdx
    rsi = t187;

    // 0x180c4890b: add rcx, r14
    rcx = t188;

    // 0x180c4890e: add rcx, rsi
    rcx = v11526;

    // 0x180c4893a: mov r15, r9
    r15 = v11467;

    // 0x180c48941: sub rax, rdx
    rax = t189;

    // 0x180c4894e: add rcx, rax
    rcx = t190;

    // 0x180c48955: add rcx, r14
    rcx = v11207;

    // 0x180c48958: add rcx, rdx
    rcx = t191;

    // 0x180c48976: mov rax, r11
    rax = v10845;

    // 0x180c48997: add rcx, rdx
    rcx = v11665;

    // 0x180c489a9: mov r8, rdi
    r8 = v11491;

    // 0x180c48a49: mov rax, qword ptr [rbp - 0x58]
    rax = v10676;

    // 0x180c48a6d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10084;

    // 0x180c48b41: mov r15, qword ptr [rbp - 0x50]
    r15 = v11411;

    // 0x180c48b48: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10624;

    // 0x180c48b4c: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10546;

    // 0x180c48b53: sub rdx, rdi
    rdx = t192;

    // 0x180c48b56: sub rdx, rcx
    rdx = t193;

    // 0x180c48b59: add rax, rdx
    rax = t194;

    // 0x180c48b69: add rsi, rdx
    rsi = t195;

    // 0x180c48b6c: mov r12, qword ptr [rbp - 0x30]
    r12 = v10054;

    // 0x180c48b70: imul rax, r12
    rax = v12412;

    // 0x180c48b74: sub rsi, rax
    rsi = t196;

    // 0x180c48b81: add rdx, rsi
    rdx = t197;

    // 0x180c48b84: add rax, rcx
    rax = t198;

    // 0x180c48b87: mov r8, qword ptr [rbp - 0x18]
    r8 = v11413;

    // 0x180c48b96: sub rcx, rax
    rcx = t199;

    // 0x180c48b99: mov rsi, rdi
    rsi = v12394;

    // 0x180c48b9c: sub rcx, rdi
    rcx = t200;

    // 0x180c48b9f: sub rcx, rdx
    rcx = v12487;

    // 0x180c48ba2: mov rdi, rcx
    rdi = v12495;

    // 0x180c48baf: add rcx, rdi
    rcx = t201;

    // 0x180c48bb2: add rax, rsi
    rax = t202;

    // 0x180c48bb5: add rax, rdx
    rax = v12515;

    // 0x180c48bb8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10158;

    // 0x180c48bc0: add rax, rcx
    rax = v12523;

    // 0x180c48c02: imul rax, r12
    rax = v12588;

    // 0x180c48c2a: mov r10, qword ptr [rbp - 0x20]
    r10 = v10084;

    // 0x180c48c2e: mov rcx, r10
    rcx = v12639;

    // 0x180c48c34: sub rcx, rdx
    rcx = v12643;

    // 0x180c48c44: mov r14, qword ptr [rbp - 0x10]
    r14 = v10069;

    // 0x180c48c4b: add rax, rdx
    rax = v12671;

    // 0x180c48c52: add rax, r8
    rax = v12679;

    // 0x180c48c5e: mov rdx, r9
    rdx = v12547;

    // 0x180c48c68: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10650;

    // 0x180c48c6f: sub rcx, rdx
    rcx = v12736;

    // 0x180c48c72: imul rcx, r12
    rcx = v12738;

    // 0x180c48c76: add rcx, rdx
    rcx = v12746;

    // 0x180c48c94: mov rcx, r10
    rcx = v12639;

    // 0x180c48caa: imul rax, r12
    rax = v12792;

    // 0x180c48cb8: mov rsi, qword ptr [rbp - 0x98]
    rsi = v10611;

    // 0x180c48cbf: mov r9, rsi
    r9 = v12814;

    // 0x180c48cc2: xor r9, r8
    r9 = t203;

    // 0x180c48cc5: imul r9, r8
    r9 = t204;

    // 0x180c48cc9: mov rcx, r9
    rcx = v12825;

    // 0x180c48ccc: shr rcx, 0x3c
    rcx = t205;

    // 0x180c48cd0: mov rdx, r9
    rdx = v12825;

    // 0x180c48cd3: shr rdx, 0x20
    rdx = t206;

    // 0x180c48cd7: shr rdx, cl
    rdx = t207;

    // 0x180c48cdd: xor rdx, r9
    rdx = t208;

    // 0x180c48ce0: imul rdx, r8
    rdx = t209;

    // 0x180c48cee: mov r9, rsi
    r9 = v12814;

    // 0x180c48cf1: xor r9, r8
    r9 = t210;

    // 0x180c48cf4: imul r9, r8
    r9 = t211;

    // 0x180c48cf8: mov rcx, r9
    rcx = v12884;

    // 0x180c48cfb: shr rcx, 0x3c
    rcx = t212;

    // 0x180c48cff: mov rax, r9
    rax = v12884;

    // 0x180c48d02: shr rax, 0x20
    rax = t213;

    // 0x180c48d06: shr rax, cl
    rax = t214;

    // 0x180c48d09: xor rax, r9
    rax = t215;

    // 0x180c48d0c: imul rax, r8
    rax = t216;

    // 0x180c48d10: xor rdx, rax
    rdx = t217;

    // 0x180c48d1d: add r14, rdx
    r14 = t218;

    // 0x180c48d2a: mov r8, rsi
    r8 = v12814;

    // 0x180c48d2d: xor r8, rdx
    r8 = t219;

    // 0x180c48d30: imul r8, rdx
    r8 = t220;

    // 0x180c48d34: mov rcx, r8
    rcx = v12952;

    // 0x180c48d37: shr rcx, 0x3c
    rcx = t221;

    // 0x180c48d3b: mov r9, r8
    r9 = v12952;

    // 0x180c48d3e: shr r9, 0x20
    r9 = t222;

    // 0x180c48d42: shr r9, cl
    r9 = t223;

    // 0x180c48d45: xor r9, r8
    r9 = t224;

    // 0x180c48d48: imul r9, rdx
    r9 = t225;

    // 0x180c48d4c: xor r9, rax
    r9 = t226;

    // 0x180c48d59: mov r8, rsi
    r8 = v12814;

    // 0x180c48d5c: xor r8, rdx
    r8 = t227;

    // 0x180c48d5f: imul r8, rdx
    r8 = t228;

    // 0x180c48d63: mov rcx, r8
    rcx = v13010;

    // 0x180c48d66: shr rcx, 0x3c
    rcx = t229;

    // 0x180c48d6a: mov r10, r8
    r10 = v13010;

    // 0x180c48d6d: shr r10, 0x20
    r10 = t230;

    // 0x180c48d71: shr r10, cl
    r10 = t231;

    // 0x180c48d7e: xor rcx, r9
    rcx = t232;

    // 0x180c48d81: xor r10, r8
    r10 = t233;

    // 0x180c48d84: imul r10, rdx
    r10 = t234;

    // 0x180c48d88: xor r10, rax
    r10 = t235;

    // 0x180c48d95: xor r8, r10
    r8 = t236;

    // 0x180c48da5: or r8, rcx
    r8 = t237;

    // 0x180c48da8: sete dl
    rdx = t238;

    // 0x180c48db5: mov r9, rsi
    r9 = v12814;

    // 0x180c48db8: xor r9, r8
    r9 = t239;

    // 0x180c48dbb: imul r9, r8
    r9 = t240;

    // 0x180c48dbf: mov rcx, r9
    rcx = v13119;

    // 0x180c48dc2: shr rcx, 0x3c
    rcx = t241;

    // 0x180c48dc6: mov rbx, r9
    rbx = v13119;

    // 0x180c48dc9: shr rbx, 0x20
    rbx = t242;

    // 0x180c48dcd: shr rbx, cl
    rbx = t243;

    // 0x180c48dd0: xor rbx, r9
    rbx = t244;

    // 0x180c48dd3: imul rbx, r8
    rbx = t245;

    // 0x180c48dd7: xor rbx, rax
    rbx = t246;

    // 0x180c48de9: sete cl
    rcx = t247;

    // 0x180c48dec: mov rsi, rcx
    rsi = v13183;

    // 0x180c48df9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11491;

    // 0x180c48dfd: mov r8, rdi
    r8 = v13189;

    // 0x180c48e00: xor r8, rax
    r8 = v13187;

    // 0x180c48e07: mov rcx, r8
    rcx = v13200;

    // 0x180c48e0e: mov r9, r8
    r9 = v13200;

    // 0x180c48e26: and esi, edx
    rsi = t248;

    // 0x180c48e3d: mov rdx, rdi
    rdx = v13189;

    // 0x180c48e40: xor rdx, rax
    rdx = v13265;

    // 0x180c48e47: mov rcx, rdx
    rcx = v13276;

    // 0x180c48e4e: mov r8, rdx
    r8 = v13276;

    // 0x180c48e6c: mov rdx, rdi
    rdx = v13189;

    // 0x180c48e6f: xor rdx, rax
    rdx = v13323;

    // 0x180c48e76: mov rcx, rdx
    rcx = v13334;

    // 0x180c48e7d: mov r10, rdx
    r10 = v13334;

    // 0x180c48eab: imul r14, rsi
    r14 = t249;

    // 0x180c48ebf: sub rax, r14
    rax = t250;

    // 0x180c48ec5: imul rax, rsi
    rax = v13414;

    // 0x180c48ec9: mov r11, rsi
    r11 = v13422;

    // 0x180c48edf: mov r10, rdi
    r10 = v13189;

    // 0x180c48ee2: xor r10, r8
    r10 = v13446;

    // 0x180c48ee9: mov rcx, r10
    rcx = v13457;

    // 0x180c48ef0: mov rbx, r10
    rbx = v13457;

    // 0x180c48f1f: mov r10, rsi
    r10 = v13520;

    // 0x180c48f30: xor rdi, rdx
    rdi = v13540;

    // 0x180c48f37: mov rcx, rdi
    rcx = v13549;

    // 0x180c48f3e: mov rsi, rdi
    rsi = v13549;

    // 0x180c48f56: add rax, r14
    rax = t251;

    // 0x180c48f59: mov rcx, rsi
    rcx = v13589;

    // 0x180c48f5c: sub rcx, rax
    rcx = t252;

    // 0x180c48f69: add rbx, rcx
    rbx = t253;

    // 0x180c48f76: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10242;

    // 0x180c48f7d: mov r9, rsi
    r9 = v13637;

    // 0x180c48f80: xor r9, r8
    r9 = v13635;

    // 0x180c48f87: mov rcx, r9
    rcx = v13648;

    // 0x180c48f8e: mov rdx, r9
    rdx = v13648;

    // 0x180c48f9c: add rbx, rax
    rbx = v13607;

    // 0x180c48fb0: mov r8, rsi
    r8 = v13637;

    // 0x180c48fb3: xor r8, rax
    r8 = v13700;

    // 0x180c48fba: mov rcx, r8
    rcx = v13711;

    // 0x180c48fc1: mov r10, r8
    r10 = v13711;

    // 0x180c48fdf: mov r8, rsi
    r8 = v13637;

    // 0x180c48fe2: mov rdi, rsi
    rdi = v13637;

    // 0x180c48fe5: xor r8, rax
    r8 = v13758;

    // 0x180c48fec: mov rcx, r8
    rcx = v13771;

    // 0x180c48ff3: mov r9, r8
    r9 = v13771;

    // 0x180c49024: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11413;

    // 0x180c49035: sub rax, rbx
    rax = t254;

    // 0x180c49057: mov r9, rdi
    r9 = v13762;

    // 0x180c4905a: mov r12, rdi
    r12 = v13762;

    // 0x180c4905d: xor r9, r8
    r9 = v13890;

    // 0x180c49064: mov rcx, r9
    rcx = v13903;

    // 0x180c4906b: mov r14, r9
    r14 = v13903;

    // 0x180c4909a: mov rdi, rsi
    rdi = v13966;

    // 0x180c490a7: mov r8, r12
    r8 = v13894;

    // 0x180c490aa: xor r8, rdx
    r8 = v13975;

    // 0x180c490b1: mov rcx, r8
    rcx = v13986;

    // 0x180c490b8: mov rsi, r8
    rsi = v13986;

    // 0x180c490d0: mov rcx, rsi
    rcx = v14026;

    // 0x180c490d3: sub rcx, rbx
    rcx = t255;

    // 0x180c490d6: sub rcx, rax
    rcx = v14046;

    // 0x180c490e3: add rdx, rcx
    rdx = t256;

    // 0x180c490f0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v10158;

    // 0x180c49104: xor r12, r14
    r12 = v14099;

    // 0x180c4910b: mov rcx, r12
    rcx = v14108;

    // 0x180c49112: mov r10, r12
    r10 = v14108;

    // 0x180c49120: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10719;

    // 0x180c49134: mov r14, rdi
    r14 = v13973;

    // 0x180c49146: add rcx, rbx
    rcx = v13681;

    // 0x180c49149: sub r10, rbx
    r10 = t257;

    // 0x180c4914c: sub r10, rax
    r10 = v14193;

    // 0x180c4914f: sub r10, rdx
    r10 = v14201;

    // 0x180c4915c: sub rax, rcx
    rax = t258;

    // 0x180c49167: mov r8, rdx
    r8 = v14227;

    // 0x180c4916e: sub r10, rax
    r10 = v14209;

    // 0x180c4917b: add rdx, r10
    rdx = t259;

    // 0x180c4917e: add rcx, qword ptr [rbp - 0xc0]
    rcx = t260;

    // 0x180c49185: add rcx, rax
    rcx = v14264;

    // 0x180c49192: add rbx, rcx
    rbx = t261;

    // 0x180c491a0: add rbx, rdx
    rbx = v14282;

    // 0x180c491b1: mov r10, qword ptr [rbp - 0x48]
    r10 = v10520;

    // 0x180c491b5: imul rax, r10
    rax = t262;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    rdx = t263;

    // 0x180c491bf: sub r10, rdx
    r10 = t264;

    // 0x180c491c2: mov r9, r11
    r9 = v13428;

    // 0x180c491c5: mov rcx, r11
    rcx = v13428;

    // 0x180c491c8: imul rcx, r10
    rcx = v14335;

    // 0x180c491cc: sub rax, rdx
    rax = t265;

    // 0x180c491d3: sub rax, rcx
    rax = t266;

    // 0x180c491d6: sub r10, rcx
    r10 = t267;

    // 0x180c491d9: add rcx, rdx
    rcx = t268;

    // 0x180c491dc: mov r11, qword ptr [rbp - 0x30]
    r11 = v13520;

    // 0x180c491e4: add rcx, rax
    rcx = v14386;

    // 0x180c491e7: sub r10, rax
    r10 = v14378;

    // 0x180c491ea: or r14, r8
    r14 = v14233;

    // 0x180c491f1: or r14, rsi
    r14 = v14141;

    // 0x180c491f4: mov rax, r14
    rax = v14434;

    // 0x180c491f7: mov r15, qword ptr [rbp - 0x10]
    r15 = v13857;

    // 0x180c491fb: or rax, r15
    rax = v14443;

    // 0x180c49206: add r10, rcx
    r10 = v14400;

    // 0x180c49213: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10572;

    // 0x180c4921a: mov rax, rcx
    rax = v14477;

    // 0x180c49226: mov r8, rdx
    r8 = v14496;

    // 0x180c49236: mov r12, rcx
    r12 = v14477;

    // 0x180c4923f: mov rdi, rcx
    rdi = v14477;

    // 0x180c49246: mov rax, rcx
    rax = v14477;

    // 0x180c49262: mov r13, qword ptr [rbp - 0xe8]
    r13 = v9893;

    // 0x180c49283: mov r8, qword ptr [rbp - 0x40]
    r8 = v10624;

    // 0x180c49287: sub r8, rdi
    r8 = t269;

    // 0x180c4928a: mov r12, r9
    r12 = v14343;

    // 0x180c4928d: mov rax, r9
    rax = v14343;

    // 0x180c49290: imul rax, r8
    rax = v14660;

    // 0x180c49294: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10533;

    // 0x180c4929b: sub rdx, rdi
    rdx = t270;

    // 0x180c4929e: sub rdx, rax
    rdx = t271;

    // 0x180c492a1: sub r8, rax
    r8 = t272;

    // 0x180c492a4: add rax, rdi
    rax = t273;

    // 0x180c492a7: mov rcx, r11
    rcx = v14394;

    // 0x180c492ae: add rax, rcx
    rax = v14702;

    // 0x180c492b1: sub r8, rcx
    r8 = v14694;

    // 0x180c492b4: sub rdx, rcx
    rdx = v14686;

    // 0x180c492bb: add rax, r8
    rax = v14716;

    // 0x180c492be: sub rdx, r8
    rdx = v14732;

    // 0x180c492c1: mov rbx, r14
    rbx = v14434;

    // 0x180c492c8: add rdx, rax
    rdx = v14744;

    // 0x180c492cf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v12547;

    // 0x180c492d6: mov rax, r9
    rax = v14785;

    // 0x180c492ea: and r8, rsi
    r8 = v14514;

    // 0x180c4930a: or r10, rsi
    r10 = v14841;

    // 0x180c4930d: mov rsi, r9
    rsi = v14785;

    // 0x180c49310: sub rsi, r10
    rsi = v14886;

    // 0x180c49313: mov rax, rsi
    rax = v14888;

    // 0x180c4931a: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10559;

    // 0x180c49321: sub rdx, r10
    rdx = v14902;

    // 0x180c49328: sub rdx, rax
    rdx = v14904;

    // 0x180c4932b: sub rsi, rax
    rsi = v14888;

    // 0x180c4932e: mov rax, rdx
    rax = v14914;

    // 0x180c49331: mov r14, r11
    r14 = v14394;

    // 0x180c49338: add rcx, rax
    rcx = v14934;

    // 0x180c4933b: sub rsi, rax
    rsi = v14922;

    // 0x180c4933e: sub rdx, rax
    rdx = v14914;

    // 0x180c49341: mov r10, r15
    r10 = v14443;

    // 0x180c49348: add rcx, rsi
    rcx = v14964;

    // 0x180c4934b: sub rdx, rsi
    rdx = v14954;

    // 0x180c49359: add rdx, rcx
    rdx = v14968;

    // 0x180c4936a: mov r9, qword ptr [rbp - 0x50]
    r9 = v11411;

    // 0x180c49371: mov rax, qword ptr [rbp - 0xf8]
    rax = v11665;

    // 0x180c49388: imul rcx, r12
    rcx = v15041;

    // 0x180c49396: mov r15, qword ptr [rbp - 0x90]
    r15 = v10572;

    // 0x180c493b4: mov rax, qword ptr [rbp - 0x58]
    rax = v10676;

    // 0x180c493b8: add rax, rdx
    rax = t274;

    // 0x180c493bb: sub rax, rcx
    rax = t275;

    // 0x180c493cb: sub rax, r8
    rax = v15097;

    // 0x180c493ce: sub rdx, r8
    rdx = v15113;

    // 0x180c493d1: add rcx, r8
    rcx = v15121;

    // 0x180c493d8: sub rdx, rax
    rdx = v15141;

    // 0x180c493db: add rcx, rax
    rcx = v15149;

    // 0x180c493ef: add rax, rdx
    rax = v15179;

    // 0x180c493f9: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11984;

    // 0x180c49403: imul rdx, r12
    rdx = v15212;

    // 0x180c49407: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10585;

    // 0x180c4940e: sub rcx, rdi
    rcx = t276;

    // 0x180c49415: sub rcx, rdx
    rcx = t277;

    // 0x180c49418: mov rdx, r14
    rdx = v14932;

    // 0x180c4941b: or rdx, qword ptr [rbp - 0x28]
    rdx = v14445;

    // 0x180c49427: add rcx, rax
    rcx = v15234;

    // 0x180c4944b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v12346;

    // 0x180c49452: add r8, rcx
    r8 = v15298;

    // 0x180c49455: add rcx, qword ptr [rbp - 0x110]
    rcx = t278;

    // 0x180c4945c: imul r8, r12
    r8 = v15308;

    // 0x180c49460: mov rdi, r12
    rdi = v14668;

    // 0x180c49463: sub rcx, r8
    rcx = t279;

    // 0x180c4947a: add rax, rcx
    rax = v15356;

    // 0x180c49484: mov rsi, r13
    rsi = v14596;

    // 0x180c49487: mov r13, qword ptr [rbp - 0x108]
    r13 = v10663;

    // 0x180c4948e: mov r9, qword ptr [rbp - 0x70]
    r9 = v14333;

    // 0x180c49492: sub r13, r9
    r13 = t280;

    // 0x180c4949f: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10242;

    // 0x180c494aa: mov rbx, qword ptr [rbp - 0x68]
    rbx = v12718;

    // 0x180c494ae: sub rdx, rbx
    rdx = v15395;

    // 0x180c494b1: mov r8, rdx
    r8 = v15403;

    // 0x180c494b8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12058;

    // 0x180c494bf: imul rcx, r12
    rcx = v15419;

    // 0x180c494d1: imul rcx, qword ptr [rbp - 0x20]
    rcx = t281;

    // 0x180c494e0: add r10, rcx
    r10 = t282;

    // 0x180c494e3: imul r10, r12
    r10 = v15450;

    // 0x180c494e7: imul rdi, r13
    rdi = v15385;

    // 0x180c494eb: mov r12, qword ptr [rbp - 0x98]
    r12 = v10611;

    // 0x180c494f2: sub r12, r9
    r12 = t283;

    // 0x180c494f5: lea r15, [rdi + r9]
    r15 = t284;

    // 0x180c494f9: sub r12, rdi
    r12 = t285;

    // 0x180c494fc: sub r13, rdi
    r13 = t286;

    // 0x180c494ff: sub rax, rbx
    rax = v15397;

    // 0x180c49502: mov r9, rbx
    r9 = v15401;

    // 0x180c49505: sub rax, r8
    rax = v15494;

    // 0x180c49508: mov r11, qword ptr [rbp - 0x30]
    r11 = v13520;

    // 0x180c49510: sub rcx, r10
    rcx = t287;

    // 0x180c4951d: add r14, rcx
    r14 = t288;

    // 0x180c49524: mov rdi, r12
    rdi = v15478;

    // 0x180c4952b: add r15, r11
    r15 = v15476;

    // 0x180c4952e: sub r13, r11
    r13 = v15486;

    // 0x180c49531: sub rdi, r11
    rdi = v15540;

    // 0x180c49534: mov r11, r13
    r11 = v15554;

    // 0x180c4953c: add r15, r11
    r15 = v15546;

    // 0x180c4953f: sub rdi, r11
    rdi = v15562;

    // 0x180c4954a: add rdi, r15
    rdi = v15576;

    // 0x180c49562: mov r12b, byte ptr [rbp - 1]
    r12 = t289;

    // 0x180c49566: or r12b, byte ptr [rbp - 2]
    r12 = t290;

    // 0x180c49574: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v10650;

    // 0x180c49597: mov r13, qword ptr [rbp - 0xd8]
    r13 = v13973;

    // 0x180c4959e: or r12, r13
    r12 = v15661;

    // 0x180c495a1: imul r12, rbx
    r12 = v15651;

    // 0x180c495ae: mov r15, qword ptr [rbp - 0x78]
    r15 = v14227;

    // 0x180c495b6: sub rbx, r11
    rbx = v15651;

    // 0x180c495bf: add r12, r11
    r12 = v15727;

    // 0x180c495cf: mov r11, qword ptr [rbp - 0x88]
    r11 = v14141;

    // 0x180c495da: add rdi, rbx
    rdi = v15745;

    // 0x180c495dd: mov r12, rsi
    r12 = v15379;

    // 0x180c495eb: sub rdx, r8
    rdx = v15403;

    // 0x180c495ee: add rdi, rax
    rdi = v15514;

    // 0x180c495f1: sub rdx, rax
    rdx = v15782;

    // 0x180c495f9: add rdx, rdi
    rdx = v15790;

    // 0x180c49603: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10676;

    // 0x180c49607: mov rax, qword ptr [rbp - 0x90]
    rax = v10572;

    // 0x180c4960e: sub rdx, rax
    rdx = t291;

    // 0x180c49611: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15427;

    // 0x180c49618: sub rdx, rsi
    rdx = t292;

    // 0x180c49620: add rdx, rax
    rdx = v15843;

    // 0x180c4962b: mov rax, qword ptr [rbp - 0x120]
    rax = v10794;

    // 0x180c49632: mov rdi, qword ptr [rbp - 0x138]
    rdi = v10689;

    // 0x180c4963c: mov r8, qword ptr [rbp - 0x130]
    r8 = v10817;

    // 0x180c49647: add rdx, r8
    rdx = v15893;

    // 0x180c4964a: add rdx, qword ptr [rbp - 0x128]
    rdx = v11356;

    // 0x180c4966b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v10507;

    // 0x180c4968a: sub rdi, rax
    rdi = v15937;

    // 0x180c496a8: add rdi, rax
    rdi = v15991;

    // 0x180c496ab: add rdi, r8
    rdi = v15993;

    // 0x180c496f0: imul rax, qword ptr [rbp - 0x20]
    rax = t293;

    // 0x180c496f5: sub rcx, r14
    rcx = v15518;

    // 0x180c49702: add rdx, rcx
    rdx = t294;

    // 0x180c4970a: sub rcx, rdx
    rcx = v16071;

    // 0x180c49717: add rdi, rcx
    rdi = t295;

    // 0x180c4971f: sub rcx, rdi
    rcx = v16093;

    // 0x180c4972c: add r8, rcx
    r8 = t296;

    // 0x180c49733: add rax, qword ptr [rbp - 0xb0]
    rax = t297;

    // 0x180c4973a: add rax, r10
    rax = t298;

    // 0x180c4973d: add rax, r14
    rax = v16145;

    // 0x180c49740: add rax, rdx
    rax = v16153;

    // 0x180c49743: add rax, rdi
    rax = v16161;

    // 0x180c49746: add rax, r8
    rax = v16169;

    // 0x180c49753: add rcx, rax
    rcx = t299;

    // 0x180c49756: add rcx, qword ptr [rbp - 0x80]
    rcx = t300;

    // 0x180c49761: pop rbp
    rbp = v9257;

    // 0x18040b6bc: mov rsp, r12
    rsp = v15767;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v14467;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14766;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14999;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v15191;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v9032;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v15268;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v15360;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v15596;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9467;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9266;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v15759;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9269;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v15810;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v15863;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v9074;

    // 0x180019c50: mov r15, r8
    r15 = v16235;

    // 0x180019c53: mov rbp, rdx
    rbp = v16245;

    // 0x180019c56: mov rsi, rcx
    rsi = v16243;

    // 0x180019c59: mov r14, qword ptr [rsp + 0xd0]
    r14 = v12750;

    // 0x180019c6b: mov rdi, r9
    rdi = v16257;

    // 0x180019c6e: imul rdi, rdx
    rdi = t301;

    // 0x180019c72: mov r8, rdi
    r8 = v16423;

    // 0x180019c75: shr r8, 0x20
    r8 = t302;

    // 0x180019c79: mov rcx, rdi
    rcx = v16423;

    // 0x180019c7c: shr rcx, 0x3c
    rcx = t303;

    // 0x180019c80: shr r8, cl
    r8 = t304;

    // 0x180019c8c: mov r12, qword ptr [r15 + 8]
    r12 = 0x0;

    // 0x180019c94: mov rcx, rax
    rcx = v16462;

    // 0x180019c97: sub rcx, r12
    rcx = v16464;

    // 0x180019ca3: xor rdi, r8
    rdi = t305;

    // 0x180019ca6: imul rdi, rdx
    rdi = t306;

    // 0x180019caa: xor rdi, r9
    rdi = t307;

    // 0x180019cb2: mov r13, qword ptr [r15]
    r13 = 0x0;

    // 0x180019cb5: mov rcx, r12
    rcx = v16460;

    // 0x180019cb8: sub rcx, r13
    rcx = v16514;

    // 0x180019cc0: lea r8, [rcx + r14]
    r8 = v16417;

    // 0x180019cc4: sub rax, r13
    rax = v16462;

    // 0x180019cd1: imul rcx, rdi
    rcx = t308;

    // 0x180019cdf: xor r15, rcx
    r15 = t309;

    // 0x180019ce7: mov rbp, rax
    rbp = v16537;

    // 0x180019cea: mov ecx, r15d
    rcx = t310;

    // 0x180019cfa: imul rcx, rdi
    rcx = t311;

    // 0x180019d08: xor rdx, rcx
    rdx = t312;

    // 0x180019d0b: mov rcx, rdx
    rcx = v16591;

    // 0x180019d0e: xor rcx, rbp
    rcx = v16598;

    // 0x180019d11: add rbp, rax
    rbp = v16537;

    // 0x180019d1c: cmovbe rbp, r8
    rbp = v16535;

    // 0x180019d23: cmova rbp, rdx
    rbp = t313;

    // 0x180019d31: imul rax, rdi
    rax = t314;

    // 0x180019d44: xor rcx, r9
    rcx = t315;

    // 0x180019d47: xor rcx, rax
    rcx = t316;

    // 0x180019d54: imul rax, rdi
    rax = t317;

    // 0x180019d5f: sub r8, rax
    r8 = t318;

    // 0x180019d62: mov rdx, rbp
    rdx = v16644;

    // 0x180019d65: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t340;
    *(uint8_t*)0x7fff001feebe = t341;
    *(uint8_t*)0x7fff001feebd = t342;
    *(uint8_t*)0x7fff001feebc = t343;
    *(uint8_t*)0x7fff001feebb = t344;
    *(uint8_t*)0x7fff001feeba = t345;
    *(uint8_t*)0x7fff001feeb9 = t346;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t347;
    *(uint8_t*)0x7fff001feec6 = t348;
    *(uint8_t*)0x7fff001feec5 = t349;
    *(uint8_t*)0x7fff001feec4 = t350;
    *(uint8_t*)0x7fff001feec3 = t351;
    *(uint8_t*)0x7fff001feec2 = t352;
    *(uint8_t*)0x7fff001feec1 = t353;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t354;
    *(uint8_t*)0x7fff001feee6 = t355;
    *(uint8_t*)0x7fff001feee5 = t356;
    *(uint8_t*)0x7fff001feee4 = t357;
    *(uint8_t*)0x7fff001feee3 = t358;
    *(uint8_t*)0x7fff001feee2 = t359;
    *(uint8_t*)0x7fff001feee1 = t360;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t361;
    *(uint8_t*)0x7fff001feefe = t362;
    *(uint8_t*)0x7fff001feefd = t363;
    *(uint8_t*)0x7fff001feefc = t364;
    *(uint8_t*)0x7fff001feefb = t365;
    *(uint8_t*)0x7fff001feefa = t366;
    *(uint8_t*)0x7fff001feef9 = t367;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t368;
    *(uint8_t*)0x7fff001fef0e = t369;
    *(uint8_t*)0x7fff001fef0d = t370;
    *(uint8_t*)0x7fff001fef0c = t371;
    *(uint8_t*)0x7fff001fef0b = t372;
    *(uint8_t*)0x7fff001fef0a = t373;
    *(uint8_t*)0x7fff001fef09 = t374;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t375;
    *(uint8_t*)0x7fff001fef36 = t376;
    *(uint8_t*)0x7fff001fef35 = t377;
    *(uint8_t*)0x7fff001fef34 = t378;
    *(uint8_t*)0x7fff001fef33 = t379;
    *(uint8_t*)0x7fff001fef32 = t380;
    *(uint8_t*)0x7fff001fef31 = t381;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t389;
    *(uint8_t*)0x7fff001fef7e = t390;
    *(uint8_t*)0x7fff001fef7d = t391;
    *(uint8_t*)0x7fff001fef7c = t392;
    *(uint8_t*)0x7fff001fef7b = t393;
    *(uint8_t*)0x7fff001fef7a = t394;
    *(uint8_t*)0x7fff001fef79 = t395;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t396;
    *(uint8_t*)0x7fff001fefbe = t397;
    *(uint8_t*)0x7fff001fefbd = t398;
    *(uint8_t*)0x7fff001fefbc = t399;
    *(uint8_t*)0x7fff001fefbb = t400;
    *(uint8_t*)0x7fff001fefba = t401;
    *(uint8_t*)0x7fff001fefb9 = t402;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f200a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180036b0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180036b1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180c48372: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180c4839c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x310955b15b6c5817;

    // 0x180c483af: cmp r9, rax
    *(bytes<0>*)<sym> = 0x310955b15b6c5818;

    // 0x180c483b8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2834;

    // 0x180c483c4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2849;

    // 0x180c483d2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2864;

    // 0x180c483fc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xac8564b7313161da;

    // 0x180c48402: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2938;

    // 0x180c48418: cmp r9, rax
    *(bytes<0>*)<sym> = 0xac8564b7313161d9;

    // 0x180c48498: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd33c5630dccea843;

    // 0x180c484b3: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v3022;

    // 0x180c484dc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3067;

    // 0x180c484ea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1ba4366a3a30c697;

    // 0x180c4852e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116a7988db3ebb6a;

    // 0x180c4853e: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3287;

    // 0x180c4854a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t403;
    *(uint8_t*)0x7fff001fedee = t404;
    *(uint8_t*)0x7fff001feded = t405;
    *(uint8_t*)0x7fff001fedec = t406;
    *(uint8_t*)0x7fff001fedeb = t407;
    *(uint8_t*)0x7fff001fedea = t408;
    *(uint8_t*)0x7fff001fede9 = t409;
    *(uint64_t*)0x7fff001fede8 = v3300;

    // 0x180c48553: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t410;
    *(uint8_t*)0x7fff001fed36 = t411;
    *(uint8_t*)0x7fff001fed35 = t412;
    *(uint8_t*)0x7fff001fed34 = t413;
    *(uint8_t*)0x7fff001fed33 = t414;
    *(uint8_t*)0x7fff001fed32 = t415;
    *(uint8_t*)0x7fff001fed31 = t416;
    *(uint64_t*)0x7fff001fed30 = v3313;

    // 0x180c4855f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3326;

    // 0x180c4856b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t417;
    *(uint8_t*)0x7fff001fed8e = t418;
    *(uint8_t*)0x7fff001fed8d = t419;
    *(uint8_t*)0x7fff001fed8c = t420;
    *(uint8_t*)0x7fff001fed8b = t421;
    *(uint8_t*)0x7fff001fed8a = t422;
    *(uint8_t*)0x7fff001fed89 = t423;
    *(uint64_t*)0x7fff001fed88 = v3339;

    // 0x180c4857a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t424;
    *(uint8_t*)0x7fff001feda6 = t425;
    *(uint8_t*)0x7fff001feda5 = t426;
    *(uint8_t*)0x7fff001feda4 = t427;
    *(uint8_t*)0x7fff001feda3 = t428;
    *(uint8_t*)0x7fff001feda2 = t429;
    *(uint8_t*)0x7fff001feda1 = t430;
    *(uint64_t*)0x7fff001feda0 = v3352;

    // 0x180c48589: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t431;
    *(uint8_t*)0x7fff001fed1e = t432;
    *(uint8_t*)0x7fff001fed1d = t433;
    *(uint8_t*)0x7fff001fed1c = t434;
    *(uint8_t*)0x7fff001fed1b = t435;
    *(uint8_t*)0x7fff001fed1a = t436;
    *(uint8_t*)0x7fff001fed19 = t437;
    *(uint64_t*)0x7fff001fed18 = v3365;

    // 0x180c48598: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t438;
    *(uint8_t*)0x7fff001fed26 = t439;
    *(uint8_t*)0x7fff001fed25 = t440;
    *(uint8_t*)0x7fff001fed24 = t441;
    *(uint8_t*)0x7fff001fed23 = t442;
    *(uint8_t*)0x7fff001fed22 = t443;
    *(uint8_t*)0x7fff001fed21 = t444;
    *(uint64_t*)0x7fff001fed20 = v3378;

    // 0x180c485a7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t445;
    *(uint8_t*)0x7fff001fed9e = t446;
    *(uint8_t*)0x7fff001fed9d = t447;
    *(uint8_t*)0x7fff001fed9c = t448;
    *(uint8_t*)0x7fff001fed9b = t449;
    *(uint8_t*)0x7fff001fed9a = t450;
    *(uint8_t*)0x7fff001fed99 = t451;
    *(uint64_t*)0x7fff001fed98 = v3391;

    // 0x180c485b6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t452;
    *(uint8_t*)0x7fff001fedf6 = t453;
    *(uint8_t*)0x7fff001fedf5 = t454;
    *(uint8_t*)0x7fff001fedf4 = t455;
    *(uint8_t*)0x7fff001fedf3 = t456;
    *(uint8_t*)0x7fff001fedf2 = t457;
    *(uint8_t*)0x7fff001fedf1 = t458;
    *(uint64_t*)0x7fff001fedf0 = v3404;

    // 0x180c485c2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3417;

    // 0x180c485ce: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t459;
    *(uint8_t*)0x7fff001fed7e = t460;
    *(uint8_t*)0x7fff001fed7d = t461;
    *(uint8_t*)0x7fff001fed7c = t462;
    *(uint8_t*)0x7fff001fed7b = t463;
    *(uint8_t*)0x7fff001fed7a = t464;
    *(uint8_t*)0x7fff001fed79 = t465;
    *(uint64_t*)0x7fff001fed78 = v3430;

    // 0x180c485dd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t466;
    *(uint8_t*)0x7fff001fed2e = t467;
    *(uint8_t*)0x7fff001fed2d = t468;
    *(uint8_t*)0x7fff001fed2c = t469;
    *(uint8_t*)0x7fff001fed2b = t470;
    *(uint8_t*)0x7fff001fed2a = t471;
    *(uint8_t*)0x7fff001fed29 = t472;
    *(uint64_t*)0x7fff001fed28 = v3443;

    // 0x180c485ec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t473;
    *(uint8_t*)0x7fff001fedde = t474;
    *(uint8_t*)0x7fff001feddd = t475;
    *(uint8_t*)0x7fff001feddc = t476;
    *(uint8_t*)0x7fff001feddb = t477;
    *(uint8_t*)0x7fff001fedda = t478;
    *(uint8_t*)0x7fff001fedd9 = t479;
    *(uint64_t*)0x7fff001fedd8 = v3456;

    // 0x180c485f8: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3469;

    // 0x180c48611: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001fece7 = t431;
    *(uint8_t*)0x7fff001fece6 = t432;
    *(uint8_t*)0x7fff001fece5 = t433;
    *(uint8_t*)0x7fff001fece4 = t434;
    *(uint8_t*)0x7fff001fece3 = t435;
    *(uint8_t*)0x7fff001fece2 = t436;
    *(uint8_t*)0x7fff001fece1 = t437;
    *(uint64_t*)0x7fff001fece0 = v3365;

    // 0x180c4861e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v3499;

    // 0x180c4866b: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v3574;

    // 0x180c4867f: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v3597;

    // 0x180c486c6: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t438;
    *(uint8_t*)0x7fff001fece6 = t439;
    *(uint8_t*)0x7fff001fece5 = t440;
    *(uint8_t*)0x7fff001fece4 = t441;
    *(uint8_t*)0x7fff001fece3 = t442;
    *(uint8_t*)0x7fff001fece2 = t443;
    *(uint8_t*)0x7fff001fece1 = t444;
    *(uint64_t*)0x7fff001fece0 = v3378;

    // 0x180c486fe: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t466;
    *(uint8_t*)0x7fff001fece6 = t467;
    *(uint8_t*)0x7fff001fece5 = t468;
    *(uint8_t*)0x7fff001fece4 = t469;
    *(uint8_t*)0x7fff001fece3 = t470;
    *(uint8_t*)0x7fff001fece2 = t471;
    *(uint8_t*)0x7fff001fece1 = t472;
    *(uint64_t*)0x7fff001fece0 = v3443;

    // 0x180c4873a: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v3797;

    // 0x180c48772: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fece7 = t459;
    *(uint8_t*)0x7fff001fece6 = t460;
    *(uint8_t*)0x7fff001fece5 = t461;
    *(uint8_t*)0x7fff001fece4 = t462;
    *(uint8_t*)0x7fff001fece3 = t463;
    *(uint8_t*)0x7fff001fece2 = t464;
    *(uint8_t*)0x7fff001fece1 = t465;
    *(uint64_t*)0x7fff001fece0 = v3430;

    // 0x180c487ae: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t480;
    *(uint8_t*)0x7fff001fece6 = t481;
    *(uint8_t*)0x7fff001fece5 = t482;
    *(uint8_t*)0x7fff001fece4 = t483;
    *(uint8_t*)0x7fff001fece3 = t484;
    *(uint8_t*)0x7fff001fece2 = t485;
    *(uint8_t*)0x7fff001fece1 = t486;
    *(uint64_t*)0x7fff001fece0 = v3923;

    // 0x180c487ea: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fece7 = t487;
    *(uint8_t*)0x7fff001fece6 = t488;
    *(uint8_t*)0x7fff001fece5 = t489;
    *(uint8_t*)0x7fff001fece4 = t490;
    *(uint8_t*)0x7fff001fece3 = t491;
    *(uint8_t*)0x7fff001fece2 = t492;
    *(uint8_t*)0x7fff001fece1 = t493;
    *(uint64_t*)0x7fff001fece0 = v3987;

    // 0x180c48826: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t494;
    *(uint8_t*)0x7fff001fece6 = t495;
    *(uint8_t*)0x7fff001fece5 = t496;
    *(uint8_t*)0x7fff001fece4 = t497;
    *(uint8_t*)0x7fff001fece3 = t498;
    *(uint8_t*)0x7fff001fece2 = t499;
    *(uint8_t*)0x7fff001fece1 = t500;
    *(uint64_t*)0x7fff001fece0 = v4051;

    // 0x180c48869: mov qword ptr [rbp - 0x128], r15
    *(uint64_t*)0x7fff001fed08 = v4136;

    // 0x180c48887: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb0e333847ddf45;

    // 0x180c4889a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xcb0e333847ddf46;

    // 0x180c488a6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4193;

    // 0x180c4891e: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x180c4892f: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v4191;

    // 0x180c48936: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4350;

    // 0x180c4898c: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v4445;

    // 0x180c489b7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4271;

    // 0x180c489c6: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489cf: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489ff: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a07: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a18: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a42: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v4764;

    // 0x180c48a96: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4838;

    // 0x180c48ab8: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48abf: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48ae9: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aef: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aff: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48b1e: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v5126;

    // 0x180c48b25: mov dword ptr [r15 + r10], edi
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x180c48bd1: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v5327;

    // 0x180c48c64: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5498;

    // 0x180c48c83: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = t501;
    *(uint8_t*)0x7fff001ff026 = t502;
    *(uint8_t*)0x7fff001ff025 = t503;
    *(uint8_t*)0x7fff001ff024 = t504;
    *(uint8_t*)0x7fff001ff023 = t505;
    *(uint8_t*)0x7fff001ff022 = t506;
    *(uint8_t*)0x7fff001ff021 = t507;
    *(uint64_t*)0x7fff001ff020 = v5530;

    // 0x180c48de6: cmp rbx, rax
    *(bytes<0>*)<sym> = t508;

    // 0x180c48e26: and esi, edx
    *(bytes<0>*)<sym> = t509;

    // 0x180c48e28: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t510;
    *(uint8_t*)0x7fff001fee16 = t511;
    *(uint8_t*)0x7fff001fee15 = t512;
    *(uint8_t*)0x7fff001fee14 = t513;
    *(uint8_t*)0x7fff001fee13 = t514;
    *(uint8_t*)0x7fff001fee12 = t515;
    *(uint8_t*)0x7fff001fee11 = t516;
    *(uint64_t*)0x7fff001fee10 = v6016;

    // 0x180c48f0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc8b86eacb0ee0c6e;

    // 0x180c48f22: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6300;

    // 0x180c48f52: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6369;

    // 0x180c4903c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6637;

    // 0x180c49089: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaf0618daab23551a;

    // 0x180c490cc: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6806;

    // 0x180c49137: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v6753;

    // 0x180c4916a: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7007;

    // 0x180c49199: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v6921;

    // 0x180c491a3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t517;
    *(uint8_t*)0x7fff001fedb6 = t518;
    *(uint8_t*)0x7fff001fedb5 = t519;
    *(uint8_t*)0x7fff001fedb4 = t520;
    *(uint8_t*)0x7fff001fedb3 = t521;
    *(uint8_t*)0x7fff001fedb2 = t522;
    *(uint8_t*)0x7fff001fedb1 = t523;
    *(uint64_t*)0x7fff001fedb0 = v7085;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t524;

    // 0x180c491cf: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t525;
    *(uint8_t*)0x7fff001fedc6 = t526;
    *(uint8_t*)0x7fff001fedc5 = t527;
    *(uint8_t*)0x7fff001fedc4 = t528;
    *(uint8_t*)0x7fff001fedc3 = t421;
    *(uint8_t*)0x7fff001fedc2 = t422;
    *(uint8_t*)0x7fff001fedc1 = t423;
    *(uint64_t*)0x7fff001fedc0 = v7113;

    // 0x180c491ed: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v7196;

    // 0x180c491fe: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7225;

    // 0x180c4924d: and eax, 0x3050e50
    *(bytes<0>*)<sym> = t529;

    // 0x180c49257: cmp rdx, r8
    *(bytes<0>*)<sym> = t530;

    // 0x180c4925d: or ecx, eax
    *(bytes<0>*)<sym> = t531;

    // 0x180c4925f: cmp r8, r12
    *(bytes<0>*)<sym> = t532;

    // 0x180c49269: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t517;
    *(uint8_t*)0x7fff001fee46 = t518;
    *(uint8_t*)0x7fff001fee45 = t519;
    *(uint8_t*)0x7fff001fee44 = t520;
    *(uint8_t*)0x7fff001fee43 = t521;
    *(uint8_t*)0x7fff001fee42 = t522;
    *(uint8_t*)0x7fff001fee41 = t523;
    *(uint64_t*)0x7fff001fee40 = v7085;

    // 0x180c4926d: adc edi, 0
    *(bytes<0>*)<sym> = t533;

    // 0x180c49270: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t534;
    *(uint8_t*)0x7fff001fee4e = t535;
    *(uint8_t*)0x7fff001fee4d = t536;
    *(uint8_t*)0x7fff001fee4c = t537;
    *(uint8_t*)0x7fff001fee4b = t538;
    *(uint8_t*)0x7fff001fee4a = t539;
    *(uint8_t*)0x7fff001fee49 = t540;
    *(uint64_t*)0x7fff001fee48 = v7247;

    // 0x180c49274: sub edi, ecx
    *(bytes<0>*)<sym> = t541;

    // 0x180c49276: add edi, 0x3828728
    *(bytes<0>*)<sym> = t542;

    // 0x180c492cb: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t543;
    *(uint8_t*)0x7fff001fee7e = t544;
    *(uint8_t*)0x7fff001fee7d = t545;
    *(uint8_t*)0x7fff001fee7c = t546;
    *(uint8_t*)0x7fff001fee7b = t547;
    *(uint8_t*)0x7fff001fee7a = t548;
    *(uint8_t*)0x7fff001fee79 = t549;
    *(uint64_t*)0x7fff001fee78 = v7551;

    // 0x180c492f0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c492fd: cmp r8, rsi
    *(bytes<0>*)<sym> = v7594;

    // 0x180c49352: mov qword ptr [rbp - 0xd0], rbx
    *(uint64_t*)0x7fff001fed60 = v7545;

    // 0x180c4935c: mov qword ptr [r13 + 0x78], rdx
    *(uint64_t*)0x7fff001feeb8 = v7784;

    // 0x180c493f2: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t550;
    *(uint8_t*)0x7fff001feec6 = t551;
    *(uint8_t*)0x7fff001feec5 = t552;
    *(uint8_t*)0x7fff001feec4 = t553;
    *(uint8_t*)0x7fff001feec3 = t554;
    *(uint8_t*)0x7fff001feec2 = t555;
    *(uint8_t*)0x7fff001feec1 = t556;
    *(uint64_t*)0x7fff001feec0 = v7976;

    // 0x180c49423: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8031;

    // 0x180c4942a: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t557;
    *(uint8_t*)0x7fff001feee6 = t558;
    *(uint8_t*)0x7fff001feee5 = t559;
    *(uint8_t*)0x7fff001feee4 = t560;
    *(uint8_t*)0x7fff001feee3 = t561;
    *(uint8_t*)0x7fff001feee2 = t562;
    *(uint8_t*)0x7fff001feee1 = t563;
    *(uint64_t*)0x7fff001feee0 = v8053;

    // 0x180c4947d: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t564;
    *(uint8_t*)0x7fff001feefe = t565;
    *(uint8_t*)0x7fff001feefd = t566;
    *(uint8_t*)0x7fff001feefc = t567;
    *(uint8_t*)0x7fff001feefb = t568;
    *(uint8_t*)0x7fff001feefa = t569;
    *(uint8_t*)0x7fff001feef9 = t570;
    *(uint64_t*)0x7fff001feef8 = v8145;

    // 0x180c494c3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t571;
    *(uint8_t*)0x7fff001fedfe = t572;
    *(uint8_t*)0x7fff001fedfd = t573;
    *(uint8_t*)0x7fff001fedfc = t574;
    *(uint8_t*)0x7fff001fedfb = t575;
    *(uint8_t*)0x7fff001fedfa = t576;
    *(uint8_t*)0x7fff001fedf9 = t577;
    *(uint64_t*)0x7fff001fedf8 = v8212;

    // 0x180c4954d: mov qword ptr [rsi + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t578;
    *(uint8_t*)0x7fff001fef0e = t579;
    *(uint8_t*)0x7fff001fef0d = t580;
    *(uint8_t*)0x7fff001fef0c = t581;
    *(uint8_t*)0x7fff001fef0b = t582;
    *(uint8_t*)0x7fff001fef0a = t583;
    *(uint8_t*)0x7fff001fef09 = t584;
    *(uint64_t*)0x7fff001fef08 = v8381;

    // 0x180c495e0: mov qword ptr [rsi + 0x120], rdi
    *(uint64_t*)0x7fff001fef60 = v8544;

    // 0x180c495fc: mov qword ptr [rsi + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8595;

    // 0x180c49623: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t585;
    *(uint8_t*)0x7fff001fefbe = t586;
    *(uint8_t*)0x7fff001fefbd = t587;
    *(uint8_t*)0x7fff001fefbc = t588;
    *(uint8_t*)0x7fff001fefbb = t589;
    *(uint8_t*)0x7fff001fefba = t590;
    *(uint8_t*)0x7fff001fefb9 = t591;
    *(uint64_t*)0x7fff001fefb8 = v8648;

    // 0x180c49651: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8690;

    // 0x180c49659: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8671;

    // 0x180c496ae: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v8786;

    // 0x180c496c0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8805;

    // 0x180c496d2: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8818;

    // 0x180c496de: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v8831;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = t592;
    *(uint8_t*)0x7fff001feff6 = t593;
    *(uint8_t*)0x7fff001feff5 = t594;
    *(uint8_t*)0x7fff001feff4 = t595;
    *(uint8_t*)0x7fff001feff3 = t596;
    *(uint8_t*)0x7fff001feff2 = t597;
    *(uint8_t*)0x7fff001feff1 = t598;
    *(uint64_t*)0x7fff001feff0 = v9036;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v9040;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t606;
    *(uint8_t*)0x7fff001fefe6 = t607;
    *(uint8_t*)0x7fff001fefe5 = t608;
    *(uint8_t*)0x7fff001fefe4 = t609;
    *(uint8_t*)0x7fff001fefe3 = t610;
    *(uint8_t*)0x7fff001fefe2 = t611;
    *(uint8_t*)0x7fff001fefe1 = t612;
    *(uint64_t*)0x7fff001fefe0 = v9060;

    // 0x180019c46: push r12
    *(uint64_t*)0x7fff001fefd8 = v9050;

    // 0x180019c48: push rsi
    *(uint64_t*)0x7fff001fefd0 = v9056;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t613;
    *(uint8_t*)0x7fff001fefce = t614;
    *(uint8_t*)0x7fff001fefcd = t615;
    *(uint8_t*)0x7fff001fefcc = t616;
    *(uint8_t*)0x7fff001fefcb = t617;
    *(uint8_t*)0x7fff001fefca = t618;
    *(uint8_t*)0x7fff001fefc9 = t619;
    *(uint64_t*)0x7fff001fefc8 = v9014;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t620;
    *(uint8_t*)0x7fff001fefc6 = t621;
    *(uint8_t*)0x7fff001fefc5 = t622;
    *(uint8_t*)0x7fff001fefc4 = t623;
    *(uint8_t*)0x7fff001fefc3 = t624;
    *(uint8_t*)0x7fff001fefc2 = t625;
    *(uint8_t*)0x7fff001fefc1 = t626;
    *(uint64_t*)0x7fff001fefc0 = v9070;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t627;
    *(uint8_t*)0x7fff001fefbe = t628;
    *(uint8_t*)0x7fff001fefbd = t629;
    *(uint8_t*)0x7fff001fefbc = t630;
    *(uint8_t*)0x7fff001fefbb = t631;
    *(uint8_t*)0x7fff001fefba = t632;
    *(uint8_t*)0x7fff001fefb9 = t633;
    *(uint64_t*)0x7fff001fefb8 = v9048;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v9202;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t634;
    *(uint8_t*)0x7fff001fee4e = t635;
    *(uint8_t*)0x7fff001fee4d = t636;
    *(uint8_t*)0x7fff001fee4c = t637;
    *(uint8_t*)0x7fff001fee4b = t638;
    *(uint8_t*)0x7fff001fee4a = t639;
    *(uint8_t*)0x7fff001fee49 = t640;
    *(uint64_t*)0x7fff001fee48 = v9260;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v9068;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v9329;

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
    *(uint8_t*)0x7fff001fee7f = t641;
    *(uint8_t*)0x7fff001fee7e = t642;
    *(uint8_t*)0x7fff001fee7d = t643;
    *(uint8_t*)0x7fff001fee7c = t644;
    *(uint8_t*)0x7fff001fee7b = t645;
    *(uint8_t*)0x7fff001fee7a = t646;
    *(uint8_t*)0x7fff001fee79 = t647;
    *(uint64_t*)0x7fff001fee78 = v9230;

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
    *(uint64_t*)0x7fff001fee28 = v9343;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v9254;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v9454;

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
    *(uint8_t*)0x7fff001feebf = t655;
    *(uint8_t*)0x7fff001feebe = t656;
    *(uint8_t*)0x7fff001feebd = t657;
    *(uint8_t*)0x7fff001feebc = t658;
    *(uint8_t*)0x7fff001feebb = t659;
    *(uint8_t*)0x7fff001feeba = t660;
    *(uint8_t*)0x7fff001feeb9 = t661;
    *(uint64_t*)0x7fff001feeb8 = v9223;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint64_t*)0x7fff001feec0 = v9204;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9032;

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
    *(uint8_t*)0x7fff001feee7 = t662;
    *(uint8_t*)0x7fff001feee6 = t663;
    *(uint8_t*)0x7fff001feee5 = t664;
    *(uint8_t*)0x7fff001feee4 = t665;
    *(uint8_t*)0x7fff001feee3 = t666;
    *(uint8_t*)0x7fff001feee2 = t667;
    *(uint8_t*)0x7fff001feee1 = t668;
    *(uint64_t*)0x7fff001feee0 = v9275;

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
    *(uint8_t*)0x7fff001feeff = t669;
    *(uint8_t*)0x7fff001feefe = t670;
    *(uint8_t*)0x7fff001feefd = t671;
    *(uint8_t*)0x7fff001feefc = t672;
    *(uint8_t*)0x7fff001feefb = t673;
    *(uint8_t*)0x7fff001feefa = t674;
    *(uint8_t*)0x7fff001feef9 = t675;
    *(uint64_t*)0x7fff001feef8 = v9272;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v9470;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9618;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t676;
    *(uint8_t*)0x7fff001fef0e = t677;
    *(uint8_t*)0x7fff001fef0d = t678;
    *(uint8_t*)0x7fff001fef0c = t679;
    *(uint8_t*)0x7fff001fef0b = t680;
    *(uint8_t*)0x7fff001fef0a = t681;
    *(uint8_t*)0x7fff001fef09 = t682;
    *(uint64_t*)0x7fff001fef08 = v9042;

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
    *(uint8_t*)0x7fff001fef37 = t683;
    *(uint8_t*)0x7fff001fef36 = t684;
    *(uint8_t*)0x7fff001fef35 = t685;
    *(uint8_t*)0x7fff001fef34 = t686;
    *(uint8_t*)0x7fff001fef33 = t687;
    *(uint8_t*)0x7fff001fef32 = t688;
    *(uint8_t*)0x7fff001fef31 = t689;
    *(uint64_t*)0x7fff001fef30 = v9467;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9266;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint64_t*)0x7fff001fef60 = v9263;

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
    *(uint8_t*)0x7fff001fef7f = t690;
    *(uint8_t*)0x7fff001fef7e = t691;
    *(uint8_t*)0x7fff001fef7d = t692;
    *(uint8_t*)0x7fff001fef7c = t693;
    *(uint8_t*)0x7fff001fef7b = t694;
    *(uint8_t*)0x7fff001fef7a = t695;
    *(uint8_t*)0x7fff001fef79 = t696;
    *(uint64_t*)0x7fff001fef78 = v9269;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v9631;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t697;
    *(uint8_t*)0x7fff001fefbe = t698;
    *(uint8_t*)0x7fff001fefbd = t699;
    *(uint8_t*)0x7fff001fefbc = t700;
    *(uint8_t*)0x7fff001fefbb = t701;
    *(uint8_t*)0x7fff001fefba = t702;
    *(uint8_t*)0x7fff001fefb9 = t703;
    *(uint64_t*)0x7fff001fefb8 = v9257;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v9074;

    // 0x1803a6e85: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9897;

    // 0x180cf55b3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9930;

    // 0x180cf55c4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9951;

    // 0x180c48372: push rbp
    *(uint8_t*)0x7fff001fee37 = t697;
    *(uint8_t*)0x7fff001fee36 = t698;
    *(uint8_t*)0x7fff001fee35 = t699;
    *(uint8_t*)0x7fff001fee34 = t700;
    *(uint8_t*)0x7fff001fee33 = t701;
    *(uint8_t*)0x7fff001fee32 = t702;
    *(uint8_t*)0x7fff001fee31 = t703;
    *(uint64_t*)0x7fff001fee30 = v9257;

    // 0x180c4839c: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1bb920b85b6b8379;

    // 0x180c483af: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1bb920b85b6b837a;

    // 0x180c483b8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10054;

    // 0x180c483c4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10069;

    // 0x180c483d2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10084;

    // 0x180c483fc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97352fbe31308d3c;

    // 0x180c48402: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v10158;

    // 0x180c48418: cmp r9, rax
    *(bytes<0>*)<sym> = 0x97352fbe31308d3b;

    // 0x180c48485: mov byte ptr [rbp - 2], cl
    *(uint8_t*)0x7fff001fee2e = 0x6a;

    // 0x180c48498: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xd33c5630dccea843;

    // 0x180c4849f: mov dword ptr [rbp - 0x70], r14d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180c484b3: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10242;

    // 0x180c484dc: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v10287;

    // 0x180c484ea: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x1ba4366a3a30c697;

    // 0x180c4852e: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x116a7988db3ebb6a;

    // 0x180c4853e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x90;
    *(uint8_t*)0x7fff001fed76 = 0xc8;
    *(uint8_t*)0x7fff001fed75 = 0xd3;
    *(uint8_t*)0x7fff001fed74 = 0x44;
    *(uint8_t*)0x7fff001fed73 = 0xc7;
    *(uint8_t*)0x7fff001fed72 = 0x7a;
    *(uint8_t*)0x7fff001fed71 = 0x8b;
    *(uint64_t*)0x7fff001fed70 = v10507;

    // 0x180c4854a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t704;
    *(uint8_t*)0x7fff001fedee = t705;
    *(uint8_t*)0x7fff001feded = t706;
    *(uint8_t*)0x7fff001fedec = t707;
    *(uint8_t*)0x7fff001fedeb = t708;
    *(uint8_t*)0x7fff001fedea = t709;
    *(uint8_t*)0x7fff001fede9 = t710;
    *(uint64_t*)0x7fff001fede8 = v10520;

    // 0x180c48553: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t711;
    *(uint8_t*)0x7fff001fed36 = t712;
    *(uint8_t*)0x7fff001fed35 = t713;
    *(uint8_t*)0x7fff001fed34 = t714;
    *(uint8_t*)0x7fff001fed33 = t715;
    *(uint8_t*)0x7fff001fed32 = t716;
    *(uint8_t*)0x7fff001fed31 = t717;
    *(uint64_t*)0x7fff001fed30 = v10533;

    // 0x180c4855f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x7f;
    *(uint8_t*)0x7fff001fed82 = 0xff;
    *(uint8_t*)0x7fff001fed81 = 0xb6;
    *(uint64_t*)0x7fff001fed80 = v10546;

    // 0x180c4856b: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t718;
    *(uint8_t*)0x7fff001fed8e = t719;
    *(uint8_t*)0x7fff001fed8d = t720;
    *(uint8_t*)0x7fff001fed8c = t721;
    *(uint8_t*)0x7fff001fed8b = t722;
    *(uint8_t*)0x7fff001fed8a = t723;
    *(uint8_t*)0x7fff001fed89 = t724;
    *(uint64_t*)0x7fff001fed88 = v10559;

    // 0x180c4857a: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x94;
    *(uint8_t*)0x7fff001feda6 = 0xd0;
    *(uint8_t*)0x7fff001feda5 = 0x49;
    *(uint8_t*)0x7fff001feda4 = 0xbb;
    *(uint8_t*)0x7fff001feda3 = 0x13;
    *(uint8_t*)0x7fff001feda2 = 0x31;
    *(uint8_t*)0x7fff001feda1 = 0x11;
    *(uint64_t*)0x7fff001feda0 = v10572;

    // 0x180c48589: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t725;
    *(uint8_t*)0x7fff001fed1e = t726;
    *(uint8_t*)0x7fff001fed1d = t727;
    *(uint8_t*)0x7fff001fed1c = t728;
    *(uint8_t*)0x7fff001fed1b = t729;
    *(uint8_t*)0x7fff001fed1a = t730;
    *(uint8_t*)0x7fff001fed19 = t731;
    *(uint64_t*)0x7fff001fed18 = v10585;

    // 0x180c48598: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t732;
    *(uint8_t*)0x7fff001fed26 = t733;
    *(uint8_t*)0x7fff001fed25 = t734;
    *(uint8_t*)0x7fff001fed24 = t735;
    *(uint8_t*)0x7fff001fed23 = t736;
    *(uint8_t*)0x7fff001fed22 = t737;
    *(uint8_t*)0x7fff001fed21 = t738;
    *(uint64_t*)0x7fff001fed20 = v10598;

    // 0x180c485a7: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t739;
    *(uint8_t*)0x7fff001fed9e = t740;
    *(uint8_t*)0x7fff001fed9d = t741;
    *(uint8_t*)0x7fff001fed9c = t742;
    *(uint8_t*)0x7fff001fed9b = t743;
    *(uint8_t*)0x7fff001fed9a = t744;
    *(uint8_t*)0x7fff001fed99 = t745;
    *(uint64_t*)0x7fff001fed98 = v10611;

    // 0x180c485b6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t746;
    *(uint8_t*)0x7fff001fedf6 = t747;
    *(uint8_t*)0x7fff001fedf5 = t748;
    *(uint8_t*)0x7fff001fedf4 = t749;
    *(uint8_t*)0x7fff001fedf3 = t750;
    *(uint8_t*)0x7fff001fedf2 = t751;
    *(uint8_t*)0x7fff001fedf1 = t752;
    *(uint64_t*)0x7fff001fedf0 = v10624;

    // 0x180c485c2: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v10637;

    // 0x180c485ce: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10650;

    // 0x180c485dd: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t753;
    *(uint8_t*)0x7fff001fed2e = t754;
    *(uint8_t*)0x7fff001fed2d = t755;
    *(uint8_t*)0x7fff001fed2c = t756;
    *(uint8_t*)0x7fff001fed2b = t757;
    *(uint8_t*)0x7fff001fed2a = t758;
    *(uint8_t*)0x7fff001fed29 = t759;
    *(uint64_t*)0x7fff001fed28 = v10663;

    // 0x180c485ec: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t760;
    *(uint8_t*)0x7fff001fedde = t761;
    *(uint8_t*)0x7fff001feddd = t762;
    *(uint8_t*)0x7fff001feddc = t763;
    *(uint8_t*)0x7fff001feddb = t764;
    *(uint8_t*)0x7fff001fedda = t765;
    *(uint8_t*)0x7fff001fedd9 = t766;
    *(uint64_t*)0x7fff001fedd8 = v10676;

    // 0x180c485f8: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v10689;

    // 0x180c48611: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001fece7 = t725;
    *(uint8_t*)0x7fff001fece6 = t726;
    *(uint8_t*)0x7fff001fece5 = t727;
    *(uint8_t*)0x7fff001fece4 = t728;
    *(uint8_t*)0x7fff001fece3 = t729;
    *(uint8_t*)0x7fff001fece2 = t730;
    *(uint8_t*)0x7fff001fece1 = t731;
    *(uint64_t*)0x7fff001fece0 = v10585;

    // 0x180c4861e: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v10719;

    // 0x180c4866b: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10794;

    // 0x180c4867f: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10817;

    // 0x180c486c6: mov qword ptr [rsi + rax], rcx
    *(uint8_t*)0x7fff001fece7 = t732;
    *(uint8_t*)0x7fff001fece6 = t733;
    *(uint8_t*)0x7fff001fece5 = t734;
    *(uint8_t*)0x7fff001fece4 = t735;
    *(uint8_t*)0x7fff001fece3 = t736;
    *(uint8_t*)0x7fff001fece2 = t737;
    *(uint8_t*)0x7fff001fece1 = t738;
    *(uint64_t*)0x7fff001fece0 = v10598;

    // 0x180c486fe: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t753;
    *(uint8_t*)0x7fff001fece6 = t754;
    *(uint8_t*)0x7fff001fece5 = t755;
    *(uint8_t*)0x7fff001fece4 = t756;
    *(uint8_t*)0x7fff001fece3 = t757;
    *(uint8_t*)0x7fff001fece2 = t758;
    *(uint8_t*)0x7fff001fece1 = t759;
    *(uint64_t*)0x7fff001fece0 = v10663;

    // 0x180c4873a: mov qword ptr [rsi + rax], rcx
    *(uint64_t*)0x7fff001fece0 = v11017;

    // 0x180c48772: mov qword ptr [rcx + rax], r13
    *(uint64_t*)0x7fff001fece0 = v10650;

    // 0x180c487ae: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t767;
    *(uint8_t*)0x7fff001fece6 = t768;
    *(uint8_t*)0x7fff001fece5 = t769;
    *(uint8_t*)0x7fff001fece4 = t770;
    *(uint8_t*)0x7fff001fece3 = t771;
    *(uint8_t*)0x7fff001fece2 = t772;
    *(uint8_t*)0x7fff001fece1 = t773;
    *(uint64_t*)0x7fff001fece0 = v11143;

    // 0x180c487ea: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fece7 = t774;
    *(uint8_t*)0x7fff001fece6 = t775;
    *(uint8_t*)0x7fff001fece5 = t776;
    *(uint8_t*)0x7fff001fece4 = t777;
    *(uint8_t*)0x7fff001fece3 = t778;
    *(uint8_t*)0x7fff001fece2 = t779;
    *(uint8_t*)0x7fff001fece1 = t780;
    *(uint64_t*)0x7fff001fece0 = v11207;

    // 0x180c48826: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fece7 = t781;
    *(uint8_t*)0x7fff001fece6 = t782;
    *(uint8_t*)0x7fff001fece5 = t783;
    *(uint8_t*)0x7fff001fece4 = t784;
    *(uint8_t*)0x7fff001fece3 = t785;
    *(uint8_t*)0x7fff001fece2 = t786;
    *(uint8_t*)0x7fff001fece1 = t787;
    *(uint64_t*)0x7fff001fece0 = v11271;

    // 0x180c48861: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint8_t*)0x7fff001fece8 = 0x0;
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint128_t*)0x7fff001fece0 = 0x0;

    // 0x180c48869: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11356;

    // 0x180c48887: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf760ae3a847d0aa7;

    // 0x180c4888a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180c4889a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf760ae3a847d0aa8;

    // 0x180c488a6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11413;

    // 0x180c4891e: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v9893;

    // 0x180c4892f: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x4b;
    *(uint8_t*)0x7fff001fede6 = 0x42;
    *(uint8_t*)0x7fff001fede5 = 0xdd;
    *(uint8_t*)0x7fff001fede4 = 0xe5;
    *(uint8_t*)0x7fff001fede3 = 0xf9;
    *(uint8_t*)0x7fff001fede2 = 0xc2;
    *(uint8_t*)0x7fff001fede1 = 0x55;
    *(uint64_t*)0x7fff001fede0 = v11411;

    // 0x180c48936: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v11570;

    // 0x180c4898c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xb7;
    *(uint8_t*)0x7fff001fed3e = 0x9f;
    *(uint8_t*)0x7fff001fed3d = 0xc8;
    *(uint8_t*)0x7fff001fed3c = 0x47;
    *(uint8_t*)0x7fff001fed3b = 0xb6;
    *(uint8_t*)0x7fff001fed3a = 0x5;
    *(uint8_t*)0x7fff001fed39 = 0xec;
    *(uint64_t*)0x7fff001fed38 = v11665;

    // 0x180c489b7: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v11491;

    // 0x180c489c6: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489cf: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c489ff: cmp si, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a07: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a18: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48a42: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11984;

    // 0x180c48a5b: mov dword ptr [rax + rcx], r10d
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint8_t*)0x7fff001ff058 = 0x0;
    *(uint32_t*)0x7fff001ff058 = 0x0;

    // 0x180c48a96: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v12058;

    // 0x180c48ab8: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48abf: cmp di, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48ae9: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aef: test r11d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48aff: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c48b1e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12346;

    // 0x180c48b25: mov dword ptr [r15 + r10], edi
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint32_t*)0x7fff001ff08c = 0x0;

    // 0x180c48bd1: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v12547;

    // 0x180c48c64: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12718;

    // 0x180c48c83: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v12750;

    // 0x180c48de6: cmp rbx, rax
    *(bytes<0>*)<sym> = t788;

    // 0x180c48e26: and esi, edx
    *(bytes<0>*)<sym> = t789;

    // 0x180c48e28: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t790;
    *(uint8_t*)0x7fff001fee16 = t791;
    *(uint8_t*)0x7fff001fee15 = t792;
    *(uint8_t*)0x7fff001fee14 = t793;
    *(uint8_t*)0x7fff001fee13 = t794;
    *(uint8_t*)0x7fff001fee12 = t795;
    *(uint8_t*)0x7fff001fee11 = t796;
    *(uint64_t*)0x7fff001fee10 = v13236;

    // 0x180c48f0e: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc8b86eacb0ee0c6e;

    // 0x180c48f22: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v13520;

    // 0x180c48f52: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x6f;
    *(uint8_t*)0x7fff001fedd6 = 0x84;
    *(uint8_t*)0x7fff001fedd5 = 0x83;
    *(uint8_t*)0x7fff001fedd4 = 0x3b;
    *(uint8_t*)0x7fff001fedd3 = 0x64;
    *(uint8_t*)0x7fff001fedd2 = 0x7d;
    *(uint8_t*)0x7fff001fedd1 = 0xc6;
    *(uint64_t*)0x7fff001fedd0 = v13589;

    // 0x180c4903c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13857;

    // 0x180c49089: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaf0618daab23551a;

    // 0x180c490cc: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x91;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x54;
    *(uint8_t*)0x7fff001fee1c = 0x50;
    *(uint8_t*)0x7fff001fee1b = 0x5a;
    *(uint8_t*)0x7fff001fee1a = 0x4e;
    *(uint8_t*)0x7fff001fee19 = 0x2e;
    *(uint64_t*)0x7fff001fee18 = v14026;

    // 0x180c49137: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13973;

    // 0x180c4916a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14227;

    // 0x180c49199: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v14141;

    // 0x180c491a3: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t797;
    *(uint8_t*)0x7fff001fedb6 = t798;
    *(uint8_t*)0x7fff001fedb5 = t799;
    *(uint8_t*)0x7fff001fedb4 = t800;
    *(uint8_t*)0x7fff001fedb3 = t801;
    *(uint8_t*)0x7fff001fedb2 = t802;
    *(uint8_t*)0x7fff001fedb1 = t803;
    *(uint64_t*)0x7fff001fedb0 = v14305;

    // 0x180c491b9: mov edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t804;

    // 0x180c491cf: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t805;
    *(uint8_t*)0x7fff001fedc6 = t806;
    *(uint8_t*)0x7fff001fedc5 = t807;
    *(uint8_t*)0x7fff001fedc4 = t808;
    *(uint8_t*)0x7fff001fedc3 = t722;
    *(uint8_t*)0x7fff001fedc2 = t723;
    *(uint8_t*)0x7fff001fedc1 = t724;
    *(uint64_t*)0x7fff001fedc0 = v14333;

    // 0x180c491ed: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14416;

    // 0x180c491fe: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14445;

    // 0x180c49257: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x3dfd9ddfac;

    // 0x180c4925f: cmp r8, r12
    *(bytes<0>*)<sym> = 0xffffffc5e9f79a2e;

    // 0x180c49269: mov qword ptr [r13], rbx
    *(uint8_t*)0x7fff001fee47 = t797;
    *(uint8_t*)0x7fff001fee46 = t798;
    *(uint8_t*)0x7fff001fee45 = t799;
    *(uint8_t*)0x7fff001fee44 = t800;
    *(uint8_t*)0x7fff001fee43 = t801;
    *(uint8_t*)0x7fff001fee42 = t802;
    *(uint8_t*)0x7fff001fee41 = t803;
    *(uint64_t*)0x7fff001fee40 = v14305;

    // 0x180c49270: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t809;
    *(uint8_t*)0x7fff001fee4e = t810;
    *(uint8_t*)0x7fff001fee4d = t811;
    *(uint8_t*)0x7fff001fee4c = t812;
    *(uint8_t*)0x7fff001fee4b = t813;
    *(uint8_t*)0x7fff001fee4a = t814;
    *(uint8_t*)0x7fff001fee49 = t815;
    *(uint64_t*)0x7fff001fee48 = v14467;

    // 0x180c492cb: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t816;
    *(uint8_t*)0x7fff001fee7e = t817;
    *(uint8_t*)0x7fff001fee7d = t818;
    *(uint8_t*)0x7fff001fee7c = t819;
    *(uint8_t*)0x7fff001fee7b = t820;
    *(uint8_t*)0x7fff001fee7a = t821;
    *(uint8_t*)0x7fff001fee79 = t822;
    *(uint64_t*)0x7fff001fee78 = v14766;

    // 0x180c492f0: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c492fd: cmp r8, rsi
    *(bytes<0>*)<sym> = v14809;

    // 0x180c49352: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v14760;

    // 0x180c4935c: mov qword ptr [r13 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v14999;

    // 0x180c493f2: mov qword ptr [r13 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v15191;

    // 0x180c49423: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v15246;

    // 0x180c4942a: mov qword ptr [r13 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v15268;

    // 0x180c4947d: mov qword ptr [r13 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v15360;

    // 0x180c494c3: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x6b;
    *(uint8_t*)0x7fff001fedfe = 0x30;
    *(uint8_t*)0x7fff001fedfd = 0x36;
    *(uint8_t*)0x7fff001fedfc = 0x43;
    *(uint8_t*)0x7fff001fedfb = 0xec;
    *(uint8_t*)0x7fff001fedfa = 0xee;
    *(uint8_t*)0x7fff001fedf9 = 0xde;
    *(uint64_t*)0x7fff001fedf8 = v15427;

    // 0x180c4954d: mov qword ptr [rsi + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t823;
    *(uint8_t*)0x7fff001fef0e = t824;
    *(uint8_t*)0x7fff001fef0d = t825;
    *(uint8_t*)0x7fff001fef0c = t826;
    *(uint8_t*)0x7fff001fef0b = t827;
    *(uint8_t*)0x7fff001fef0a = t828;
    *(uint8_t*)0x7fff001fef09 = t829;
    *(uint64_t*)0x7fff001fef08 = v15596;

    // 0x180c495e0: mov qword ptr [rsi + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v15759;

    // 0x180c495fc: mov qword ptr [rsi + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v15810;

    // 0x180c49623: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v15863;

    // 0x180c49651: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v15905;

    // 0x180c49659: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v15886;

    // 0x180c496ae: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v16001;

    // 0x180c496c0: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v16020;

    // 0x180c496d2: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v16033;

    // 0x180c496de: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v16046;

    // 0x18040b6bf: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x18040b6c4;

    // 0x18040b6cc: call 0x180019c40
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x18040b6d1;

    // 0x180019c40: push r15
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v16251;

    // 0x180019c42: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v16255;

    // 0x180019c44: push r13
    *(uint8_t*)0x7fff001fefe7 = t830;
    *(uint8_t*)0x7fff001fefe6 = t831;
    *(uint8_t*)0x7fff001fefe5 = t832;
    *(uint8_t*)0x7fff001fefe4 = t833;
    *(uint8_t*)0x7fff001fefe3 = t834;
    *(uint8_t*)0x7fff001fefe2 = t835;
    *(uint8_t*)0x7fff001fefe1 = t836;
    *(uint64_t*)0x7fff001fefe0 = v16275;

    // 0x180019c46: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16265;

    // 0x180019c48: push rsi
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v16271;

    // 0x180019c49: push rdi
    *(uint8_t*)0x7fff001fefcf = t837;
    *(uint8_t*)0x7fff001fefce = t838;
    *(uint8_t*)0x7fff001fefcd = t839;
    *(uint8_t*)0x7fff001fefcc = t840;
    *(uint8_t*)0x7fff001fefcb = t841;
    *(uint8_t*)0x7fff001fefca = t842;
    *(uint8_t*)0x7fff001fefc9 = t843;
    *(uint64_t*)0x7fff001fefc8 = v16229;

    // 0x180019c4a: push rbp
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x7f;
    *(uint8_t*)0x7fff001fefc4 = 0xff;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x1f;
    *(uint8_t*)0x7fff001fefc1 = 0xf0;
    *(uint64_t*)0x7fff001fefc0 = v16285;

    // 0x180019c4b: push rbx
    *(uint8_t*)0x7fff001fefbf = t844;
    *(uint8_t*)0x7fff001fefbe = t845;
    *(uint8_t*)0x7fff001fefbd = t846;
    *(uint8_t*)0x7fff001fefbc = t847;
    *(uint8_t*)0x7fff001fefbb = t848;
    *(uint8_t*)0x7fff001fefba = t849;
    *(uint8_t*)0x7fff001fefb9 = t850;
    *(uint64_t*)0x7fff001fefb8 = v16263;

    // 0x180019c83: test r14, r14
    *(bytes<0>*)<sym> = v16417;

    // 0x180019c9a: cmp r14, rcx
    *(bytes<0>*)<sym> = v16417;

    // 0x180019cad: mov qword ptr [rsp + 0x60], r15
    *(uint8_t*)0x7fff001fefb7 = t851;
    *(uint8_t*)0x7fff001fefb6 = t852;
    *(uint8_t*)0x7fff001fefb5 = t853;
    *(uint8_t*)0x7fff001fefb4 = t854;
    *(uint8_t*)0x7fff001fefb3 = t855;
    *(uint8_t*)0x7fff001fefb2 = t856;
    *(uint8_t*)0x7fff001fefb1 = t857;
    *(uint64_t*)0x7fff001fefb0 = v16411;

    // 0x180019cbb: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v16516;

    // 0x180019ce2: mov qword ptr [rsp + 0x30], rbp
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x7f;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x1f;
    *(uint8_t*)0x7fff001fef81 = 0xf0;
    *(uint64_t*)0x7fff001fef80 = v16413;

    // 0x180019cea: mov ecx, r15d
    *(bytes<0>*)<sym> = t858;

    // 0x180019d14: cmp rbp, r8
    *(bytes<0>*)<sym> = 0xfffffffffffffffc;

    // 0x180019d17: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v16535;

    // 0x180019d20: cmp rax, rcx
    *(bytes<0>*)<sym> = t859;

    // 0x180019d3f: mov qword ptr [rsp + 0x50], r9
    *(uint8_t*)0x7fff001fefa7 = t860;
    *(uint8_t*)0x7fff001fefa6 = t861;
    *(uint8_t*)0x7fff001fefa5 = t862;
    *(uint8_t*)0x7fff001fefa4 = t863;
    *(uint8_t*)0x7fff001fefa3 = t864;
    *(uint8_t*)0x7fff001fefa2 = t865;
    *(uint8_t*)0x7fff001fefa1 = t866;
    *(uint64_t*)0x7fff001fefa0 = v16257;

    // 0x180019d65: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1;
    *(uint8_t*)0x7fff001fef49 = 0x9d;
    *(uint64_t*)0x7fff001fef48 = 0x180019d68;

    // 0xb0298e54db6806db: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0xb0298e54db6806dd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0xb0298e54db6806df: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0xb0298e54db6806e1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0xb0298e54db6806e3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0xb0298e54db6806e5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0xb0298e54db6806e7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0xb0298e54db6806e9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0xb0298e54db6806eb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0xb0298e54db6806ed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0xb0298e54db6806ef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0xb0298e54db6806f1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0xb0298e54db6806f3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0xb0298e54db6806f5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0xb0298e54db6806f7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0xb0298e54db6806f9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0xb0298e54db6806fb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0xb0298e54db6806fd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0xb0298e54db6806ff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0xb0298e54db680701: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0xb0298e54db680703: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0xb0298e54db680705: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0xb0298e54db680707: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0xb0298e54db680709: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0xb0298e54db68070b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0xb0298e54db68070d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0xb0298e54db68070f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0xb0298e54db680711: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0xb0298e54db680713: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0xb0298e54db680715: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0xb0298e54db680717: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0xb0298e54db680719: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0xb0298e54db68071b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0xb0298e54db68071d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0xb0298e54db68071f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0xb0298e54db680721: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0xb0298e54db680723: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0xb0298e54db680725: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0xb0298e54db680727: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0xb0298e54db680729: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0xb0298e54db68072b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;
```
