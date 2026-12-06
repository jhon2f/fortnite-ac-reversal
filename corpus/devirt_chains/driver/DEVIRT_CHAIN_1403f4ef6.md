# Devirtualized pseudocode — chain driver_1403f4ef6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f4ef6` |
| seed | `0xd9dfddddf8fa58f7` |
| insns_emulated | `3485` |
| expected_insns | `929` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xfe35733f51df84fb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 880 |
| raw mem_writes | 6118 |
| stmts after lifting | 2094 |
| constant-only writes before fold | 1192 |
| constant-only writes after fold  | 1192 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xfe35733f51df717f
   rcx = 0x1403374a0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xfe35733f51df84fd
```

## CSE common sub-expressions

```
    t1 = (v3944 - v3957)
    t2 = (v4017 + v3977)
    t3 = (v3900 * v2051)
    t4 = (v4639 ^ v4637)
    t5 = (v4641 * v4637)
    t6 = (v4652 >> 0x3c)
    t7 = (v4661 >> 0x20)
    t8 = (v4663 >> (zext<64>(extract<7:0>(v4654)) & 0x3f))
    t9 = (v4679 ^ v4677)
   t10 = (v4681 * v4677)
   t11 = (v4692 >> 0x3c)
   t12 = (v4701 >> 0x20)
   t13 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
   t14 = (v4670 ^ v4648)
   t15 = (v4717 * v4637)
   t16 = (v4710 ^ v4688)
   t17 = (v4728 * v4677)
   t18 = (v4724 ^ v4735)
   t19 = (v4746 ^ v4739)
   t20 = (v4757 ^ v4755)
   t21 = (v4759 * v4755)
   t22 = (v4770 >> 0x3c)
   t23 = (v4779 >> 0x20)
   t24 = (v4781 >> (zext<64>(extract<7:0>(v4772)) & 0x3f))
   t25 = (v4788 ^ v4766)
   t26 = (v4795 * v4755)
   t27 = (v4802 ^ v4735)
   t28 = (v4813 ^ v4806)
   t29 = (v4815 | v4748)
   t30 = concat(extract<63:8>(v4766), ((v4865 == 1) ? 0x1 : 0x0))
   t31 = (v4871 ^ v4869)
   t32 = (v4873 * v4869)
   t33 = (v4884 >> 0x3c)
   t34 = (v4893 >> 0x20)
   t35 = (v4895 >> (zext<64>(extract<7:0>(v4886)) & 0x3f))
   t36 = (v4902 ^ v4880)
   t37 = (v4909 * v4869)
   t38 = concat(0x0, (0x1 & ((v4865 == 1) ? 0x1 : 0x0)))
   t39 = (v4916 ^ v4735)
   t40 = concat(0x0, ((v4942 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v4949)
   t42 = zext<?>(v4952)
   t43 = (v4434 ^ v4973)
   t44 = (v4975 * v4973)
   t45 = (v4986 >> 0x3c)
   t46 = (v4995 >> 0x20)
   t47 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
   t48 = (v5004 ^ v4982)
   t49 = (v5011 * v4973)
   t50 = (v5018 ^ v4735)
   t51 = (v5022 - v5029)
   t52 = (v5050 + v5042)
   t53 = (v5052 * v4960)
   t54 = (v4856 + v5064)
   t55 = (v5088 + v4629)
   t56 = (v5098 - v5096)
   t57 = (v5144 - v5136)
   t58 = (v5160 ^ v5156)
   t59 = (v5162 * v5156)
   t60 = (v5173 >> 0x3c)
   t61 = (v5182 >> 0x20)
   t62 = (v5184 >> (zext<64>(extract<7:0>(v5175)) & 0x3f))
   t63 = (v5191 ^ v5169)
   t64 = (v5207 ^ v5205)
   t65 = (v5209 * v5205)
   t66 = (v5220 >> 0x3c)
   t67 = (v5229 >> 0x20)
   t68 = (v5231 >> (zext<64>(extract<7:0>(v5222)) & 0x3f))
   t69 = (v5198 * v5156)
   t70 = (v5238 ^ v5216)
   t71 = (v5249 * v5205)
   t72 = (v5245 ^ v5256)
   t73 = (v5269 ^ v5267)
   t74 = (v5271 * v5267)
   t75 = (v5282 >> 0x3c)
   t76 = (v5291 >> 0x20)
   t77 = (v5293 >> (zext<64>(extract<7:0>(v5284)) & 0x3f))
   t78 = (v5307 ^ v5260)
   t79 = (v5300 ^ v5278)
   t80 = (v5316 * v5267)
   t81 = (v5323 ^ v5256)
   t82 = (v5334 ^ v5327)
   t83 = (v5336 | v5309)
   t84 = (v5352 ^ v5350)
   t85 = (v5354 * v5350)
   t86 = (v5365 >> 0x3c)
   t87 = (v5374 >> 0x20)
   t88 = (v5376 >> (zext<64>(extract<7:0>(v5367)) & 0x3f))
   t89 = (v5383 ^ v5361)
   t90 = (v5390 * v5350)
   t91 = (v5397 ^ v5256)
   t92 = (v5408 ^ v5401)
   t93 = (v5410 | v5343)
   t94 = concat(0x0, ((v5468 == 1) ? 0x1 : 0x0))
   t95 = (v5491 & v5489)
   t96 = (v5500 & v5489)
   t97 = (v4159 >> 0x24)
   t98 = zext<?>(v5533)
   t99 = (v5534 << 0x24)
  t100 = (v5542 | v5502)
  t101 = (v5558 ^ v5556)
  t102 = (v5560 * v5556)
  t103 = (v5571 >> 0x3c)
  t104 = (v5580 >> 0x20)
  t105 = (v5582 >> (zext<64>(extract<7:0>(v5573)) & 0x3f))
  t106 = (v5589 ^ v5567)
  t107 = (v5605 ^ v5603)
  t108 = (v5607 * v5603)
  t109 = (v5618 >> 0x3c)
  t110 = (v5627 >> 0x20)
  t111 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
  t112 = (v5596 * v5556)
  t113 = (v5636 ^ v5614)
  t114 = (v5647 * v5603)
  t115 = (v5654 ^ v5643)
  t116 = concat(0x0, ((v5680 == 1) ? 0x1 : 0x0))
  t117 = (v5686 ^ v5684)
  t118 = (v5688 * v5684)
  t119 = (v5699 >> 0x3c)
  t120 = (v5708 >> 0x20)
  t121 = (v5710 >> (zext<64>(extract<7:0>(v5701)) & 0x3f))
  t122 = zext<?>(v5724)
  t123 = (v5717 ^ v5695)
  t124 = (v5732 * v5684)
  t125 = (v5739 ^ v5643)
  t126 = concat(0x0, ((v5765 == 1) ? 0x1 : 0x0))
  t127 = (v5771 ^ v5769)
  t128 = (v5773 * v5769)
  t129 = (v5784 >> 0x3c)
  t130 = (v5793 >> 0x20)
  t131 = (v5795 >> (zext<64>(extract<7:0>(v5786)) & 0x3f))
  t132 = (v5802 ^ v5780)
  t133 = (v5809 * v5769)
  t134 = (v5816 ^ v5643)
  t135 = concat(0x0, ((v5842 == 1) ? 0x1 : 0x0))
  t136 = zext<?>(v5846)
  t137 = zext<?>(v5854)
  t138 = (v5549 ^ v5862)
  t139 = (v5864 * v5862)
  t140 = (v5875 >> 0x3c)
  t141 = (v5884 >> 0x20)
  t142 = (v5886 >> (zext<64>(extract<7:0>(v5877)) & 0x3f))
  t143 = zext<?>(v5900)
  t144 = (v5893 ^ v5871)
  t145 = (v5926 * v5862)
  t146 = (v5933 ^ v5643)
  t147 = (v5944 + v5029)
  t148 = (v6098 + v5937)
  t149 = (v5937 - v5946)
  t150 = (v6153 + v6145)
  t151 = (v5974 + v5088)
  t152 = (v6187 + v6179)
  t153 = (v6263 & v4395)
  t154 = (v6346 - v6339)
  t155 = (v6376 - v6360)
  t156 = (v6233 + v6386)
  t157 = (v6348 - v6408)
  t158 = -(v6360)
  t159 = (v6360 + v6404)
  t160 = (v6426 - v6404)
  t161 = (v6463 | v6470)
  t162 = (v6555 * v6470)
  t163 = (v6587 * v6580)
  t164 = (v6434 + v6589)
  t165 = (v6442 - v6589)
  t166 = (v6416 - v6589)
  t167 = (v6721 >> 0x16)
  t168 = (v6744 - v6723)
  t169 = (v6746 * v6754)
  t170 = (v6772 + v6723)
  t171 = (v6827 * v6580)
  t172 = (v6891 - v6835)
  t173 = (v6899 - v6835)
  t174 = (v6907 + v6835)
  t175 = (v6986 - v6723)
  t176 = (v6988 * v6996)
  t177 = (v6998 + v6723)
  t178 = (v7032 | v6472)
  t179 = (v7053 * v7046)
  t180 = (v7059 + v7055)
  t181 = (v7061 * v4408)
  t182 = (v7086 * v7088)
  t183 = (v7102 * v7100)
  t184 = (v7104 + v7090)
  t185 = (v7096 * v7084)
  t186 = (v7120 * v7088)
  t187 = (v7122 + v7116)
  t188 = (v7088 * v7100)
  t189 = (v7138 + v7116)
  t190 = (v7166 * v7158)
  t191 = (v7173 + v7150)
  t192 = (v7196 - v6699)
  t193 = (v7206 + v7198)
  t194 = (v7208 * v6996)
  t195 = (v7222 + v7216)
  t196 = (v6545 - v7317)
  t197 = (v7327 + v7319)
  t198 = (v7349 + v7341)
  t199 = (v7371 + v7363)
  t200 = (v7393 + v7317)
  t201 = (v7433 + v7425)
  t202 = (v7435 + v6201)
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
  t287 = extract<63:56>(v3944)
  t288 = extract<55:48>(v3944)
  t289 = extract<47:40>(v3944)
  t290 = extract<39:32>(v3944)
  t291 = extract<31:24>(v3944)
  t292 = extract<23:16>(v3944)
  t293 = extract<15:8>(v3944)
  t294 = extract<63:56>(v4382)
  t295 = extract<55:48>(v4382)
  t296 = extract<47:40>(v4382)
  t297 = extract<39:32>(v4382)
  t298 = extract<31:24>(v4382)
  t299 = extract<23:16>(v4382)
  t300 = extract<15:8>(v4382)
  t301 = extract<63:56>(v4395)
  t302 = extract<55:48>(v4395)
  t303 = extract<47:40>(v4395)
  t304 = extract<39:32>(v4395)
  t305 = extract<31:24>(v4395)
  t306 = extract<23:16>(v4395)
  t307 = extract<15:8>(v4395)
  t308 = extract<63:56>(v4408)
  t309 = extract<55:48>(v4408)
  t310 = extract<47:40>(v4408)
  t311 = extract<39:32>(v4408)
  t312 = extract<31:24>(v4408)
  t313 = extract<23:16>(v4408)
  t314 = extract<15:8>(v4408)
  t315 = extract<63:56>(v4421)
  t316 = extract<55:48>(v4421)
  t317 = extract<47:40>(v4421)
  t318 = extract<39:32>(v4421)
  t319 = extract<31:24>(v4421)
  t320 = extract<23:16>(v4421)
  t321 = extract<15:8>(v4421)
  t322 = extract<63:56>(v4436)
  t323 = extract<55:48>(v4436)
  t324 = extract<47:40>(v4436)
  t325 = extract<39:32>(v4436)
  t326 = extract<31:24>(v4436)
  t327 = extract<23:16>(v4436)
  t328 = extract<15:8>(v4436)
  t329 = (v4927 - v4934)
  t330 = (0x1 & ((v4865 == 1) ? 0x1 : 0x0))
  t331 = zext<?>(v4948)
  t332 = (extract<31:0>(v4946) & v4949)
  t333 = extract<63:56>(v4953)
  t334 = extract<55:48>(v4953)
  t335 = extract<47:40>(v4953)
  t336 = extract<39:32>(v4953)
  t337 = extract<31:24>(v4952)
  t338 = extract<23:16>(v4952)
  t339 = extract<15:8>(v4952)
  t340 = extract<63:56>(v5060)
  t341 = extract<55:48>(v5060)
  t342 = extract<47:40>(v5060)
  t343 = extract<39:32>(v5060)
  t344 = extract<31:24>(v5060)
  t345 = extract<23:16>(v5060)
  t346 = extract<15:8>(v5060)
  t347 = extract<31:0>(v5518)
  t348 = (v5658 - v5665)
  t349 = (extract<31:0>(v5682) & 0x309c663)
  t350 = (v5743 - v5750)
  t351 = (v5820 - v5827)
  t352 = (extract<31:0>(v5844) & extract<31:0>(v5767))
  t353 = (v5846 & v5724)
  t354 = (extract<31:0>(v5487) | v5854)
  t355 = extract<63:56>(v6106)
  t356 = extract<55:48>(v6106)
  t357 = extract<47:40>(v6106)
  t358 = extract<39:32>(v6106)
  t359 = extract<31:24>(v6106)
  t360 = extract<23:16>(v6106)
  t361 = extract<15:8>(v6106)
  t362 = extract<63:56>(v6201)
  t363 = extract<55:48>(v6201)
  t364 = extract<47:40>(v6201)
  t365 = extract<39:32>(v6201)
  t366 = extract<31:24>(v6201)
  t367 = extract<23:16>(v6201)
  t368 = extract<15:8>(v6201)
  t369 = extract<63:56>(v6563)
  t370 = extract<55:48>(v6563)
  t371 = extract<47:40>(v6563)
  t372 = extract<39:32>(v6563)
  t373 = extract<31:24>(v6563)
  t374 = extract<23:16>(v6563)
  t375 = extract<15:8>(v6563)
  t376 = extract<63:56>(v6655)
  t377 = extract<55:48>(v6655)
  t378 = extract<47:40>(v6655)
  t379 = extract<39:32>(v6655)
  t380 = extract<31:24>(v6655)
  t381 = extract<23:16>(v6655)
  t382 = extract<15:8>(v6655)
  t383 = extract<63:56>(v6645)
  t384 = extract<55:48>(v6645)
  t385 = extract<47:40>(v6645)
  t386 = extract<39:32>(v6645)
  t387 = extract<31:24>(v6645)
  t388 = extract<23:16>(v6645)
  t389 = extract<15:8>(v6645)
  t390 = extract<63:56>(v6754)
  t391 = extract<55:48>(v6754)
  t392 = extract<47:40>(v6754)
  t393 = extract<39:32>(v6754)
  t394 = extract<31:24>(v6754)
  t395 = extract<23:16>(v6754)
  t396 = extract<15:8>(v6754)
  t397 = extract<63:56>(v6776)
  t398 = extract<55:48>(v6776)
  t399 = extract<47:40>(v6776)
  t400 = extract<39:32>(v6776)
  t401 = extract<31:24>(v6776)
  t402 = extract<23:16>(v6776)
  t403 = extract<15:8>(v6776)
  t404 = extract<63:56>(v6967)
  t405 = extract<55:48>(v6967)
  t406 = extract<47:40>(v6967)
  t407 = extract<39:32>(v6967)
  t408 = extract<31:24>(v6967)
  t409 = extract<23:16>(v6967)
  t410 = extract<15:8>(v6967)
  t411 = extract<63:56>(v7002)
  t412 = extract<55:48>(v7002)
  t413 = extract<47:40>(v7002)
  t414 = extract<39:32>(v7002)
  t415 = extract<31:24>(v7002)
  t416 = extract<23:16>(v7002)
  t417 = extract<15:8>(v7002)
  t418 = extract<63:56>(v7069)
  t419 = extract<55:48>(v7069)
  t420 = extract<47:40>(v7069)
  t421 = extract<39:32>(v7069)
  t422 = extract<31:24>(v7069)
  t423 = extract<23:16>(v7069)
  t424 = extract<15:8>(v7069)
  t425 = extract<63:56>(v7177)
  t426 = extract<55:48>(v7177)
  t427 = extract<47:40>(v7177)
  t428 = extract<39:32>(v7177)
  t429 = extract<31:24>(v7177)
  t430 = extract<23:16>(v7177)
  t431 = extract<15:8>(v7177)
  t432 = extract<63:56>(v7230)
  t433 = extract<55:48>(v7230)
  t434 = extract<47:40>(v7230)
  t435 = extract<39:32>(v7230)
  t436 = extract<31:24>(v7230)
  t437 = extract<23:16>(v7230)
  t438 = extract<15:8>(v7230)
  t439 = extract<7:0>(v7511)
  t440 = (0x2 * extract<7:0>(v7511))
  t441 = (0x3 * extract<7:0>(v7511))
  t442 = (0x4 * extract<7:0>(v7511))
  t443 = (0x5 * extract<7:0>(v7511))
  t444 = (0x6 * extract<7:0>(v7511))
  t445 = (0x7 * extract<7:0>(v7511))
  t446 = (0x8 * extract<7:0>(v7511))
  t447 = (0x9 * extract<7:0>(v7511))
  t448 = (0xa * extract<7:0>(v7511))
  t449 = (0xb * extract<7:0>(v7511))
  t450 = (0xc * extract<7:0>(v7511))
  t451 = (0xd * extract<7:0>(v7511))
  t452 = (0xe * extract<7:0>(v7511))
  t453 = (0xf * extract<7:0>(v7511))
  t454 = (0x10 * extract<7:0>(v7511))
  t455 = (0x11 * extract<7:0>(v7511))
  t456 = (0x12 * extract<7:0>(v7511))
  t457 = (0x13 * extract<7:0>(v7511))
  t458 = (0x14 * extract<7:0>(v7511))
  t459 = (0x15 * extract<7:0>(v7511))
  t460 = (0x16 * extract<7:0>(v7511))
  t461 = (0x17 * extract<7:0>(v7511))
  t462 = (0x18 * extract<7:0>(v7511))
  t463 = (0x19 * extract<7:0>(v7511))
  t464 = (0x1a * extract<7:0>(v7511))
  t465 = (0x1b * extract<7:0>(v7511))
  t466 = (0x1c * extract<7:0>(v7511))
  t467 = (0x1d * extract<7:0>(v7511))
  t468 = (0x1e * extract<7:0>(v7511))
  t469 = (0x1f * extract<7:0>(v7511))
  t470 = (0x20 * extract<7:0>(v7511))
  t471 = (0x21 * extract<7:0>(v7511))
  t472 = (0x22 * extract<7:0>(v7511))
  t473 = (0x23 * extract<7:0>(v7511))
  t474 = (0x24 * extract<7:0>(v7511))
  t475 = (0x25 * extract<7:0>(v7511))
  t476 = (0x26 * extract<7:0>(v7511))
  t477 = (0x27 * extract<7:0>(v7511))
  t478 = (0x28 * extract<7:0>(v7511))
  t479 = (0x29 * extract<7:0>(v7511))
  t480 = (0x2a * extract<7:0>(v7511))
  t481 = (0x2b * extract<7:0>(v7511))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14183b32d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14056ba5a: mov rbp, rsp
    rbp = v2796;

    // 0x14056ba64: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14056ba6c: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14056ba74: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2757;

    // 0x14056bab1: mov rdi, r14
    rdi = v2861;

    // 0x14056bab4: xor rdi, rsi
    rdi = v2863;

    // 0x14056babb: mov rcx, rdi
    rcx = v2874;

    // 0x14056bac2: mov r11, rdi
    r11 = v2874;

    // 0x14056bad9: mov r8, r14
    r8 = v2861;

    // 0x14056badc: xor r8, rdi
    r8 = v2910;

    // 0x14056bae3: mov rcx, r8
    rcx = v2921;

    // 0x14056baea: mov r9, r8
    r9 = v2921;

    // 0x14056bb25: mov r8, r14
    r8 = v2861;

    // 0x14056bb28: xor r8, rsi
    r8 = v3001;

    // 0x14056bb2f: mov rcx, r8
    rcx = v3012;

    // 0x14056bb36: mov r9, r8
    r9 = v3012;

    // 0x14056bb63: or rcx, rdi
    rcx = v2981;

    // 0x14056bb74: mov r8, r14
    r8 = v2861;

    // 0x14056bb77: xor r8, rdi
    r8 = v3104;

    // 0x14056bb7e: mov rcx, r8
    rcx = v3115;

    // 0x14056bb85: mov r9, r8
    r9 = v3115;

    // 0x14056bbc4: imul rax, rcx
    rax = v2853;

    // 0x14056bbff: imul rdx, rsi
    rdx = v3275;

    // 0x14056bc03: mov rdi, r15
    rdi = v2824;

    // 0x14056bc28: mov r8, rsi
    r8 = v3338;

    // 0x14056bc43: mov rcx, r10
    rcx = v2820;

    // 0x14056bc54: mov rax, rcx
    rax = v3392;

    // 0x14056bc5a: mov rsi, rax
    rsi = v3403;

    // 0x14056bc64: add rcx, rdx
    rcx = v3404;

    // 0x14056bc85: mov r10, rdx
    r10 = v3438;

    // 0x14056bc95: add rax, rsi
    rax = v3408;

    // 0x14056bcc4: mov rcx, rax
    rcx = v3453;

    // 0x14056bccb: mov rbx, rax
    rbx = v3453;

    // 0x14056bd0e: mov rdx, rax
    rdx = v3453;

    // 0x14056bd79: mov r12, qword ptr [rbp - 0x98]
    r12 = v2673;

    // 0x14056bd80: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14056bd8f: mov rax, rdx
    rax = v3806;

    // 0x14056bdaf: imul rcx, qword ptr [rbp - 8]
    rcx = v3859;

    // 0x14056bde3: mov r9, rcx
    r9 = v3924;

    // 0x14056bded: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x14056bdfd: sub rdx, rdi
    rdx = t1;

    // 0x14056be0a: mov r10, rdi
    r10 = v3969;

    // 0x14056be17: xor r14, rdi
    r14 = v3979;

    // 0x14056be1e: mov rcx, r14
    rcx = v3988;

    // 0x14056be25: mov r8, r14
    r8 = v3988;

    // 0x14056be2f: imul rdx, r9
    rdx = v3959;

    // 0x14056be33: add rdx, r10
    rdx = t2;

    // 0x14056be57: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2820;

    // 0x14056be5b: mov r8, rbx
    r8 = v4059;

    // 0x14056be5e: xor r8, rdi
    r8 = v4057;

    // 0x14056be65: mov rcx, r8
    rcx = v4070;

    // 0x14056be6c: mov r9, r8
    r9 = v4070;

    // 0x14056be83: mov r11, rbx
    r11 = v4059;

    // 0x14056be86: mov r14, rbx
    r14 = v4059;

    // 0x14056be89: xor r11, r8
    r11 = v4106;

    // 0x14056be90: mov rcx, r11
    rcx = v4119;

    // 0x14056be97: mov rbx, r11
    rbx = v4119;

    // 0x14056bea8: imul rax, qword ptr [r12 + 0xe8]
    rax = t3;

    // 0x14056bebe: imul r10, qword ptr [rbp - 0x88]
    r10 = v4049;

    // 0x14056beec: mov r11, r14
    r11 = v4110;

    // 0x14056beef: xor r11, r8
    r11 = v4222;

    // 0x14056bef6: mov rcx, r11
    rcx = v4233;

    // 0x14056befd: mov rbx, r11
    rbx = v4233;

    // 0x14056bf3e: mov r11, r14
    r11 = v4110;

    // 0x14056bf41: mov r13, r14
    r13 = v4110;

    // 0x14056bf44: xor r11, r8
    r11 = v4325;

    // 0x14056bf4b: mov rcx, r11
    rcx = v4338;

    // 0x14056bf52: mov r14, r11
    r14 = v4338;

    // 0x14056bf5c: mov rcx, r12
    rcx = v3824;

    // 0x14056bf5f: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x14056bf67: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x14056bf73: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x14056bf7f: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x14056bf8e: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x14056bf9d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x14056bfa5: mov r12, qword ptr [r12 + 0x170]
    r12 = v2049;

    // 0x14056bfb4: mov r12, qword ptr [rcx + 0x198]
    r12 = v2729;

    // 0x14056bfc2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3291;

    // 0x14056bff8: mov rdx, rcx
    rdx = v4527;

    // 0x14056c009: mov r11, r13
    r11 = v4329;

    // 0x14056c00c: xor r11, rsi
    r11 = v4547;

    // 0x14056c013: mov rcx, r11
    rcx = v4558;

    // 0x14056c01a: mov r13, r11
    r13 = v4558;

    // 0x14056c02e: mov rcx, r13
    rcx = v4598;

    // 0x14056c045: add r9, r10
    r9 = v4182;

    // 0x14056c052: mov rbx, rdi
    rbx = v4434;

    // 0x14056c055: xor rbx, r11
    rbx = t4;

    // 0x14056c058: imul rbx, r11
    rbx = t5;

    // 0x14056c05c: mov rcx, rbx
    rcx = v4648;

    // 0x14056c05f: shr rcx, 0x3c
    rcx = t6;

    // 0x14056c063: mov r10, rbx
    r10 = v4648;

    // 0x14056c066: shr r10, 0x20
    r10 = t7;

    // 0x14056c06a: shr r10, cl
    r10 = t8;

    // 0x14056c077: mov r15, rdi
    r15 = v4434;

    // 0x14056c07a: xor r15, r14
    r15 = t9;

    // 0x14056c07d: imul r15, r14
    r15 = t10;

    // 0x14056c081: mov rcx, r15
    rcx = v4688;

    // 0x14056c084: shr rcx, 0x3c
    rcx = t11;

    // 0x14056c088: mov rsi, r15
    rsi = v4688;

    // 0x14056c08b: shr rsi, 0x20
    rsi = t12;

    // 0x14056c08f: shr rsi, cl
    rsi = t13;

    // 0x14056c092: xor r10, rbx
    r10 = t14;

    // 0x14056c095: imul r10, r11
    r10 = t15;

    // 0x14056c099: xor rsi, r15
    rsi = t16;

    // 0x14056c09c: imul rsi, r14
    rsi = t17;

    // 0x14056c0a0: xor r10, rsi
    r10 = t18;

    // 0x14056c0ad: xor r11, r10
    r11 = t19;

    // 0x14056c0ba: mov rbx, rdi
    rbx = v4434;

    // 0x14056c0bd: xor rbx, r10
    rbx = t20;

    // 0x14056c0c0: imul rbx, r10
    rbx = t21;

    // 0x14056c0c4: mov rcx, rbx
    rcx = v4766;

    // 0x14056c0c7: shr rcx, 0x3c
    rcx = t22;

    // 0x14056c0cb: mov r14, rbx
    r14 = v4766;

    // 0x14056c0ce: shr r14, 0x20
    r14 = t23;

    // 0x14056c0d2: shr r14, cl
    r14 = t24;

    // 0x14056c0d5: xor r14, rbx
    r14 = t25;

    // 0x14056c0d8: imul r14, r10
    r14 = t26;

    // 0x14056c0dc: xor r14, rsi
    r14 = t27;

    // 0x14056c0e9: xor rcx, r14
    rcx = t28;

    // 0x14056c0ec: mov r8, qword ptr [rbp - 0x38]
    r8 = v2822;

    // 0x14056c0f3: mov rdx, qword ptr [rbp - 8]
    rdx = v3235;

    // 0x14056c10e: imul r15, r10
    r15 = v4848;

    // 0x14056c112: or rcx, r11
    rcx = t29;

    // 0x14056c115: sete bl
    rbx = t30;

    // 0x14056c122: mov r11, rdi
    r11 = v4434;

    // 0x14056c125: xor r11, r10
    r11 = t31;

    // 0x14056c128: imul r11, r10
    r11 = t32;

    // 0x14056c12c: mov rcx, r11
    rcx = v4880;

    // 0x14056c12f: shr rcx, 0x3c
    rcx = t33;

    // 0x14056c133: mov r14, r11
    r14 = v4880;

    // 0x14056c136: shr r14, 0x20
    r14 = t34;

    // 0x14056c13a: shr r14, cl
    r14 = t35;

    // 0x14056c13d: xor r14, r11
    r14 = t36;

    // 0x14056c140: imul r14, r10
    r14 = t37;

    // 0x14056c144: and dl, bl
    rdx = t38;

    // 0x14056c146: xor r14, rsi
    r14 = t39;

    // 0x14056c15c: sete r10b
    r10 = t40;

    // 0x14056c160: movzx ecx, dl
    rcx = t41;

    // 0x14056c163: and r10d, ecx
    r10 = t42;

    // 0x14056c166: mov rdx, r10
    rdx = v4953;

    // 0x14056c17a: xor rdi, r10
    rdi = t43;

    // 0x14056c17d: imul rdi, r10
    rdi = t44;

    // 0x14056c181: mov rcx, rdi
    rcx = v4982;

    // 0x14056c184: shr rcx, 0x3c
    rcx = t45;

    // 0x14056c188: mov r11, rdi
    r11 = v4982;

    // 0x14056c18b: shr r11, 0x20
    r11 = t46;

    // 0x14056c18f: shr r11, cl
    r11 = t47;

    // 0x14056c192: xor r11, rdi
    r11 = t48;

    // 0x14056c195: imul r11, r10
    r11 = t49;

    // 0x14056c199: xor r11, rsi
    r11 = t50;

    // 0x14056c1a4: sub r11, rcx
    r11 = t51;

    // 0x14056c1b1: add rcx, r11
    rcx = t52;

    // 0x14056c1b4: imul rcx, rdx
    rcx = t53;

    // 0x14056c1b8: mov rsi, rcx
    rsi = v5060;

    // 0x14056c1bf: mov r12, qword ptr [rbp - 0x18]
    r12 = v3338;

    // 0x14056c1c9: add r15, rsi
    r15 = t54;

    // 0x14056c1cc: lea rsi, [r15 + r9]
    rsi = t55;

    // 0x14056c1da: sub rdi, rsi
    rdi = t56;

    // 0x14056c1ef: add rsi, rdi
    rsi = v5096;

    // 0x14056c1fc: sub rcx, rsi
    rcx = t57;

    // 0x14056c1ff: mov r8, rcx
    r8 = v5146;

    // 0x14056c20c: mov r14, qword ptr [rbp - 0x30]
    r14 = v3944;

    // 0x14056c210: mov rsi, r14
    rsi = v5158;

    // 0x14056c213: xor rsi, r10
    rsi = t58;

    // 0x14056c216: imul rsi, r10
    rsi = t59;

    // 0x14056c21a: mov rcx, rsi
    rcx = v5169;

    // 0x14056c21d: shr rcx, 0x3c
    rcx = t60;

    // 0x14056c221: mov rdi, rsi
    rdi = v5169;

    // 0x14056c224: shr rdi, 0x20
    rdi = t61;

    // 0x14056c228: shr rdi, cl
    rdi = t62;

    // 0x14056c22b: xor rdi, rsi
    rdi = t63;

    // 0x14056c238: mov rbx, r14
    rbx = v5158;

    // 0x14056c23b: xor rbx, r11
    rbx = t64;

    // 0x14056c23e: imul rbx, r11
    rbx = t65;

    // 0x14056c242: mov rcx, rbx
    rcx = v5216;

    // 0x14056c245: shr rcx, 0x3c
    rcx = t66;

    // 0x14056c249: mov rsi, rbx
    rsi = v5216;

    // 0x14056c24c: shr rsi, 0x20
    rsi = t67;

    // 0x14056c250: shr rsi, cl
    rsi = t68;

    // 0x14056c253: imul rdi, r10
    rdi = t69;

    // 0x14056c257: xor rsi, rbx
    rsi = t70;

    // 0x14056c25a: imul rsi, r11
    rsi = t71;

    // 0x14056c25e: xor rdi, rsi
    rdi = t72;

    // 0x14056c26b: mov r11, r14
    r11 = v5158;

    // 0x14056c26e: xor r11, r10
    r11 = t73;

    // 0x14056c271: imul r11, r10
    r11 = t74;

    // 0x14056c275: mov rcx, r11
    rcx = v5278;

    // 0x14056c278: shr rcx, 0x3c
    rcx = t75;

    // 0x14056c27c: mov rbx, r11
    rbx = v5278;

    // 0x14056c27f: shr rbx, 0x20
    rbx = t76;

    // 0x14056c283: shr rbx, cl
    rbx = t77;

    // 0x14056c290: xor rcx, rdi
    rcx = t78;

    // 0x14056c293: xor rbx, r11
    rbx = t79;

    // 0x14056c296: imul rbx, r10
    rbx = t80;

    // 0x14056c29a: xor rbx, rsi
    rbx = t81;

    // 0x14056c2a7: xor rdi, rbx
    rdi = t82;

    // 0x14056c2aa: or rdi, rcx
    rdi = t83;

    // 0x14056c2b7: mov r11, r14
    r11 = v5158;

    // 0x14056c2ba: xor r11, r10
    r11 = t84;

    // 0x14056c2bd: imul r11, r10
    r11 = t85;

    // 0x14056c2c1: mov rcx, r11
    rcx = v5361;

    // 0x14056c2c4: shr rcx, 0x3c
    rcx = t86;

    // 0x14056c2c8: mov rbx, r11
    rbx = v5361;

    // 0x14056c2cb: shr rbx, 0x20
    rbx = t87;

    // 0x14056c2cf: shr rbx, cl
    rbx = t88;

    // 0x14056c2d2: xor rbx, r11
    rbx = t89;

    // 0x14056c2d5: imul rbx, r10
    rbx = t90;

    // 0x14056c2d9: xor rbx, rsi
    rbx = t91;

    // 0x14056c2e6: xor rcx, rbx
    rcx = t92;

    // 0x14056c305: or rcx, rdi
    rcx = t93;

    // 0x14056c30f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4167;

    // 0x14056c31b: sete r8b
    r8 = t94;

    // 0x14056c329: mov rdx, rax
    rdx = v4159;

    // 0x14056c32c: and rdx, rcx
    rdx = t95;

    // 0x14056c32f: lea rsi, [rax + rdi]
    rsi = v4159;

    // 0x14056c333: and rsi, rcx
    rsi = t96;

    // 0x14056c336: mov rcx, rdi
    rcx = v5474;

    // 0x14056c33d: shr rax, 0x24
    rax = t97;

    // 0x14056c344: adc eax, ecx
    rax = t98;

    // 0x14056c346: shl rax, 0x24
    rax = t99;

    // 0x14056c34a: or rax, rsi
    rax = t100;

    // 0x14056c357: mov rdi, rax
    rdi = v5549;

    // 0x14056c35a: xor rdi, rdx
    rdi = t101;

    // 0x14056c35d: imul rdi, rdx
    rdi = t102;

    // 0x14056c361: mov rcx, rdi
    rcx = v5567;

    // 0x14056c364: shr rcx, 0x3c
    rcx = t103;

    // 0x14056c368: mov rsi, rdi
    rsi = v5567;

    // 0x14056c36b: shr rsi, 0x20
    rsi = t104;

    // 0x14056c36f: shr rsi, cl
    rsi = t105;

    // 0x14056c372: xor rsi, rdi
    rsi = t106;

    // 0x14056c37f: mov r10, rax
    r10 = v5549;

    // 0x14056c382: xor r10, rdi
    r10 = t107;

    // 0x14056c385: imul r10, rdi
    r10 = t108;

    // 0x14056c389: mov rcx, r10
    rcx = v5614;

    // 0x14056c38c: shr rcx, 0x3c
    rcx = t109;

    // 0x14056c390: mov r11, r10
    r11 = v5614;

    // 0x14056c393: shr r11, 0x20
    r11 = t110;

    // 0x14056c397: shr r11, cl
    r11 = t111;

    // 0x14056c39a: imul rsi, rdx
    rsi = t112;

    // 0x14056c39e: xor r11, r10
    r11 = t113;

    // 0x14056c3a1: imul r11, rdi
    r11 = t114;

    // 0x14056c3a5: xor r11, rsi
    r11 = t115;

    // 0x14056c3b7: sete dl
    rdx = t116;

    // 0x14056c3c4: mov r10, rax
    r10 = v5549;

    // 0x14056c3c7: xor r10, rdi
    r10 = t117;

    // 0x14056c3ca: imul r10, rdi
    r10 = t118;

    // 0x14056c3ce: mov rcx, r10
    rcx = v5695;

    // 0x14056c3d1: shr rcx, 0x3c
    rcx = t119;

    // 0x14056c3d5: mov r11, r10
    r11 = v5695;

    // 0x14056c3d8: shr r11, 0x20
    r11 = t120;

    // 0x14056c3dc: shr r11, cl
    r11 = t121;

    // 0x14056c3df: and edx, r14d
    rdx = t122;

    // 0x14056c3e2: xor r11, r10
    r11 = t123;

    // 0x14056c3e5: imul r11, rdi
    r11 = t124;

    // 0x14056c3e9: xor r11, rsi
    r11 = t125;

    // 0x14056c3fb: sete dil
    rdi = t126;

    // 0x14056c409: mov r11, rax
    r11 = v5549;

    // 0x14056c40c: xor r11, r10
    r11 = t127;

    // 0x14056c40f: imul r11, r10
    r11 = t128;

    // 0x14056c413: mov rcx, r11
    rcx = v5780;

    // 0x14056c416: shr rcx, 0x3c
    rcx = t129;

    // 0x14056c41a: mov r14, r11
    r14 = v5780;

    // 0x14056c41d: shr r14, 0x20
    r14 = t130;

    // 0x14056c421: shr r14, cl
    r14 = t131;

    // 0x14056c424: xor r14, r11
    r14 = t132;

    // 0x14056c427: imul r14, r10
    r14 = t133;

    // 0x14056c42b: xor r14, rsi
    r14 = t134;

    // 0x14056c43d: sete bl
    rbx = t135;

    // 0x14056c440: and ebx, edi
    rbx = t136;

    // 0x14056c442: and ebx, edx
    rbx = t137;

    // 0x14056c44e: xor rax, rdi
    rax = t138;

    // 0x14056c451: imul rax, rdi
    rax = t139;

    // 0x14056c455: mov rcx, rax
    rcx = v5871;

    // 0x14056c458: shr rcx, 0x3c
    rcx = t140;

    // 0x14056c45c: mov rdx, rax
    rdx = v5871;

    // 0x14056c45f: shr rdx, 0x20
    rdx = t141;

    // 0x14056c463: shr rdx, cl
    rdx = t142;

    // 0x14056c466: or r8d, ebx
    r8 = t143;

    // 0x14056c470: xor rdx, rax
    rdx = t144;

    // 0x14056c473: imul rdx, rdi
    rdx = t145;

    // 0x14056c477: xor rdx, rsi
    rdx = t146;

    // 0x14056c47a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5060;

    // 0x14056c47e: add rcx, qword ptr [rbp - 0x50]
    rcx = t147;

    // 0x14056c48c: mov rax, qword ptr [rbp - 0x68]
    rax = v4369;

    // 0x14056c499: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4527;

    // 0x14056c4b6: sub rax, rdi
    rax = v5956;

    // 0x14056c4c6: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5108;

    // 0x14056c4d5: sub rax, rdi
    rax = v6020;

    // 0x14056c4f1: sub rax, rdi
    rax = v6055;

    // 0x14056c501: add rdi, rdx
    rdi = t148;

    // 0x14056c50b: sub rdx, rcx
    rdx = t149;

    // 0x14056c50e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5121;

    // 0x14056c512: sub rdx, rcx
    rdx = v6125;

    // 0x14056c515: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5441;

    // 0x14056c519: sub rdx, rdi
    rdx = v6135;

    // 0x14056c526: add rax, rdx
    rax = t150;

    // 0x14056c529: add r9, r15
    r9 = t151;

    // 0x14056c52c: add r9, rcx
    r9 = v6163;

    // 0x14056c52f: add r9, rdi
    r9 = v6171;

    // 0x14056c53c: add rcx, r9
    rcx = t152;

    // 0x14056c543: add rcx, rax
    rcx = v6189;

    // 0x14056c554: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2822;

    // 0x14056c586: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3075;

    // 0x14056c58a: or rdx, qword ptr [rbp - 0xa0]
    rdx = v3179;

    // 0x14056c591: or rdx, rsi
    rdx = v5982;

    // 0x14056c594: or rdx, qword ptr [rbp - 0xa8]
    rdx = v2988;

    // 0x14056c59b: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2820;

    // 0x14056c5b8: sub r13, r15
    r13 = v6315;

    // 0x14056c5bb: add r15, rcx
    r15 = v6263;

    // 0x14056c5be: and rcx, qword ptr [rbp - 0x78]
    rcx = t153;

    // 0x14056c5c2: mov r11, qword ptr [rbp - 0x30]
    r11 = v3944;

    // 0x14056c5c6: sub r11, rcx
    r11 = t154;

    // 0x14056c5cd: add rcx, rdx
    rcx = v6339;

    // 0x14056c5da: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3196;

    // 0x14056c5e1: imul r14, rdi
    r14 = v6368;

    // 0x14056c5e5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3826;

    // 0x14056c5ec: sub rsi, rcx
    rsi = t155;

    // 0x14056c5ef: add rax, rsi
    rax = t156;

    // 0x14056c5f2: mov r12, qword ptr [rbp - 0xd0]
    r12 = v4828;

    // 0x14056c5f9: imul rax, r12
    rax = v6394;

    // 0x14056c5fd: add rdx, rax
    rdx = v6404;

    // 0x14056c600: sub r11, rdx
    r11 = t157;

    // 0x14056c603: mov r10, qword ptr [rbp - 0x10]
    r10 = v5474;

    // 0x14056c607: sub r10, rcx
    r10 = t158;

    // 0x14056c60a: add rcx, rax
    rcx = t159;

    // 0x14056c60d: sub r10, rax
    r10 = t160;

    // 0x14056c610: mov rsi, rbx
    rsi = v6038;

    // 0x14056c613: mov rdx, rbx
    rdx = v6038;

    // 0x14056c616: mov r8, qword ptr [rbp - 8]
    r8 = v5428;

    // 0x14056c61a: or rdx, r8
    rdx = v6454;

    // 0x14056c61d: or rdx, r12
    rdx = v6402;

    // 0x14056c620: mov r9, qword ptr [rbp - 0xc8]
    r9 = v4953;

    // 0x14056c627: or rdx, r9
    rdx = t161;

    // 0x14056c634: imul rax, rdi
    rax = v6479;

    // 0x14056c645: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4527;

    // 0x14056c651: sub rax, rbx
    rax = v6481;

    // 0x14056c661: imul rbx, r12
    rbx = v6522;

    // 0x14056c679: imul rbx, r9
    rbx = t162;

    // 0x14056c681: mov rbx, r9
    rbx = v6470;

    // 0x14056c684: or rbx, rsi
    rbx = v6578;

    // 0x14056c687: mov rsi, r11
    rsi = v6416;

    // 0x14056c68a: imul rsi, rbx
    rsi = t163;

    // 0x14056c68e: add rcx, rsi
    rcx = t164;

    // 0x14056c691: sub r10, rsi
    r10 = t165;

    // 0x14056c694: sub r11, rsi
    r11 = t166;

    // 0x14056c69b: add rcx, r10
    rcx = v6593;

    // 0x14056c69e: mov rsi, r11
    rsi = v6609;

    // 0x14056c6a1: sub rsi, r10
    rsi = v6629;

    // 0x14056c6a4: mov r9, qword ptr [rbp - 0x28]
    r9 = v5908;

    // 0x14056c6ac: add rsi, rcx
    rsi = v6621;

    // 0x14056c6af: mov r11, qword ptr [rbp - 0x98]
    r11 = v2673;

    // 0x14056c6b6: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6201;

    // 0x14056c6c1: mov r8, qword ptr [rbp - 0x40]
    r8 = v3075;

    // 0x14056c6c5: or r8, rdi
    r8 = v6495;

    // 0x14056c6c8: or r8, qword ptr [rbp - 0xa0]
    r8 = v3179;

    // 0x14056c6d9: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2822;

    // 0x14056c6e6: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4395;

    // 0x14056c6ea: shr rsi, cl
    rsi = t167;

    // 0x14056c6ed: or r8, rdx
    r8 = v6472;

    // 0x14056c6f0: or r8, qword ptr [rbp - 0xa8]
    r8 = v6730;

    // 0x14056c6f7: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4382;

    // 0x14056c6fe: sub rdi, rsi
    rdi = t168;

    // 0x14056c701: or r8, r9
    r8 = v6737;

    // 0x14056c708: imul rdi, r8
    rdi = t169;

    // 0x14056c70c: add rdi, rsi
    rdi = t170;

    // 0x14056c713: mov rcx, r13
    rcx = v6323;

    // 0x14056c71a: mov r8, qword ptr [rbp - 0x120]
    r8 = v3806;

    // 0x14056c724: imul r8, r12
    r8 = v6807;

    // 0x14056c72f: imul r13, rbx
    r13 = t171;

    // 0x14056c733: mov r9, qword ptr [rbp - 0x80]
    r9 = v2820;

    // 0x14056c737: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4449;

    // 0x14056c741: imul r9, qword ptr [rbp - 0x118]
    r9 = v6843;

    // 0x14056c768: add rdi, rcx
    rdi = v6797;

    // 0x14056c76b: add r12, rcx
    r12 = v6797;

    // 0x14056c777: sub rdi, r13
    rdi = t172;

    // 0x14056c77a: sub r12, r13
    r12 = t173;

    // 0x14056c77d: add r15, r13
    r15 = t174;

    // 0x14056c780: mov rbx, qword ptr [rbp - 8]
    rbx = v5428;

    // 0x14056c788: sub r12, rdi
    r12 = v6923;

    // 0x14056c78b: add r15, rdi
    r15 = v6931;

    // 0x14056c78e: mov r9, qword ptr [rbp - 0x28]
    r9 = v5908;

    // 0x14056c796: add r15, r12
    r15 = v6953;

    // 0x14056c7a0: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4395;

    // 0x14056c7a4: sub rcx, rsi
    rcx = t175;

    // 0x14056c7a7: mov r13, qword ptr [rbp - 0x40]
    r13 = v6754;

    // 0x14056c7ab: imul rcx, r13
    rcx = t176;

    // 0x14056c7af: add rcx, rsi
    rcx = t177;

    // 0x14056c7b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4209;

    // 0x14056c7c7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4296;

    // 0x14056c7d1: or rsi, rdx
    rsi = t178;

    // 0x14056c7d4: or rsi, r9
    rsi = v7039;

    // 0x14056c7e1: imul rcx, rsi
    rcx = t179;

    // 0x14056c7ef: add rsi, rcx
    rsi = t180;

    // 0x14056c7f2: imul rsi, qword ptr [rbp - 0xf0]
    rsi = t181;

    // 0x14056c80f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4421;

    // 0x14056c816: imul rsi, r8
    rsi = t182;

    // 0x14056c81a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3196;

    // 0x14056c821: imul rdi, r8
    rdi = v7088;

    // 0x14056c82f: mov r12, rdi
    r12 = v7096;

    // 0x14056c832: imul r12, r15
    r12 = t183;

    // 0x14056c836: add r12, rsi
    r12 = t184;

    // 0x14056c839: imul rdi, rcx
    rdi = t185;

    // 0x14056c847: imul rcx, r8
    rcx = t186;

    // 0x14056c84b: add rcx, rdi
    rcx = t187;

    // 0x14056c853: imul r8, r15
    r8 = t188;

    // 0x14056c857: add r8, rdi
    r8 = t189;

    // 0x14056c85a: add r12, rcx
    r12 = v7108;

    // 0x14056c85d: sub r8, rcx
    r8 = v7142;

    // 0x14056c860: or rdx, r9
    rdx = v6472;

    // 0x14056c863: imul rdx, r8
    rdx = t190;

    // 0x14056c867: add rdx, r12
    rdx = t191;

    // 0x14056c871: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4436;

    // 0x14056c878: sub rdx, r10
    rdx = t192;

    // 0x14056c885: add rcx, rdx
    rcx = t193;

    // 0x14056c888: imul rcx, r13
    rcx = t194;

    // 0x14056c899: add rdx, rcx
    rdx = t195;

    // 0x14056c8a3: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6040;

    // 0x14056c8a7: add rcx, qword ptr [rbp - 0x48]
    rcx = v5984;

    // 0x14056c8ab: add rcx, qword ptr [rbp - 0xc0]
    rcx = v6073;

    // 0x14056c8b2: mov rdx, rcx
    rdx = v7259;

    // 0x14056c8bf: add rcx, rdx
    rcx = v7269;

    // 0x14056c8c2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6106;

    // 0x14056c8cd: add rcx, rdx
    rcx = v7271;

    // 0x14056c8d7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6001;

    // 0x14056c8e2: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6563;

    // 0x14056c8e6: sub rax, rdi
    rax = t196;

    // 0x14056c8f3: add rcx, rax
    rcx = t197;

    // 0x14056c8fe: sub rax, rcx
    rax = v7319;

    // 0x14056c90b: add rdx, rax
    rdx = t198;

    // 0x14056c912: sub rax, rdx
    rax = v7341;

    // 0x14056c91f: add rsi, rax
    rsi = t199;

    // 0x14056c926: add r14, qword ptr [rbp - 0x30]
    r14 = v6378;

    // 0x14056c92e: add r14, rdi
    r14 = t200;

    // 0x14056c931: add r14, rcx
    r14 = v7401;

    // 0x14056c934: add r14, rdx
    r14 = v7409;

    // 0x14056c937: add r14, rsi
    r14 = v7417;

    // 0x14056c944: add rax, r14
    rax = t201;

    // 0x14056c947: add rax, qword ptr [rbp - 0x18]
    rax = t202;

    // 0x14056c94b: mov r12, r11
    r12 = v6653;

    // 0x14056c955: pop rbp
    rbp = v2057;

    // 0x14048287d: mov rsp, r12
    rsp = v7451;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6645;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6776;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6967;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7002;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7069;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7177;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7230;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14048288d: call qword ptr [rsp + 8]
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

    // 0x1403f4f0d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14183b33e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14183b34c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14183b35e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x14183b373: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0xa0;
    *(uint8_t*)0x7fff001fefee = 0xb7;
    *(uint8_t*)0x7fff001fefed = 0x96;
    *(uint8_t*)0x7fff001fefec = 0x26;
    *(uint8_t*)0x7fff001fefeb = 0x9e;
    *(uint8_t*)0x7fff001fefea = 0x72;
    *(uint8_t*)0x7fff001fefe9 = 0xda;
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x14056ba59: push rbp
    *(uint8_t*)0x7fff001fee37 = t259;
    *(uint8_t*)0x7fff001fee36 = t260;
    *(uint8_t*)0x7fff001fee35 = t261;
    *(uint8_t*)0x7fff001fee34 = t262;
    *(uint8_t*)0x7fff001fee33 = t263;
    *(uint8_t*)0x7fff001fee32 = t264;
    *(uint8_t*)0x7fff001fee31 = t265;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14056bb14: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2988;

    // 0x14056bb5d: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3075;

    // 0x14056bba5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bbac: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3179;

    // 0x14056bbbd: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3196;

    // 0x14056bbd4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xb3c25f03f38d08e;

    // 0x14056bbdb: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v3235;

    // 0x14056bc0d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3291;

    // 0x14056bc1d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfaa3b2ba83e0fba0;

    // 0x14056bc20: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0xa0;
    *(uint8_t*)0x7fff001fedfe = 0xb7;
    *(uint8_t*)0x7fff001fedfd = 0x96;
    *(uint8_t*)0x7fff001fedfc = 0x26;
    *(uint8_t*)0x7fff001fedfb = 0x9e;
    *(uint8_t*)0x7fff001fedfa = 0x72;
    *(uint8_t*)0x7fff001fedf9 = 0xda;
    *(uint64_t*)0x7fff001fedf8 = v2822;

    // 0x14056bc2b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3338;

    // 0x14056bc3f: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2820;

    // 0x14056bcdb: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bce1: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x14056bceb: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd19: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd2a: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd37: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd43: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056bd72: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xfe;
    *(uint8_t*)0x7fff001fed16 = 0x35;
    *(uint8_t*)0x7fff001fed15 = 0x73;
    *(uint8_t*)0x7fff001fed14 = 0x3f;
    *(uint8_t*)0x7fff001fed13 = 0x51;
    *(uint8_t*)0x7fff001fed12 = 0xdf;
    *(uint8_t*)0x7fff001fed11 = 0x71;
    *(uint64_t*)0x7fff001fed10 = v3806;

    // 0x14056bd88: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3826;

    // 0x14056bddd: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x309c663;

    // 0x14056bde6: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3924;

    // 0x14056bdf2: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t287;
    *(uint8_t*)0x7fff001fee06 = t288;
    *(uint8_t*)0x7fff001fee05 = t289;
    *(uint8_t*)0x7fff001fee04 = t290;
    *(uint8_t*)0x7fff001fee03 = t291;
    *(uint8_t*)0x7fff001fee02 = t292;
    *(uint8_t*)0x7fff001fee01 = t293;
    *(uint64_t*)0x7fff001fee00 = v3944;

    // 0x14056beba: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4167;

    // 0x14056bedb: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4209;

    // 0x14056bf25: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4296;

    // 0x14056bf63: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4369;

    // 0x14056bf6c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t294;
    *(uint8_t*)0x7fff001fed5e = t295;
    *(uint8_t*)0x7fff001fed5d = t296;
    *(uint8_t*)0x7fff001fed5c = t297;
    *(uint8_t*)0x7fff001fed5b = t298;
    *(uint8_t*)0x7fff001fed5a = t299;
    *(uint8_t*)0x7fff001fed59 = t300;
    *(uint64_t*)0x7fff001fed58 = v4382;

    // 0x14056bf7b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t301;
    *(uint8_t*)0x7fff001fedbe = t302;
    *(uint8_t*)0x7fff001fedbd = t303;
    *(uint8_t*)0x7fff001fedbc = t304;
    *(uint8_t*)0x7fff001fedbb = t305;
    *(uint8_t*)0x7fff001fedba = t306;
    *(uint8_t*)0x7fff001fedb9 = t307;
    *(uint64_t*)0x7fff001fedb8 = v4395;

    // 0x14056bf87: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t308;
    *(uint8_t*)0x7fff001fed46 = t309;
    *(uint8_t*)0x7fff001fed45 = t310;
    *(uint8_t*)0x7fff001fed44 = t311;
    *(uint8_t*)0x7fff001fed43 = t312;
    *(uint8_t*)0x7fff001fed42 = t313;
    *(uint8_t*)0x7fff001fed41 = t314;
    *(uint64_t*)0x7fff001fed40 = v4408;

    // 0x14056bf96: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t315;
    *(uint8_t*)0x7fff001fed3e = t316;
    *(uint8_t*)0x7fff001fed3d = t317;
    *(uint8_t*)0x7fff001fed3c = t318;
    *(uint8_t*)0x7fff001fed3b = t319;
    *(uint8_t*)0x7fff001fed3a = t320;
    *(uint8_t*)0x7fff001fed39 = t321;
    *(uint64_t*)0x7fff001fed38 = v4421;

    // 0x14056bfad: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t322;
    *(uint8_t*)0x7fff001fed2e = t323;
    *(uint8_t*)0x7fff001fed2d = t324;
    *(uint8_t*)0x7fff001fed2c = t325;
    *(uint8_t*)0x7fff001fed2b = t326;
    *(uint8_t*)0x7fff001fed2a = t327;
    *(uint8_t*)0x7fff001fed29 = t328;
    *(uint64_t*)0x7fff001fed28 = v4436;

    // 0x14056bfbb: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0xef;
    *(uint8_t*)0x7fff001fed56 = 0x5e;
    *(uint8_t*)0x7fff001fed55 = 0x39;
    *(uint8_t*)0x7fff001fed54 = 0x62;
    *(uint8_t*)0x7fff001fed53 = 0x1b;
    *(uint8_t*)0x7fff001fed52 = 0x15;
    *(uint8_t*)0x7fff001fed51 = 0x9b;
    *(uint64_t*)0x7fff001fed50 = v4449;

    // 0x14056bfc6: mov qword ptr [r15 + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0xfe;
    *(uint8_t*)0x7fff001ff00e = 0x35;
    *(uint8_t*)0x7fff001ff00d = 0x73;
    *(uint8_t*)0x7fff001ff00c = 0x3f;
    *(uint8_t*)0x7fff001ff00b = 0x51;
    *(uint8_t*)0x7fff001ff00a = 0xdf;
    *(uint8_t*)0x7fff001ff009 = 0x71;
    *(uint64_t*)0x7fff001ff008 = v3881;

    // 0x14056bfe0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3df17a8b39ec0566;

    // 0x14056bfe7: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4510;

    // 0x14056bffb: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4527;

    // 0x14056c0fa: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4828;

    // 0x14056c153: cmp r14, rcx
    *(bytes<0>*)<sym> = t329;

    // 0x14056c160: movzx ecx, dl
    *(bytes<0>*)<sym> = t330;
    *(bytes<0>*)<sym> = t331;

    // 0x14056c163: and r10d, ecx
    *(bytes<0>*)<sym> = t332;

    // 0x14056c169: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t333;
    *(uint8_t*)0x7fff001fed6e = t334;
    *(uint8_t*)0x7fff001fed6d = t335;
    *(uint8_t*)0x7fff001fed6c = t336;
    *(uint8_t*)0x7fff001fed6b = t337;
    *(uint8_t*)0x7fff001fed6a = t338;
    *(uint8_t*)0x7fff001fed69 = t339;
    *(uint64_t*)0x7fff001fed68 = v4953;

    // 0x14056c1a0: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5029;

    // 0x14056c1bb: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t340;
    *(uint8_t*)0x7fff001fedee = t341;
    *(uint8_t*)0x7fff001feded = t342;
    *(uint8_t*)0x7fff001fedec = t343;
    *(uint8_t*)0x7fff001fedeb = t344;
    *(uint8_t*)0x7fff001fedea = t345;
    *(uint8_t*)0x7fff001fede9 = t346;
    *(uint64_t*)0x7fff001fede8 = v5060;

    // 0x14056c1e0: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5108;

    // 0x14056c1eb: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v5121;

    // 0x14056c2f6: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5428;

    // 0x14056c2fe: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5441;

    // 0x14056c317: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v5474;

    // 0x14056c341: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14056c344: adc eax, ecx
    *(bytes<0>*)<sym> = t347;

    // 0x14056c3b4: cmp r11, rcx
    *(bytes<0>*)<sym> = t348;

    // 0x14056c3df: and edx, r14d
    *(bytes<0>*)<sym> = t349;

    // 0x14056c3f8: cmp r11, rcx
    *(bytes<0>*)<sym> = t350;

    // 0x14056c43a: cmp r14, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x14056c440: and ebx, edi
    *(bytes<0>*)<sym> = t352;

    // 0x14056c442: and ebx, edx
    *(bytes<0>*)<sym> = t353;

    // 0x14056c466: or r8d, ebx
    *(bytes<0>*)<sym> = t354;

    // 0x14056c46c: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5908;

    // 0x14056c4a1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5984;

    // 0x14056c4b2: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x8b;
    *(uint8_t*)0x7fff001fede6 = 0xb9;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0x71;
    *(uint8_t*)0x7fff001fede3 = 0x79;
    *(uint8_t*)0x7fff001fede2 = 0x7d;
    *(uint8_t*)0x7fff001fede1 = 0x8b;
    *(uint64_t*)0x7fff001fede0 = v6001;

    // 0x14056c4d1: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6040;

    // 0x14056c4ea: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6073;

    // 0x14056c504: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t355;
    *(uint8_t*)0x7fff001fed7e = t356;
    *(uint8_t*)0x7fff001fed7d = t357;
    *(uint8_t*)0x7fff001fed7c = t358;
    *(uint8_t*)0x7fff001fed7b = t359;
    *(uint8_t*)0x7fff001fed7a = t360;
    *(uint8_t*)0x7fff001fed79 = t361;
    *(uint64_t*)0x7fff001fed78 = v6106;

    // 0x14056c546: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v6201;

    // 0x14056c575: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x3d;
    *(uint8_t*)0x7fff001fedde = 0x76;
    *(uint8_t*)0x7fff001feddd = 0xdc;
    *(uint8_t*)0x7fff001feddc = 0x62;
    *(uint8_t*)0x7fff001feddb = 0x77;
    *(uint8_t*)0x7fff001fedda = 0xdc;
    *(uint8_t*)0x7fff001fedd9 = 0xce;
    *(uint64_t*)0x7fff001fedd8 = v6243;

    // 0x14056c5a2: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0xc2;
    *(uint8_t*)0x7fff001fedd6 = 0x89;
    *(uint8_t*)0x7fff001fedd5 = 0x23;
    *(uint8_t*)0x7fff001fedd4 = 0x9d;
    *(uint8_t*)0x7fff001fedd3 = 0x88;
    *(uint8_t*)0x7fff001fedd2 = 0x23;
    *(uint8_t*)0x7fff001fedd1 = 0x31;
    *(uint64_t*)0x7fff001fedd0 = v6296;

    // 0x14056c64d: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6497;

    // 0x14056c665: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0xb4;
    *(uint8_t*)0x7fff001fedc6 = 0x36;
    *(uint8_t*)0x7fff001fedc5 = 0x74;
    *(uint8_t*)0x7fff001fedc4 = 0x63;
    *(uint8_t*)0x7fff001fedc3 = 0xb8;
    *(uint8_t*)0x7fff001fedc2 = 0x86;
    *(uint8_t*)0x7fff001fedc1 = 0x85;
    *(uint64_t*)0x7fff001fedc0 = v6530;

    // 0x14056c67d: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v6563;

    // 0x14056c6ba: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t376;
    *(uint8_t*)0x7fff001fee46 = t377;
    *(uint8_t*)0x7fff001fee45 = t378;
    *(uint8_t*)0x7fff001fee44 = t379;
    *(uint8_t*)0x7fff001fee43 = t380;
    *(uint8_t*)0x7fff001fee42 = t381;
    *(uint8_t*)0x7fff001fee41 = t382;
    *(uint64_t*)0x7fff001fee40 = v6655;

    // 0x14056c6bd: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
    *(uint64_t*)0x7fff001fee48 = v6645;

    // 0x14056c704: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t390;
    *(uint8_t*)0x7fff001fedf6 = t391;
    *(uint8_t*)0x7fff001fedf5 = t392;
    *(uint8_t*)0x7fff001fedf4 = t393;
    *(uint8_t*)0x7fff001fedf3 = t394;
    *(uint8_t*)0x7fff001fedf2 = t395;
    *(uint8_t*)0x7fff001fedf1 = t396;
    *(uint64_t*)0x7fff001fedf0 = v6754;

    // 0x14056c70f: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t397;
    *(uint8_t*)0x7fff001fee76 = t398;
    *(uint8_t*)0x7fff001fee75 = t399;
    *(uint8_t*)0x7fff001fee74 = t400;
    *(uint8_t*)0x7fff001fee73 = t401;
    *(uint8_t*)0x7fff001fee72 = t402;
    *(uint8_t*)0x7fff001fee71 = t403;
    *(uint64_t*)0x7fff001fee70 = v6776;

    // 0x14056c799: mov qword ptr [r11 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t404;
    *(uint8_t*)0x7fff001fef36 = t405;
    *(uint8_t*)0x7fff001fef35 = t406;
    *(uint8_t*)0x7fff001fef34 = t407;
    *(uint8_t*)0x7fff001fef33 = t408;
    *(uint8_t*)0x7fff001fef32 = t409;
    *(uint8_t*)0x7fff001fef31 = t410;
    *(uint64_t*)0x7fff001fef30 = v6967;

    // 0x14056c7b2: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t411;
    *(uint8_t*)0x7fff001fef46 = t412;
    *(uint8_t*)0x7fff001fef45 = t413;
    *(uint8_t*)0x7fff001fef44 = t414;
    *(uint8_t*)0x7fff001fef43 = t415;
    *(uint8_t*)0x7fff001fef42 = t416;
    *(uint8_t*)0x7fff001fef41 = t417;
    *(uint64_t*)0x7fff001fef40 = v7002;

    // 0x14056c7fa: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t418;
    *(uint8_t*)0x7fff001fef66 = t419;
    *(uint8_t*)0x7fff001fef65 = t420;
    *(uint8_t*)0x7fff001fef64 = t421;
    *(uint8_t*)0x7fff001fef63 = t422;
    *(uint8_t*)0x7fff001fef62 = t423;
    *(uint8_t*)0x7fff001fef61 = t424;
    *(uint64_t*)0x7fff001fef60 = v7069;

    // 0x14056c86a: mov qword ptr [r11 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t425;
    *(uint8_t*)0x7fff001fef96 = t426;
    *(uint8_t*)0x7fff001fef95 = t427;
    *(uint8_t*)0x7fff001fef94 = t428;
    *(uint8_t*)0x7fff001fef93 = t429;
    *(uint8_t*)0x7fff001fef92 = t430;
    *(uint8_t*)0x7fff001fef91 = t431;
    *(uint64_t*)0x7fff001fef90 = v7177;

    // 0x14056c89c: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t432;
    *(uint8_t*)0x7fff001fefb6 = t433;
    *(uint8_t*)0x7fff001fefb5 = t434;
    *(uint8_t*)0x7fff001fefb4 = t435;
    *(uint8_t*)0x7fff001fefb3 = t436;
    *(uint8_t*)0x7fff001fefb2 = t437;
    *(uint8_t*)0x7fff001fefb1 = t438;
    *(uint64_t*)0x7fff001fefb0 = v7230;

    // 0x14056c8d0: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xf3;
    *(uint8_t*)0x7fff001fefde = 0x4c;
    *(uint8_t*)0x7fff001fefdd = 0xf3;
    *(uint8_t*)0x7fff001fefdc = 0x4a;
    *(uint8_t*)0x7fff001fefdb = 0xe1;
    *(uint8_t*)0x7fff001fefda = 0xe8;
    *(uint8_t*)0x7fff001fefd9 = 0xe8;
    *(uint64_t*)0x7fff001fefd8 = v7285;

    // 0x14056c8db: mov qword ptr [r11 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x8b;
    *(uint8_t*)0x7fff001fefe6 = 0xb9;
    *(uint8_t*)0x7fff001fefe5 = 0x4c;
    *(uint8_t*)0x7fff001fefe4 = 0x71;
    *(uint8_t*)0x7fff001fefe3 = 0x79;
    *(uint8_t*)0x7fff001fefe2 = 0x7d;
    *(uint8_t*)0x7fff001fefe1 = 0x8b;
    *(uint64_t*)0x7fff001fefe0 = v7304;

    // 0x140482880: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x140482885;

    // 0x14048288d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x140482891;

    // 0xfe35733f51df717f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t439;
    *(uint8_t*)0xfe35733f51df717f = t439;

    // 0xfe35733f51df7181: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t440;
    *(uint8_t*)0xfe35733f51df717f = t440;

    // 0xfe35733f51df7183: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t441;
    *(uint8_t*)0xfe35733f51df717f = t441;

    // 0xfe35733f51df7185: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t442;
    *(uint8_t*)0xfe35733f51df717f = t442;

    // 0xfe35733f51df7187: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t443;
    *(uint8_t*)0xfe35733f51df717f = t443;

    // 0xfe35733f51df7189: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t444;
    *(uint8_t*)0xfe35733f51df717f = t444;

    // 0xfe35733f51df718b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t445;
    *(uint8_t*)0xfe35733f51df717f = t445;

    // 0xfe35733f51df718d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t446;
    *(uint8_t*)0xfe35733f51df717f = t446;

    // 0xfe35733f51df718f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t447;
    *(uint8_t*)0xfe35733f51df717f = t447;

    // 0xfe35733f51df7191: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t448;
    *(uint8_t*)0xfe35733f51df717f = t448;

    // 0xfe35733f51df7193: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t449;
    *(uint8_t*)0xfe35733f51df717f = t449;

    // 0xfe35733f51df7195: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t450;
    *(uint8_t*)0xfe35733f51df717f = t450;

    // 0xfe35733f51df7197: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t451;
    *(uint8_t*)0xfe35733f51df717f = t451;

    // 0xfe35733f51df7199: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t452;
    *(uint8_t*)0xfe35733f51df717f = t452;

    // 0xfe35733f51df719b: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t453;
    *(uint8_t*)0xfe35733f51df717f = t453;

    // 0xfe35733f51df719d: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t454;
    *(uint8_t*)0xfe35733f51df717f = t454;

    // 0xfe35733f51df719f: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t455;
    *(uint8_t*)0xfe35733f51df717f = t455;

    // 0xfe35733f51df71a1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t456;
    *(uint8_t*)0xfe35733f51df717f = t456;

    // 0xfe35733f51df71a3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t457;
    *(uint8_t*)0xfe35733f51df717f = t457;

    // 0xfe35733f51df71a5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t458;
    *(uint8_t*)0xfe35733f51df717f = t458;

    // 0xfe35733f51df71a7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t459;
    *(uint8_t*)0xfe35733f51df717f = t459;

    // 0xfe35733f51df71a9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t460;
    *(uint8_t*)0xfe35733f51df717f = t460;

    // 0xfe35733f51df71ab: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t461;
    *(uint8_t*)0xfe35733f51df717f = t461;

    // 0xfe35733f51df71ad: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t462;
    *(uint8_t*)0xfe35733f51df717f = t462;

    // 0xfe35733f51df71af: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t463;
    *(uint8_t*)0xfe35733f51df717f = t463;

    // 0xfe35733f51df71b1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t464;
    *(uint8_t*)0xfe35733f51df717f = t464;

    // 0xfe35733f51df71b3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t465;
    *(uint8_t*)0xfe35733f51df717f = t465;

    // 0xfe35733f51df71b5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t466;
    *(uint8_t*)0xfe35733f51df717f = t466;

    // 0xfe35733f51df71b7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t467;
    *(uint8_t*)0xfe35733f51df717f = t467;

    // 0xfe35733f51df71b9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t468;
    *(uint8_t*)0xfe35733f51df717f = t468;

    // 0xfe35733f51df71bb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t469;
    *(uint8_t*)0xfe35733f51df717f = t469;

    // 0xfe35733f51df71bd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t470;
    *(uint8_t*)0xfe35733f51df717f = t470;

    // 0xfe35733f51df71bf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t471;
    *(uint8_t*)0xfe35733f51df717f = t471;

    // 0xfe35733f51df71c1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t472;
    *(uint8_t*)0xfe35733f51df717f = t472;

    // 0xfe35733f51df71c3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t473;
    *(uint8_t*)0xfe35733f51df717f = t473;

    // 0xfe35733f51df71c5: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t474;
    *(uint8_t*)0xfe35733f51df717f = t474;

    // 0xfe35733f51df71c7: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t475;
    *(uint8_t*)0xfe35733f51df717f = t475;

    // 0xfe35733f51df71c9: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t476;
    *(uint8_t*)0xfe35733f51df717f = t476;

    // 0xfe35733f51df71cb: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t477;
    *(uint8_t*)0xfe35733f51df717f = t477;

    // 0xfe35733f51df71cd: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t478;
    *(uint8_t*)0xfe35733f51df717f = t478;

    // 0xfe35733f51df71cf: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t479;
    *(uint8_t*)0xfe35733f51df717f = t479;

    // 0xfe35733f51df71d1: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t480;
    *(uint8_t*)0xfe35733f51df717f = t480;

    // 0xfe35733f51df71d3: add byte ptr [rax], al
    *(uint8_t*)0xfe35733f51df717f = t481;
    *(uint8_t*)0xfe35733f51df717f = t481;
```
