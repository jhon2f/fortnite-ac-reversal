# Devirtualized pseudocode — chain driver_1404855b0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404855b0` |
| seed | `0xc64646e6c2cfd2b5` |
| insns_emulated | `3722` |
| expected_insns | `1058` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x152abe79db8fd0e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1002 |
| raw mem_writes | 6388 |
| stmts after lifting | 2270 |
| constant-only writes before fold | 1253 |
| constant-only writes after fold  | 1253 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 692 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x152abe79db8e8ba
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x152abe79db8fd10
```

## CSE common sub-expressions

```
    t1 = (v4465 - v4467)
    t2 = (v4458 + v4469)
    t3 = (v4485 + v4477)
    t4 = (v4560 + v4469)
    t5 = (v4577 + v4569)
    t6 = (v4229 - v4501)
    t7 = (v4650 + v4641)
    t8 = (v4666 + v4658)
    t9 = (v5018 ^ v5016)
   t10 = (v5020 * v5016)
   t11 = (v5031 >> 0x3c)
   t12 = (v5040 >> 0x20)
   t13 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
   t14 = (v5058 ^ v5056)
   t15 = (v5060 * v5056)
   t16 = (v5071 >> 0x3c)
   t17 = (v5080 >> 0x20)
   t18 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t19 = (v5049 ^ v5027)
   t20 = (v5096 * v5016)
   t21 = (v5089 ^ v5067)
   t22 = (v5107 * v5056)
   t23 = (v5114 ^ v5103)
   t24 = (v5125 ^ v5118)
   t25 = (v5136 ^ v5134)
   t26 = (v5138 * v5134)
   t27 = (v5149 >> 0x3c)
   t28 = (v5158 >> 0x20)
   t29 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
   t30 = (v5167 ^ v5145)
   t31 = (v5174 * v5134)
   t32 = (v5181 ^ v5103)
   t33 = (v5192 ^ v5185)
   t34 = (v5194 | v5127)
   t35 = concat(extract<63:8>(v5127), ((v5295 == 1) ? 0x1 : 0x0))
   t36 = (v5301 ^ v5299)
   t37 = (v5303 * v5299)
   t38 = (v5314 >> 0x3c)
   t39 = (v5323 >> 0x20)
   t40 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t41 = (v5332 ^ v5310)
   t42 = (v5339 * v5299)
   t43 = concat(0x0, (0x1 & ((v5295 == 1) ? 0x1 : 0x0)))
   t44 = (v5346 ^ v5103)
   t45 = concat(0x0, ((v5379 == 1) ? 0x1 : 0x0))
   t46 = (v5387 ^ v5385)
   t47 = (v5389 * v5385)
   t48 = (v5400 >> 0x3c)
   t49 = (v5409 >> 0x20)
   t50 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
   t51 = zext<?>(v5426)
   t52 = zext<?>(v5429)
   t53 = (v5418 ^ v5396)
   t54 = (v5448 * v5385)
   t55 = (v5461 ^ v5459)
   t56 = (v5463 * v5459)
   t57 = (v5474 >> 0x3c)
   t58 = (v5483 >> 0x20)
   t59 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t60 = (v5455 ^ v5103)
   t61 = (v5492 ^ v5470)
   t62 = (v5517 * v5459)
   t63 = (v5530 ^ v5528)
   t64 = (v5532 * v5528)
   t65 = (v5543 >> 0x3c)
   t66 = (v5552 >> 0x20)
   t67 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
   t68 = (v5561 ^ v5539)
   t69 = (v5568 * v5528)
   t70 = (v5524 ^ v5575)
   t71 = (v5586 ^ v5579)
   t72 = (v5597 ^ v5595)
   t73 = (v5599 * v5595)
   t74 = (v5610 >> 0x3c)
   t75 = (v5619 >> 0x20)
   t76 = (v5621 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
   t77 = (v5628 ^ v5606)
   t78 = (v5635 * v5595)
   t79 = (v5642 ^ v5575)
   t80 = (v5653 ^ v5646)
   t81 = (v5670 + v5499)
   t82 = (v5672 + v5662)
   t83 = (v5680 * v5430)
   t84 = (v5662 - v5688)
   t85 = (v5711 + v5703)
   t86 = (v5655 | v5588)
   t87 = concat(extract<63:8>(v5588), ((v5743 == 1) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v5588), (((v5743 == 1) ? 0x1 : 0x0) & 0x1))
   t89 = (v5756 ^ v5754)
   t90 = (v5758 * v5754)
   t91 = (v5769 >> 0x3c)
   t92 = (v5778 >> 0x20)
   t93 = (v5780 >> (zext<64>(extract<7:0>(v5771)) & 0x3f))
   t94 = (v5787 ^ v5765)
   t95 = (v5794 * v5754)
   t96 = (v5801 ^ v5575)
   t97 = concat(0x0, ((v5827 == 1) ? 0x1 : 0x0))
   t98 = (v4244 ^ v5839)
   t99 = (v5841 * v5839)
  t100 = (v5852 >> 0x3c)
  t101 = (v5861 >> 0x20)
  t102 = (v5863 >> (zext<64>(extract<7:0>(v5854)) & 0x3f))
  t103 = zext<?>(v5878)
  t104 = zext<?>(v5881)
  t105 = (v5870 ^ v5848)
  t106 = (v5900 * v5839)
  t107 = (v5907 ^ v5575)
  t108 = (v5703 + v5911)
  t109 = (v5929 - v5734)
  t110 = (v5939 + v5931)
  t111 = (v5941 * v5882)
  t112 = (v5734 + v5949)
  t113 = (v5966 - v5953)
  t114 = (v6018 + v5968)
  t115 = (v5703 + v6367)
  t116 = (v6385 - v5734)
  t117 = (v6393 - v5949)
  t118 = (v6417 + v6409)
  t119 = (v6435 + v5688)
  t120 = (v6443 + v5953)
  t121 = (v6467 + v6459)
  t122 = (v6534 - v6591)
  t123 = (v6611 - v6587)
  t124 = (v6635 * v6637)
  t125 = (v6619 - v6639)
  t126 = (v6599 - v6639)
  t127 = (v6627 + v6639)
  t128 = (v6651 - v6669)
  t129 = (v6659 + v6669)
  t130 = (v6673 * v6713)
  t131 = (v6681 + v6731)
  t132 = (v6743 - v6607)
  t133 = -(v6607)
  t134 = (v6773 + v6791)
  t135 = (v6783 - v6791)
  t136 = (v6689 | v6637)
  t137 = (v6813 | v6820)
  t138 = (v6874 * v6856)
  t139 = (v6876 + v6795)
  t140 = (v7160 * v7162)
  t141 = (v7168 - v7164)
  t142 = (v7231 * v7162)
  t143 = (v7221 - v7239)
  t144 = (v7262 + v7254)
  t145 = (v7278 | v7287)
  t146 = (v7289 | v6993)
  t147 = (v6912 + v7303)
  t148 = (v7296 * v7305)
  t149 = (v7303 & 0xffffffffffffff00)
  t150 = (v7311 + v5978)
  t151 = (v7326 * v7318)
  t152 = (v7332 * v7318)
  t153 = (v7328 + v6912)
  t154 = (v7334 + v6912)
  t155 = (v7338 - v7307)
  t156 = (v7346 - v7307)
  t157 = (v7307 + v6892)
  t158 = (v7398 + v7390)
  t159 = (v7502 | v7287)
  t160 = (v7523 * v7532)
  t161 = (v7152 - v7164)
  t162 = (v7563 - v7184)
  t163 = (v7571 * v6713)
  t164 = (v7603 + v7164)
  t165 = (v7611 + v7184)
  t166 = (v7619 + v7579)
  t167 = (v7646 - v7585)
  t168 = (v7648 + v7656)
  t169 = (v7666 | v7285)
  t170 = (v7675 | v6986)
  t171 = (v7658 * v7682)
  t172 = (v7689 + v7587)
  t173 = (v7725 - v7718)
  t174 = (v7735 + v7727)
  t175 = (v7737 * v7693)
  t176 = (v7751 + v7745)
  t177 = (v7843 - v7837)
  t178 = (v7859 * v6856)
  t179 = (v7867 + v7851)
  t180 = (v7890 + v5499)
  t181 = (v7892 * v5430)
  t182 = (v7904 - v7900)
  t183 = (v7900 + v7914)
  t184 = (v7924 - v7916)
  t185 = (v7926 * v7934)
  t186 = (v7916 + v7936)
  t187 = (v7906 - v7936)
  t188 = (v7956 - v7940)
  t189 = (v7982 + v7980)
  t190 = (v8000 + v7992)
  t191 = (v8097 + v5911)
  t192 = (v7254 - v7272)
  t193 = (v8132 + v8124)
  t194 = (v8134 * v7934)
  t195 = (v8124 - v8142)
  t196 = (v8154 + v8146)
  t197 = (v8176 + v8168)
  t198 = (v8198 + v7239)
  t199 = (v8206 + v7272)
  t200 = (v8214 + v8142)
  t201 = (v8246 + v8238)
  t202 = (v8248 + v6483)
  t203 = extract<63:56>(v2048)
  t204 = extract<55:48>(v2048)
  t205 = extract<47:40>(v2048)
  t206 = extract<39:32>(v2048)
  t207 = extract<31:24>(v2048)
  t208 = extract<23:16>(v2048)
  t209 = extract<15:8>(v2048)
  t210 = extract<63:56>(v2050)
  t211 = extract<55:48>(v2050)
  t212 = extract<47:40>(v2050)
  t213 = extract<39:32>(v2050)
  t214 = extract<31:24>(v2050)
  t215 = extract<23:16>(v2050)
  t216 = extract<15:8>(v2050)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2058)
  t225 = extract<55:48>(v2058)
  t226 = extract<47:40>(v2058)
  t227 = extract<39:32>(v2058)
  t228 = extract<31:24>(v2058)
  t229 = extract<23:16>(v2058)
  t230 = extract<15:8>(v2058)
  t231 = extract<63:56>(v2056)
  t232 = extract<55:48>(v2056)
  t233 = extract<47:40>(v2056)
  t234 = extract<39:32>(v2056)
  t235 = extract<31:24>(v2056)
  t236 = extract<23:16>(v2056)
  t237 = extract<15:8>(v2056)
  t238 = extract<63:56>(v2051)
  t239 = extract<55:48>(v2051)
  t240 = extract<47:40>(v2051)
  t241 = extract<39:32>(v2051)
  t242 = extract<31:24>(v2051)
  t243 = extract<23:16>(v2051)
  t244 = extract<15:8>(v2051)
  t245 = extract<63:56>(v2053)
  t246 = extract<55:48>(v2053)
  t247 = extract<47:40>(v2053)
  t248 = extract<39:32>(v2053)
  t249 = extract<31:24>(v2053)
  t250 = extract<23:16>(v2053)
  t251 = extract<15:8>(v2053)
  t252 = extract<63:56>(v2055)
  t253 = extract<55:48>(v2055)
  t254 = extract<47:40>(v2055)
  t255 = extract<39:32>(v2055)
  t256 = extract<31:24>(v2055)
  t257 = extract<23:16>(v2055)
  t258 = extract<15:8>(v2055)
  t259 = extract<63:56>(v2057)
  t260 = extract<55:48>(v2057)
  t261 = extract<47:40>(v2057)
  t262 = extract<39:32>(v2057)
  t263 = extract<31:24>(v2057)
  t264 = extract<23:16>(v2057)
  t265 = extract<15:8>(v2057)
  t266 = extract<63:56>(v2403)
  t267 = extract<55:48>(v2403)
  t268 = extract<47:40>(v2403)
  t269 = extract<39:32>(v2403)
  t270 = extract<31:24>(v2403)
  t271 = extract<23:16>(v2403)
  t272 = extract<15:8>(v2403)
  t273 = extract<63:56>(v2059)
  t274 = extract<55:48>(v2059)
  t275 = extract<47:40>(v2059)
  t276 = extract<39:32>(v2059)
  t277 = extract<31:24>(v2059)
  t278 = extract<23:16>(v2059)
  t279 = extract<15:8>(v2059)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v4151)
  t288 = extract<55:48>(v4151)
  t289 = extract<47:40>(v4151)
  t290 = extract<39:32>(v4151)
  t291 = extract<31:24>(v4151)
  t292 = extract<23:16>(v4151)
  t293 = extract<15:8>(v4151)
  t294 = extract<63:56>(v4164)
  t295 = extract<55:48>(v4164)
  t296 = extract<47:40>(v4164)
  t297 = extract<39:32>(v4164)
  t298 = extract<31:24>(v4164)
  t299 = extract<23:16>(v4164)
  t300 = extract<15:8>(v4164)
  t301 = extract<63:56>(v4177)
  t302 = extract<55:48>(v4177)
  t303 = extract<47:40>(v4177)
  t304 = extract<39:32>(v4177)
  t305 = extract<31:24>(v4177)
  t306 = extract<23:16>(v4177)
  t307 = extract<15:8>(v4177)
  t308 = extract<63:56>(v4190)
  t309 = extract<55:48>(v4190)
  t310 = extract<47:40>(v4190)
  t311 = extract<39:32>(v4190)
  t312 = extract<31:24>(v4190)
  t313 = extract<23:16>(v4190)
  t314 = extract<15:8>(v4190)
  t315 = extract<63:56>(v4203)
  t316 = extract<55:48>(v4203)
  t317 = extract<47:40>(v4203)
  t318 = extract<39:32>(v4203)
  t319 = extract<31:24>(v4203)
  t320 = extract<23:16>(v4203)
  t321 = extract<15:8>(v4203)
  t322 = extract<63:56>(v4216)
  t323 = extract<55:48>(v4216)
  t324 = extract<47:40>(v4216)
  t325 = extract<39:32>(v4216)
  t326 = extract<31:24>(v4216)
  t327 = extract<23:16>(v4216)
  t328 = extract<15:8>(v4216)
  t329 = extract<63:56>(v4231)
  t330 = extract<55:48>(v4231)
  t331 = extract<47:40>(v4231)
  t332 = extract<39:32>(v4231)
  t333 = extract<31:24>(v4231)
  t334 = extract<23:16>(v4231)
  t335 = extract<15:8>(v4231)
  t336 = extract<63:56>(v4246)
  t337 = extract<55:48>(v4246)
  t338 = extract<47:40>(v4246)
  t339 = extract<39:32>(v4246)
  t340 = extract<31:24>(v4246)
  t341 = extract<23:16>(v4246)
  t342 = extract<15:8>(v4246)
  t343 = (v5357 - v5364)
  t344 = (0x1 & ((v5295 == 1) ? 0x1 : 0x0))
  t345 = zext<?>(v5425)
  t346 = (extract<31:0>(v5383) & v5426)
  t347 = extract<63:56>(v5430)
  t348 = extract<55:48>(v5430)
  t349 = extract<47:40>(v5430)
  t350 = extract<39:32>(v5430)
  t351 = extract<31:24>(v5429)
  t352 = extract<23:16>(v5429)
  t353 = extract<15:8>(v5429)
  t354 = extract<63:56>(v5499)
  t355 = extract<55:48>(v5499)
  t356 = extract<47:40>(v5499)
  t357 = extract<39:32>(v5499)
  t358 = extract<31:24>(v5499)
  t359 = extract<23:16>(v5499)
  t360 = extract<15:8>(v5499)
  t361 = (v5805 - v5812)
  t362 = (((v5743 == 1) ? 0x1 : 0x0) & 0x1)
  t363 = zext<?>(v5877)
  t364 = (extract<31:0>(v5837) & v5878)
  t365 = extract<63:56>(v5882)
  t366 = extract<55:48>(v5882)
  t367 = extract<47:40>(v5882)
  t368 = extract<39:32>(v5882)
  t369 = extract<31:24>(v5881)
  t370 = extract<23:16>(v5881)
  t371 = extract<15:8>(v5881)
  t372 = extract<63:56>(v5911)
  t373 = extract<55:48>(v5911)
  t374 = extract<47:40>(v5911)
  t375 = extract<39:32>(v5911)
  t376 = extract<31:24>(v5911)
  t377 = extract<23:16>(v5911)
  t378 = extract<15:8>(v5911)
  t379 = extract<63:56>(v5953)
  t380 = extract<55:48>(v5953)
  t381 = extract<47:40>(v5953)
  t382 = extract<39:32>(v5953)
  t383 = extract<31:24>(v5953)
  t384 = extract<23:16>(v5953)
  t385 = extract<15:8>(v5953)
  t386 = extract<63:56>(v6483)
  t387 = extract<55:48>(v6483)
  t388 = extract<47:40>(v6483)
  t389 = extract<39:32>(v6483)
  t390 = extract<31:24>(v6483)
  t391 = extract<23:16>(v6483)
  t392 = extract<15:8>(v6483)
  t393 = extract<63:56>(v6713)
  t394 = extract<55:48>(v6713)
  t395 = extract<47:40>(v6713)
  t396 = extract<39:32>(v6713)
  t397 = extract<63:56>(v6820)
  t398 = extract<55:48>(v6820)
  t399 = extract<47:40>(v6820)
  t400 = extract<39:32>(v6820)
  t401 = extract<31:24>(v6820)
  t402 = extract<23:16>(v6820)
  t403 = extract<15:8>(v6820)
  t404 = extract<63:56>(v6838)
  t405 = extract<55:48>(v6838)
  t406 = extract<47:40>(v6838)
  t407 = extract<39:32>(v6838)
  t408 = extract<31:24>(v6838)
  t409 = extract<23:16>(v6838)
  t410 = extract<15:8>(v6838)
  t411 = extract<63:56>(v6856)
  t412 = extract<55:48>(v6856)
  t413 = extract<47:40>(v6856)
  t414 = extract<39:32>(v6856)
  t415 = extract<31:24>(v6856)
  t416 = extract<23:16>(v6856)
  t417 = extract<15:8>(v6856)
  t418 = extract<63:56>(v6491)
  t419 = extract<55:48>(v6491)
  t420 = extract<47:40>(v6491)
  t421 = extract<39:32>(v6491)
  t422 = extract<31:24>(v6491)
  t423 = extract<23:16>(v6491)
  t424 = extract<15:8>(v6491)
  t425 = extract<63:56>(v6735)
  t426 = extract<55:48>(v6735)
  t427 = extract<47:40>(v6735)
  t428 = extract<39:32>(v6735)
  t429 = extract<31:24>(v6735)
  t430 = extract<23:16>(v6735)
  t431 = extract<15:8>(v6735)
  t432 = extract<63:56>(v6888)
  t433 = extract<55:48>(v6888)
  t434 = extract<47:40>(v6888)
  t435 = extract<39:32>(v6888)
  t436 = extract<31:24>(v6888)
  t437 = extract<23:16>(v6888)
  t438 = extract<15:8>(v6888)
  t439 = extract<63:56>(v7239)
  t440 = extract<55:48>(v7239)
  t441 = extract<47:40>(v7239)
  t442 = extract<39:32>(v7239)
  t443 = extract<31:24>(v7239)
  t444 = extract<23:16>(v7239)
  t445 = extract<15:8>(v7239)
  t446 = extract<63:56>(v7414)
  t447 = extract<55:48>(v7414)
  t448 = extract<47:40>(v7414)
  t449 = extract<39:32>(v7414)
  t450 = extract<31:24>(v7414)
  t451 = extract<23:16>(v7414)
  t452 = extract<15:8>(v7414)
  t453 = extract<63:56>(v7544)
  t454 = extract<55:48>(v7544)
  t455 = extract<47:40>(v7544)
  t456 = extract<39:32>(v7544)
  t457 = extract<31:24>(v7544)
  t458 = extract<23:16>(v7544)
  t459 = extract<15:8>(v7544)
  t460 = extract<63:56>(v7627)
  t461 = extract<55:48>(v7627)
  t462 = extract<47:40>(v7627)
  t463 = extract<39:32>(v7627)
  t464 = extract<31:24>(v7627)
  t465 = extract<23:16>(v7627)
  t466 = extract<15:8>(v7627)
  t467 = extract<63:56>(v7695)
  t468 = extract<55:48>(v7695)
  t469 = extract<47:40>(v7695)
  t470 = extract<39:32>(v7695)
  t471 = extract<31:24>(v7695)
  t472 = extract<23:16>(v7695)
  t473 = extract<15:8>(v7695)
  t474 = extract<63:56>(v7759)
  t475 = extract<55:48>(v7759)
  t476 = extract<47:40>(v7759)
  t477 = extract<39:32>(v7759)
  t478 = extract<31:24>(v7759)
  t479 = extract<23:16>(v7759)
  t480 = extract<15:8>(v7759)
  t481 = extract<63:56>(v7871)
  t482 = extract<55:48>(v7871)
  t483 = extract<47:40>(v7871)
  t484 = extract<39:32>(v7871)
  t485 = extract<31:24>(v7871)
  t486 = extract<23:16>(v7871)
  t487 = extract<15:8>(v7871)
  t488 = extract<63:56>(v8014)
  t489 = extract<55:48>(v8014)
  t490 = extract<47:40>(v8014)
  t491 = extract<39:32>(v8014)
  t492 = extract<31:24>(v8014)
  t493 = extract<23:16>(v8014)
  t494 = extract<15:8>(v8014)
  t495 = extract<63:56>(v8105)
  t496 = extract<55:48>(v8105)
  t497 = extract<47:40>(v8105)
  t498 = extract<39:32>(v8105)
  t499 = extract<31:24>(v8105)
  t500 = extract<23:16>(v8105)
  t501 = extract<15:8>(v8105)
  t502 = extract<7:0>(v8324)
  t503 = (0x2 * extract<7:0>(v8324))
  t504 = (0x3 * extract<7:0>(v8324))
  t505 = (0x4 * extract<7:0>(v8324))
  t506 = (0x5 * extract<7:0>(v8324))
  t507 = (0x6 * extract<7:0>(v8324))
  t508 = (0x7 * extract<7:0>(v8324))
  t509 = (0x8 * extract<7:0>(v8324))
  t510 = (0x9 * extract<7:0>(v8324))
  t511 = (0xa * extract<7:0>(v8324))
  t512 = (0xb * extract<7:0>(v8324))
  t513 = (0xc * extract<7:0>(v8324))
  t514 = (0xd * extract<7:0>(v8324))
  t515 = (0xe * extract<7:0>(v8324))
  t516 = (0xf * extract<7:0>(v8324))
  t517 = (0x10 * extract<7:0>(v8324))
  t518 = (0x11 * extract<7:0>(v8324))
  t519 = (0x12 * extract<7:0>(v8324))
  t520 = (0x13 * extract<7:0>(v8324))
  t521 = (0x14 * extract<7:0>(v8324))
  t522 = (0x15 * extract<7:0>(v8324))
  t523 = (0x16 * extract<7:0>(v8324))
  t524 = (0x17 * extract<7:0>(v8324))
  t525 = (0x18 * extract<7:0>(v8324))
  t526 = (0x19 * extract<7:0>(v8324))
  t527 = (0x1a * extract<7:0>(v8324))
  t528 = (0x1b * extract<7:0>(v8324))
  t529 = (0x1c * extract<7:0>(v8324))
  t530 = (0x1d * extract<7:0>(v8324))
  t531 = (0x1e * extract<7:0>(v8324))
  t532 = (0x1f * extract<7:0>(v8324))
  t533 = (0x20 * extract<7:0>(v8324))
  t534 = (0x21 * extract<7:0>(v8324))
  t535 = (0x22 * extract<7:0>(v8324))
  t536 = (0x23 * extract<7:0>(v8324))
  t537 = (0x24 * extract<7:0>(v8324))
  t538 = (0x25 * extract<7:0>(v8324))
  t539 = (0x26 * extract<7:0>(v8324))
  t540 = (0x27 * extract<7:0>(v8324))
  t541 = (0x28 * extract<7:0>(v8324))
  t542 = (0x29 * extract<7:0>(v8324))
  t543 = (0x2a * extract<7:0>(v8324))
  t544 = (0x2b * extract<7:0>(v8324))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14009bf14: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413ba548: mov rbp, rsp
    rbp = v2770;

    // 0x1413ba552: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1413ba561: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1413ba569: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1413ba583: mov rdx, rax
    rdx = v2820;

    // 0x1413ba5a5: mov r8, rdx
    r8 = v2827;

    // 0x1413ba5d4: sub rax, rcx
    rax = v2919;

    // 0x1413ba5d7: imul rax, rsi
    rax = v2927;

    // 0x1413ba5de: add r9, rcx
    r9 = v2939;

    // 0x1413ba5e8: mov rsi, rdi
    rsi = v2805;

    // 0x1413ba5f9: mov rax, rsi
    rax = v2976;

    // 0x1413ba5ff: mov rcx, rax
    rcx = v2987;

    // 0x1413ba614: mov rdx, rdi
    rdx = v2805;

    // 0x1413ba630: mov rsi, rax
    rsi = v3045;

    // 0x1413ba656: add rsi, rcx
    rsi = v2992;

    // 0x1413ba68e: mov rcx, rsi
    rcx = v3091;

    // 0x1413ba69b: mov rax, rsi
    rax = v3091;

    // 0x1413ba6ce: mov r13, rsi
    r13 = v3091;

    // 0x1413ba72b: mov rax, rdi
    rax = v3071;

    // 0x1413ba72e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x1413ba738: sub rax, r10
    rax = v3480;

    // 0x1413ba73e: mov rbx, qword ptr [rbp - 8]
    rbx = v2885;

    // 0x1413ba742: imul rax, rbx
    rax = v3496;

    // 0x1413ba75d: sub rdi, r10
    rdi = v3529;

    // 0x1413ba763: add r11, r10
    r11 = v3545;

    // 0x1413ba76c: imul rdi, rsi
    rdi = v3561;

    // 0x1413ba770: mov r9, rsi
    r9 = v3527;

    // 0x1413ba78b: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1413ba78f: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x1413ba7b5: add rax, rsi
    rax = v3615;

    // 0x1413ba7d5: imul rsi, rbx
    rsi = v3685;

    // 0x1413ba7f9: imul rdi, r9
    rdi = v3724;

    // 0x1413ba835: add rax, r8
    rax = v3816;

    // 0x1413ba86b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2805;

    // 0x1413ba86f: mov rdi, rdx
    rdi = v3885;

    // 0x1413ba875: mov r8, rdx
    r8 = v3885;

    // 0x1413ba886: mov r10, r12
    r10 = v3912;

    // 0x1413ba894: add r10, rsi
    r10 = v3925;

    // 0x1413ba89e: mov r11, rbx
    r11 = v3937;

    // 0x1413ba8a5: add r11, r10
    r11 = v3929;

    // 0x1413ba8b5: add r9, r9
    r9 = v3960;

    // 0x1413ba8c2: add r14, r11
    r14 = v3975;

    // 0x1413ba8c5: mov r13, r14
    r13 = v3977;

    // 0x1413ba8c8: sub r14, r9
    r14 = v3977;

    // 0x1413ba8fb: imul r15, qword ptr [rbp - 8]
    r15 = v3875;

    // 0x1413ba91d: mov rdx, r9
    rdx = v4086;

    // 0x1413ba931: mov r9, qword ptr [rbp - 0x58]
    r9 = v2673;

    // 0x1413ba935: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x1413ba93c: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x1413ba944: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x1413ba94f: mov rsi, qword ptr [r9 + 0x88]
    rsi = v2058;

    // 0x1413ba95d: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x1413ba96b: mov rsi, qword ptr [r9 + 0xf8]
    rsi = v2053;

    // 0x1413ba979: mov rsi, qword ptr [r9 + 0x100]
    rsi = v2055;

    // 0x1413ba987: mov rsi, qword ptr [r9 + 0x120]
    rsi = v2057;

    // 0x1413ba98e: mov r10, qword ptr [r9 + 0x150]
    r10 = v2403;

    // 0x1413ba99c: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x1413ba9a3: mov rbx, qword ptr [r9 + 0x170]
    rbx = v2049;

    // 0x1413ba9bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2955;

    // 0x1413ba9d4: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3594;

    // 0x1413baa42: imul rdi, qword ptr [rbp - 0x10]
    rdi = v4411;

    // 0x1413baa62: mov r14, qword ptr [rbp - 0x50]
    r14 = v2807;

    // 0x1413baa69: mov rcx, rsi
    rcx = v4229;

    // 0x1413baa73: sub rcx, r15
    rcx = t1;

    // 0x1413baa76: add rax, rcx
    rax = t2;

    // 0x1413baa83: add rdx, rax
    rdx = t3;

    // 0x1413baa86: mov r9, qword ptr [rbp - 0x20]
    r9 = v2827;

    // 0x1413baa95: mov rax, r11
    rax = v4501;

    // 0x1413baa9b: mov rdi, rax
    rdi = v4505;

    // 0x1413baa9e: sub rdi, rdx
    rdi = v4513;

    // 0x1413baaa1: add rdx, r15
    rdx = v4467;

    // 0x1413baaa4: mov r13, qword ptr [rbp - 8]
    r13 = v2885;

    // 0x1413baaa8: imul rdi, r13
    rdi = v4515;

    // 0x1413baac8: mov rdi, r14
    rdi = v4456;

    // 0x1413baacb: add rdx, rcx
    rdx = t4;

    // 0x1413baad8: add rcx, rdx
    rcx = t5;

    // 0x1413baadf: mov r14, r9
    r14 = v4495;

    // 0x1413baae2: add r15, rcx
    r15 = v4467;

    // 0x1413baae5: sub rax, rcx
    rax = v4505;

    // 0x1413baae8: imul rax, r13
    rax = v4601;

    // 0x1413baaec: mov rdx, rdi
    rdx = v4567;

    // 0x1413bab0e: mov r15, rdi
    r15 = v4567;

    // 0x1413bab11: sub rsi, r11
    rsi = t6;

    // 0x1413bab14: add rsi, rax
    rsi = t7;

    // 0x1413bab21: add rax, rsi
    rax = t8;

    // 0x1413bab2e: mov rdi, rbx
    rdi = v4280;

    // 0x1413bab31: xor rdi, rsi
    rdi = v4676;

    // 0x1413bab38: mov rcx, rdi
    rcx = v4687;

    // 0x1413bab3f: mov rdx, rdi
    rdx = v4687;

    // 0x1413bab53: mov r9, rbx
    r9 = v4280;

    // 0x1413bab56: xor r9, r8
    r9 = v4716;

    // 0x1413bab5d: mov rcx, r9
    rcx = v4727;

    // 0x1413bab64: mov r11, r9
    r11 = v4727;

    // 0x1413bab9a: mov r8, rbx
    r8 = v4280;

    // 0x1413bab9d: xor r8, rsi
    r8 = v4794;

    // 0x1413baba4: mov rcx, r8
    rcx = v4816;

    // 0x1413babab: mov r9, r8
    r9 = v4816;

    // 0x1413babec: mov r8, rbx
    r8 = v4280;

    // 0x1413babef: xor r8, rdi
    r8 = v4914;

    // 0x1413babf6: mov rcx, r8
    rcx = v4925;

    // 0x1413babfd: mov r9, r8
    r9 = v4925;

    // 0x1413bac2c: mov rbx, rcx
    rbx = v4996;

    // 0x1413bac40: mov rdi, r10
    rdi = v4244;

    // 0x1413bac43: xor rdi, rsi
    rdi = t9;

    // 0x1413bac46: imul rdi, rsi
    rdi = t10;

    // 0x1413bac4a: mov rcx, rdi
    rcx = v5027;

    // 0x1413bac4d: shr rcx, 0x3c
    rcx = t11;

    // 0x1413bac51: mov rdx, rdi
    rdx = v5027;

    // 0x1413bac54: shr rdx, 0x20
    rdx = t12;

    // 0x1413bac58: shr rdx, cl
    rdx = t13;

    // 0x1413bac65: mov r9, r10
    r9 = v4244;

    // 0x1413bac68: xor r9, r8
    r9 = t14;

    // 0x1413bac6b: imul r9, r8
    r9 = t15;

    // 0x1413bac6f: mov rcx, r9
    rcx = v5067;

    // 0x1413bac72: shr rcx, 0x3c
    rcx = t16;

    // 0x1413bac76: mov r11, r9
    r11 = v5067;

    // 0x1413bac79: shr r11, 0x20
    r11 = t17;

    // 0x1413bac7d: shr r11, cl
    r11 = t18;

    // 0x1413bac80: xor rdx, rdi
    rdx = t19;

    // 0x1413bac83: imul rdx, rsi
    rdx = t20;

    // 0x1413bac87: xor r11, r9
    r11 = t21;

    // 0x1413bac8a: imul r11, r8
    r11 = t22;

    // 0x1413bac8e: xor r11, rdx
    r11 = t23;

    // 0x1413bac9b: xor rdi, r11
    rdi = t24;

    // 0x1413baca8: mov r8, r10
    r8 = v4244;

    // 0x1413bacab: xor r8, rsi
    r8 = t25;

    // 0x1413bacae: imul r8, rsi
    r8 = t26;

    // 0x1413bacb2: mov rcx, r8
    rcx = v5145;

    // 0x1413bacb5: shr rcx, 0x3c
    rcx = t27;

    // 0x1413bacb9: mov r9, r8
    r9 = v5145;

    // 0x1413bacbc: shr r9, 0x20
    r9 = t28;

    // 0x1413bacc0: shr r9, cl
    r9 = t29;

    // 0x1413bacc3: xor r9, r8
    r9 = t30;

    // 0x1413bacc6: imul r9, rsi
    r9 = t31;

    // 0x1413bacca: xor r9, rdx
    r9 = t32;

    // 0x1413bacd7: xor rcx, r9
    rcx = t33;

    // 0x1413bacda: or rbx, r14
    rbx = v4591;

    // 0x1413baceb: mov r12, rbx
    r12 = v5201;

    // 0x1413bacf2: mov r11, r15
    r11 = v4648;

    // 0x1413bad23: add rax, rsi
    rax = v5265;

    // 0x1413bad26: imul rax, r8
    rax = v5267;

    // 0x1413bad2e: or rcx, rdi
    rcx = t34;

    // 0x1413bad31: sete dil
    rdi = t35;

    // 0x1413bad3f: mov r14, r10
    r14 = v4244;

    // 0x1413bad42: xor r14, r9
    r14 = t36;

    // 0x1413bad45: imul r14, r9
    r14 = t37;

    // 0x1413bad49: mov rcx, r14
    rcx = v5310;

    // 0x1413bad4c: shr rcx, 0x3c
    rcx = t38;

    // 0x1413bad50: mov r15, r14
    r15 = v5310;

    // 0x1413bad53: shr r15, 0x20
    r15 = t39;

    // 0x1413bad57: shr r15, cl
    r15 = t40;

    // 0x1413bad5a: xor r15, r14
    r15 = t41;

    // 0x1413bad5d: imul r15, r9
    r15 = t42;

    // 0x1413bad61: and r13b, dil
    r13 = t43;

    // 0x1413bad64: xor r15, rdx
    r15 = t44;

    // 0x1413bad76: sete dil
    rdi = t45;

    // 0x1413bad7a: mov r8, rdi
    r8 = v5381;

    // 0x1413bad87: mov r9, r10
    r9 = v4244;

    // 0x1413bad8a: xor r9, rdi
    r9 = t46;

    // 0x1413bad8d: imul r9, rdi
    r9 = t47;

    // 0x1413bad91: mov rcx, r9
    rcx = v5396;

    // 0x1413bad94: shr rcx, 0x3c
    rcx = t48;

    // 0x1413bad98: mov rbx, r9
    rbx = v5396;

    // 0x1413bad9b: shr rbx, 0x20
    rbx = t49;

    // 0x1413bad9f: shr rbx, cl
    rbx = t50;

    // 0x1413bada2: movzx ecx, r13b
    rcx = t51;

    // 0x1413bada6: and r8d, ecx
    r8 = t52;

    // 0x1413badad: xor rbx, r9
    rbx = t53;

    // 0x1413badb0: imul rbx, rdi
    rbx = t54;

    // 0x1413badbe: mov r14, r10
    r14 = v4244;

    // 0x1413badc1: xor r14, r9
    r14 = t55;

    // 0x1413badc4: imul r14, r9
    r14 = t56;

    // 0x1413badc8: mov rcx, r14
    rcx = v5470;

    // 0x1413badcb: shr rcx, 0x3c
    rcx = t57;

    // 0x1413badcf: mov rdi, r14
    rdi = v5470;

    // 0x1413badd2: shr rdi, 0x20
    rdi = t58;

    // 0x1413badd6: shr rdi, cl
    rdi = t59;

    // 0x1413badd9: xor rbx, rdx
    rbx = t60;

    // 0x1413bade3: xor rdi, r14
    rdi = t61;

    // 0x1413bade6: imul rdi, r9
    rdi = t62;

    // 0x1413badf4: mov r14, r10
    r14 = v4244;

    // 0x1413badf7: xor r14, r9
    r14 = t63;

    // 0x1413badfa: imul r14, r9
    r14 = t64;

    // 0x1413badfe: mov rcx, r14
    rcx = v5539;

    // 0x1413bae01: shr rcx, 0x3c
    rcx = t65;

    // 0x1413bae05: mov rdx, r14
    rdx = v5539;

    // 0x1413bae08: shr rdx, 0x20
    rdx = t66;

    // 0x1413bae0c: shr rdx, cl
    rdx = t67;

    // 0x1413bae0f: xor rdx, r14
    rdx = t68;

    // 0x1413bae12: imul rdx, r9
    rdx = t69;

    // 0x1413bae16: xor rdi, rdx
    rdi = t70;

    // 0x1413bae23: xor r9, rdi
    r9 = t71;

    // 0x1413bae30: mov r14, r10
    r14 = v4244;

    // 0x1413bae33: xor r14, rdi
    r14 = t72;

    // 0x1413bae36: imul r14, rdi
    r14 = t73;

    // 0x1413bae3a: mov rcx, r14
    rcx = v5606;

    // 0x1413bae3d: shr rcx, 0x3c
    rcx = t74;

    // 0x1413bae41: mov r15, r14
    r15 = v5606;

    // 0x1413bae44: shr r15, 0x20
    r15 = t75;

    // 0x1413bae48: shr r15, cl
    r15 = t76;

    // 0x1413bae4b: xor r15, r14
    r15 = t77;

    // 0x1413bae4e: imul r15, rdi
    r15 = t78;

    // 0x1413bae52: xor r15, rdx
    r15 = t79;

    // 0x1413bae5f: xor rcx, r15
    rcx = t80;

    // 0x1413bae6f: add r15, rbx
    r15 = t81;

    // 0x1413bae72: add r15, rsi
    r15 = t82;

    // 0x1413bae75: imul r15, r8
    r15 = t83;

    // 0x1413bae7c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3527;

    // 0x1413bae83: sub rsi, r15
    rsi = t84;

    // 0x1413bae90: add r11, rsi
    r11 = t85;

    // 0x1413bae9e: imul r11, rax
    r11 = v5713;

    // 0x1413baea2: or rcx, r9
    rcx = t86;

    // 0x1413baea5: sete r9b
    r9 = t87;

    // 0x1413baea9: and r9b, dil
    r9 = t88;

    // 0x1413baeb6: mov rbx, r10
    rbx = v4244;

    // 0x1413baeb9: xor rbx, r14
    rbx = t89;

    // 0x1413baebc: imul rbx, r14
    rbx = t90;

    // 0x1413baec0: mov rcx, rbx
    rcx = v5765;

    // 0x1413baec3: shr rcx, 0x3c
    rcx = t91;

    // 0x1413baec7: mov r13, rbx
    r13 = v5765;

    // 0x1413baeca: shr r13, 0x20
    r13 = t92;

    // 0x1413baece: shr r13, cl
    r13 = t93;

    // 0x1413baed1: xor r13, rbx
    r13 = t94;

    // 0x1413baed4: imul r13, r14
    r13 = t95;

    // 0x1413baed8: xor r13, rdx
    r13 = t96;

    // 0x1413baef1: mov rax, qword ptr [rbp - 0x28]
    rax = v4872;

    // 0x1413baefa: sete bl
    rbx = t97;

    // 0x1413baefd: mov r8, rbx
    r8 = v5835;

    // 0x1413baf0a: xor r10, rax
    r10 = t98;

    // 0x1413baf0d: imul r10, rax
    r10 = t99;

    // 0x1413baf11: mov rcx, r10
    rcx = v5848;

    // 0x1413baf14: shr rcx, 0x3c
    rcx = t100;

    // 0x1413baf18: mov rdi, r10
    rdi = v5848;

    // 0x1413baf1b: shr rdi, 0x20
    rdi = t101;

    // 0x1413baf1f: shr rdi, cl
    rdi = t102;

    // 0x1413baf22: movzx ecx, r9b
    rcx = t103;

    // 0x1413baf26: and r8d, ecx
    r8 = t104;

    // 0x1413baf2d: xor rdi, r10
    rdi = t105;

    // 0x1413baf30: imul rdi, rax
    rdi = t106;

    // 0x1413baf34: xor rdi, rdx
    rdi = t107;

    // 0x1413baf3e: lea rax, [rsi + rdi]
    rax = t108;

    // 0x1413baf42: sub rax, r11
    rax = t109;

    // 0x1413baf4f: add rbx, rax
    rbx = t110;

    // 0x1413baf52: imul rbx, r8
    rbx = t111;

    // 0x1413baf56: lea rax, [r11 + rbx]
    rax = t112;

    // 0x1413baf5e: mov r9, rsi
    r9 = v5703;

    // 0x1413baf61: sub r9, rax
    r9 = t113;

    // 0x1413baf6e: mov rdi, r13
    rdi = v5833;

    // 0x1413baf71: mov r14, r13
    r14 = v5833;

    // 0x1413baf7b: mov rcx, r14
    rcx = v5989;

    // 0x1413baf82: mov rax, r14
    rax = v5989;

    // 0x1413baf96: add r8, r9
    r8 = t114;

    // 0x1413bafaa: mov r14, r13
    r14 = v5833;

    // 0x1413bafb4: mov rcx, r14
    rcx = v6050;

    // 0x1413bafbb: mov r9, r14
    r9 = v6050;

    // 0x1413bafd9: mov r14, r13
    r14 = v5833;

    // 0x1413bafe3: mov rcx, r14
    rcx = v6108;

    // 0x1413bafea: mov r13, r14
    r13 = v6108;

    // 0x1413bb018: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x1413bb01f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3753;

    // 0x1413bb043: mov r14, rdi
    r14 = v5978;

    // 0x1413bb054: mov rcx, r14
    rcx = v6234;

    // 0x1413bb05b: mov r10, r14
    r10 = v6234;

    // 0x1413bb084: mov r14, rdx
    r14 = v6305;

    // 0x1413bb098: mov rcx, rdi
    rcx = v6318;

    // 0x1413bb09f: mov rdx, rdi
    rdx = v6318;

    // 0x1413bb0be: add rsi, rdx
    rsi = t115;

    // 0x1413bb0c1: sub rsi, r11
    rsi = t116;

    // 0x1413bb0c4: sub rsi, rbx
    rsi = t117;

    // 0x1413bb0c7: sub rsi, r8
    rsi = v6401;

    // 0x1413bb0d4: add rax, rsi
    rax = t118;

    // 0x1413bb0d7: add r12, qword ptr [rbp - 0x48]
    r12 = v4138;

    // 0x1413bb0df: add r12, r15
    r12 = t119;

    // 0x1413bb0e2: add r12, qword ptr [rbp - 0x60]
    r12 = t120;

    // 0x1413bb0e6: add r12, r8
    r12 = v6451;

    // 0x1413bb0f3: add rcx, r12
    rcx = t121;

    // 0x1413bb0fa: mov r15, r14
    r15 = v6349;

    // 0x1413bb0fd: add rcx, rax
    rcx = v6469;

    // 0x1413bb100: mov r13, rcx
    r13 = v6483;

    // 0x1413bb107: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x1413bb114: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4263;

    // 0x1413bb11e: mov r8, qword ptr [rbp - 0x80]
    r8 = v4151;

    // 0x1413bb122: sub r8, rdx
    r8 = v6532;

    // 0x1413bb125: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5201;

    // 0x1413bb129: mov rcx, rdi
    rcx = v6542;

    // 0x1413bb13d: add rdx, rcx
    rdx = v6546;

    // 0x1413bb140: sub rsi, rdx
    rsi = v6552;

    // 0x1413bb150: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5231;

    // 0x1413bb157: imul rax, r9
    rax = v6577;

    // 0x1413bb15b: add rcx, rax
    rcx = v6587;

    // 0x1413bb15e: sub r8, rcx
    r8 = t122;

    // 0x1413bb161: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4203;

    // 0x1413bb168: mov rcx, rsi
    rcx = v6607;

    // 0x1413bb16b: sub rcx, rdx
    rcx = v6609;

    // 0x1413bb16e: sub rcx, rax
    rcx = t123;

    // 0x1413bb171: add rax, rdx
    rax = v6587;

    // 0x1413bb174: mov rdx, r8
    rdx = v6599;

    // 0x1413bb177: mov r11, qword ptr [rbp - 8]
    r11 = v5430;

    // 0x1413bb17b: imul rdx, r11
    rdx = t124;

    // 0x1413bb17f: sub rcx, rdx
    rcx = t125;

    // 0x1413bb182: sub r8, rdx
    r8 = t126;

    // 0x1413bb185: add rax, rdx
    rax = t127;

    // 0x1413bb188: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5721;

    // 0x1413bb18f: imul rcx, rbx
    rcx = v6643;

    // 0x1413bb193: sub r8, rcx
    r8 = t128;

    // 0x1413bb196: add rax, rcx
    rax = t129;

    // 0x1413bb199: mov r10, qword ptr [rbp - 0x10]
    r10 = v5882;

    // 0x1413bb19d: mov rcx, r10
    rcx = v6689;

    // 0x1413bb1a0: mov r14, qword ptr [rbp - 0x28]
    r14 = v6186;

    // 0x1413bb1a4: or rcx, r14
    rcx = v6691;

    // 0x1413bb1ae: or rcx, r15
    rcx = v6695;

    // 0x1413bb1b5: imul r8, rcx
    r8 = t130;

    // 0x1413bb1b9: add rax, r8
    rax = t131;

    // 0x1413bb1bc: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4164;

    // 0x1413bb1c3: sub rcx, rsi
    rcx = t132;

    // 0x1413bb1c6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4280;

    // 0x1413bb1ca: sub rdx, rsi
    rdx = t133;

    // 0x1413bb1cd: mov r8, rsi
    r8 = v6607;

    // 0x1413bb1d0: mov rsi, rdi
    rsi = v6542;

    // 0x1413bb1d7: mov rdi, rcx
    rdi = v6745;

    // 0x1413bb1da: lea rcx, [rsi + r8]
    rcx = v6763;

    // 0x1413bb1de: sub rdx, rsi
    rdx = v6755;

    // 0x1413bb1e1: sub rdi, rsi
    rdi = v6771;

    // 0x1413bb1e4: imul rdx, r9
    rdx = v6775;

    // 0x1413bb1e8: add rcx, rdx
    rcx = t134;

    // 0x1413bb1eb: sub rdi, rdx
    rdi = t135;

    // 0x1413bb1ee: mov rsi, rbx
    rsi = v6667;

    // 0x1413bb1f1: or rsi, r14
    rsi = v6811;

    // 0x1413bb1f4: or r10, r11
    r10 = t136;

    // 0x1413bb1fe: or rsi, r10
    rsi = t137;

    // 0x1413bb208: or rsi, r15
    rsi = v6838;

    // 0x1413bb212: mov rdx, rdi
    rdx = v6803;

    // 0x1413bb215: imul rdx, rsi
    rdx = t138;

    // 0x1413bb219: add rdx, rcx
    rdx = t139;

    // 0x1413bb21c: mov rsi, rdx
    rsi = v6880;

    // 0x1413bb23d: mov r8, qword ptr [rbp - 0x20]
    r8 = v2827;

    // 0x1413bb249: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4974;

    // 0x1413bb251: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2673;

    // 0x1413bb268: mov r13, rax
    r13 = v6986;

    // 0x1413bb280: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x1413bb295: mov r12, qword ptr [rbp - 0x18]
    r12 = v5201;

    // 0x1413bb29d: mov rdi, r11
    rdi = v7036;

    // 0x1413bb2a3: sub rdi, rsi
    rdi = v7048;

    // 0x1413bb2a6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3458;

    // 0x1413bb2c9: mov rax, r8
    rax = v6920;

    // 0x1413bb2cc: or rax, r14
    rax = v6693;

    // 0x1413bb2cf: or rax, rbx
    rax = v6667;

    // 0x1413bb2d6: imul rdx, r9
    rdx = v7066;

    // 0x1413bb2e1: sub rcx, rsi
    rcx = v7028;

    // 0x1413bb2ea: mov r8, rcx
    r8 = v7152;

    // 0x1413bb2ed: mov rax, qword ptr [rbp - 8]
    rax = v5430;

    // 0x1413bb2f1: imul r8, rax
    r8 = t140;

    // 0x1413bb2f8: sub rdi, r8
    rdi = t141;

    // 0x1413bb2fb: imul rdi, rbx
    rdi = v7176;

    // 0x1413bb2ff: mov rdx, rbx
    rdx = v6667;

    // 0x1413bb310: add rbx, r10
    rbx = v7194;

    // 0x1413bb313: mov r11, r9
    r11 = v6585;

    // 0x1413bb316: imul rbx, r9
    rbx = v7196;

    // 0x1413bb32e: imul r9, rax
    r9 = t142;

    // 0x1413bb339: sub r10, r9
    r10 = t143;

    // 0x1413bb346: add r12, r10
    r12 = t144;

    // 0x1413bb349: imul r12, rdx
    r12 = v7264;

    // 0x1413bb34d: mov r9, rdx
    r9 = v7188;

    // 0x1413bb353: mov rbx, r11
    rbx = v7204;

    // 0x1413bb356: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6820;

    // 0x1413bb35d: or r9, r11
    r9 = t145;

    // 0x1413bb360: or r9, r13
    r9 = t146;

    // 0x1413bb363: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4177;

    // 0x1413bb36a: lea r13, [r15 + rdx]
    r13 = t147;

    // 0x1413bb36e: imul r9, r13
    r9 = t148;

    // 0x1413bb372: and rdx, 0xffffffffffffff00
    rdx = t149;

    // 0x1413bb379: add rdx, qword ptr [rbp - 0xe8]
    rdx = t150;

    // 0x1413bb38a: imul r13, rdx
    r13 = t151;

    // 0x1413bb398: imul rax, rdx
    rax = t152;

    // 0x1413bb39c: add r13, r15
    r13 = t153;

    // 0x1413bb39f: add rax, r15
    rax = t154;

    // 0x1413bb3a2: sub r13, r9
    r13 = t155;

    // 0x1413bb3a5: sub rax, r9
    rax = t156;

    // 0x1413bb3a8: add r9, qword ptr [rbp - 0x60]
    r9 = t157;

    // 0x1413bb3b0: sub rax, r13
    rax = v7362;

    // 0x1413bb3b3: add r9, r13
    r9 = v7370;

    // 0x1413bb3c0: add r15, r9
    r15 = t158;

    // 0x1413bb3c3: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6481;

    // 0x1413bb3ce: add r15, rax
    r15 = v7400;

    // 0x1413bb3d1: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x1413bb3e6: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4263;

    // 0x1413bb409: or rax, r9
    rax = v7486;

    // 0x1413bb40c: mov r9, qword ptr [rbp - 0x20]
    r9 = v7103;

    // 0x1413bb410: or r9, rbx
    r9 = v7500;

    // 0x1413bb413: or r9, r11
    r9 = t159;

    // 0x1413bb416: or r9, r13
    r9 = v7509;

    // 0x1413bb419: or r9, qword ptr [rbp - 0x100]
    r9 = v7516;

    // 0x1413bb420: mov r15, qword ptr [rbp - 0x110]
    r15 = v4190;

    // 0x1413bb427: sub r15, rax
    r15 = v7530;

    // 0x1413bb42a: imul r9, r15
    r9 = t160;

    // 0x1413bb42e: add r9, rax
    r9 = v7540;

    // 0x1413bb438: sub rcx, r8
    rcx = t161;

    // 0x1413bb43b: sub rcx, rdi
    rcx = t162;

    // 0x1413bb43e: imul rcx, qword ptr [rbp - 0x80]
    rcx = t163;

    // 0x1413bb44d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7008;

    // 0x1413bb454: add rsi, rax
    rsi = v7587;

    // 0x1413bb45e: add rsi, r8
    rsi = t164;

    // 0x1413bb461: add rsi, rdi
    rsi = t165;

    // 0x1413bb464: add rsi, rcx
    rsi = t166;

    // 0x1413bb46e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4216;

    // 0x1413bb475: sub rcx, rdx
    rcx = t167;

    // 0x1413bb482: add rcx, rdx
    rcx = t168;

    // 0x1413bb485: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6838;

    // 0x1413bb48c: or rdx, rbx
    rdx = t169;

    // 0x1413bb48f: or rdx, r13
    rdx = v7668;

    // 0x1413bb492: or rdx, qword ptr [rbp - 0x70]
    rdx = t170;

    // 0x1413bb496: imul rcx, rdx
    rcx = t171;

    // 0x1413bb49a: mov rdi, rdx
    rdi = v7682;

    // 0x1413bb49d: add rcx, rax
    rcx = t172;

    // 0x1413bb4b1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x1413bb4b8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4231;

    // 0x1413bb4bf: sub rsi, rax
    rsi = t173;

    // 0x1413bb4cc: add rcx, rsi
    rcx = t174;

    // 0x1413bb4cf: imul rcx, rdi
    rcx = t175;

    // 0x1413bb4e0: add rsi, rcx
    rsi = t176;

    // 0x1413bb4f7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4246;

    // 0x1413bb4fe: mov r8, qword ptr [rbp - 0x40]
    r8 = v4280;

    // 0x1413bb502: sub rdi, r8
    rdi = v7787;

    // 0x1413bb50f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5201;

    // 0x1413bb51b: sub rax, r8
    rax = v7780;

    // 0x1413bb51e: sub rax, rcx
    rax = v7811;

    // 0x1413bb52e: imul rsi, rbx
    rsi = v7829;

    // 0x1413bb536: sub rdi, rcx
    rdi = v7791;

    // 0x1413bb539: add rax, rsi
    rax = v7837;

    // 0x1413bb53c: sub rdi, rsi
    rdi = t177;

    // 0x1413bb53f: imul rdi, qword ptr [rbp - 0x90]
    rdi = t178;

    // 0x1413bb547: add rdi, rax
    rdi = t179;

    // 0x1413bb55b: add rax, qword ptr [rbp - 0xf8]
    rax = t180;

    // 0x1413bb562: imul rax, qword ptr [rbp - 8]
    rax = t181;

    // 0x1413bb567: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6367;

    // 0x1413bb56b: sub rsi, rax
    rsi = t182;

    // 0x1413bb56e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4138;

    // 0x1413bb572: add rax, rdi
    rax = t183;

    // 0x1413bb57f: sub rcx, rax
    rcx = t184;

    // 0x1413bb582: mov r11, qword ptr [rbp - 0x10]
    r11 = v5882;

    // 0x1413bb586: imul rcx, r11
    rcx = t185;

    // 0x1413bb58a: add rax, rcx
    rax = t186;

    // 0x1413bb58d: sub rsi, rcx
    rsi = t187;

    // 0x1413bb59a: sub rcx, rax
    rcx = t188;

    // 0x1413bb59d: mov r8, qword ptr [rbp - 0x28]
    r8 = v6186;

    // 0x1413bb5a5: sub rsi, rcx
    rsi = v7948;

    // 0x1413bb5a8: mov r9, rsi
    r9 = v7972;

    // 0x1413bb5b5: add rsi, r9
    rsi = t189;

    // 0x1413bb5b8: add rcx, rax
    rcx = v7940;

    // 0x1413bb5c5: add rax, rcx
    rax = t190;

    // 0x1413bb5cc: add rax, rsi
    rax = v8002;

    // 0x1413bb5ee: add rcx, rax
    rcx = v8039;

    // 0x1413bb613: add rcx, rax
    rcx = v8074;

    // 0x1413bb62a: add rax, qword ptr [rbp - 0xf0]
    rax = t191;

    // 0x1413bb638: sub r10, r12
    r10 = t192;

    // 0x1413bb645: add rax, r10
    rax = t193;

    // 0x1413bb648: imul rax, r11
    rax = t194;

    // 0x1413bb64c: sub r10, rax
    r10 = t195;

    // 0x1413bb659: add rcx, r10
    rcx = t196;

    // 0x1413bb660: sub r10, rcx
    r10 = v8146;

    // 0x1413bb66d: add rsi, r10
    rsi = t197;

    // 0x1413bb674: add rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x1413bb67f: add rdx, qword ptr [rbp - 0x98]
    rdx = t198;

    // 0x1413bb686: add rdx, r12
    rdx = t199;

    // 0x1413bb689: add rdx, rax
    rdx = t200;

    // 0x1413bb68c: add rdx, rcx
    rdx = v8222;

    // 0x1413bb68f: add rdx, rsi
    rdx = v8230;

    // 0x1413bb69c: add rax, rdx
    rax = t201;

    // 0x1413bb69f: add rax, qword ptr [rbp - 0x68]
    rax = t202;

    // 0x1413bb6a3: mov r12, r14
    r12 = v7422;

    // 0x1413bb6ad: pop rbp
    rbp = v2057;

    // 0x1404697a3: mov rsp, r12
    rsp = v8264;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6735;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6888;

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
    rsi = v7414;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7544;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7627;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7695;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7759;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7871;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404697b3: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t203;
    *(uint8_t*)0x7fff001fee4e = t204;
    *(uint8_t*)0x7fff001fee4d = t205;
    *(uint8_t*)0x7fff001fee4c = t206;
    *(uint8_t*)0x7fff001fee4b = t207;
    *(uint8_t*)0x7fff001fee4a = t208;
    *(uint8_t*)0x7fff001fee49 = t209;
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
    *(uint8_t*)0x7fff001fee77 = t210;
    *(uint8_t*)0x7fff001fee76 = t211;
    *(uint8_t*)0x7fff001fee75 = t212;
    *(uint8_t*)0x7fff001fee74 = t213;
    *(uint8_t*)0x7fff001fee73 = t214;
    *(uint8_t*)0x7fff001fee72 = t215;
    *(uint8_t*)0x7fff001fee71 = t216;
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
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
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
    *(uint8_t*)0x7fff001feecf = t224;
    *(uint8_t*)0x7fff001feece = t225;
    *(uint8_t*)0x7fff001feecd = t226;
    *(uint8_t*)0x7fff001feecc = t227;
    *(uint8_t*)0x7fff001feecb = t228;
    *(uint8_t*)0x7fff001feeca = t229;
    *(uint8_t*)0x7fff001feec9 = t230;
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
    *(uint8_t*)0x7fff001fee27 = t231;
    *(uint8_t*)0x7fff001fee26 = t232;
    *(uint8_t*)0x7fff001fee25 = t233;
    *(uint8_t*)0x7fff001fee24 = t234;
    *(uint8_t*)0x7fff001fee23 = t235;
    *(uint8_t*)0x7fff001fee22 = t236;
    *(uint8_t*)0x7fff001fee21 = t237;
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
    *(uint8_t*)0x7fff001fef2f = t238;
    *(uint8_t*)0x7fff001fef2e = t239;
    *(uint8_t*)0x7fff001fef2d = t240;
    *(uint8_t*)0x7fff001fef2c = t241;
    *(uint8_t*)0x7fff001fef2b = t242;
    *(uint8_t*)0x7fff001fef2a = t243;
    *(uint8_t*)0x7fff001fef29 = t244;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t245;
    *(uint8_t*)0x7fff001fef3e = t246;
    *(uint8_t*)0x7fff001fef3d = t247;
    *(uint8_t*)0x7fff001fef3c = t248;
    *(uint8_t*)0x7fff001fef3b = t249;
    *(uint8_t*)0x7fff001fef3a = t250;
    *(uint8_t*)0x7fff001fef39 = t251;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t252;
    *(uint8_t*)0x7fff001fef46 = t253;
    *(uint8_t*)0x7fff001fef45 = t254;
    *(uint8_t*)0x7fff001fef44 = t255;
    *(uint8_t*)0x7fff001fef43 = t256;
    *(uint8_t*)0x7fff001fef42 = t257;
    *(uint8_t*)0x7fff001fef41 = t258;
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
    *(uint8_t*)0x7fff001fef67 = t259;
    *(uint8_t*)0x7fff001fef66 = t260;
    *(uint8_t*)0x7fff001fef65 = t261;
    *(uint8_t*)0x7fff001fef64 = t262;
    *(uint8_t*)0x7fff001fef63 = t263;
    *(uint8_t*)0x7fff001fef62 = t264;
    *(uint8_t*)0x7fff001fef61 = t265;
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
    *(uint8_t*)0x7fff001fef97 = t266;
    *(uint8_t*)0x7fff001fef96 = t267;
    *(uint8_t*)0x7fff001fef95 = t268;
    *(uint8_t*)0x7fff001fef94 = t269;
    *(uint8_t*)0x7fff001fef93 = t270;
    *(uint8_t*)0x7fff001fef92 = t271;
    *(uint8_t*)0x7fff001fef91 = t272;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t273;
    *(uint8_t*)0x7fff001fef9e = t274;
    *(uint8_t*)0x7fff001fef9d = t275;
    *(uint8_t*)0x7fff001fef9c = t276;
    *(uint8_t*)0x7fff001fef9b = t277;
    *(uint8_t*)0x7fff001fef9a = t278;
    *(uint8_t*)0x7fff001fef99 = t279;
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
    *(uint8_t*)0x7fff001fefb7 = t280;
    *(uint8_t*)0x7fff001fefb6 = t281;
    *(uint8_t*)0x7fff001fefb5 = t282;
    *(uint8_t*)0x7fff001fefb4 = t283;
    *(uint8_t*)0x7fff001fefb3 = t284;
    *(uint8_t*)0x7fff001fefb2 = t285;
    *(uint8_t*)0x7fff001fefb1 = t286;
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

    // 0x1404855c7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14009bf25: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14009bf36: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413ba547: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413ba55a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1413ba5a8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2827;

    // 0x1413ba5b8: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x7e7ec64064b0e1cc;

    // 0x1413ba5bf: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x1413ba5cd: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2900;

    // 0x1413ba5e4: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2955;

    // 0x1413ba617: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1413ba667: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1413ba6a9: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba6af: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x3fc0fcc;

    // 0x1413ba6eb: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba6f7: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba701: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x760687d;

    // 0x1413ba724: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3458;

    // 0x1413ba752: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x144a29abce543fd6;

    // 0x1413ba773: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3527;

    // 0x1413ba77a: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3594;

    // 0x1413ba80a: cmp r15, r8
    *(bytes<0>*)<sym> = 0xe5a52302cbb54da8;

    // 0x1413ba811: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3753;

    // 0x1413ba842: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0xc9;
    *(uint8_t*)0x7fff001fede6 = 0xce;
    *(uint8_t*)0x7fff001fede5 = 0x93;
    *(uint8_t*)0x7fff001fede4 = 0xde;
    *(uint8_t*)0x7fff001fede3 = 0x62;
    *(uint8_t*)0x7fff001fede2 = 0xa5;
    *(uint8_t*)0x7fff001fede1 = 0x40;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1413ba927: cmp rsi, r10
    *(bytes<0>*)<sym> = v3925;

    // 0x1413ba92e: cmp r9, r10
    *(bytes<0>*)<sym> = v4086;

    // 0x1413ba938: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x6d;
    *(uint8_t*)0x7fff001fedee = 0x3c;
    *(uint8_t*)0x7fff001feded = 0x6e;
    *(uint8_t*)0x7fff001fedec = 0x17;
    *(uint8_t*)0x7fff001fedeb = 0xb;
    *(uint8_t*)0x7fff001fedea = 0x8e;
    *(uint8_t*)0x7fff001fede9 = 0x72;
    *(uint64_t*)0x7fff001fede8 = v4138;

    // 0x1413ba940: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t287;
    *(uint8_t*)0x7fff001fedb6 = t288;
    *(uint8_t*)0x7fff001fedb5 = t289;
    *(uint8_t*)0x7fff001fedb4 = t290;
    *(uint8_t*)0x7fff001fedb3 = t291;
    *(uint8_t*)0x7fff001fedb2 = t292;
    *(uint8_t*)0x7fff001fedb1 = t293;
    *(uint64_t*)0x7fff001fedb0 = v4151;

    // 0x1413ba948: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t294;
    *(uint8_t*)0x7fff001feda6 = t295;
    *(uint8_t*)0x7fff001feda5 = t296;
    *(uint8_t*)0x7fff001feda4 = t297;
    *(uint8_t*)0x7fff001feda3 = t298;
    *(uint8_t*)0x7fff001feda2 = t299;
    *(uint8_t*)0x7fff001feda1 = t300;
    *(uint64_t*)0x7fff001feda0 = v4164;

    // 0x1413ba956: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t301;
    *(uint8_t*)0x7fff001fed2e = t302;
    *(uint8_t*)0x7fff001fed2d = t303;
    *(uint8_t*)0x7fff001fed2c = t304;
    *(uint8_t*)0x7fff001fed2b = t305;
    *(uint8_t*)0x7fff001fed2a = t306;
    *(uint8_t*)0x7fff001fed29 = t307;
    *(uint64_t*)0x7fff001fed28 = v4177;

    // 0x1413ba964: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t308;
    *(uint8_t*)0x7fff001fed26 = t309;
    *(uint8_t*)0x7fff001fed25 = t310;
    *(uint8_t*)0x7fff001fed24 = t311;
    *(uint8_t*)0x7fff001fed23 = t312;
    *(uint8_t*)0x7fff001fed22 = t313;
    *(uint8_t*)0x7fff001fed21 = t314;
    *(uint64_t*)0x7fff001fed20 = v4190;

    // 0x1413ba972: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t315;
    *(uint8_t*)0x7fff001fedae = t316;
    *(uint8_t*)0x7fff001fedad = t317;
    *(uint8_t*)0x7fff001fedac = t318;
    *(uint8_t*)0x7fff001fedab = t319;
    *(uint8_t*)0x7fff001fedaa = t320;
    *(uint8_t*)0x7fff001feda9 = t321;
    *(uint64_t*)0x7fff001feda8 = v4203;

    // 0x1413ba980: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t322;
    *(uint8_t*)0x7fff001fed1e = t323;
    *(uint8_t*)0x7fff001fed1d = t324;
    *(uint8_t*)0x7fff001fed1c = t325;
    *(uint8_t*)0x7fff001fed1b = t326;
    *(uint8_t*)0x7fff001fed1a = t327;
    *(uint8_t*)0x7fff001fed19 = t328;
    *(uint64_t*)0x7fff001fed18 = v4216;

    // 0x1413ba995: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t329;
    *(uint8_t*)0x7fff001fed16 = t330;
    *(uint8_t*)0x7fff001fed15 = t331;
    *(uint8_t*)0x7fff001fed14 = t332;
    *(uint8_t*)0x7fff001fed13 = t333;
    *(uint8_t*)0x7fff001fed12 = t334;
    *(uint8_t*)0x7fff001fed11 = t335;
    *(uint64_t*)0x7fff001fed10 = v4231;

    // 0x1413ba9aa: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t336;
    *(uint8_t*)0x7fff001fed0e = t337;
    *(uint8_t*)0x7fff001fed0d = t338;
    *(uint8_t*)0x7fff001fed0c = t339;
    *(uint8_t*)0x7fff001fed0b = t340;
    *(uint8_t*)0x7fff001fed0a = t341;
    *(uint8_t*)0x7fff001fed09 = t342;
    *(uint64_t*)0x7fff001fed08 = v4246;

    // 0x1413ba9c3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4263;

    // 0x1413ba9f8: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413baa01: cmp r13, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413baa14: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4367;

    // 0x1413baa54: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0x52;
    *(uint8_t*)0x7fff001ff00d = 0xab;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0x9d;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0xe8;
    *(uint64_t*)0x7fff001ff008 = v4433;

    // 0x1413baafd: mov dword ptr [rax + r15], ecx
    *(uint8_t*)0x7fff001fed83 = 0xc9;
    *(uint8_t*)0x7fff001fed82 = 0x52;
    *(uint8_t*)0x7fff001fed81 = 0x4c;
    *(uint8_t*)0x7fff001fed80 = 0x5b;
    *(uint32_t*)0x7fff001fed80 = 0xc9524c5b;

    // 0x1413bab96: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4280;

    // 0x1413babd1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4872;

    // 0x1413babda: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4894;

    // 0x1413bac1e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4974;

    // 0x1413bac2f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4996;

    // 0x1413bacdd: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5201;

    // 0x1413bacfb: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5231;

    // 0x1413bad2a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5275;

    // 0x1413bad73: cmp r15, rcx
    *(bytes<0>*)<sym> = t343;

    // 0x1413bada2: movzx ecx, r13b
    *(bytes<0>*)<sym> = t344;
    *(bytes<0>*)<sym> = t345;

    // 0x1413bada6: and r8d, ecx
    *(bytes<0>*)<sym> = t346;

    // 0x1413bada9: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t347;
    *(uint8_t*)0x7fff001fee2e = t348;
    *(uint8_t*)0x7fff001fee2d = t349;
    *(uint8_t*)0x7fff001fee2c = t350;
    *(uint8_t*)0x7fff001fee2b = t351;
    *(uint8_t*)0x7fff001fee2a = t352;
    *(uint8_t*)0x7fff001fee29 = t353;
    *(uint64_t*)0x7fff001fee28 = v5430;

    // 0x1413baddc: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t354;
    *(uint8_t*)0x7fff001fed3e = t355;
    *(uint8_t*)0x7fff001fed3d = t356;
    *(uint8_t*)0x7fff001fed3c = t357;
    *(uint8_t*)0x7fff001fed3b = t358;
    *(uint8_t*)0x7fff001fed3a = t359;
    *(uint8_t*)0x7fff001fed39 = t360;
    *(uint64_t*)0x7fff001fed38 = v5499;

    // 0x1413bae97: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5721;

    // 0x1413baee7: cmp r13, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x1413baf22: movzx ecx, r9b
    *(bytes<0>*)<sym> = t362;
    *(bytes<0>*)<sym> = t363;

    // 0x1413baf26: and r8d, ecx
    *(bytes<0>*)<sym> = t364;

    // 0x1413baf29: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v5882;

    // 0x1413baf37: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t372;
    *(uint8_t*)0x7fff001fed46 = t373;
    *(uint8_t*)0x7fff001fed45 = t374;
    *(uint8_t*)0x7fff001fed44 = t375;
    *(uint8_t*)0x7fff001fed43 = t376;
    *(uint8_t*)0x7fff001fed42 = t377;
    *(uint8_t*)0x7fff001fed41 = t378;
    *(uint64_t*)0x7fff001fed40 = v5911;

    // 0x1413baf5a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t379;
    *(uint8_t*)0x7fff001fedd6 = t380;
    *(uint8_t*)0x7fff001fedd5 = t381;
    *(uint8_t*)0x7fff001fedd4 = t382;
    *(uint8_t*)0x7fff001fedd3 = t383;
    *(uint8_t*)0x7fff001fedd2 = t384;
    *(uint8_t*)0x7fff001fedd1 = t385;
    *(uint64_t*)0x7fff001fedd0 = v5953;

    // 0x1413bb02a: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6186;

    // 0x1413bb046: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5978;

    // 0x1413bb07e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6c312e90ee76ab34;

    // 0x1413bb0ba: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xb4;
    *(uint8_t*)0x7fff001fee06 = 0x3;
    *(uint8_t*)0x7fff001fee05 = 0x25;
    *(uint8_t*)0x7fff001fee04 = 0x69;
    *(uint8_t*)0x7fff001fee03 = 0xe1;
    *(uint8_t*)0x7fff001fee02 = 0x52;
    *(uint8_t*)0x7fff001fee01 = 0x9a;
    *(uint64_t*)0x7fff001fee00 = v6367;

    // 0x1413bb103: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v6483;

    // 0x1413bb1a7: mov qword ptr [rbp - 0xd8], r15
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6481;

    // 0x1413bb1b1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t393;
    *(uint8_t*)0x7fff001fedb6 = t394;
    *(uint8_t*)0x7fff001fedb5 = t395;
    *(uint8_t*)0x7fff001fedb4 = t396;
    *(uint8_t*)0x7fff001fedb3 = t369;
    *(uint8_t*)0x7fff001fedb2 = t370;
    *(uint8_t*)0x7fff001fedb1 = t371;
    *(uint64_t*)0x7fff001fedb0 = v6713;

    // 0x1413bb1f7: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t397;
    *(uint8_t*)0x7fff001fed66 = t398;
    *(uint8_t*)0x7fff001fed65 = t399;
    *(uint8_t*)0x7fff001fed64 = t400;
    *(uint8_t*)0x7fff001fed63 = t401;
    *(uint8_t*)0x7fff001fed62 = t402;
    *(uint8_t*)0x7fff001fed61 = t403;
    *(uint64_t*)0x7fff001fed60 = v6820;

    // 0x1413bb201: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t404;
    *(uint8_t*)0x7fff001fedae = t405;
    *(uint8_t*)0x7fff001fedad = t406;
    *(uint8_t*)0x7fff001fedac = t407;
    *(uint8_t*)0x7fff001fedab = t408;
    *(uint8_t*)0x7fff001fedaa = t409;
    *(uint8_t*)0x7fff001feda9 = t410;
    *(uint64_t*)0x7fff001feda8 = v6838;

    // 0x1413bb20b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t411;
    *(uint8_t*)0x7fff001feda6 = t412;
    *(uint8_t*)0x7fff001feda5 = t413;
    *(uint8_t*)0x7fff001feda4 = t414;
    *(uint8_t*)0x7fff001feda3 = t415;
    *(uint8_t*)0x7fff001feda2 = t416;
    *(uint8_t*)0x7fff001feda1 = t417;
    *(uint64_t*)0x7fff001feda0 = v6856;

    // 0x1413bb22c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xe8;
    *(uint8_t*)0x7fff001fedd6 = 0x62;
    *(uint8_t*)0x7fff001fedd5 = 0xf0;
    *(uint8_t*)0x7fff001fedd4 = 0xdc;
    *(uint8_t*)0x7fff001fedd3 = 0x54;
    *(uint8_t*)0x7fff001fedd2 = 0x82;
    *(uint8_t*)0x7fff001fedd1 = 0x30;
    *(uint64_t*)0x7fff001fedd0 = v6892;

    // 0x1413bb255: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t418;
    *(uint8_t*)0x7fff001fee46 = t419;
    *(uint8_t*)0x7fff001fee45 = t420;
    *(uint8_t*)0x7fff001fee44 = t421;
    *(uint8_t*)0x7fff001fee43 = t422;
    *(uint8_t*)0x7fff001fee42 = t423;
    *(uint8_t*)0x7fff001fee41 = t424;
    *(uint64_t*)0x7fff001fee40 = v6491;

    // 0x1413bb258: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t425;
    *(uint8_t*)0x7fff001fee4e = t426;
    *(uint8_t*)0x7fff001fee4d = t427;
    *(uint8_t*)0x7fff001fee4c = t428;
    *(uint8_t*)0x7fff001fee4b = t429;
    *(uint8_t*)0x7fff001fee4a = t430;
    *(uint8_t*)0x7fff001fee49 = t431;
    *(uint64_t*)0x7fff001fee48 = v6735;

    // 0x1413bb25c: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
    *(uint64_t*)0x7fff001fee70 = v6888;

    // 0x1413bb26b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6986;

    // 0x1413bb27c: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x4b;
    *(uint8_t*)0x7fff001fedbe = 0xab;
    *(uint8_t*)0x7fff001fedbd = 0xa1;
    *(uint8_t*)0x7fff001fedbc = 0x75;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x21;
    *(uint8_t*)0x7fff001fedb9 = 0xfe;
    *(uint64_t*)0x7fff001fedb8 = v7008;

    // 0x1413bb2d2: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7103;

    // 0x1413bb2da: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x67;
    *(uint8_t*)0x7fff001fed96 = 0x57;
    *(uint8_t*)0x7fff001fed95 = 0x98;
    *(uint8_t*)0x7fff001fed94 = 0x61;
    *(uint8_t*)0x7fff001fed93 = 0x3a;
    *(uint8_t*)0x7fff001fed92 = 0x6d;
    *(uint8_t*)0x7fff001fed91 = 0x5b;
    *(uint64_t*)0x7fff001fed90 = v7121;

    // 0x1413bb31a: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xae;
    *(uint8_t*)0x7fff001fedfe = 0x22;
    *(uint8_t*)0x7fff001fedfd = 0x4f;
    *(uint8_t*)0x7fff001fedfc = 0x94;
    *(uint8_t*)0x7fff001fedfb = 0x87;
    *(uint8_t*)0x7fff001fedfa = 0x6c;
    *(uint8_t*)0x7fff001fedf9 = 0x48;
    *(uint64_t*)0x7fff001fedf8 = v7206;

    // 0x1413bb332: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t439;
    *(uint8_t*)0x7fff001fed9e = t440;
    *(uint8_t*)0x7fff001fed9d = t441;
    *(uint8_t*)0x7fff001fed9c = t442;
    *(uint8_t*)0x7fff001fed9b = t443;
    *(uint8_t*)0x7fff001fed9a = t444;
    *(uint8_t*)0x7fff001fed99 = t445;
    *(uint64_t*)0x7fff001fed98 = v7239;

    // 0x1413bb3d5: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t446;
    *(uint8_t*)0x7fff001feece = t447;
    *(uint8_t*)0x7fff001feecd = t448;
    *(uint8_t*)0x7fff001feecc = t449;
    *(uint8_t*)0x7fff001feecb = t450;
    *(uint8_t*)0x7fff001feeca = t451;
    *(uint8_t*)0x7fff001feec9 = t452;
    *(uint64_t*)0x7fff001feec8 = v7414;

    // 0x1413bb431: mov qword ptr [r14 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v7544;

    // 0x1413bb467: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t460;
    *(uint8_t*)0x7fff001fef36 = t461;
    *(uint8_t*)0x7fff001fef35 = t462;
    *(uint8_t*)0x7fff001fef34 = t463;
    *(uint8_t*)0x7fff001fef33 = t464;
    *(uint8_t*)0x7fff001fef32 = t465;
    *(uint8_t*)0x7fff001fef31 = t466;
    *(uint64_t*)0x7fff001fef30 = v7627;

    // 0x1413bb4a0: mov qword ptr [r14 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t467;
    *(uint8_t*)0x7fff001fef46 = t468;
    *(uint8_t*)0x7fff001fef45 = t469;
    *(uint8_t*)0x7fff001fef44 = t470;
    *(uint8_t*)0x7fff001fef43 = t471;
    *(uint8_t*)0x7fff001fef42 = t472;
    *(uint8_t*)0x7fff001fef41 = t473;
    *(uint64_t*)0x7fff001fef40 = v7695;

    // 0x1413bb4e3: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t474;
    *(uint8_t*)0x7fff001fef96 = t475;
    *(uint8_t*)0x7fff001fef95 = t476;
    *(uint8_t*)0x7fff001fef94 = t477;
    *(uint8_t*)0x7fff001fef93 = t478;
    *(uint8_t*)0x7fff001fef92 = t479;
    *(uint8_t*)0x7fff001fef91 = t480;
    *(uint64_t*)0x7fff001fef90 = v7759;

    // 0x1413bb54a: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t481;
    *(uint8_t*)0x7fff001fefb6 = t482;
    *(uint8_t*)0x7fff001fefb5 = t483;
    *(uint8_t*)0x7fff001fefb4 = t484;
    *(uint8_t*)0x7fff001fefb3 = t485;
    *(uint8_t*)0x7fff001fefb2 = t486;
    *(uint8_t*)0x7fff001fefb1 = t487;
    *(uint64_t*)0x7fff001fefb0 = v7871;

    // 0x1413bb5cf: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t488;
    *(uint8_t*)0x7fff001fefde = t489;
    *(uint8_t*)0x7fff001fefdd = t490;
    *(uint8_t*)0x7fff001fefdc = t491;
    *(uint8_t*)0x7fff001fefdb = t492;
    *(uint8_t*)0x7fff001fefda = t493;
    *(uint8_t*)0x7fff001fefd9 = t494;
    *(uint64_t*)0x7fff001fefd8 = v8014;

    // 0x1413bb5f1: mov qword ptr [r14 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x5;
    *(uint8_t*)0x7fff001fefe6 = 0x94;
    *(uint8_t*)0x7fff001fefe5 = 0x2d;
    *(uint8_t*)0x7fff001fefe4 = 0x3a;
    *(uint8_t*)0x7fff001fefe3 = 0x29;
    *(uint8_t*)0x7fff001fefe2 = 0x7e;
    *(uint8_t*)0x7fff001fefe1 = 0x86;
    *(uint64_t*)0x7fff001fefe0 = v8041;

    // 0x1413bb616: mov qword ptr [r14 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x2b;
    *(uint8_t*)0x7fff001fefee = 0x9b;
    *(uint8_t*)0x7fff001fefed = 0x66;
    *(uint8_t*)0x7fff001fefec = 0xda;
    *(uint8_t*)0x7fff001fefeb = 0x38;
    *(uint8_t*)0x7fff001fefea = 0x89;
    *(uint8_t*)0x7fff001fefe9 = 0x7d;
    *(uint64_t*)0x7fff001fefe8 = v8076;

    // 0x1413bb631: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t495;
    *(uint8_t*)0x7fff001feff6 = t496;
    *(uint8_t*)0x7fff001feff5 = t497;
    *(uint8_t*)0x7fff001feff4 = t498;
    *(uint8_t*)0x7fff001feff3 = t499;
    *(uint8_t*)0x7fff001feff2 = t500;
    *(uint8_t*)0x7fff001feff1 = t501;
    *(uint64_t*)0x7fff001feff0 = v8105;

    // 0x1404697a6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x1404697ab;

    // 0x1404697b3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x1404697b7;

    // 0x152abe79db8e8ba: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t502;
    *(uint8_t*)0x152abe79db8e8ba = t502;

    // 0x152abe79db8e8bc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t503;
    *(uint8_t*)0x152abe79db8e8ba = t503;

    // 0x152abe79db8e8be: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t504;
    *(uint8_t*)0x152abe79db8e8ba = t504;

    // 0x152abe79db8e8c0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t505;
    *(uint8_t*)0x152abe79db8e8ba = t505;

    // 0x152abe79db8e8c2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t506;
    *(uint8_t*)0x152abe79db8e8ba = t506;

    // 0x152abe79db8e8c4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t507;
    *(uint8_t*)0x152abe79db8e8ba = t507;

    // 0x152abe79db8e8c6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t508;
    *(uint8_t*)0x152abe79db8e8ba = t508;

    // 0x152abe79db8e8c8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t509;
    *(uint8_t*)0x152abe79db8e8ba = t509;

    // 0x152abe79db8e8ca: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t510;
    *(uint8_t*)0x152abe79db8e8ba = t510;

    // 0x152abe79db8e8cc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t511;
    *(uint8_t*)0x152abe79db8e8ba = t511;

    // 0x152abe79db8e8ce: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t512;
    *(uint8_t*)0x152abe79db8e8ba = t512;

    // 0x152abe79db8e8d0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t513;
    *(uint8_t*)0x152abe79db8e8ba = t513;

    // 0x152abe79db8e8d2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t514;
    *(uint8_t*)0x152abe79db8e8ba = t514;

    // 0x152abe79db8e8d4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t515;
    *(uint8_t*)0x152abe79db8e8ba = t515;

    // 0x152abe79db8e8d6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t516;
    *(uint8_t*)0x152abe79db8e8ba = t516;

    // 0x152abe79db8e8d8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t517;
    *(uint8_t*)0x152abe79db8e8ba = t517;

    // 0x152abe79db8e8da: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t518;
    *(uint8_t*)0x152abe79db8e8ba = t518;

    // 0x152abe79db8e8dc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t519;
    *(uint8_t*)0x152abe79db8e8ba = t519;

    // 0x152abe79db8e8de: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t520;
    *(uint8_t*)0x152abe79db8e8ba = t520;

    // 0x152abe79db8e8e0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t521;
    *(uint8_t*)0x152abe79db8e8ba = t521;

    // 0x152abe79db8e8e2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t522;
    *(uint8_t*)0x152abe79db8e8ba = t522;

    // 0x152abe79db8e8e4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t523;
    *(uint8_t*)0x152abe79db8e8ba = t523;

    // 0x152abe79db8e8e6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t524;
    *(uint8_t*)0x152abe79db8e8ba = t524;

    // 0x152abe79db8e8e8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t525;
    *(uint8_t*)0x152abe79db8e8ba = t525;

    // 0x152abe79db8e8ea: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t526;
    *(uint8_t*)0x152abe79db8e8ba = t526;

    // 0x152abe79db8e8ec: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t527;
    *(uint8_t*)0x152abe79db8e8ba = t527;

    // 0x152abe79db8e8ee: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t528;
    *(uint8_t*)0x152abe79db8e8ba = t528;

    // 0x152abe79db8e8f0: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t529;
    *(uint8_t*)0x152abe79db8e8ba = t529;

    // 0x152abe79db8e8f2: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t530;
    *(uint8_t*)0x152abe79db8e8ba = t530;

    // 0x152abe79db8e8f4: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t531;
    *(uint8_t*)0x152abe79db8e8ba = t531;

    // 0x152abe79db8e8f6: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t532;
    *(uint8_t*)0x152abe79db8e8ba = t532;

    // 0x152abe79db8e8f8: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t533;
    *(uint8_t*)0x152abe79db8e8ba = t533;

    // 0x152abe79db8e8fa: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t534;
    *(uint8_t*)0x152abe79db8e8ba = t534;

    // 0x152abe79db8e8fc: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t535;
    *(uint8_t*)0x152abe79db8e8ba = t535;

    // 0x152abe79db8e8fe: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t536;
    *(uint8_t*)0x152abe79db8e8ba = t536;

    // 0x152abe79db8e900: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t537;
    *(uint8_t*)0x152abe79db8e8ba = t537;

    // 0x152abe79db8e902: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t538;
    *(uint8_t*)0x152abe79db8e8ba = t538;

    // 0x152abe79db8e904: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t539;
    *(uint8_t*)0x152abe79db8e8ba = t539;

    // 0x152abe79db8e906: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t540;
    *(uint8_t*)0x152abe79db8e8ba = t540;

    // 0x152abe79db8e908: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t541;
    *(uint8_t*)0x152abe79db8e8ba = t541;

    // 0x152abe79db8e90a: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t542;
    *(uint8_t*)0x152abe79db8e8ba = t542;

    // 0x152abe79db8e90c: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t543;
    *(uint8_t*)0x152abe79db8e8ba = t543;

    // 0x152abe79db8e90e: add byte ptr [rax], al
    *(uint8_t*)0x152abe79db8e8ba = t544;
    *(uint8_t*)0x152abe79db8e8ba = t544;
```
