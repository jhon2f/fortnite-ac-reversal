# Devirtualized pseudocode — chain driver_140451fe5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140451fe5` |
| seed | `0x5a9229c853480b43` |
| insns_emulated | `4000` |
| expected_insns | `1046` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe14ba353f1cb2844` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 987 |
| raw mem_writes | 6839 |
| stmts after lifting | 7826 |
| constant-only writes before fold | 7041 |
| constant-only writes after fold  | 7041 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 6447 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0xe14ba353f1cb11ac
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe14ba353f1cb2846
```

## CSE common sub-expressions

```
    t1 = (v4963 ^ v4961)
    t2 = (v4965 * v4961)
    t3 = (v4976 >> 0x3c)
    t4 = (v4985 >> 0x20)
    t5 = (v4987 >> (zext<64>(extract<7:0>(v4978)) & 0x3f))
    t6 = (v4994 ^ v4972)
    t7 = (v5011 * v4961)
    t8 = (v5024 ^ v5022)
    t9 = (v5026 * v5022)
   t10 = (v5037 >> 0x3c)
   t11 = (v5046 >> 0x20)
   t12 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t13 = (v5055 ^ v5033)
   t14 = (v5062 * v5022)
   t15 = (v5018 ^ v5069)
   t16 = (v5082 ^ v5080)
   t17 = (v5084 * v5080)
   t18 = (v5095 >> 0x3c)
   t19 = (v5104 >> 0x20)
   t20 = (v5106 >> (zext<64>(extract<7:0>(v5097)) & 0x3f))
   t21 = (v5120 + v5073)
   t22 = (v5113 ^ v5091)
   t23 = (v5130 * v5080)
   t24 = (v5137 ^ v5069)
   t25 = (v5150 ^ v5148)
   t26 = (v5152 * v5148)
   t27 = (v5163 >> 0x3c)
   t28 = (v5172 >> 0x20)
   t29 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
   t30 = (v5188 ^ v5141)
   t31 = (v5181 ^ v5159)
   t32 = (v5197 * v5148)
   t33 = (v5204 ^ v5069)
   t34 = (v5215 ^ v5208)
   t35 = (v5217 | v5190)
   t36 = concat(0x0, ((v5259 == 1) ? 0x1 : 0x0))
   t37 = (v5265 ^ v5263)
   t38 = (v5267 * v5263)
   t39 = (v5278 >> 0x3c)
   t40 = (v5287 >> 0x20)
   t41 = (v5289 >> (zext<64>(extract<7:0>(v5280)) & 0x3f))
   t42 = (v5296 ^ v5274)
   t43 = (v5303 * v5263)
   t44 = (v5310 ^ v5069)
   t45 = concat(0x0, ((v5336 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5340)
   t47 = (v5341 * v5122)
   t48 = (v5375 ^ v5373)
   t49 = (v5379 * v5373)
   t50 = (v5390 >> 0x3c)
   t51 = (v5399 >> 0x20)
   t52 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t53 = (v5408 ^ v5386)
   t54 = (v5424 ^ v5422)
   t55 = (v5426 * v5422)
   t56 = (v5437 >> 0x3c)
   t57 = (v5446 >> 0x20)
   t58 = (v5448 >> (zext<64>(extract<7:0>(v5439)) & 0x3f))
   t59 = (v5415 * v5373)
   t60 = (v5455 ^ v5433)
   t61 = (v5466 * v5422)
   t62 = (v5473 ^ v5462)
   t63 = (v5486 ^ v5484)
   t64 = (v5488 * v5484)
   t65 = (v5499 >> 0x3c)
   t66 = (v5508 >> 0x20)
   t67 = (v5510 >> (zext<64>(extract<7:0>(v5501)) & 0x3f))
   t68 = (v5524 ^ v5477)
   t69 = (v5517 ^ v5495)
   t70 = (v5533 * v5484)
   t71 = (v5540 ^ v5462)
   t72 = (v5551 ^ v5544)
   t73 = (v5584 - v5348)
   t74 = (v5553 | v5526)
   t75 = concat(extract<63:8>(v5598), ((v5603 == 1) ? 0x1 : 0x0))
   t76 = (v5609 ^ v5607)
   t77 = (v5624 * v5607)
   t78 = (v5635 >> 0x3c)
   t79 = (v5644 >> 0x20)
   t80 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
   t81 = (v5653 ^ v5631)
   t82 = (v5660 * v5607)
   t83 = concat(0x0, (0x1 & ((v5603 == 1) ? 0x1 : 0x0)))
   t84 = (v5667 ^ v5462)
   t85 = concat(0x0, ((v5693 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5700)
   t87 = zext<?>(v5703)
   t88 = (v5726 ^ v5724)
   t89 = (v5728 * v5724)
   t90 = (v5739 >> 0x3c)
   t91 = (v5748 >> 0x20)
   t92 = (v5750 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
   t93 = (v5757 ^ v5735)
   t94 = (v5764 * v5724)
   t95 = (v5771 ^ v5462)
   t96 = (v5594 + v5348)
   t97 = (v5801 - v5793)
   t98 = (v5811 + v5803)
   t99 = (v5813 * v5711)
  t100 = (v5821 + v5793)
  t101 = (v6046 - v5867)
  t102 = (v6232 - v5867)
  t103 = (v6239 - v6069)
  t104 = (v6255 + v6247)
  t105 = (v6267 ^ v6265)
  t106 = (v6269 * v6265)
  t107 = (v6280 >> 0x3c)
  t108 = (v6289 >> 0x20)
  t109 = (v6291 >> (zext<64>(extract<7:0>(v6282)) & 0x3f))
  t110 = (v6307 ^ v6305)
  t111 = (v6309 * v6305)
  t112 = (v6320 >> 0x3c)
  t113 = (v6329 >> 0x20)
  t114 = (v6331 >> (zext<64>(extract<7:0>(v6322)) & 0x3f))
  t115 = (v6298 ^ v6276)
  t116 = (v6345 * v6265)
  t117 = (v6338 ^ v6316)
  t118 = (v6356 * v6305)
  t119 = (v6352 ^ v6363)
  t120 = (v6374 ^ v6367)
  t121 = (v6385 ^ v6383)
  t122 = (v6387 * v6383)
  t123 = (v6398 >> 0x3c)
  t124 = (v6407 >> 0x20)
  t125 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
  t126 = (v6416 ^ v6394)
  t127 = (v6423 * v6383)
  t128 = (v6430 ^ v6363)
  t129 = (v6441 ^ v6434)
  t130 = (v6452 ^ v6450)
  t131 = (v6454 * v6450)
  t132 = (v6465 >> 0x3c)
  t133 = (v6474 >> 0x20)
  t134 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
  t135 = (v6443 | v6376)
  t136 = (v6483 ^ v6461)
  t137 = (v6497 * v6450)
  t138 = (v6504 ^ v6363)
  t139 = (v6515 ^ v6508)
  t140 = (v5867 + v6069)
  t141 = (v6560 - v6552)
  t142 = (v6517 | v6490)
  t143 = concat(0x0, ((v6599 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6603)
  t145 = (v6626 - v6618)
  t146 = (v5867 + v6638)
  t147 = (v6651 + v6069)
  t148 = (v6683 + v6675)
  t149 = (v6716 - v6718)
  t150 = concat(extract<63:8>(v6675), 0x0)
  t151 = concat(extract<63:8>(v6675), 0x6c)
  t152 = zext<?>(v6776)
  t153 = zext<?>(v6781)
  t154 = zext<?>(v6791)
  t155 = zext<?>(v6794)
  t156 = zext<?>(v6802)
  t157 = zext<?>(v6811)
  t158 = zext<?>(v6820)
  t159 = zext<?>(v6828)
  t160 = zext<?>(v6837)
  t161 = zext<?>(v6840)
  t162 = zext<?>(v6849)
  t163 = (v6857 >> 0x17)
  t164 = zext<?>(v6866)
  t165 = zext<?>(v6869)
  t166 = (v6879 >> 0x16)
  t167 = zext<?>(v6888)
  t168 = concat(0x0, (((~(v6905) & ~(v6909)) == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v6921)
  t170 = zext<?>(v6932)
  t171 = zext<?>(v6941)
  t172 = (v6942 << 0x17)
  t173 = (v6850 | v6952)
  t174 = zext<?>(v6966)
  t175 = zext<?>(v6974)
  t176 = (v6982 >> 0x2e)
  t177 = (v4959 >> 0x2d)
  t178 = zext<?>(v6998)
  t179 = concat(0x0, (((~(v7015) & ~(v7019)) == 1) ? 0x1 : 0x0))
  t180 = zext<?>(v7030)
  t181 = concat(0x0, ((v7036 == 1) ? 0x1 : 0x0))
  t182 = zext<?>(v7040)
  t183 = zext<?>(v7048)
  t184 = zext<?>(v7056)
  t185 = zext<?>(v7073)
  t186 = zext<?>(v7082)
  t187 = (v6959 & v7091)
  t188 = zext<?>(v7100)
  t189 = (v7101 << 0x2e)
  t190 = (v7093 | v7109)
  t191 = (v7116 - v6768)
  t192 = concat(extract<63:8>(v7057), 0x0)
  t193 = zext<?>(v7243)
  t194 = concat(extract<63:8>(v7244), 0x0)
  t195 = zext<?>(v7254)
  t196 = concat(extract<63:8>(v7255), extract<7:0>((v7246 * 0x8)))
  t197 = concat(extract<63:8>(v7255), (extract<7:0>((v7246 * 0x8)) & 0x3f))
  t198 = zext<?>(v7306)
  t199 = (v7324 * v7316)
  t200 = (v7326 - v7135)
  t201 = (v7194 - v7378)
  t202 = (v7393 + v7385)
  t203 = concat(extract<63:8>(v7385), 0x6c)
  t204 = concat(extract<63:8>(v7385), 0x6d)
  t205 = (v7434 + v7428)
  t206 = (v7463 - v7470)
  t207 = (v7480 + v7472)
  t208 = (v7196 - v7668)
  t209 = (v7678 | v7680)
  t210 = (v7689 * v7682)
  t211 = (v7701 + v7697)
  t212 = (v7726 | v7682)
  t213 = (v7742 * v7670)
  t214 = (v7749 + v7668)
  t215 = (v7774 - v7781)
  t216 = (v7791 + v7783)
  t217 = (v7805 - v7781)
  t218 = (v7918 + v5775)
  t219 = (v7920 * v7680)
  t220 = (v7946 + v7928)
  t221 = (v7973 * v7740)
  t222 = (v7697 - v7713)
  t223 = (v7987 + v7979)
  t224 = (v8009 + v8001)
  t225 = (v8031 + v8023)
  t226 = (v7975 + v7932)
  t227 = (v8045 + v7713)
  t228 = (v8085 + v8077)
  t229 = (v8087 + v7350)
  t230 = extract<63:56>(v2048)
  t231 = extract<55:48>(v2048)
  t232 = extract<47:40>(v2048)
  t233 = extract<39:32>(v2048)
  t234 = extract<31:24>(v2048)
  t235 = extract<23:16>(v2048)
  t236 = extract<15:8>(v2048)
  t237 = extract<63:56>(v2050)
  t238 = extract<55:48>(v2050)
  t239 = extract<47:40>(v2050)
  t240 = extract<39:32>(v2050)
  t241 = extract<31:24>(v2050)
  t242 = extract<23:16>(v2050)
  t243 = extract<15:8>(v2050)
  t244 = extract<63:56>(v2054)
  t245 = extract<55:48>(v2054)
  t246 = extract<47:40>(v2054)
  t247 = extract<39:32>(v2054)
  t248 = extract<31:24>(v2054)
  t249 = extract<23:16>(v2054)
  t250 = extract<15:8>(v2054)
  t251 = extract<63:56>(v2058)
  t252 = extract<55:48>(v2058)
  t253 = extract<47:40>(v2058)
  t254 = extract<39:32>(v2058)
  t255 = extract<31:24>(v2058)
  t256 = extract<23:16>(v2058)
  t257 = extract<15:8>(v2058)
  t258 = extract<63:56>(v2056)
  t259 = extract<55:48>(v2056)
  t260 = extract<47:40>(v2056)
  t261 = extract<39:32>(v2056)
  t262 = extract<31:24>(v2056)
  t263 = extract<23:16>(v2056)
  t264 = extract<15:8>(v2056)
  t265 = extract<63:56>(v2051)
  t266 = extract<55:48>(v2051)
  t267 = extract<47:40>(v2051)
  t268 = extract<39:32>(v2051)
  t269 = extract<31:24>(v2051)
  t270 = extract<23:16>(v2051)
  t271 = extract<15:8>(v2051)
  t272 = extract<63:56>(v2053)
  t273 = extract<55:48>(v2053)
  t274 = extract<47:40>(v2053)
  t275 = extract<39:32>(v2053)
  t276 = extract<31:24>(v2053)
  t277 = extract<23:16>(v2053)
  t278 = extract<15:8>(v2053)
  t279 = extract<63:56>(v2055)
  t280 = extract<55:48>(v2055)
  t281 = extract<47:40>(v2055)
  t282 = extract<39:32>(v2055)
  t283 = extract<31:24>(v2055)
  t284 = extract<23:16>(v2055)
  t285 = extract<15:8>(v2055)
  t286 = extract<63:56>(v2057)
  t287 = extract<55:48>(v2057)
  t288 = extract<47:40>(v2057)
  t289 = extract<39:32>(v2057)
  t290 = extract<31:24>(v2057)
  t291 = extract<23:16>(v2057)
  t292 = extract<15:8>(v2057)
  t293 = extract<63:56>(v2403)
  t294 = extract<55:48>(v2403)
  t295 = extract<47:40>(v2403)
  t296 = extract<39:32>(v2403)
  t297 = extract<31:24>(v2403)
  t298 = extract<23:16>(v2403)
  t299 = extract<15:8>(v2403)
  t300 = extract<63:56>(v2059)
  t301 = extract<55:48>(v2059)
  t302 = extract<47:40>(v2059)
  t303 = extract<39:32>(v2059)
  t304 = extract<31:24>(v2059)
  t305 = extract<23:16>(v2059)
  t306 = extract<15:8>(v2059)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = (v5314 - v5321)
  t315 = (extract<31:0>(v5338) & extract<31:0>(v5261))
  t316 = extract<63:56>(v5377)
  t317 = extract<55:48>(v5377)
  t318 = extract<47:40>(v5377)
  t319 = extract<39:32>(v5377)
  t320 = extract<31:24>(v5377)
  t321 = extract<23:16>(v5377)
  t322 = extract<15:8>(v5377)
  t323 = (v5678 - v5685)
  t324 = (0x1 & ((v5603 == 1) ? 0x1 : 0x0))
  t325 = zext<?>(v5699)
  t326 = (extract<31:0>(v5697) & v5700)
  t327 = extract<63:56>(v5704)
  t328 = extract<55:48>(v5704)
  t329 = extract<47:40>(v5704)
  t330 = extract<39:32>(v5704)
  t331 = extract<31:24>(v5703)
  t332 = extract<23:16>(v5703)
  t333 = extract<15:8>(v5703)
  t334 = extract<63:56>(v5775)
  t335 = extract<55:48>(v5775)
  t336 = extract<47:40>(v5775)
  t337 = extract<39:32>(v5775)
  t338 = extract<31:24>(v5775)
  t339 = extract<23:16>(v5775)
  t340 = extract<15:8>(v5775)
  t341 = extract<31:0>(v6601)
  t342 = extract<63:56>(v6697)
  t343 = extract<55:48>(v6697)
  t344 = extract<47:40>(v6697)
  t345 = extract<39:32>(v6697)
  t346 = extract<31:24>(v6697)
  t347 = extract<23:16>(v6697)
  t348 = extract<15:8>(v6697)
  t349 = extract<63:56>(v6718)
  t350 = extract<55:48>(v6718)
  t351 = extract<47:40>(v6718)
  t352 = extract<39:32>(v6718)
  t353 = extract<31:24>(v6718)
  t354 = extract<23:16>(v6718)
  t355 = extract<15:8>(v6718)
  t356 = extract<31:0>(v4959)
  t357 = (v6776 & 0x7fffff)
  t358 = (v6791 & 0x3cf7e1)
  t359 = (v6794 + v6794)
  t360 = (0x3cf7e1 + extract<31:0>(v4959))
  t361 = (v6811 & 0x7fffff)
  t362 = -(v6802)
  t363 = extract<31:0>((v4959 + v6829))
  t364 = (v6837 + 0x3cf7e1)
  t365 = (v6840 & 0x7fffff)
  t366 = extract<31:0>(v6859)
  t367 = (v6866 & 0x7fffff)
  t368 = (extract<31:0>(v6881) & 0x9de6e)
  t369 = (v6849 - v6820)
  t370 = (v6820 - v6781)
  t371 = ((extract<31:0>(v6859) + 0x44ef37) + zext<?>(v6915))
  t372 = (v6921 - v6888)
  t373 = (v6932 - extract<31:0>(v6911))
  t374 = (v6941 & 0x7fffff)
  t375 = (v6921 & 0x7fffff)
  t376 = (extract<31:0>(v6991) & 0x285fd)
  t377 = (v6966 - v6974)
  t378 = (v6888 | extract<31:0>(v6911))
  t379 = (extract<31:0>(v7038) & extract<31:0>(v6911))
  t380 = (v7040 | extract<31:0>(v7021))
  t381 = (v7048 + v6998)
  t382 = (v6974 - v6869)
  t383 = (extract<31:0>(v6984) + zext<?>(v7067))
  t384 = (v7073 - v7056)
  t385 = (v7082 + 0x142fe)
  t386 = extract<31:0>(v7190)
  t387 = extract<31:0>((v7246 * 0x8))
  t388 = (extract<7:0>((v7246 * 0x8)) & 0x3f)
  t389 = zext<?>(v7305)
  t390 = extract<63:56>(v7350)
  t391 = extract<55:48>(v7350)
  t392 = extract<47:40>(v7350)
  t393 = extract<39:32>(v7350)
  t394 = extract<31:24>(v7350)
  t395 = extract<23:16>(v7350)
  t396 = extract<15:8>(v7350)
  t397 = extract<63:56>(v7342)
  t398 = extract<55:48>(v7342)
  t399 = extract<47:40>(v7342)
  t400 = extract<39:32>(v7342)
  t401 = extract<31:24>(v7342)
  t402 = extract<23:16>(v7342)
  t403 = extract<15:8>(v7342)
  t404 = extract<63:56>(v7442)
  t405 = extract<55:48>(v7442)
  t406 = extract<47:40>(v7442)
  t407 = extract<39:32>(v7442)
  t408 = extract<31:24>(v7442)
  t409 = extract<23:16>(v7442)
  t410 = extract<15:8>(v7442)
  t411 = extract<63:56>(v7494)
  t412 = extract<55:48>(v7494)
  t413 = extract<47:40>(v7494)
  t414 = extract<39:32>(v7494)
  t415 = extract<31:24>(v7494)
  t416 = extract<23:16>(v7494)
  t417 = extract<15:8>(v7494)
  t418 = extract<63:56>(v7753)
  t419 = extract<55:48>(v7753)
  t420 = extract<47:40>(v7753)
  t421 = extract<39:32>(v7753)
  t422 = extract<31:24>(v7753)
  t423 = extract<23:16>(v7753)
  t424 = extract<15:8>(v7753)
  t425 = extract<63:56>(v7835)
  t426 = extract<55:48>(v7835)
  t427 = extract<47:40>(v7835)
  t428 = extract<39:32>(v7835)
  t429 = extract<31:24>(v7835)
  t430 = extract<23:16>(v7835)
  t431 = extract<15:8>(v7835)
  t432 = extract<63:56>(v7954)
  t433 = extract<55:48>(v7954)
  t434 = extract<47:40>(v7954)
  t435 = extract<39:32>(v7954)
  t436 = extract<31:24>(v7954)
  t437 = extract<23:16>(v7954)
  t438 = extract<15:8>(v7954)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14216a9b1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14182ef30: mov rbp, rsp
    rbp = v2783;

    // 0x14182ef3a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14182ef42: mov r9, qword ptr [r12 + 0x1a0]
    r9 = v2744;

    // 0x14182ef71: mov rdi, rdx
    rdi = v2851;

    // 0x14182ef8c: mov rsi, rax
    rsi = v2805;

    // 0x14182efa6: imul rsi, rdi
    rsi = v2908;

    // 0x14182efdf: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14182f019: mov rbx, rcx
    rbx = v2994;

    // 0x14182f01f: mov r8, rcx
    r8 = v2994;

    // 0x14182f022: mov r10, rcx
    r10 = v2994;

    // 0x14182f037: mov rsi, rdx
    rsi = v3098;

    // 0x14182f045: mov r11, r8
    r11 = v3091;

    // 0x14182f04c: mov r8, rdi
    r8 = v3111;

    // 0x14182f05a: mov r14, rbx
    r14 = v3062;

    // 0x14182f061: add r8, rcx
    r8 = v3137;

    // 0x14182f064: mov rax, r8
    rax = v3154;

    // 0x14182f067: add r8, rsi
    r8 = v3104;

    // 0x14182f06a: mov rbx, r8
    rbx = v3164;

    // 0x14182f084: add rdx, rdi
    rdx = v3182;

    // 0x14182f087: sub rsi, r14
    rsi = v3180;

    // 0x14182f08a: add rdx, rsi
    rdx = v3204;

    // 0x14182f09c: add rsi, rdx
    rsi = v3212;

    // 0x14182f0ac: mov r10, rbx
    r10 = v3172;

    // 0x14182f0c2: mov rax, r13
    rax = v3293;

    // 0x14182f0de: mov r8, rdi
    r8 = v3321;

    // 0x14182f0e1: xor r8, rdx
    r8 = v3323;

    // 0x14182f0e8: mov rcx, r8
    rcx = v3334;

    // 0x14182f0ef: mov rsi, r8
    rsi = v3334;

    // 0x14182f10a: mov r11, rdi
    r11 = v3321;

    // 0x14182f10d: xor r11, r8
    r11 = v3374;

    // 0x14182f114: mov rcx, r11
    rcx = v3385;

    // 0x14182f11b: mov rdx, r11
    rdx = v3385;

    // 0x14182f139: mov rax, rdi
    rax = v3321;

    // 0x14182f13c: xor rax, r8
    rax = v3432;

    // 0x14182f143: mov rcx, rax
    rcx = v3443;

    // 0x14182f14a: mov r11, rax
    r11 = v3443;

    // 0x14182f190: xor rdi, rax
    rdi = v3531;

    // 0x14182f197: mov rcx, rdi
    rcx = v3540;

    // 0x14182f19e: mov rsi, rdi
    rsi = v3540;

    // 0x14182f205: mov rsi, rcx
    rsi = v3658;

    // 0x14182f21c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x14182f220: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x14182f242: mov rcx, rdi
    rcx = v3713;

    // 0x14182f255: mov rax, rbx
    rax = v3172;

    // 0x14182f26a: mov rdx, rcx
    rdx = v3741;

    // 0x14182f2df: mov rdx, rsi
    rdx = v3974;

    // 0x14182f2e9: mov rcx, rdx
    rcx = v3992;

    // 0x14182f2f0: mov r10, rdx
    r10 = v3992;

    // 0x14182f307: mov r11, rsi
    r11 = v3974;

    // 0x14182f311: mov rcx, r11
    rcx = v4039;

    // 0x14182f318: mov rdx, r11
    rdx = v4039;

    // 0x14182f34d: mov rdi, rsi
    rdi = v3974;

    // 0x14182f357: mov rcx, rdi
    rcx = v4117;

    // 0x14182f35e: mov r10, rdi
    r10 = v4117;

    // 0x14182f398: mov rcx, rsi
    rcx = v4189;

    // 0x14182f39f: mov rdi, rsi
    rdi = v4189;

    // 0x14182f3df: mov rcx, rax
    rcx = v4286;

    // 0x14182f3fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3039;

    // 0x14182f403: add rax, rdx
    rax = v4324;

    // 0x14182f406: mov r12, qword ptr [rbp - 0x38]
    r12 = v3091;

    // 0x14182f411: mov rcx, r8
    rcx = v4348;

    // 0x14182f418: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3062;

    // 0x14182f423: mov r9, rbx
    r9 = v4363;

    // 0x14182f435: add r9, rsi
    r9 = v4376;

    // 0x14182f438: mov rdi, r9
    rdi = v4391;

    // 0x14182f43b: add r9, rcx
    r9 = v4354;

    // 0x14182f477: mov rcx, r9
    rcx = v4401;

    // 0x14182f500: mov r11, r15
    r11 = v4431;

    // 0x14182f57d: mov r12, qword ptr [rbp - 0x70]
    r12 = v2807;

    // 0x14182f58b: mov r10, rcx
    r10 = v4910;

    // 0x14182f592: mov r11, qword ptr [rbp - 0x30]
    r11 = v2673;

    // 0x14182f596: mov rbx, qword ptr [r11 + 0x88]
    rbx = v2058;

    // 0x14182f5a7: mov rdi, rbx
    rdi = v4959;

    // 0x14182f5aa: xor rdi, rsi
    rdi = t1;

    // 0x14182f5ad: imul rdi, rsi
    rdi = t2;

    // 0x14182f5b1: mov rcx, rdi
    rcx = v4972;

    // 0x14182f5b4: shr rcx, 0x3c
    rcx = t3;

    // 0x14182f5b8: mov rdx, rdi
    rdx = v4972;

    // 0x14182f5bb: shr rdx, 0x20
    rdx = t4;

    // 0x14182f5bf: shr rdx, cl
    rdx = t5;

    // 0x14182f5cf: xor rdx, rdi
    rdx = t6;

    // 0x14182f5d2: imul rdx, rsi
    rdx = t7;

    // 0x14182f5e0: mov rdi, rbx
    rdi = v4959;

    // 0x14182f5e3: xor rdi, rsi
    rdi = t8;

    // 0x14182f5e6: imul rdi, rsi
    rdi = t9;

    // 0x14182f5ea: mov rcx, rdi
    rcx = v5033;

    // 0x14182f5ed: shr rcx, 0x3c
    rcx = t10;

    // 0x14182f5f1: mov rax, rdi
    rax = v5033;

    // 0x14182f5f4: shr rax, 0x20
    rax = t11;

    // 0x14182f5f8: shr rax, cl
    rax = t12;

    // 0x14182f5fb: xor rax, rdi
    rax = t13;

    // 0x14182f5fe: imul rax, rsi
    rax = t14;

    // 0x14182f602: xor rdx, rax
    rdx = t15;

    // 0x14182f60f: mov r9, rbx
    r9 = v4959;

    // 0x14182f612: xor r9, r8
    r9 = t16;

    // 0x14182f615: imul r9, r8
    r9 = t17;

    // 0x14182f619: mov rcx, r9
    rcx = v5091;

    // 0x14182f61c: shr rcx, 0x3c
    rcx = t18;

    // 0x14182f620: mov rdi, r9
    rdi = v5091;

    // 0x14182f623: shr rdi, 0x20
    rdi = t19;

    // 0x14182f627: shr rdi, cl
    rdi = t20;

    // 0x14182f634: add rsi, rdx
    rsi = t21;

    // 0x14182f637: xor rdi, r9
    rdi = t22;

    // 0x14182f63a: imul rdi, r8
    rdi = t23;

    // 0x14182f63e: xor rdi, rax
    rdi = t24;

    // 0x14182f64b: mov r8, rbx
    r8 = v4959;

    // 0x14182f64e: xor r8, rdx
    r8 = t25;

    // 0x14182f651: imul r8, rdx
    r8 = t26;

    // 0x14182f655: mov rcx, r8
    rcx = v5159;

    // 0x14182f658: shr rcx, 0x3c
    rcx = t27;

    // 0x14182f65c: mov r9, r8
    r9 = v5159;

    // 0x14182f65f: shr r9, 0x20
    r9 = t28;

    // 0x14182f663: shr r9, cl
    r9 = t29;

    // 0x14182f670: xor rcx, rdi
    rcx = t30;

    // 0x14182f673: xor r9, r8
    r9 = t31;

    // 0x14182f676: imul r9, rdx
    r9 = t32;

    // 0x14182f67a: xor r9, rax
    r9 = t33;

    // 0x14182f687: xor rdi, r9
    rdi = t34;

    // 0x14182f68f: add r15, r10
    r15 = v4944;

    // 0x14182f69b: or rdi, rcx
    rdi = t35;

    // 0x14182f69e: sete dl
    rdx = t36;

    // 0x14182f6ab: mov r8, rbx
    r8 = v4959;

    // 0x14182f6ae: xor r8, rdi
    r8 = t37;

    // 0x14182f6b1: imul r8, rdi
    r8 = t38;

    // 0x14182f6b5: mov rcx, r8
    rcx = v5274;

    // 0x14182f6b8: shr rcx, 0x3c
    rcx = t39;

    // 0x14182f6bc: mov r9, r8
    r9 = v5274;

    // 0x14182f6bf: shr r9, 0x20
    r9 = t40;

    // 0x14182f6c3: shr r9, cl
    r9 = t41;

    // 0x14182f6c6: xor r9, r8
    r9 = t42;

    // 0x14182f6c9: imul r9, rdi
    r9 = t43;

    // 0x14182f6cd: xor r9, rax
    r9 = t44;

    // 0x14182f6df: sete al
    rax = t45;

    // 0x14182f6e2: and eax, edx
    rax = t46;

    // 0x14182f6e4: imul rax, rsi
    rax = t47;

    // 0x14182f6fb: mov rcx, qword ptr [r11 + 0x170]
    rcx = v2049;

    // 0x14182f70c: mov rsi, rcx
    rsi = v5371;

    // 0x14182f70f: mov r11, rcx
    r11 = v5371;

    // 0x14182f712: xor rsi, rdx
    rsi = t48;

    // 0x14182f715: imul rsi, rdx
    rsi = t49;

    // 0x14182f719: mov rcx, rsi
    rcx = v5386;

    // 0x14182f71c: shr rcx, 0x3c
    rcx = t50;

    // 0x14182f720: mov r9, rsi
    r9 = v5386;

    // 0x14182f723: shr r9, 0x20
    r9 = t51;

    // 0x14182f727: shr r9, cl
    r9 = t52;

    // 0x14182f72a: xor r9, rsi
    r9 = t53;

    // 0x14182f737: mov r10, r11
    r10 = v5377;

    // 0x14182f73a: xor r10, r8
    r10 = t54;

    // 0x14182f73d: imul r10, r8
    r10 = t55;

    // 0x14182f741: mov rcx, r10
    rcx = v5433;

    // 0x14182f744: shr rcx, 0x3c
    rcx = t56;

    // 0x14182f748: mov rsi, r10
    rsi = v5433;

    // 0x14182f74b: shr rsi, 0x20
    rsi = t57;

    // 0x14182f74f: shr rsi, cl
    rsi = t58;

    // 0x14182f752: imul r9, rdx
    r9 = t59;

    // 0x14182f756: xor rsi, r10
    rsi = t60;

    // 0x14182f759: imul rsi, r8
    rsi = t61;

    // 0x14182f75d: xor rsi, r9
    rsi = t62;

    // 0x14182f76a: mov r8, r11
    r8 = v5377;

    // 0x14182f76d: xor r8, rdx
    r8 = t63;

    // 0x14182f770: imul r8, rdx
    r8 = t64;

    // 0x14182f774: mov rcx, r8
    rcx = v5495;

    // 0x14182f777: shr rcx, 0x3c
    rcx = t65;

    // 0x14182f77b: mov r10, r8
    r10 = v5495;

    // 0x14182f77e: shr r10, 0x20
    r10 = t66;

    // 0x14182f782: shr r10, cl
    r10 = t67;

    // 0x14182f78f: xor rcx, rsi
    rcx = t68;

    // 0x14182f792: xor r10, r8
    r10 = t69;

    // 0x14182f795: imul r10, rdx
    r10 = t70;

    // 0x14182f799: xor r10, r9
    r10 = t71;

    // 0x14182f7a6: xor rdx, r10
    rdx = t72;

    // 0x14182f7c0: mov r10, r13
    r10 = v5582;

    // 0x14182f7c3: sub r10, rax
    r10 = t73;

    // 0x14182f7c6: imul r10, rsi
    r10 = v5586;

    // 0x14182f7ca: or rdx, rcx
    rdx = t74;

    // 0x14182f7cd: sete dl
    rdx = t75;

    // 0x14182f7da: mov r8, r11
    r8 = v5377;

    // 0x14182f7dd: mov r15, r11
    r15 = v5377;

    // 0x14182f7e4: xor r8, rsi
    r8 = t76;

    // 0x14182f7e7: imul r8, rsi
    r8 = t77;

    // 0x14182f7eb: mov rcx, r8
    rcx = v5631;

    // 0x14182f7ee: shr rcx, 0x3c
    rcx = t78;

    // 0x14182f7f2: mov r11, r8
    r11 = v5631;

    // 0x14182f7f5: shr r11, 0x20
    r11 = t79;

    // 0x14182f7f9: shr r11, cl
    r11 = t80;

    // 0x14182f7fc: xor r11, r8
    r11 = t81;

    // 0x14182f7ff: imul r11, rsi
    r11 = t82;

    // 0x14182f803: and dil, dl
    rdi = t83;

    // 0x14182f806: xor r11, r9
    r11 = t84;

    // 0x14182f81b: sete dl
    rdx = t85;

    // 0x14182f81e: movzx ecx, dil
    rcx = t86;

    // 0x14182f822: and edx, ecx
    rdx = t87;

    // 0x14182f824: mov rdi, rdx
    rdi = v5704;

    // 0x14182f838: mov rsi, r15
    rsi = v5611;

    // 0x14182f83b: xor rsi, rdx
    rsi = t88;

    // 0x14182f83e: imul rsi, rdx
    rsi = t89;

    // 0x14182f842: mov rcx, rsi
    rcx = v5735;

    // 0x14182f845: shr rcx, 0x3c
    rcx = t90;

    // 0x14182f849: mov r8, rsi
    r8 = v5735;

    // 0x14182f84c: shr r8, 0x20
    r8 = t91;

    // 0x14182f850: shr r8, cl
    r8 = t92;

    // 0x14182f853: xor r8, rsi
    r8 = t93;

    // 0x14182f856: imul r8, rdx
    r8 = t94;

    // 0x14182f85a: xor r8, r9
    r8 = t95;

    // 0x14182f861: add r10, rax
    r10 = t96;

    // 0x14182f864: mov rcx, r8
    rcx = v5775;

    // 0x14182f867: sub rcx, r10
    rcx = t97;

    // 0x14182f874: add rax, rcx
    rax = t98;

    // 0x14182f877: imul rax, rdi
    rax = t99;

    // 0x14182f885: mov r8, qword ptr [rbp - 0x78]
    r8 = v2994;

    // 0x14182f889: mov rdi, r8
    rdi = v5827;

    // 0x14182f88c: xor rdi, rdx
    rdi = v5825;

    // 0x14182f893: mov rcx, rdi
    rcx = v5838;

    // 0x14182f89a: mov rsi, rdi
    rsi = v5838;

    // 0x14182f8a4: add rax, r10
    rax = t100;

    // 0x14182f8b8: mov rdi, r8
    rdi = v5827;

    // 0x14182f8bb: xor rdi, rdx
    rdi = v5886;

    // 0x14182f8c2: mov rcx, rdi
    rcx = v5897;

    // 0x14182f8c9: mov r9, rdi
    r9 = v5897;

    // 0x14182f8f4: mov rdi, r8
    rdi = v5827;

    // 0x14182f8f7: mov r10, r8
    r10 = v5827;

    // 0x14182f8fa: xor rdi, rsi
    rdi = v5953;

    // 0x14182f901: mov rcx, rdi
    rcx = v5966;

    // 0x14182f908: mov r8, rdi
    r8 = v5966;

    // 0x14182f937: mov r8, qword ptr [rbp - 0x28]
    r8 = v2851;

    // 0x14182f948: sub rdi, rax
    rdi = t101;

    // 0x14182f956: imul rdi, rsi
    rdi = v6048;

    // 0x14182f96d: mov r8, r10
    r8 = v5957;

    // 0x14182f970: mov r14, r10
    r14 = v5957;

    // 0x14182f973: xor r8, rsi
    r8 = v6089;

    // 0x14182f97a: mov rcx, r8
    rcx = v6102;

    // 0x14182f981: mov r10, r8
    r10 = v6102;

    // 0x14182f9a8: mov r11, rsi
    r11 = v6166;

    // 0x14182f9b5: mov r8, r14
    r8 = v6093;

    // 0x14182f9b8: xor r8, rsi
    r8 = v6170;

    // 0x14182f9bf: mov rcx, r8
    rcx = v6181;

    // 0x14182f9c6: mov r10, r8
    r10 = v6181;

    // 0x14182f9d6: mov r14, r11
    r14 = v6212;

    // 0x14182f9e3: sub r10, rax
    r10 = t102;

    // 0x14182f9e6: sub r10, rdi
    r10 = t103;

    // 0x14182f9f3: add r9, r10
    r9 = t104;

    // 0x14182fa00: mov r10, rbx
    r10 = v4959;

    // 0x14182fa03: xor r10, rsi
    r10 = t105;

    // 0x14182fa06: imul r10, rsi
    r10 = t106;

    // 0x14182fa0a: mov rcx, r10
    rcx = v6276;

    // 0x14182fa0d: shr rcx, 0x3c
    rcx = t107;

    // 0x14182fa11: mov r8, r10
    r8 = v6276;

    // 0x14182fa14: shr r8, 0x20
    r8 = t108;

    // 0x14182fa18: shr r8, cl
    r8 = t109;

    // 0x14182fa25: mov r15, rbx
    r15 = v4959;

    // 0x14182fa28: xor r15, r11
    r15 = t110;

    // 0x14182fa2b: imul r15, r11
    r15 = t111;

    // 0x14182fa2f: mov rcx, r15
    rcx = v6316;

    // 0x14182fa32: shr rcx, 0x3c
    rcx = t112;

    // 0x14182fa36: mov rdx, r15
    rdx = v6316;

    // 0x14182fa39: shr rdx, 0x20
    rdx = t113;

    // 0x14182fa3d: shr rdx, cl
    rdx = t114;

    // 0x14182fa40: xor r8, r10
    r8 = t115;

    // 0x14182fa43: imul r8, rsi
    r8 = t116;

    // 0x14182fa47: xor rdx, r15
    rdx = t117;

    // 0x14182fa4a: imul rdx, r11
    rdx = t118;

    // 0x14182fa4e: xor r8, rdx
    r8 = t119;

    // 0x14182fa5b: xor rsi, r8
    rsi = t120;

    // 0x14182fa68: mov r10, rbx
    r10 = v4959;

    // 0x14182fa6b: xor r10, r8
    r10 = t121;

    // 0x14182fa6e: imul r10, r8
    r10 = t122;

    // 0x14182fa72: mov rcx, r10
    rcx = v6394;

    // 0x14182fa75: shr rcx, 0x3c
    rcx = t123;

    // 0x14182fa79: mov r11, r10
    r11 = v6394;

    // 0x14182fa7c: shr r11, 0x20
    r11 = t124;

    // 0x14182fa80: shr r11, cl
    r11 = t125;

    // 0x14182fa83: xor r11, r10
    r11 = t126;

    // 0x14182fa86: imul r11, r8
    r11 = t127;

    // 0x14182fa8a: xor r11, rdx
    r11 = t128;

    // 0x14182fa97: xor r8, r11
    r8 = t129;

    // 0x14182faa4: mov r11, rbx
    r11 = v4959;

    // 0x14182faa7: xor r11, r10
    r11 = t130;

    // 0x14182faaa: imul r11, r10
    r11 = t131;

    // 0x14182faae: mov rcx, r11
    rcx = v6461;

    // 0x14182fab1: shr rcx, 0x3c
    rcx = t132;

    // 0x14182fab5: mov r15, r11
    r15 = v6461;

    // 0x14182fab8: shr r15, 0x20
    r15 = t133;

    // 0x14182fabc: shr r15, cl
    r15 = t134;

    // 0x14182fabf: or r8, rsi
    r8 = t135;

    // 0x14182fac2: xor r15, r11
    r15 = t136;

    // 0x14182fac5: imul r15, r10
    r15 = t137;

    // 0x14182fac9: xor r15, rdx
    r15 = t138;

    // 0x14182fad6: xor rdx, r15
    rdx = t139;

    // 0x14182fae4: mov r15, qword ptr [rbp - 0x20]
    r15 = v2981;

    // 0x14182faee: lea r11, [rax + rdi]
    r11 = t140;

    // 0x14182faf2: add r11, r9
    r11 = v6550;

    // 0x14182faff: sub rcx, r11
    rcx = t141;

    // 0x14182fb11: or rdx, r8
    rdx = t142;

    // 0x14182fb14: sete r10b
    r10 = t143;

    // 0x14182fb18: or r10d, dword ptr [rbp - 0x50]
    r10 = t144;

    // 0x14182fb1f: add r11, rcx
    r11 = v6552;

    // 0x14182fb2c: sub rdx, r11
    rdx = t145;

    // 0x14182fb2f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2673;

    // 0x14182fb33: mov r8, qword ptr [rsi]
    r8 = v2710;

    // 0x14182fb3a: add rax, r8
    rax = t146;

    // 0x14182fb3d: add rax, rdi
    rax = t147;

    // 0x14182fb40: add rax, r9
    rax = v6659;

    // 0x14182fb43: add rax, rcx
    rax = v6667;

    // 0x14182fb50: add rcx, rax
    rcx = t148;

    // 0x14182fb57: add rcx, rdx
    rcx = v6685;

    // 0x14182fb61: mov r12, qword ptr [rsi + 8]
    r12 = v2048;

    // 0x14182fb65: mov rcx, qword ptr [rsi + 0x50]
    rcx = v2054;

    // 0x14182fb69: sub r12, rcx
    r12 = t149;

    // 0x14182fb70: mov al, byte ptr [rbp - 0x60]
    rax = t150;

    // 0x14182fb73: or al, byte ptr [rbp - 0x18]
    rax = t151;

    // 0x14182fb7e: or r9, r14
    r9 = v6219;

    // 0x14182fb85: add r12, rcx
    r12 = v6718;

    // 0x14182fb88: mov r11d, ebx
    r11 = t152;

    // 0x14182fb90: and r11d, esi
    r11 = t153;

    // 0x14182fb98: mov ecx, ebx
    rcx = t154;

    // 0x14182fb9a: and ecx, eax
    rcx = t155;

    // 0x14182fb9c: add ecx, ecx
    rcx = t156;

    // 0x14182fb9e: add eax, ebx
    rax = t157;

    // 0x14182fba0: and eax, esi
    rax = t158;

    // 0x14182fba2: neg ecx
    rcx = t159;

    // 0x14182fba4: lea r15d, [rbx + rcx]
    r15 = t160;

    // 0x14182fba8: add r15d, 0x3cf7e1
    r15 = t161;

    // 0x14182fbaf: and r15d, esi
    r15 = t162;

    // 0x14182fbb2: mov rdx, rbx
    rdx = v4959;

    // 0x14182fbb5: shr rdx, 0x17
    rdx = t163;

    // 0x14182fbb9: mov edi, edx
    rdi = t164;

    // 0x14182fbbb: and edi, esi
    rdi = t165;

    // 0x14182fbc3: mov r8, rbx
    r8 = v4959;

    // 0x14182fbc6: shr r8, 0x16
    r8 = t166;

    // 0x14182fbca: and r8d, 0x9de6e
    r8 = t167;

    // 0x14182fbd6: seta cl
    rcx = t168;

    // 0x14182fbdc: adc edx, 0x44ef37
    rdx = t169;

    // 0x14182fbe2: mov eax, edx
    rax = t169;

    // 0x14182fbe4: sub eax, r8d
    rax = t170;

    // 0x14182fbe7: sub eax, ecx
    rax = t171;

    // 0x14182fbe9: mov esi, eax
    rsi = t171;

    // 0x14182fbeb: shl rax, 0x17
    rax = t172;

    // 0x14182fbef: or r15, rax
    r15 = t173;

    // 0x14182fbf2: and esi, r14d
    rsi = t174;

    // 0x14182fbf5: and edx, r14d
    rdx = t175;

    // 0x14182fbf8: mov r11, rbx
    r11 = v4959;

    // 0x14182fbfb: shr r11, 0x2e
    r11 = t176;

    // 0x14182fbff: shr rbx, 0x2d
    rbx = t177;

    // 0x14182fc03: and ebx, 0x285fd
    rbx = t178;

    // 0x14182fc0d: seta al
    rax = t179;

    // 0x14182fc12: or r8d, ecx
    r8 = t180;

    // 0x14182fc15: sete sil
    rsi = t181;

    // 0x14182fc19: and esi, ecx
    rsi = t182;

    // 0x14182fc1b: or esi, eax
    rsi = t183;

    // 0x14182fc1d: add esi, ebx
    rsi = t184;

    // 0x14182fc21: adc r11d, 0
    r11 = t185;

    // 0x14182fc25: sub r11d, esi
    r11 = t186;

    // 0x14182fc32: and r15, rax
    r15 = t187;

    // 0x14182fc35: add r11d, 0x142fe
    r11 = t188;

    // 0x14182fc3c: shl r11, 0x2e
    r11 = t189;

    // 0x14182fc40: or r15, r11
    r15 = t190;

    // 0x14182fc43: sub r15, r12
    r15 = t191;

    // 0x14182fc4b: add r15, r12
    r15 = v6768;

    // 0x14182fc4e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3604;

    // 0x14182fc5c: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4266;

    // 0x14182fc71: seta sil
    rsi = t192;

    // 0x14182fc75: mov r12, qword ptr [rbp - 0x30]
    r12 = v2673;

    // 0x14182fc79: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14182fc7e: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14182fc86: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x14182fc92: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v2931;

    // 0x14182fc99: mov r11, qword ptr [rbp - 0x58]
    r11 = v4409;

    // 0x14182fc9d: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5228;

    // 0x14182fcad: mov ecx, esi
    rcx = t193;

    // 0x14182fcaf: sbb cl, 0
    rcx = t194;

    // 0x14182fcb2: lea edi, [rcx*8]
    rdi = t195;

    // 0x14182fcb9: or dil, bl
    rdi = t196;

    // 0x14182fcbf: seta cl
    rcx = t194;

    // 0x14182fcd3: and dil, 0x3f
    rdi = t197;

    // 0x14182fcd7: shl cl, 6
    rcx = t194;

    // 0x14182fcda: sub dil, cl
    rdi = t197;

    // 0x14182fcdd: movzx ecx, dil
    rcx = t198;

    // 0x14182fce1: or rcx, rsi
    rcx = v7307;

    // 0x14182fce4: add rcx, qword ptr [rbp - 0xd0]
    rcx = v7309;

    // 0x14182fcf5: imul rsi, rcx
    rsi = t199;

    // 0x14182fcf9: sub rsi, r15
    rsi = t200;

    // 0x14182fd00: add rsi, r15
    rsi = v7135;

    // 0x14182fd03: mov r15, qword ptr [rbp - 0x88]
    r15 = v6697;

    // 0x14182fd1d: mov r11, qword ptr [rbp - 0x70]
    r11 = v2807;

    // 0x14182fd24: sub rax, rcx
    rax = t201;

    // 0x14182fd31: add rsi, rax
    rsi = t202;

    // 0x14182fd34: mov al, byte ptr [rbp - 0x18]
    rax = t203;

    // 0x14182fd37: or al, byte ptr [rbp - 3]
    rax = t204;

    // 0x14182fd40: or rax, r10
    rax = v7414;

    // 0x14182fd43: imul rax, rsi
    rax = v7395;

    // 0x14182fd54: add rsi, rax
    rsi = t205;

    // 0x14182fd69: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6718;

    // 0x14182fd6d: sub rax, rsi
    rax = t206;

    // 0x14182fd7a: add rcx, rax
    rcx = t207;

    // 0x14182fd81: add rcx, rsi
    rcx = v7470;

    // 0x14182fda9: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3713;

    // 0x14182fdba: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2994;

    // 0x14182fdbe: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4910;

    // 0x14182fdd0: sub rsi, r9
    rsi = v7587;

    // 0x14182fdd6: add rsi, rax
    rsi = v7595;

    // 0x14182fdd9: lea rax, [r9 + rdi]
    rax = v7566;

    // 0x14182fddd: sub rcx, r9
    rcx = v7568;

    // 0x14182fde0: mov r14, qword ptr [rbp - 0x28]
    r14 = v6570;

    // 0x14182fde8: add rax, rsi
    rax = v7613;

    // 0x14182fdeb: sub rcx, rsi
    rcx = v7615;

    // 0x14182fdf2: add rcx, rax
    rcx = v7629;

    // 0x14182fdfd: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7198;

    // 0x14182fe01: sub rdx, rdi
    rdx = t208;

    // 0x14182fe04: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5569;

    // 0x14182fe08: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5704;

    // 0x14182fe0f: or rsi, r8
    rsi = t209;

    // 0x14182fe19: imul r13, rsi
    r13 = t210;

    // 0x14182fe27: add rax, r13
    rax = t211;

    // 0x14182fe2a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6056;

    // 0x14182fe31: imul rax, rcx
    rax = v7703;

    // 0x14182fe35: or rcx, r14
    rcx = v7711;

    // 0x14182fe38: mov rbx, qword ptr [rbp - 0x90]
    rbx = v6219;

    // 0x14182fe3f: or rcx, rbx
    rcx = v7717;

    // 0x14182fe42: or rcx, rsi
    rcx = t212;

    // 0x14182fe45: mov r9, rsi
    r9 = v7682;

    // 0x14182fe48: or rcx, r10
    rcx = v7733;

    // 0x14182fe4b: imul rcx, rdx
    rcx = t213;

    // 0x14182fe4f: add rcx, rdi
    rcx = t214;

    // 0x14182fe67: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5377;

    // 0x14182fe6b: sub rcx, rdi
    rcx = t215;

    // 0x14182fe78: add rdx, rcx
    rdx = t216;

    // 0x14182fe7f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3658;

    // 0x14182fe86: sub rsi, rdi
    rsi = t217;

    // 0x14182fe89: sub rsi, rdx
    rsi = v7807;

    // 0x14182fe90: add rsi, rdx
    rsi = v7801;

    // 0x14182fe93: add rsi, rdi
    rsi = v7781;

    // 0x14182feab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6638;

    // 0x14182feaf: mov rdx, rdi
    rdx = v7863;

    // 0x14182fed3: add rdx, rsi
    rdx = v7887;

    // 0x14182fee8: add rcx, qword ptr [rbp - 0x10]
    rcx = t218;

    // 0x14182feec: imul rcx, r8
    rcx = t219;

    // 0x14182fef0: mov r8, qword ptr [rbp - 0x80]
    r8 = v3690;

    // 0x14182fef4: mov rsi, rdi
    rsi = v7863;

    // 0x14182ff07: add rdx, rcx
    rdx = t220;

    // 0x14182ff1c: imul rcx, r9
    rcx = t221;

    // 0x14182ff20: sub r13, rax
    r13 = t222;

    // 0x14182ff2d: add rdx, r13
    rdx = t223;

    // 0x14182ff34: sub r13, rdx
    r13 = v7979;

    // 0x14182ff41: add rsi, r13
    rsi = t224;

    // 0x14182ff48: sub r13, rsi
    r13 = v8001;

    // 0x14182ff55: add rdi, r13
    rdi = t225;

    // 0x14182ff5c: add rcx, r8
    rcx = t226;

    // 0x14182ff5f: add rcx, rax
    rcx = t227;

    // 0x14182ff62: add rcx, rdx
    rcx = v8053;

    // 0x14182ff65: add rcx, rsi
    rcx = v8061;

    // 0x14182ff68: add rcx, rdi
    rcx = v8069;

    // 0x14182ff75: add rax, rcx
    rax = t228;

    // 0x14182ff78: add rax, r15
    rax = t229;

    // 0x14182ff82: pop rbp
    rbp = v2057;

    // 0x14043b36d: mov rsp, r12
    rsp = v7192;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7342;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7442;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7494;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7649;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7753;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7835;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043b37d: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t230;
    *(uint8_t*)0x7fff001fee4e = t231;
    *(uint8_t*)0x7fff001fee4d = t232;
    *(uint8_t*)0x7fff001fee4c = t233;
    *(uint8_t*)0x7fff001fee4b = t234;
    *(uint8_t*)0x7fff001fee4a = t235;
    *(uint8_t*)0x7fff001fee49 = t236;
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
    *(uint8_t*)0x7fff001fee77 = t237;
    *(uint8_t*)0x7fff001fee76 = t238;
    *(uint8_t*)0x7fff001fee75 = t239;
    *(uint8_t*)0x7fff001fee74 = t240;
    *(uint8_t*)0x7fff001fee73 = t241;
    *(uint8_t*)0x7fff001fee72 = t242;
    *(uint8_t*)0x7fff001fee71 = t243;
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
    *(uint8_t*)0x7fff001fee97 = t244;
    *(uint8_t*)0x7fff001fee96 = t245;
    *(uint8_t*)0x7fff001fee95 = t246;
    *(uint8_t*)0x7fff001fee94 = t247;
    *(uint8_t*)0x7fff001fee93 = t248;
    *(uint8_t*)0x7fff001fee92 = t249;
    *(uint8_t*)0x7fff001fee91 = t250;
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
    *(uint8_t*)0x7fff001feecf = t251;
    *(uint8_t*)0x7fff001feece = t252;
    *(uint8_t*)0x7fff001feecd = t253;
    *(uint8_t*)0x7fff001feecc = t254;
    *(uint8_t*)0x7fff001feecb = t255;
    *(uint8_t*)0x7fff001feeca = t256;
    *(uint8_t*)0x7fff001feec9 = t257;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t258;
    *(uint8_t*)0x7fff001fee26 = t259;
    *(uint8_t*)0x7fff001fee25 = t260;
    *(uint8_t*)0x7fff001fee24 = t261;
    *(uint8_t*)0x7fff001fee23 = t262;
    *(uint8_t*)0x7fff001fee22 = t263;
    *(uint8_t*)0x7fff001fee21 = t264;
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
    *(uint8_t*)0x7fff001fef2f = t265;
    *(uint8_t*)0x7fff001fef2e = t266;
    *(uint8_t*)0x7fff001fef2d = t267;
    *(uint8_t*)0x7fff001fef2c = t268;
    *(uint8_t*)0x7fff001fef2b = t269;
    *(uint8_t*)0x7fff001fef2a = t270;
    *(uint8_t*)0x7fff001fef29 = t271;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t272;
    *(uint8_t*)0x7fff001fef3e = t273;
    *(uint8_t*)0x7fff001fef3d = t274;
    *(uint8_t*)0x7fff001fef3c = t275;
    *(uint8_t*)0x7fff001fef3b = t276;
    *(uint8_t*)0x7fff001fef3a = t277;
    *(uint8_t*)0x7fff001fef39 = t278;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t279;
    *(uint8_t*)0x7fff001fef46 = t280;
    *(uint8_t*)0x7fff001fef45 = t281;
    *(uint8_t*)0x7fff001fef44 = t282;
    *(uint8_t*)0x7fff001fef43 = t283;
    *(uint8_t*)0x7fff001fef42 = t284;
    *(uint8_t*)0x7fff001fef41 = t285;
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
    *(uint8_t*)0x7fff001fef67 = t286;
    *(uint8_t*)0x7fff001fef66 = t287;
    *(uint8_t*)0x7fff001fef65 = t288;
    *(uint8_t*)0x7fff001fef64 = t289;
    *(uint8_t*)0x7fff001fef63 = t290;
    *(uint8_t*)0x7fff001fef62 = t291;
    *(uint8_t*)0x7fff001fef61 = t292;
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
    *(uint8_t*)0x7fff001fef97 = t293;
    *(uint8_t*)0x7fff001fef96 = t294;
    *(uint8_t*)0x7fff001fef95 = t295;
    *(uint8_t*)0x7fff001fef94 = t296;
    *(uint8_t*)0x7fff001fef93 = t297;
    *(uint8_t*)0x7fff001fef92 = t298;
    *(uint8_t*)0x7fff001fef91 = t299;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t300;
    *(uint8_t*)0x7fff001fef9e = t301;
    *(uint8_t*)0x7fff001fef9d = t302;
    *(uint8_t*)0x7fff001fef9c = t303;
    *(uint8_t*)0x7fff001fef9b = t304;
    *(uint8_t*)0x7fff001fef9a = t305;
    *(uint8_t*)0x7fff001fef99 = t306;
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
    *(uint8_t*)0x7fff001fefb7 = t307;
    *(uint8_t*)0x7fff001fefb6 = t308;
    *(uint8_t*)0x7fff001fefb5 = t309;
    *(uint8_t*)0x7fff001fefb4 = t310;
    *(uint8_t*)0x7fff001fefb3 = t311;
    *(uint8_t*)0x7fff001fefb2 = t312;
    *(uint8_t*)0x7fff001fefb1 = t313;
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

    // 0x140451ffc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14216a9c2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14216a9d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14216a9e5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14182ef2f: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14182ef4a: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xee;
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x14182ef58: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1baa46496ceb3c35;

    // 0x14182ef6b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1baa46496ceb3c36;

    // 0x14182ef74: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x14182ef92: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2879;

    // 0x14182efaa: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2916;

    // 0x14182efb1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v2931;

    // 0x14182efc2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfd487d3d213294e5;

    // 0x14182efc5: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14182efd5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfd487d3d213294e6;

    // 0x14182efdb: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2981;

    // 0x14182f010: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3039;

    // 0x14182f025: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2994;

    // 0x14182f048: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3091;

    // 0x14182f05d: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3062;

    // 0x14182f091: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3220;

    // 0x14182f0b5: cmp rcx, rax
    *(bytes<0>*)<sym> = v3137;

    // 0x14182f0bc: cmp r10, rax
    *(bytes<0>*)<sym> = v3261;

    // 0x14182f0c9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3303;

    // 0x14182f182: mov dword ptr [rbp - 0x68], r14d
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14182f1bf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xb66bb3d03d27748a;

    // 0x14182f1c6: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3604;

    // 0x14182f1d7: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0xe8;
    *(uint8_t*)0x7fff001fedc6 = 0x73;
    *(uint8_t*)0x7fff001fedc5 = 0xe8;
    *(uint8_t*)0x7fff001fedc4 = 0x66;
    *(uint8_t*)0x7fff001fedc3 = 0xb6;
    *(uint8_t*)0x7fff001fedc2 = 0xd5;
    *(uint8_t*)0x7fff001fedc1 = 0x41;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x14182f208: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x78;
    *(uint8_t*)0x7fff001fed56 = 0x80;
    *(uint8_t*)0x7fff001fed55 = 0xdc;
    *(uint8_t*)0x7fff001fed54 = 0x56;
    *(uint8_t*)0x7fff001fed53 = 0x4f;
    *(uint8_t*)0x7fff001fed52 = 0x3b;
    *(uint8_t*)0x7fff001fed51 = 0x48;
    *(uint64_t*)0x7fff001fed50 = v3658;

    // 0x14182f227: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3690;

    // 0x14182f23b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xfb;
    *(uint8_t*)0x7fff001fed6e = 0xb2;
    *(uint8_t*)0x7fff001fed6d = 0x4f;
    *(uint8_t*)0x7fff001fed6c = 0x96;
    *(uint8_t*)0x7fff001fed6b = 0xd1;
    *(uint8_t*)0x7fff001fed6a = 0xce;
    *(uint8_t*)0x7fff001fed69 = 0xa3;
    *(uint64_t*)0x7fff001fed68 = v3713;

    // 0x14182f258: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3172;

    // 0x14182f27d: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffd7332b;

    // 0x14182f2a2: cmp ebx, edi
    *(bytes<0>*)<sym> = 0xffc5aff8;

    // 0x14182f2a9: test edx, 0x7fffff
    *(bytes<0>*)<sym> = 0x3a5008;

    // 0x14182f33a: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc3d815641fa0615c;

    // 0x14182f340: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14182f37c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xfd8dad8292d80183;

    // 0x14182f383: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14182f3c2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xc92a260ed287dc0a;

    // 0x14182f3cd: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x14182f3d3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4266;

    // 0x14182f3e2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4286;

    // 0x14182f431: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4376;

    // 0x14182f443: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4409;

    // 0x14182f48c: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f496: cmp edx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f4c1: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f4cf: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f509: cmp qword ptr [rbp - 0x10], rdi
    *(bytes<0>*)<sym> = v4376;

    // 0x14182f510: cmp r15, rdi
    *(bytes<0>*)<sym> = v4431;

    // 0x14182f534: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f543: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182f58e: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xe1;
    *(uint8_t*)0x7fff001fedee = 0x4b;
    *(uint8_t*)0x7fff001feded = 0xa3;
    *(uint8_t*)0x7fff001fedec = 0x53;
    *(uint8_t*)0x7fff001fedeb = 0xf1;
    *(uint8_t*)0x7fff001fedea = 0xcb;
    *(uint8_t*)0x7fff001fede9 = 0x11;
    *(uint64_t*)0x7fff001fede8 = v4910;

    // 0x14182f692: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0xe1;
    *(uint8_t*)0x7fff001fed8e = 0x4b;
    *(uint8_t*)0x7fff001fed8d = 0xa3;
    *(uint8_t*)0x7fff001fed8c = 0x53;
    *(uint8_t*)0x7fff001fed8b = 0xf1;
    *(uint8_t*)0x7fff001fed8a = 0xcb;
    *(uint8_t*)0x7fff001fed89 = 0x11;
    *(uint64_t*)0x7fff001fed88 = v5228;

    // 0x14182f6dc: cmp r9, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x14182f6e2: and eax, edx
    *(bytes<0>*)<sym> = t315;

    // 0x14182f6f4: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6ac1c8dbeb86ea8a;

    // 0x14182f7b2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5569;

    // 0x14182f7e0: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t316;
    *(uint8_t*)0x7fff001fedf6 = t317;
    *(uint8_t*)0x7fff001fedf5 = t318;
    *(uint8_t*)0x7fff001fedf4 = t319;
    *(uint8_t*)0x7fff001fedf3 = t320;
    *(uint8_t*)0x7fff001fedf2 = t321;
    *(uint8_t*)0x7fff001fedf1 = t322;
    *(uint64_t*)0x7fff001fedf0 = v5377;

    // 0x14182f813: cmp r11, rcx
    *(bytes<0>*)<sym> = t323;

    // 0x14182f81e: movzx ecx, dil
    *(bytes<0>*)<sym> = t324;
    *(bytes<0>*)<sym> = t325;

    // 0x14182f822: and edx, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x14182f827: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t327;
    *(uint8_t*)0x7fff001fed96 = t328;
    *(uint8_t*)0x7fff001fed95 = t329;
    *(uint8_t*)0x7fff001fed94 = t330;
    *(uint8_t*)0x7fff001fed93 = t331;
    *(uint8_t*)0x7fff001fed92 = t332;
    *(uint8_t*)0x7fff001fed91 = t333;
    *(uint64_t*)0x7fff001fed90 = v5704;

    // 0x14182f85d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
    *(uint64_t*)0x7fff001fee20 = v5775;

    // 0x14182f94f: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6056;

    // 0x14182f9a1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x52aec7ed37f0b5bb;

    // 0x14182fad9: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6219;

    // 0x14182fb06: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6570;

    // 0x14182fb18: or r10d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t341;

    // 0x14182fb36: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x50;
    *(uint8_t*)0x7fff001fee16 = 0x9c;
    *(uint8_t*)0x7fff001fee15 = 0xc7;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xc8;
    *(uint8_t*)0x7fff001fee12 = 0xfd;
    *(uint8_t*)0x7fff001fee11 = 0xe1;
    *(uint64_t*)0x7fff001fee10 = v6638;

    // 0x14182fb5a: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t342;
    *(uint8_t*)0x7fff001fedae = t343;
    *(uint8_t*)0x7fff001fedad = t344;
    *(uint8_t*)0x7fff001fedac = t345;
    *(uint8_t*)0x7fff001fedab = t346;
    *(uint8_t*)0x7fff001fedaa = t347;
    *(uint8_t*)0x7fff001feda9 = t348;
    *(uint64_t*)0x7fff001feda8 = v6697;

    // 0x14182fb6c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t349;
    *(uint8_t*)0x7fff001fede6 = t350;
    *(uint8_t*)0x7fff001fede5 = t351;
    *(uint8_t*)0x7fff001fede4 = t352;
    *(uint8_t*)0x7fff001fede3 = t353;
    *(uint8_t*)0x7fff001fede2 = t354;
    *(uint8_t*)0x7fff001fede1 = t355;
    *(uint64_t*)0x7fff001fede0 = v6718;

    // 0x14182fb88: mov r11d, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x14182fb90: and r11d, esi
    *(bytes<0>*)<sym> = t357;

    // 0x14182fb98: mov ecx, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x14182fb9a: and ecx, eax
    *(bytes<0>*)<sym> = t358;

    // 0x14182fb9c: add ecx, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x14182fb9e: add eax, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x14182fba0: and eax, esi
    *(bytes<0>*)<sym> = t361;

    // 0x14182fba2: neg ecx
    *(bytes<0>*)<sym> = t362;

    // 0x14182fba4: lea r15d, [rbx + rcx]
    *(bytes<0>*)<sym> = t363;

    // 0x14182fba8: add r15d, 0x3cf7e1
    *(bytes<0>*)<sym> = t364;

    // 0x14182fbaf: and r15d, esi
    *(bytes<0>*)<sym> = t365;

    // 0x14182fbb9: mov edi, edx
    *(bytes<0>*)<sym> = t366;

    // 0x14182fbbb: and edi, esi
    *(bytes<0>*)<sym> = t367;

    // 0x14182fbca: and r8d, 0x9de6e
    *(bytes<0>*)<sym> = t368;

    // 0x14182fbd3: cmp r15d, eax
    *(bytes<0>*)<sym> = t369;

    // 0x14182fbd9: cmp eax, r11d
    *(bytes<0>*)<sym> = t370;

    // 0x14182fbdc: adc edx, 0x44ef37
    *(bytes<0>*)<sym> = t371;

    // 0x14182fbe4: sub eax, r8d
    *(bytes<0>*)<sym> = t372;

    // 0x14182fbe7: sub eax, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x14182fbf2: and esi, r14d
    *(bytes<0>*)<sym> = t374;

    // 0x14182fbf5: and edx, r14d
    *(bytes<0>*)<sym> = t375;

    // 0x14182fc03: and ebx, 0x285fd
    *(bytes<0>*)<sym> = t376;

    // 0x14182fc0b: cmp esi, edx
    *(bytes<0>*)<sym> = t377;

    // 0x14182fc12: or r8d, ecx
    *(bytes<0>*)<sym> = t378;

    // 0x14182fc19: and esi, ecx
    *(bytes<0>*)<sym> = t379;

    // 0x14182fc1b: or esi, eax
    *(bytes<0>*)<sym> = t380;

    // 0x14182fc1d: add esi, ebx
    *(bytes<0>*)<sym> = t381;

    // 0x14182fc1f: cmp edx, edi
    *(bytes<0>*)<sym> = t382;

    // 0x14182fc21: adc r11d, 0
    *(bytes<0>*)<sym> = t383;

    // 0x14182fc25: sub r11d, esi
    *(bytes<0>*)<sym> = t384;

    // 0x14182fc35: add r11d, 0x142fe
    *(bytes<0>*)<sym> = t385;

    // 0x14182fc6f: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182fc8e: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0xd0;
    *(uint8_t*)0x7fff001fedd6 = 0x49;
    *(uint8_t*)0x7fff001fedd5 = 0xbd;
    *(uint8_t*)0x7fff001fedd4 = 0x51;
    *(uint8_t*)0x7fff001fedd3 = 0x4a;
    *(uint8_t*)0x7fff001fedd2 = 0xa2;
    *(uint8_t*)0x7fff001fedd1 = 0xf9;
    *(uint64_t*)0x7fff001fedd0 = v7198;

    // 0x14182fca4: mov qword ptr [r11 + rdi], r14
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x4b;
    *(uint8_t*)0x7fff001ff00d = 0xa3;
    *(uint8_t*)0x7fff001ff00c = 0x53;
    *(uint8_t*)0x7fff001ff00b = 0xf1;
    *(uint8_t*)0x7fff001ff00a = 0xcb;
    *(uint8_t*)0x7fff001ff009 = 0x11;
    *(uint64_t*)0x7fff001ff008 = v7215;

    // 0x14182fcab: cmp cl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182fcad: mov ecx, esi
    *(bytes<0>*)<sym> = t386;

    // 0x14182fcb2: lea edi, [rcx*8]
    *(bytes<0>*)<sym> = t387;

    // 0x14182fcbc: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14182fcdd: movzx ecx, dil
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x14182fd0a: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t390;
    *(uint8_t*)0x7fff001fee46 = t391;
    *(uint8_t*)0x7fff001fee45 = t392;
    *(uint8_t*)0x7fff001fee44 = t393;
    *(uint8_t*)0x7fff001fee43 = t394;
    *(uint8_t*)0x7fff001fee42 = t395;
    *(uint8_t*)0x7fff001fee41 = t396;
    *(uint64_t*)0x7fff001fee40 = v7350;

    // 0x14182fd0e: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t397;
    *(uint8_t*)0x7fff001fee4e = t398;
    *(uint8_t*)0x7fff001fee4d = t399;
    *(uint8_t*)0x7fff001fee4c = t400;
    *(uint8_t*)0x7fff001fee4b = t401;
    *(uint8_t*)0x7fff001fee4a = t402;
    *(uint8_t*)0x7fff001fee49 = t403;
    *(uint64_t*)0x7fff001fee48 = v7342;

    // 0x14182fd57: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
    *(uint64_t*)0x7fff001fee70 = v7442;

    // 0x14182fd84: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t411;
    *(uint8_t*)0x7fff001fee96 = t412;
    *(uint8_t*)0x7fff001fee95 = t413;
    *(uint8_t*)0x7fff001fee94 = t414;
    *(uint8_t*)0x7fff001fee93 = t415;
    *(uint8_t*)0x7fff001fee92 = t416;
    *(uint8_t*)0x7fff001fee91 = t417;
    *(uint64_t*)0x7fff001fee90 = v7494;

    // 0x14182fdf5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xe1;
    *(uint8_t*)0x7fff001fef36 = 0x4b;
    *(uint8_t*)0x7fff001fef35 = 0xa3;
    *(uint8_t*)0x7fff001fef34 = 0x53;
    *(uint8_t*)0x7fff001fef33 = 0xf1;
    *(uint8_t*)0x7fff001fef32 = 0xcb;
    *(uint8_t*)0x7fff001fef31 = 0x11;
    *(uint64_t*)0x7fff001fef30 = v7649;

    // 0x14182fe52: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t418;
    *(uint8_t*)0x7fff001fef46 = t419;
    *(uint8_t*)0x7fff001fef45 = t420;
    *(uint8_t*)0x7fff001fef44 = t421;
    *(uint8_t*)0x7fff001fef43 = t422;
    *(uint8_t*)0x7fff001fef42 = t423;
    *(uint8_t*)0x7fff001fef41 = t424;
    *(uint64_t*)0x7fff001fef40 = v7753;

    // 0x14182fe96: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v7835;

    // 0x14182fed6: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x5a;
    *(uint8_t*)0x7fff001fefde = 0xa3;
    *(uint8_t*)0x7fff001fefdd = 0x92;
    *(uint8_t*)0x7fff001fefdc = 0x29;
    *(uint8_t*)0x7fff001fefdb = 0xbf;
    *(uint8_t*)0x7fff001fefda = 0x21;
    *(uint8_t*)0x7fff001fefd9 = 0xfe;
    *(uint64_t*)0x7fff001fefd8 = v7899;

    // 0x14182ff0a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t432;
    *(uint8_t*)0x7fff001fefe6 = t433;
    *(uint8_t*)0x7fff001fefe5 = t434;
    *(uint8_t*)0x7fff001fefe4 = t435;
    *(uint8_t*)0x7fff001fefe3 = t436;
    *(uint8_t*)0x7fff001fefe2 = t437;
    *(uint8_t*)0x7fff001fefe1 = t438;
    *(uint64_t*)0x7fff001fefe0 = v7954;

    // 0x14043b370: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x14043b375;

    // 0x14043b37d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x14043b381;

    // 0xe14ba353f1cb2844: add byte ptr [rax], al
    *(uint8_t*)0xe14ba353f1cb11ac = 0xbc;
```
