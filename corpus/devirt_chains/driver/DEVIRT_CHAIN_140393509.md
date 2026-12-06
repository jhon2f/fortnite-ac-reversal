# Devirtualized pseudocode — chain driver_140393509

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140393509` |
| seed | `0x3e95c6a5a983e428` |
| insns_emulated | `3361` |
| expected_insns | `902` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafdfd7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 861 |
| raw mem_writes | 5801 |
| stmts after lifting | 1952 |
| constant-only writes before fold | 1111 |
| constant-only writes after fold  | 1111 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 569 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0x400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafdfd9
```

## CSE common sub-expressions

```
    t1 = (v4441 ^ v4439)
    t2 = (v4443 * v4439)
    t3 = (v4454 >> 0x3c)
    t4 = (v4463 >> 0x20)
    t5 = (v4465 >> (zext<64>(extract<7:0>(v4456)) & 0x3f))
    t6 = (v4481 ^ v4479)
    t7 = (v4483 * v4479)
    t8 = (v4494 >> 0x3c)
    t9 = (v4503 >> 0x20)
   t10 = (v4505 >> (zext<64>(extract<7:0>(v4496)) & 0x3f))
   t11 = (v4472 ^ v4450)
   t12 = (v4519 * v4439)
   t13 = (v4512 ^ v4490)
   t14 = (v4530 * v4479)
   t15 = (v4543 ^ v4541)
   t16 = (v4545 * v4541)
   t17 = (v4556 >> 0x3c)
   t18 = (v4565 >> 0x20)
   t19 = (v4567 >> (zext<64>(extract<7:0>(v4558)) & 0x3f))
   t20 = (v4574 ^ v4552)
   t21 = (v4581 * v4541)
   t22 = (v4588 ^ v4537)
   t23 = (v4601 ^ v4599)
   t24 = (v4603 * v4599)
   t25 = (v4614 >> 0x3c)
   t26 = (v4623 >> 0x20)
   t27 = (v4625 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
   t28 = (v4639 ^ v4592)
   t29 = (v4632 ^ v4610)
   t30 = (v4648 * v4599)
   t31 = (v4655 ^ v4537)
   t32 = (v4666 ^ v4659)
   t33 = (v4526 ^ v4537)
   t34 = (v4693 + v4675)
   t35 = (v4668 | v4641)
   t36 = concat(0x0, ((v4715 == 1) ? 0x1 : 0x0))
   t37 = (v4721 ^ v4719)
   t38 = (v4723 * v4719)
   t39 = (v4734 >> 0x3c)
   t40 = (v4743 >> 0x20)
   t41 = (v4745 >> (zext<64>(extract<7:0>(v4736)) & 0x3f))
   t42 = (v4752 ^ v4730)
   t43 = (v4759 * v4719)
   t44 = (v4766 ^ v4537)
   t45 = concat(0x0, ((v4785 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4791)
   t47 = (v4814 ^ v4812)
   t48 = (v4816 * v4812)
   t49 = (v4827 >> 0x3c)
   t50 = (v4836 >> 0x20)
   t51 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
   t52 = (v4854 ^ v4852)
   t53 = (v4856 * v4852)
   t54 = (v4867 >> 0x3c)
   t55 = (v4876 >> 0x20)
   t56 = (v4878 >> (zext<64>(extract<7:0>(v4869)) & 0x3f))
   t57 = (v4845 ^ v4823)
   t58 = (v4892 * v4812)
   t59 = (v4885 ^ v4863)
   t60 = (v4903 * v4852)
   t61 = (v4910 ^ v4899)
   t62 = (v4921 ^ v4914)
   t63 = (v4932 ^ v4930)
   t64 = (v4934 * v4930)
   t65 = (v4945 >> 0x3c)
   t66 = (v4954 >> 0x20)
   t67 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t68 = (v4963 ^ v4941)
   t69 = (v4970 * v4930)
   t70 = (v4977 ^ v4899)
   t71 = (v4988 ^ v4981)
   t72 = (v4695 * v4799)
   t73 = (v5025 - v4997)
   t74 = (v4990 | v4923)
   t75 = concat(extract<63:8>(v4799), ((v5044 == 1) ? 0x1 : 0x0))
   t76 = (v5050 ^ v5048)
   t77 = (v5052 * v5048)
   t78 = (v5063 >> 0x3c)
   t79 = (v5072 >> 0x20)
   t80 = (v5074 >> (zext<64>(extract<7:0>(v5065)) & 0x3f))
   t81 = (v5081 ^ v5059)
   t82 = (v5088 * v5048)
   t83 = (v5095 ^ v4899)
   t84 = concat(0x0, ((v5123 == 1) ? 0x1 : 0x0))
   t85 = (v5151 ^ v5149)
   t86 = (v5153 * v5149)
   t87 = (v5164 >> 0x3c)
   t88 = (v5173 >> 0x20)
   t89 = (v5175 >> (zext<64>(extract<7:0>(v5166)) & 0x3f))
   t90 = (v5182 ^ v5160)
   t91 = (v5189 * v5149)
   t92 = (v5196 ^ v4899)
   t93 = (v5200 - v5207)
   t94 = (v5223 + v5215)
   t95 = (v5247 ^ v5245)
   t96 = (v5249 * v5245)
   t97 = (v5260 >> 0x3c)
   t98 = (v5269 >> 0x20)
   t99 = (v5271 >> (zext<64>(extract<7:0>(v5262)) & 0x3f))
  t100 = (v5287 ^ v5285)
  t101 = (v5289 * v5285)
  t102 = (v5300 >> 0x3c)
  t103 = (v5309 >> 0x20)
  t104 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
  t105 = (v5278 ^ v5256)
  t106 = (v5325 * v5245)
  t107 = (v5318 ^ v5296)
  t108 = (v5336 * v5285)
  t109 = (v5343 ^ v5332)
  t110 = (v5354 ^ v5347)
  t111 = (v5365 ^ v5363)
  t112 = (v5367 * v5363)
  t113 = (v5378 >> 0x3c)
  t114 = (v5387 >> 0x20)
  t115 = (v5389 >> (zext<64>(extract<7:0>(v5380)) & 0x3f))
  t116 = (v5396 ^ v5374)
  t117 = (v5403 * v5363)
  t118 = (v5410 ^ v5332)
  t119 = (v5421 ^ v5414)
  t120 = (v5441 - v5237)
  t121 = (v5423 | v5356)
  t122 = concat(0x7ab98, ((v5473 == 1) ? 0x1 : 0x0))
  t123 = (v5479 ^ v5477)
  t124 = (v5481 * v5477)
  t125 = (v5492 >> 0x3c)
  t126 = (v5501 >> 0x20)
  t127 = (v5503 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
  t128 = (v5510 ^ v5488)
  t129 = (v5524 * v5477)
  t130 = (v5531 ^ v5332)
  t131 = concat(0x0, ((v5557 == 1) ? 0x1 : 0x0))
  t132 = (v4437 ^ v5563)
  t133 = (v5565 * v5563)
  t134 = (v5576 >> 0x3c)
  t135 = (v5585 >> 0x20)
  t136 = (v5587 >> (zext<64>(extract<7:0>(v5578)) & 0x3f))
  t137 = (v5594 ^ v5572)
  t138 = (v5621 * v5563)
  t139 = (v5628 ^ v5332)
  t140 = (v5632 - v5237)
  t141 = (v5699 + v5647)
  t142 = (v5964 - v5956)
  t143 = (v6208 - v5237)
  t144 = (v6242 + v6234)
  t145 = (v5956 + v6051)
  t146 = (v6268 + v6260)
  t147 = (v6312 * v6314)
  t148 = (v6320 + v6316)
  t149 = (v6355 + v6347)
  t150 = (v6472 - v6470)
  t151 = (v6529 + v6470)
  t152 = (v6554 - v6552)
  t153 = (v6566 * v6314)
  t154 = (v6589 * v6314)
  t155 = (v6314 * v6556)
  t156 = (v6552 + v6595)
  t157 = (v6607 * v6609)
  t158 = (v6609 - v6599)
  t159 = (v6413 + v6615)
  t160 = (v6423 + v6615)
  t161 = (v6651 + v6643)
  t162 = (v6556 - v6661)
  t163 = (v6432 + v6615)
  t164 = (v6725 + v6717)
  t165 = (v6611 - v6599)
  t166 = (v6805 + v6797)
  t167 = (v6866 - v6441)
  t168 = (v6876 + v6868)
  t169 = (v6892 + v6886)
  t170 = (v6585 + v6919)
  t171 = (v6923 - v6921)
  t172 = (v6958 + v6950)
  t173 = (v6982 + v6974)
  t174 = (v7011 - v7003)
  t175 = (v7031 - v7003)
  t176 = (v7003 + v6919)
  t177 = (v7027 - v7041)
  t178 = (v7138 - v7136)
  t179 = (v7152 - v7136)
  t180 = (v7225 - v7223)
  t181 = (v7227 - v7221)
  t182 = (v7243 + v7235)
  t183 = (v7255 + v7223)
  t184 = (v7273 + v7265)
  t185 = (v7314 + v7306)
  t186 = (v7336 + v7328)
  t187 = (v6591 + v7263)
  t188 = (v7406 + v7398)
  t189 = (v7408 + v6293)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2050)
  t198 = extract<55:48>(v2050)
  t199 = extract<47:40>(v2050)
  t200 = extract<39:32>(v2050)
  t201 = extract<31:24>(v2050)
  t202 = extract<23:16>(v2050)
  t203 = extract<15:8>(v2050)
  t204 = extract<63:56>(v2054)
  t205 = extract<55:48>(v2054)
  t206 = extract<47:40>(v2054)
  t207 = extract<39:32>(v2054)
  t208 = extract<31:24>(v2054)
  t209 = extract<23:16>(v2054)
  t210 = extract<15:8>(v2054)
  t211 = extract<63:56>(v2058)
  t212 = extract<55:48>(v2058)
  t213 = extract<47:40>(v2058)
  t214 = extract<39:32>(v2058)
  t215 = extract<31:24>(v2058)
  t216 = extract<23:16>(v2058)
  t217 = extract<15:8>(v2058)
  t218 = extract<63:56>(v2056)
  t219 = extract<55:48>(v2056)
  t220 = extract<47:40>(v2056)
  t221 = extract<39:32>(v2056)
  t222 = extract<31:24>(v2056)
  t223 = extract<23:16>(v2056)
  t224 = extract<15:8>(v2056)
  t225 = extract<63:56>(v2051)
  t226 = extract<55:48>(v2051)
  t227 = extract<47:40>(v2051)
  t228 = extract<39:32>(v2051)
  t229 = extract<31:24>(v2051)
  t230 = extract<23:16>(v2051)
  t231 = extract<15:8>(v2051)
  t232 = extract<63:56>(v2053)
  t233 = extract<55:48>(v2053)
  t234 = extract<47:40>(v2053)
  t235 = extract<39:32>(v2053)
  t236 = extract<31:24>(v2053)
  t237 = extract<23:16>(v2053)
  t238 = extract<15:8>(v2053)
  t239 = extract<63:56>(v2055)
  t240 = extract<55:48>(v2055)
  t241 = extract<47:40>(v2055)
  t242 = extract<39:32>(v2055)
  t243 = extract<31:24>(v2055)
  t244 = extract<23:16>(v2055)
  t245 = extract<15:8>(v2055)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2403)
  t254 = extract<55:48>(v2403)
  t255 = extract<47:40>(v2403)
  t256 = extract<39:32>(v2403)
  t257 = extract<31:24>(v2403)
  t258 = extract<23:16>(v2403)
  t259 = extract<15:8>(v2403)
  t260 = extract<63:56>(v2059)
  t261 = extract<55:48>(v2059)
  t262 = extract<47:40>(v2059)
  t263 = extract<39:32>(v2059)
  t264 = extract<31:24>(v2059)
  t265 = extract<23:16>(v2059)
  t266 = extract<15:8>(v2059)
  t267 = extract<63:56>(v2049)
  t268 = extract<55:48>(v2049)
  t269 = extract<47:40>(v2049)
  t270 = extract<39:32>(v2049)
  t271 = extract<31:24>(v2049)
  t272 = extract<23:16>(v2049)
  t273 = extract<15:8>(v2049)
  t274 = extract<63:56>(v4675)
  t275 = extract<55:48>(v4675)
  t276 = extract<47:40>(v4675)
  t277 = extract<39:32>(v4675)
  t278 = extract<31:24>(v4675)
  t279 = extract<23:16>(v4675)
  t280 = extract<15:8>(v4675)
  t281 = (v4770 - v4777)
  t282 = (extract<31:0>(v4789) & extract<31:0>(v4717))
  t283 = extract<63:56>(v4792)
  t284 = extract<55:48>(v4792)
  t285 = extract<47:40>(v4792)
  t286 = extract<39:32>(v4792)
  t287 = extract<31:24>(v4791)
  t288 = extract<23:16>(v4791)
  t289 = extract<15:8>(v4791)
  t290 = (v5108 - v5115)
  t291 = (v5535 - v5542)
  t292 = extract<63:56>(v6064)
  t293 = extract<55:48>(v6064)
  t294 = extract<47:40>(v6064)
  t295 = extract<39:32>(v6064)
  t296 = extract<31:24>(v6064)
  t297 = extract<23:16>(v6064)
  t298 = extract<15:8>(v6064)
  t299 = extract<63:56>(v6077)
  t300 = extract<55:48>(v6077)
  t301 = extract<47:40>(v6077)
  t302 = extract<39:32>(v6077)
  t303 = extract<31:24>(v6077)
  t304 = extract<23:16>(v6077)
  t305 = extract<15:8>(v6077)
  t306 = extract<63:56>(v6090)
  t307 = extract<55:48>(v6090)
  t308 = extract<47:40>(v6090)
  t309 = extract<39:32>(v6090)
  t310 = extract<31:24>(v6090)
  t311 = extract<23:16>(v6090)
  t312 = extract<15:8>(v6090)
  t313 = extract<63:56>(v6103)
  t314 = extract<55:48>(v6103)
  t315 = extract<47:40>(v6103)
  t316 = extract<39:32>(v6103)
  t317 = extract<31:24>(v6103)
  t318 = extract<23:16>(v6103)
  t319 = extract<15:8>(v6103)
  t320 = extract<63:56>(v6116)
  t321 = extract<55:48>(v6116)
  t322 = extract<47:40>(v6116)
  t323 = extract<39:32>(v6116)
  t324 = extract<31:24>(v6116)
  t325 = extract<23:16>(v6116)
  t326 = extract<15:8>(v6116)
  t327 = extract<63:56>(v6129)
  t328 = extract<55:48>(v6129)
  t329 = extract<47:40>(v6129)
  t330 = extract<39:32>(v6129)
  t331 = extract<31:24>(v6129)
  t332 = extract<23:16>(v6129)
  t333 = extract<15:8>(v6129)
  t334 = extract<63:56>(v6142)
  t335 = extract<55:48>(v6142)
  t336 = extract<47:40>(v6142)
  t337 = extract<39:32>(v6142)
  t338 = extract<31:24>(v6142)
  t339 = extract<23:16>(v6142)
  t340 = extract<15:8>(v6142)
  t341 = extract<63:56>(v6293)
  t342 = extract<55:48>(v6293)
  t343 = extract<47:40>(v6293)
  t344 = extract<39:32>(v6293)
  t345 = extract<31:24>(v6293)
  t346 = extract<23:16>(v6293)
  t347 = extract<15:8>(v6293)
  t348 = extract<63:56>(v6533)
  t349 = extract<55:48>(v6533)
  t350 = extract<47:40>(v6533)
  t351 = extract<39:32>(v6533)
  t352 = extract<31:24>(v6533)
  t353 = extract<23:16>(v6533)
  t354 = extract<15:8>(v6533)
  t355 = extract<63:56>(v6829)
  t356 = extract<55:48>(v6829)
  t357 = extract<47:40>(v6829)
  t358 = extract<39:32>(v6829)
  t359 = extract<31:24>(v6829)
  t360 = extract<23:16>(v6829)
  t361 = extract<15:8>(v6829)
  t362 = extract<63:56>(v6819)
  t363 = extract<55:48>(v6819)
  t364 = extract<47:40>(v6819)
  t365 = extract<39:32>(v6819)
  t366 = extract<31:24>(v6819)
  t367 = extract<23:16>(v6819)
  t368 = extract<15:8>(v6819)
  t369 = extract<63:56>(v6853)
  t370 = extract<55:48>(v6853)
  t371 = extract<47:40>(v6853)
  t372 = extract<39:32>(v6853)
  t373 = extract<31:24>(v6853)
  t374 = extract<23:16>(v6853)
  t375 = extract<15:8>(v6853)
  t376 = extract<63:56>(v6900)
  t377 = extract<55:48>(v6900)
  t378 = extract<47:40>(v6900)
  t379 = extract<39:32>(v6900)
  t380 = extract<31:24>(v6900)
  t381 = extract<23:16>(v6900)
  t382 = extract<15:8>(v6900)
  t383 = extract<63:56>(v7117)
  t384 = extract<55:48>(v7117)
  t385 = extract<47:40>(v7117)
  t386 = extract<39:32>(v7117)
  t387 = extract<31:24>(v7117)
  t388 = extract<23:16>(v7117)
  t389 = extract<15:8>(v7117)
  t390 = extract<63:56>(v7202)
  t391 = extract<55:48>(v7202)
  t392 = extract<47:40>(v7202)
  t393 = extract<39:32>(v7202)
  t394 = extract<31:24>(v7202)
  t395 = extract<23:16>(v7202)
  t396 = extract<15:8>(v7202)
  t397 = extract<63:56>(v7287)
  t398 = extract<55:48>(v7287)
  t399 = extract<47:40>(v7287)
  t400 = extract<39:32>(v7287)
  t401 = extract<31:24>(v7287)
  t402 = extract<23:16>(v7287)
  t403 = extract<15:8>(v7287)
  t404 = extract<7:0>(v7482)
  t405 = (0x2 * extract<7:0>(v7482))
  t406 = (0x3 * extract<7:0>(v7482))
  t407 = (0x4 * extract<7:0>(v7482))
  t408 = (0x5 * extract<7:0>(v7482))
  t409 = (0x6 * extract<7:0>(v7482))
  t410 = (0x7 * extract<7:0>(v7482))
  t411 = (0x8 * extract<7:0>(v7482))
  t412 = (0x9 * extract<7:0>(v7482))
  t413 = (0xa * extract<7:0>(v7482))
  t414 = (0xb * extract<7:0>(v7482))
  t415 = (0xc * extract<7:0>(v7482))
  t416 = (0xd * extract<7:0>(v7482))
  t417 = (0xe * extract<7:0>(v7482))
  t418 = (0xf * extract<7:0>(v7482))
  t419 = (0x10 * extract<7:0>(v7482))
  t420 = (0x11 * extract<7:0>(v7482))
  t421 = (0x12 * extract<7:0>(v7482))
  t422 = (0x13 * extract<7:0>(v7482))
  t423 = (0x14 * extract<7:0>(v7482))
  t424 = (0x15 * extract<7:0>(v7482))
  t425 = (0x16 * extract<7:0>(v7482))
  t426 = (0x17 * extract<7:0>(v7482))
  t427 = (0x18 * extract<7:0>(v7482))
  t428 = (0x19 * extract<7:0>(v7482))
  t429 = (0x1a * extract<7:0>(v7482))
  t430 = (0x1b * extract<7:0>(v7482))
  t431 = (0x1c * extract<7:0>(v7482))
  t432 = (0x1d * extract<7:0>(v7482))
  t433 = (0x1e * extract<7:0>(v7482))
  t434 = (0x1f * extract<7:0>(v7482))
  t435 = (0x20 * extract<7:0>(v7482))
  t436 = (0x21 * extract<7:0>(v7482))
  t437 = (0x22 * extract<7:0>(v7482))
  t438 = (0x23 * extract<7:0>(v7482))
  t439 = (0x24 * extract<7:0>(v7482))
  t440 = (0x25 * extract<7:0>(v7482))
  t441 = (0x26 * extract<7:0>(v7482))
  t442 = (0x27 * extract<7:0>(v7482))
  t443 = (0x28 * extract<7:0>(v7482))
  t444 = (0x29 * extract<7:0>(v7482))
  t445 = (0x2a * extract<7:0>(v7482))
  t446 = (0x2b * extract<7:0>(v7482))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14259fe36: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141f71c58: mov r13, r12
    r13 = v2673;

    // 0x141f71c5b: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141f71c87: mov rbp, qword ptr [r12 + 0xf0]
    rbp = v2406;

    // 0x141f71cf2: add r8, rax
    r8 = v2796;

    // 0x141f71d31: sub rcx, rax
    rcx = v3015;

    // 0x141f71d4d: add r8, rax
    r8 = v3041;

    // 0x141f71d50: add r8, rdx
    r8 = v3053;

    // 0x141f71d65: mov rsi, rbp
    rsi = v2833;

    // 0x141f71d76: mov rax, rsi
    rax = v3091;

    // 0x141f71d7c: mov rdi, rax
    rdi = v3102;

    // 0x141f71d98: mov rax, rcx
    rax = v3082;

    // 0x141f71da0: add rax, rdi
    rax = v3107;

    // 0x141f71dad: lea rcx, [rax + rcx]
    rcx = v3163;

    // 0x141f71dbd: mov rdi, rax
    rdi = v3155;

    // 0x141f71dd0: add r8, r8
    r8 = v3188;

    // 0x141f71dd3: mov r9, rcx
    r9 = v3165;

    // 0x141f71dd9: sub rcx, r8
    rcx = v3165;

    // 0x141f71ddf: mov r8, rax
    r8 = v3155;

    // 0x141f71e1a: mov r15, rbp
    r15 = v2833;

    // 0x141f71e27: mov rdx, rax
    rdx = v3340;

    // 0x141f71e2e: mov r8, rbp
    r8 = v2833;

    // 0x141f71e3f: mov rcx, r9
    rcx = v3369;

    // 0x141f71e4d: add rcx, r10
    rcx = v3382;

    // 0x141f71e50: mov r11, rcx
    r11 = v3386;

    // 0x141f71e53: add rcx, rdx
    rcx = v3346;

    // 0x141f71ea6: mov r12, rbp
    r12 = v2833;

    // 0x141f71ec8: mov r8, r14
    r8 = v3413;

    // 0x141f71f5b: mov rdi, qword ptr [r13 + 0xc0]
    rdi = v2390;

    // 0x141f71f93: mov r13, qword ptr [rsp + 0x48]
    r13 = v3311;

    // 0x141f71fb5: sub rdx, rax
    rdx = v3963;

    // 0x141f71fca: mov r14, rbp
    r14 = v2833;

    // 0x141f71fd0: mov r15, rbp
    r15 = v2833;

    // 0x141f71fe6: mov r10, r11
    r10 = v4027;

    // 0x141f71ff4: add r10, r8
    r10 = v4040;

    // 0x141f71ffe: mov rdx, rbx
    rdx = v4052;

    // 0x141f72005: add rdx, r10
    rdx = v4044;

    // 0x141f72025: add r12, r12
    r12 = v4091;

    // 0x141f72032: add rdx, r9
    rdx = v4106;

    // 0x141f72035: mov rdi, rdx
    rdi = v4108;

    // 0x141f72038: sub rdx, r12
    rdx = v4108;

    // 0x141f7206c: mov rbp, qword ptr [rsp + 0x30]
    rbp = v2913;

    // 0x141f72075: lea r11, [rax + r13]
    r11 = v3932;

    // 0x141f72079: add r11, rcx
    r11 = v4205;

    // 0x141f72089: mov r12, rsi
    r12 = v4082;

    // 0x141f720dd: mov r14, r12
    r14 = v4357;

    // 0x141f720eb: sub r14, rax
    r14 = v4377;

    // 0x141f720ee: sub r14, rcx
    r14 = v4396;

    // 0x141f720f7: add r14, r11
    r14 = v4207;

    // 0x141f720ff: mov rax, qword ptr [rsp + 0x38]
    rax = v2673;

    // 0x141f72104: mov rax, qword ptr [rax + 0x158]
    rax = v2059;

    // 0x141f72115: mov rdi, rax
    rdi = v4437;

    // 0x141f72118: xor rdi, rdx
    rdi = t1;

    // 0x141f7211b: imul rdi, rdx
    rdi = t2;

    // 0x141f7211f: mov rcx, rdi
    rcx = v4450;

    // 0x141f72122: shr rcx, 0x3c
    rcx = t3;

    // 0x141f72126: mov r10, rdi
    r10 = v4450;

    // 0x141f72129: shr r10, 0x20
    r10 = t4;

    // 0x141f7212d: shr r10, cl
    r10 = t5;

    // 0x141f7213a: mov r9, rax
    r9 = v4437;

    // 0x141f7213d: xor r9, r8
    r9 = t6;

    // 0x141f72140: imul r9, r8
    r9 = t7;

    // 0x141f72144: mov rcx, r9
    rcx = v4490;

    // 0x141f72147: shr rcx, 0x3c
    rcx = t8;

    // 0x141f7214b: mov rsi, r9
    rsi = v4490;

    // 0x141f7214e: shr rsi, 0x20
    rsi = t9;

    // 0x141f72152: shr rsi, cl
    rsi = t10;

    // 0x141f72155: xor r10, rdi
    r10 = t11;

    // 0x141f72158: imul r10, rdx
    r10 = t12;

    // 0x141f7215c: xor rsi, r9
    rsi = t13;

    // 0x141f7215f: imul rsi, r8
    rsi = t14;

    // 0x141f7216d: mov rdi, rax
    rdi = v4437;

    // 0x141f72170: xor rdi, rdx
    rdi = t15;

    // 0x141f72173: imul rdi, rdx
    rdi = t16;

    // 0x141f72177: mov rcx, rdi
    rcx = v4552;

    // 0x141f7217a: shr rcx, 0x3c
    rcx = t17;

    // 0x141f7217e: mov r8, rdi
    r8 = v4552;

    // 0x141f72181: shr r8, 0x20
    r8 = t18;

    // 0x141f72185: shr r8, cl
    r8 = t19;

    // 0x141f72188: xor r8, rdi
    r8 = t20;

    // 0x141f7218b: imul r8, rdx
    r8 = t21;

    // 0x141f7218f: xor r8, rsi
    r8 = t22;

    // 0x141f7219c: mov rdi, rax
    rdi = v4437;

    // 0x141f7219f: xor rdi, rdx
    rdi = t23;

    // 0x141f721a2: imul rdi, rdx
    rdi = t24;

    // 0x141f721a6: mov rcx, rdi
    rcx = v4610;

    // 0x141f721a9: shr rcx, 0x3c
    rcx = t25;

    // 0x141f721ad: mov r9, rdi
    r9 = v4610;

    // 0x141f721b0: shr r9, 0x20
    r9 = t26;

    // 0x141f721b4: shr r9, cl
    r9 = t27;

    // 0x141f721c1: xor rcx, r8
    rcx = t28;

    // 0x141f721c4: xor r9, rdi
    r9 = t29;

    // 0x141f721c7: imul r9, rdx
    r9 = t30;

    // 0x141f721cb: xor r9, rsi
    r9 = t31;

    // 0x141f721d8: xor r8, r9
    r8 = t32;

    // 0x141f721db: xor r10, rsi
    r10 = t33;

    // 0x141f721f0: add rdx, r10
    rdx = t34;

    // 0x141f721f5: or r8, rcx
    r8 = t35;

    // 0x141f721f8: sete dil
    rdi = t36;

    // 0x141f72206: mov r9, rax
    r9 = v4437;

    // 0x141f72209: xor r9, r8
    r9 = t37;

    // 0x141f7220c: imul r9, r8
    r9 = t38;

    // 0x141f72210: mov rcx, r9
    rcx = v4730;

    // 0x141f72213: shr rcx, 0x3c
    rcx = t39;

    // 0x141f72217: mov r10, r9
    r10 = v4730;

    // 0x141f7221a: shr r10, 0x20
    r10 = t40;

    // 0x141f7221e: shr r10, cl
    r10 = t41;

    // 0x141f72221: xor r10, r9
    r10 = t42;

    // 0x141f72224: imul r10, r8
    r10 = t43;

    // 0x141f72228: xor r10, rsi
    r10 = t44;

    // 0x141f7223d: sete cl
    rcx = t45;

    // 0x141f72240: and ecx, edi
    rcx = t46;

    // 0x141f72242: mov rbx, rcx
    rbx = v4792;

    // 0x141f72257: mov r8, rax
    r8 = v4437;

    // 0x141f7225a: xor r8, rdi
    r8 = t47;

    // 0x141f7225d: imul r8, rdi
    r8 = t48;

    // 0x141f72261: mov rcx, r8
    rcx = v4823;

    // 0x141f72264: shr rcx, 0x3c
    rcx = t49;

    // 0x141f72268: mov rsi, r8
    rsi = v4823;

    // 0x141f7226b: shr rsi, 0x20
    rsi = t50;

    // 0x141f7226f: shr rsi, cl
    rsi = t51;

    // 0x141f7227c: mov r10, rax
    r10 = v4437;

    // 0x141f7227f: xor r10, r9
    r10 = t52;

    // 0x141f72282: imul r10, r9
    r10 = t53;

    // 0x141f72286: mov rcx, r10
    rcx = v4863;

    // 0x141f72289: shr rcx, 0x3c
    rcx = t54;

    // 0x141f7228d: mov r11, r10
    r11 = v4863;

    // 0x141f72290: shr r11, 0x20
    r11 = t55;

    // 0x141f72294: shr r11, cl
    r11 = t56;

    // 0x141f72297: xor rsi, r8
    rsi = t57;

    // 0x141f7229a: imul rsi, rdi
    rsi = t58;

    // 0x141f7229e: xor r11, r10
    r11 = t59;

    // 0x141f722a1: imul r11, r9
    r11 = t60;

    // 0x141f722a5: xor r11, rsi
    r11 = t61;

    // 0x141f722b2: xor r8, r11
    r8 = t62;

    // 0x141f722bf: mov r9, rax
    r9 = v4437;

    // 0x141f722c2: xor r9, rdi
    r9 = t63;

    // 0x141f722c5: imul r9, rdi
    r9 = t64;

    // 0x141f722c9: mov rcx, r9
    rcx = v4941;

    // 0x141f722cc: shr rcx, 0x3c
    rcx = t65;

    // 0x141f722d0: mov r10, r9
    r10 = v4941;

    // 0x141f722d3: shr r10, 0x20
    r10 = t66;

    // 0x141f722d7: shr r10, cl
    r10 = t67;

    // 0x141f722da: xor r10, r9
    r10 = t68;

    // 0x141f722dd: imul r10, rdi
    r10 = t69;

    // 0x141f722e1: xor r10, rsi
    r10 = t70;

    // 0x141f722ee: xor rcx, r10
    rcx = t71;

    // 0x141f722f1: imul rdx, rbx
    rdx = t72;

    // 0x141f722f5: mov r11, qword ptr [rsp + 8]
    r11 = v2792;

    // 0x141f722fd: mov r15, qword ptr [rsp]
    r15 = v2820;

    // 0x141f72313: sub rdi, rdx
    rdi = t73;

    // 0x141f7231a: or rcx, r8
    rcx = t74;

    // 0x141f7231d: sete bl
    rbx = t75;

    // 0x141f7232a: mov r9, rax
    r9 = v4437;

    // 0x141f7232d: xor r9, r8
    r9 = t76;

    // 0x141f72330: imul r9, r8
    r9 = t77;

    // 0x141f72334: mov rcx, r9
    rcx = v5059;

    // 0x141f72337: shr rcx, 0x3c
    rcx = t78;

    // 0x141f7233b: mov r10, r9
    r10 = v5059;

    // 0x141f7233e: shr r10, 0x20
    r10 = t79;

    // 0x141f72342: shr r10, cl
    r10 = t80;

    // 0x141f72345: xor r10, r9
    r10 = t81;

    // 0x141f72348: imul r10, r8
    r10 = t82;

    // 0x141f7234c: mov r8, r15
    r8 = v5005;

    // 0x141f72352: xor r10, rsi
    r10 = t83;

    // 0x141f72368: sete r12b
    r12 = t84;

    // 0x141f72385: mov r9, rax
    r9 = v4437;

    // 0x141f72388: xor r9, r8
    r9 = t85;

    // 0x141f7238b: imul r9, r8
    r9 = t86;

    // 0x141f7238f: mov rcx, r9
    rcx = v5160;

    // 0x141f72392: shr rcx, 0x3c
    rcx = t87;

    // 0x141f72396: mov r10, r9
    r10 = v5160;

    // 0x141f72399: shr r10, 0x20
    r10 = t88;

    // 0x141f7239d: shr r10, cl
    r10 = t89;

    // 0x141f723a0: xor r10, r9
    r10 = t90;

    // 0x141f723a3: imul r10, r8
    r10 = t91;

    // 0x141f723a7: xor r10, rsi
    r10 = t92;

    // 0x141f723aa: add rdi, rdx
    rdi = v4997;

    // 0x141f723ad: sub r10, rdi
    r10 = t93;

    // 0x141f723ba: add r15, r10
    r15 = t94;

    // 0x141f723c1: add r15, rdi
    r15 = v5207;

    // 0x141f723ce: mov rdi, rax
    rdi = v4437;

    // 0x141f723d1: xor rdi, rsi
    rdi = t95;

    // 0x141f723d4: imul rdi, rsi
    rdi = t96;

    // 0x141f723d8: mov rcx, rdi
    rcx = v5256;

    // 0x141f723db: shr rcx, 0x3c
    rcx = t97;

    // 0x141f723df: mov rdx, rdi
    rdx = v5256;

    // 0x141f723e2: shr rdx, 0x20
    rdx = t98;

    // 0x141f723e6: shr rdx, cl
    rdx = t99;

    // 0x141f723f3: mov r9, rax
    r9 = v4437;

    // 0x141f723f6: xor r9, r8
    r9 = t100;

    // 0x141f723f9: imul r9, r8
    r9 = t101;

    // 0x141f723fd: mov rcx, r9
    rcx = v5296;

    // 0x141f72400: shr rcx, 0x3c
    rcx = t102;

    // 0x141f72404: mov r10, r9
    r10 = v5296;

    // 0x141f72407: shr r10, 0x20
    r10 = t103;

    // 0x141f7240b: shr r10, cl
    r10 = t104;

    // 0x141f7240e: xor rdx, rdi
    rdx = t105;

    // 0x141f72411: imul rdx, rsi
    rdx = t106;

    // 0x141f72415: xor r10, r9
    r10 = t107;

    // 0x141f72418: imul r10, r8
    r10 = t108;

    // 0x141f7241c: xor r10, rdx
    r10 = t109;

    // 0x141f72429: xor rsi, r10
    rsi = t110;

    // 0x141f72436: mov r8, rax
    r8 = v4437;

    // 0x141f72439: xor r8, rdi
    r8 = t111;

    // 0x141f7243c: imul r8, rdi
    r8 = t112;

    // 0x141f72440: mov rcx, r8
    rcx = v5374;

    // 0x141f72443: shr rcx, 0x3c
    rcx = t113;

    // 0x141f72447: mov r9, r8
    r9 = v5374;

    // 0x141f7244a: shr r9, 0x20
    r9 = t114;

    // 0x141f7244e: shr r9, cl
    r9 = t115;

    // 0x141f72451: xor r9, r8
    r9 = t116;

    // 0x141f72454: imul r9, rdi
    r9 = t117;

    // 0x141f72458: xor r9, rdx
    r9 = t118;

    // 0x141f72465: xor rcx, r9
    rcx = t119;

    // 0x141f7246b: mov r9, rbp
    r9 = v4199;

    // 0x141f7247b: sub r13, r15
    r13 = t120;

    // 0x141f7248a: or rcx, rsi
    rcx = t121;

    // 0x141f7248d: sete bl
    rbx = t122;

    // 0x141f7249a: mov rdi, rax
    rdi = v4437;

    // 0x141f7249d: xor rdi, rsi
    rdi = t123;

    // 0x141f724a0: imul rdi, rsi
    rdi = t124;

    // 0x141f724a4: mov rcx, rdi
    rcx = v5488;

    // 0x141f724a7: shr rcx, 0x3c
    rcx = t125;

    // 0x141f724ab: mov r8, rdi
    r8 = v5488;

    // 0x141f724ae: shr r8, 0x20
    r8 = t126;

    // 0x141f724b2: shr r8, cl
    r8 = t127;

    // 0x141f724b8: xor r8, rdi
    r8 = t128;

    // 0x141f724bb: imul r8, rsi
    r8 = t129;

    // 0x141f724bf: xor r8, rdx
    r8 = t130;

    // 0x141f724d1: sete sil
    rsi = t131;

    // 0x141f724d5: mov r8, rsi
    r8 = v5559;

    // 0x141f724e2: xor rax, rdi
    rax = t132;

    // 0x141f724e5: imul rax, rdi
    rax = t133;

    // 0x141f724e9: mov rcx, rax
    rcx = v5572;

    // 0x141f724ec: shr rcx, 0x3c
    rcx = t134;

    // 0x141f724f0: mov rsi, rax
    rsi = v5572;

    // 0x141f724f3: shr rsi, 0x20
    rsi = t135;

    // 0x141f724f7: shr rsi, cl
    rsi = t136;

    // 0x141f72505: xor rsi, rax
    rsi = t137;

    // 0x141f72508: imul rsi, rdi
    rsi = t138;

    // 0x141f7250c: xor rsi, rdx
    rsi = t139;

    // 0x141f7250f: sub rsi, r15
    rsi = t140;

    // 0x141f72512: sub rsi, r13
    rsi = v5639;

    // 0x141f72515: mov rbp, qword ptr [rsp + 0x38]
    rbp = v2673;

    // 0x141f72528: mov r9, r14
    r9 = v5657;

    // 0x141f72532: mov rcx, r9
    rcx = v5670;

    // 0x141f72539: mov rax, r9
    rax = v5670;

    // 0x141f7254d: add rdi, rsi
    rdi = t141;

    // 0x141f72561: mov rsi, r14
    rsi = v5657;

    // 0x141f7256b: mov rcx, rsi
    rcx = v5731;

    // 0x141f72572: mov r9, rsi
    r9 = v5731;

    // 0x141f7259d: mov r10, r14
    r10 = v5657;

    // 0x141f725a7: mov rcx, r10
    rcx = v5798;

    // 0x141f725ae: mov rsi, r10
    rsi = v5798;

    // 0x141f725cc: mov r10, r14
    r10 = v5657;

    // 0x141f725db: mov rcx, r10
    rcx = v5867;

    // 0x141f725e2: mov r11, r10
    r11 = v5867;

    // 0x141f72617: mov r8, qword ptr [rsp + 0x10]
    r8 = v2993;

    // 0x141f72627: add rsi, r15
    rsi = v5237;

    // 0x141f72634: sub rdx, rsi
    rdx = t142;

    // 0x141f7264e: mov r12, r10
    r12 = v6005;

    // 0x141f7265b: mov r10, r14
    r10 = v5657;

    // 0x141f72665: mov rcx, r10
    rcx = v6020;

    // 0x141f7266c: mov rbx, r10
    rbx = v6020;

    // 0x141f72676: mov rcx, rbp
    rcx = v5655;

    // 0x141f72679: mov rbp, qword ptr [rbp]
    rbp = v2710;

    // 0x141f72685: mov r11, qword ptr [rcx + 8]
    r11 = v2048;

    // 0x141f7268e: mov r11, qword ptr [rcx + 0x30]
    r11 = v2050;

    // 0x141f72696: mov r11, qword ptr [rcx + 0x88]
    r11 = v2058;

    // 0x141f726a5: mov r11, qword ptr [rcx + 0xe8]
    r11 = v2051;

    // 0x141f726b4: mov r11, qword ptr [rcx + 0x120]
    r11 = v2057;

    // 0x141f726c3: mov r11, qword ptr [rcx + 0x150]
    r11 = v2403;

    // 0x141f726d2: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x141f726eb: mov r11, qword ptr [rsp + 0x28]
    r11 = v3061;

    // 0x141f726f0: mov r14, qword ptr [rsp + 0x20]
    r14 = v4416;

    // 0x141f7270e: mov rax, rbx
    rax = v6190;

    // 0x141f72711: sub rax, r15
    rax = t143;

    // 0x141f72714: sub rax, r13
    rax = v6210;

    // 0x141f72717: sub rax, rdi
    rax = v6218;

    // 0x141f7271a: sub rax, rdx
    rax = v6226;

    // 0x141f72727: add rcx, rax
    rcx = t144;

    // 0x141f7272a: add rsi, rbp
    rsi = t145;

    // 0x141f7272d: add rsi, rdx
    rsi = v6252;

    // 0x141f7273a: add rax, rsi
    rax = t146;

    // 0x141f72746: add rax, rcx
    rax = v6270;

    // 0x141f72758: mov rdx, qword ptr [rsp + 0xc0]
    rdx = v4792;

    // 0x141f72760: imul r13, rdx
    r13 = t147;

    // 0x141f7276e: add rcx, r13
    rcx = t148;

    // 0x141f72771: mov rax, qword ptr [rsp + 0x18]
    rax = v5007;

    // 0x141f7277f: sub r13, rcx
    r13 = v6316;

    // 0x141f7278c: add rdi, r13
    rdi = t149;

    // 0x141f7278f: mov rcx, qword ptr [rsp + 0xb8]
    rcx = v5131;

    // 0x141f727a0: or rcx, rax
    rcx = v6330;

    // 0x141f727b2: mov rcx, qword ptr [rsp + 8]
    rcx = v2792;

    // 0x141f727f8: mov rcx, qword ptr [rsp + 0x50]
    rcx = v2883;

    // 0x141f727fd: or rcx, rax
    rcx = v6461;

    // 0x141f72800: mov rax, qword ptr [rsp + 0x78]
    rax = v5657;

    // 0x141f72805: mov rsi, qword ptr [rsp]
    rsi = v6077;

    // 0x141f72809: sub rsi, rax
    rsi = t150;

    // 0x141f7280c: mov r15, qword ptr [rsp + 0x58]
    r15 = v5974;

    // 0x141f72811: or r12, r15
    r12 = v6482;

    // 0x141f72819: mov r14, qword ptr [rsp + 0x30]
    r14 = v5603;

    // 0x141f7281e: or rcx, r14
    rcx = v6463;

    // 0x141f72821: or rcx, r12
    rcx = v6504;

    // 0x141f72829: imul rsi, rcx
    rsi = v6474;

    // 0x141f7282d: add rsi, rax
    rsi = t151;

    // 0x141f72837: mov r12, qword ptr [rsp + 0x70]
    r12 = v6064;

    // 0x141f7283c: sub r12, r10
    r12 = t152;

    // 0x141f7283f: mov rbx, qword ptr [rsp + 0x40]
    rbx = v2833;

    // 0x141f7284e: imul rbx, rdx
    rbx = t153;

    // 0x141f7285c: imul r11, rdx
    r11 = t154;

    // 0x141f72860: imul rdx, r12
    rdx = t155;

    // 0x141f72864: add r10, rdx
    r10 = t156;

    // 0x141f72871: mov rsi, qword ptr [rsp + 0x80]
    rsi = v6116;

    // 0x141f72879: imul rax, rsi
    rax = t157;

    // 0x141f7287d: sub rsi, r10
    rsi = t158;

    // 0x141f72880: add r8, rsi
    r8 = t159;

    // 0x141f72889: add r9, rsi
    r9 = t160;

    // 0x141f7288c: sub r9, r8
    r9 = v6635;

    // 0x141f72899: add rcx, r9
    rcx = t161;

    // 0x141f7289c: add rdx, r8
    rdx = v6595;

    // 0x141f7289f: sub r12, rdx
    r12 = t162;

    // 0x141f728a2: add rdi, rsi
    rdi = t163;

    // 0x141f728ab: sub r12, rcx
    r12 = v6669;

    // 0x141f728b2: sub rdi, r8
    rdi = v6677;

    // 0x141f728b5: sub rdi, rcx
    rdi = v6701;

    // 0x141f728b8: sub rdi, r12
    rdi = v6709;

    // 0x141f728c5: add rdx, rdi
    rdx = t164;

    // 0x141f728c8: sub rax, r10
    rax = t165;

    // 0x141f728cb: lea rsi, [r10 + r8]
    rsi = v6599;

    // 0x141f728cf: sub rax, r8
    rax = v6735;

    // 0x141f728d2: add rsi, rcx
    rsi = v6743;

    // 0x141f728d5: sub rax, rcx
    rax = v6745;

    // 0x141f728d8: add rsi, r12
    rsi = v6753;

    // 0x141f728db: sub rax, r12
    rax = v6761;

    // 0x141f728e2: add rsi, rdx
    rsi = v6769;

    // 0x141f728e5: sub rax, rdx
    rax = v6777;

    // 0x141f728f2: add rcx, rax
    rcx = t166;

    // 0x141f728fb: add rcx, rsi
    rcx = v6789;

    // 0x141f728fe: mov r12, qword ptr [rsp + 0x38]
    r12 = v2673;

    // 0x141f72903: mov rax, qword ptr [rsp + 0x10]
    rax = v6293;

    // 0x141f72911: mov rax, qword ptr [rsp]
    rax = v6533;

    // 0x141f7291a: mov rcx, qword ptr [rsp + 0x88]
    rcx = v6103;

    // 0x141f72922: sub rcx, rbp
    rcx = t167;

    // 0x141f7292f: add rax, rcx
    rax = t168;

    // 0x141f72932: imul rax, qword ptr [rsp + 0x50]
    rax = v6878;

    // 0x141f72945: add rcx, rax
    rcx = t169;

    // 0x141f72950: mov r9, qword ptr [rsp + 0x48]
    r9 = v3311;

    // 0x141f72955: lea rcx, [rbx + r9]
    rcx = t170;

    // 0x141f72959: mov r8, qword ptr [rsp + 0xe0]
    r8 = v3914;

    // 0x141f72961: sub r8, rcx
    r8 = t171;

    // 0x141f72964: mov rbp, qword ptr [rsp + 0x18]
    rbp = v6382;

    // 0x141f7296d: mov rdx, qword ptr [rsp + 0x30]
    rdx = v5603;

    // 0x141f72972: mov r14, qword ptr [rsp + 8]
    r14 = v6484;

    // 0x141f72977: or r14, rdx
    r14 = v6939;

    // 0x141f7297a: sub r13, qword ptr [rsp + 0x28]
    r13 = v6347;

    // 0x141f72989: add rdi, r13
    rdi = t172;

    // 0x141f7298c: mov r15, qword ptr [rsp + 0x60]
    r15 = v5451;

    // 0x141f72995: sub r13, rdi
    r13 = v6950;

    // 0x141f729a2: add rax, r13
    rax = t173;

    // 0x141f729a9: or rdx, r15
    rdx = v6968;

    // 0x141f729ac: add rbx, r8
    rbx = v6585;

    // 0x141f729af: mov rsi, qword ptr [rsp + 0x40]
    rsi = v6566;

    // 0x141f729b4: sub rsi, rbx
    rsi = t174;

    // 0x141f729ce: mov r10, qword ptr [rsp + 0xd0]
    r10 = v4377;

    // 0x141f729d6: sub r10, rbx
    r10 = t175;

    // 0x141f729d9: add rbx, r9
    rbx = t176;

    // 0x141f729dc: sub rdx, rbx
    rdx = t177;

    // 0x141f729df: add r8, rcx
    r8 = v6921;

    // 0x141f729e2: sub r10, rsi
    r10 = v7033;

    // 0x141f729e5: sub rdx, rsi
    rdx = v7049;

    // 0x141f729e8: add r8, rsi
    r8 = v7057;

    // 0x141f729eb: mov rbx, qword ptr [rsp + 0x58]
    rbx = v5974;

    // 0x141f729f4: sub rdx, r10
    rdx = v7073;

    // 0x141f729f7: add r8, r10
    r8 = v7081;

    // 0x141f729fa: mov r9, qword ptr [rsp + 0x20]
    r9 = v6172;

    // 0x141f72a03: add r8, rdx
    r8 = v7103;

    // 0x141f72a0e: mov rdx, qword ptr [rsp + 0x98]
    rdx = v6142;

    // 0x141f72a16: mov rsi, qword ptr [rsp + 0xa0]
    rsi = v6129;

    // 0x141f72a1e: sub rsi, rdx
    rsi = t178;

    // 0x141f72a25: mov rcx, qword ptr [rsp + 0xb0]
    rcx = v6090;

    // 0x141f72a2d: sub rcx, rdx
    rcx = t179;

    // 0x141f72a30: sub rcx, rsi
    rcx = v7154;

    // 0x141f72a37: add rcx, rsi
    rcx = v7148;

    // 0x141f72a3a: add rdx, rcx
    rdx = v7136;

    // 0x141f72a44: add rcx, rdx
    rcx = v7182;

    // 0x141f72a4f: mov rdx, qword ptr [rsp + 0xe8]
    rdx = v3854;

    // 0x141f72a57: mov r8, qword ptr [rsp + 0xc8]
    r8 = v4675;

    // 0x141f72a5f: mov rsi, qword ptr [rsp + 0xa8]
    rsi = v6190;

    // 0x141f72a67: sub rsi, r8
    rsi = t180;

    // 0x141f72a6a: sub rsi, rdx
    rsi = t181;

    // 0x141f72a77: add rcx, rsi
    rcx = t182;

    // 0x141f72a7a: mov r10, qword ptr [rsp + 0x90]
    r10 = v6051;

    // 0x141f72a85: mov rsi, rdx
    rsi = v7221;

    // 0x141f72a88: add r10, r8
    r10 = t183;

    // 0x141f72a95: add rdx, r10
    rdx = t184;

    // 0x141f72a9c: add rdx, rcx
    rdx = v7275;

    // 0x141f72aa7: sub r13, rax
    r13 = v6974;

    // 0x141f72ab4: add rcx, r13
    rcx = t185;

    // 0x141f72abb: sub r13, rcx
    r13 = v7306;

    // 0x141f72ac8: add rdx, r13
    rdx = t186;

    // 0x141f72acf: add r11, rsi
    r11 = t187;

    // 0x141f72ad2: add r11, qword ptr [rsp + 0x68]
    r11 = v7350;

    // 0x141f72ad7: add r11, qword ptr [rsp + 0x28]
    r11 = v7358;

    // 0x141f72adc: add r11, rdi
    r11 = v7366;

    // 0x141f72adf: add r11, rax
    r11 = v7374;

    // 0x141f72ae2: add r11, rcx
    r11 = v7382;

    // 0x141f72ae5: add r11, rdx
    r11 = v7390;

    // 0x141f72af2: add rax, r11
    rax = t188;

    // 0x141f72af5: add rax, qword ptr [rsp + 0x10]
    rax = t189;

    // 0x141f72b01: pop rbp
    rbp = v2057;

    // 0x1403bb6bf: mov rsp, r12
    rsp = v6827;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6819;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6853;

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
    r9 = v6900;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7117;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdx = v7202;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bb6cf: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t190;
    *(uint8_t*)0x7fff001fee4e = t191;
    *(uint8_t*)0x7fff001fee4d = t192;
    *(uint8_t*)0x7fff001fee4c = t193;
    *(uint8_t*)0x7fff001fee4b = t194;
    *(uint8_t*)0x7fff001fee4a = t195;
    *(uint8_t*)0x7fff001fee49 = t196;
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
    *(uint8_t*)0x7fff001fee77 = t197;
    *(uint8_t*)0x7fff001fee76 = t198;
    *(uint8_t*)0x7fff001fee75 = t199;
    *(uint8_t*)0x7fff001fee74 = t200;
    *(uint8_t*)0x7fff001fee73 = t201;
    *(uint8_t*)0x7fff001fee72 = t202;
    *(uint8_t*)0x7fff001fee71 = t203;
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
    *(uint8_t*)0x7fff001fee97 = t204;
    *(uint8_t*)0x7fff001fee96 = t205;
    *(uint8_t*)0x7fff001fee95 = t206;
    *(uint8_t*)0x7fff001fee94 = t207;
    *(uint8_t*)0x7fff001fee93 = t208;
    *(uint8_t*)0x7fff001fee92 = t209;
    *(uint8_t*)0x7fff001fee91 = t210;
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
    *(uint8_t*)0x7fff001feecf = t211;
    *(uint8_t*)0x7fff001feece = t212;
    *(uint8_t*)0x7fff001feecd = t213;
    *(uint8_t*)0x7fff001feecc = t214;
    *(uint8_t*)0x7fff001feecb = t215;
    *(uint8_t*)0x7fff001feeca = t216;
    *(uint8_t*)0x7fff001feec9 = t217;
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
    *(uint8_t*)0x7fff001fee27 = t218;
    *(uint8_t*)0x7fff001fee26 = t219;
    *(uint8_t*)0x7fff001fee25 = t220;
    *(uint8_t*)0x7fff001fee24 = t221;
    *(uint8_t*)0x7fff001fee23 = t222;
    *(uint8_t*)0x7fff001fee22 = t223;
    *(uint8_t*)0x7fff001fee21 = t224;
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
    *(uint8_t*)0x7fff001fef2f = t225;
    *(uint8_t*)0x7fff001fef2e = t226;
    *(uint8_t*)0x7fff001fef2d = t227;
    *(uint8_t*)0x7fff001fef2c = t228;
    *(uint8_t*)0x7fff001fef2b = t229;
    *(uint8_t*)0x7fff001fef2a = t230;
    *(uint8_t*)0x7fff001fef29 = t231;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t232;
    *(uint8_t*)0x7fff001fef3e = t233;
    *(uint8_t*)0x7fff001fef3d = t234;
    *(uint8_t*)0x7fff001fef3c = t235;
    *(uint8_t*)0x7fff001fef3b = t236;
    *(uint8_t*)0x7fff001fef3a = t237;
    *(uint8_t*)0x7fff001fef39 = t238;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t239;
    *(uint8_t*)0x7fff001fef46 = t240;
    *(uint8_t*)0x7fff001fef45 = t241;
    *(uint8_t*)0x7fff001fef44 = t242;
    *(uint8_t*)0x7fff001fef43 = t243;
    *(uint8_t*)0x7fff001fef42 = t244;
    *(uint8_t*)0x7fff001fef41 = t245;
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
    *(uint8_t*)0x7fff001fef67 = t246;
    *(uint8_t*)0x7fff001fef66 = t247;
    *(uint8_t*)0x7fff001fef65 = t248;
    *(uint8_t*)0x7fff001fef64 = t249;
    *(uint8_t*)0x7fff001fef63 = t250;
    *(uint8_t*)0x7fff001fef62 = t251;
    *(uint8_t*)0x7fff001fef61 = t252;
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
    *(uint8_t*)0x7fff001fef97 = t253;
    *(uint8_t*)0x7fff001fef96 = t254;
    *(uint8_t*)0x7fff001fef95 = t255;
    *(uint8_t*)0x7fff001fef94 = t256;
    *(uint8_t*)0x7fff001fef93 = t257;
    *(uint8_t*)0x7fff001fef92 = t258;
    *(uint8_t*)0x7fff001fef91 = t259;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t260;
    *(uint8_t*)0x7fff001fef9e = t261;
    *(uint8_t*)0x7fff001fef9d = t262;
    *(uint8_t*)0x7fff001fef9c = t263;
    *(uint8_t*)0x7fff001fef9b = t264;
    *(uint8_t*)0x7fff001fef9a = t265;
    *(uint8_t*)0x7fff001fef99 = t266;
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
    *(uint8_t*)0x7fff001fefb7 = t267;
    *(uint8_t*)0x7fff001fefb6 = t268;
    *(uint8_t*)0x7fff001fefb5 = t269;
    *(uint8_t*)0x7fff001fefb4 = t270;
    *(uint8_t*)0x7fff001fefb3 = t271;
    *(uint8_t*)0x7fff001fefb2 = t272;
    *(uint8_t*)0x7fff001fefb1 = t273;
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

    // 0x140393520: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14259fe47: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14259fe58: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141f71c50: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141f71c7c: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xff52345e3038dbfe;

    // 0x141f71c83: mov qword ptr [rsp], rsi
    *(uint64_t*)0x7fff001fed40 = v2820;

    // 0x141f71cbc: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb47b59da9bd152f9;

    // 0x141f71cc3: mov qword ptr [rsp + 0x50], rdi
    *(uint64_t*)0x7fff001fed90 = v2883;

    // 0x141f71cd4: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xb47b59da9bd152fa;

    // 0x141f71cdb: mov qword ptr [rsp + 0x30], rdi
    *(uint64_t*)0x7fff001fed70 = v2913;

    // 0x141f71ced: mov qword ptr [rsp + 8], rdx
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141f71d15: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x91509e90728aac96;

    // 0x141f71d1c: mov qword ptr [rsp + 0x10], rdi
    *(uint64_t*)0x7fff001fed50 = v2993;

    // 0x141f71d53: mov qword ptr [rsp + 0x28], r8
    *(uint64_t*)0x7fff001fed68 = v3061;

    // 0x141f71df2: cmp r9, rdi
    *(bytes<0>*)<sym> = v3205;

    // 0x141f71dfc: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f71e10: mov qword ptr [rsp + 0x48], r8
    *(uint8_t*)0x7fff001fed8f = 0xaf;
    *(uint8_t*)0x7fff001fed8e = 0x80;
    *(uint8_t*)0x7fff001fed8d = 0x68;
    *(uint8_t*)0x7fff001fed8c = 0x9b;
    *(uint8_t*)0x7fff001fed8b = 0x3e;
    *(uint8_t*)0x7fff001fed8a = 0xaf;
    *(uint8_t*)0x7fff001fed89 = 0xcd;
    *(uint64_t*)0x7fff001fed88 = v3311;

    // 0x141f71e71: mov qword ptr [rsp + 0x38], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141f71e90: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f71e98: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f71ed3: cmp r11, r10
    *(bytes<0>*)<sym> = v3406;

    // 0x141f71ed9: cmp r14, r11
    *(bytes<0>*)<sym> = v3413;

    // 0x141f71f28: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f71f3e: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f71f4a: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f71f53: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f71f62: mov qword ptr [rsp + 0xe8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint64_t*)0x7fff001fee28 = v3854;

    // 0x141f71f8b: mov qword ptr [rsp + 0xe0], rax
    *(uint8_t*)0x7fff001fee27 = 0x95;
    *(uint8_t*)0x7fff001fee26 = 0x90;
    *(uint8_t*)0x7fff001fee25 = 0xd9;
    *(uint8_t*)0x7fff001fee24 = 0xcc;
    *(uint8_t*)0x7fff001fee23 = 0x78;
    *(uint8_t*)0x7fff001fee22 = 0xbe;
    *(uint8_t*)0x7fff001fee21 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v3914;

    // 0x141f71fd3: mov qword ptr [rsp + 0x40], rbp
    *(uint64_t*)0x7fff001fed80 = v2833;

    // 0x141f72093: cmp r8, r10
    *(bytes<0>*)<sym> = v4040;

    // 0x141f7209a: cmp rsi, r10
    *(bytes<0>*)<sym> = v4082;

    // 0x141f720b8: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f720c1: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141f720d5: mov qword ptr [rsp + 0xd8], r12
    *(uint8_t*)0x7fff001fee1f = 0x6f;
    *(uint8_t*)0x7fff001fee1e = 0xe6;
    *(uint8_t*)0x7fff001fee1d = 0xd8;
    *(uint8_t*)0x7fff001fee1c = 0xf5;
    *(uint8_t*)0x7fff001fee1b = 0xea;
    *(uint8_t*)0x7fff001fee1a = 0x74;
    *(uint8_t*)0x7fff001fee19 = 0x63;
    *(uint64_t*)0x7fff001fee18 = v4357;

    // 0x141f720e3: mov qword ptr [rsp + 0xd0], r14
    *(uint8_t*)0x7fff001fee17 = 0xc0;
    *(uint8_t*)0x7fff001fee16 = 0x66;
    *(uint8_t*)0x7fff001fee15 = 0x70;
    *(uint8_t*)0x7fff001fee14 = 0x5a;
    *(uint8_t*)0x7fff001fee13 = 0xab;
    *(uint8_t*)0x7fff001fee12 = 0xc4;
    *(uint8_t*)0x7fff001fee11 = 0x96;
    *(uint64_t*)0x7fff001fee10 = v4377;

    // 0x141f720fa: mov qword ptr [rsp + 0x20], r14
    *(uint64_t*)0x7fff001fed60 = v4416;

    // 0x141f721de: mov qword ptr [rsp + 0xc8], r10
    *(uint8_t*)0x7fff001fee0f = t274;
    *(uint8_t*)0x7fff001fee0e = t275;
    *(uint8_t*)0x7fff001fee0d = t276;
    *(uint8_t*)0x7fff001fee0c = t277;
    *(uint8_t*)0x7fff001fee0b = t278;
    *(uint8_t*)0x7fff001fee0a = t279;
    *(uint8_t*)0x7fff001fee09 = t280;
    *(uint64_t*)0x7fff001fee08 = v4675;

    // 0x141f72235: cmp r10, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x141f72240: and ecx, edi
    *(bytes<0>*)<sym> = t282;

    // 0x141f72245: mov qword ptr [rsp + 0xc0], rcx
    *(uint8_t*)0x7fff001fee07 = t283;
    *(uint8_t*)0x7fff001fee06 = t284;
    *(uint8_t*)0x7fff001fee05 = t285;
    *(uint8_t*)0x7fff001fee04 = t286;
    *(uint8_t*)0x7fff001fee03 = t287;
    *(uint8_t*)0x7fff001fee02 = t288;
    *(uint8_t*)0x7fff001fee01 = t289;
    *(uint64_t*)0x7fff001fee00 = v4792;

    // 0x141f72304: mov qword ptr [rsp + 0x18], r9
    *(uint64_t*)0x7fff001fed58 = v5007;

    // 0x141f7235f: cmp r10, rcx
    *(bytes<0>*)<sym> = t290;

    // 0x141f72373: mov qword ptr [rsp + 0xb8], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5131;

    // 0x141f72481: mov qword ptr [rsp + 0x60], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5451;

    // 0x141f724ce: cmp r8, rcx
    *(bytes<0>*)<sym> = t291;

    // 0x141f72500: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5603;

    // 0x141f725cf: mov qword ptr [rsp + 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v5657;

    // 0x141f7263b: mov qword ptr [rsp + 0x58], r10
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5974;

    // 0x141f7267d: mov qword ptr [rsp + 0x90], rbp
    *(uint8_t*)0x7fff001fedd7 = 0x2;
    *(uint8_t*)0x7fff001fedd6 = 0x5c;
    *(uint8_t*)0x7fff001fedd5 = 0xf2;
    *(uint8_t*)0x7fff001fedd4 = 0x99;
    *(uint8_t*)0x7fff001fedd3 = 0x56;
    *(uint8_t*)0x7fff001fedd2 = 0x5e;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v6051;

    // 0x141f72689: mov qword ptr [rsp + 0x70], r11
    *(uint8_t*)0x7fff001fedb7 = t292;
    *(uint8_t*)0x7fff001fedb6 = t293;
    *(uint8_t*)0x7fff001fedb5 = t294;
    *(uint8_t*)0x7fff001fedb4 = t295;
    *(uint8_t*)0x7fff001fedb3 = t296;
    *(uint8_t*)0x7fff001fedb2 = t297;
    *(uint8_t*)0x7fff001fedb1 = t298;
    *(uint64_t*)0x7fff001fedb0 = v6064;

    // 0x141f72692: mov qword ptr [rsp], r11
    *(uint8_t*)0x7fff001fed47 = t299;
    *(uint8_t*)0x7fff001fed46 = t300;
    *(uint8_t*)0x7fff001fed45 = t301;
    *(uint8_t*)0x7fff001fed44 = t302;
    *(uint8_t*)0x7fff001fed43 = t303;
    *(uint8_t*)0x7fff001fed42 = t304;
    *(uint8_t*)0x7fff001fed41 = t305;
    *(uint64_t*)0x7fff001fed40 = v6077;

    // 0x141f7269d: mov qword ptr [rsp + 0xb0], r11
    *(uint8_t*)0x7fff001fedf7 = t306;
    *(uint8_t*)0x7fff001fedf6 = t307;
    *(uint8_t*)0x7fff001fedf5 = t308;
    *(uint8_t*)0x7fff001fedf4 = t309;
    *(uint8_t*)0x7fff001fedf3 = t310;
    *(uint8_t*)0x7fff001fedf2 = t311;
    *(uint8_t*)0x7fff001fedf1 = t312;
    *(uint64_t*)0x7fff001fedf0 = v6090;

    // 0x141f726ac: mov qword ptr [rsp + 0x88], r11
    *(uint8_t*)0x7fff001fedcf = t313;
    *(uint8_t*)0x7fff001fedce = t314;
    *(uint8_t*)0x7fff001fedcd = t315;
    *(uint8_t*)0x7fff001fedcc = t316;
    *(uint8_t*)0x7fff001fedcb = t317;
    *(uint8_t*)0x7fff001fedca = t318;
    *(uint8_t*)0x7fff001fedc9 = t319;
    *(uint64_t*)0x7fff001fedc8 = v6103;

    // 0x141f726bb: mov qword ptr [rsp + 0x80], r11
    *(uint8_t*)0x7fff001fedc7 = t320;
    *(uint8_t*)0x7fff001fedc6 = t321;
    *(uint8_t*)0x7fff001fedc5 = t322;
    *(uint8_t*)0x7fff001fedc4 = t323;
    *(uint8_t*)0x7fff001fedc3 = t324;
    *(uint8_t*)0x7fff001fedc2 = t325;
    *(uint8_t*)0x7fff001fedc1 = t326;
    *(uint64_t*)0x7fff001fedc0 = v6116;

    // 0x141f726ca: mov qword ptr [rsp + 0xa0], r11
    *(uint8_t*)0x7fff001fede7 = t327;
    *(uint8_t*)0x7fff001fede6 = t328;
    *(uint8_t*)0x7fff001fede5 = t329;
    *(uint8_t*)0x7fff001fede4 = t330;
    *(uint8_t*)0x7fff001fede3 = t331;
    *(uint8_t*)0x7fff001fede2 = t332;
    *(uint8_t*)0x7fff001fede1 = t333;
    *(uint64_t*)0x7fff001fede0 = v6129;

    // 0x141f726d9: mov qword ptr [rsp + 0x98], r11
    *(uint8_t*)0x7fff001feddf = t334;
    *(uint8_t*)0x7fff001fedde = t335;
    *(uint8_t*)0x7fff001feddd = t336;
    *(uint8_t*)0x7fff001feddc = t337;
    *(uint8_t*)0x7fff001feddb = t338;
    *(uint8_t*)0x7fff001fedda = t339;
    *(uint8_t*)0x7fff001fedd9 = t340;
    *(uint64_t*)0x7fff001fedd8 = v6142;

    // 0x141f726f5: mov qword ptr [rcx + r11], r14
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v6159;

    // 0x141f72706: mov qword ptr [rsp + 0xa8], rbx
    *(uint8_t*)0x7fff001fedef = 0x18;
    *(uint8_t*)0x7fff001fedee = 0x7c;
    *(uint8_t*)0x7fff001feded = 0x93;
    *(uint8_t*)0x7fff001fedec = 0x7a;
    *(uint8_t*)0x7fff001fedeb = 0xac;
    *(uint8_t*)0x7fff001fedea = 0x29;
    *(uint8_t*)0x7fff001fede9 = 0x1b;
    *(uint64_t*)0x7fff001fede8 = v6190;

    // 0x141f72741: mov qword ptr [rsp + 0x20], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6172;

    // 0x141f72749: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v6293;

    // 0x141f7277a: mov qword ptr [rsp + 0x68], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6332;

    // 0x141f7279b: mov qword ptr [rsp + 0x28], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6367;

    // 0x141f727a3: mov qword ptr [rsp + 0x18], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6382;

    // 0x141f72814: mov qword ptr [rsp + 8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6484;

    // 0x141f72824: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6511;

    // 0x141f72830: mov qword ptr [rsp], rsi
    *(uint8_t*)0x7fff001fed47 = t348;
    *(uint8_t*)0x7fff001fed46 = t349;
    *(uint8_t*)0x7fff001fed45 = t350;
    *(uint8_t*)0x7fff001fed44 = t351;
    *(uint8_t*)0x7fff001fed43 = t352;
    *(uint8_t*)0x7fff001fed42 = t353;
    *(uint8_t*)0x7fff001fed41 = t354;
    *(uint64_t*)0x7fff001fed40 = v6533;

    // 0x141f72849: mov qword ptr [rsp + 0x40], rbx
    *(uint8_t*)0x7fff001fed87 = 0x50;
    *(uint8_t*)0x7fff001fed86 = 0x7f;
    *(uint8_t*)0x7fff001fed85 = 0x97;
    *(uint8_t*)0x7fff001fed84 = 0x64;
    *(uint8_t*)0x7fff001fed83 = 0xc1;
    *(uint8_t*)0x7fff001fed82 = 0x50;
    *(uint8_t*)0x7fff001fed81 = 0x32;
    *(uint64_t*)0x7fff001fed80 = v6566;

    // 0x141f72908: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t355;
    *(uint8_t*)0x7fff001fee46 = t356;
    *(uint8_t*)0x7fff001fee45 = t357;
    *(uint8_t*)0x7fff001fee44 = t358;
    *(uint8_t*)0x7fff001fee43 = t359;
    *(uint8_t*)0x7fff001fee42 = t360;
    *(uint8_t*)0x7fff001fee41 = t361;
    *(uint64_t*)0x7fff001fee40 = v6829;

    // 0x141f7290c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t362;
    *(uint8_t*)0x7fff001fee4e = t363;
    *(uint8_t*)0x7fff001fee4d = t364;
    *(uint8_t*)0x7fff001fee4c = t365;
    *(uint8_t*)0x7fff001fee4b = t366;
    *(uint8_t*)0x7fff001fee4a = t367;
    *(uint8_t*)0x7fff001fee49 = t368;
    *(uint64_t*)0x7fff001fee48 = v6819;

    // 0x141f72915: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t369;
    *(uint8_t*)0x7fff001fee76 = t370;
    *(uint8_t*)0x7fff001fee75 = t371;
    *(uint8_t*)0x7fff001fee74 = t372;
    *(uint8_t*)0x7fff001fee73 = t373;
    *(uint8_t*)0x7fff001fee72 = t374;
    *(uint8_t*)0x7fff001fee71 = t375;
    *(uint64_t*)0x7fff001fee70 = v6853;

    // 0x141f72948: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v6900;

    // 0x141f72a06: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t383;
    *(uint8_t*)0x7fff001fef36 = t384;
    *(uint8_t*)0x7fff001fef35 = t385;
    *(uint8_t*)0x7fff001fef34 = t386;
    *(uint8_t*)0x7fff001fef33 = t387;
    *(uint8_t*)0x7fff001fef32 = t388;
    *(uint8_t*)0x7fff001fef31 = t389;
    *(uint64_t*)0x7fff001fef30 = v7117;

    // 0x141f72a47: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
    *(uint64_t*)0x7fff001fefb0 = v7202;

    // 0x141f72a9f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t397;
    *(uint8_t*)0x7fff001fefde = t398;
    *(uint8_t*)0x7fff001fefdd = t399;
    *(uint8_t*)0x7fff001fefdc = t400;
    *(uint8_t*)0x7fff001fefdb = t401;
    *(uint8_t*)0x7fff001fefda = t402;
    *(uint8_t*)0x7fff001fefd9 = t403;
    *(uint64_t*)0x7fff001fefd8 = v7287;

    // 0x1403bb6c2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb6;
    *(uint64_t*)0x7fff001fee38 = 0x1403bb6c7;

    // 0x1403bb6cf: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb6;
    *(uint64_t*)0x7fff001feff8 = 0x1403bb6d3;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t404;
    *(uint8_t*)0xaf80689b3eafcd1d = t404;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t405;
    *(uint8_t*)0xaf80689b3eafcd1d = t405;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t406;
    *(uint8_t*)0xaf80689b3eafcd1d = t406;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t407;
    *(uint8_t*)0xaf80689b3eafcd1d = t407;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t408;
    *(uint8_t*)0xaf80689b3eafcd1d = t408;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t409;
    *(uint8_t*)0xaf80689b3eafcd1d = t409;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t410;
    *(uint8_t*)0xaf80689b3eafcd1d = t410;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t411;
    *(uint8_t*)0xaf80689b3eafcd1d = t411;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t412;
    *(uint8_t*)0xaf80689b3eafcd1d = t412;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t413;
    *(uint8_t*)0xaf80689b3eafcd1d = t413;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t414;
    *(uint8_t*)0xaf80689b3eafcd1d = t414;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t415;
    *(uint8_t*)0xaf80689b3eafcd1d = t415;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t416;
    *(uint8_t*)0xaf80689b3eafcd1d = t416;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t417;
    *(uint8_t*)0xaf80689b3eafcd1d = t417;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t418;
    *(uint8_t*)0xaf80689b3eafcd1d = t418;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t419;
    *(uint8_t*)0xaf80689b3eafcd1d = t419;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t420;
    *(uint8_t*)0xaf80689b3eafcd1d = t420;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t421;
    *(uint8_t*)0xaf80689b3eafcd1d = t421;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t422;
    *(uint8_t*)0xaf80689b3eafcd1d = t422;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t423;
    *(uint8_t*)0xaf80689b3eafcd1d = t423;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t424;
    *(uint8_t*)0xaf80689b3eafcd1d = t424;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t425;
    *(uint8_t*)0xaf80689b3eafcd1d = t425;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t426;
    *(uint8_t*)0xaf80689b3eafcd1d = t426;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t427;
    *(uint8_t*)0xaf80689b3eafcd1d = t427;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t428;
    *(uint8_t*)0xaf80689b3eafcd1d = t428;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t429;
    *(uint8_t*)0xaf80689b3eafcd1d = t429;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t430;
    *(uint8_t*)0xaf80689b3eafcd1d = t430;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t431;
    *(uint8_t*)0xaf80689b3eafcd1d = t431;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t432;
    *(uint8_t*)0xaf80689b3eafcd1d = t432;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t433;
    *(uint8_t*)0xaf80689b3eafcd1d = t433;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t434;
    *(uint8_t*)0xaf80689b3eafcd1d = t434;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t435;
    *(uint8_t*)0xaf80689b3eafcd1d = t435;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t436;
    *(uint8_t*)0xaf80689b3eafcd1d = t436;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t437;
    *(uint8_t*)0xaf80689b3eafcd1d = t437;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t438;
    *(uint8_t*)0xaf80689b3eafcd1d = t438;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t439;
    *(uint8_t*)0xaf80689b3eafcd1d = t439;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t440;
    *(uint8_t*)0xaf80689b3eafcd1d = t440;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t441;
    *(uint8_t*)0xaf80689b3eafcd1d = t441;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t442;
    *(uint8_t*)0xaf80689b3eafcd1d = t442;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t443;
    *(uint8_t*)0xaf80689b3eafcd1d = t443;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t444;
    *(uint8_t*)0xaf80689b3eafcd1d = t444;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t445;
    *(uint8_t*)0xaf80689b3eafcd1d = t445;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t446;
    *(uint8_t*)0xaf80689b3eafcd1d = t446;
```
