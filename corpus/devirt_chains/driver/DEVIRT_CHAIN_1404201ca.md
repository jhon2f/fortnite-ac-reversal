# Devirtualized pseudocode — chain driver_1404201ca

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404201ca` |
| seed | `0xb668a3b47b35a49e` |
| insns_emulated | `3825` |
| expected_insns | `1129` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a5c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1095 |
| raw mem_writes | 6496 |
| stmts after lifting | 2481 |
| constant-only writes before fold | 1367 |
| constant-only writes after fold  | 1367 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 721 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a5e
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3023)
    t2 = zext<?>(v3026)
    t3 = zext<?>(v3035)
    t4 = zext<?>(v3048)
    t5 = zext<?>(v3057)
    t6 = (v3226 - v3219)
    t7 = (v3247 + v3239)
    t8 = (v3588 * v2048)
    t9 = (v3641 + v3272)
   t10 = zext<?>(v3675)
   t11 = zext<?>(v3684)
   t12 = concat(extract<63:8>(v3645), 0x1)
   t13 = concat(extract<63:8>(v3645), 0x0)
   t14 = (v4601 ^ v4597)
   t15 = (v4603 * v4597)
   t16 = (v4614 >> 0x3c)
   t17 = (v4623 >> 0x20)
   t18 = (v4625 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
   t19 = (v4641 ^ v4639)
   t20 = (v4645 * v4639)
   t21 = (v4656 >> 0x3c)
   t22 = (v4665 >> 0x20)
   t23 = (v4667 >> (zext<64>(extract<7:0>(v4658)) & 0x3f))
   t24 = (v4632 ^ v4610)
   t25 = (v4681 * v4597)
   t26 = (v4674 ^ v4652)
   t27 = (v4692 * v4639)
   t28 = (v4699 ^ v4688)
   t29 = (v4710 + v4703)
   t30 = (v4722 ^ v4720)
   t31 = (v4724 * v4720)
   t32 = (v4735 >> 0x3c)
   t33 = (v4744 >> 0x20)
   t34 = (v4746 >> (zext<64>(extract<7:0>(v4737)) & 0x3f))
   t35 = (v4753 ^ v4731)
   t36 = (v4760 * v4720)
   t37 = (v4767 ^ v4688)
   t38 = (v4778 ^ v4771)
   t39 = (v4789 ^ v4787)
   t40 = (v4791 * v4787)
   t41 = (v4802 >> 0x3c)
   t42 = (v4811 >> 0x20)
   t43 = (v4813 >> (zext<64>(extract<7:0>(v4804)) & 0x3f))
   t44 = (v4820 ^ v4798)
   t45 = (v4827 * v4787)
   t46 = (v4834 ^ v4688)
   t47 = (v4845 ^ v4838)
   t48 = (v4847 | v4780)
   t49 = zext<?>(v4925)
   t50 = concat(0x0, ((v4919 == 1) ? 0x1 : 0x0))
   t51 = (v4932 ^ v4930)
   t52 = (v4934 * v4930)
   t53 = (v4945 >> 0x3c)
   t54 = (v4954 >> 0x20)
   t55 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t56 = (v4963 ^ v4941)
   t57 = (v4981 * v4930)
   t58 = (v4988 ^ v4688)
   t59 = concat(0x0, ((v5014 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5081)
   t61 = (v4712 * v5082)
   t62 = (v5179 - v5162)
   t63 = (v5202 + v5162)
   t64 = (v5576 - v5568)
   t65 = (v5586 + v5578)
   t66 = (v5882 - v5600)
   t67 = (v6011 - v5600)
   t68 = (v6033 ^ v6029)
   t69 = (v6035 * v6029)
   t70 = (v6046 >> 0x3c)
   t71 = (v6055 >> 0x20)
   t72 = (v6057 >> (zext<64>(extract<7:0>(v6048)) & 0x3f))
   t73 = (v6071 + v6021)
   t74 = (v6064 ^ v6042)
   t75 = (v6081 * v6029)
   t76 = (v6094 ^ v6092)
   t77 = (v6096 * v6092)
   t78 = (v6107 >> 0x3c)
   t79 = (v6116 >> 0x20)
   t80 = (v6118 >> (zext<64>(extract<7:0>(v6109)) & 0x3f))
   t81 = (v6125 ^ v6103)
   t82 = (v6132 * v6092)
   t83 = (v6088 ^ v6139)
   t84 = (v6150 ^ v6143)
   t85 = (v6161 ^ v6159)
   t86 = (v6163 * v6159)
   t87 = (v6174 >> 0x3c)
   t88 = (v6183 >> 0x20)
   t89 = (v6185 >> (zext<64>(extract<7:0>(v6176)) & 0x3f))
   t90 = (v6192 ^ v6170)
   t91 = (v6199 * v6159)
   t92 = (v6206 ^ v6139)
   t93 = (v6219 ^ v6217)
   t94 = (v6221 * v6217)
   t95 = (v6232 >> 0x3c)
   t96 = (v6241 >> 0x20)
   t97 = (v6243 >> (zext<64>(extract<7:0>(v6234)) & 0x3f))
   t98 = (v6257 ^ v6210)
   t99 = (v6259 | v6152)
  t100 = (v6250 ^ v6228)
  t101 = (v6273 * v6217)
  t102 = (v6280 ^ v6139)
  t103 = (v6291 ^ v6284)
  t104 = (v6345 - v6337)
  t105 = (v6293 | v6266)
  t106 = concat(0x0, ((v6384 == 1) ? 0x1 : 0x0))
  t107 = (v6031 ^ v6388)
  t108 = (v6390 * v6388)
  t109 = (v6401 >> 0x3c)
  t110 = (v6410 >> 0x20)
  t111 = (v6412 >> (zext<64>(extract<7:0>(v6403)) & 0x3f))
  t112 = (v6419 ^ v6397)
  t113 = (v6426 * v6388)
  t114 = (v6433 ^ v6139)
  t115 = (v6437 - v5600)
  t116 = (v6476 + v6468)
  t117 = (v6337 + v3731)
  t118 = (v6502 + v6494)
  t119 = (v6650 ^ v6672)
  t120 = (v6788 & v6786)
  t121 = (v6790 + v6790)
  t122 = (v6786 + v6672)
  t123 = (v6805 - v6797)
  t124 = (v6825 & v6823)
  t125 = (v6813 & v6823)
  t126 = (v6841 >> 0x26)
  t127 = (v6672 >> 0x25)
  t128 = zext<?>(v6857)
  t129 = (v6815 & v6823)
  t130 = concat(0x0, (((~(v6881) & ~(v6885)) == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v6889)
  t132 = zext<?>(v6918)
  t133 = zext<?>(v6938)
  t134 = zext<?>(v6947)
  t135 = (v6948 << 0x26)
  t136 = (v6956 | v6865)
  t137 = (v6992 - v6963)
  t138 = (v7013 + v6963)
  t139 = (v7025 * v7027)
  t140 = (v7027 - v7017)
  t141 = (v7029 - v7017)
  t142 = (v7145 + v3272)
  t143 = (v7179 - v7172)
  t144 = (v7189 + v7181)
  t145 = (v7205 + v7199)
  t146 = (v7344 & v7354)
  t147 = (v7372 >> 0x23)
  t148 = zext<?>(v7390)
  t149 = zext<?>(v7406)
  t150 = zext<?>(v7430)
  t151 = (v7431 << 0x23)
  t152 = (v7453 * v7446)
  t153 = (v7455 - v7471)
  t154 = (v7491 - v7471)
  t155 = (v7783 * v7333)
  t156 = (v7789 - v7776)
  t157 = (v7791 + v7799)
  t158 = (v7785 - v7811)
  t159 = (v7815 - v7776)
  t160 = (v7823 + v7799)
  t161 = (v7839 * v3835)
  t162 = (v7801 - v7811)
  t163 = (v7841 - v7881)
  t164 = (v7883 - v7877)
  t165 = (v7903 - v7877)
  t166 = (v7811 + v7776)
  t167 = (v8030 + v8022)
  t168 = (v7877 + v7881)
  t169 = (v8252 * v8254)
  t170 = (v8260 + v8256)
  t171 = (v8256 - v8270)
  t172 = (v8282 + v8274)
  t173 = (v8332 * v8324)
  t174 = (v8460 * v8254)
  t175 = (v8474 + v8466)
  t176 = (v8496 + v8488)
  t177 = (v8518 + v8510)
  t178 = (v8462 + v2805)
  t179 = (v8532 + v8270)
  t180 = (v8580 + v8572)
  t181 = (v8582 + v6536)
  t182 = (v8764 * v8762)
  t183 = (v8770 >> 0x20)
  t184 = (v8779 >> 0x3c)
  t185 = (v8772 >> (zext<64>(extract<7:0>(v8781)) & 0x3f))
  t186 = (v8788 ^ v8766)
  t187 = (v8797 * v8762)
  t188 = (v8804 ^ v8758)
  t189 = (v8829 * v8808)
  t190 = -(v8831)
  t191 = (v8847 * v8808)
  t192 = (v8853 ^ v8758)
  t193 = (v8855 ^ v8849)
  t194 = (v8869 * v8808)
  t195 = (v8875 - v8871)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2792)
  t281 = extract<55:48>(v2792)
  t282 = extract<47:40>(v2792)
  t283 = extract<39:32>(v2792)
  t284 = extract<31:24>(v2792)
  t285 = extract<23:16>(v2792)
  t286 = extract<15:8>(v2792)
  t287 = extract<31:0>(v2792)
  t288 = (v3023 - 0x4289fbec)
  t289 = (v3026 + 0x5bd18c87)
  t290 = (0x4289fbec + v3035)
  t291 = (v3048 + 0xa42e7379)
  t292 = extract<31:24>(v3057)
  t293 = extract<23:16>(v3057)
  t294 = extract<15:8>(v3057)
  t295 = extract<63:56>(v3226)
  t296 = extract<55:48>(v3226)
  t297 = extract<47:40>(v3226)
  t298 = extract<39:32>(v3226)
  t299 = extract<31:24>(v3226)
  t300 = extract<23:16>(v3226)
  t301 = extract<15:8>(v3226)
  t302 = extract<63:56>(v3249)
  t303 = extract<55:48>(v3249)
  t304 = extract<47:40>(v3249)
  t305 = extract<39:32>(v3249)
  t306 = extract<31:24>(v3249)
  t307 = extract<23:16>(v3249)
  t308 = extract<15:8>(v3249)
  t309 = extract<63:56>(v3592)
  t310 = extract<55:48>(v3592)
  t311 = extract<47:40>(v3592)
  t312 = extract<39:32>(v3592)
  t313 = extract<31:24>(v3592)
  t314 = extract<23:16>(v3592)
  t315 = extract<15:8>(v3592)
  t316 = (extract<31:0>(v3673) - 0x137bdb5e)
  t317 = (v3675 + 0xa23ac3a)
  t318 = extract<63:56>(v3693)
  t319 = extract<55:48>(v3693)
  t320 = extract<47:40>(v3693)
  t321 = extract<39:32>(v3693)
  t322 = extract<31:24>(v3684)
  t323 = extract<23:16>(v3684)
  t324 = extract<15:8>(v3684)
  t325 = extract<63:56>(v3744)
  t326 = extract<55:48>(v3744)
  t327 = extract<47:40>(v3744)
  t328 = extract<39:32>(v3744)
  t329 = extract<31:24>(v3744)
  t330 = extract<23:16>(v3744)
  t331 = extract<15:8>(v3744)
  t332 = extract<63:56>(v3757)
  t333 = extract<55:48>(v3757)
  t334 = extract<47:40>(v3757)
  t335 = extract<39:32>(v3757)
  t336 = extract<31:24>(v3757)
  t337 = extract<23:16>(v3757)
  t338 = extract<15:8>(v3757)
  t339 = extract<63:56>(v3783)
  t340 = extract<55:48>(v3783)
  t341 = extract<47:40>(v3783)
  t342 = extract<39:32>(v3783)
  t343 = extract<31:24>(v3783)
  t344 = extract<23:16>(v3783)
  t345 = extract<15:8>(v3783)
  t346 = extract<63:56>(v3796)
  t347 = extract<55:48>(v3796)
  t348 = extract<47:40>(v3796)
  t349 = extract<39:32>(v3796)
  t350 = extract<31:24>(v3796)
  t351 = extract<23:16>(v3796)
  t352 = extract<15:8>(v3796)
  t353 = extract<63:56>(v3809)
  t354 = extract<55:48>(v3809)
  t355 = extract<47:40>(v3809)
  t356 = extract<39:32>(v3809)
  t357 = extract<31:24>(v3809)
  t358 = extract<23:16>(v3809)
  t359 = extract<15:8>(v3809)
  t360 = extract<63:56>(v3822)
  t361 = extract<55:48>(v3822)
  t362 = extract<47:40>(v3822)
  t363 = extract<39:32>(v3822)
  t364 = extract<31:24>(v3822)
  t365 = extract<23:16>(v3822)
  t366 = extract<15:8>(v3822)
  t367 = extract<63:56>(v3835)
  t368 = extract<55:48>(v3835)
  t369 = extract<47:40>(v3835)
  t370 = extract<39:32>(v3835)
  t371 = extract<31:24>(v3835)
  t372 = extract<23:16>(v3835)
  t373 = extract<15:8>(v3835)
  t374 = extract<63:56>(v3874)
  t375 = extract<55:48>(v3874)
  t376 = extract<47:40>(v3874)
  t377 = extract<39:32>(v3874)
  t378 = extract<31:24>(v3874)
  t379 = extract<23:16>(v3874)
  t380 = extract<15:8>(v3874)
  t381 = extract<7:0>(v3057)
  t382 = extract<63:56>(v3645)
  t383 = extract<55:48>(v3645)
  t384 = extract<47:40>(v3645)
  t385 = extract<39:32>(v3645)
  t386 = extract<31:24>(v3645)
  t387 = extract<23:16>(v3645)
  t388 = extract<15:8>(v3645)
  t389 = extract<31:0>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t390 = extract<31:24>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t391 = extract<23:16>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t392 = extract<15:8>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t393 = extract<7:0>((0xfffffffff5dc53c6 + (v4921 + v4923)))
  t394 = (v4992 - v4999)
  t395 = (extract<31:0>(v5037) & extract<31:0>(v4928))
  t396 = extract<63:56>(v5082)
  t397 = extract<55:48>(v5082)
  t398 = extract<47:40>(v5082)
  t399 = extract<39:32>(v5082)
  t400 = extract<31:24>(v5081)
  t401 = extract<23:16>(v5081)
  t402 = extract<15:8>(v5081)
  t403 = extract<63:56>(v6536)
  t404 = extract<55:48>(v6536)
  t405 = extract<47:40>(v6536)
  t406 = extract<39:32>(v6536)
  t407 = extract<31:24>(v6536)
  t408 = extract<23:16>(v6536)
  t409 = extract<15:8>(v6536)
  t410 = (extract<31:0>(v6850) & 0x1fe84c4)
  t411 = (v6865 - v6834)
  t412 = (extract<31:0>(v6887) | v6857)
  t413 = (v6834 - v6827)
  t414 = (extract<31:0>(v6843) + zext<?>(v6899))
  t415 = (v6918 - v6889)
  t416 = (v6938 + 0xff4262)
  t417 = extract<63:56>(v6963)
  t418 = extract<55:48>(v6963)
  t419 = extract<47:40>(v6963)
  t420 = extract<39:32>(v6963)
  t421 = extract<31:24>(v6963)
  t422 = extract<23:16>(v6963)
  t423 = extract<15:8>(v6963)
  t424 = extract<63:56>(v6994)
  t425 = extract<55:48>(v6994)
  t426 = extract<47:40>(v6994)
  t427 = extract<39:32>(v6994)
  t428 = extract<31:24>(v6994)
  t429 = extract<23:16>(v6994)
  t430 = extract<15:8>(v6994)
  t431 = extract<63:56>(v7086)
  t432 = extract<55:48>(v7086)
  t433 = extract<47:40>(v7086)
  t434 = extract<39:32>(v7086)
  t435 = extract<31:24>(v7086)
  t436 = extract<23:16>(v7086)
  t437 = extract<15:8>(v7086)
  t438 = extract<63:56>(v7149)
  t439 = extract<55:48>(v7149)
  t440 = extract<47:40>(v7149)
  t441 = extract<39:32>(v7149)
  t442 = extract<31:24>(v7149)
  t443 = extract<23:16>(v7149)
  t444 = extract<15:8>(v7149)
  t445 = extract<63:56>(v7213)
  t446 = extract<55:48>(v7213)
  t447 = extract<47:40>(v7213)
  t448 = extract<39:32>(v7213)
  t449 = extract<31:24>(v7213)
  t450 = extract<23:16>(v7213)
  t451 = extract<15:8>(v7213)
  t452 = extract<31:0>(v7374)
  t453 = (extract<31:0>(v7374) + zext<?>(v7400))
  t454 = (v7406 - (v7390 + zext<?>(v7424)))
  t455 = extract<63:56>(v7521)
  t456 = extract<55:48>(v7521)
  t457 = extract<47:40>(v7521)
  t458 = extract<39:32>(v7521)
  t459 = extract<31:24>(v7521)
  t460 = extract<23:16>(v7521)
  t461 = extract<15:8>(v7521)
  t462 = extract<63:56>(v7966)
  t463 = extract<55:48>(v7966)
  t464 = extract<47:40>(v7966)
  t465 = extract<39:32>(v7966)
  t466 = extract<31:24>(v7966)
  t467 = extract<23:16>(v7966)
  t468 = extract<15:8>(v7966)
  t469 = extract<63:56>(v7999)
  t470 = extract<55:48>(v7999)
  t471 = extract<47:40>(v7999)
  t472 = extract<39:32>(v7999)
  t473 = extract<31:24>(v7999)
  t474 = extract<23:16>(v7999)
  t475 = extract<15:8>(v7999)
  t476 = extract<63:56>(v8040)
  t477 = extract<55:48>(v8040)
  t478 = extract<47:40>(v8040)
  t479 = extract<39:32>(v8040)
  t480 = extract<31:24>(v8040)
  t481 = extract<23:16>(v8040)
  t482 = extract<15:8>(v8040)
  t483 = extract<63:56>(v8071)
  t484 = extract<55:48>(v8071)
  t485 = extract<47:40>(v8071)
  t486 = extract<39:32>(v8071)
  t487 = extract<31:24>(v8071)
  t488 = extract<23:16>(v8071)
  t489 = extract<15:8>(v8071)
  t490 = extract<63:56>(v8636)
  t491 = extract<55:48>(v8636)
  t492 = extract<47:40>(v8636)
  t493 = extract<39:32>(v8636)
  t494 = extract<31:24>(v8636)
  t495 = extract<23:16>(v8636)
  t496 = extract<15:8>(v8636)
  t497 = extract<63:56>(v8644)
  t498 = extract<55:48>(v8644)
  t499 = extract<47:40>(v8644)
  t500 = extract<39:32>(v8644)
  t501 = extract<31:24>(v8644)
  t502 = extract<23:16>(v8644)
  t503 = extract<15:8>(v8644)
  t504 = extract<63:56>(v8676)
  t505 = extract<55:48>(v8676)
  t506 = extract<47:40>(v8676)
  t507 = extract<39:32>(v8676)
  t508 = extract<31:24>(v8676)
  t509 = extract<23:16>(v8676)
  t510 = extract<15:8>(v8676)
  t511 = extract<63:56>(v8674)
  t512 = extract<55:48>(v8674)
  t513 = extract<47:40>(v8674)
  t514 = extract<39:32>(v8674)
  t515 = extract<31:24>(v8674)
  t516 = extract<23:16>(v8674)
  t517 = extract<15:8>(v8674)
  t518 = extract<7:0>(v8822)
  t519 = (0x2 * extract<7:0>(v8822))
  t520 = (0x3 * extract<7:0>(v8822))
  t521 = (0x4 * extract<7:0>(v8822))
  t522 = (0x5 * extract<7:0>(v8822))
  t523 = (0x6 * extract<7:0>(v8822))
  t524 = (0x7 * extract<7:0>(v8822))
  t525 = (0x8 * extract<7:0>(v8822))
  t526 = (0x9 * extract<7:0>(v8822))
  t527 = (0xa * extract<7:0>(v8822))
  t528 = (0xb * extract<7:0>(v8822))
  t529 = (0xc * extract<7:0>(v8822))
  t530 = (0xd * extract<7:0>(v8822))
  t531 = (0xe * extract<7:0>(v8822))
  t532 = (0xf * extract<7:0>(v8822))
  t533 = (0x10 * extract<7:0>(v8822))
  t534 = (0x11 * extract<7:0>(v8822))
  t535 = (0x12 * extract<7:0>(v8822))
  t536 = (0x13 * extract<7:0>(v8822))
  t537 = (0x14 * extract<7:0>(v8822))
  t538 = (0x15 * extract<7:0>(v8822))
  t539 = (0x16 * extract<7:0>(v8822))
  t540 = (0x17 * extract<7:0>(v8822))
  t541 = (0x18 * extract<7:0>(v8822))
  t542 = (0x19 * extract<7:0>(v8822))
  t543 = (0x1a * extract<7:0>(v8822))
  t544 = (0x1b * extract<7:0>(v8822))
  t545 = (0x1c * extract<7:0>(v8822))
  t546 = (0x1d * extract<7:0>(v8822))
  t547 = (0x1e * extract<7:0>(v8822))
  t548 = (0x1f * extract<7:0>(v8822))
  t549 = (0x20 * extract<7:0>(v8822))
  t550 = (0x21 * extract<7:0>(v8822))
  t551 = (0x22 * extract<7:0>(v8822))
  t552 = (0x23 * extract<7:0>(v8822))
  t553 = (0x24 * extract<7:0>(v8822))
  t554 = (0x25 * extract<7:0>(v8822))
  t555 = (0x26 * extract<7:0>(v8822))
  t556 = (0x27 * extract<7:0>(v8822))
  t557 = (0x28 * extract<7:0>(v8822))
  t558 = (0x29 * extract<7:0>(v8822))
  t559 = (0x2a * extract<7:0>(v8822))
  t560 = (0x2b * extract<7:0>(v8822))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b815cb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14189670c: mov rbp, rsp
    rbp = v2770;

    // 0x141896716: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x141896725: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x14189672d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141896765: mov r11, r12
    r11 = v2673;

    // 0x141896795: imul rax, rdi
    rax = v2899;

    // 0x1418967bc: mov rsi, rdx
    rsi = v2942;

    // 0x1418967c9: mov rcx, r14
    rcx = v2948;

    // 0x1418967e3: mov r13, rsi
    r13 = v2944;

    // 0x1418967ec: add r10, rdx
    r10 = v2998;

    // 0x1418967f7: mov ecx, r8d
    rcx = t1;

    // 0x1418967fa: sub ecx, eax
    rcx = t2;

    // 0x1418967fc: add ecx, 0x5bd18c87
    rcx = t3;

    // 0x141896802: imul ecx, edi
    rcx = t3;

    // 0x141896805: add eax, ecx
    rax = t4;

    // 0x141896807: add eax, 0xa42e7379
    rax = t5;

    // 0x141896839: imul r12, rdi
    r12 = v3101;

    // 0x14189686a: imul rdx, rdi
    rdx = v3149;

    // 0x14189686e: mov rcx, r14
    rcx = v2948;

    // 0x14189688e: add rsi, r8
    rsi = v3197;

    // 0x14189689e: mov rdx, qword ptr [r11 + 0x50]
    rdx = v2054;

    // 0x1418968a6: sub rdx, rcx
    rdx = t6;

    // 0x1418968b3: add rax, rdx
    rax = t7;

    // 0x1418968b6: mov r9, rax
    r9 = v3249;

    // 0x1418968fe: imul rdx, rdi
    rdx = v3319;

    // 0x141896902: mov rcx, r14
    rcx = v2948;

    // 0x141896918: mov r8, rbx
    r8 = v2805;

    // 0x14189692c: add rax, r11
    rax = v3380;

    // 0x14189695d: imul rdx, rdi
    rdx = v3439;

    // 0x141896961: mov rcx, r14
    rcx = v2948;

    // 0x14189697d: mov rdx, r13
    rdx = v2988;

    // 0x141896988: add r11, rbx
    r11 = v3487;

    // 0x1418969b5: imul r8, rdi
    r8 = v3548;

    // 0x1418969bc: mov rcx, r14
    rcx = v2948;

    // 0x1418969d9: mov rax, qword ptr [rbp - 0x88]
    rax = v2673;

    // 0x1418969e0: imul rcx, qword ptr [rax + 8]
    rcx = t8;

    // 0x1418969e9: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x1418969f7: mov rbx, r9
    rbx = v3257;

    // 0x1418969fe: imul rbx, rdi
    rbx = v3628;

    // 0x141896a02: add rbx, qword ptr [rbp - 0xb0]
    rbx = t9;

    // 0x141896a17: mov rcx, qword ptr [rbp - 8]
    rcx = v3226;

    // 0x141896a1b: sub ecx, r9d
    rcx = t10;

    // 0x141896a1e: add ecx, 0xa23ac3a
    rcx = t11;

    // 0x141896a24: imul ecx, edi
    rcx = t11;

    // 0x141896a43: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x141896a4d: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x141896a55: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x141896a63: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x141896a6e: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x141896a79: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x141896a87: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x141896a95: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x141896aa3: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x141896acd: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x141896ae5: mov eax, dword ptr [rbp - 0x10]
    rax = t5;

    // 0x141896b00: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2805;

    // 0x141896b0a: mov r10, rcx
    r10 = v3920;

    // 0x141896b10: sub r10, r13
    r10 = v3930;

    // 0x141896b23: add r8, r13
    r8 = v3956;

    // 0x141896b2a: add r8, rax
    r8 = v3964;

    // 0x141896b55: imul rax, rdi
    rax = v4003;

    // 0x141896b68: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3770;

    // 0x141896bc5: add rdx, rax
    rdx = v4193;

    // 0x141896bdf: setb bl
    rbx = t12;

    // 0x141896c0a: setb bl
    rbx = t13;

    // 0x141896c3a: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2988;

    // 0x141896c42: sub rax, r14
    rax = v4354;

    // 0x141896c52: add r14, qword ptr [rbp - 0x70]
    r14 = v3609;

    // 0x141896c56: mov rsi, r9
    rsi = v3729;

    // 0x141896c64: add r14, rdi
    r14 = v4386;

    // 0x141896c99: mov r12, qword ptr [rbp - 0x28]
    r12 = v2878;

    // 0x141896c9d: imul rax, r12
    rax = v4469;

    // 0x141896cc8: sub rcx, r9
    rcx = v4522;

    // 0x141896cdf: add rax, r9
    rax = v4548;

    // 0x141896cf3: add rcx, rdi
    rcx = v4566;

    // 0x141896d04: mov rax, qword ptr [rbp - 0x40]
    rax = v3783;

    // 0x141896d08: mov r13, rax
    r13 = v4599;

    // 0x141896d0b: xor r13, rdi
    r13 = t14;

    // 0x141896d0e: imul r13, rdi
    r13 = t15;

    // 0x141896d12: mov rcx, r13
    rcx = v4610;

    // 0x141896d15: shr rcx, 0x3c
    rcx = t16;

    // 0x141896d19: mov rsi, r13
    rsi = v4610;

    // 0x141896d1c: shr rsi, 0x20
    rsi = t17;

    // 0x141896d20: shr rsi, cl
    rsi = t18;

    // 0x141896d2d: mov rdx, rax
    rdx = v4599;

    // 0x141896d30: mov r14, rax
    r14 = v4599;

    // 0x141896d33: xor rdx, r9
    rdx = t19;

    // 0x141896d36: imul rdx, r9
    rdx = t20;

    // 0x141896d3a: mov rcx, rdx
    rcx = v4652;

    // 0x141896d3d: shr rcx, 0x3c
    rcx = t21;

    // 0x141896d41: mov rax, rdx
    rax = v4652;

    // 0x141896d44: shr rax, 0x20
    rax = t22;

    // 0x141896d48: shr rax, cl
    rax = t23;

    // 0x141896d4b: xor rsi, r13
    rsi = t24;

    // 0x141896d4e: imul rsi, rdi
    rsi = t25;

    // 0x141896d52: xor rax, rdx
    rax = t26;

    // 0x141896d55: imul rax, r9
    rax = t27;

    // 0x141896d59: xor rax, rsi
    rax = t28;

    // 0x141896d66: add rdi, rax
    rdi = t29;

    // 0x141896d73: mov rdx, r14
    rdx = v4643;

    // 0x141896d76: xor rdx, rax
    rdx = t30;

    // 0x141896d79: imul rdx, rax
    rdx = t31;

    // 0x141896d7d: mov rcx, rdx
    rcx = v4731;

    // 0x141896d80: shr rcx, 0x3c
    rcx = t32;

    // 0x141896d84: mov r9, rdx
    r9 = v4731;

    // 0x141896d87: shr r9, 0x20
    r9 = t33;

    // 0x141896d8b: shr r9, cl
    r9 = t34;

    // 0x141896d8e: xor r9, rdx
    r9 = t35;

    // 0x141896d91: imul r9, rax
    r9 = t36;

    // 0x141896d95: xor r9, rsi
    r9 = t37;

    // 0x141896da2: xor r13, r9
    r13 = t38;

    // 0x141896daf: mov rdx, r14
    rdx = v4643;

    // 0x141896db2: xor rdx, rax
    rdx = t39;

    // 0x141896db5: imul rdx, rax
    rdx = t40;

    // 0x141896db9: mov rcx, rdx
    rcx = v4798;

    // 0x141896dbc: shr rcx, 0x3c
    rcx = t41;

    // 0x141896dc0: mov r9, rdx
    r9 = v4798;

    // 0x141896dc3: shr r9, 0x20
    r9 = t42;

    // 0x141896dc7: shr r9, cl
    r9 = t43;

    // 0x141896dca: xor r9, rdx
    r9 = t44;

    // 0x141896dcd: imul r9, rax
    r9 = t45;

    // 0x141896dd1: xor r9, rsi
    r9 = t46;

    // 0x141896dde: xor rcx, r9
    rcx = t47;

    // 0x141896de1: or bl, byte ptr [rbp - 0x58]
    rbx = t13;

    // 0x141896de4: add bl, byte ptr [rbp - 0x60]
    rbx = t13;

    // 0x141896de7: shl bl, 6
    rbx = t13;

    // 0x141896e01: or rcx, r13
    rcx = t48;

    // 0x141896e04: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3655;

    // 0x141896e08: mov rdx, qword ptr [rbp - 8]
    rdx = v3693;

    // 0x141896e0c: lea edx, [rcx + rdx - 0xa23ac3a]
    rdx = t49;

    // 0x141896e13: sete al
    rax = t50;

    // 0x141896e20: mov rbx, r14
    rbx = v4643;

    // 0x141896e23: xor rbx, r9
    rbx = t51;

    // 0x141896e26: imul rbx, r9
    rbx = t52;

    // 0x141896e2a: mov rcx, rbx
    rcx = v4941;

    // 0x141896e2d: shr rcx, 0x3c
    rcx = t53;

    // 0x141896e31: mov r13, rbx
    r13 = v4941;

    // 0x141896e34: shr r13, 0x20
    r13 = t54;

    // 0x141896e38: shr r13, cl
    r13 = t55;

    // 0x141896e45: mov r10, qword ptr [rbp - 0x48]
    r10 = v3392;

    // 0x141896e4d: xor r13, rbx
    r13 = t56;

    // 0x141896e50: imul r13, r9
    r13 = t57;

    // 0x141896e54: xor r13, rsi
    r13 = t58;

    // 0x141896e89: sete dl
    rdx = t59;

    // 0x141896e8c: mov r9, rdx
    r9 = v5035;

    // 0x141896e99: mov rsi, rcx
    rsi = v5033;

    // 0x141896e9c: mov rbx, rcx
    rbx = v5033;

    // 0x141896e9f: xor rsi, rdx
    rsi = v5039;

    // 0x141896ea6: mov rcx, rsi
    rcx = v5052;

    // 0x141896ead: mov r8, rsi
    r8 = v5052;

    // 0x141896eb7: and r9d, eax
    r9 = t60;

    // 0x141896ecf: mov rsi, rbx
    rsi = v5043;

    // 0x141896ed2: xor rsi, rdx
    rsi = v5111;

    // 0x141896ed9: mov rcx, rsi
    rcx = v5122;

    // 0x141896ee0: mov rax, rsi
    rax = v5122;

    // 0x141896ef1: imul rdi, r9
    rdi = t61;

    // 0x141896ef5: mov r13, r12
    r13 = v4477;

    // 0x141896efb: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x141896f0c: sub rdx, rdi
    rdx = t62;

    // 0x141896f16: imul rdx, rcx
    rdx = v5181;

    // 0x141896f48: mov r9, rbx
    r9 = v5043;

    // 0x141896f4b: mov r10, rbx
    r10 = v5043;

    // 0x141896f4e: xor r9, r8
    r9 = v5252;

    // 0x141896f55: mov rcx, r9
    rcx = v5265;

    // 0x141896f5c: mov r14, r9
    r14 = v5265;

    // 0x141896f70: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4034;

    // 0x141896faf: mov r9, r10
    r9 = v5256;

    // 0x141896fb6: xor r9, r8
    r9 = v5366;

    // 0x141896fbd: mov rcx, r9
    rcx = v5388;

    // 0x141896fc4: mov r14, r9
    r14 = v5388;

    // 0x141897001: mov r14, r10
    r14 = v5256;

    // 0x141897004: xor r14, r9
    r14 = v5474;

    // 0x14189700b: mov rcx, r14
    rcx = v5485;

    // 0x141897012: mov r8, r14
    r8 = v5485;

    // 0x141897034: add rdx, rdi
    rdx = t63;

    // 0x141897037: mov rcx, r8
    rcx = v5550;

    // 0x14189703a: sub rcx, rdx
    rcx = t64;

    // 0x141897047: add r11, rcx
    r11 = t65;

    // 0x14189704e: add r11, rdx
    r11 = v5568;

    // 0x14189705b: mov rax, qword ptr [rbp - 0x78]
    rax = v3770;

    // 0x14189705f: mov rdi, rax
    rdi = v5610;

    // 0x141897062: xor rdi, rsi
    rdi = v5608;

    // 0x141897069: mov rcx, rdi
    rcx = v5621;

    // 0x141897070: mov rdx, rdi
    rdx = v5621;

    // 0x141897084: mov rbx, rax
    rbx = v5610;

    // 0x141897087: xor rbx, r9
    rbx = v5650;

    // 0x14189708e: mov rcx, rbx
    rcx = v5661;

    // 0x141897095: mov r14, rbx
    r14 = v5661;

    // 0x1418970c7: mov r9, rax
    r9 = v5610;

    // 0x1418970ca: xor r9, rdi
    r9 = v5728;

    // 0x1418970d1: mov rcx, r9
    rcx = v5739;

    // 0x1418970d8: mov r14, r9
    r14 = v5739;

    // 0x141897103: mov r9, rax
    r9 = v5610;

    // 0x141897106: mov r10, rax
    r10 = v5610;

    // 0x141897109: xor r9, rdi
    r9 = v5795;

    // 0x141897110: mov rcx, r9
    rcx = v5808;

    // 0x141897117: mov r14, r9
    r14 = v5808;

    // 0x14189713b: mov r15, qword ptr [rbp - 0x80]
    r15 = v2988;

    // 0x14189714f: sub r8, r11
    r8 = t66;

    // 0x141897171: mov rbx, r10
    rbx = v5799;

    // 0x141897174: xor rbx, r9
    rbx = v5925;

    // 0x14189717b: mov rcx, rbx
    rcx = v5936;

    // 0x141897182: mov rax, rbx
    rax = v5936;

    // 0x141897196: mov r10, qword ptr [rbp - 0x18]
    r10 = v4411;

    // 0x14189719a: mov r14, qword ptr [rbp - 0x10]
    r14 = v4578;

    // 0x1418971b3: mov rdx, rax
    rdx = v5993;

    // 0x1418971b6: sub rdx, r11
    rdx = t67;

    // 0x1418971b9: sub rdx, r8
    rdx = v6013;

    // 0x1418971c6: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2792;

    // 0x1418971cd: mov rbx, rdi
    rbx = v6031;

    // 0x1418971d0: xor rbx, r10
    rbx = t68;

    // 0x1418971d3: imul rbx, r10
    rbx = t69;

    // 0x1418971d7: mov rcx, rbx
    rcx = v6042;

    // 0x1418971da: shr rcx, 0x3c
    rcx = t70;

    // 0x1418971de: mov r14, rbx
    r14 = v6042;

    // 0x1418971e1: shr r14, 0x20
    r14 = t71;

    // 0x1418971e5: shr r14, cl
    r14 = t72;

    // 0x1418971f2: add r9, rdx
    r9 = t73;

    // 0x1418971f5: xor r14, rbx
    r14 = t74;

    // 0x1418971f8: imul r14, r10
    r14 = t75;

    // 0x141897206: mov r10, rdi
    r10 = v6031;

    // 0x141897209: xor r10, rdx
    r10 = t76;

    // 0x14189720c: imul r10, rdx
    r10 = t77;

    // 0x141897210: mov rcx, r10
    rcx = v6103;

    // 0x141897213: shr rcx, 0x3c
    rcx = t78;

    // 0x141897217: mov rbx, r10
    rbx = v6103;

    // 0x14189721a: shr rbx, 0x20
    rbx = t79;

    // 0x14189721e: shr rbx, cl
    rbx = t80;

    // 0x141897221: xor rbx, r10
    rbx = t81;

    // 0x141897224: imul rbx, rdx
    rbx = t82;

    // 0x141897228: xor r14, rbx
    r14 = t83;

    // 0x141897235: xor rdx, r14
    rdx = t84;

    // 0x141897242: mov r12, rdi
    r12 = v6031;

    // 0x141897245: xor r12, r10
    r12 = t85;

    // 0x141897248: imul r12, r10
    r12 = t86;

    // 0x14189724c: mov rcx, r12
    rcx = v6170;

    // 0x14189724f: shr rcx, 0x3c
    rcx = t87;

    // 0x141897253: mov r14, r12
    r14 = v6170;

    // 0x141897256: shr r14, 0x20
    r14 = t88;

    // 0x14189725a: shr r14, cl
    r14 = t89;

    // 0x14189725d: xor r14, r12
    r14 = t90;

    // 0x141897260: imul r14, r10
    r14 = t91;

    // 0x141897264: xor r14, rbx
    r14 = t92;

    // 0x141897271: mov r12, rdi
    r12 = v6031;

    // 0x141897274: xor r12, r10
    r12 = t93;

    // 0x141897277: imul r12, r10
    r12 = t94;

    // 0x14189727b: mov rcx, r12
    rcx = v6228;

    // 0x14189727e: shr rcx, 0x3c
    rcx = t95;

    // 0x141897282: mov r13, r12
    r13 = v6228;

    // 0x141897285: shr r13, 0x20
    r13 = t96;

    // 0x141897289: shr r13, cl
    r13 = t97;

    // 0x141897296: xor rcx, r14
    rcx = t98;

    // 0x141897299: or rcx, rdx
    rcx = t99;

    // 0x14189729c: xor r13, r12
    r13 = t100;

    // 0x14189729f: imul r13, r10
    r13 = t101;

    // 0x1418972a3: xor r13, rbx
    r13 = t102;

    // 0x1418972b0: xor r10, r13
    r10 = t103;

    // 0x1418972be: mov r15, qword ptr [rbp - 0x50]
    r15 = v2807;

    // 0x1418972c5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3729;

    // 0x1418972d3: add r14, r11
    r14 = v5600;

    // 0x1418972e0: sub r13, r14
    r13 = t104;

    // 0x1418972f0: or r10, rcx
    r10 = t105;

    // 0x1418972f3: sete dl
    rdx = t106;

    // 0x141897300: xor rdi, r10
    rdi = t107;

    // 0x141897303: imul rdi, r10
    rdi = t108;

    // 0x141897307: mov rcx, rdi
    rcx = v6397;

    // 0x14189730a: shr rcx, 0x3c
    rcx = t109;

    // 0x14189730e: mov r12, rdi
    r12 = v6397;

    // 0x141897311: shr r12, 0x20
    r12 = t110;

    // 0x141897315: shr r12, cl
    r12 = t111;

    // 0x141897318: xor r12, rdi
    r12 = t112;

    // 0x14189731b: imul r12, r10
    r12 = t113;

    // 0x14189731f: xor r12, rbx
    r12 = t114;

    // 0x141897322: sub r12, r11
    r12 = t115;

    // 0x141897325: sub r12, r8
    r12 = v6444;

    // 0x141897328: sub r12, r9
    r12 = v6452;

    // 0x14189732b: sub r12, r13
    r12 = v6460;

    // 0x141897338: add rax, r12
    rax = t116;

    // 0x14189733b: add r14, qword ptr [rbp - 0xc0]
    r14 = t117;

    // 0x141897342: add r14, r13
    r14 = v6486;

    // 0x14189734f: add r12, r14
    r12 = t118;

    // 0x141897358: mov r10, rdx
    r10 = v6512;

    // 0x14189735f: add r12, rax
    r12 = v6504;

    // 0x141897372: mov r11, qword ptr [rbp - 0xc8]
    r11 = v5018;

    // 0x141897379: mov rdi, r11
    rdi = v6572;

    // 0x141897388: mov r8, r11
    r8 = v6572;

    // 0x14189739c: mov rcx, r8
    rcx = v6602;

    // 0x14189739f: sub rcx, rdi
    rcx = v6615;

    // 0x1418973a2: mov r13, qword ptr [rbp - 0x38]
    r13 = v5189;

    // 0x1418973aa: add rcx, rdi
    rcx = v6576;

    // 0x1418973c7: sub rax, rcx
    rax = v6611;

    // 0x1418973ca: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5521;

    // 0x1418973d2: mov r9, qword ptr [rbp - 0x40]
    r9 = v3783;

    // 0x1418973d6: xor r8, r9
    r8 = t119;

    // 0x1418973d9: sub r8, rcx
    r8 = v6674;

    // 0x1418973dc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3592;

    // 0x1418973e0: sub rsi, rcx
    rsi = v6689;

    // 0x1418973e3: add rcx, rax
    rcx = v6668;

    // 0x1418973e6: sub r8, rax
    r8 = v6681;

    // 0x1418973e9: sub rsi, rax
    rsi = v6691;

    // 0x1418973ec: mov rax, qword ptr [rbp - 0x18]
    rax = v6300;

    // 0x1418973f0: or rax, qword ptr [rbp - 0x48]
    rax = v5892;

    // 0x1418973fc: add rcx, r8
    rcx = v6743;

    // 0x1418973ff: sub rsi, r8
    rsi = v6715;

    // 0x141897402: mov rax, r10
    rax = v6523;

    // 0x141897405: or rax, qword ptr [rbp - 0x30]
    rax = v6355;

    // 0x14189740d: mov r10, rax
    r10 = v6765;

    // 0x141897410: add rsi, rcx
    rsi = v6747;

    // 0x14189741d: mov rcx, r9
    rcx = v6672;

    // 0x141897420: and rcx, rax
    rcx = t120;

    // 0x141897423: add rcx, rcx
    rcx = t121;

    // 0x141897426: add rax, r9
    rax = t122;

    // 0x141897429: mov r8, rax
    r8 = v6805;

    // 0x14189742c: sub rax, rcx
    rax = t123;

    // 0x141897439: mov rcx, r9
    rcx = v6672;

    // 0x14189743c: and rcx, rdi
    rcx = t124;

    // 0x14189743f: and r8, rdi
    r8 = t125;

    // 0x141897442: mov r14, r9
    r14 = v6672;

    // 0x141897445: shr r14, 0x26
    r14 = t126;

    // 0x141897449: shr r9, 0x25
    r9 = t127;

    // 0x14189744d: and r9d, 0x1fe84c4
    r9 = t128;

    // 0x141897454: and rax, rdi
    rax = t129;

    // 0x14189745c: seta bl
    rbx = t130;

    // 0x14189745f: or ebx, r9d
    rbx = t131;

    // 0x141897465: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x14189746f: adc r14d, 0
    r14 = t132;

    // 0x141897477: sub r14d, ebx
    r14 = t133;

    // 0x14189747a: add r14d, 0xff4262
    r14 = t134;

    // 0x141897481: shl r14, 0x26
    r14 = t135;

    // 0x141897485: or r14, rax
    r14 = t136;

    // 0x14189748c: mov rax, rdx
    rax = v6666;

    // 0x14189748f: mov r15, r13
    r15 = v6625;

    // 0x141897492: or rax, r13
    rax = v6625;

    // 0x141897495: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3835;

    // 0x14189749c: sub rsi, r14
    rsi = t137;

    // 0x1418974a6: imul rax, rsi
    rax = v6994;

    // 0x1418974aa: add rax, r14
    rax = t138;

    // 0x1418974b7: mov r9, qword ptr [rbp - 0x68]
    r9 = v3744;

    // 0x1418974bb: imul r8, r9
    r8 = t139;

    // 0x1418974bf: sub r9, rax
    r9 = t140;

    // 0x1418974c2: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6725;

    // 0x1418974ca: sub r8, rax
    r8 = t141;

    // 0x1418974cd: sub r8, r9
    r8 = v7047;

    // 0x1418974d0: add r9, rax
    r9 = v7017;

    // 0x1418974de: add r9, r8
    r9 = v7063;

    // 0x1418974e1: mov rax, rcx
    rax = v6905;

    // 0x1418974e8: or rsi, r10
    rsi = v6776;

    // 0x1418974eb: mov r8, rsi
    r8 = v7107;

    // 0x1418974f2: or r8, r13
    r8 = v6625;

    // 0x1418974f5: or r8, rdx
    r8 = v7127;

    // 0x1418974f8: mov r14, rdx
    r14 = v6666;

    // 0x1418974fb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3249;

    // 0x141897502: imul rcx, r8
    rcx = v7143;

    // 0x141897506: add rcx, qword ptr [rbp - 0xb0]
    rcx = t142;

    // 0x14189751b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x141897522: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2792;

    // 0x141897529: sub rcx, r9
    rcx = t143;

    // 0x141897536: add r10, rcx
    r10 = t144;

    // 0x141897539: imul r10, r8
    r10 = v7191;

    // 0x14189754a: add r8, r10
    r8 = t145;

    // 0x141897554: mov r8, r11
    r8 = v6572;

    // 0x14189756b: and r12, rdi
    r12 = v6823;

    // 0x141897589: or rbx, rdi
    rbx = v7286;

    // 0x14189758c: mov rdi, r11
    rdi = v6572;

    // 0x14189758f: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3822;

    // 0x141897596: or rdi, rcx
    rdi = v7333;

    // 0x141897599: lea r8, [r11 + rcx]
    r8 = v7333;

    // 0x14189759d: mov r9, r8
    r9 = v7342;

    // 0x1418975ad: mov r10, r11
    r10 = v6572;

    // 0x1418975b3: and r9, rdi
    r9 = t146;

    // 0x1418975b6: mov r12, rcx
    r12 = v7333;

    // 0x1418975b9: shr r12, 0x23
    r12 = t147;

    // 0x1418975c4: or r13d, r12d
    r13 = t148;

    // 0x1418975ca: adc r11d, r12d
    r11 = t149;

    // 0x1418975d3: sbb r11d, r13d
    r11 = t150;

    // 0x1418975d6: shl r11, 0x23
    r11 = t151;

    // 0x1418975da: or r11, r8
    r11 = v7439;

    // 0x1418975e7: imul rdi, r11
    rdi = t152;

    // 0x1418975eb: sub r11, rbx
    r11 = v7446;

    // 0x1418975ee: imul r11, r15
    r11 = v7459;

    // 0x1418975f2: add r11, rbx
    r11 = v7467;

    // 0x1418975f5: sub rdi, r11
    rdi = t153;

    // 0x1418975fc: mov r8, qword ptr [rbp - 0x118]
    r8 = v3757;

    // 0x141897603: sub r8, r11
    r8 = t154;

    // 0x141897606: add r11, rdi
    r11 = v7471;

    // 0x141897609: sub r8, rdi
    r8 = v7493;

    // 0x141897610: add r8, r11
    r8 = v7501;

    // 0x141897628: mov r10, qword ptr [rbp - 0x78]
    r10 = v3770;

    // 0x141897630: mov r11, r15
    r11 = v6983;

    // 0x141897641: mov rdi, r11
    rdi = v7552;

    // 0x141897648: add rdi, r9
    rdi = v7546;

    // 0x14189764f: mov r8, qword ptr [rbp - 0x100]
    r8 = v4197;

    // 0x141897676: add r8, r11
    r8 = v7572;

    // 0x14189767d: add rdi, r8
    rdi = v7609;

    // 0x141897680: sub r11, r8
    r11 = v7572;

    // 0x14189768b: add r8, r11
    r8 = v7621;

    // 0x14189768e: add r13, r8
    r13 = v7587;

    // 0x141897691: add r8, qword ptr [rbp - 0x120]
    r8 = v3900;

    // 0x14189769d: sub r8, r13
    r8 = v7651;

    // 0x1418976b2: mov r8, r10
    r8 = v7544;

    // 0x1418976b9: add r8, r11
    r8 = v7621;

    // 0x1418976bc: add rdi, r13
    rdi = v7659;

    // 0x1418976bf: sub r8, r13
    r8 = v7691;

    // 0x1418976c2: add rdi, r9
    rdi = v7681;

    // 0x1418976c5: sub r8, r9
    r8 = v7707;

    // 0x1418976cd: add r8, rdi
    r8 = v7715;

    // 0x1418976d7: mov r10, qword ptr [rbp - 8]
    r10 = v5459;

    // 0x1418976fd: imul rbx, rcx
    rbx = t155;

    // 0x141897701: mov r11, rcx
    r11 = v7333;

    // 0x141897704: sub r11, rdi
    r11 = t156;

    // 0x141897711: add r11, r8
    r11 = t157;

    // 0x141897714: mov r12, r11
    r12 = v7801;

    // 0x141897717: imul r12, r15
    r12 = v7809;

    // 0x14189771b: sub rbx, r12
    rbx = t158;

    // 0x14189771e: sub rbx, rdi
    rbx = t159;

    // 0x141897721: add rbx, r8
    rbx = t160;

    // 0x14189772e: imul r13, qword ptr [rbp - 0xb8]
    r13 = t161;

    // 0x141897736: mov rcx, r14
    rcx = v7141;

    // 0x14189773d: sub r11, r12
    r11 = t162;

    // 0x141897740: sub r11, rbx
    r11 = v7851;

    // 0x141897743: mov rax, qword ptr [rbp - 0x68]
    rax = v7107;

    // 0x14189774b: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6994;

    // 0x141897752: mov r9, rsi
    r9 = v7873;

    // 0x141897755: imul r9, r15
    r9 = v7875;

    // 0x141897759: mov r14, qword ptr [rbp - 0x40]
    r14 = v6963;

    // 0x14189775d: sub r13, r14
    r13 = t163;

    // 0x141897760: sub r13, r9
    r13 = t164;

    // 0x141897767: mov r15, rsi
    r15 = v7873;

    // 0x14189776a: sub r15, r9
    r15 = t165;

    // 0x14189776d: sub r15, r13
    r15 = v7905;

    // 0x141897774: mov rdx, qword ptr [rbp - 0x150]
    rdx = v2835;

    // 0x14189777b: or rax, rdx
    rax = v7925;

    // 0x14189777e: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5237;

    // 0x141897785: or rax, rsi
    rax = v7934;

    // 0x141897795: imul r8, rax
    r8 = v7950;

    // 0x1418977a6: imul r10, qword ptr [rbp - 0x128]
    r10 = v3796;

    // 0x1418977ae: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x1418977c6: imul r8, rax
    r8 = v7983;

    // 0x1418977d7: imul rax, qword ptr [rbp - 0x130]
    rax = v3809;

    // 0x1418977e6: add r12, rdi
    r12 = t166;

    // 0x1418977e9: add r12, rbx
    r12 = v8014;

    // 0x1418977f6: add rax, r12
    rax = t167;

    // 0x1418977f9: add rax, r11
    rax = v8032;

    // 0x141897803: mov r12, rcx
    r12 = v7970;

    // 0x141897806: lea rax, [r9 + r14]
    rax = t168;

    // 0x14189780a: add rax, r13
    rax = v8061;

    // 0x14189780d: add r15, rax
    r15 = v8063;

    // 0x141897810: mov rax, qword ptr [rbp - 0x80]
    rax = v2988;

    // 0x141897814: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2807;

    // 0x14189781a: or rax, rdx
    rax = v7925;

    // 0x14189781d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3729;

    // 0x141897826: or rcx, rax
    rcx = v8090;

    // 0x141897829: or rcx, qword ptr [rbp - 0x10]
    rcx = v6512;

    // 0x14189782d: mov r13, qword ptr [rbp - 0x18]
    r13 = v6300;

    // 0x141897831: or rcx, r13
    rcx = v8120;

    // 0x141897834: or rcx, rsi
    rcx = v7934;

    // 0x141897845: imul rdi, rcx
    rdi = v8143;

    // 0x141897849: mov rax, rcx
    rax = v8136;

    // 0x141897856: mul rdx
    rax = v8151;

    // 0x141897859: add rdx, rdi
    rdx = v8145;

    // 0x14189787e: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3861;

    // 0x141897889: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3848;

    // 0x141897897: add rdx, rcx
    rdx = v8205;

    // 0x14189789a: add rdx, rdi
    rdx = v8199;

    // 0x1418978b7: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5082;

    // 0x1418978bb: imul rdx, rbx
    rdx = t169;

    // 0x1418978c9: add rax, rdx
    rax = t170;

    // 0x1418978cc: imul rax, qword ptr [rbp - 0x38]
    rax = v8262;

    // 0x1418978d1: sub rdx, rax
    rdx = t171;

    // 0x1418978de: add rdi, rdx
    rdi = t172;

    // 0x1418978e1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5521;

    // 0x1418978e9: mov r11, qword ptr [rbp - 0x60]
    r11 = v5256;

    // 0x14189790d: sub r9, r11
    r9 = v8312;

    // 0x141897910: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3874;

    // 0x141897917: lea rcx, [r9 + rsi]
    rcx = v8324;

    // 0x14189792a: imul r10, rsi
    r10 = t173;

    // 0x14189792e: add r10, r9
    r10 = v8334;

    // 0x141897931: add r8, r11
    r8 = v8298;

    // 0x141897934: sub r10, rcx
    r10 = v8338;

    // 0x141897937: add r8, rcx
    r8 = v8328;

    // 0x14189793a: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6776;

    // 0x141897945: add r8, r10
    r8 = v8372;

    // 0x141897950: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5550;

    // 0x141897954: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5993;

    // 0x141897972: mov r8, rsi
    r8 = v8417;

    // 0x141897986: add rsi, rcx
    rsi = v8429;

    // 0x14189799b: imul rcx, rbx
    rcx = t174;

    // 0x14189799f: sub rdx, rdi
    rdx = v8274;

    // 0x1418979ac: add rsi, rdx
    rsi = t175;

    // 0x1418979b4: sub rdx, rsi
    rdx = v8466;

    // 0x1418979c1: add r8, rdx
    r8 = t176;

    // 0x1418979c8: sub rdx, r8
    rdx = v8488;

    // 0x1418979d5: add r9, rdx
    r9 = t177;

    // 0x1418979dc: add rcx, qword ptr [rbp - 0x90]
    rcx = t178;

    // 0x1418979e3: add rcx, rax
    rcx = t179;

    // 0x1418979e6: add rcx, rdi
    rcx = v8540;

    // 0x1418979e9: add rcx, rsi
    rcx = v8548;

    // 0x1418979ec: add rcx, r8
    rcx = v8556;

    // 0x1418979ef: add rcx, r9
    rcx = v8564;

    // 0x1418979fc: add rax, rcx
    rax = t180;

    // 0x1418979ff: add rax, qword ptr [rbp - 0xe0]
    rax = t181;

    // 0x141897a0d: pop rbp
    rbp = v2057;

    // 0x140461c44: mov rsp, r12
    rsp = v8059;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6778;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7086;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7149;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7213;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7521;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7735;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7966;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7999;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8040;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8071;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8376;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8630;

    // 0x14014ff7b: mov rax, rcx
    rax = v8624;

    // 0x14014ff88: mov r10, rsi
    r10 = v8758;

    // 0x14014ff8b: imul r10, r8
    r10 = t182;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8766;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t183;

    // 0x14014ff96: mov rcx, r10
    rcx = v8766;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t184;

    // 0x14014ff9d: shr rbx, cl
    rbx = t185;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8680;

    // 0x14014ffa3: xor rbx, r10
    rbx = t186;

    // 0x14014ffa6: imul rbx, r8
    rbx = t187;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t188;

    // 0x14014ffb1: or rax, r9
    rax = v8654;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t189;

    // 0x14014ffc9: neg rcx
    rcx = t190;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t191;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t192;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t193;

    // 0x14014fff8: imul rdx, rbx
    rdx = t194;

    // 0x140150003: sub r9, rdx
    r9 = t195;

    // 0x140150006: mov rdx, rax
    rdx = v8822;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1404201e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b815dc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b815ed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14189670b: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14189671e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t280;
    *(uint8_t*)0x7fff001fed8e = t281;
    *(uint8_t*)0x7fff001fed8d = t282;
    *(uint8_t*)0x7fff001fed8c = t283;
    *(uint8_t*)0x7fff001fed8b = t284;
    *(uint8_t*)0x7fff001fed8a = t285;
    *(uint8_t*)0x7fff001fed89 = t286;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14189674e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x32b4de00f9e96cef;

    // 0x141896754: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2835;

    // 0x141896768: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141896771: cmp r15, rax
    *(bytes<0>*)<sym> = 0x32b4de00f9e96cf0;

    // 0x1418967a3: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe273a4f9e4ba7803;

    // 0x1418967b6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe273a4f9e4ba7804;

    // 0x1418967f7: mov ecx, r8d
    *(bytes<0>*)<sym> = t287;

    // 0x1418967fa: sub ecx, eax
    *(bytes<0>*)<sym> = t288;

    // 0x1418967fc: add ecx, 0x5bd18c87
    *(bytes<0>*)<sym> = t289;

    // 0x141896805: add eax, ecx
    *(bytes<0>*)<sym> = t290;

    // 0x141896807: add eax, 0xa42e7379
    *(bytes<0>*)<sym> = t291;

    // 0x14189680c: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t292;
    *(uint8_t*)0x7fff001fee22 = t293;
    *(uint8_t*)0x7fff001fee21 = t294;
    *(uint32_t*)0x7fff001fee20 = v3057;

    // 0x1418968a2: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t295;
    *(uint8_t*)0x7fff001fee2e = t296;
    *(uint8_t*)0x7fff001fee2d = t297;
    *(uint8_t*)0x7fff001fee2c = t298;
    *(uint8_t*)0x7fff001fee2b = t299;
    *(uint8_t*)0x7fff001fee2a = t300;
    *(uint8_t*)0x7fff001fee29 = t301;
    *(uint64_t*)0x7fff001fee28 = v3226;

    // 0x1418968b9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t302;
    *(uint8_t*)0x7fff001fed2e = t303;
    *(uint8_t*)0x7fff001fed2d = t304;
    *(uint8_t*)0x7fff001fed2c = t305;
    *(uint8_t*)0x7fff001fed2b = t306;
    *(uint8_t*)0x7fff001fed2a = t307;
    *(uint8_t*)0x7fff001fed29 = t308;
    *(uint64_t*)0x7fff001fed28 = v3249;

    // 0x1418968cd: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xb3;
    *(uint8_t*)0x7fff001fed86 = 0x5d;
    *(uint8_t*)0x7fff001fed85 = 0x37;
    *(uint8_t*)0x7fff001fed84 = 0x59;
    *(uint8_t*)0x7fff001fed83 = 0x6;
    *(uint8_t*)0x7fff001fed82 = 0xb8;
    *(uint8_t*)0x7fff001fed81 = 0x2b;
    *(uint64_t*)0x7fff001fed80 = v3272;

    // 0x14189691b: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14189692f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3392;

    // 0x141896980: mov qword ptr [rbp - 0x80], r13
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2988;

    // 0x1418969e5: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t309;
    *(uint8_t*)0x7fff001fee16 = t310;
    *(uint8_t*)0x7fff001fee15 = t311;
    *(uint8_t*)0x7fff001fee14 = t312;
    *(uint8_t*)0x7fff001fee13 = t313;
    *(uint8_t*)0x7fff001fee12 = t314;
    *(uint8_t*)0x7fff001fee11 = t315;
    *(uint64_t*)0x7fff001fee10 = v3592;

    // 0x1418969f3: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3609;

    // 0x1418969fa: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2878;

    // 0x141896a13: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3655;

    // 0x141896a1b: sub ecx, r9d
    *(bytes<0>*)<sym> = t316;

    // 0x141896a1e: add ecx, 0xa23ac3a
    *(bytes<0>*)<sym> = t317;

    // 0x141896a27: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t318;
    *(uint8_t*)0x7fff001fee2e = t319;
    *(uint8_t*)0x7fff001fee2d = t320;
    *(uint8_t*)0x7fff001fee2c = t321;
    *(uint8_t*)0x7fff001fee2b = t322;
    *(uint8_t*)0x7fff001fee2a = t323;
    *(uint8_t*)0x7fff001fee29 = t324;
    *(uint64_t*)0x7fff001fee28 = v3693;

    // 0x141896a3c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69b9dc04afbd8226;

    // 0x141896a46: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x38;
    *(uint8_t*)0x7fff001fed76 = 0x7a;
    *(uint8_t*)0x7fff001fed75 = 0xe8;
    *(uint8_t*)0x7fff001fed74 = 0xd2;
    *(uint8_t*)0x7fff001fed73 = 0x88;
    *(uint8_t*)0x7fff001fed72 = 0xdc;
    *(uint8_t*)0x7fff001fed71 = 0xa0;
    *(uint64_t*)0x7fff001fed70 = v3731;

    // 0x141896a51: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t325;
    *(uint8_t*)0x7fff001fedce = t326;
    *(uint8_t*)0x7fff001fedcd = t327;
    *(uint8_t*)0x7fff001fedcc = t328;
    *(uint8_t*)0x7fff001fedcb = t329;
    *(uint8_t*)0x7fff001fedca = t330;
    *(uint8_t*)0x7fff001fedc9 = t331;
    *(uint64_t*)0x7fff001fedc8 = v3744;

    // 0x141896a5c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t332;
    *(uint8_t*)0x7fff001fed1e = t333;
    *(uint8_t*)0x7fff001fed1d = t334;
    *(uint8_t*)0x7fff001fed1c = t335;
    *(uint8_t*)0x7fff001fed1b = t336;
    *(uint8_t*)0x7fff001fed1a = t337;
    *(uint8_t*)0x7fff001fed19 = t338;
    *(uint64_t*)0x7fff001fed18 = v3757;

    // 0x141896a6a: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3770;

    // 0x141896a75: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t339;
    *(uint8_t*)0x7fff001fedf6 = t340;
    *(uint8_t*)0x7fff001fedf5 = t341;
    *(uint8_t*)0x7fff001fedf4 = t342;
    *(uint8_t*)0x7fff001fedf3 = t343;
    *(uint8_t*)0x7fff001fedf2 = t344;
    *(uint8_t*)0x7fff001fedf1 = t345;
    *(uint64_t*)0x7fff001fedf0 = v3783;

    // 0x141896a80: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t346;
    *(uint8_t*)0x7fff001fed0e = t347;
    *(uint8_t*)0x7fff001fed0d = t348;
    *(uint8_t*)0x7fff001fed0c = t349;
    *(uint8_t*)0x7fff001fed0b = t350;
    *(uint8_t*)0x7fff001fed0a = t351;
    *(uint8_t*)0x7fff001fed09 = t352;
    *(uint64_t*)0x7fff001fed08 = v3796;

    // 0x141896a8e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t353;
    *(uint8_t*)0x7fff001fed06 = t354;
    *(uint8_t*)0x7fff001fed05 = t355;
    *(uint8_t*)0x7fff001fed04 = t356;
    *(uint8_t*)0x7fff001fed03 = t357;
    *(uint8_t*)0x7fff001fed02 = t358;
    *(uint8_t*)0x7fff001fed01 = t359;
    *(uint64_t*)0x7fff001fed00 = v3809;

    // 0x141896a9c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t360;
    *(uint8_t*)0x7fff001fed26 = t361;
    *(uint8_t*)0x7fff001fed25 = t362;
    *(uint8_t*)0x7fff001fed24 = t363;
    *(uint8_t*)0x7fff001fed23 = t364;
    *(uint8_t*)0x7fff001fed22 = t365;
    *(uint8_t*)0x7fff001fed21 = t366;
    *(uint64_t*)0x7fff001fed20 = v3822;

    // 0x141896aaa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t367;
    *(uint8_t*)0x7fff001fed7e = t368;
    *(uint8_t*)0x7fff001fed7d = t369;
    *(uint8_t*)0x7fff001fed7c = t370;
    *(uint8_t*)0x7fff001fed7b = t371;
    *(uint8_t*)0x7fff001fed7a = t372;
    *(uint8_t*)0x7fff001fed79 = t373;
    *(uint64_t*)0x7fff001fed78 = v3835;

    // 0x141896ab8: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3848;

    // 0x141896ac6: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3861;

    // 0x141896ad4: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t374;
    *(uint8_t*)0x7fff001fecee = t375;
    *(uint8_t*)0x7fff001feced = t376;
    *(uint8_t*)0x7fff001fecec = t377;
    *(uint8_t*)0x7fff001feceb = t378;
    *(uint8_t*)0x7fff001fecea = t379;
    *(uint8_t*)0x7fff001fece9 = t380;
    *(uint64_t*)0x7fff001fece8 = v3874;

    // 0x141896ae8: mov dword ptr [rcx + r10], eax
    *(uint8_t*)0x1403342a3 = t292;
    *(uint8_t*)0x1403342a2 = t293;
    *(uint8_t*)0x1403342a1 = t294;
    *(uint8_t*)0x1403342a0 = t381;
    *(uint32_t*)0x1403342a0 = v3057;

    // 0x141896af9: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0x63;
    *(uint8_t*)0x7fff001fed15 = 0x18;
    *(uint8_t*)0x7fff001fed14 = 0x3c;
    *(uint8_t*)0x7fff001fed13 = 0x6f;
    *(uint8_t*)0x7fff001fed12 = 0x50;
    *(uint8_t*)0x7fff001fed11 = 0x83;
    *(uint64_t*)0x7fff001fed10 = v3900;

    // 0x141896b5f: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4034;

    // 0x141896b87: cmp r10d, eax
    *(bytes<0>*)<sym> = 0xffffff1a;

    // 0x141896b8e: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141896b9f: mov qword ptr [rax + rsi], rbx
    *(uint8_t*)0x1403342af = t382;
    *(uint8_t*)0x1403342ae = t383;
    *(uint8_t*)0x1403342ad = t384;
    *(uint8_t*)0x1403342ac = t385;
    *(uint8_t*)0x1403342ab = t386;
    *(uint8_t*)0x1403342aa = t387;
    *(uint8_t*)0x1403342a9 = t388;
    *(uint64_t*)0x1403342a8 = v3645;

    // 0x141896bd0: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xc2;
    *(uint64_t*)0x7fff001fed30 = v4197;

    // 0x141896bdb: cmp sil, 6
    *(bytes<0>*)<sym> = 0xfa;

    // 0x141896bfc: test al, 7
    *(bytes<0>*)<sym> = 0x1;

    // 0x141896c06: cmp dil, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x141896c59: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3729;

    // 0x141896c67: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v4411;

    // 0x141896c85: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x48;
    *(uint8_t*)0x7fff001fede6 = 0xfe;
    *(uint8_t*)0x7fff001fede5 = 0x24;
    *(uint8_t*)0x7fff001fede4 = 0xed;
    *(uint8_t*)0x7fff001fede3 = 0xcb;
    *(uint8_t*)0x7fff001fede2 = 0xa3;
    *(uint8_t*)0x7fff001fede1 = 0x1f;
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x141896cf6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4578;

    // 0x141896df8: mov dword ptr [rbp - 0x94], r10d
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0xff;
    *(uint8_t*)0x7fff001fed9d = 0xf8;
    *(uint8_t*)0x7fff001fed9c = 0x60;
    *(uint32_t*)0x7fff001fed9c = 0x1ffff860;

    // 0x141896e0c: lea edx, [rcx + rdx - 0xa23ac3a]
    *(bytes<0>*)<sym> = t389;

    // 0x141896e49: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x1403342b3 = t390;
    *(uint8_t*)0x1403342b2 = t391;
    *(uint8_t*)0x1403342b1 = t392;
    *(uint8_t*)0x1403342b0 = t393;
    *(uint32_t*)0x1403342b0 = v4925;

    // 0x141896e63: cmp r13, rcx
    *(bytes<0>*)<sym> = t394;

    // 0x141896e74: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5018;

    // 0x141896eb7: and r9d, eax
    *(bytes<0>*)<sym> = t395;

    // 0x141896eba: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = t396;
    *(uint8_t*)0x7fff001fedc6 = t397;
    *(uint8_t*)0x7fff001fedc5 = t398;
    *(uint8_t*)0x7fff001fedc4 = t399;
    *(uint8_t*)0x7fff001fedc3 = t400;
    *(uint8_t*)0x7fff001fedc2 = t401;
    *(uint8_t*)0x7fff001fedc1 = t402;
    *(uint64_t*)0x7fff001fedc0 = v5082;

    // 0x141896f12: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5189;

    // 0x141896f2c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x32c21e65294cd6b7;

    // 0x141896f33: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5237;

    // 0x141896f74: mov byte ptr [rcx + rbx], r15b
    *(uint8_t*)0x7fff001fecd8 = 0x60;

    // 0x141896f94: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x314383fcbea4aacc;

    // 0x141896f9b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5351;

    // 0x141896fb2: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5256;

    // 0x141896fe8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x897fe077d3a01772;

    // 0x141896fef: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v5459;

    // 0x141897022: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5521;

    // 0x141897030: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x88;
    *(uint8_t*)0x7fff001fedde = 0xe6;
    *(uint8_t*)0x7fff001feddd = 0xfb;
    *(uint8_t*)0x7fff001feddc = 0xcf;
    *(uint8_t*)0x7fff001feddb = 0x93;
    *(uint8_t*)0x7fff001fedda = 0xbb;
    *(uint8_t*)0x7fff001fedd9 = 0x79;
    *(uint64_t*)0x7fff001fedd8 = v5550;

    // 0x141897156: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5892;

    // 0x14189719e: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5969;

    // 0x1418971ac: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x39;
    *(uint8_t*)0x7fff001fed46 = 0xa3;
    *(uint8_t*)0x7fff001fed45 = 0x2;
    *(uint8_t*)0x7fff001fed44 = 0x84;
    *(uint8_t*)0x7fff001fed43 = 0x8f;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0x9f;
    *(uint64_t*)0x7fff001fed40 = v5993;

    // 0x1418972b6: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6300;

    // 0x1418972e6: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6355;

    // 0x14189735b: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6512;

    // 0x141897362: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t403;
    *(uint8_t*)0x7fff001fed56 = t404;
    *(uint8_t*)0x7fff001fed55 = t405;
    *(uint8_t*)0x7fff001fed54 = t406;
    *(uint8_t*)0x7fff001fed53 = t407;
    *(uint8_t*)0x7fff001fed52 = t408;
    *(uint8_t*)0x7fff001fed51 = t409;
    *(uint64_t*)0x7fff001fed50 = v6536;

    // 0x1418973f4: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6725;

    // 0x14189744d: and r9d, 0x1fe84c4
    *(bytes<0>*)<sym> = t410;

    // 0x141897459: cmp rax, r8
    *(bytes<0>*)<sym> = t411;

    // 0x14189745f: or ebx, r9d
    *(bytes<0>*)<sym> = t412;

    // 0x141897462: cmp r8, rcx
    *(bytes<0>*)<sym> = t413;

    // 0x14189746c: mov qword ptr [rcx], r12
    *(uint8_t*)0x7fff001fee47 = t403;
    *(uint8_t*)0x7fff001fee46 = t404;
    *(uint8_t*)0x7fff001fee45 = t405;
    *(uint8_t*)0x7fff001fee44 = t406;
    *(uint8_t*)0x7fff001fee43 = t407;
    *(uint8_t*)0x7fff001fee42 = t408;
    *(uint8_t*)0x7fff001fee41 = t409;
    *(uint64_t*)0x7fff001fee40 = v6536;

    // 0x14189746f: adc r14d, 0
    *(bytes<0>*)<sym> = t414;

    // 0x141897473: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6778;

    // 0x141897477: sub r14d, ebx
    *(bytes<0>*)<sym> = t415;

    // 0x14189747a: add r14d, 0xff4262
    *(bytes<0>*)<sym> = t416;

    // 0x141897488: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = t417;
    *(uint8_t*)0x7fff001fedf6 = t418;
    *(uint8_t*)0x7fff001fedf5 = t419;
    *(uint8_t*)0x7fff001fedf4 = t420;
    *(uint8_t*)0x7fff001fedf3 = t421;
    *(uint8_t*)0x7fff001fedf2 = t422;
    *(uint8_t*)0x7fff001fedf1 = t423;
    *(uint64_t*)0x7fff001fedf0 = v6963;

    // 0x14189749f: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t424;
    *(uint8_t*)0x7fff001fed66 = t425;
    *(uint8_t*)0x7fff001fed65 = t426;
    *(uint8_t*)0x7fff001fed64 = t427;
    *(uint8_t*)0x7fff001fed63 = t428;
    *(uint8_t*)0x7fff001fed62 = t429;
    *(uint8_t*)0x7fff001fed61 = t430;
    *(uint64_t*)0x7fff001fed60 = v6994;

    // 0x1418974d3: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6776;

    // 0x1418974e4: mov qword ptr [rcx + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t431;
    *(uint8_t*)0x7fff001fee76 = t432;
    *(uint8_t*)0x7fff001fee75 = t433;
    *(uint8_t*)0x7fff001fee74 = t434;
    *(uint8_t*)0x7fff001fee73 = t435;
    *(uint8_t*)0x7fff001fee72 = t436;
    *(uint8_t*)0x7fff001fee71 = t437;
    *(uint64_t*)0x7fff001fee70 = v7086;

    // 0x1418974ee: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7107;

    // 0x14189750d: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t438;
    *(uint8_t*)0x7fff001fee96 = t439;
    *(uint8_t*)0x7fff001fee95 = t440;
    *(uint8_t*)0x7fff001fee94 = t441;
    *(uint8_t*)0x7fff001fee93 = t442;
    *(uint8_t*)0x7fff001fee92 = t443;
    *(uint8_t*)0x7fff001fee91 = t444;
    *(uint64_t*)0x7fff001fee90 = v7149;

    // 0x14189754d: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t445;
    *(uint8_t*)0x7fff001feece = t446;
    *(uint8_t*)0x7fff001feecd = t447;
    *(uint8_t*)0x7fff001feecc = t448;
    *(uint8_t*)0x7fff001feecb = t449;
    *(uint8_t*)0x7fff001feeca = t450;
    *(uint8_t*)0x7fff001feec9 = t451;
    *(uint64_t*)0x7fff001feec8 = v7213;

    // 0x141897570: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14189757c: cmp r12, rdi
    *(bytes<0>*)<sym> = v7254;

    // 0x1418975c4: or r13d, r12d
    *(bytes<0>*)<sym> = t452;

    // 0x1418975c7: cmp r9, r10
    *(bytes<0>*)<sym> = v7365;

    // 0x1418975ca: adc r11d, r12d
    *(bytes<0>*)<sym> = t453;

    // 0x1418975d0: cmp r9, r8
    *(bytes<0>*)<sym> = v7365;

    // 0x1418975d3: sbb r11d, r13d
    *(bytes<0>*)<sym> = t454;

    // 0x141897613: mov qword ptr [rax + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t455;
    *(uint8_t*)0x7fff001fef2e = t456;
    *(uint8_t*)0x7fff001fef2d = t457;
    *(uint8_t*)0x7fff001fef2c = t458;
    *(uint8_t*)0x7fff001fef2b = t459;
    *(uint8_t*)0x7fff001fef2a = t460;
    *(uint8_t*)0x7fff001fef29 = t461;
    *(uint64_t*)0x7fff001fef28 = v7521;

    // 0x1418976d0: mov qword ptr [rax + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7735;

    // 0x1418976e2: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7756;

    // 0x1418977b5: mov qword ptr [rcx + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t462;
    *(uint8_t*)0x7fff001fef46 = t463;
    *(uint8_t*)0x7fff001fef45 = t464;
    *(uint8_t*)0x7fff001fef44 = t465;
    *(uint8_t*)0x7fff001fef43 = t466;
    *(uint8_t*)0x7fff001fef42 = t467;
    *(uint8_t*)0x7fff001fef41 = t468;
    *(uint64_t*)0x7fff001fef40 = v7966;

    // 0x1418977df: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t469;
    *(uint8_t*)0x7fff001fef66 = t470;
    *(uint8_t*)0x7fff001fef65 = t471;
    *(uint8_t*)0x7fff001fef64 = t472;
    *(uint8_t*)0x7fff001fef63 = t473;
    *(uint8_t*)0x7fff001fef62 = t474;
    *(uint8_t*)0x7fff001fef61 = t475;
    *(uint64_t*)0x7fff001fef60 = v7999;

    // 0x1418977fc: mov qword ptr [rcx + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t476;
    *(uint8_t*)0x7fff001fef96 = t477;
    *(uint8_t*)0x7fff001fef95 = t478;
    *(uint8_t*)0x7fff001fef94 = t479;
    *(uint8_t*)0x7fff001fef93 = t480;
    *(uint8_t*)0x7fff001fef92 = t481;
    *(uint8_t*)0x7fff001fef91 = t482;
    *(uint64_t*)0x7fff001fef90 = v8040;

    // 0x141897876: mov qword ptr [r12 + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t483;
    *(uint8_t*)0x7fff001fef9e = t484;
    *(uint8_t*)0x7fff001fef9d = t485;
    *(uint8_t*)0x7fff001fef9c = t486;
    *(uint8_t*)0x7fff001fef9b = t487;
    *(uint8_t*)0x7fff001fef9a = t488;
    *(uint8_t*)0x7fff001fef99 = t489;
    *(uint64_t*)0x7fff001fef98 = v8071;

    // 0x14189789d: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8209;

    // 0x1418978a5: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v8222;

    // 0x141897948: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8376;

    // 0x141897989: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8441;

    // 0x140461c47: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x1c;
    *(uint64_t*)0x7fff001fee38 = 0x140461c4c;

    // 0x140461c54: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x1c;
    *(uint64_t*)0x7fff001feff8 = 0x140461c58;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t490;
    *(uint8_t*)0x7fff001feff6 = t491;
    *(uint8_t*)0x7fff001feff5 = t492;
    *(uint8_t*)0x7fff001feff4 = t493;
    *(uint8_t*)0x7fff001feff3 = t494;
    *(uint8_t*)0x7fff001feff2 = t495;
    *(uint8_t*)0x7fff001feff1 = t496;
    *(uint64_t*)0x7fff001feff0 = v8636;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t497;
    *(uint8_t*)0x7fff001fefee = t498;
    *(uint8_t*)0x7fff001fefed = t499;
    *(uint8_t*)0x7fff001fefec = t500;
    *(uint8_t*)0x7fff001fefeb = t501;
    *(uint8_t*)0x7fff001fefea = t502;
    *(uint8_t*)0x7fff001fefe9 = t503;
    *(uint64_t*)0x7fff001fefe8 = v8644;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t504;
    *(uint8_t*)0x7fff001fefe6 = t505;
    *(uint8_t*)0x7fff001fefe5 = t506;
    *(uint8_t*)0x7fff001fefe4 = t507;
    *(uint8_t*)0x7fff001fefe3 = t508;
    *(uint8_t*)0x7fff001fefe2 = t509;
    *(uint8_t*)0x7fff001fefe1 = t510;
    *(uint64_t*)0x7fff001fefe0 = v8676;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t511;
    *(uint8_t*)0x7fff001fefde = t512;
    *(uint8_t*)0x7fff001fefdd = t513;
    *(uint8_t*)0x7fff001fefdc = t514;
    *(uint8_t*)0x7fff001fefdb = t515;
    *(uint8_t*)0x7fff001fefda = t516;
    *(uint8_t*)0x7fff001fefd9 = t517;
    *(uint64_t*)0x7fff001fefd8 = v8674;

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
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;
```
