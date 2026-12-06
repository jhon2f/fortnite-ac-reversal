# Devirtualized pseudocode — chain driver_140466b51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140466b51` |
| seed | `0xa3b326a150f1185d` |
| insns_emulated | `3960` |
| expected_insns | `1262` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a60` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1204 |
| raw mem_writes | 6658 |
| stmts after lifting | 2748 |
| constant-only writes before fold | 1501 |
| constant-only writes after fold  | 1501 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 824 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a62
```

## CSE common sub-expressions

```
    t1 = (v3145 + v3099)
    t2 = (v4381 - v4254)
    t3 = (v4454 ^ v4450)
    t4 = (v4456 * v4450)
    t5 = (v4467 >> 0x3c)
    t6 = (v4476 >> 0x20)
    t7 = (v4478 >> (zext<64>(extract<7:0>(v4469)) & 0x3f))
    t8 = (v4485 ^ v4463)
    t9 = (v4498 * v4450)
   t10 = (v4511 ^ v4509)
   t11 = (v4515 * v4509)
   t12 = (v4526 >> 0x3c)
   t13 = (v4535 >> 0x20)
   t14 = (v4537 >> (zext<64>(extract<7:0>(v4528)) & 0x3f))
   t15 = (v4544 ^ v4522)
   t16 = (v4562 ^ v4560)
   t17 = (v4564 * v4560)
   t18 = (v4575 >> 0x3c)
   t19 = (v4584 >> 0x20)
   t20 = (v4586 >> (zext<64>(extract<7:0>(v4577)) & 0x3f))
   t21 = (v4558 * v4509)
   t22 = (v4593 ^ v4571)
   t23 = (v4604 * v4560)
   t24 = (v4611 ^ v4505)
   t25 = (v4624 ^ v4622)
   t26 = (v4637 * v4622)
   t27 = (v4648 >> 0x3c)
   t28 = (v4657 >> 0x20)
   t29 = (v4659 >> (zext<64>(extract<7:0>(v4650)) & 0x3f))
   t30 = (v4673 ^ v4615)
   t31 = (v4666 ^ v4644)
   t32 = (v4682 * v4622)
   t33 = (v4689 ^ v4505)
   t34 = (v4700 ^ v4693)
   t35 = (v4600 ^ v4505)
   t36 = (v4771 + v4753)
   t37 = (v4702 | v4675)
   t38 = concat(0x0, ((v4793 == 1) ? 0x1 : 0x0))
   t39 = (v4799 ^ v4797)
   t40 = (v4801 * v4797)
   t41 = (v4812 >> 0x3c)
   t42 = (v4821 >> 0x20)
   t43 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t44 = (v4830 ^ v4808)
   t45 = (v4837 * v4797)
   t46 = (v4844 ^ v4505)
   t47 = concat(0x0, ((v4863 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v4869)
   t49 = (v4892 ^ v4890)
   t50 = (v4894 * v4890)
   t51 = (v4905 >> 0x3c)
   t52 = (v4914 >> 0x20)
   t53 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t54 = (v4932 ^ v4930)
   t55 = (v4934 * v4930)
   t56 = (v4945 >> 0x3c)
   t57 = (v4954 >> 0x20)
   t58 = (v4956 >> (zext<64>(extract<7:0>(v4947)) & 0x3f))
   t59 = (v4923 ^ v4901)
   t60 = (v4970 * v4890)
   t61 = (v4963 ^ v4941)
   t62 = (v4981 * v4930)
   t63 = (v4988 ^ v4977)
   t64 = (v4999 ^ v4992)
   t65 = (v5012 ^ v5008)
   t66 = (v5014 * v5008)
   t67 = (v5025 >> 0x3c)
   t68 = (v5034 >> 0x20)
   t69 = (v5036 >> (zext<64>(extract<7:0>(v5027)) & 0x3f))
   t70 = (v5043 ^ v5021)
   t71 = (v5050 * v5008)
   t72 = (v5057 ^ v4977)
   t73 = (v5068 ^ v5061)
   t74 = (v4773 * v4877)
   t75 = (v5105 - v5077)
   t76 = (v5070 | v5001)
   t77 = concat(extract<63:8>(v5001), ((v5124 == 1) ? 0x1 : 0x0))
   t78 = (v5130 ^ v5128)
   t79 = (v5145 * v5128)
   t80 = (v5156 >> 0x3c)
   t81 = (v5165 >> 0x20)
   t82 = (v5167 >> (zext<64>(extract<7:0>(v5158)) & 0x3f))
   t83 = (v5174 ^ v5152)
   t84 = (v5181 * v5128)
   t85 = concat(0x0, (0x1 & ((v5124 == 1) ? 0x1 : 0x0)))
   t86 = (v5188 ^ v4977)
   t87 = concat(0x0, ((v5216 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5223)
   t89 = zext<?>(v5226)
   t90 = (v5249 ^ v5247)
   t91 = (v5251 * v5247)
   t92 = (v5262 >> 0x3c)
   t93 = (v5271 >> 0x20)
   t94 = (v5273 >> (zext<64>(extract<7:0>(v5264)) & 0x3f))
   t95 = (v5280 ^ v5258)
   t96 = (v5287 * v5247)
   t97 = (v5294 ^ v4977)
   t98 = (v5115 + v5077)
   t99 = (v5324 - v5316)
  t100 = (v5334 + v5326)
  t101 = (v5336 * v5234)
  t102 = (v5344 + v5316)
  t103 = (v5475 - v5390)
  t104 = (v5826 - v5390)
  t105 = (v5828 - v5498)
  t106 = (v5844 + v5836)
  t107 = (v5858 ^ v5854)
  t108 = (v5860 * v5854)
  t109 = (v5871 >> 0x3c)
  t110 = (v5880 >> 0x20)
  t111 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
  t112 = (v5889 ^ v5867)
  t113 = (v5905 ^ v5903)
  t114 = (v5907 * v5903)
  t115 = (v5918 >> 0x3c)
  t116 = (v5927 >> 0x20)
  t117 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
  t118 = (v5896 * v5854)
  t119 = (v5936 ^ v5914)
  t120 = (v5947 * v5903)
  t121 = (v5954 ^ v5943)
  t122 = (v5967 ^ v5965)
  t123 = (v5969 * v5965)
  t124 = (v5980 >> 0x3c)
  t125 = (v5989 >> 0x20)
  t126 = (v5991 >> (zext<64>(extract<7:0>(v5982)) & 0x3f))
  t127 = (v6005 ^ v5958)
  t128 = (v5998 ^ v5976)
  t129 = (v6014 * v5965)
  t130 = (v6021 ^ v5943)
  t131 = (v6032 ^ v6025)
  t132 = (v6034 | v6007)
  t133 = (v6050 ^ v6048)
  t134 = (v6052 * v6048)
  t135 = (v6063 >> 0x3c)
  t136 = (v6072 >> 0x20)
  t137 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
  t138 = (v6081 ^ v6059)
  t139 = (v6088 * v6048)
  t140 = (v6095 ^ v5943)
  t141 = (v6106 ^ v6099)
  t142 = (v6130 + v5390)
  t143 = (v6140 - v6132)
  t144 = (v6108 | v6041)
  t145 = concat(0x0, ((v6168 == 1) ? 0x1 : 0x0))
  t146 = (v5856 ^ v6174)
  t147 = (v6176 * v6174)
  t148 = (v6187 >> 0x3c)
  t149 = (v6196 >> 0x20)
  t150 = zext<?>(v6205)
  t151 = (v6198 >> (zext<64>(extract<7:0>(v6189)) & 0x3f))
  t152 = (v6208 ^ v6183)
  t153 = (v6222 * v6174)
  t154 = (v6229 ^ v5943)
  t155 = (v6233 - v5390)
  t156 = (v6251 - v5498)
  t157 = (v6283 + v6275)
  t158 = (v6132 + v4094)
  t159 = (v6309 + v6301)
  t160 = (v6344 - v6346)
  t161 = (v6384 | v5087)
  t162 = (v6348 * v6386)
  t163 = (v6346 + v6404)
  t164 = -(v6408)
  t165 = (v6404 + v6426)
  t166 = (v6438 - v6424)
  t167 = (v6440 - v6426)
  t168 = (v6426 + v6424)
  t169 = -(v6430)
  t170 = (v6562 - v6564)
  t171 = (v6688 & v6673)
  t172 = (v6686 >> 0x1f)
  t173 = (v6713 & v6673)
  t174 = (v6823 >> 0x3e)
  t175 = (v7510 - v7067)
  t176 = (v7768 * v7770)
  t177 = (v7758 - v7772)
  t178 = (v7809 + v7801)
  t179 = (v7811 * v7819)
  t180 = (v7793 - v7772)
  t181 = (v7825 - v7821)
  t182 = (v7841 + v7833)
  t183 = (v7863 - v7821)
  t184 = (v7772 + v7821)
  t185 = (v7871 - v7821)
  t186 = (v7766 - v7887)
  t187 = (v7913 + v7887)
  t188 = (v7879 - v7935)
  t189 = (v7917 - v7935)
  t190 = (v7895 - v7935)
  t191 = (v7925 + v7935)
  t192 = (v8046 + v8044)
  t193 = (v8048 + v8068)
  t194 = (v8091 | v7770)
  t195 = (v8102 * v8072)
  t196 = (v8068 - v8104)
  t197 = (v8058 + v8119)
  t198 = (v8263 * v8265)
  t199 = (v8265 + v8271)
  t200 = (v8267 + v8271)
  t201 = (v8300 * v8273)
  t202 = (v8306 - v8302)
  t203 = (v8292 - v8302)
  t204 = (v8320 - v8316)
  t205 = (v8316 + v8302)
  t206 = (v8367 * v8100)
  t207 = (v8379 - v8375)
  t208 = (v8389 + v8381)
  t209 = (v8391 * v8399)
  t210 = (v8401 + v8375)
  t211 = (v8413 - v8405)
  t212 = (v8423 + v8415)
  t213 = (v8355 + v8405)
  t214 = (v7098 - v8442)
  t215 = (v8455 + v8435)
  t216 = (v8483 + v8475)
  t217 = (v8493 - v8405)
  t218 = (v8536 + v8528)
  t219 = (v8557 * v8100)
  t220 = (v8563 + v8559)
  t221 = (v8559 - v8573)
  t222 = (v8585 + v8577)
  t223 = (v8587 * v8399)
  t224 = (v8577 - v8595)
  t225 = (v8615 + v8607)
  t226 = (v8607 - v8625)
  t227 = (v8637 + v8629)
  t228 = (v8661 + v8653)
  t229 = (v8683 + v8675)
  t230 = (v8748 - v8336)
  t231 = (v8779 - v8781)
  t232 = (v8783 - v8603)
  t233 = (v8781 + v8805)
  t234 = (v8809 + v8603)
  t235 = (v8825 + v8817)
  t236 = (v8953 + v8943)
  t237 = (v8976 + v5010)
  t238 = (v8986 + v8943)
  t239 = (v9023 + v8336)
  t240 = (v9078 + v9070)
  t241 = (v9109 * v4870)
  t242 = (v9111 + v9115)
  t243 = (v9178 + v4753)
  t244 = (v9117 + v8573)
  t245 = (v9205 + v8595)
  t246 = (v9213 + v8625)
  t247 = (v9253 + v9245)
  t248 = (v9255 + v6325)
  t249 = (v9437 * v9435)
  t250 = (v9443 >> 0x20)
  t251 = (v9452 >> 0x3c)
  t252 = (v9445 >> (zext<64>(extract<7:0>(v9454)) & 0x3f))
  t253 = (v9461 ^ v9439)
  t254 = (v9470 * v9435)
  t255 = (v9477 ^ v9431)
  t256 = (v9433 << 0x30)
  t257 = (v9502 * v9481)
  t258 = -(v9504)
  t259 = (v9520 * v9481)
  t260 = (v9526 ^ v9431)
  t261 = (v9528 ^ v9522)
  t262 = (v9542 * v9481)
  t263 = (v9548 - v9544)
  t264 = extract<63:56>(v2048)
  t265 = extract<55:48>(v2048)
  t266 = extract<47:40>(v2048)
  t267 = extract<39:32>(v2048)
  t268 = extract<31:24>(v2048)
  t269 = extract<23:16>(v2048)
  t270 = extract<15:8>(v2048)
  t271 = extract<63:56>(v2050)
  t272 = extract<55:48>(v2050)
  t273 = extract<47:40>(v2050)
  t274 = extract<39:32>(v2050)
  t275 = extract<31:24>(v2050)
  t276 = extract<23:16>(v2050)
  t277 = extract<15:8>(v2050)
  t278 = extract<63:56>(v2054)
  t279 = extract<55:48>(v2054)
  t280 = extract<47:40>(v2054)
  t281 = extract<39:32>(v2054)
  t282 = extract<31:24>(v2054)
  t283 = extract<23:16>(v2054)
  t284 = extract<15:8>(v2054)
  t285 = extract<63:56>(v2058)
  t286 = extract<55:48>(v2058)
  t287 = extract<47:40>(v2058)
  t288 = extract<39:32>(v2058)
  t289 = extract<31:24>(v2058)
  t290 = extract<23:16>(v2058)
  t291 = extract<15:8>(v2058)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2053)
  t307 = extract<55:48>(v2053)
  t308 = extract<47:40>(v2053)
  t309 = extract<39:32>(v2053)
  t310 = extract<31:24>(v2053)
  t311 = extract<23:16>(v2053)
  t312 = extract<15:8>(v2053)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2057)
  t321 = extract<55:48>(v2057)
  t322 = extract<47:40>(v2057)
  t323 = extract<39:32>(v2057)
  t324 = extract<31:24>(v2057)
  t325 = extract<23:16>(v2057)
  t326 = extract<15:8>(v2057)
  t327 = extract<63:56>(v2403)
  t328 = extract<55:48>(v2403)
  t329 = extract<47:40>(v2403)
  t330 = extract<39:32>(v2403)
  t331 = extract<31:24>(v2403)
  t332 = extract<23:16>(v2403)
  t333 = extract<15:8>(v2403)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2049)
  t342 = extract<55:48>(v2049)
  t343 = extract<47:40>(v2049)
  t344 = extract<39:32>(v2049)
  t345 = extract<31:24>(v2049)
  t346 = extract<23:16>(v2049)
  t347 = extract<15:8>(v2049)
  t348 = extract<63:56>(v3147)
  t349 = extract<55:48>(v3147)
  t350 = extract<47:40>(v3147)
  t351 = extract<39:32>(v3147)
  t352 = extract<31:24>(v3147)
  t353 = extract<23:16>(v3147)
  t354 = extract<15:8>(v3147)
  t355 = extract<63:56>(v4107)
  t356 = extract<55:48>(v4107)
  t357 = extract<47:40>(v4107)
  t358 = extract<39:32>(v4107)
  t359 = extract<31:24>(v4107)
  t360 = extract<23:16>(v4107)
  t361 = extract<15:8>(v4107)
  t362 = extract<63:56>(v4120)
  t363 = extract<55:48>(v4120)
  t364 = extract<47:40>(v4120)
  t365 = extract<39:32>(v4120)
  t366 = extract<31:24>(v4120)
  t367 = extract<23:16>(v4120)
  t368 = extract<15:8>(v4120)
  t369 = extract<63:56>(v4146)
  t370 = extract<55:48>(v4146)
  t371 = extract<47:40>(v4146)
  t372 = extract<39:32>(v4146)
  t373 = extract<31:24>(v4146)
  t374 = extract<23:16>(v4146)
  t375 = extract<15:8>(v4146)
  t376 = extract<63:56>(v4159)
  t377 = extract<55:48>(v4159)
  t378 = extract<47:40>(v4159)
  t379 = extract<39:32>(v4159)
  t380 = extract<31:24>(v4159)
  t381 = extract<23:16>(v4159)
  t382 = extract<15:8>(v4159)
  t383 = extract<63:56>(v4174)
  t384 = extract<55:48>(v4174)
  t385 = extract<47:40>(v4174)
  t386 = extract<39:32>(v4174)
  t387 = extract<31:24>(v4174)
  t388 = extract<23:16>(v4174)
  t389 = extract<15:8>(v4174)
  t390 = extract<63:56>(v4187)
  t391 = extract<55:48>(v4187)
  t392 = extract<47:40>(v4187)
  t393 = extract<39:32>(v4187)
  t394 = extract<31:24>(v4187)
  t395 = extract<23:16>(v4187)
  t396 = extract<15:8>(v4187)
  t397 = extract<63:56>(v4228)
  t398 = extract<55:48>(v4228)
  t399 = extract<47:40>(v4228)
  t400 = extract<39:32>(v4228)
  t401 = extract<31:24>(v4228)
  t402 = extract<23:16>(v4228)
  t403 = extract<15:8>(v4228)
  t404 = extract<63:56>(v4513)
  t405 = extract<55:48>(v4513)
  t406 = extract<47:40>(v4513)
  t407 = extract<39:32>(v4513)
  t408 = extract<31:24>(v4513)
  t409 = extract<23:16>(v4513)
  t410 = extract<15:8>(v4513)
  t411 = extract<63:56>(v4753)
  t412 = extract<55:48>(v4753)
  t413 = extract<47:40>(v4753)
  t414 = extract<39:32>(v4753)
  t415 = extract<31:24>(v4753)
  t416 = extract<23:16>(v4753)
  t417 = extract<15:8>(v4753)
  t418 = (v4848 - v4855)
  t419 = (extract<31:0>(v4867) & extract<31:0>(v4795))
  t420 = extract<63:56>(v4870)
  t421 = extract<55:48>(v4870)
  t422 = extract<47:40>(v4870)
  t423 = extract<39:32>(v4870)
  t424 = extract<31:24>(v4869)
  t425 = extract<23:16>(v4869)
  t426 = extract<15:8>(v4869)
  t427 = extract<63:56>(v5010)
  t428 = extract<55:48>(v5010)
  t429 = extract<47:40>(v5010)
  t430 = extract<39:32>(v5010)
  t431 = extract<31:24>(v5010)
  t432 = extract<23:16>(v5010)
  t433 = extract<15:8>(v5010)
  t434 = (v5201 - v5208)
  t435 = (0x1 & ((v5124 == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v5222)
  t437 = (extract<31:0>(v5220) & v5223)
  t438 = extract<63:56>(v5227)
  t439 = extract<55:48>(v5227)
  t440 = extract<47:40>(v5227)
  t441 = extract<39:32>(v5227)
  t442 = extract<31:24>(v5226)
  t443 = extract<23:16>(v5226)
  t444 = extract<15:8>(v5226)
  t445 = extract<63:56>(v5298)
  t446 = extract<55:48>(v5298)
  t447 = extract<47:40>(v5298)
  t448 = extract<39:32>(v5298)
  t449 = extract<31:24>(v5298)
  t450 = extract<23:16>(v5298)
  t451 = extract<15:8>(v5298)
  t452 = extract<31:0>(v6189)
  t453 = extract<63:56>(v6233)
  t454 = extract<55:48>(v6233)
  t455 = extract<47:40>(v6233)
  t456 = extract<39:32>(v6233)
  t457 = extract<31:24>(v6233)
  t458 = extract<23:16>(v6233)
  t459 = extract<15:8>(v6233)
  t460 = extract<63:56>(v6325)
  t461 = extract<55:48>(v6325)
  t462 = extract<47:40>(v6325)
  t463 = extract<39:32>(v6325)
  t464 = extract<31:24>(v6325)
  t465 = extract<23:16>(v6325)
  t466 = extract<15:8>(v6325)
  t467 = extract<63:56>(v6386)
  t468 = extract<55:48>(v6386)
  t469 = extract<47:40>(v6386)
  t470 = extract<39:32>(v6386)
  t471 = extract<31:24>(v6386)
  t472 = extract<23:16>(v6386)
  t473 = extract<15:8>(v6386)
  t474 = extract<63:56>(v6654)
  t475 = extract<55:48>(v6654)
  t476 = extract<47:40>(v6654)
  t477 = extract<39:32>(v6654)
  t478 = extract<31:24>(v6654)
  t479 = extract<23:16>(v6654)
  t480 = extract<15:8>(v6654)
  t481 = extract<63:56>(v7460)
  t482 = extract<55:48>(v7460)
  t483 = extract<47:40>(v7460)
  t484 = extract<39:32>(v7460)
  t485 = extract<31:24>(v7460)
  t486 = extract<23:16>(v7460)
  t487 = extract<15:8>(v7460)
  t488 = extract<63:56>(v6550)
  t489 = extract<55:48>(v6550)
  t490 = extract<47:40>(v6550)
  t491 = extract<39:32>(v6550)
  t492 = extract<31:24>(v6550)
  t493 = extract<23:16>(v6550)
  t494 = extract<15:8>(v6550)
  t495 = extract<63:56>(v7484)
  t496 = extract<55:48>(v7484)
  t497 = extract<47:40>(v7484)
  t498 = extract<39:32>(v7484)
  t499 = extract<31:24>(v7484)
  t500 = extract<23:16>(v7484)
  t501 = extract<15:8>(v7484)
  t502 = extract<63:56>(v8025)
  t503 = extract<55:48>(v8025)
  t504 = extract<47:40>(v8025)
  t505 = extract<39:32>(v8025)
  t506 = extract<31:24>(v8025)
  t507 = extract<23:16>(v8025)
  t508 = extract<15:8>(v8025)
  t509 = extract<63:56>(v8072)
  t510 = extract<55:48>(v8072)
  t511 = extract<47:40>(v8072)
  t512 = extract<39:32>(v8072)
  t513 = extract<31:24>(v8072)
  t514 = extract<23:16>(v8072)
  t515 = extract<15:8>(v8072)
  t516 = extract<63:56>(v8104)
  t517 = extract<55:48>(v8104)
  t518 = extract<47:40>(v8104)
  t519 = extract<39:32>(v8104)
  t520 = extract<31:24>(v8104)
  t521 = extract<23:16>(v8104)
  t522 = extract<15:8>(v8104)
  t523 = extract<63:56>(v8127)
  t524 = extract<55:48>(v8127)
  t525 = extract<47:40>(v8127)
  t526 = extract<39:32>(v8127)
  t527 = extract<31:24>(v8127)
  t528 = extract<23:16>(v8127)
  t529 = extract<15:8>(v8127)
  t530 = extract<63:56>(v8273)
  t531 = extract<55:48>(v8273)
  t532 = extract<47:40>(v8273)
  t533 = extract<39:32>(v8273)
  t534 = extract<31:24>(v8273)
  t535 = extract<23:16>(v8273)
  t536 = extract<15:8>(v8273)
  t537 = extract<63:56>(v8336)
  t538 = extract<55:48>(v8336)
  t539 = extract<47:40>(v8336)
  t540 = extract<39:32>(v8336)
  t541 = extract<31:24>(v8336)
  t542 = extract<23:16>(v8336)
  t543 = extract<15:8>(v8336)
  t544 = extract<63:56>(v8442)
  t545 = extract<55:48>(v8442)
  t546 = extract<47:40>(v8442)
  t547 = extract<39:32>(v8442)
  t548 = extract<31:24>(v8442)
  t549 = extract<23:16>(v8442)
  t550 = extract<15:8>(v8442)
  t551 = extract<63:56>(v8538)
  t552 = extract<55:48>(v8538)
  t553 = extract<47:40>(v8538)
  t554 = extract<39:32>(v8538)
  t555 = extract<31:24>(v8538)
  t556 = extract<23:16>(v8538)
  t557 = extract<15:8>(v8538)
  t558 = extract<63:56>(v8835)
  t559 = extract<55:48>(v8835)
  t560 = extract<47:40>(v8835)
  t561 = extract<39:32>(v8835)
  t562 = extract<31:24>(v8835)
  t563 = extract<23:16>(v8835)
  t564 = extract<15:8>(v8835)
  t565 = extract<63:56>(v8957)
  t566 = extract<55:48>(v8957)
  t567 = extract<47:40>(v8957)
  t568 = extract<39:32>(v8957)
  t569 = extract<31:24>(v8957)
  t570 = extract<23:16>(v8957)
  t571 = extract<15:8>(v8957)
  t572 = extract<63:56>(v8990)
  t573 = extract<55:48>(v8990)
  t574 = extract<47:40>(v8990)
  t575 = extract<39:32>(v8990)
  t576 = extract<31:24>(v8990)
  t577 = extract<23:16>(v8990)
  t578 = extract<15:8>(v8990)
  t579 = extract<63:56>(v9043)
  t580 = extract<55:48>(v9043)
  t581 = extract<47:40>(v9043)
  t582 = extract<39:32>(v9043)
  t583 = extract<31:24>(v9043)
  t584 = extract<23:16>(v9043)
  t585 = extract<15:8>(v9043)
  t586 = extract<63:56>(v9088)
  t587 = extract<55:48>(v9088)
  t588 = extract<47:40>(v9088)
  t589 = extract<39:32>(v9088)
  t590 = extract<31:24>(v9088)
  t591 = extract<23:16>(v9088)
  t592 = extract<15:8>(v9088)
  t593 = extract<63:56>(v9186)
  t594 = extract<55:48>(v9186)
  t595 = extract<47:40>(v9186)
  t596 = extract<39:32>(v9186)
  t597 = extract<31:24>(v9186)
  t598 = extract<23:16>(v9186)
  t599 = extract<15:8>(v9186)
  t600 = extract<63:56>(v9309)
  t601 = extract<55:48>(v9309)
  t602 = extract<47:40>(v9309)
  t603 = extract<39:32>(v9309)
  t604 = extract<31:24>(v9309)
  t605 = extract<23:16>(v9309)
  t606 = extract<15:8>(v9309)
  t607 = extract<63:56>(v9349)
  t608 = extract<55:48>(v9349)
  t609 = extract<47:40>(v9349)
  t610 = extract<39:32>(v9349)
  t611 = extract<31:24>(v9349)
  t612 = extract<23:16>(v9349)
  t613 = extract<15:8>(v9349)
  t614 = extract<63:56>(v9347)
  t615 = extract<55:48>(v9347)
  t616 = extract<47:40>(v9347)
  t617 = extract<39:32>(v9347)
  t618 = extract<31:24>(v9347)
  t619 = extract<23:16>(v9347)
  t620 = extract<15:8>(v9347)
  t621 = extract<7:0>(v9495)
  t622 = (0x2 * extract<7:0>(v9495))
  t623 = (0x3 * extract<7:0>(v9495))
  t624 = (0x4 * extract<7:0>(v9495))
  t625 = (0x5 * extract<7:0>(v9495))
  t626 = (0x6 * extract<7:0>(v9495))
  t627 = (0x7 * extract<7:0>(v9495))
  t628 = (0x8 * extract<7:0>(v9495))
  t629 = (0x9 * extract<7:0>(v9495))
  t630 = (0xa * extract<7:0>(v9495))
  t631 = (0xb * extract<7:0>(v9495))
  t632 = (0xc * extract<7:0>(v9495))
  t633 = (0xd * extract<7:0>(v9495))
  t634 = (0xe * extract<7:0>(v9495))
  t635 = (0xf * extract<7:0>(v9495))
  t636 = (0x10 * extract<7:0>(v9495))
  t637 = (0x11 * extract<7:0>(v9495))
  t638 = (0x12 * extract<7:0>(v9495))
  t639 = (0x13 * extract<7:0>(v9495))
  t640 = (0x14 * extract<7:0>(v9495))
  t641 = (0x15 * extract<7:0>(v9495))
  t642 = (0x16 * extract<7:0>(v9495))
  t643 = (0x17 * extract<7:0>(v9495))
  t644 = (0x18 * extract<7:0>(v9495))
  t645 = (0x19 * extract<7:0>(v9495))
  t646 = (0x1a * extract<7:0>(v9495))
  t647 = (0x1b * extract<7:0>(v9495))
  t648 = (0x1c * extract<7:0>(v9495))
  t649 = (0x1d * extract<7:0>(v9495))
  t650 = (0x1e * extract<7:0>(v9495))
  t651 = (0x1f * extract<7:0>(v9495))
  t652 = (0x20 * extract<7:0>(v9495))
  t653 = (0x21 * extract<7:0>(v9495))
  t654 = (0x22 * extract<7:0>(v9495))
  t655 = (0x23 * extract<7:0>(v9495))
  t656 = (0x24 * extract<7:0>(v9495))
  t657 = (0x25 * extract<7:0>(v9495))
  t658 = (0x26 * extract<7:0>(v9495))
  t659 = (0x27 * extract<7:0>(v9495))
  t660 = (0x28 * extract<7:0>(v9495))
  t661 = (0x29 * extract<7:0>(v9495))
  t662 = (0x2a * extract<7:0>(v9495))
  t663 = (0x2b * extract<7:0>(v9495))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1402001f0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14112ce1a: mov rbp, rsp
    rbp = v2809;

    // 0x14112ce24: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x14112ce64: mov rsi, rcx
    rsi = v2889;

    // 0x14112ce79: mov r10, rcx
    r10 = v2910;

    // 0x14112ce80: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14112cea1: or rcx, rsi
    rcx = v2891;

    // 0x14112cea4: mov r11, rsi
    r11 = v2891;

    // 0x14112ceb2: mov rdx, rax
    rdx = v2972;

    // 0x14112ceb8: mov rsi, rdx
    rsi = v2976;

    // 0x14112ced6: add rbx, rdi
    rbx = v3008;

    // 0x14112cf29: add rdi, rsi
    rdi = v3118;

    // 0x14112cf30: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x14112cf38: add rdx, rcx
    rdx = t1;

    // 0x14112cf54: mov rsi, rdx
    rsi = v3183;

    // 0x14112cf5b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14112cf97: imul rdx, rsi
    rdx = v3238;

    // 0x14112cfab: imul rcx, r10
    rcx = v3277;

    // 0x14112cfb2: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14112cfca: mov r12, rdx
    r12 = v3297;

    // 0x14112cfde: mov rax, r15
    rax = v3346;

    // 0x14112cfec: mov r10, r14
    r10 = v3359;

    // 0x14112cffe: add r10, rsi
    r10 = v3372;

    // 0x14112d001: mov rsi, r10
    rsi = v3387;

    // 0x14112d004: add r10, rax
    r10 = v3352;

    // 0x14112d062: mov rcx, rbx
    rcx = v3458;

    // 0x14112d0b6: mov rax, qword ptr [rbp - 0x50]
    rax = v3297;

    // 0x14112d0d6: mov rax, rbx
    rax = v3458;

    // 0x14112d183: mov r11, qword ptr [rbp - 8]
    r11 = v2831;

    // 0x14112d1c2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x14112d1c9: mov rdx, qword ptr [rdi]
    rdx = v2710;

    // 0x14112d1d0: mov rdx, qword ptr [rdi + 8]
    rdx = v2048;

    // 0x14112d1db: mov rdx, qword ptr [rdi + 0x30]
    rdx = v2050;

    // 0x14112d1ee: mov rdx, qword ptr [rdi + 0x50]
    rdx = v2054;

    // 0x14112d1f6: mov r8, qword ptr [rdi + 0x88]
    r8 = v2058;

    // 0x14112d201: mov r12, qword ptr [rdi + 0xe8]
    r12 = v2051;

    // 0x14112d208: mov rdx, qword ptr [rdi + 0xf8]
    rdx = v2053;

    // 0x14112d216: mov rdx, qword ptr [rdi + 0x100]
    rdx = v2055;

    // 0x14112d23d: mov rdx, qword ptr [rdi + 0x158]
    rdx = v2059;

    // 0x14112d244: mov r10, qword ptr [rdi + 0x170]
    r10 = v2049;

    // 0x14112d24f: mov r8, qword ptr [rdi + 0x198]
    r8 = v2729;

    // 0x14112d25d: mov r8, qword ptr [rdi + 0x1a0]
    r8 = v2742;

    // 0x14112d274: mov r14, qword ptr [rbp - 0x38]
    r14 = v3027;

    // 0x14112d28c: btr r9, 0x3f
    r9 = v3960;

    // 0x14112d2a8: mov r13, r9
    r13 = v4301;

    // 0x14112d2cc: mov rcx, r10
    rcx = v4228;

    // 0x14112d2cf: mov rax, r8
    rax = v4254;

    // 0x14112d2d9: sub rcx, r8
    rcx = t2;

    // 0x14112d2f9: add rsi, rax
    rsi = v4421;

    // 0x14112d2fc: mov rbx, rsi
    rbx = v4429;

    // 0x14112d310: mov rdi, r12
    rdi = v4172;

    // 0x14112d313: mov rsi, r12
    rsi = v4172;

    // 0x14112d316: xor rsi, rax
    rsi = t3;

    // 0x14112d319: imul rsi, rax
    rsi = t4;

    // 0x14112d31d: mov rcx, rsi
    rcx = v4463;

    // 0x14112d320: shr rcx, 0x3c
    rcx = t5;

    // 0x14112d324: mov r10, rsi
    r10 = v4463;

    // 0x14112d327: shr r10, 0x20
    r10 = t6;

    // 0x14112d32b: shr r10, cl
    r10 = t7;

    // 0x14112d338: mov r8, qword ptr [rbp - 0x20]
    r8 = v3126;

    // 0x14112d340: xor r10, rsi
    r10 = t8;

    // 0x14112d343: imul r10, rax
    r10 = t9;

    // 0x14112d351: mov rsi, rdi
    rsi = v4452;

    // 0x14112d354: mov r15, rdi
    r15 = v4452;

    // 0x14112d357: xor rsi, rax
    rsi = t10;

    // 0x14112d35a: imul rsi, rax
    rsi = t11;

    // 0x14112d35e: mov rcx, rsi
    rcx = v4522;

    // 0x14112d361: shr rcx, 0x3c
    rcx = t12;

    // 0x14112d365: mov rdi, rsi
    rdi = v4522;

    // 0x14112d368: shr rdi, 0x20
    rdi = t13;

    // 0x14112d36c: shr rdi, cl
    rdi = t14;

    // 0x14112d36f: xor rdi, rsi
    rdi = t15;

    // 0x14112d372: mov r9, rdi
    r9 = v4551;

    // 0x14112d37f: mov r8, r15
    r8 = v4513;

    // 0x14112d382: xor r8, rdi
    r8 = t16;

    // 0x14112d385: imul r8, rdi
    r8 = t17;

    // 0x14112d389: mov rcx, r8
    rcx = v4571;

    // 0x14112d38c: shr rcx, 0x3c
    rcx = t18;

    // 0x14112d390: mov rsi, r8
    rsi = v4571;

    // 0x14112d393: shr rsi, 0x20
    rsi = t19;

    // 0x14112d397: shr rsi, cl
    rsi = t20;

    // 0x14112d39a: imul r9, rax
    r9 = t21;

    // 0x14112d39e: xor rsi, r8
    rsi = t22;

    // 0x14112d3a1: imul rsi, rdi
    rsi = t23;

    // 0x14112d3a5: xor rsi, r10
    rsi = t24;

    // 0x14112d3b2: mov rdi, r15
    rdi = v4513;

    // 0x14112d3bc: xor rdi, rax
    rdi = t25;

    // 0x14112d3bf: imul rdi, rax
    rdi = t26;

    // 0x14112d3c3: mov rcx, rdi
    rcx = v4644;

    // 0x14112d3c6: shr rcx, 0x3c
    rcx = t27;

    // 0x14112d3ca: mov r8, rdi
    r8 = v4644;

    // 0x14112d3cd: shr r8, 0x20
    r8 = t28;

    // 0x14112d3d1: shr r8, cl
    r8 = t29;

    // 0x14112d3de: xor rcx, rsi
    rcx = t30;

    // 0x14112d3e1: xor r8, rdi
    r8 = t31;

    // 0x14112d3e4: imul r8, rax
    r8 = t32;

    // 0x14112d3e8: xor r8, r10
    r8 = t33;

    // 0x14112d3f5: xor rsi, r8
    rsi = t34;

    // 0x14112d3f8: mov r14, qword ptr [rbp - 0x40]
    r14 = v2910;

    // 0x14112d3fc: imul r11, r14
    r11 = v4348;

    // 0x14112d40a: add r12, rbx
    r12 = v4437;

    // 0x14112d411: xor r9, r10
    r9 = t35;

    // 0x14112d425: add rdi, r9
    rdi = t36;

    // 0x14112d42a: or rsi, rcx
    rsi = t37;

    // 0x14112d42d: sete al
    rax = t38;

    // 0x14112d43a: mov r8, r15
    r8 = v4513;

    // 0x14112d43d: xor r8, rsi
    r8 = t39;

    // 0x14112d440: imul r8, rsi
    r8 = t40;

    // 0x14112d444: mov rcx, r8
    rcx = v4808;

    // 0x14112d447: shr rcx, 0x3c
    rcx = t41;

    // 0x14112d44b: mov r9, r8
    r9 = v4808;

    // 0x14112d44e: shr r9, 0x20
    r9 = t42;

    // 0x14112d452: shr r9, cl
    r9 = t43;

    // 0x14112d455: xor r9, r8
    r9 = t44;

    // 0x14112d458: imul r9, rsi
    r9 = t45;

    // 0x14112d45c: xor r9, r10
    r9 = t46;

    // 0x14112d471: sete cl
    rcx = t47;

    // 0x14112d474: and ecx, eax
    rcx = t48;

    // 0x14112d476: mov r15, rcx
    r15 = v4870;

    // 0x14112d48a: mov rsi, rdx
    rsi = v4226;

    // 0x14112d48d: xor rsi, rax
    rsi = t49;

    // 0x14112d490: imul rsi, rax
    rsi = t50;

    // 0x14112d494: mov rcx, rsi
    rcx = v4901;

    // 0x14112d497: shr rcx, 0x3c
    rcx = t51;

    // 0x14112d49b: mov r8, rsi
    r8 = v4901;

    // 0x14112d49e: shr r8, 0x20
    r8 = t52;

    // 0x14112d4a2: shr r8, cl
    r8 = t53;

    // 0x14112d4af: mov r10, rdx
    r10 = v4226;

    // 0x14112d4b2: xor r10, r9
    r10 = t54;

    // 0x14112d4b5: imul r10, r9
    r10 = t55;

    // 0x14112d4b9: mov rcx, r10
    rcx = v4941;

    // 0x14112d4bc: shr rcx, 0x3c
    rcx = t56;

    // 0x14112d4c0: mov r11, r10
    r11 = v4941;

    // 0x14112d4c3: shr r11, 0x20
    r11 = t57;

    // 0x14112d4c7: shr r11, cl
    r11 = t58;

    // 0x14112d4ca: xor r8, rsi
    r8 = t59;

    // 0x14112d4cd: imul r8, rax
    r8 = t60;

    // 0x14112d4d1: xor r11, r10
    r11 = t61;

    // 0x14112d4d4: imul r11, r9
    r11 = t62;

    // 0x14112d4d8: xor r11, r8
    r11 = t63;

    // 0x14112d4e5: xor rax, r11
    rax = t64;

    // 0x14112d4f2: mov r11, rdx
    r11 = v4226;

    // 0x14112d4f5: mov r9, rdx
    r9 = v4226;

    // 0x14112d4f8: xor r9, rsi
    r9 = t65;

    // 0x14112d4fb: imul r9, rsi
    r9 = t66;

    // 0x14112d4ff: mov rcx, r9
    rcx = v5021;

    // 0x14112d502: shr rcx, 0x3c
    rcx = t67;

    // 0x14112d506: mov r10, r9
    r10 = v5021;

    // 0x14112d509: shr r10, 0x20
    r10 = t68;

    // 0x14112d50d: shr r10, cl
    r10 = t69;

    // 0x14112d510: xor r10, r9
    r10 = t70;

    // 0x14112d513: imul r10, rsi
    r10 = t71;

    // 0x14112d517: xor r10, r8
    r10 = t72;

    // 0x14112d524: xor rcx, r10
    rcx = t73;

    // 0x14112d527: imul rdi, r15
    rdi = t74;

    // 0x14112d52b: mov r12, qword ptr [rbp - 8]
    r12 = v2831;

    // 0x14112d532: mov r15, qword ptr [rbp - 0x48]
    r15 = v3183;

    // 0x14112d54a: sub r10, rdi
    r10 = t75;

    // 0x14112d54d: imul r10, rdx
    r10 = v5107;

    // 0x14112d551: or rcx, rax
    rcx = t76;

    // 0x14112d554: sete al
    rax = t77;

    // 0x14112d561: mov r9, r11
    r9 = v5010;

    // 0x14112d564: mov rbx, r11
    rbx = v5010;

    // 0x14112d56e: xor r9, rsi
    r9 = t78;

    // 0x14112d571: imul r9, rsi
    r9 = t79;

    // 0x14112d575: mov rcx, r9
    rcx = v5152;

    // 0x14112d578: shr rcx, 0x3c
    rcx = t80;

    // 0x14112d57c: mov r11, r9
    r11 = v5152;

    // 0x14112d57f: shr r11, 0x20
    r11 = t81;

    // 0x14112d583: shr r11, cl
    r11 = t82;

    // 0x14112d586: xor r11, r9
    r11 = t83;

    // 0x14112d589: imul r11, rsi
    r11 = t84;

    // 0x14112d58d: mov rdx, r15
    rdx = v5085;

    // 0x14112d590: and dl, al
    rdx = t85;

    // 0x14112d592: xor r11, r8
    r11 = t86;

    // 0x14112d5a7: sete cl
    rcx = t87;

    // 0x14112d5aa: movzx eax, dl
    rax = t88;

    // 0x14112d5ad: and ecx, eax
    rcx = t89;

    // 0x14112d5af: mov rdx, rcx
    rdx = v5227;

    // 0x14112d5c3: mov rsi, rbx
    rsi = v5132;

    // 0x14112d5c6: xor rsi, rax
    rsi = t90;

    // 0x14112d5c9: imul rsi, rax
    rsi = t91;

    // 0x14112d5cd: mov rcx, rsi
    rcx = v5258;

    // 0x14112d5d0: shr rcx, 0x3c
    rcx = t92;

    // 0x14112d5d4: mov r11, rsi
    r11 = v5258;

    // 0x14112d5d7: shr r11, 0x20
    r11 = t93;

    // 0x14112d5db: shr r11, cl
    r11 = t94;

    // 0x14112d5de: xor r11, rsi
    r11 = t95;

    // 0x14112d5e1: imul r11, rax
    r11 = t96;

    // 0x14112d5e5: xor r11, r8
    r11 = t97;

    // 0x14112d5ef: add r10, rdi
    r10 = t98;

    // 0x14112d5f2: mov rax, r11
    rax = v5298;

    // 0x14112d5f5: sub rax, r10
    rax = t99;

    // 0x14112d602: add r15, rax
    r15 = t100;

    // 0x14112d605: imul r15, rdx
    r15 = t101;

    // 0x14112d613: mov r9, qword ptr [rbp - 0x30]
    r9 = v4262;

    // 0x14112d617: mov r8, r9
    r8 = v5350;

    // 0x14112d61a: xor r8, rax
    r8 = v5348;

    // 0x14112d621: mov rcx, r8
    rcx = v5361;

    // 0x14112d628: mov rsi, r8
    rsi = v5361;

    // 0x14112d62f: shr rsi, cl
    rsi = v5376;

    // 0x14112d632: add r15, r10
    r15 = t102;

    // 0x14112d646: mov r8, r9
    r8 = v5350;

    // 0x14112d649: mov rdx, r9
    rdx = v5350;

    // 0x14112d64c: xor r8, rax
    r8 = v5409;

    // 0x14112d653: mov rcx, r8
    rcx = v5422;

    // 0x14112d65a: mov r9, r8
    r9 = v5422;

    // 0x14112d66e: mov rdi, r12
    rdi = v5081;

    // 0x14112d671: mov rbx, r14
    rbx = v4709;

    // 0x14112d680: sub r12, r15
    r12 = t103;

    // 0x14112d68a: imul r12, rax
    r12 = v5477;

    // 0x14112d6b1: mov r10, rdx
    r10 = v5413;

    // 0x14112d6b4: mov r14, rdx
    r14 = v5413;

    // 0x14112d6b7: xor r10, r9
    r10 = v5538;

    // 0x14112d6be: mov rcx, r10
    rcx = v5551;

    // 0x14112d6c5: mov r11, r10
    r11 = v5551;

    // 0x14112d704: mov r10, r14
    r10 = v5542;

    // 0x14112d707: xor r10, r9
    r10 = v5643;

    // 0x14112d70e: mov rcx, r10
    rcx = v5654;

    // 0x14112d715: mov r11, r10
    r11 = v5654;

    // 0x14112d74f: mov r13, rcx
    r13 = v5737;

    // 0x14112d763: mov r9, r14
    r9 = v5542;

    // 0x14112d766: xor r9, rax
    r9 = v5757;

    // 0x14112d76d: mov rcx, r9
    rcx = v5768;

    // 0x14112d774: mov r10, r9
    r10 = v5768;

    // 0x14112d78f: mov rax, r10
    rax = v5808;

    // 0x14112d792: sub rax, r15
    rax = t104;

    // 0x14112d795: sub rax, r12
    rax = t105;

    // 0x14112d7a2: add r8, rax
    r8 = t106;

    // 0x14112d7af: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4146;

    // 0x14112d7b3: mov r9, rsi
    r9 = v5856;

    // 0x14112d7b6: xor r9, rax
    r9 = t107;

    // 0x14112d7b9: imul r9, rax
    r9 = t108;

    // 0x14112d7bd: mov rcx, r9
    rcx = v5867;

    // 0x14112d7c0: shr rcx, 0x3c
    rcx = t109;

    // 0x14112d7c4: mov r10, r9
    r10 = v5867;

    // 0x14112d7c7: shr r10, 0x20
    r10 = t110;

    // 0x14112d7cb: shr r10, cl
    r10 = t111;

    // 0x14112d7ce: xor r10, r9
    r10 = t112;

    // 0x14112d7db: mov rbx, rsi
    rbx = v5856;

    // 0x14112d7de: xor rbx, r11
    rbx = t113;

    // 0x14112d7e1: imul rbx, r11
    rbx = t114;

    // 0x14112d7e5: mov rcx, rbx
    rcx = v5914;

    // 0x14112d7e8: shr rcx, 0x3c
    rcx = t115;

    // 0x14112d7ec: mov r9, rbx
    r9 = v5914;

    // 0x14112d7ef: shr r9, 0x20
    r9 = t116;

    // 0x14112d7f3: shr r9, cl
    r9 = t117;

    // 0x14112d7f6: imul r10, rax
    r10 = t118;

    // 0x14112d7fa: xor r9, rbx
    r9 = t119;

    // 0x14112d7fd: imul r9, r11
    r9 = t120;

    // 0x14112d801: xor r9, r10
    r9 = t121;

    // 0x14112d80e: mov r11, rsi
    r11 = v5856;

    // 0x14112d811: xor r11, rax
    r11 = t122;

    // 0x14112d814: imul r11, rax
    r11 = t123;

    // 0x14112d818: mov rcx, r11
    rcx = v5976;

    // 0x14112d81b: shr rcx, 0x3c
    rcx = t124;

    // 0x14112d81f: mov rbx, r11
    rbx = v5976;

    // 0x14112d822: shr rbx, 0x20
    rbx = t125;

    // 0x14112d826: shr rbx, cl
    rbx = t126;

    // 0x14112d833: xor rcx, r9
    rcx = t127;

    // 0x14112d836: xor rbx, r11
    rbx = t128;

    // 0x14112d839: imul rbx, rax
    rbx = t129;

    // 0x14112d83d: xor rbx, r10
    rbx = t130;

    // 0x14112d84a: xor rdx, rbx
    rdx = t131;

    // 0x14112d84d: or rdx, rcx
    rdx = t132;

    // 0x14112d85a: mov r11, rsi
    r11 = v5856;

    // 0x14112d85d: xor r11, r9
    r11 = t133;

    // 0x14112d860: imul r11, r9
    r11 = t134;

    // 0x14112d864: mov rcx, r11
    rcx = v6059;

    // 0x14112d867: shr rcx, 0x3c
    rcx = t135;

    // 0x14112d86b: mov rbx, r11
    rbx = v6059;

    // 0x14112d86e: shr rbx, 0x20
    rbx = t136;

    // 0x14112d872: shr rbx, cl
    rbx = t137;

    // 0x14112d875: xor rbx, r11
    rbx = t138;

    // 0x14112d878: imul rbx, r9
    rbx = t139;

    // 0x14112d87c: xor rbx, r10
    rbx = t140;

    // 0x14112d889: xor rcx, rbx
    rcx = t141;

    // 0x14112d890: mov r13, qword ptr [rbp - 0x28]
    r13 = v2891;

    // 0x14112d89a: lea r11, [r12 + r8]
    r11 = v5498;

    // 0x14112d89e: add r11, r15
    r11 = t142;

    // 0x14112d8ab: sub rbx, r11
    rbx = t143;

    // 0x14112d8b8: or rcx, rdx
    rcx = t144;

    // 0x14112d8bb: sete al
    rax = t145;

    // 0x14112d8be: mov rdx, rax
    rdx = v6170;

    // 0x14112d8cb: xor rsi, rdi
    rsi = t146;

    // 0x14112d8ce: imul rsi, rdi
    rsi = t147;

    // 0x14112d8d2: mov rax, rsi
    rax = v6183;

    // 0x14112d8d5: shr rax, 0x3c
    rax = t148;

    // 0x14112d8d9: mov r14, rsi
    r14 = v6183;

    // 0x14112d8dc: shr r14, 0x20
    r14 = t149;

    // 0x14112d8e0: mov ecx, eax
    rcx = t150;

    // 0x14112d8e2: shr r14, cl
    r14 = t151;

    // 0x14112d8e8: xor r14, rsi
    r14 = t152;

    // 0x14112d8eb: imul r14, rdi
    r14 = t153;

    // 0x14112d8ef: xor r14, r10
    r14 = t154;

    // 0x14112d8f9: sub r14, r15
    r14 = t155;

    // 0x14112d8fc: sub r14, r12
    r14 = t156;

    // 0x14112d8ff: sub r14, r8
    r14 = v6259;

    // 0x14112d902: sub r14, rbx
    r14 = v6267;

    // 0x14112d90f: add rcx, r14
    rcx = t157;

    // 0x14112d912: add r11, qword ptr [rbp - 0x58]
    r11 = t158;

    // 0x14112d916: add r11, rbx
    r11 = v6293;

    // 0x14112d923: add rax, r11
    rax = t159;

    // 0x14112d92a: mov rdi, rdx
    rdi = v6215;

    // 0x14112d92d: add rax, rcx
    rax = v6311;

    // 0x14112d934: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4159;

    // 0x14112d938: mov rax, qword ptr [rbp - 0x88]
    rax = v4107;

    // 0x14112d93f: sub rsi, rax
    rsi = t160;

    // 0x14112d942: mov rdx, qword ptr [rbp - 8]
    rdx = v2831;

    // 0x14112d94e: mov r13, qword ptr [rbp - 0x30]
    r13 = v4262;

    // 0x14112d955: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v5227;

    // 0x14112d95c: or rcx, qword ptr [rbp - 0xb8]
    rcx = t161;

    // 0x14112d96a: imul rsi, rcx
    rsi = t162;

    // 0x14112d96e: add rax, rsi
    rax = t163;

    // 0x14112d971: sub r13, rax
    r13 = t164;

    // 0x14112d974: mov rcx, rax
    rcx = v6408;

    // 0x14112d977: imul r13, qword ptr [rbp - 0x38]
    r13 = v6416;

    // 0x14112d97c: add rsi, r13
    rsi = t165;

    // 0x14112d97f: mov rax, qword ptr [rbp - 0x78]
    rax = v4228;

    // 0x14112d983: sub rax, rcx
    rax = t166;

    // 0x14112d986: sub rax, r13
    rax = t167;

    // 0x14112d989: add r13, rcx
    r13 = t168;

    // 0x14112d98c: neg rsi
    rsi = t169;

    // 0x14112d98f: mov r8, qword ptr [rbp - 0x90]
    r8 = v5737;

    // 0x14112d996: mov rcx, r8
    rcx = v6472;

    // 0x14112d99d: sub rax, rcx
    rax = v6448;

    // 0x14112d9a0: sub rsi, rcx
    rsi = v6464;

    // 0x14112d9a3: add r13, rcx
    r13 = v6456;

    // 0x14112d9ae: sub rsi, rax
    rsi = v6488;

    // 0x14112d9b1: add r13, rax
    r13 = v6496;

    // 0x14112d9bf: add r13, rsi
    r13 = v6527;

    // 0x14112d9c6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4120;

    // 0x14112d9ca: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4174;

    // 0x14112d9d1: sub rdx, rsi
    rdx = t170;

    // 0x14112d9d4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2939;

    // 0x14112d9d8: or rcx, r9
    rcx = v6150;

    // 0x14112d9e5: or rax, rdi
    rax = v6323;

    // 0x14112d9ef: mov rdi, rax
    rdi = v6603;

    // 0x14112d9f2: or rdi, rcx
    rdi = v6576;

    // 0x14112d9f5: or rdi, r8
    rdi = v6472;

    // 0x14112d9ff: mov rax, rdx
    rax = v6566;

    // 0x14112da06: add rax, rsi
    rax = v6564;

    // 0x14112da12: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3297;

    // 0x14112da16: mov r8, rdx
    r8 = v6675;

    // 0x14112da1c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4187;

    // 0x14112da20: mov r9, rbx
    r9 = v6686;

    // 0x14112da23: and r9, rax
    r9 = t171;

    // 0x14112da26: mov r11, rdx
    r11 = v6675;

    // 0x14112da30: shr rbx, 0x1f
    rbx = t172;

    // 0x14112da34: and rbx, rax
    rbx = t173;

    // 0x14112da3f: mov rsi, r9
    rsi = v6690;

    // 0x14112da4a: mov rcx, rsi
    rcx = v6744;

    // 0x14112da51: add rcx, r9
    rcx = v6740;

    // 0x14112da54: mov rdi, rbx
    rdi = v6720;

    // 0x14112da5b: mov r10, rdi
    r10 = v6767;

    // 0x14112da62: add r10, rcx
    r10 = v6757;

    // 0x14112da6f: mov r14, r10
    r14 = v6780;

    // 0x14112da75: add r14, r14
    r14 = v6792;

    // 0x14112da78: lea r12, [r10 + rax]
    r12 = v6788;

    // 0x14112da7c: mov r15, r12
    r15 = v6807;

    // 0x14112da7f: sub r12, r14
    r12 = v6807;

    // 0x14112da86: mov r14, qword ptr [rbp - 0x10]
    r14 = v4187;

    // 0x14112da8a: shr r14, 0x3e
    r14 = t174;

    // 0x14112da92: mov r8, rcx
    r8 = v6757;

    // 0x14112dab2: mov r11, rcx
    r11 = v6847;

    // 0x14112daf9: mov rax, r12
    rax = v6811;

    // 0x14112db16: mov rcx, r11
    rcx = v7024;

    // 0x14112db2a: mov rdx, qword ptr [rbp - 8]
    rdx = v2831;

    // 0x14112db34: mov rbx, rcx
    rbx = v7041;

    // 0x14112db5e: mov r14, qword ptr [rbp - 0x80]
    r14 = v2925;

    // 0x14112db66: mov rax, rdi
    rax = v7100;

    // 0x14112db69: mov r15, rsi
    r15 = v6999;

    // 0x14112db90: mov rsi, rdi
    rsi = v7160;

    // 0x14112db9a: mov rcx, rsi
    rcx = v7178;

    // 0x14112dba1: mov rax, rsi
    rax = v7178;

    // 0x14112dbab: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3407;

    // 0x14112dbb2: mov r8, qword ptr [rbp - 0x140]
    r8 = v3434;

    // 0x14112dbb9: mov r11, qword ptr [rbp - 0xf0]
    r11 = v4715;

    // 0x14112dbd5: mov rsi, rdi
    rsi = v7160;

    // 0x14112dbdf: mov rcx, rsi
    rcx = v7246;

    // 0x14112dbe6: mov r11, rsi
    r11 = v7246;

    // 0x14112dc11: mov rsi, rdi
    rsi = v7160;

    // 0x14112dc1b: mov rcx, rsi
    rcx = v7313;

    // 0x14112dc22: mov r8, rsi
    r8 = v7313;

    // 0x14112dc5c: mov rcx, rdi
    rcx = v7394;

    // 0x14112dc63: mov rsi, rdi
    rsi = v7394;

    // 0x14112dc86: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2673;

    // 0x14112dc8d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6325;

    // 0x14112dc98: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6654;

    // 0x14112dca9: mov rax, qword ptr [rbp - 0x70]
    rax = v4159;

    // 0x14112dcb1: sub rax, rbx
    rax = t175;

    // 0x14112dcb4: sub rax, rdx
    rax = v7523;

    // 0x14112dcb7: add rdx, rbx
    rdx = v7067;

    // 0x14112dcba: mov r9, qword ptr [rbp - 0xd0]
    r9 = v6630;

    // 0x14112dcc5: add rax, rdx
    rax = v7539;

    // 0x14112dccf: mov r10, rcx
    r10 = v7458;

    // 0x14112dcd2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4262;

    // 0x14112dcd6: mov rax, rdi
    rax = v7574;

    // 0x14112dcd9: mov r8, qword ptr [rbp - 0x130]
    r8 = v4133;

    // 0x14112dce0: or rax, r8
    rax = v7578;

    // 0x14112dce3: lea rcx, [rdi + r8]
    rcx = v7578;

    // 0x14112dce7: mov rdx, rcx
    rdx = v7587;

    // 0x14112dced: mov rax, rdi
    rax = v7574;

    // 0x14112dd15: or rdi, rcx
    rdi = v7654;

    // 0x14112dd18: mov rax, qword ptr [rbp - 0x110]
    rax = v4513;

    // 0x14112dd1f: sub rax, rdi
    rax = v7691;

    // 0x14112dd26: add rax, rdi
    rax = v7684;

    // 0x14112dd30: mov r15, r10
    r15 = v7572;

    // 0x14112dd33: mov r9, qword ptr [rbp - 0x50]
    r9 = v3297;

    // 0x14112dd37: mov rcx, r9
    rcx = v7726;

    // 0x14112dd3a: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4241;

    // 0x14112dd56: mov rax, rdx
    rax = v7730;

    // 0x14112dd59: mov r12, rdx
    r12 = v7730;

    // 0x14112dd64: add r11, rax
    r11 = v7750;

    // 0x14112dd67: lea rax, [r11 + r9]
    rax = v7758;

    // 0x14112dd6b: mov rdx, rax
    rdx = v7766;

    // 0x14112dd6e: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v4870;

    // 0x14112dd75: imul rdx, rbx
    rdx = t176;

    // 0x14112dd8d: sub r11, rdx
    r11 = t177;

    // 0x14112dd90: mov r8, qword ptr [rbp - 0x118]
    r8 = v4301;

    // 0x14112dd97: add r8, r11
    r8 = t178;

    // 0x14112dd9a: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6386;

    // 0x14112dda1: imul r8, r13
    r8 = t179;

    // 0x14112dda5: sub rdi, rdx
    rdi = t180;

    // 0x14112dda8: sub rdi, r8
    rdi = t181;

    // 0x14112ddb5: add rsi, rdi
    rsi = t182;

    // 0x14112ddd4: add rdi, r11
    rdi = v7801;

    // 0x14112ddd7: add r10, r11
    r10 = v7801;

    // 0x14112ddda: sub rdi, r8
    rdi = t183;

    // 0x14112dddd: add rdx, r8
    rdx = t184;

    // 0x14112dde0: sub r10, r8
    r10 = t185;

    // 0x14112dde3: add rcx, r12
    rcx = v7748;

    // 0x14112ddf4: sub rax, rdx
    rax = t186;

    // 0x14112ddf7: add r8, rdx
    r8 = t187;

    // 0x14112ddfa: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5485;

    // 0x14112ddfe: imul rsi, rdx
    rsi = v7843;

    // 0x14112de02: sub rdi, rsi
    rdi = t188;

    // 0x14112de05: sub rax, rsi
    rax = t189;

    // 0x14112de08: sub r10, rsi
    r10 = t190;

    // 0x14112de0b: add r8, rsi
    r8 = t191;

    // 0x14112de0e: mov r9, qword ptr [rbp - 0x90]
    r9 = v5737;

    // 0x14112de19: sub rax, rdi
    rax = v7947;

    // 0x14112de1c: sub r10, rdi
    r10 = v7955;

    // 0x14112de1f: add r8, rdi
    r8 = v7963;

    // 0x14112de27: sub r10, rax
    r10 = v7985;

    // 0x14112de2a: add r8, rax
    r8 = v7993;

    // 0x14112de35: add r8, r10
    r8 = v8013;

    // 0x14112de49: mov r10, qword ptr [rbp - 0x10]
    r10 = v4187;

    // 0x14112de4d: add r10, rax
    r10 = t192;

    // 0x14112de50: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7067;

    // 0x14112de65: add r10, rax
    r10 = t193;

    // 0x14112de6c: mov rdi, r13
    rdi = v7819;

    // 0x14112de6f: or rdi, rbx
    rdi = t194;

    // 0x14112de72: mov rsi, rbx
    rsi = v7770;

    // 0x14112de75: mov r8, rdi
    r8 = v8093;

    // 0x14112de78: imul r8, r10
    r8 = t195;

    // 0x14112de80: sub rax, r8
    rax = t196;

    // 0x14112de83: add rcx, rax
    rcx = t197;

    // 0x14112de8a: mov rcx, qword ptr [rbp - 0x100]
    rcx = v5614;

    // 0x14112de91: or rcx, qword ptr [rbp - 0x60]
    rcx = v8146;

    // 0x14112de95: mov rax, qword ptr [rbp - 0x48]
    rax = v5525;

    // 0x14112dea3: mov r10, rax
    r10 = v8164;

    // 0x14112dea6: mov r8, rax
    r8 = v8164;

    // 0x14112dea9: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4200;

    // 0x14112dee2: add r10, rax
    r10 = v8200;

    // 0x14112dee5: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4213;

    // 0x14112df1e: add r8, rax
    r8 = v8243;

    // 0x14112df21: mov r11, r8
    r11 = v8253;

    // 0x14112df2e: mov rax, qword ptr [rbp - 0x78]
    rax = v4228;

    // 0x14112df32: imul rbx, rax
    rbx = t198;

    // 0x14112df36: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4429;

    // 0x14112df3d: add rax, rcx
    rax = t199;

    // 0x14112df44: add rbx, rcx
    rbx = t200;

    // 0x14112df47: mov rcx, rdi
    rcx = v8093;

    // 0x14112df4a: imul rcx, rax
    rcx = t201;

    // 0x14112df4e: mov rax, qword ptr [rbp - 0x20]
    rax = v4734;

    // 0x14112df52: sub rax, rcx
    rax = t202;

    // 0x14112df55: imul rax, rdx
    rax = v8308;

    // 0x14112df59: sub rbx, rcx
    rbx = t203;

    // 0x14112df5c: sub rbx, rax
    rbx = t204;

    // 0x14112df5f: add rax, rcx
    rax = t205;

    // 0x14112df66: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4094;

    // 0x14112df7a: imul rcx, rsi
    rcx = t206;

    // 0x14112df7e: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5298;

    // 0x14112df85: sub rdi, rcx
    rdi = t207;

    // 0x14112df92: add rax, rdi
    rax = t208;

    // 0x14112df95: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5227;

    // 0x14112df9c: imul rax, rdi
    rax = t209;

    // 0x14112dfa0: add rax, rcx
    rax = t210;

    // 0x14112dfa3: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5808;

    // 0x14112dfaa: sub rcx, rax
    rcx = t211;

    // 0x14112dfb7: add r8, rcx
    r8 = t212;

    // 0x14112dfc8: lea r15, [rdx + rax]
    r15 = t213;

    // 0x14112dfd0: sub r14, r15
    r14 = t214;

    // 0x14112dfd3: add r14, rcx
    r14 = t215;

    // 0x14112dfda: sub r14, r8
    r14 = v8463;

    // 0x14112dfe7: add r9, r14
    r9 = t216;

    // 0x14112dfea: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6233;

    // 0x14112dff1: sub rcx, rax
    rcx = t217;

    // 0x14112dff4: mov r15, qword ptr [rbp - 0x40]
    r15 = v6150;

    // 0x14112e000: sub rcx, r8
    rcx = v8495;

    // 0x14112e003: sub rcx, r9
    rcx = v8520;

    // 0x14112e010: add rax, rcx
    rax = t218;

    // 0x14112e021: imul r12, rsi
    r12 = t219;

    // 0x14112e02f: add r13, r12
    r13 = t220;

    // 0x14112e032: imul r13, qword ptr [rbp - 0xb8]
    r13 = v8565;

    // 0x14112e03a: sub r12, r13
    r12 = t221;

    // 0x14112e047: add r14, r12
    r14 = t222;

    // 0x14112e04a: imul r14, rdi
    r14 = t223;

    // 0x14112e04e: mov rax, qword ptr [rbp - 0x38]
    rax = v5485;

    // 0x14112e052: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8127;

    // 0x14112e056: imul rcx, rax
    rcx = v8601;

    // 0x14112e05a: sub r12, r14
    r12 = t224;

    // 0x14112e067: add rdi, r12
    rdi = t225;

    // 0x14112e06a: imul rdi, rax
    rdi = v8617;

    // 0x14112e06e: sub r12, rdi
    r12 = t226;

    // 0x14112e07b: add rsi, r12
    rsi = t227;

    // 0x14112e07e: mov rax, qword ptr [rbp - 0x90]
    rax = v5737;

    // 0x14112e089: sub r12, rsi
    r12 = v8629;

    // 0x14112e096: add rdx, r12
    rdx = t228;

    // 0x14112e09d: sub r12, rdx
    r12 = v8653;

    // 0x14112e0aa: add r9, r12
    r9 = t229;

    // 0x14112e0ad: mov r12, qword ptr [rbp - 0xa0]
    r12 = v6323;

    // 0x14112e0c0: mov r11, qword ptr [rbp - 8]
    r11 = v8538;

    // 0x14112e0d0: or r12, r15
    r12 = v8503;

    // 0x14112e0d3: mov r15, rax
    r15 = v8647;

    // 0x14112e0da: mov rax, qword ptr [rbp - 0x30]
    rax = v8273;

    // 0x14112e0de: sub rax, qword ptr [rbp - 0x20]
    rax = t230;

    // 0x14112e0e2: sub rax, rbx
    rax = v8750;

    // 0x14112e0e9: mov r11, rax
    r11 = v8766;

    // 0x14112e0ec: or r12, r15
    r12 = v8742;

    // 0x14112e0ef: mov r15, qword ptr [rbp - 0x10]
    r15 = v8072;

    // 0x14112e0f3: mov rax, qword ptr [rbp - 0x50]
    rax = v8104;

    // 0x14112e0f7: sub r15, rax
    r15 = t231;

    // 0x14112e0fa: sub r15, rcx
    r15 = t232;

    // 0x14112e110: add rax, r12
    rax = t233;

    // 0x14112e113: add rax, rcx
    rax = t234;

    // 0x14112e120: add r12, rax
    r12 = t235;

    // 0x14112e123: add r12, r15
    r12 = v8827;

    // 0x14112e126: mov rax, qword ptr [rbp - 0x98]
    rax = v2673;

    // 0x14112e14a: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8183;

    // 0x14112e14e: add rcx, r15
    rcx = v8860;

    // 0x14112e151: add r10, rcx
    r10 = v8866;

    // 0x14112e171: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8226;

    // 0x14112e175: add rcx, r10
    rcx = v8897;

    // 0x14112e178: mov r10, qword ptr [rbp - 0x48]
    r10 = v8699;

    // 0x14112e17c: add r10, rcx
    r10 = v8903;

    // 0x14112e186: mov r15, qword ptr [rbp - 0x190]
    r15 = v2859;

    // 0x14112e18d: or r15, qword ptr [rbp - 0x88]
    r15 = v8932;

    // 0x14112e1a5: mov r12, qword ptr [rbp - 0x178]
    r12 = v3147;

    // 0x14112e1ac: imul r12, r15
    r12 = v8951;

    // 0x14112e1b0: add r12, r10
    r12 = t236;

    // 0x14112e1ba: mov r12, qword ptr [rbp - 0x180]
    r12 = v3099;

    // 0x14112e1c1: add r12, qword ptr [rbp - 0x158]
    r12 = t237;

    // 0x14112e1c8: imul r12, r15
    r12 = v8978;

    // 0x14112e1cc: add r12, r10
    r12 = t238;

    // 0x14112e1d6: mov r15, qword ptr [rbp - 0x170]
    r15 = v4254;

    // 0x14112e1dd: mov r12, qword ptr [rbp - 0x168]
    r12 = v4404;

    // 0x14112e1e4: add r12, r15
    r12 = v9009;

    // 0x14112e1f5: add r10, qword ptr [rbp - 0x20]
    r10 = t239;

    // 0x14112e1f9: add r10, rbx
    r10 = v9027;

    // 0x14112e1fc: add r10, r11
    r10 = v9035;

    // 0x14112e206: add r8, qword ptr [rbp - 0x78]
    r8 = v8442;

    // 0x14112e20a: add r8, qword ptr [rbp - 0x70]
    r8 = v9062;

    // 0x14112e218: add r10, r8
    r10 = t240;

    // 0x14112e21b: add r10, qword ptr [rbp - 8]
    r10 = v9080;

    // 0x14112e226: mov r12, rax
    r12 = v8843;

    // 0x14112e233: imul r8, qword ptr [rbp - 0xb0]
    r8 = t241;

    // 0x14112e23b: mov r10, qword ptr [rbp - 0x80]
    r10 = v2925;

    // 0x14112e23f: add r8, r10
    r8 = t242;

    // 0x14112e242: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4094;

    // 0x14112e25e: add r11, r15
    r11 = v9009;

    // 0x14112e275: add r10, qword ptr [rbp - 0x160]
    r10 = t243;

    // 0x14112e283: add r8, r13
    r8 = t244;

    // 0x14112e286: add r8, r14
    r8 = t245;

    // 0x14112e289: add r8, rdi
    r8 = t246;

    // 0x14112e28c: add r8, rsi
    r8 = v9221;

    // 0x14112e28f: add r8, rdx
    r8 = v9229;

    // 0x14112e292: add r8, r9
    r8 = v9237;

    // 0x14112e29f: add rax, r8
    rax = t247;

    // 0x14112e2a2: add rax, qword ptr [rbp - 0x68]
    rax = t248;

    // 0x14112e2ad: pop rbp
    rbp = v2057;

    // 0x1403a3c87: mov rsp, r12
    rsp = v9107;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6550;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7484;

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
    rsi = v7553;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7705;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8025;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8835;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8874;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8913;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8957;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8990;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9043;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9303;

    // 0x14014ff7b: mov rax, rcx
    rax = v9297;

    // 0x14014ff88: mov r10, rsi
    r10 = v9431;

    // 0x14014ff8b: imul r10, r8
    r10 = t249;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9439;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t250;

    // 0x14014ff96: mov rcx, r10
    rcx = v9439;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t251;

    // 0x14014ff9d: shr rbx, cl
    rbx = t252;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9353;

    // 0x14014ffa3: xor rbx, r10
    rbx = t253;

    // 0x14014ffa6: imul rbx, r8
    rbx = t254;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t255;

    // 0x14014ffad: shl rax, 0x30
    rax = t256;

    // 0x14014ffb1: or rax, r9
    rax = v9488;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t257;

    // 0x14014ffc9: neg rcx
    rcx = t258;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t259;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t260;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t261;

    // 0x14014fff8: imul rdx, rbx
    rdx = t262;

    // 0x140150003: sub r9, rdx
    r9 = t263;

    // 0x140150006: mov rdx, rax
    rdx = v9495;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t264;
    *(uint8_t*)0x7fff001fee4e = t265;
    *(uint8_t*)0x7fff001fee4d = t266;
    *(uint8_t*)0x7fff001fee4c = t267;
    *(uint8_t*)0x7fff001fee4b = t268;
    *(uint8_t*)0x7fff001fee4a = t269;
    *(uint8_t*)0x7fff001fee49 = t270;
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
    *(uint8_t*)0x7fff001fee77 = t271;
    *(uint8_t*)0x7fff001fee76 = t272;
    *(uint8_t*)0x7fff001fee75 = t273;
    *(uint8_t*)0x7fff001fee74 = t274;
    *(uint8_t*)0x7fff001fee73 = t275;
    *(uint8_t*)0x7fff001fee72 = t276;
    *(uint8_t*)0x7fff001fee71 = t277;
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
    *(uint8_t*)0x7fff001fee97 = t278;
    *(uint8_t*)0x7fff001fee96 = t279;
    *(uint8_t*)0x7fff001fee95 = t280;
    *(uint8_t*)0x7fff001fee94 = t281;
    *(uint8_t*)0x7fff001fee93 = t282;
    *(uint8_t*)0x7fff001fee92 = t283;
    *(uint8_t*)0x7fff001fee91 = t284;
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
    *(uint8_t*)0x7fff001feecf = t285;
    *(uint8_t*)0x7fff001feece = t286;
    *(uint8_t*)0x7fff001feecd = t287;
    *(uint8_t*)0x7fff001feecc = t288;
    *(uint8_t*)0x7fff001feecb = t289;
    *(uint8_t*)0x7fff001feeca = t290;
    *(uint8_t*)0x7fff001feec9 = t291;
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
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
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
    *(uint8_t*)0x7fff001fef2f = t299;
    *(uint8_t*)0x7fff001fef2e = t300;
    *(uint8_t*)0x7fff001fef2d = t301;
    *(uint8_t*)0x7fff001fef2c = t302;
    *(uint8_t*)0x7fff001fef2b = t303;
    *(uint8_t*)0x7fff001fef2a = t304;
    *(uint8_t*)0x7fff001fef29 = t305;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t306;
    *(uint8_t*)0x7fff001fef3e = t307;
    *(uint8_t*)0x7fff001fef3d = t308;
    *(uint8_t*)0x7fff001fef3c = t309;
    *(uint8_t*)0x7fff001fef3b = t310;
    *(uint8_t*)0x7fff001fef3a = t311;
    *(uint8_t*)0x7fff001fef39 = t312;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t313;
    *(uint8_t*)0x7fff001fef46 = t314;
    *(uint8_t*)0x7fff001fef45 = t315;
    *(uint8_t*)0x7fff001fef44 = t316;
    *(uint8_t*)0x7fff001fef43 = t317;
    *(uint8_t*)0x7fff001fef42 = t318;
    *(uint8_t*)0x7fff001fef41 = t319;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t320;
    *(uint8_t*)0x7fff001fef66 = t321;
    *(uint8_t*)0x7fff001fef65 = t322;
    *(uint8_t*)0x7fff001fef64 = t323;
    *(uint8_t*)0x7fff001fef63 = t324;
    *(uint8_t*)0x7fff001fef62 = t325;
    *(uint8_t*)0x7fff001fef61 = t326;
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
    *(uint8_t*)0x7fff001fef97 = t327;
    *(uint8_t*)0x7fff001fef96 = t328;
    *(uint8_t*)0x7fff001fef95 = t329;
    *(uint8_t*)0x7fff001fef94 = t330;
    *(uint8_t*)0x7fff001fef93 = t331;
    *(uint8_t*)0x7fff001fef92 = t332;
    *(uint8_t*)0x7fff001fef91 = t333;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t334;
    *(uint8_t*)0x7fff001fef9e = t335;
    *(uint8_t*)0x7fff001fef9d = t336;
    *(uint8_t*)0x7fff001fef9c = t337;
    *(uint8_t*)0x7fff001fef9b = t338;
    *(uint8_t*)0x7fff001fef9a = t339;
    *(uint8_t*)0x7fff001fef99 = t340;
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
    *(uint8_t*)0x7fff001fefb7 = t341;
    *(uint8_t*)0x7fff001fefb6 = t342;
    *(uint8_t*)0x7fff001fefb5 = t343;
    *(uint8_t*)0x7fff001fefb4 = t344;
    *(uint8_t*)0x7fff001fefb3 = t345;
    *(uint8_t*)0x7fff001fefb2 = t346;
    *(uint8_t*)0x7fff001fefb1 = t347;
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

    // 0x140466b68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140200201: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020020f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140200221: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140200233: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140200248: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x14112ce19: push rbp
    *(uint8_t*)0x7fff001fee37 = t320;
    *(uint8_t*)0x7fff001fee36 = t321;
    *(uint8_t*)0x7fff001fee35 = t322;
    *(uint8_t*)0x7fff001fee34 = t323;
    *(uint8_t*)0x7fff001fee33 = t324;
    *(uint8_t*)0x7fff001fee32 = t325;
    *(uint8_t*)0x7fff001fee31 = t326;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14112ce45: cmp r9, rax
    *(bytes<0>*)<sym> = 0xeb82614743645983;

    // 0x14112ce4b: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2859;

    // 0x14112ce5e: cmp r9, rax
    *(bytes<0>*)<sym> = 0xeb82614743645984;

    // 0x14112ce73: cmp r9, rax
    *(bytes<0>*)<sym> = 0x63d2f66fed0296d0;

    // 0x14112ce7c: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2910;

    // 0x14112ce92: cmp r9, rax
    *(bytes<0>*)<sym> = 0x63d2f66fed0296cf;

    // 0x14112ce9d: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2939;

    // 0x14112cea7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2891;

    // 0x14112ced2: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2925;

    // 0x14112ced9: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3027;

    // 0x14112cf07: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x5a;
    *(uint8_t*)0x7fff001fecae = 0x9d;
    *(uint8_t*)0x7fff001fecad = 0xb4;
    *(uint8_t*)0x7fff001fecac = 0x99;
    *(uint8_t*)0x7fff001fecab = 0x9d;
    *(uint8_t*)0x7fff001fecaa = 0x43;
    *(uint8_t*)0x7fff001feca9 = 0xf9;
    *(uint64_t*)0x7fff001feca8 = v3075;

    // 0x14112cf1f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xcf;
    *(uint8_t*)0x7fff001fecb6 = 0x3;
    *(uint8_t*)0x7fff001fecb5 = 0x61;
    *(uint8_t*)0x7fff001fecb4 = 0x6f;
    *(uint8_t*)0x7fff001fecb3 = 0x31;
    *(uint8_t*)0x7fff001fecb2 = 0x23;
    *(uint8_t*)0x7fff001fecb1 = 0xdb;
    *(uint64_t*)0x7fff001fecb0 = v3099;

    // 0x14112cf2c: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3126;

    // 0x14112cf3b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t348;
    *(uint8_t*)0x7fff001fecbe = t349;
    *(uint8_t*)0x7fff001fecbd = t350;
    *(uint8_t*)0x7fff001fecbc = t351;
    *(uint8_t*)0x7fff001fecbb = t352;
    *(uint8_t*)0x7fff001fecba = t353;
    *(uint8_t*)0x7fff001fecb9 = t354;
    *(uint64_t*)0x7fff001fecb8 = v3147;

    // 0x14112cf4e: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8c5cbc4c976ae13a;

    // 0x14112cf57: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3183;

    // 0x14112cf73: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v2831;

    // 0x14112cfba: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3297;

    // 0x14112cfc3: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x14112cffa: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3372;

    // 0x14112d011: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v3407;

    // 0x14112d01f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3434;

    // 0x14112d076: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d07c: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14112d081: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d0e0: cmp qword ptr [rbp - 0x58], rsi
    *(bytes<0>*)<sym> = v3372;

    // 0x14112d0e8: cmp rbx, rsi
    *(bytes<0>*)<sym> = v3458;

    // 0x14112d0f0: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d109: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d127: mov dword ptr [rbp - 0x18], edi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14112d132: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d144: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d18a: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d198: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d1b0: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d1bc: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112d1cc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0xd;
    *(uint8_t*)0x7fff001fedde = 0x9d;
    *(uint8_t*)0x7fff001feddd = 0x3f;
    *(uint8_t*)0x7fff001feddc = 0x1a;
    *(uint8_t*)0x7fff001feddb = 0x5d;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0x3f;
    *(uint64_t*)0x7fff001fedd8 = v4094;

    // 0x14112d1d4: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t355;
    *(uint8_t*)0x7fff001fedae = t356;
    *(uint8_t*)0x7fff001fedad = t357;
    *(uint8_t*)0x7fff001fedac = t358;
    *(uint8_t*)0x7fff001fedab = t359;
    *(uint8_t*)0x7fff001fedaa = t360;
    *(uint8_t*)0x7fff001feda9 = t361;
    *(uint64_t*)0x7fff001feda8 = v4107;

    // 0x14112d1df: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v4120;

    // 0x14112d1e7: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v4133;

    // 0x14112d1f2: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t369;
    *(uint8_t*)0x7fff001fedce = t370;
    *(uint8_t*)0x7fff001fedcd = t371;
    *(uint8_t*)0x7fff001fedcc = t372;
    *(uint8_t*)0x7fff001fedcb = t373;
    *(uint8_t*)0x7fff001fedca = t374;
    *(uint8_t*)0x7fff001fedc9 = t375;
    *(uint64_t*)0x7fff001fedc8 = v4146;

    // 0x14112d1fd: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t376;
    *(uint8_t*)0x7fff001fedc6 = t377;
    *(uint8_t*)0x7fff001fedc5 = t378;
    *(uint8_t*)0x7fff001fedc4 = t379;
    *(uint8_t*)0x7fff001fedc3 = t380;
    *(uint8_t*)0x7fff001fedc2 = t381;
    *(uint8_t*)0x7fff001fedc1 = t382;
    *(uint64_t*)0x7fff001fedc0 = v4159;

    // 0x14112d20f: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t383;
    *(uint8_t*)0x7fff001fed56 = t384;
    *(uint8_t*)0x7fff001fed55 = t385;
    *(uint8_t*)0x7fff001fed54 = t386;
    *(uint8_t*)0x7fff001fed53 = t387;
    *(uint8_t*)0x7fff001fed52 = t388;
    *(uint8_t*)0x7fff001fed51 = t389;
    *(uint64_t*)0x7fff001fed50 = v4174;

    // 0x14112d21d: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t390;
    *(uint8_t*)0x7fff001fee26 = t391;
    *(uint8_t*)0x7fff001fee25 = t392;
    *(uint8_t*)0x7fff001fee24 = t393;
    *(uint8_t*)0x7fff001fee23 = t394;
    *(uint8_t*)0x7fff001fee22 = t395;
    *(uint8_t*)0x7fff001fee21 = t396;
    *(uint64_t*)0x7fff001fee20 = v4187;

    // 0x14112d228: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4200;

    // 0x14112d236: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4213;

    // 0x14112d24b: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t397;
    *(uint8_t*)0x7fff001fedbe = t398;
    *(uint8_t*)0x7fff001fedbd = t399;
    *(uint8_t*)0x7fff001fedbc = t400;
    *(uint8_t*)0x7fff001fedbb = t401;
    *(uint8_t*)0x7fff001fedba = t402;
    *(uint8_t*)0x7fff001fedb9 = t403;
    *(uint64_t*)0x7fff001fedb8 = v4228;

    // 0x14112d256: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x58;
    *(uint8_t*)0x7fff001fecfe = 0xfa;
    *(uint8_t*)0x7fff001fecfd = 0xa1;
    *(uint8_t*)0x7fff001fecfc = 0x60;
    *(uint8_t*)0x7fff001fecfb = 0xec;
    *(uint8_t*)0x7fff001fecfa = 0x29;
    *(uint8_t*)0x7fff001fecf9 = 0xf7;
    *(uint64_t*)0x7fff001fecf8 = v4241;

    // 0x14112d27c: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4262;

    // 0x14112d2ab: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = 0x9c;
    *(uint8_t*)0x7fff001fed1e = 0x12;
    *(uint8_t*)0x7fff001fed1d = 0x29;
    *(uint8_t*)0x7fff001fed1c = 0x97;
    *(uint8_t*)0x7fff001fed1b = 0x69;
    *(uint8_t*)0x7fff001fed1a = 0xf1;
    *(uint8_t*)0x7fff001fed19 = 0x56;
    *(uint64_t*)0x7fff001fed18 = v4301;

    // 0x14112d2c5: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4363;

    // 0x14112d2d2: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x86;
    *(uint8_t*)0x7fff001fecc6 = 0xb6;
    *(uint8_t*)0x7fff001fecc5 = 0xd0;
    *(uint8_t*)0x7fff001fecc4 = 0x7c;
    *(uint8_t*)0x7fff001fecc3 = 0xd9;
    *(uint8_t*)0x7fff001fecc2 = 0x30;
    *(uint8_t*)0x7fff001fecc1 = 0xf9;
    *(uint64_t*)0x7fff001fecc0 = v4254;

    // 0x14112d2e0: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4404;

    // 0x14112d2ff: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xa3;
    *(uint8_t*)0x7fff001fece6 = 0xcb;
    *(uint8_t*)0x7fff001fece5 = 0xc5;
    *(uint8_t*)0x7fff001fece4 = 0x97;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x91;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v4429;

    // 0x14112d3b5: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = t404;
    *(uint8_t*)0x7fff001fed26 = t405;
    *(uint8_t*)0x7fff001fed25 = t406;
    *(uint8_t*)0x7fff001fed24 = t407;
    *(uint8_t*)0x7fff001fed23 = t408;
    *(uint8_t*)0x7fff001fed22 = t409;
    *(uint8_t*)0x7fff001fed21 = t410;
    *(uint64_t*)0x7fff001fed20 = v4513;

    // 0x14112d403: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x14;
    *(uint8_t*)0x7fff001fed41 = 0xff;
    *(uint64_t*)0x7fff001fed40 = v4715;

    // 0x14112d40d: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4734;

    // 0x14112d414: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = t411;
    *(uint8_t*)0x7fff001fecd6 = t412;
    *(uint8_t*)0x7fff001fecd5 = t413;
    *(uint8_t*)0x7fff001fecd4 = t414;
    *(uint8_t*)0x7fff001fecd3 = t415;
    *(uint8_t*)0x7fff001fecd2 = t416;
    *(uint8_t*)0x7fff001fecd1 = t417;
    *(uint64_t*)0x7fff001fecd0 = v4753;

    // 0x14112d469: cmp r9, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x14112d474: and ecx, eax
    *(bytes<0>*)<sym> = t419;

    // 0x14112d479: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t420;
    *(uint8_t*)0x7fff001fed86 = t421;
    *(uint8_t*)0x7fff001fed85 = t422;
    *(uint8_t*)0x7fff001fed84 = t423;
    *(uint8_t*)0x7fff001fed83 = t424;
    *(uint8_t*)0x7fff001fed82 = t425;
    *(uint8_t*)0x7fff001fed81 = t426;
    *(uint64_t*)0x7fff001fed80 = v4870;

    // 0x14112d539: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5087;

    // 0x14112d567: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t427;
    *(uint8_t*)0x7fff001fecde = t428;
    *(uint8_t*)0x7fff001fecdd = t429;
    *(uint8_t*)0x7fff001fecdc = t430;
    *(uint8_t*)0x7fff001fecdb = t431;
    *(uint8_t*)0x7fff001fecda = t432;
    *(uint8_t*)0x7fff001fecd9 = t433;
    *(uint64_t*)0x7fff001fecd8 = v5010;

    // 0x14112d59f: cmp r11, rax
    *(bytes<0>*)<sym> = t434;

    // 0x14112d5aa: movzx eax, dl
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x14112d5ad: and ecx, eax
    *(bytes<0>*)<sym> = t437;

    // 0x14112d5b2: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t438;
    *(uint8_t*)0x7fff001fed8e = t439;
    *(uint8_t*)0x7fff001fed8d = t440;
    *(uint8_t*)0x7fff001fed8c = t441;
    *(uint8_t*)0x7fff001fed8b = t442;
    *(uint8_t*)0x7fff001fed8a = t443;
    *(uint8_t*)0x7fff001fed89 = t444;
    *(uint64_t*)0x7fff001fed88 = v5227;

    // 0x14112d5e8: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t445;
    *(uint8_t*)0x7fff001fed0e = t446;
    *(uint8_t*)0x7fff001fed0d = t447;
    *(uint8_t*)0x7fff001fed0c = t448;
    *(uint8_t*)0x7fff001fed0b = t449;
    *(uint8_t*)0x7fff001fed0a = t450;
    *(uint8_t*)0x7fff001fed09 = t451;
    *(uint64_t*)0x7fff001fed08 = v5298;

    // 0x14112d686: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5485;

    // 0x14112d6a3: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v5525;

    // 0x14112d6eb: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5614;

    // 0x14112d735: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3579abbcc8b09ed0;

    // 0x14112d73b: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5718;

    // 0x14112d752: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5737;

    // 0x14112d788: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xcb;
    *(uint8_t*)0x7fff001fed2e = 0x1b;
    *(uint8_t*)0x7fff001fed2d = 0xe9;
    *(uint8_t*)0x7fff001fed2c = 0x9;
    *(uint8_t*)0x7fff001fed2b = 0xc0;
    *(uint8_t*)0x7fff001fed2a = 0xaa;
    *(uint8_t*)0x7fff001fed29 = 0x30;
    *(uint64_t*)0x7fff001fed28 = v5808;

    // 0x14112d8e0: mov ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x14112d8f2: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = t453;
    *(uint8_t*)0x7fff001fed4e = t454;
    *(uint8_t*)0x7fff001fed4d = t455;
    *(uint8_t*)0x7fff001fed4c = t456;
    *(uint8_t*)0x7fff001fed4b = t457;
    *(uint8_t*)0x7fff001fed4a = t458;
    *(uint8_t*)0x7fff001fed49 = t459;
    *(uint64_t*)0x7fff001fed48 = v6233;

    // 0x14112d930: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t460;
    *(uint8_t*)0x7fff001fedce = t461;
    *(uint8_t*)0x7fff001fedcd = t462;
    *(uint8_t*)0x7fff001fedcc = t463;
    *(uint8_t*)0x7fff001fedcb = t464;
    *(uint8_t*)0x7fff001fedca = t465;
    *(uint8_t*)0x7fff001fedc9 = t466;
    *(uint64_t*)0x7fff001fedc8 = v6325;

    // 0x14112d963: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t467;
    *(uint8_t*)0x7fff001fed5e = t468;
    *(uint8_t*)0x7fff001fed5d = t469;
    *(uint8_t*)0x7fff001fed5c = t470;
    *(uint8_t*)0x7fff001fed5b = t471;
    *(uint8_t*)0x7fff001fed5a = t472;
    *(uint8_t*)0x7fff001fed59 = t473;
    *(uint64_t*)0x7fff001fed58 = v6386;

    // 0x14112d9a6: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6150;

    // 0x14112d9b4: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6323;

    // 0x14112d9db: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6576;

    // 0x14112d9e8: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6603;

    // 0x14112d9f8: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6630;

    // 0x14112da09: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t474;
    *(uint8_t*)0x7fff001fee1e = t475;
    *(uint8_t*)0x7fff001fee1d = t476;
    *(uint8_t*)0x7fff001fee1c = t477;
    *(uint8_t*)0x7fff001fee1b = t478;
    *(uint8_t*)0x7fff001fee1a = t479;
    *(uint8_t*)0x7fff001fee19 = t480;
    *(uint64_t*)0x7fff001fee18 = v6654;

    // 0x14112dac3: cmp r9, r8
    *(bytes<0>*)<sym> = v6740;

    // 0x14112dad2: cmp rcx, r8
    *(bytes<0>*)<sym> = v6847;

    // 0x14112daf2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112db09: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14112db79: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfffffe0aadafddb7;

    // 0x14112dbc0: mov qword ptr [r8 + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7211;

    // 0x14112dc83: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x6fa52dd795b0ee4c;

    // 0x14112dc91: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = t481;
    *(uint8_t*)0x7fff001fee46 = t482;
    *(uint8_t*)0x7fff001fee45 = t483;
    *(uint8_t*)0x7fff001fee44 = t484;
    *(uint8_t*)0x7fff001fee43 = t485;
    *(uint8_t*)0x7fff001fee42 = t486;
    *(uint8_t*)0x7fff001fee41 = t487;
    *(uint64_t*)0x7fff001fee40 = v7460;

    // 0x14112dc94: mov qword ptr [rcx + 8], r13
    *(uint8_t*)0x7fff001fee4f = t488;
    *(uint8_t*)0x7fff001fee4e = t489;
    *(uint8_t*)0x7fff001fee4d = t490;
    *(uint8_t*)0x7fff001fee4c = t491;
    *(uint8_t*)0x7fff001fee4b = t492;
    *(uint8_t*)0x7fff001fee4a = t493;
    *(uint8_t*)0x7fff001fee49 = t494;
    *(uint64_t*)0x7fff001fee48 = v6550;

    // 0x14112dc9c: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t495;
    *(uint8_t*)0x7fff001fee76 = t496;
    *(uint8_t*)0x7fff001fee75 = t497;
    *(uint8_t*)0x7fff001fee74 = t498;
    *(uint8_t*)0x7fff001fee73 = t499;
    *(uint8_t*)0x7fff001fee72 = t500;
    *(uint8_t*)0x7fff001fee71 = t501;
    *(uint64_t*)0x7fff001fee70 = v7484;

    // 0x14112dcad: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v7067;

    // 0x14112dcc8: mov qword ptr [rcx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = 0xa6;
    *(uint8_t*)0x7fff001feece = 0x7d;
    *(uint8_t*)0x7fff001feecd = 0xf4;
    *(uint8_t*)0x7fff001feecc = 0xa;
    *(uint8_t*)0x7fff001feecb = 0xad;
    *(uint8_t*)0x7fff001feeca = 0xaf;
    *(uint8_t*)0x7fff001feec9 = 0xdd;
    *(uint64_t*)0x7fff001feec8 = v7553;

    // 0x14112dd03: cmp rdx, rax
    *(bytes<0>*)<sym> = v7608;

    // 0x14112dd0c: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7608;

    // 0x14112dd29: mov qword ptr [r10 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7705;

    // 0x14112de38: mov qword ptr [r15 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t502;
    *(uint8_t*)0x7fff001fef36 = t503;
    *(uint8_t*)0x7fff001fef35 = t504;
    *(uint8_t*)0x7fff001fef34 = t505;
    *(uint8_t*)0x7fff001fef33 = t506;
    *(uint8_t*)0x7fff001fef32 = t507;
    *(uint8_t*)0x7fff001fef31 = t508;
    *(uint64_t*)0x7fff001fef30 = v8025;

    // 0x14112de68: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t509;
    *(uint8_t*)0x7fff001fee26 = t510;
    *(uint8_t*)0x7fff001fee25 = t511;
    *(uint8_t*)0x7fff001fee24 = t512;
    *(uint8_t*)0x7fff001fee23 = t513;
    *(uint8_t*)0x7fff001fee22 = t514;
    *(uint8_t*)0x7fff001fee21 = t515;
    *(uint64_t*)0x7fff001fee20 = v8072;

    // 0x14112de7c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t516;
    *(uint8_t*)0x7fff001fede6 = t517;
    *(uint8_t*)0x7fff001fede5 = t518;
    *(uint8_t*)0x7fff001fede4 = t519;
    *(uint8_t*)0x7fff001fede3 = t520;
    *(uint8_t*)0x7fff001fede2 = t521;
    *(uint8_t*)0x7fff001fede1 = t522;
    *(uint64_t*)0x7fff001fede0 = v8104;

    // 0x14112de86: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t523;
    *(uint8_t*)0x7fff001fee0e = t524;
    *(uint8_t*)0x7fff001fee0d = t525;
    *(uint8_t*)0x7fff001fee0c = t526;
    *(uint8_t*)0x7fff001fee0b = t527;
    *(uint8_t*)0x7fff001fee0a = t528;
    *(uint8_t*)0x7fff001fee09 = t529;
    *(uint64_t*)0x7fff001fee08 = v8127;

    // 0x14112dec2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8183;

    // 0x14112defe: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8226;

    // 0x14112df40: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t530;
    *(uint8_t*)0x7fff001fee06 = t531;
    *(uint8_t*)0x7fff001fee05 = t532;
    *(uint8_t*)0x7fff001fee04 = t533;
    *(uint8_t*)0x7fff001fee03 = t534;
    *(uint8_t*)0x7fff001fee02 = t535;
    *(uint8_t*)0x7fff001fee01 = t536;
    *(uint64_t*)0x7fff001fee00 = v8273;

    // 0x14112df62: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t537;
    *(uint8_t*)0x7fff001fee16 = t538;
    *(uint8_t*)0x7fff001fee15 = t539;
    *(uint8_t*)0x7fff001fee14 = t540;
    *(uint8_t*)0x7fff001fee13 = t541;
    *(uint8_t*)0x7fff001fee12 = t542;
    *(uint8_t*)0x7fff001fee11 = t543;
    *(uint64_t*)0x7fff001fee10 = v8336;

    // 0x14112dfcc: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = t544;
    *(uint8_t*)0x7fff001fedbe = t545;
    *(uint8_t*)0x7fff001fedbd = t546;
    *(uint8_t*)0x7fff001fedbc = t547;
    *(uint8_t*)0x7fff001fedbb = t548;
    *(uint8_t*)0x7fff001fedba = t549;
    *(uint8_t*)0x7fff001fedb9 = t550;
    *(uint64_t*)0x7fff001fedb8 = v8442;

    // 0x14112dffc: mov qword ptr [rbp - 0x70], r9
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8505;

    // 0x14112e013: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t551;
    *(uint8_t*)0x7fff001fee2e = t552;
    *(uint8_t*)0x7fff001fee2d = t553;
    *(uint8_t*)0x7fff001fee2c = t554;
    *(uint8_t*)0x7fff001fee2b = t555;
    *(uint8_t*)0x7fff001fee2a = t556;
    *(uint8_t*)0x7fff001fee29 = t557;
    *(uint64_t*)0x7fff001fee28 = v8538;

    // 0x14112e0bc: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8699;

    // 0x14112e0c8: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8716;

    // 0x14112e12d: mov qword ptr [rax + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t558;
    *(uint8_t*)0x7fff001fef46 = t559;
    *(uint8_t*)0x7fff001fef45 = t560;
    *(uint8_t*)0x7fff001fef44 = t561;
    *(uint8_t*)0x7fff001fef43 = t562;
    *(uint8_t*)0x7fff001fef42 = t563;
    *(uint8_t*)0x7fff001fef41 = t564;
    *(uint64_t*)0x7fff001fef40 = v8835;

    // 0x14112e154: mov qword ptr [rax + 0x108], r10
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8874;

    // 0x14112e17f: mov qword ptr [rax + 0x128], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8913;

    // 0x14112e1b3: mov qword ptr [rax + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t565;
    *(uint8_t*)0x7fff001fef96 = t566;
    *(uint8_t*)0x7fff001fef95 = t567;
    *(uint8_t*)0x7fff001fef94 = t568;
    *(uint8_t*)0x7fff001fef93 = t569;
    *(uint8_t*)0x7fff001fef92 = t570;
    *(uint8_t*)0x7fff001fef91 = t571;
    *(uint64_t*)0x7fff001fef90 = v8957;

    // 0x14112e1cf: mov qword ptr [rax + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t572;
    *(uint8_t*)0x7fff001fef9e = t573;
    *(uint8_t*)0x7fff001fef9d = t574;
    *(uint8_t*)0x7fff001fef9c = t575;
    *(uint8_t*)0x7fff001fef9b = t576;
    *(uint8_t*)0x7fff001fef9a = t577;
    *(uint8_t*)0x7fff001fef99 = t578;
    *(uint64_t*)0x7fff001fef98 = v8990;

    // 0x14112e1ff: mov qword ptr [rax + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t579;
    *(uint8_t*)0x7fff001fefb6 = t580;
    *(uint8_t*)0x7fff001fefb5 = t581;
    *(uint8_t*)0x7fff001fefb4 = t582;
    *(uint8_t*)0x7fff001fefb3 = t583;
    *(uint8_t*)0x7fff001fefb2 = t584;
    *(uint8_t*)0x7fff001fefb1 = t585;
    *(uint64_t*)0x7fff001fefb0 = v9043;

    // 0x14112e21f: mov qword ptr [rax + 0x198], r10
    *(uint8_t*)0x7fff001fefdf = t586;
    *(uint8_t*)0x7fff001fefde = t587;
    *(uint8_t*)0x7fff001fefdd = t588;
    *(uint8_t*)0x7fff001fefdc = t589;
    *(uint8_t*)0x7fff001fefdb = t590;
    *(uint8_t*)0x7fff001fefda = t591;
    *(uint8_t*)0x7fff001fefd9 = t592;
    *(uint64_t*)0x7fff001fefd8 = v9088;

    // 0x14112e261: mov qword ptr [rax + 0x1a0], r11
    *(uint64_t*)0x7fff001fefe0 = v9157;

    // 0x14112e27c: mov qword ptr [rax + 0x1b0], r10
    *(uint8_t*)0x7fff001feff7 = t593;
    *(uint8_t*)0x7fff001feff6 = t594;
    *(uint8_t*)0x7fff001feff5 = t595;
    *(uint8_t*)0x7fff001feff4 = t596;
    *(uint8_t*)0x7fff001feff3 = t597;
    *(uint8_t*)0x7fff001feff2 = t598;
    *(uint8_t*)0x7fff001feff1 = t599;
    *(uint64_t*)0x7fff001feff0 = v9186;

    // 0x1403a3c8a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x1403a3c8f;

    // 0x1403a3c97: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x1403a3c9b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t600;
    *(uint8_t*)0x7fff001feff6 = t601;
    *(uint8_t*)0x7fff001feff5 = t602;
    *(uint8_t*)0x7fff001feff4 = t603;
    *(uint8_t*)0x7fff001feff3 = t604;
    *(uint8_t*)0x7fff001feff2 = t605;
    *(uint8_t*)0x7fff001feff1 = t606;
    *(uint64_t*)0x7fff001feff0 = v9309;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = 0xa6;
    *(uint8_t*)0x7fff001fefee = 0x7d;
    *(uint8_t*)0x7fff001fefed = 0xf4;
    *(uint8_t*)0x7fff001fefec = 0xa;
    *(uint8_t*)0x7fff001fefeb = 0xad;
    *(uint8_t*)0x7fff001fefea = 0xaf;
    *(uint8_t*)0x7fff001fefe9 = 0xdd;
    *(uint64_t*)0x7fff001fefe8 = v9317;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t607;
    *(uint8_t*)0x7fff001fefe6 = t608;
    *(uint8_t*)0x7fff001fefe5 = t609;
    *(uint8_t*)0x7fff001fefe4 = t610;
    *(uint8_t*)0x7fff001fefe3 = t611;
    *(uint8_t*)0x7fff001fefe2 = t612;
    *(uint8_t*)0x7fff001fefe1 = t613;
    *(uint64_t*)0x7fff001fefe0 = v9349;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t614;
    *(uint8_t*)0x7fff001fefde = t615;
    *(uint8_t*)0x7fff001fefdd = t616;
    *(uint8_t*)0x7fff001fefdc = t617;
    *(uint8_t*)0x7fff001fefdb = t618;
    *(uint8_t*)0x7fff001fefda = t619;
    *(uint8_t*)0x7fff001fefd9 = t620;
    *(uint64_t*)0x7fff001fefd8 = v9347;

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
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;
```
