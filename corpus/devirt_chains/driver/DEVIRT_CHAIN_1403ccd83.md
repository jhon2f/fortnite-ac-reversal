# Devirtualized pseudocode — chain driver_1403ccd83

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ccd83` |
| seed | `0x8b62a4e5ff48ac8f` |
| insns_emulated | `3606` |
| expected_insns | `1059` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25932` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1027 |
| raw mem_writes | 6137 |
| stmts after lifting | 2352 |
| constant-only writes before fold | 1225 |
| constant-only writes after fold  | 1225 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 670 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25934
```

## CSE common sub-expressions

```
    t1 = (v2982 & v2980)
    t2 = (v3044 >> 0x19)
    t3 = (v3057 & v2980)
    t4 = (v3102 >> 0x32)
    t5 = (v4136 ^ v4134)
    t6 = (v4140 * v4134)
    t7 = (v4151 >> 0x3c)
    t8 = (v4160 >> 0x20)
    t9 = (v4162 >> (zext<64>(extract<7:0>(v4153)) & 0x3f))
   t10 = (v4178 ^ v4176)
   t11 = (v4180 * v4176)
   t12 = (v4191 >> 0x3c)
   t13 = (v4200 >> 0x20)
   t14 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t15 = (v4169 ^ v4147)
   t16 = (v4216 * v4134)
   t17 = (v4209 ^ v4187)
   t18 = (v4227 * v4176)
   t19 = (v4234 ^ v4223)
   t20 = (v4245 ^ v4238)
   t21 = (v4267 ^ v4254)
   t22 = (v4269 * v4254)
   t23 = (v4280 >> 0x3c)
   t24 = (v4289 >> 0x20)
   t25 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t26 = (v4298 ^ v4276)
   t27 = (v4305 * v4254)
   t28 = (v4312 ^ v4223)
   t29 = (v4336 ^ v4329)
   t30 = (v4338 | v4247)
   t31 = concat(0x0, ((v4374 == 1) ? 0x1 : 0x0))
   t32 = (v4380 ^ v4378)
   t33 = (v4382 * v4378)
   t34 = (v4393 >> 0x3c)
   t35 = (v4402 >> 0x20)
   t36 = (v4404 >> (zext<64>(extract<7:0>(v4395)) & 0x3f))
   t37 = (v4411 ^ v4389)
   t38 = (v4418 * v4378)
   t39 = (v4425 ^ v4316)
   t40 = concat(0x0, ((v4444 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4450)
   t42 = (v4473 & v4471)
   t43 = (v4475 + v4475)
   t44 = (v4471 + v4490)
   t45 = (v4492 - v4482)
   t46 = (v4506 * v4504)
   t47 = (v4494 & v4523)
   t48 = (v4532 >> 0x29)
   t49 = (v4471 >> 0x28)
   t50 = zext<?>(v4548)
   t51 = zext<?>(v4564)
   t52 = (v4496 & v4523)
   t53 = zext<?>(v4588)
   t54 = zext<?>(v4597)
   t55 = (v4598 << 0x29)
   t56 = (v4606 | v4573)
   t57 = (v4705 * v4458)
   t58 = (v4724 * v2050)
   t59 = (v4746 * v4707)
   t60 = (v4748 - v4613)
   t61 = (v4771 + v4752)
   t62 = (v4794 * v2049)
   t63 = (v5129 & v5114)
   t64 = (v5156 >> 0x18)
   t65 = (v5158 & v5114)
   t66 = (v5127 >> 0x30)
   t67 = (v5589 ^ v5587)
   t68 = (v5591 * v5587)
   t69 = (v5602 >> 0x3c)
   t70 = (v5611 >> 0x20)
   t71 = (v5613 >> (zext<64>(extract<7:0>(v5604)) & 0x3f))
   t72 = (v5620 ^ v5598)
   t73 = (v5634 * v5587)
   t74 = (v5641 ^ v4223)
   t75 = (v5865 * v5867)
   t76 = (v5884 * v5869)
   t77 = (v5886 - v5627)
   t78 = (v5928 + v5652)
   t79 = (v5930 * v5867)
   t80 = (v5983 - v5938)
   t81 = (v5995 + v5938)
   t82 = (v6193 - v6185)
   t83 = (v6203 + v6195)
   t84 = (v6236 - v6217)
   t85 = (v6263 - v6217)
   t86 = (v6265 - v6259)
   t87 = (v6285 ^ v6281)
   t88 = (v6287 * v6281)
   t89 = (v6298 >> 0x3c)
   t90 = (v6307 >> 0x20)
   t91 = (v6309 >> (zext<64>(extract<7:0>(v6300)) & 0x3f))
   t92 = (v6325 ^ v6323)
   t93 = (v6327 * v6323)
   t94 = (v6338 >> 0x3c)
   t95 = (v6347 >> 0x20)
   t96 = (v6349 >> (zext<64>(extract<7:0>(v6340)) & 0x3f))
   t97 = (v6316 ^ v6294)
   t98 = (v6363 * v6281)
   t99 = (v6356 ^ v6334)
  t100 = (v6374 * v6323)
  t101 = (v6381 ^ v6370)
  t102 = (v6392 ^ v6385)
  t103 = (v6403 ^ v6401)
  t104 = (v6405 * v6401)
  t105 = (v6416 >> 0x3c)
  t106 = (v6425 >> 0x20)
  t107 = (v6427 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
  t108 = (v6434 ^ v6412)
  t109 = (v6441 * v6401)
  t110 = (v6448 ^ v6370)
  t111 = (v6459 ^ v6452)
  t112 = (v6470 ^ v6468)
  t113 = (v6472 * v6468)
  t114 = (v6483 >> 0x3c)
  t115 = (v6492 >> 0x20)
  t116 = (v6494 >> (zext<64>(extract<7:0>(v6485)) & 0x3f))
  t117 = (v6461 | v6394)
  t118 = (v6501 ^ v6479)
  t119 = (v6515 * v6468)
  t120 = (v6522 ^ v6370)
  t121 = (v6533 ^ v6526)
  t122 = (v6535 | v6508)
  t123 = concat(0x0, ((v6554 == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6558)
  t125 = zext<?>(v6566)
  t126 = (v6217 + v5396)
  t127 = (v6574 + v6259)
  t128 = (v6590 + v6582)
  t129 = (v6273 * v6567)
  t130 = (v6592 + v6600)
  t131 = (v6654 * v6716)
  t132 = (v6741 - v6718)
  t133 = (v6751 + v6743)
  t134 = (v6743 - v6761)
  t135 = (v6793 - v6811)
  t136 = (v6815 + v6706)
  t137 = (v6718 + v6833)
  t138 = (v6841 + v6761)
  t139 = (v6849 + v6811)
  t140 = (v6823 * v6567)
  t141 = (v6857 + v6865)
  t142 = (v6877 * v6879)
  t143 = (v6881 + v4613)
  t144 = (v6893 + v4731)
  t145 = (v6885 + v6918)
  t146 = (v6930 - v6918)
  t147 = (v6895 - v6918)
  t148 = (v6922 + v6948)
  t149 = (v6940 - v6948)
  t150 = (v6962 * v6567)
  t151 = (v6970 + v6954)
  t152 = (v6903 | v6716)
  t153 = (v6733 + v6995)
  t154 = (v7016 * v7034)
  t155 = (v7040 & v7044)
  t156 = (v7006 & v7044)
  t157 = (v7042 >> 0x28)
  t158 = zext<?>(v7076)
  t159 = zext<?>(v7092)
  t160 = zext<?>(v7116)
  t161 = (v7117 << 0x28)
  t162 = (v6733 - v7036)
  t163 = (v7034 - v7036)
  t164 = (v7036 + v6833)
  t165 = (v7139 + v7132)
  t166 = (v7147 - v7171)
  t167 = (v7155 + v7171)
  t168 = (v7175 * v6567)
  t169 = (v7183 + v7191)
  t170 = zext<?>(v7216)
  t171 = zext<?>(v7219)
  t172 = zext<?>(v7227)
  t173 = zext<?>(v7235)
  t174 = (v7247 * v7236)
  t175 = (v7251 + v7245)
  t176 = (v7270 - v7132)
  t177 = (v7272 * v7280)
  t178 = (v7287 + v7132)
  t179 = concat(extract<63:8>(v7428), 0x0)
  t180 = (v7565 * v7567)
  t181 = (v7575 * v7573)
  t182 = (v7579 + v7567)
  t183 = concat(0x0, ((v7603 == 0) ? 0x1 : 0x0))
  t184 = (v7608 & v7567)
  t185 = (v7606 | v7610)
  t186 = (v7624 * v7617)
  t187 = (v7630 * v7577)
  t188 = (v7636 - v7567)
  t189 = (v7638 + v7626)
  t190 = (v7583 + v7656)
  t191 = (v7632 - v7656)
  t192 = (v7676 * v7573)
  t193 = (v7678 + v7668)
  t194 = (v7660 + v7692)
  t195 = (v7682 - v7692)
  t196 = (v7704 * v6567)
  t197 = (v7712 + v7696)
  t198 = (v7735 - v7737)
  t199 = (v7749 | v7690)
  t200 = (v7751 | v6567)
  t201 = (v7758 * v7739)
  t202 = (v7765 + v7737)
  t203 = (v7790 * v7788)
  t204 = (v7792 + v7737)
  t205 = (v7804 + v4801)
  t206 = (v7796 + v7816)
  t207 = (v7828 - v7816)
  t208 = (v7806 - v7816)
  t209 = (v7820 + v7846)
  t210 = (v7838 - v7846)
  t211 = (v7858 * v6567)
  t212 = (v7866 + v7850)
  t213 = (v7902 - v7904)
  t214 = (v7904 + v7916)
  t215 = (v7930 - v7920)
  t216 = (v7942 + v7932)
  t217 = (v7906 - v7928)
  t218 = (v7940 + v5396)
  t219 = (v7988 + v7980)
  t220 = (v7972 * v6567)
  t221 = (v7990 + v7998)
  t222 = (v8012 * v7214)
  t223 = (v8035 + v8020)
  t224 = (v7747 * v8049)
  t225 = (v8020 - v8045)
  t226 = (v8055 + v8049)
  t227 = (v8063 * v6567)
  t228 = (v8051 + v2792)
  t229 = (v8075 + v8045)
  t230 = (v8083 + v8071)
  t231 = (v8091 + v7404)
  t232 = (v8107 + v8099)
  t233 = (v8283 * v8281)
  t234 = (v8289 >> 0x20)
  t235 = (v8298 >> 0x3c)
  t236 = (v8291 >> (zext<64>(extract<7:0>(v8300)) & 0x3f))
  t237 = (v8307 ^ v8285)
  t238 = (v8316 * v8281)
  t239 = (v8323 ^ v8277)
  t240 = (v8279 << 0x30)
  t241 = (v8334 | v8173)
  t242 = (v8348 * v8327)
  t243 = -(v8350)
  t244 = (v8366 * v8327)
  t245 = (v8372 ^ v8277)
  t246 = (v8374 ^ v8368)
  t247 = (v8388 * v8327)
  t248 = (v8394 - v8390)
  t249 = extract<63:56>(v2048)
  t250 = extract<55:48>(v2048)
  t251 = extract<47:40>(v2048)
  t252 = extract<39:32>(v2048)
  t253 = extract<31:24>(v2048)
  t254 = extract<23:16>(v2048)
  t255 = extract<15:8>(v2048)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2054)
  t264 = extract<55:48>(v2054)
  t265 = extract<47:40>(v2054)
  t266 = extract<39:32>(v2054)
  t267 = extract<31:24>(v2054)
  t268 = extract<23:16>(v2054)
  t269 = extract<15:8>(v2054)
  t270 = extract<63:56>(v2058)
  t271 = extract<55:48>(v2058)
  t272 = extract<47:40>(v2058)
  t273 = extract<39:32>(v2058)
  t274 = extract<31:24>(v2058)
  t275 = extract<23:16>(v2058)
  t276 = extract<15:8>(v2058)
  t277 = extract<63:56>(v2056)
  t278 = extract<55:48>(v2056)
  t279 = extract<47:40>(v2056)
  t280 = extract<39:32>(v2056)
  t281 = extract<31:24>(v2056)
  t282 = extract<23:16>(v2056)
  t283 = extract<15:8>(v2056)
  t284 = extract<63:56>(v2051)
  t285 = extract<55:48>(v2051)
  t286 = extract<47:40>(v2051)
  t287 = extract<39:32>(v2051)
  t288 = extract<31:24>(v2051)
  t289 = extract<23:16>(v2051)
  t290 = extract<15:8>(v2051)
  t291 = extract<63:56>(v2053)
  t292 = extract<55:48>(v2053)
  t293 = extract<47:40>(v2053)
  t294 = extract<39:32>(v2053)
  t295 = extract<31:24>(v2053)
  t296 = extract<23:16>(v2053)
  t297 = extract<15:8>(v2053)
  t298 = extract<63:56>(v2055)
  t299 = extract<55:48>(v2055)
  t300 = extract<47:40>(v2055)
  t301 = extract<39:32>(v2055)
  t302 = extract<31:24>(v2055)
  t303 = extract<23:16>(v2055)
  t304 = extract<15:8>(v2055)
  t305 = extract<63:56>(v2057)
  t306 = extract<55:48>(v2057)
  t307 = extract<47:40>(v2057)
  t308 = extract<39:32>(v2057)
  t309 = extract<31:24>(v2057)
  t310 = extract<23:16>(v2057)
  t311 = extract<15:8>(v2057)
  t312 = extract<63:56>(v2403)
  t313 = extract<55:48>(v2403)
  t314 = extract<47:40>(v2403)
  t315 = extract<39:32>(v2403)
  t316 = extract<31:24>(v2403)
  t317 = extract<23:16>(v2403)
  t318 = extract<15:8>(v2403)
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2049)
  t327 = extract<55:48>(v2049)
  t328 = extract<47:40>(v2049)
  t329 = extract<39:32>(v2049)
  t330 = extract<31:24>(v2049)
  t331 = extract<23:16>(v2049)
  t332 = extract<15:8>(v2049)
  t333 = extract<63:56>(v2794)
  t334 = extract<55:48>(v2794)
  t335 = extract<47:40>(v2794)
  t336 = extract<39:32>(v2794)
  t337 = extract<31:24>(v2794)
  t338 = extract<23:16>(v2794)
  t339 = extract<15:8>(v2794)
  t340 = extract<63:56>(v4138)
  t341 = extract<55:48>(v4138)
  t342 = extract<47:40>(v4138)
  t343 = extract<39:32>(v4138)
  t344 = extract<31:24>(v4138)
  t345 = extract<23:16>(v4138)
  t346 = extract<15:8>(v4138)
  t347 = extract<63:56>(v4223)
  t348 = extract<55:48>(v4223)
  t349 = extract<47:40>(v4223)
  t350 = extract<39:32>(v4223)
  t351 = extract<31:24>(v4223)
  t352 = extract<23:16>(v4223)
  t353 = extract<15:8>(v4223)
  t354 = (v4429 - v4436)
  t355 = (extract<31:0>(v4448) & extract<31:0>(v4376))
  t356 = extract<63:56>(v4451)
  t357 = extract<55:48>(v4451)
  t358 = extract<47:40>(v4451)
  t359 = extract<39:32>(v4451)
  t360 = extract<31:24>(v4450)
  t361 = extract<23:16>(v4450)
  t362 = extract<15:8>(v4450)
  t363 = extract<63:56>(v4508)
  t364 = extract<55:48>(v4508)
  t365 = extract<47:40>(v4508)
  t366 = extract<39:32>(v4508)
  t367 = extract<31:24>(v4508)
  t368 = extract<23:16>(v4508)
  t369 = extract<15:8>(v4508)
  t370 = (extract<31:0>(v4541) & 0x71caa9)
  t371 = (v4525 - v4490)
  t372 = (extract<31:0>(v4534) + zext<?>(v4558))
  t373 = (v4525 - v4573)
  t374 = (v4564 - (v4548 + zext<?>(v4582)))
  t375 = (v4588 + 0x38e554)
  t376 = extract<63:56>(v4613)
  t377 = extract<55:48>(v4613)
  t378 = extract<47:40>(v4613)
  t379 = extract<39:32>(v4613)
  t380 = extract<31:24>(v4613)
  t381 = extract<23:16>(v4613)
  t382 = extract<15:8>(v4613)
  t383 = extract<63:56>(v4707)
  t384 = extract<55:48>(v4707)
  t385 = extract<47:40>(v4707)
  t386 = extract<39:32>(v4707)
  t387 = extract<31:24>(v4707)
  t388 = extract<23:16>(v4707)
  t389 = extract<15:8>(v4707)
  t390 = extract<63:56>(v4731)
  t391 = extract<55:48>(v4731)
  t392 = extract<47:40>(v4731)
  t393 = extract<39:32>(v4731)
  t394 = extract<31:24>(v4731)
  t395 = extract<23:16>(v4731)
  t396 = extract<15:8>(v4731)
  t397 = extract<63:56>(v4752)
  t398 = extract<55:48>(v4752)
  t399 = extract<47:40>(v4752)
  t400 = extract<39:32>(v4752)
  t401 = extract<31:24>(v4752)
  t402 = extract<23:16>(v4752)
  t403 = extract<15:8>(v4752)
  t404 = extract<63:56>(v4773)
  t405 = extract<55:48>(v4773)
  t406 = extract<47:40>(v4773)
  t407 = extract<39:32>(v4773)
  t408 = extract<31:24>(v4773)
  t409 = extract<23:16>(v4773)
  t410 = extract<15:8>(v4773)
  t411 = extract<63:56>(v4801)
  t412 = extract<55:48>(v4801)
  t413 = extract<47:40>(v4801)
  t414 = extract<39:32>(v4801)
  t415 = extract<31:24>(v4801)
  t416 = extract<23:16>(v4801)
  t417 = extract<15:8>(v4801)
  t418 = extract<63:56>(v5409)
  t419 = extract<55:48>(v5409)
  t420 = extract<47:40>(v5409)
  t421 = extract<39:32>(v5409)
  t422 = extract<31:24>(v5409)
  t423 = extract<23:16>(v5409)
  t424 = extract<15:8>(v5409)
  t425 = extract<63:56>(v5422)
  t426 = extract<55:48>(v5422)
  t427 = extract<47:40>(v5422)
  t428 = extract<39:32>(v5422)
  t429 = extract<31:24>(v5422)
  t430 = extract<23:16>(v5422)
  t431 = extract<15:8>(v5422)
  t432 = extract<63:56>(v5435)
  t433 = extract<55:48>(v5435)
  t434 = extract<47:40>(v5435)
  t435 = extract<39:32>(v5435)
  t436 = extract<31:24>(v5435)
  t437 = extract<23:16>(v5435)
  t438 = extract<15:8>(v5435)
  t439 = extract<63:56>(v5645)
  t440 = extract<55:48>(v5645)
  t441 = extract<47:40>(v5645)
  t442 = extract<39:32>(v5645)
  t443 = extract<31:24>(v5645)
  t444 = extract<23:16>(v5645)
  t445 = extract<15:8>(v5645)
  t446 = extract<63:56>(v5869)
  t447 = extract<55:48>(v5869)
  t448 = extract<47:40>(v5869)
  t449 = extract<39:32>(v5869)
  t450 = extract<31:24>(v5869)
  t451 = extract<23:16>(v5869)
  t452 = extract<15:8>(v5869)
  t453 = extract<63:56>(v5890)
  t454 = extract<55:48>(v5890)
  t455 = extract<47:40>(v5890)
  t456 = extract<39:32>(v5890)
  t457 = extract<31:24>(v5890)
  t458 = extract<23:16>(v5890)
  t459 = extract<15:8>(v5890)
  t460 = extract<63:56>(v5909)
  t461 = extract<55:48>(v5909)
  t462 = extract<47:40>(v5909)
  t463 = extract<39:32>(v5909)
  t464 = extract<31:24>(v5909)
  t465 = extract<23:16>(v5909)
  t466 = extract<15:8>(v5909)
  t467 = extract<31:0>(v6556)
  t468 = (v6558 & 0x1)
  t469 = extract<63:56>(v6604)
  t470 = extract<55:48>(v6604)
  t471 = extract<47:40>(v6604)
  t472 = extract<39:32>(v6604)
  t473 = extract<31:24>(v6604)
  t474 = extract<23:16>(v6604)
  t475 = extract<15:8>(v6604)
  t476 = extract<63:56>(v6974)
  t477 = extract<55:48>(v6974)
  t478 = extract<47:40>(v6974)
  t479 = extract<39:32>(v6974)
  t480 = extract<31:24>(v6974)
  t481 = extract<23:16>(v6974)
  t482 = extract<15:8>(v6974)
  t483 = extract<63:56>(v7016)
  t484 = extract<55:48>(v7016)
  t485 = extract<47:40>(v7016)
  t486 = extract<39:32>(v7016)
  t487 = extract<31:24>(v7016)
  t488 = extract<23:16>(v7016)
  t489 = extract<15:8>(v7016)
  t490 = extract<31:0>(v7067)
  t491 = (v7053 - v7046)
  t492 = (extract<31:0>(v7067) + zext<?>(v7086))
  t493 = (v7092 - (v7076 + zext<?>(v7110)))
  t494 = extract<31:0>(v7214)
  t495 = (v7216 & 0xac)
  t496 = (v7219 & 0x1)
  t497 = (v7227 | v6566)
  t498 = extract<63:56>(v7404)
  t499 = extract<55:48>(v7404)
  t500 = extract<47:40>(v7404)
  t501 = extract<39:32>(v7404)
  t502 = extract<31:24>(v7404)
  t503 = extract<23:16>(v7404)
  t504 = extract<15:8>(v7404)
  t505 = extract<63:56>(v6869)
  t506 = extract<55:48>(v6869)
  t507 = extract<47:40>(v6869)
  t508 = extract<39:32>(v6869)
  t509 = extract<31:24>(v6869)
  t510 = extract<23:16>(v6869)
  t511 = extract<15:8>(v6869)
  t512 = extract<63:56>(v7428)
  t513 = extract<55:48>(v7428)
  t514 = extract<47:40>(v7428)
  t515 = extract<39:32>(v7428)
  t516 = extract<31:24>(v7428)
  t517 = extract<23:16>(v7428)
  t518 = extract<15:8>(v7428)
  t519 = extract<63:56>(v7195)
  t520 = extract<55:48>(v7195)
  t521 = extract<47:40>(v7195)
  t522 = extract<39:32>(v7195)
  t523 = extract<31:24>(v7195)
  t524 = extract<23:16>(v7195)
  t525 = extract<15:8>(v7195)
  t526 = extract<63:56>(v7255)
  t527 = extract<55:48>(v7255)
  t528 = extract<47:40>(v7255)
  t529 = extract<39:32>(v7255)
  t530 = extract<31:24>(v7255)
  t531 = extract<23:16>(v7255)
  t532 = extract<15:8>(v7255)
  t533 = extract<63:56>(v7291)
  t534 = extract<55:48>(v7291)
  t535 = extract<47:40>(v7291)
  t536 = extract<39:32>(v7291)
  t537 = extract<31:24>(v7291)
  t538 = extract<23:16>(v7291)
  t539 = extract<15:8>(v7291)
  t540 = extract<31:0>(v5435)
  t541 = extract<63:56>(v7716)
  t542 = extract<55:48>(v7716)
  t543 = extract<47:40>(v7716)
  t544 = extract<39:32>(v7716)
  t545 = extract<31:24>(v7716)
  t546 = extract<23:16>(v7716)
  t547 = extract<15:8>(v7716)
  t548 = extract<63:56>(v7769)
  t549 = extract<55:48>(v7769)
  t550 = extract<47:40>(v7769)
  t551 = extract<39:32>(v7769)
  t552 = extract<31:24>(v7769)
  t553 = extract<23:16>(v7769)
  t554 = extract<15:8>(v7769)
  t555 = extract<63:56>(v7870)
  t556 = extract<55:48>(v7870)
  t557 = extract<47:40>(v7870)
  t558 = extract<39:32>(v7870)
  t559 = extract<31:24>(v7870)
  t560 = extract<23:16>(v7870)
  t561 = extract<15:8>(v7870)
  t562 = extract<63:56>(v8002)
  t563 = extract<55:48>(v8002)
  t564 = extract<47:40>(v8002)
  t565 = extract<39:32>(v8002)
  t566 = extract<31:24>(v8002)
  t567 = extract<23:16>(v8002)
  t568 = extract<15:8>(v8002)
  t569 = extract<63:56>(v8155)
  t570 = extract<55:48>(v8155)
  t571 = extract<47:40>(v8155)
  t572 = extract<39:32>(v8155)
  t573 = extract<31:24>(v8155)
  t574 = extract<23:16>(v8155)
  t575 = extract<15:8>(v8155)
  t576 = extract<63:56>(v8163)
  t577 = extract<55:48>(v8163)
  t578 = extract<47:40>(v8163)
  t579 = extract<39:32>(v8163)
  t580 = extract<31:24>(v8163)
  t581 = extract<23:16>(v8163)
  t582 = extract<15:8>(v8163)
  t583 = extract<63:56>(v8195)
  t584 = extract<55:48>(v8195)
  t585 = extract<47:40>(v8195)
  t586 = extract<39:32>(v8195)
  t587 = extract<31:24>(v8195)
  t588 = extract<23:16>(v8195)
  t589 = extract<15:8>(v8195)
  t590 = extract<63:56>(v8193)
  t591 = extract<55:48>(v8193)
  t592 = extract<47:40>(v8193)
  t593 = extract<39:32>(v8193)
  t594 = extract<31:24>(v8193)
  t595 = extract<23:16>(v8193)
  t596 = extract<15:8>(v8193)
  t597 = extract<7:0>(v8341)
  t598 = (0x2 * extract<7:0>(v8341))
  t599 = (0x3 * extract<7:0>(v8341))
  t600 = (0x4 * extract<7:0>(v8341))
  t601 = (0x5 * extract<7:0>(v8341))
  t602 = (0x6 * extract<7:0>(v8341))
  t603 = (0x7 * extract<7:0>(v8341))
  t604 = (0x8 * extract<7:0>(v8341))
  t605 = (0x9 * extract<7:0>(v8341))
  t606 = (0xa * extract<7:0>(v8341))
  t607 = (0xb * extract<7:0>(v8341))
  t608 = (0xc * extract<7:0>(v8341))
  t609 = (0xd * extract<7:0>(v8341))
  t610 = (0xe * extract<7:0>(v8341))
  t611 = (0xf * extract<7:0>(v8341))
  t612 = (0x10 * extract<7:0>(v8341))
  t613 = (0x11 * extract<7:0>(v8341))
  t614 = (0x12 * extract<7:0>(v8341))
  t615 = (0x13 * extract<7:0>(v8341))
  t616 = (0x14 * extract<7:0>(v8341))
  t617 = (0x15 * extract<7:0>(v8341))
  t618 = (0x16 * extract<7:0>(v8341))
  t619 = (0x17 * extract<7:0>(v8341))
  t620 = (0x18 * extract<7:0>(v8341))
  t621 = (0x19 * extract<7:0>(v8341))
  t622 = (0x1a * extract<7:0>(v8341))
  t623 = (0x1b * extract<7:0>(v8341))
  t624 = (0x1c * extract<7:0>(v8341))
  t625 = (0x1d * extract<7:0>(v8341))
  t626 = (0x1e * extract<7:0>(v8341))
  t627 = (0x1f * extract<7:0>(v8341))
  t628 = (0x20 * extract<7:0>(v8341))
  t629 = (0x21 * extract<7:0>(v8341))
  t630 = (0x22 * extract<7:0>(v8341))
  t631 = (0x23 * extract<7:0>(v8341))
  t632 = (0x24 * extract<7:0>(v8341))
  t633 = (0x25 * extract<7:0>(v8341))
  t634 = (0x26 * extract<7:0>(v8341))
  t635 = (0x27 * extract<7:0>(v8341))
  t636 = (0x28 * extract<7:0>(v8341))
  t637 = (0x29 * extract<7:0>(v8341))
  t638 = (0x2a * extract<7:0>(v8341))
  t639 = (0x2b * extract<7:0>(v8341))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c16cb9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14243ab0e: mov rbp, rsp
    rbp = v2770;

    // 0x14243ab18: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14243ab20: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x14243ab28: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14243abd1: mov r10, r11
    r10 = v2794;

    // 0x14243abd4: and r10, rdx
    r10 = t1;

    // 0x14243abd7: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x14243abdf: mov rsi, rdi
    rsi = v2991;

    // 0x14243abe5: mov rax, rdi
    rax = v2991;

    // 0x14243abe8: mov rbx, rdi
    rbx = v2991;

    // 0x14243abf6: mov r14, r12
    r14 = v2673;

    // 0x14243abfd: mov r12, r11
    r12 = v2794;

    // 0x14243ac07: shr r12, 0x19
    r12 = t2;

    // 0x14243ac0b: and r12, rdx
    r12 = t3;

    // 0x14243ac0e: mov r15, r10
    r15 = v2984;

    // 0x14243ac15: mov rdi, r12
    rdi = v3064;

    // 0x14243ac2c: mov rdx, r11
    rdx = v2794;

    // 0x14243ac2f: shr rdx, 0x32
    rdx = t4;

    // 0x14243ac4d: mov r14, r8
    r14 = v2972;

    // 0x14243ac65: mov r13, r14
    r13 = v3169;

    // 0x14243ac6b: mov rcx, r15
    rcx = v3073;

    // 0x14243ac72: add rcx, r10
    rcx = v3094;

    // 0x14243ac75: mov rsi, rdi
    rsi = v3098;

    // 0x14243ac7c: add rsi, rcx
    rsi = v3193;

    // 0x14243ac96: mov rax, rsi
    rax = v3210;

    // 0x14243aca0: add rsi, r14
    rsi = v3169;

    // 0x14243acaa: mov r8, r11
    r8 = v3238;

    // 0x14243acc1: add rbx, r12
    rbx = v3079;

    // 0x14243acc4: add rbx, r15
    rbx = v3296;

    // 0x14243acc7: add rdx, rdi
    rdx = v3303;

    // 0x14243acca: add rdx, rbx
    rdx = v3335;

    // 0x14243acf9: mov rdx, r14
    rdx = v3425;

    // 0x14243ad03: mov rcx, rdx
    rcx = v3443;

    // 0x14243ad0a: mov rax, rdx
    rax = v3443;

    // 0x14243ad11: shr rax, cl
    rax = v3458;

    // 0x14243ad21: mov rdi, r14
    rdi = v3425;

    // 0x14243ad2b: mov rcx, rdi
    rcx = v3490;

    // 0x14243ad32: mov rbx, rdi
    rbx = v3490;

    // 0x14243ad65: mov rdx, r14
    rdx = v3425;

    // 0x14243ad6f: mov rcx, rdx
    rcx = v3564;

    // 0x14243ad76: mov rdi, rdx
    rdi = v3564;

    // 0x14243adab: mov rcx, r14
    rcx = v3632;

    // 0x14243adb2: mov rdi, r14
    rdi = v3632;

    // 0x14243adf4: mov rax, qword ptr [rbp - 0xa8]
    rax = v3210;

    // 0x14243adfb: add rax, r9
    rax = v3723;

    // 0x14243ae27: mov rdx, r9
    rdx = v3776;

    // 0x14243ae31: mov rcx, rdx
    rcx = v3794;

    // 0x14243ae38: mov r11, rdx
    r11 = v3794;

    // 0x14243ae53: mov rdx, r9
    rdx = v3776;

    // 0x14243ae5d: mov rcx, rdx
    rcx = v3845;

    // 0x14243ae64: mov r10, rdx
    r10 = v3845;

    // 0x14243ae82: mov rdx, r9
    rdx = v3776;

    // 0x14243ae8c: mov rcx, rdx
    rcx = v3903;

    // 0x14243ae93: mov rsi, rdx
    rsi = v3903;

    // 0x14243ae9a: shr rsi, cl
    rsi = v3918;

    // 0x14243aee2: mov rcx, r9
    rcx = v4002;

    // 0x14243aee9: mov rdx, r9
    rdx = v4002;

    // 0x14243af20: mov r14, qword ptr [rbp - 0x48]
    r14 = v3117;

    // 0x14243af24: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2855;

    // 0x14243af38: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2904;

    // 0x14243af40: mov r10, rcx
    r10 = v4083;

    // 0x14243af43: add rax, rdx
    rax = v4104;

    // 0x14243af46: mov rbx, rax
    rbx = v4120;

    // 0x14243af49: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14243af4d: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14243af5c: mov rdx, rcx
    rdx = v4132;

    // 0x14243af5f: mov r9, rcx
    r9 = v4132;

    // 0x14243af62: xor rdx, rax
    rdx = t5;

    // 0x14243af65: imul rdx, rax
    rdx = t6;

    // 0x14243af69: mov rcx, rdx
    rcx = v4147;

    // 0x14243af6c: shr rcx, 0x3c
    rcx = t7;

    // 0x14243af70: mov r11, rdx
    r11 = v4147;

    // 0x14243af73: shr r11, 0x20
    r11 = t8;

    // 0x14243af77: shr r11, cl
    r11 = t9;

    // 0x14243af84: mov rdi, r9
    rdi = v4138;

    // 0x14243af87: xor rdi, rsi
    rdi = t10;

    // 0x14243af8a: imul rdi, rsi
    rdi = t11;

    // 0x14243af8e: mov rcx, rdi
    rcx = v4187;

    // 0x14243af91: shr rcx, 0x3c
    rcx = t12;

    // 0x14243af95: mov r8, rdi
    r8 = v4187;

    // 0x14243af98: shr r8, 0x20
    r8 = t13;

    // 0x14243af9c: shr r8, cl
    r8 = t14;

    // 0x14243af9f: xor r11, rdx
    r11 = t15;

    // 0x14243afa2: imul r11, rax
    r11 = t16;

    // 0x14243afa6: xor r8, rdi
    r8 = t17;

    // 0x14243afa9: imul r8, rsi
    r8 = t18;

    // 0x14243afad: xor r8, r11
    r8 = t19;

    // 0x14243afba: xor rdx, r8
    rdx = t20;

    // 0x14243afcb: mov rsi, r9
    rsi = v4138;

    // 0x14243afce: xor rsi, rax
    rsi = t21;

    // 0x14243afd1: imul rsi, rax
    rsi = t22;

    // 0x14243afd5: mov rcx, rsi
    rcx = v4276;

    // 0x14243afd8: shr rcx, 0x3c
    rcx = t23;

    // 0x14243afdc: mov rdi, rsi
    rdi = v4276;

    // 0x14243afdf: shr rdi, 0x20
    rdi = t24;

    // 0x14243afe3: shr rdi, cl
    rdi = t25;

    // 0x14243afe6: xor rdi, rsi
    rdi = t26;

    // 0x14243afe9: imul rdi, rax
    rdi = t27;

    // 0x14243afed: mov r8, r11
    r8 = v4223;

    // 0x14243aff4: xor rdi, r11
    rdi = t28;

    // 0x14243b001: xor rcx, rdi
    rcx = t29;

    // 0x14243b004: mov r11, qword ptr [rbp - 0x38]
    r11 = v2829;

    // 0x14243b008: imul rbx, r11
    rbx = v4128;

    // 0x14243b012: or rcx, rdx
    rcx = t30;

    // 0x14243b015: sete al
    rax = t31;

    // 0x14243b022: mov rsi, r9
    rsi = v4138;

    // 0x14243b025: xor rsi, rdx
    rsi = t32;

    // 0x14243b028: imul rsi, rdx
    rsi = t33;

    // 0x14243b02c: mov rcx, rsi
    rcx = v4389;

    // 0x14243b02f: shr rcx, 0x3c
    rcx = t34;

    // 0x14243b033: mov rdi, rsi
    rdi = v4389;

    // 0x14243b036: shr rdi, 0x20
    rdi = t35;

    // 0x14243b03a: shr rdi, cl
    rdi = t36;

    // 0x14243b03d: xor rdi, rsi
    rdi = t37;

    // 0x14243b040: imul rdi, rdx
    rdi = t38;

    // 0x14243b044: xor rdi, r8
    rdi = t39;

    // 0x14243b059: sete cl
    rcx = t40;

    // 0x14243b05c: and ecx, eax
    rcx = t41;

    // 0x14243b05e: mov r15, rcx
    r15 = v4451;

    // 0x14243b065: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14243b077: and rdx, rax
    rdx = t42;

    // 0x14243b07a: add rdx, rdx
    rdx = t43;

    // 0x14243b087: lea rcx, [rax + rsi]
    rcx = t44;

    // 0x14243b08b: mov rdi, rcx
    rdi = v4492;

    // 0x14243b08e: sub rcx, rdx
    rcx = t45;

    // 0x14243b09b: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14243b0a0: imul rdx, r8
    rdx = t46;

    // 0x14243b0b5: and rdi, r8
    rdi = t47;

    // 0x14243b0b8: mov rdx, rax
    rdx = v4471;

    // 0x14243b0bb: shr rdx, 0x29
    rdx = t48;

    // 0x14243b0bf: shr rax, 0x28
    rax = t49;

    // 0x14243b0c3: and eax, 0x71caa9
    rax = t50;

    // 0x14243b0cb: adc edx, 0
    rdx = t51;

    // 0x14243b0ce: and rcx, r8
    rcx = t52;

    // 0x14243b0d4: sbb edx, eax
    rdx = t53;

    // 0x14243b0d6: add edx, 0x38e554
    rdx = t54;

    // 0x14243b0dc: shl rdx, 0x29
    rdx = t55;

    // 0x14243b0e0: or rdx, rcx
    rdx = t56;

    // 0x14243b0ed: mov r9, qword ptr [rbp - 0x40]
    r9 = v2796;

    // 0x14243b0f4: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2875;

    // 0x14243b123: add rsi, rcx
    rsi = v4661;

    // 0x14243b126: mov r8, rsi
    r8 = v4684;

    // 0x14243b130: mov rsi, rdx
    rsi = v4613;

    // 0x14243b133: imul rsi, r15
    rsi = t57;

    // 0x14243b14b: imul rax, qword ptr [r12 + 0x30]
    rax = t58;

    // 0x14243b162: imul rdi, rsi
    rdi = t59;

    // 0x14243b166: sub rdi, rdx
    rdi = t60;

    // 0x14243b16d: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14243b175: add rax, rdi
    rax = t61;

    // 0x14243b18c: imul rax, qword ptr [r12 + 0x170]
    rax = t62;

    // 0x14243b19c: mov rdx, r11
    rdx = v4345;

    // 0x14243b19f: imul r8, r11
    r8 = v4692;

    // 0x14243b1b1: mov r11, r9
    r11 = v4622;

    // 0x14243b1c9: mov rbx, rcx
    rbx = v4861;

    // 0x14243b1d0: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14243b209: mov r9, rsi
    r9 = v4876;

    // 0x14243b223: imul rax, rbx
    rax = v4898;

    // 0x14243b23e: add rdi, rsi
    rdi = v4978;

    // 0x14243b247: imul rdi, rdx
    rdi = v4990;

    // 0x14243b293: imul rsi, rdx
    rsi = v5065;

    // 0x14243b2a6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2991;

    // 0x14243b2aa: mov r10, rsi
    r10 = v5116;

    // 0x14243b2b0: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2794;

    // 0x14243b2b7: mov rax, r9
    rax = v5127;

    // 0x14243b2ba: and rax, rcx
    rax = t63;

    // 0x14243b2bd: mov r12, rsi
    r12 = v5116;

    // 0x14243b2c0: mov r13, rsi
    r13 = v5116;

    // 0x14243b2ca: mov rbx, r9
    rbx = v5127;

    // 0x14243b2cd: shr rbx, 0x18
    rbx = t64;

    // 0x14243b2d1: and rbx, rcx
    rbx = t65;

    // 0x14243b2dc: mov rdi, rax
    rdi = v5131;

    // 0x14243b2df: mov rcx, rax
    rcx = v5131;

    // 0x14243b2ea: mov rsi, rdi
    rsi = v5191;

    // 0x14243b2f1: mov rax, rbx
    rax = v5165;

    // 0x14243b2f8: mov r15, rax
    r15 = v5206;

    // 0x14243b2ff: add r15, rcx
    r15 = v5187;

    // 0x14243b302: mov r11, r15
    r11 = v5219;

    // 0x14243b305: add r15, rsi
    r15 = v5197;

    // 0x14243b318: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3136;

    // 0x14243b31c: lea rsi, [r15 + rdx]
    rsi = v5253;

    // 0x14243b323: add r15, r15
    r15 = v5257;

    // 0x14243b326: mov r14, rsi
    r14 = v5255;

    // 0x14243b329: sub rsi, r15
    rsi = v5255;

    // 0x14243b33a: shr r9, 0x30
    r9 = t66;

    // 0x14243b34b: mov r13, rdx
    r13 = v5253;

    // 0x14243b35e: mov rbx, rdx
    rbx = v5253;

    // 0x14243b365: mov r10, r8
    r10 = v5246;

    // 0x14243b371: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x14243b375: mov r9, qword ptr [rcx]
    r9 = v2710;

    // 0x14243b37c: mov r9, qword ptr [rcx + 0xe8]
    r9 = v2051;

    // 0x14243b38a: mov r9, qword ptr [rcx + 0x120]
    r9 = v2057;

    // 0x14243b398: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x14243b3ad: mov r9, qword ptr [rbp - 0x60]
    r9 = v4347;

    // 0x14243b3bf: mov r9, qword ptr [rbp - 0x58]
    r9 = v4818;

    // 0x14243b3f8: mov r11, r10
    r11 = v5578;

    // 0x14243b405: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4138;

    // 0x14243b409: xor rdx, rax
    rdx = t67;

    // 0x14243b40c: imul rdx, rax
    rdx = t68;

    // 0x14243b410: mov rcx, rdx
    rcx = v5598;

    // 0x14243b413: shr rcx, 0x3c
    rcx = t69;

    // 0x14243b417: mov rdi, rdx
    rdi = v5598;

    // 0x14243b41a: shr rdi, 0x20
    rdi = t70;

    // 0x14243b41e: shr rdi, cl
    rdi = t71;

    // 0x14243b424: xor rdi, rdx
    rdi = t72;

    // 0x14243b427: imul rdi, rax
    rdi = t73;

    // 0x14243b42b: xor rdi, qword ptr [rbp - 0x10]
    rdi = t74;

    // 0x14243b42f: mov r10, rdi
    r10 = v5645;

    // 0x14243b440: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2991;

    // 0x14243b444: mov rdi, rdx
    rdi = v5667;

    // 0x14243b447: xor rdi, rax
    rdi = v5665;

    // 0x14243b44e: mov rcx, rdi
    rcx = v5678;

    // 0x14243b455: mov rsi, rdi
    rsi = v5678;

    // 0x14243b469: mov r9, rdx
    r9 = v5667;

    // 0x14243b46c: mov rbx, rdx
    rbx = v5667;

    // 0x14243b46f: xor r9, r8
    r9 = v5707;

    // 0x14243b476: mov rcx, r9
    rcx = v5720;

    // 0x14243b47d: mov rdx, r9
    rdx = v5720;

    // 0x14243b4af: mov rdi, rbx
    rdi = v5711;

    // 0x14243b4b2: xor rdi, rsi
    rdi = v5787;

    // 0x14243b4b9: mov rcx, rdi
    rcx = v5798;

    // 0x14243b4c0: mov r8, rdi
    r8 = v5798;

    // 0x14243b4e8: mov r8, r11
    r8 = v5627;

    // 0x14243b4eb: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4451;

    // 0x14243b4ef: imul r8, rsi
    r8 = t75;

    // 0x14243b504: imul rdi, r8
    rdi = t76;

    // 0x14243b508: sub rdi, r11
    rdi = t77;

    // 0x14243b512: add r15, rdi
    r15 = v5890;

    // 0x14243b523: add rdi, r10
    rdi = t78;

    // 0x14243b526: imul rdi, rsi
    rdi = t79;

    // 0x14243b52a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2796;

    // 0x14243b53c: mov r12, r10
    r12 = v5942;

    // 0x14243b53f: mov r14, qword ptr [rbp - 0x30]
    r14 = v4861;

    // 0x14243b554: mov rsi, r8
    rsi = v5981;

    // 0x14243b557: mov r10, r8
    r10 = v5981;

    // 0x14243b55a: sub rsi, rdi
    rsi = t80;

    // 0x14243b55d: imul rsi, r9
    rsi = v5987;

    // 0x14243b571: mov r9, rbx
    r9 = v5711;

    // 0x14243b574: xor r9, r8
    r9 = v6008;

    // 0x14243b57b: mov rcx, r9
    rcx = v6019;

    // 0x14243b582: mov r11, r9
    r11 = v6019;

    // 0x14243b589: shr r11, cl
    r11 = v6034;

    // 0x14243b593: mov r8, r14
    r8 = v5961;

    // 0x14243b5ae: mov r11, rcx
    r11 = v6092;

    // 0x14243b5bf: mov r9, rbx
    r9 = v5711;

    // 0x14243b5c2: xor r9, r8
    r9 = v6098;

    // 0x14243b5c9: mov rcx, r9
    rcx = v6109;

    // 0x14243b5d0: mov rbx, r9
    rbx = v6109;

    // 0x14243b5f2: add rsi, rdi
    rsi = t81;

    // 0x14243b5f5: mov rcx, rbx
    rcx = v6167;

    // 0x14243b5f8: sub rcx, rsi
    rcx = t82;

    // 0x14243b605: add rax, rcx
    rax = t83;

    // 0x14243b60c: add rax, rsi
    rax = v6185;

    // 0x14243b60f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2829;

    // 0x14243b622: sub rdx, rax
    rdx = t84;

    // 0x14243b62c: imul rdx, rcx
    rdx = v6238;

    // 0x14243b630: mov rdi, r10
    rdi = v5985;

    // 0x14243b633: sub rdi, rax
    rdi = t85;

    // 0x14243b636: sub rdi, rdx
    rdi = t86;

    // 0x14243b643: mov r10, qword ptr [rbp - 0x90]
    r10 = v5435;

    // 0x14243b64a: mov r9, r10
    r9 = v6283;

    // 0x14243b64d: xor r9, r8
    r9 = t87;

    // 0x14243b650: imul r9, r8
    r9 = t88;

    // 0x14243b654: mov rcx, r9
    rcx = v6294;

    // 0x14243b657: shr rcx, 0x3c
    rcx = t89;

    // 0x14243b65b: mov rsi, r9
    rsi = v6294;

    // 0x14243b65e: shr rsi, 0x20
    rsi = t90;

    // 0x14243b662: shr rsi, cl
    rsi = t91;

    // 0x14243b66f: mov r15, r10
    r15 = v6283;

    // 0x14243b672: xor r15, r11
    r15 = t92;

    // 0x14243b675: imul r15, r11
    r15 = t93;

    // 0x14243b679: mov rcx, r15
    rcx = v6334;

    // 0x14243b67c: shr rcx, 0x3c
    rcx = t94;

    // 0x14243b680: mov r13, r15
    r13 = v6334;

    // 0x14243b683: shr r13, 0x20
    r13 = t95;

    // 0x14243b687: shr r13, cl
    r13 = t96;

    // 0x14243b68a: xor rsi, r9
    rsi = t97;

    // 0x14243b68d: imul rsi, r8
    rsi = t98;

    // 0x14243b691: xor r13, r15
    r13 = t99;

    // 0x14243b694: imul r13, r11
    r13 = t100;

    // 0x14243b698: xor r13, rsi
    r13 = t101;

    // 0x14243b6a5: xor r8, r13
    r8 = t102;

    // 0x14243b6b2: mov r11, r10
    r11 = v6283;

    // 0x14243b6b5: xor r11, r9
    r11 = t103;

    // 0x14243b6b8: imul r11, r9
    r11 = t104;

    // 0x14243b6bc: mov rcx, r11
    rcx = v6412;

    // 0x14243b6bf: shr rcx, 0x3c
    rcx = t105;

    // 0x14243b6c3: mov r15, r11
    r15 = v6412;

    // 0x14243b6c6: shr r15, 0x20
    r15 = t106;

    // 0x14243b6ca: shr r15, cl
    r15 = t107;

    // 0x14243b6cd: xor r15, r11
    r15 = t108;

    // 0x14243b6d0: imul r15, r9
    r15 = t109;

    // 0x14243b6d4: xor r15, rsi
    r15 = t110;

    // 0x14243b6e1: xor r9, r15
    r9 = t111;

    // 0x14243b6ee: mov r15, r10
    r15 = v6283;

    // 0x14243b6f1: xor r15, r11
    r15 = t112;

    // 0x14243b6f4: imul r15, r11
    r15 = t113;

    // 0x14243b6f8: mov rcx, r15
    rcx = v6479;

    // 0x14243b6fb: shr rcx, 0x3c
    rcx = t114;

    // 0x14243b6ff: mov r13, r15
    r13 = v6479;

    // 0x14243b702: shr r13, 0x20
    r13 = t115;

    // 0x14243b706: shr r13, cl
    r13 = t116;

    // 0x14243b709: or r9, r8
    r9 = t117;

    // 0x14243b70c: xor r13, r15
    r13 = t118;

    // 0x14243b70f: imul r13, r11
    r13 = t119;

    // 0x14243b713: xor r13, rsi
    r13 = t120;

    // 0x14243b720: xor rcx, r13
    rcx = t121;

    // 0x14243b726: or rcx, r9
    rcx = t122;

    // 0x14243b729: sete r14b
    r14 = t123;

    // 0x14243b72d: or r14d, dword ptr [rbp - 0xc8]
    r14 = t124;

    // 0x14243b734: and r14d, ebx
    r14 = t125;

    // 0x14243b737: add rax, qword ptr [rbp - 0x48]
    rax = t126;

    // 0x14243b73b: add rax, rdx
    rax = t127;

    // 0x14243b748: add rcx, rax
    rcx = t128;

    // 0x14243b74b: imul rdi, r14
    rdi = t129;

    // 0x14243b74f: add rcx, rdi
    rcx = t130;

    // 0x14243b760: mov r8, r12
    r8 = v5959;

    // 0x14243b774: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4876;

    // 0x14243b79f: mov rax, qword ptr [rbp - 0x70]
    rax = v3151;

    // 0x14243b7ad: or rax, rcx
    rax = v6675;

    // 0x14243b7b4: mov rdx, rax
    rdx = v6702;

    // 0x14243b7ba: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4451;

    // 0x14243b7be: imul r10, rbx
    r10 = t131;

    // 0x14243b7c2: mov r12, qword ptr [rbp - 0x10]
    r12 = v6138;

    // 0x14243b7c6: or r12, qword ptr [rbp - 0x18]
    r12 = v5963;

    // 0x14243b7d7: mov rax, r9
    rax = v6733;

    // 0x14243b7da: sub rax, r10
    rax = t132;

    // 0x14243b7dd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4508;

    // 0x14243b7e4: add rsi, rax
    rsi = t133;

    // 0x14243b7e7: imul rsi, r12
    rsi = v6753;

    // 0x14243b7eb: mov rcx, r8
    rcx = v6625;

    // 0x14243b7f4: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5452;

    // 0x14243b7fb: mov r13, rdi
    r13 = v6782;

    // 0x14243b801: sub rax, rsi
    rax = t134;

    // 0x14243b804: add r13, rax
    r13 = v6793;

    // 0x14243b807: mov r8, qword ptr [rbp - 0x30]
    r8 = v6246;

    // 0x14243b80b: imul r13, r8
    r13 = v6801;

    // 0x14243b80f: sub rax, r13
    rax = t135;

    // 0x14243b812: add rax, rdx
    rax = t136;

    // 0x14243b822: add r10, r11
    r10 = t137;

    // 0x14243b825: add r10, rsi
    r10 = t138;

    // 0x14243b828: add r10, r13
    r10 = t139;

    // 0x14243b82b: imul rax, r14
    rax = t140;

    // 0x14243b82f: add r10, rax
    r10 = t141;

    // 0x14243b832: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4707;

    // 0x14243b843: imul rdx, rax
    rdx = t142;

    // 0x14243b847: add rdx, qword ptr [rbp - 0x100]
    rdx = t143;

    // 0x14243b84e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4752;

    // 0x14243b852: add rcx, qword ptr [rbp - 0x110]
    rcx = t144;

    // 0x14243b859: mov r15, r12
    r15 = v6724;

    // 0x14243b860: mov rax, r12
    rax = v6724;

    // 0x14243b863: imul rax, rcx
    rax = v6895;

    // 0x14243b867: add rdx, rax
    rdx = t145;

    // 0x14243b86a: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4773;

    // 0x14243b871: sub rsi, rax
    rsi = t146;

    // 0x14243b874: sub rcx, rax
    rcx = t147;

    // 0x14243b877: imul rsi, r8
    rsi = v6932;

    // 0x14243b87b: mov r12, r8
    r12 = v6809;

    // 0x14243b87e: add rdx, rsi
    rdx = t148;

    // 0x14243b881: sub rcx, rsi
    rcx = t149;

    // 0x14243b884: imul rcx, r14
    rcx = t150;

    // 0x14243b888: add rcx, rdx
    rcx = t151;

    // 0x14243b88f: mov rcx, rdi
    rcx = v6782;

    // 0x14243b892: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4138;

    // 0x14243b896: or rcx, rdx
    rcx = v6995;

    // 0x14243b899: lea rax, [rdi + rdx]
    rax = v6995;

    // 0x14243b89d: mov r8, rax
    r8 = v7004;

    // 0x14243b8a3: or r15, rbx
    r15 = t152;

    // 0x14243b8aa: lea rsi, [r9 + rdx]
    rsi = t153;

    // 0x14243b8ae: imul r15, rsi
    r15 = t154;

    // 0x14243b8b2: mov rbx, rdx
    rbx = v6995;

    // 0x14243b8b5: mov rcx, rdx
    rcx = v6995;

    // 0x14243b8c2: and rbx, r13
    rbx = t155;

    // 0x14243b8c5: and r8, r13
    r8 = t156;

    // 0x14243b8cc: shr rcx, 0x28
    rcx = t157;

    // 0x14243b8d2: or edx, ecx
    rdx = t158;

    // 0x14243b8d7: adc edi, ecx
    rdi = t159;

    // 0x14243b8df: sbb edi, edx
    rdi = t160;

    // 0x14243b8e1: shl rdi, 0x28
    rdi = t161;

    // 0x14243b8e5: or rdi, rax
    rdi = v7125;

    // 0x14243b8e8: sub r9, r15
    r9 = t162;

    // 0x14243b8eb: sub rsi, r15
    rsi = t163;

    // 0x14243b8ee: add r15, r11
    r15 = t164;

    // 0x14243b8f1: add r9, rdi
    r9 = t165;

    // 0x14243b8f4: imul r9, r12
    r9 = v7163;

    // 0x14243b8f8: sub rsi, r9
    rsi = t166;

    // 0x14243b8fb: add r15, r9
    r15 = t167;

    // 0x14243b8fe: imul rsi, r14
    rsi = t168;

    // 0x14243b902: add r15, rsi
    r15 = t169;

    // 0x14243b90e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7016;

    // 0x14243b912: mov ecx, ebx
    rcx = t170;

    // 0x14243b914: and ecx, eax
    rcx = t171;

    // 0x14243b916: and ecx, 1
    rcx = t172;

    // 0x14243b919: or ecx, r14d
    rcx = t173;

    // 0x14243b926: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4876;

    // 0x14243b931: imul rsi, rcx
    rsi = t174;

    // 0x14243b935: add rsi, rdx
    rsi = t175;

    // 0x14243b93b: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5409;

    // 0x14243b942: sub r13, rdi
    r13 = t176;

    // 0x14243b945: or rax, r14
    rax = v6567;

    // 0x14243b948: imul r13, rax
    r13 = t177;

    // 0x14243b94c: add r13, rdi
    r13 = t178;

    // 0x14243b94f: mov rdx, qword ptr [rbp - 0x140]
    rdx = v4061;

    // 0x14243b95c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6682;

    // 0x14243b966: mov r8, rdi
    r8 = v7312;

    // 0x14243b969: mov rdi, rdx
    rdi = v7301;

    // 0x14243b982: mov r9, qword ptr [rbp - 0x130]
    r9 = v5018;

    // 0x14243b989: mov r11, qword ptr [rbp - 0x128]
    r11 = v5095;

    // 0x14243b9ac: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x14243b9b0: mov r9, qword ptr [rbp - 0x38]
    r9 = v6604;

    // 0x14243b9bd: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6974;

    // 0x14243b9d3: seta cl
    rcx = t179;

    // 0x14243b9f3: shl cl, 6
    rcx = t179;

    // 0x14243b9fd: or rcx, rdx
    rcx = v7478;

    // 0x14243ba00: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3367;

    // 0x14243ba0b: or rdx, rcx
    rdx = v7509;

    // 0x14243ba0e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v2991;

    // 0x14243ba12: sub rcx, rdx
    rcx = v7532;

    // 0x14243ba19: add rcx, rdx
    rcx = v7525;

    // 0x14243ba24: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4451;

    // 0x14243ba28: mov r8, qword ptr [rbp - 0x108]
    r8 = v5422;

    // 0x14243ba2f: imul rdx, r8
    rdx = t180;

    // 0x14243ba3d: mov rax, rdx
    rax = v7569;

    // 0x14243ba40: mov rdi, rdx
    rdi = v7569;

    // 0x14243ba43: imul rax, rcx
    rax = t181;

    // 0x14243ba47: add rax, r8
    rax = t182;

    // 0x14243ba53: setns dl
    rdx = t183;

    // 0x14243ba5d: and rsi, r8
    rsi = t184;

    // 0x14243ba60: or rdx, rsi
    rdx = t185;

    // 0x14243ba67: imul rsi, rdx
    rsi = t186;

    // 0x14243ba75: imul rdx, rdi
    rdx = t187;

    // 0x14243ba79: mov rdi, rdx
    rdi = v7632;

    // 0x14243ba7c: sub rdi, r8
    rdi = t188;

    // 0x14243ba7f: add rdi, rsi
    rdi = t189;

    // 0x14243ba82: mov r10, qword ptr [rbp - 0x70]
    r10 = v6724;

    // 0x14243ba86: imul rdi, r10
    rdi = v7646;

    // 0x14243ba8a: add rax, rdi
    rax = t190;

    // 0x14243ba8d: sub rdx, rdi
    rdx = t191;

    // 0x14243ba90: mov rsi, r8
    rsi = v7567;

    // 0x14243ba93: imul rsi, rcx
    rsi = t192;

    // 0x14243ba97: add rsi, rdx
    rsi = t193;

    // 0x14243ba9a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6246;

    // 0x14243ba9e: imul rdx, rdi
    rdx = v7668;

    // 0x14243baa2: add rax, rdx
    rax = t194;

    // 0x14243baa5: sub rsi, rdx
    rsi = t195;

    // 0x14243baa8: imul rsi, r14
    rsi = t196;

    // 0x14243baac: add rsi, rax
    rsi = t197;

    // 0x14243bab7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2794;

    // 0x14243babe: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5627;

    // 0x14243bac5: sub rcx, rdx
    rcx = t198;

    // 0x14243bac8: mov r13, rbx
    r13 = v7214;

    // 0x14243bacb: mov rax, rbx
    rax = v7214;

    // 0x14243bace: or rax, rdi
    rax = t199;

    // 0x14243bad1: or rax, r14
    rax = t200;

    // 0x14243bad4: imul rax, rcx
    rax = t201;

    // 0x14243bad8: add rax, rdx
    rax = t202;

    // 0x14243baed: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5869;

    // 0x14243baf4: imul rcx, rax
    rcx = t203;

    // 0x14243baf8: add rcx, rdx
    rcx = t204;

    // 0x14243bafb: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v5890;

    // 0x14243bb02: add rdx, qword ptr [rbp - 0x138]
    rdx = t205;

    // 0x14243bb09: mov rsi, r10
    rsi = v7654;

    // 0x14243bb0c: imul rsi, rdx
    rsi = v7806;

    // 0x14243bb10: add rcx, rsi
    rcx = t206;

    // 0x14243bb13: mov rax, qword ptr [rbp - 0x58]
    rax = v5909;

    // 0x14243bb17: sub rax, rsi
    rax = t207;

    // 0x14243bb1a: sub rdx, rsi
    rdx = t208;

    // 0x14243bb1d: imul rax, rdi
    rax = v7830;

    // 0x14243bb21: add rcx, rax
    rcx = t209;

    // 0x14243bb24: sub rdx, rax
    rdx = t210;

    // 0x14243bb27: imul rdx, r14
    rdx = t211;

    // 0x14243bb2b: add rdx, rcx
    rdx = t212;

    // 0x14243bb52: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5645;

    // 0x14243bb56: sub rax, rcx
    rax = t213;

    // 0x14243bb59: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5963;

    // 0x14243bb5d: imul rdx, rax
    rdx = v7906;

    // 0x14243bb61: add rcx, rdx
    rcx = t214;

    // 0x14243bb64: mov rsi, rdx
    rsi = v7916;

    // 0x14243bb67: mov r8, qword ptr [rbp - 0xd0]
    r8 = v6167;

    // 0x14243bb6e: sub r8, rcx
    r8 = t215;

    // 0x14243bb71: mov rdx, rcx
    rdx = v7920;

    // 0x14243bb7e: add rcx, r8
    rcx = t216;

    // 0x14243bb86: sub rax, rsi
    rax = t217;

    // 0x14243bb89: add rdx, qword ptr [rbp - 0x48]
    rdx = t218;

    // 0x14243bb8d: sub rax, rcx
    rax = v7956;

    // 0x14243bb90: add rdx, rcx
    rdx = v7964;

    // 0x14243bb9d: add rcx, rdx
    rcx = t219;

    // 0x14243bba0: imul rax, r14
    rax = t220;

    // 0x14243bba4: add rcx, rax
    rcx = t221;

    // 0x14243bbb8: imul rdx, rbx
    rdx = t222;

    // 0x14243bbce: add rax, rdx
    rax = t223;

    // 0x14243bbd1: imul rax, rdi
    rax = v8037;

    // 0x14243bbdf: imul r13, rcx
    r13 = t224;

    // 0x14243bbe3: sub rdx, rax
    rdx = t225;

    // 0x14243bbe6: add rdx, rcx
    rdx = t226;

    // 0x14243bbe9: imul rdx, r14
    rdx = t227;

    // 0x14243bbed: add r13, qword ptr [rbp - 0xb0]
    r13 = t228;

    // 0x14243bbf4: add r13, rax
    r13 = t229;

    // 0x14243bbf7: add r13, rdx
    r13 = t230;

    // 0x14243bbfa: add r13, r9
    r13 = t231;

    // 0x14243bc07: add rax, r13
    rax = t232;

    // 0x14243bc11: pop rbp
    rbp = v2057;

    // 0x14041d921: mov rsp, r12
    rsp = v7402;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6869;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7428;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7195;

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
    r9 = v7291;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7546;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7716;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7769;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7870;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8149;

    // 0x14014ff7b: mov rax, rcx
    rax = v8143;

    // 0x14014ff88: mov r10, rsi
    r10 = v8277;

    // 0x14014ff8b: imul r10, r8
    r10 = t233;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8285;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t234;

    // 0x14014ff96: mov rcx, r10
    rcx = v8285;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t235;

    // 0x14014ff9d: shr rbx, cl
    rbx = t236;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8199;

    // 0x14014ffa3: xor rbx, r10
    rbx = t237;

    // 0x14014ffa6: imul rbx, r8
    rbx = t238;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t239;

    // 0x14014ffad: shl rax, 0x30
    rax = t240;

    // 0x14014ffb1: or rax, r9
    rax = t241;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t242;

    // 0x14014ffc9: neg rcx
    rcx = t243;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t244;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t245;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t246;

    // 0x14014fff8: imul rdx, rbx
    rdx = t247;

    // 0x140150003: sub r9, rdx
    r9 = t248;

    // 0x140150006: mov rdx, rax
    rdx = v8341;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t249;
    *(uint8_t*)0x7fff001fee4e = t250;
    *(uint8_t*)0x7fff001fee4d = t251;
    *(uint8_t*)0x7fff001fee4c = t252;
    *(uint8_t*)0x7fff001fee4b = t253;
    *(uint8_t*)0x7fff001fee4a = t254;
    *(uint8_t*)0x7fff001fee49 = t255;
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
    *(uint8_t*)0x7fff001fee77 = t256;
    *(uint8_t*)0x7fff001fee76 = t257;
    *(uint8_t*)0x7fff001fee75 = t258;
    *(uint8_t*)0x7fff001fee74 = t259;
    *(uint8_t*)0x7fff001fee73 = t260;
    *(uint8_t*)0x7fff001fee72 = t261;
    *(uint8_t*)0x7fff001fee71 = t262;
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
    *(uint8_t*)0x7fff001fee97 = t263;
    *(uint8_t*)0x7fff001fee96 = t264;
    *(uint8_t*)0x7fff001fee95 = t265;
    *(uint8_t*)0x7fff001fee94 = t266;
    *(uint8_t*)0x7fff001fee93 = t267;
    *(uint8_t*)0x7fff001fee92 = t268;
    *(uint8_t*)0x7fff001fee91 = t269;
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
    *(uint8_t*)0x7fff001feecf = t270;
    *(uint8_t*)0x7fff001feece = t271;
    *(uint8_t*)0x7fff001feecd = t272;
    *(uint8_t*)0x7fff001feecc = t273;
    *(uint8_t*)0x7fff001feecb = t274;
    *(uint8_t*)0x7fff001feeca = t275;
    *(uint8_t*)0x7fff001feec9 = t276;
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
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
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
    *(uint8_t*)0x7fff001fef2f = t284;
    *(uint8_t*)0x7fff001fef2e = t285;
    *(uint8_t*)0x7fff001fef2d = t286;
    *(uint8_t*)0x7fff001fef2c = t287;
    *(uint8_t*)0x7fff001fef2b = t288;
    *(uint8_t*)0x7fff001fef2a = t289;
    *(uint8_t*)0x7fff001fef29 = t290;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t291;
    *(uint8_t*)0x7fff001fef3e = t292;
    *(uint8_t*)0x7fff001fef3d = t293;
    *(uint8_t*)0x7fff001fef3c = t294;
    *(uint8_t*)0x7fff001fef3b = t295;
    *(uint8_t*)0x7fff001fef3a = t296;
    *(uint8_t*)0x7fff001fef39 = t297;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t298;
    *(uint8_t*)0x7fff001fef46 = t299;
    *(uint8_t*)0x7fff001fef45 = t300;
    *(uint8_t*)0x7fff001fef44 = t301;
    *(uint8_t*)0x7fff001fef43 = t302;
    *(uint8_t*)0x7fff001fef42 = t303;
    *(uint8_t*)0x7fff001fef41 = t304;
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
    *(uint8_t*)0x7fff001fef67 = t305;
    *(uint8_t*)0x7fff001fef66 = t306;
    *(uint8_t*)0x7fff001fef65 = t307;
    *(uint8_t*)0x7fff001fef64 = t308;
    *(uint8_t*)0x7fff001fef63 = t309;
    *(uint8_t*)0x7fff001fef62 = t310;
    *(uint8_t*)0x7fff001fef61 = t311;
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
    *(uint8_t*)0x7fff001fef97 = t312;
    *(uint8_t*)0x7fff001fef96 = t313;
    *(uint8_t*)0x7fff001fef95 = t314;
    *(uint8_t*)0x7fff001fef94 = t315;
    *(uint8_t*)0x7fff001fef93 = t316;
    *(uint8_t*)0x7fff001fef92 = t317;
    *(uint8_t*)0x7fff001fef91 = t318;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t319;
    *(uint8_t*)0x7fff001fef9e = t320;
    *(uint8_t*)0x7fff001fef9d = t321;
    *(uint8_t*)0x7fff001fef9c = t322;
    *(uint8_t*)0x7fff001fef9b = t323;
    *(uint8_t*)0x7fff001fef9a = t324;
    *(uint8_t*)0x7fff001fef99 = t325;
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
    *(uint8_t*)0x7fff001fefb7 = t326;
    *(uint8_t*)0x7fff001fefb6 = t327;
    *(uint8_t*)0x7fff001fefb5 = t328;
    *(uint8_t*)0x7fff001fefb4 = t329;
    *(uint8_t*)0x7fff001fefb3 = t330;
    *(uint8_t*)0x7fff001fefb2 = t331;
    *(uint8_t*)0x7fff001fefb1 = t332;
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

    // 0x1403ccd9a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c16cca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c16cdb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14243ab0d: push rbp
    *(uint8_t*)0x7fff001fee37 = t305;
    *(uint8_t*)0x7fff001fee36 = t306;
    *(uint8_t*)0x7fff001fee35 = t307;
    *(uint8_t*)0x7fff001fee34 = t308;
    *(uint8_t*)0x7fff001fee33 = t309;
    *(uint8_t*)0x7fff001fee32 = t310;
    *(uint8_t*)0x7fff001fee31 = t311;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14243ab3a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x115bee5d64e3515;

    // 0x14243ab3d: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14243ab4d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x115bee5d64e3516;

    // 0x14243ab53: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2829;

    // 0x14243ab61: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2796;

    // 0x14243ab68: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2855;

    // 0x14243ab76: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x14243ab8a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x14243abc2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x14243abeb: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2991;

    // 0x14243abf9: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x14243ac00: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t333;
    *(uint8_t*)0x7fff001fed96 = t334;
    *(uint8_t*)0x7fff001fed95 = t335;
    *(uint8_t*)0x7fff001fed94 = t336;
    *(uint8_t*)0x7fff001fed93 = t337;
    *(uint8_t*)0x7fff001fed92 = t338;
    *(uint8_t*)0x7fff001fed91 = t339;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x14243ac41: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3117;

    // 0x14243ac49: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3136;

    // 0x14243ac53: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3151;

    // 0x14243ac7f: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3210;

    // 0x14243ac9c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3247;

    // 0x14243acbb: cmp r10, rcx
    *(bytes<0>*)<sym> = v3094;

    // 0x14243accd: cmp r11, rcx
    *(bytes<0>*)<sym> = v3238;

    // 0x14243acd3: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3367;

    // 0x14243ace2: cmp rsi, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243ad54: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x627cbf57dfb997aa;

    // 0x14243ad94: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4d476296b35ab994;

    // 0x14243add3: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xcb173cfa73060335;

    // 0x14243adde: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14243ade8: mov dword ptr [rbp - 0x68], r14d
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x14243ae0f: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = v3739;

    // 0x14243aecb: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14243af07: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5e854a5f31fe9708;

    // 0x14243af12: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4061;

    // 0x14243afc7: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t340;
    *(uint8_t*)0x7fff001fede6 = t341;
    *(uint8_t*)0x7fff001fede5 = t342;
    *(uint8_t*)0x7fff001fede4 = t343;
    *(uint8_t*)0x7fff001fede3 = t344;
    *(uint8_t*)0x7fff001fede2 = t345;
    *(uint8_t*)0x7fff001fede1 = t346;
    *(uint64_t*)0x7fff001fede0 = v4138;

    // 0x14243aff0: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t347;
    *(uint8_t*)0x7fff001fee26 = t348;
    *(uint8_t*)0x7fff001fee25 = t349;
    *(uint8_t*)0x7fff001fee24 = t350;
    *(uint8_t*)0x7fff001fee23 = t351;
    *(uint8_t*)0x7fff001fee22 = t352;
    *(uint8_t*)0x7fff001fee21 = t353;
    *(uint64_t*)0x7fff001fee20 = v4223;

    // 0x14243b00c: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4347;

    // 0x14243b051: cmp rdi, rcx
    *(bytes<0>*)<sym> = t354;

    // 0x14243b05c: and ecx, eax
    *(bytes<0>*)<sym> = t355;

    // 0x14243b061: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t356;
    *(uint8_t*)0x7fff001fee16 = t357;
    *(uint8_t*)0x7fff001fee15 = t358;
    *(uint8_t*)0x7fff001fee14 = t359;
    *(uint8_t*)0x7fff001fee13 = t360;
    *(uint8_t*)0x7fff001fee12 = t361;
    *(uint8_t*)0x7fff001fee11 = t362;
    *(uint64_t*)0x7fff001fee10 = v4451;

    // 0x14243b0a4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t363;
    *(uint8_t*)0x7fff001fed16 = t364;
    *(uint8_t*)0x7fff001fed15 = t365;
    *(uint8_t*)0x7fff001fed14 = t366;
    *(uint8_t*)0x7fff001fed13 = t367;
    *(uint8_t*)0x7fff001fed12 = t368;
    *(uint8_t*)0x7fff001fed11 = t369;
    *(uint64_t*)0x7fff001fed10 = v4508;

    // 0x14243b0c3: and eax, 0x71caa9
    *(bytes<0>*)<sym> = t370;

    // 0x14243b0c8: cmp rdi, rsi
    *(bytes<0>*)<sym> = t371;

    // 0x14243b0cb: adc edx, 0
    *(bytes<0>*)<sym> = t372;

    // 0x14243b0d1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t373;

    // 0x14243b0d4: sbb edx, eax
    *(bytes<0>*)<sym> = t374;

    // 0x14243b0d6: add edx, 0x38e554
    *(bytes<0>*)<sym> = t375;

    // 0x14243b118: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4118;

    // 0x14243b129: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t376;
    *(uint8_t*)0x7fff001fed36 = t377;
    *(uint8_t*)0x7fff001fed35 = t378;
    *(uint8_t*)0x7fff001fed34 = t379;
    *(uint8_t*)0x7fff001fed33 = t380;
    *(uint8_t*)0x7fff001fed32 = t381;
    *(uint8_t*)0x7fff001fed31 = t382;
    *(uint64_t*)0x7fff001fed30 = v4613;

    // 0x14243b137: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t383;
    *(uint8_t*)0x7fff001fed3e = t384;
    *(uint8_t*)0x7fff001fed3d = t385;
    *(uint8_t*)0x7fff001fed3c = t386;
    *(uint8_t*)0x7fff001fed3b = t387;
    *(uint8_t*)0x7fff001fed3a = t388;
    *(uint8_t*)0x7fff001fed39 = t389;
    *(uint64_t*)0x7fff001fed38 = v4707;

    // 0x14243b151: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t390;
    *(uint8_t*)0x7fff001fed26 = t391;
    *(uint8_t*)0x7fff001fed25 = t392;
    *(uint8_t*)0x7fff001fed24 = t393;
    *(uint8_t*)0x7fff001fed23 = t394;
    *(uint8_t*)0x7fff001fed22 = t395;
    *(uint8_t*)0x7fff001fed21 = t396;
    *(uint64_t*)0x7fff001fed20 = v4731;

    // 0x14243b169: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t397;
    *(uint8_t*)0x7fff001fee0e = t398;
    *(uint8_t*)0x7fff001fee0d = t399;
    *(uint8_t*)0x7fff001fee0c = t400;
    *(uint8_t*)0x7fff001fee0b = t401;
    *(uint8_t*)0x7fff001fee0a = t402;
    *(uint8_t*)0x7fff001fee09 = t403;
    *(uint64_t*)0x7fff001fee08 = v4752;

    // 0x14243b178: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t404;
    *(uint8_t*)0x7fff001fed1e = t405;
    *(uint8_t*)0x7fff001fed1d = t406;
    *(uint8_t*)0x7fff001fed1c = t407;
    *(uint8_t*)0x7fff001fed1b = t408;
    *(uint8_t*)0x7fff001fed1a = t409;
    *(uint8_t*)0x7fff001fed19 = t410;
    *(uint64_t*)0x7fff001fed18 = v4773;

    // 0x14243b195: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t411;
    *(uint8_t*)0x7fff001fecfe = t412;
    *(uint8_t*)0x7fff001fecfd = t413;
    *(uint8_t*)0x7fff001fecfc = t414;
    *(uint8_t*)0x7fff001fecfb = t415;
    *(uint8_t*)0x7fff001fecfa = t416;
    *(uint8_t*)0x7fff001fecf9 = t417;
    *(uint64_t*)0x7fff001fecf8 = v4801;

    // 0x14243b1a3: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4818;

    // 0x14243b1c3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x13bb305c27a69e94;

    // 0x14243b1cc: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4861;

    // 0x14243b20c: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v4876;

    // 0x14243b24e: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x61;
    *(uint8_t*)0x7fff001fed06 = 0x6b;
    *(uint8_t*)0x7fff001fed05 = 0xc6;
    *(uint8_t*)0x7fff001fed04 = 0x77;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0x8;
    *(uint8_t*)0x7fff001fed01 = 0x4a;
    *(uint64_t*)0x7fff001fed00 = v5018;

    // 0x14243b29a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x14;
    *(uint8_t*)0x7fff001fed09 = 0xff;
    *(uint64_t*)0x7fff001fed08 = v5095;

    // 0x14243b36e: cmp rcx, r11
    *(bytes<0>*)<sym> = v5187;

    // 0x14243b378: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xf0;
    *(uint8_t*)0x7fff001fedee = 0x62;
    *(uint8_t*)0x7fff001feded = 0x7;
    *(uint8_t*)0x7fff001fedec = 0x53;
    *(uint8_t*)0x7fff001fedeb = 0x5a;
    *(uint8_t*)0x7fff001fedea = 0x39;
    *(uint8_t*)0x7fff001fede9 = 0xd5;
    *(uint64_t*)0x7fff001fede8 = v5396;

    // 0x14243b383: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t418;
    *(uint8_t*)0x7fff001fed46 = t419;
    *(uint8_t*)0x7fff001fed45 = t420;
    *(uint8_t*)0x7fff001fed44 = t421;
    *(uint8_t*)0x7fff001fed43 = t422;
    *(uint8_t*)0x7fff001fed42 = t423;
    *(uint8_t*)0x7fff001fed41 = t424;
    *(uint64_t*)0x7fff001fed40 = v5409;

    // 0x14243b391: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t425;
    *(uint8_t*)0x7fff001fed2e = t426;
    *(uint8_t*)0x7fff001fed2d = t427;
    *(uint8_t*)0x7fff001fed2c = t428;
    *(uint8_t*)0x7fff001fed2b = t429;
    *(uint8_t*)0x7fff001fed2a = t430;
    *(uint8_t*)0x7fff001fed29 = t431;
    *(uint64_t*)0x7fff001fed28 = v5422;

    // 0x14243b39f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t432;
    *(uint8_t*)0x7fff001feda6 = t433;
    *(uint8_t*)0x7fff001feda5 = t434;
    *(uint8_t*)0x7fff001feda4 = t435;
    *(uint8_t*)0x7fff001feda3 = t436;
    *(uint8_t*)0x7fff001feda2 = t437;
    *(uint8_t*)0x7fff001feda1 = t438;
    *(uint64_t*)0x7fff001feda0 = v5435;

    // 0x14243b3b5: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5452;

    // 0x14243b3c7: cmp r8, r11
    *(bytes<0>*)<sym> = v5246;

    // 0x14243b3e2: cmp r14, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b3ee: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b432: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t439;
    *(uint8_t*)0x7fff001fedd6 = t440;
    *(uint8_t*)0x7fff001fedd5 = t441;
    *(uint8_t*)0x7fff001fedd4 = t442;
    *(uint8_t*)0x7fff001fedd3 = t443;
    *(uint8_t*)0x7fff001fedd2 = t444;
    *(uint8_t*)0x7fff001fedd1 = t445;
    *(uint64_t*)0x7fff001fedd0 = v5645;

    // 0x14243b4e1: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v5627;

    // 0x14243b4f3: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t446;
    *(uint8_t*)0x7fff001fed56 = t447;
    *(uint8_t*)0x7fff001fed55 = t448;
    *(uint8_t*)0x7fff001fed54 = t449;
    *(uint8_t*)0x7fff001fed53 = t450;
    *(uint8_t*)0x7fff001fed52 = t451;
    *(uint8_t*)0x7fff001fed51 = t452;
    *(uint64_t*)0x7fff001fed50 = v5869;

    // 0x14243b50b: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t453;
    *(uint8_t*)0x7fff001fed4e = t454;
    *(uint8_t*)0x7fff001fed4d = t455;
    *(uint8_t*)0x7fff001fed4c = t456;
    *(uint8_t*)0x7fff001fed4b = t457;
    *(uint8_t*)0x7fff001fed4a = t458;
    *(uint8_t*)0x7fff001fed49 = t459;
    *(uint64_t*)0x7fff001fed48 = v5890;

    // 0x14243b515: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t460;
    *(uint8_t*)0x7fff001fedde = t461;
    *(uint8_t*)0x7fff001feddd = t462;
    *(uint8_t*)0x7fff001feddc = t463;
    *(uint8_t*)0x7fff001feddb = t464;
    *(uint8_t*)0x7fff001fedda = t465;
    *(uint8_t*)0x7fff001fedd9 = t466;
    *(uint64_t*)0x7fff001fedd8 = v5909;

    // 0x14243b535: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xac;

    // 0x14243b546: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5963;

    // 0x14243b5a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7d9f73d3d396089a;

    // 0x14243b5dd: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6138;

    // 0x14243b5eb: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x46;
    *(uint8_t*)0x7fff001fed66 = 0xa;
    *(uint8_t*)0x7fff001fed65 = 0xa7;
    *(uint8_t*)0x7fff001fed64 = 0xab;
    *(uint8_t*)0x7fff001fed63 = 0x3e;
    *(uint8_t*)0x7fff001fed62 = 0xb5;
    *(uint8_t*)0x7fff001fed61 = 0x99;
    *(uint64_t*)0x7fff001fed60 = v6167;

    // 0x14243b628: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6246;

    // 0x14243b72d: or r14d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t467;

    // 0x14243b734: and r14d, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x14243b752: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t469;
    *(uint8_t*)0x7fff001fedfe = t470;
    *(uint8_t*)0x7fff001fedfd = t471;
    *(uint8_t*)0x7fff001fedfc = t472;
    *(uint8_t*)0x7fff001fedfb = t473;
    *(uint8_t*)0x7fff001fedfa = t474;
    *(uint8_t*)0x7fff001fedf9 = t475;
    *(uint64_t*)0x7fff001fedf8 = v6604;

    // 0x14243b7a9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6682;

    // 0x14243b85c: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6724;

    // 0x14243b88b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t476;
    *(uint8_t*)0x7fff001fee0e = t477;
    *(uint8_t*)0x7fff001fee0d = t478;
    *(uint8_t*)0x7fff001fee0c = t479;
    *(uint8_t*)0x7fff001fee0b = t480;
    *(uint8_t*)0x7fff001fee0a = t481;
    *(uint8_t*)0x7fff001fee09 = t482;
    *(uint64_t*)0x7fff001fee08 = v6974;

    // 0x14243b8a6: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = t483;
    *(uint8_t*)0x7fff001fedf6 = t484;
    *(uint8_t*)0x7fff001fedf5 = t485;
    *(uint8_t*)0x7fff001fedf4 = t486;
    *(uint8_t*)0x7fff001fedf3 = t487;
    *(uint8_t*)0x7fff001fedf2 = t488;
    *(uint8_t*)0x7fff001fedf1 = t489;
    *(uint64_t*)0x7fff001fedf0 = v7016;

    // 0x14243b8d2: or edx, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x14243b8d4: cmp r8, rbx
    *(bytes<0>*)<sym> = t491;

    // 0x14243b8d7: adc edi, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x14243b8dc: cmp r8, rax
    *(bytes<0>*)<sym> = v7053;

    // 0x14243b8df: sbb edi, edx
    *(bytes<0>*)<sym> = t493;

    // 0x14243b912: mov ecx, ebx
    *(bytes<0>*)<sym> = t494;

    // 0x14243b914: and ecx, eax
    *(bytes<0>*)<sym> = t495;

    // 0x14243b916: and ecx, 1
    *(bytes<0>*)<sym> = t496;

    // 0x14243b919: or ecx, r14d
    *(bytes<0>*)<sym> = t497;

    // 0x14243b971: cmp dil, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b990: mov qword ptr [r8 + r9], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7347;

    // 0x14243b997: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b9a9: cmp cl, dil
    *(bytes<0>*)<sym> = 0x0;

    // 0x14243b9b4: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t498;
    *(uint8_t*)0x7fff001fee46 = t499;
    *(uint8_t*)0x7fff001fee45 = t500;
    *(uint8_t*)0x7fff001fee44 = t501;
    *(uint8_t*)0x7fff001fee43 = t502;
    *(uint8_t*)0x7fff001fee42 = t503;
    *(uint8_t*)0x7fff001fee41 = t504;
    *(uint64_t*)0x7fff001fee40 = v7404;

    // 0x14243b9b8: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t505;
    *(uint8_t*)0x7fff001fee4e = t506;
    *(uint8_t*)0x7fff001fee4d = t507;
    *(uint8_t*)0x7fff001fee4c = t508;
    *(uint8_t*)0x7fff001fee4b = t509;
    *(uint8_t*)0x7fff001fee4a = t510;
    *(uint8_t*)0x7fff001fee49 = t511;
    *(uint64_t*)0x7fff001fee48 = v6869;

    // 0x14243b9c1: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t512;
    *(uint8_t*)0x7fff001fee76 = t513;
    *(uint8_t*)0x7fff001fee75 = t514;
    *(uint8_t*)0x7fff001fee74 = t515;
    *(uint8_t*)0x7fff001fee73 = t516;
    *(uint8_t*)0x7fff001fee72 = t517;
    *(uint8_t*)0x7fff001fee71 = t518;
    *(uint64_t*)0x7fff001fee70 = v7428;

    // 0x14243b9c6: mov qword ptr [r12 + 0x50], r15
    *(uint8_t*)0x7fff001fee97 = t519;
    *(uint8_t*)0x7fff001fee96 = t520;
    *(uint8_t*)0x7fff001fee95 = t521;
    *(uint8_t*)0x7fff001fee94 = t522;
    *(uint8_t*)0x7fff001fee93 = t523;
    *(uint8_t*)0x7fff001fee92 = t524;
    *(uint8_t*)0x7fff001fee91 = t525;
    *(uint64_t*)0x7fff001fee90 = v7195;

    // 0x14243b9cb: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t526;
    *(uint8_t*)0x7fff001feeee = t527;
    *(uint8_t*)0x7fff001feeed = t528;
    *(uint8_t*)0x7fff001feeec = t529;
    *(uint8_t*)0x7fff001feeeb = t530;
    *(uint8_t*)0x7fff001feeea = t531;
    *(uint8_t*)0x7fff001feee9 = t532;
    *(uint64_t*)0x7fff001feee8 = v7255;

    // 0x14243b9d6: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t533;
    *(uint8_t*)0x7fff001fef2e = t534;
    *(uint8_t*)0x7fff001fef2d = t535;
    *(uint8_t*)0x7fff001fef2c = t536;
    *(uint8_t*)0x7fff001fef2b = t537;
    *(uint8_t*)0x7fff001fef2a = t538;
    *(uint8_t*)0x7fff001fef29 = t539;
    *(uint64_t*)0x7fff001fef28 = v7291;

    // 0x14243ba1c: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7546;

    // 0x14243ba4c: cmp dword ptr [rbp - 0x90], 0
    *(bytes<0>*)<sym> = t540;

    // 0x14243baaf: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t541;
    *(uint8_t*)0x7fff001fef66 = t542;
    *(uint8_t*)0x7fff001fef65 = t543;
    *(uint8_t*)0x7fff001fef64 = t544;
    *(uint8_t*)0x7fff001fef63 = t545;
    *(uint8_t*)0x7fff001fef62 = t546;
    *(uint8_t*)0x7fff001fef61 = t547;
    *(uint64_t*)0x7fff001fef60 = v7716;

    // 0x14243badb: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t548;
    *(uint8_t*)0x7fff001fef96 = t549;
    *(uint8_t*)0x7fff001fef95 = t550;
    *(uint8_t*)0x7fff001fef94 = t551;
    *(uint8_t*)0x7fff001fef93 = t552;
    *(uint8_t*)0x7fff001fef92 = t553;
    *(uint8_t*)0x7fff001fef91 = t554;
    *(uint64_t*)0x7fff001fef90 = v7769;

    // 0x14243bb2e: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t555;
    *(uint8_t*)0x7fff001fefb6 = t556;
    *(uint8_t*)0x7fff001fefb5 = t557;
    *(uint8_t*)0x7fff001fefb4 = t558;
    *(uint8_t*)0x7fff001fefb3 = t559;
    *(uint8_t*)0x7fff001fefb2 = t560;
    *(uint8_t*)0x7fff001fefb1 = t561;
    *(uint64_t*)0x7fff001fefb0 = v7870;

    // 0x14243bb40: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7889;

    // 0x14243bbbc: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t562;
    *(uint8_t*)0x7fff001fefe6 = t563;
    *(uint8_t*)0x7fff001fefe5 = t564;
    *(uint8_t*)0x7fff001fefe4 = t565;
    *(uint8_t*)0x7fff001fefe3 = t566;
    *(uint8_t*)0x7fff001fefe2 = t567;
    *(uint8_t*)0x7fff001fefe1 = t568;
    *(uint64_t*)0x7fff001fefe0 = v8002;

    // 0x14041d924: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x14041d929;

    // 0x14041d931: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x14041d935;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t569;
    *(uint8_t*)0x7fff001feff6 = t570;
    *(uint8_t*)0x7fff001feff5 = t571;
    *(uint8_t*)0x7fff001feff4 = t572;
    *(uint8_t*)0x7fff001feff3 = t573;
    *(uint8_t*)0x7fff001feff2 = t574;
    *(uint8_t*)0x7fff001feff1 = t575;
    *(uint64_t*)0x7fff001feff0 = v8155;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t576;
    *(uint8_t*)0x7fff001fefee = t577;
    *(uint8_t*)0x7fff001fefed = t578;
    *(uint8_t*)0x7fff001fefec = t579;
    *(uint8_t*)0x7fff001fefeb = t580;
    *(uint8_t*)0x7fff001fefea = t581;
    *(uint8_t*)0x7fff001fefe9 = t582;
    *(uint64_t*)0x7fff001fefe8 = v8163;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t583;
    *(uint8_t*)0x7fff001fefe6 = t584;
    *(uint8_t*)0x7fff001fefe5 = t585;
    *(uint8_t*)0x7fff001fefe4 = t586;
    *(uint8_t*)0x7fff001fefe3 = t587;
    *(uint8_t*)0x7fff001fefe2 = t588;
    *(uint8_t*)0x7fff001fefe1 = t589;
    *(uint64_t*)0x7fff001fefe0 = v8195;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t590;
    *(uint8_t*)0x7fff001fefde = t591;
    *(uint8_t*)0x7fff001fefdd = t592;
    *(uint8_t*)0x7fff001fefdc = t593;
    *(uint8_t*)0x7fff001fefdb = t594;
    *(uint8_t*)0x7fff001fefda = t595;
    *(uint8_t*)0x7fff001fefd9 = t596;
    *(uint64_t*)0x7fff001fefd8 = v8193;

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
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;
```
