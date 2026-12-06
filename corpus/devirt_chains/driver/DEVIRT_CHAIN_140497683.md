# Devirtualized pseudocode — chain driver_140497683

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140497683` |
| seed | `0x7d10d90aed32b706` |
| insns_emulated | `3673` |
| expected_insns | `859` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9ecddc0c6c7bfba1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 876 |
| raw mem_writes | 6416 |
| stmts after lifting | 1966 |
| constant-only writes before fold | 996 |
| constant-only writes after fold  | 996 |
| byte-stores coalesced | 89 |
| stmts killed by DCE | 486 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.24 |

## Final register state (meta.final_regs)

```
   rax = 0x9ecddc0c6c7be67f
   rcx = 0x0
   rdx = 0x0
   r12 = 0xfc908373fbfab0f5
   r13 = 0x74f5ecd7e3039018
   rsp = 0x7fff001fef98
   rip = 0x9ecddc0c6c7bfba3
```

## CSE common sub-expressions

```
    t1 = (v4453 ^ v4449)
    t2 = (v4455 * v4449)
    t3 = (v4466 >> 0x3c)
    t4 = (v4475 >> 0x20)
    t5 = (v4477 >> (zext<64>(extract<7:0>(v4468)) & 0x3f))
    t6 = (v4484 ^ v4462)
    t7 = (v4503 * v4449)
    t8 = (v4516 ^ v4514)
    t9 = (v4518 * v4514)
   t10 = (v4529 >> 0x3c)
   t11 = (v4538 >> 0x20)
   t12 = (v4540 >> (zext<64>(extract<7:0>(v4531)) & 0x3f))
   t13 = (v4547 ^ v4525)
   t14 = (v4554 * v4514)
   t15 = (v4561 ^ v4510)
   t16 = (v4574 ^ v4572)
   t17 = (v4578 * v4572)
   t18 = (v4589 >> 0x3c)
   t19 = (v4598 >> 0x20)
   t20 = (v4600 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t21 = (v4614 ^ v4565)
   t22 = (v4607 ^ v4585)
   t23 = (v4623 * v4572)
   t24 = (v4630 ^ v4510)
   t25 = (v4641 ^ v4634)
   t26 = (v4643 | v4616)
   t27 = concat(extract<63:8>(v4703), ((v4708 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4703), (((v4708 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v4721 ^ v4719)
   t30 = (v4725 * v4719)
   t31 = (v4736 >> 0x3c)
   t32 = (v4745 >> 0x20)
   t33 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
   t34 = (v4754 ^ v4732)
   t35 = (v4761 * v4719)
   t36 = (v4768 ^ v4510)
   t37 = concat(0x0, ((v4794 == 1) ? 0x1 : 0x0))
   t38 = (v4802 ^ v4800)
   t39 = (v4804 * v4800)
   t40 = (v4815 >> 0x3c)
   t41 = (v4824 >> 0x20)
   t42 = (v4826 >> (zext<64>(extract<7:0>(v4817)) & 0x3f))
   t43 = zext<?>(v4841)
   t44 = zext<?>(v4844)
   t45 = (v4833 ^ v4811)
   t46 = (v4865 * v4800)
   t47 = (v4872 ^ v4510)
   t48 = (v4876 - v4495)
   t49 = (v4883 - v4699)
   t50 = (v4899 + v4891)
   t51 = (v4913 ^ v4909)
   t52 = (v4915 * v4909)
   t53 = (v4926 >> 0x3c)
   t54 = (v4935 >> 0x20)
   t55 = (v4937 >> (zext<64>(extract<7:0>(v4928)) & 0x3f))
   t56 = (v4953 ^ v4951)
   t57 = (v4955 * v4951)
   t58 = (v4966 >> 0x3c)
   t59 = (v4975 >> 0x20)
   t60 = (v4977 >> (zext<64>(extract<7:0>(v4968)) & 0x3f))
   t61 = (v4944 ^ v4922)
   t62 = (v4991 * v4909)
   t63 = (v4984 ^ v4962)
   t64 = (v5002 * v4951)
   t65 = (v4998 ^ v5009)
   t66 = (v5020 ^ v5013)
   t67 = (v5031 ^ v5029)
   t68 = (v5033 * v5029)
   t69 = (v5044 >> 0x3c)
   t70 = (v5053 >> 0x20)
   t71 = (v5055 >> (zext<64>(extract<7:0>(v5046)) & 0x3f))
   t72 = (v5062 ^ v5040)
   t73 = (v5069 * v5029)
   t74 = (v5076 ^ v5009)
   t75 = (v5087 ^ v5080)
   t76 = (v4901 * v4852)
   t77 = (v4699 + v5096)
   t78 = (v5120 + v4495)
   t79 = (v5130 - v5122)
   t80 = (v5089 | v5022)
   t81 = concat(extract<63:8>(v5080), ((v5149 == 1) ? 0x1 : 0x0))
   t82 = concat(extract<63:8>(v5080), 0x0)
   t83 = (v5162 ^ v5160)
   t84 = (v5164 * v5160)
   t85 = (v5175 >> 0x3c)
   t86 = (v5184 >> 0x20)
   t87 = (v5186 >> (zext<64>(extract<7:0>(v5177)) & 0x3f))
   t88 = (v5193 ^ v5171)
   t89 = (v5200 * v5160)
   t90 = (v5207 ^ v5009)
   t91 = concat(0x0, ((v5226 == 1) ? 0x1 : 0x0))
   t92 = (v5256 ^ v5254)
   t93 = (v5258 * v5254)
   t94 = (v5269 >> 0x3c)
   t95 = (v5278 >> 0x20)
   t96 = (v5280 >> (zext<64>(extract<7:0>(v5271)) & 0x3f))
   t97 = (v5287 ^ v5265)
   t98 = (v5294 * v5254)
   t99 = (v5301 ^ v5009)
  t100 = (v5305 - v4495)
  t101 = (v5312 - v4699)
  t102 = (v5320 - v5096)
  t103 = (v5344 + v5336)
  t104 = (v5122 + v2792)
  t105 = (v5370 + v5362)
  t106 = (v5403 & v4911)
  t107 = (v5405 + v5405)
  t108 = (v5420 + v4911)
  t109 = (v5422 - v5412)
  t110 = (v5424 & v5452)
  t111 = (v5461 >> 0x2a)
  t112 = (v5470 >> 0x29)
  t113 = zext<?>(v5479)
  t114 = zext<?>(v5495)
  t115 = (v5426 & v5452)
  t116 = zext<?>(v5519)
  t117 = zext<?>(v5528)
  t118 = (v5529 << 0x2a)
  t119 = (v5504 - v5544)
  t120 = (v5546 + v5537)
  t121 = (v5448 + v5562)
  t122 = (v5438 - v5566)
  t123 = (v5586 | v4686)
  t124 = zext<?>(v5610)
  t125 = zext<?>(v5613)
  t126 = zext<?>(v5621)
  t127 = zext<?>(v5624)
  t128 = zext<?>(v5632)
  t129 = zext<?>(v5641)
  t130 = zext<?>(v5644)
  t131 = zext<?>(v5652)
  t132 = zext<?>(v5661)
  t133 = zext<?>(v5670)
  t134 = zext<?>(v5679)
  t135 = (v5687 >> 0x1b)
  t136 = zext<?>(v5696)
  t137 = zext<?>(v5699)
  t138 = (v5707 >> 0x1a)
  t139 = zext<?>(v5716)
  t140 = concat(0x0, (((~(v5733) & ~(v5737)) == 1) ? 0x1 : 0x0))
  t141 = zext<?>(v5749)
  t142 = zext<?>(v5760)
  t143 = zext<?>(v5769)
  t144 = (v5770 << 0x1b)
  t145 = (v5680 | v5780)
  t146 = zext<?>(v5794)
  t147 = zext<?>(v5802)
  t148 = (v5810 >> 0x36)
  t149 = (v5819 >> 0x35)
  t150 = zext<?>(v5828)
  t151 = zext<?>(v5836)
  t152 = zext<?>(v5845)
  t153 = concat(0x0, ((v5866 == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v5870)
  t155 = concat(0x0, (((~(v5887) & ~(v5891)) == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v5895)
  t157 = zext<?>(v5903)
  t158 = concat(extract<63:16>(v5812), (extract<15:0>(v5812) + zext<?>(v5914)))
  t159 = zext<?>(v5928)
  t160 = (v5937 & v5787)
  t161 = zext<?>(v5946)
  t162 = (v5947 << 0x36)
  t163 = (v5939 - v5544)
  t164 = (v5962 - v5562)
  t165 = (v5970 + v5955)
  t166 = (v5988 & v5986)
  t167 = (v5990 + v5990)
  t168 = (v5986 + v4911)
  t169 = (v6005 - v5997)
  t170 = (v6013 & v6023)
  t171 = (v6015 & v6023)
  t172 = (v5978 - v5582)
  t173 = (v6039 * v5595)
  t174 = (v6073 >> 0x24)
  t175 = (v6082 >> 0x23)
  t176 = zext<?>(v6091)
  t177 = (v6099 >> 0x6)
  t178 = concat(0x0, (((~(v6117) & ~(v6121)) == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v6125)
  t180 = zext<?>(v6141)
  t181 = zext<?>(v6167)
  t182 = zext<?>(v6176)
  t183 = (v6177 << 0x24)
  t184 = (v6032 - v5544)
  t185 = (v6192 + v6185)
  t186 = (v6200 - v5562)
  t187 = (v5562 + v5544)
  t188 = (v6208 - v5582)
  t189 = (v6216 + v5582)
  t190 = (v6224 - v6047)
  t191 = (v6232 + v6047)
  t192 = zext<?>(v6270)
  t193 = zext<?>(v6273)
  t194 = zext<?>(v6281)
  t195 = zext<?>(v6290)
  t196 = zext<?>(v6297)
  t197 = (v6306 >> 0x17)
  t198 = (v6315 >> 0x17)
  t199 = zext<?>(v6324)
  t200 = zext<?>(v6332)
  t201 = zext<?>(v6337)
  t202 = zext<?>(v6345)
  t203 = zext<?>(v6353)
  t204 = (v6363 >> 0x18)
  t205 = (v6372 >> 0x18)
  t206 = zext<?>(v6381)
  t207 = zext<?>(v6384)
  t208 = zext<?>(v6392)
  t209 = concat(0x0, (((~(v6410) & ~(v6414)) == 1) ? 0x1 : 0x0))
  t210 = concat(0x0, (((~(v6427) & ~(v6431)) == 1) ? 0x1 : 0x0))
  t211 = zext<?>(v6435)
  t212 = zext<?>(v6446)
  t213 = zext<?>(v6454)
  t214 = zext<?>(v6463)
  t215 = zext<?>(v6472)
  t216 = (v6464 << 0x18)
  t217 = (v6354 | v6480)
  t218 = (v4911 >> 0x2f)
  t219 = (v6503 >> 0x2f)
  t220 = zext<?>(v6512)
  t221 = (v6293 >> 0x30)
  t222 = (v6494 >> 0x30)
  t223 = concat(0x0, (((~(v6545) & ~(v6549)) == 1) ? 0x1 : 0x0))
  t224 = zext<?>(v6553)
  t225 = concat(0x0, ((v6574 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v6578)
  t227 = zext<?>(v6586)
  t228 = concat(0x0, (((~(v6603) & ~(v6607)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v6637)
  t230 = zext<?>(v6646)
  t231 = concat(0x0, ((v6667 == 1) ? 0x1 : 0x0))
  t232 = zext<?>(v6671)
  t233 = zext<?>(v6679)
  t234 = zext<?>(v6687)
  t235 = zext<?>(v6696)
  t236 = zext<?>(v6705)
  t237 = zext<?>(v6714)
  t238 = (v6487 & v6723)
  t239 = (v6715 << 0x30)
  t240 = (v6725 | v6732)
  t241 = (v6755 | v6759)
  t242 = (v6761 | v6768)
  t243 = (v6770 | v6777)
  t244 = (v6786 - v6739)
  t245 = (v6788 * v6779)
  t246 = (v6796 + v6739)
  t247 = (v6819 - v6739)
  t248 = -(v6739)
  t249 = (v6831 + v6739)
  t250 = (v6837 - v6831)
  t251 = (v6821 - v6831)
  t252 = (v6845 + v6863)
  t253 = (v6855 - v6863)
  t254 = (v6757 | v6777)
  t255 = (v6875 * v6883)
  t256 = (v6890 + v6867)
  t257 = (v7058 * v4845)
  t258 = (v7048 - v7066)
  t259 = (v7078 + v7070)
  t260 = (v7100 + v7092)
  t261 = (v7138 + v7066)
  t262 = (v7170 + v7162)
  t263 = (v7172 + v6611)
  t264 = (v7396 * v7394)
  t265 = (v7402 >> 0x20)
  t266 = (v7411 >> 0x3c)
  t267 = (v7404 >> (zext<64>(extract<7:0>(v7413)) & 0x3f))
  t268 = (v7420 ^ v7398)
  t269 = (v7427 * v7394)
  t270 = (v7434 ^ v7384)
  t271 = (v7445 * v7438)
  t272 = -(v7447)
  t273 = (v7463 * v7438)
  t274 = -(v7465)
  t275 = (v7481 * v7438)
  t276 = (v7487 ^ v7384)
  t277 = (v7489 ^ v7483)
  t278 = (v7388 * v7438)
  t279 = (v7523 - v7519)
  t280 = extract<63:56>(v2048)
  t281 = extract<55:48>(v2048)
  t282 = extract<47:40>(v2048)
  t283 = extract<39:32>(v2048)
  t284 = extract<31:24>(v2048)
  t285 = extract<23:16>(v2048)
  t286 = extract<15:8>(v2048)
  t287 = extract<63:56>(v2050)
  t288 = extract<55:48>(v2050)
  t289 = extract<47:40>(v2050)
  t290 = extract<39:32>(v2050)
  t291 = extract<31:24>(v2050)
  t292 = extract<23:16>(v2050)
  t293 = extract<15:8>(v2050)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2058)
  t302 = extract<55:48>(v2058)
  t303 = extract<47:40>(v2058)
  t304 = extract<39:32>(v2058)
  t305 = extract<31:24>(v2058)
  t306 = extract<23:16>(v2058)
  t307 = extract<15:8>(v2058)
  t308 = extract<63:56>(v2056)
  t309 = extract<55:48>(v2056)
  t310 = extract<47:40>(v2056)
  t311 = extract<39:32>(v2056)
  t312 = extract<31:24>(v2056)
  t313 = extract<23:16>(v2056)
  t314 = extract<15:8>(v2056)
  t315 = extract<63:56>(v2051)
  t316 = extract<55:48>(v2051)
  t317 = extract<47:40>(v2051)
  t318 = extract<39:32>(v2051)
  t319 = extract<31:24>(v2051)
  t320 = extract<23:16>(v2051)
  t321 = extract<15:8>(v2051)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2055)
  t330 = extract<55:48>(v2055)
  t331 = extract<47:40>(v2055)
  t332 = extract<39:32>(v2055)
  t333 = extract<31:24>(v2055)
  t334 = extract<23:16>(v2055)
  t335 = extract<15:8>(v2055)
  t336 = extract<63:56>(v2057)
  t337 = extract<55:48>(v2057)
  t338 = extract<47:40>(v2057)
  t339 = extract<39:32>(v2057)
  t340 = extract<31:24>(v2057)
  t341 = extract<23:16>(v2057)
  t342 = extract<15:8>(v2057)
  t343 = extract<63:56>(v2403)
  t344 = extract<55:48>(v2403)
  t345 = extract<47:40>(v2403)
  t346 = extract<39:32>(v2403)
  t347 = extract<31:24>(v2403)
  t348 = extract<23:16>(v2403)
  t349 = extract<15:8>(v2403)
  t350 = extract<63:56>(v2059)
  t351 = extract<55:48>(v2059)
  t352 = extract<47:40>(v2059)
  t353 = extract<39:32>(v2059)
  t354 = extract<31:24>(v2059)
  t355 = extract<23:16>(v2059)
  t356 = extract<15:8>(v2059)
  t357 = extract<63:56>(v2049)
  t358 = extract<55:48>(v2049)
  t359 = extract<47:40>(v2049)
  t360 = extract<39:32>(v2049)
  t361 = extract<31:24>(v2049)
  t362 = extract<23:16>(v2049)
  t363 = extract<15:8>(v2049)
  t364 = extract<63:56>(v3108)
  t365 = extract<55:48>(v3108)
  t366 = extract<47:40>(v3108)
  t367 = extract<39:32>(v3108)
  t368 = extract<31:24>(v3108)
  t369 = extract<23:16>(v3108)
  t370 = extract<15:8>(v3108)
  t371 = extract<63:56>(v3121)
  t372 = extract<55:48>(v3121)
  t373 = extract<47:40>(v3121)
  t374 = extract<39:32>(v3121)
  t375 = extract<31:24>(v3121)
  t376 = extract<23:16>(v3121)
  t377 = extract<15:8>(v3121)
  t378 = extract<63:56>(v3134)
  t379 = extract<55:48>(v3134)
  t380 = extract<47:40>(v3134)
  t381 = extract<39:32>(v3134)
  t382 = extract<31:24>(v3134)
  t383 = extract<23:16>(v3134)
  t384 = extract<15:8>(v3134)
  t385 = extract<63:56>(v3147)
  t386 = extract<55:48>(v3147)
  t387 = extract<47:40>(v3147)
  t388 = extract<39:32>(v3147)
  t389 = extract<31:24>(v3147)
  t390 = extract<23:16>(v3147)
  t391 = extract<15:8>(v3147)
  t392 = (v4772 - v4779)
  t393 = (((v4708 == 1) ? 0x1 : 0x0) & 0x1)
  t394 = zext<?>(v4840)
  t395 = (extract<31:0>(v4798) & v4841)
  t396 = extract<63:56>(v4845)
  t397 = extract<55:48>(v4845)
  t398 = extract<47:40>(v4845)
  t399 = extract<39:32>(v4845)
  t400 = extract<31:24>(v4844)
  t401 = extract<23:16>(v4844)
  t402 = extract<15:8>(v4844)
  t403 = (v5211 - v5218)
  t404 = extract<63:56>(v5384)
  t405 = extract<55:48>(v5384)
  t406 = extract<47:40>(v5384)
  t407 = extract<39:32>(v5384)
  t408 = extract<31:24>(v5384)
  t409 = extract<23:16>(v5384)
  t410 = extract<15:8>(v5384)
  t411 = (extract<31:0>(v5472) & 0x13c7f)
  t412 = (v5454 - v5420)
  t413 = (extract<31:0>(v5463) + zext<?>(v5489))
  t414 = (v5454 - v5504)
  t415 = (v5495 - (v5479 + zext<?>(v5513)))
  t416 = (v5519 + 0x209e3f)
  t417 = extract<63:56>(v5588)
  t418 = extract<55:48>(v5588)
  t419 = extract<47:40>(v5588)
  t420 = extract<39:32>(v5588)
  t421 = extract<31:24>(v5588)
  t422 = extract<23:16>(v5588)
  t423 = extract<15:8>(v5588)
  t424 = extract<31:0>(v4911)
  t425 = (v5610 & 0x7ffffff)
  t426 = (v5621 & 0x3eeecc4)
  t427 = (v5624 + v5624)
  t428 = extract<31:0>((0x7eeecc4 + v4911))
  t429 = (v5641 & 0x7ffffff)
  t430 = -(v5632)
  t431 = (v5652 + extract<31:0>(v4911))
  t432 = (v5661 + 0x7eeecc4)
  t433 = (v5670 & 0x7ffffff)
  t434 = extract<31:0>(v5689)
  t435 = (v5696 & 0x7ffffff)
  t436 = (extract<31:0>(v5709) & 0x5e978a3)
  t437 = (v5679 - v5644)
  t438 = (v5644 - v5613)
  t439 = ((extract<31:0>(v5689) + 0x6f4bc51) + zext<?>(v5743))
  t440 = (v5749 - v5716)
  t441 = (v5760 - extract<31:0>(v5739))
  t442 = (v5769 & 0x7ffffff)
  t443 = (v5749 & 0x7ffffff)
  t444 = (extract<31:0>(v5821) & 0x36f)
  t445 = (v5716 + extract<31:0>(v5739))
  t446 = -(v5836)
  t447 = (v5845 & 0x7ffffff)
  t448 = (extract<31:0>(v5868) & extract<31:0>(v5739))
  t449 = (v5794 - v5802)
  t450 = (extract<31:0>(v5893) | v5870)
  t451 = (v5895 + v5828)
  t452 = (v5802 - v5699)
  t453 = (extract<31:0>(v5920) - v5903)
  t454 = (v5928 + 0x1b7)
  t455 = (extract<31:0>(v6084) & 0x1c81ade)
  t456 = (v6032 - v6025)
  t457 = (extract<31:0>(v6123) | v6091)
  t458 = (extract<31:0>(v6101) - 0xa1d2195)
  t459 = (extract<31:0>(v6075) + zext<?>(v6135))
  t460 = (v6141 - v6125)
  t461 = (v6167 + 0x8e40d6f)
  t462 = extract<31:0>(v6268)
  t463 = (v6270 & extract<31:0>(v4911))
  t464 = (v6273 + v6273)
  t465 = extract<31:0>((v6268 + v4911))
  t466 = (v6290 - v6281)
  t467 = (extract<31:0>(v6308) & extract<31:0>(v6317))
  t468 = extract<31:0>(v6293)
  t469 = (v6332 & 0xffffff)
  t470 = (v6290 & 0xffffff)
  t471 = (v6297 & 0xffffff)
  t472 = extract<31:0>(v6374)
  t473 = (v6381 & 0xffffff)
  t474 = (extract<31:0>(v6374) + extract<31:0>(v6365))
  t475 = (v6337 - v6345)
  t476 = (v6353 - v6345)
  t477 = (v6392 + extract<31:0>(v6416))
  t478 = (v6435 & 0xffffff)
  t479 = (v6435 - v6324)
  t480 = (v6454 - extract<31:0>(v6433))
  t481 = (0xffffff & v6463)
  t482 = (extract<31:0>(v6505) & extract<31:0>(v6496))
  t483 = (v6384 - v6446)
  t484 = (extract<31:0>(v6365) + extract<31:0>(v6416))
  t485 = (v6553 & 0xffffff)
  t486 = (extract<31:0>(v6576) & extract<31:0>(v6416))
  t487 = (v6578 | extract<31:0>(v6551))
  t488 = (v6472 - v6446)
  t489 = extract<63:56>(v6611)
  t490 = extract<55:48>(v6611)
  t491 = extract<47:40>(v6611)
  t492 = extract<39:32>(v6611)
  t493 = extract<31:24>(v6611)
  t494 = extract<23:16>(v6611)
  t495 = extract<15:8>(v6611)
  t496 = extract<63:56>(v6260)
  t497 = extract<55:48>(v6260)
  t498 = extract<47:40>(v6260)
  t499 = extract<39:32>(v6260)
  t500 = extract<31:24>(v6260)
  t501 = extract<23:16>(v6260)
  t502 = extract<15:8>(v6260)
  t503 = (v6324 + extract<31:0>(v6433))
  t504 = -(v6637)
  t505 = (v6646 & 0xffffff)
  t506 = (extract<31:0>(v6669) & extract<31:0>(v6433))
  t507 = (v6671 | extract<31:0>(v6635))
  t508 = (v6679 + v6512)
  t509 = (extract<31:0>(v6529) + extract<31:0>(v6522))
  t510 = (v6696 + v6586)
  t511 = (v6705 - v6687)
  t512 = extract<63:56>(v6800)
  t513 = extract<55:48>(v6800)
  t514 = extract<47:40>(v6800)
  t515 = extract<39:32>(v6800)
  t516 = extract<31:24>(v6800)
  t517 = extract<23:16>(v6800)
  t518 = extract<15:8>(v6800)
  t519 = extract<63:56>(v6894)
  t520 = extract<55:48>(v6894)
  t521 = extract<47:40>(v6894)
  t522 = extract<39:32>(v6894)
  t523 = extract<31:24>(v6894)
  t524 = extract<23:16>(v6894)
  t525 = extract<15:8>(v6894)
  t526 = extract<63:56>(v7250)
  t527 = extract<55:48>(v7250)
  t528 = extract<47:40>(v7250)
  t529 = extract<39:32>(v7250)
  t530 = extract<31:24>(v7250)
  t531 = extract<23:16>(v7250)
  t532 = extract<15:8>(v7250)
  t533 = extract<63:56>(v7226)
  t534 = extract<55:48>(v7226)
  t535 = extract<47:40>(v7226)
  t536 = extract<39:32>(v7226)
  t537 = extract<31:24>(v7226)
  t538 = extract<23:16>(v7226)
  t539 = extract<15:8>(v7226)
  t540 = extract<63:56>(v7248)
  t541 = extract<55:48>(v7248)
  t542 = extract<47:40>(v7248)
  t543 = extract<39:32>(v7248)
  t544 = extract<31:24>(v7248)
  t545 = extract<23:16>(v7248)
  t546 = extract<15:8>(v7248)
  t547 = extract<63:56>(v7234)
  t548 = extract<55:48>(v7234)
  t549 = extract<47:40>(v7234)
  t550 = extract<39:32>(v7234)
  t551 = extract<31:24>(v7234)
  t552 = extract<23:16>(v7234)
  t553 = extract<15:8>(v7234)
  t554 = extract<63:56>(v7266)
  t555 = extract<55:48>(v7266)
  t556 = extract<47:40>(v7266)
  t557 = extract<39:32>(v7266)
  t558 = extract<31:24>(v7266)
  t559 = extract<23:16>(v7266)
  t560 = extract<15:8>(v7266)
  t561 = extract<63:56>(v7264)
  t562 = extract<55:48>(v7264)
  t563 = extract<47:40>(v7264)
  t564 = extract<39:32>(v7264)
  t565 = extract<31:24>(v7264)
  t566 = extract<23:16>(v7264)
  t567 = extract<15:8>(v7264)
  t568 = extract<7:0>(v7525)
  t569 = (0x2 * extract<7:0>(v7525))
  t570 = (0x3 * extract<7:0>(v7525))
  t571 = (0x4 * extract<7:0>(v7525))
  t572 = (0x5 * extract<7:0>(v7525))
  t573 = (0x6 * extract<7:0>(v7525))
  t574 = (0x7 * extract<7:0>(v7525))
  t575 = (0x8 * extract<7:0>(v7525))
  t576 = (0x9 * extract<7:0>(v7525))
  t577 = (0xa * extract<7:0>(v7525))
  t578 = (0xb * extract<7:0>(v7525))
  t579 = (0xc * extract<7:0>(v7525))
  t580 = (0xd * extract<7:0>(v7525))
  t581 = (0xe * extract<7:0>(v7525))
  t582 = (0xf * extract<7:0>(v7525))
  t583 = (0x10 * extract<7:0>(v7525))
  t584 = (0x11 * extract<7:0>(v7525))
  t585 = (0x12 * extract<7:0>(v7525))
  t586 = (0x13 * extract<7:0>(v7525))
  t587 = (0x14 * extract<7:0>(v7525))
  t588 = (0x15 * extract<7:0>(v7525))
  t589 = (0x16 * extract<7:0>(v7525))
  t590 = (0x17 * extract<7:0>(v7525))
  t591 = (0x18 * extract<7:0>(v7525))
  t592 = (0x19 * extract<7:0>(v7525))
  t593 = (0x1a * extract<7:0>(v7525))
  t594 = (0x1b * extract<7:0>(v7525))
  t595 = (0x1c * extract<7:0>(v7525))
  t596 = (0x1d * extract<7:0>(v7525))
  t597 = (0x1e * extract<7:0>(v7525))
  t598 = (0x1f * extract<7:0>(v7525))
  t599 = (0x20 * extract<7:0>(v7525))
  t600 = (0x21 * extract<7:0>(v7525))
  t601 = (0x22 * extract<7:0>(v7525))
  t602 = (0x23 * extract<7:0>(v7525))
  t603 = (0x24 * extract<7:0>(v7525))
  t604 = (0x25 * extract<7:0>(v7525))
  t605 = (0x26 * extract<7:0>(v7525))
  t606 = (0x27 * extract<7:0>(v7525))
  t607 = (0x28 * extract<7:0>(v7525))
  t608 = (0x29 * extract<7:0>(v7525))
  t609 = (0x2a * extract<7:0>(v7525))
  t610 = (0x2b * extract<7:0>(v7525))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421f6aa4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410d30e3: mov rbp, rsp
    rbp = v2770;

    // 0x1410d30ed: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410d30f5: mov r9, r12
    r9 = v2673;

    // 0x1410d30f8: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1410d311f: mov rsi, rdx
    rsi = v2835;

    // 0x1410d3126: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x1410d314b: imul rdx, rsi
    rdx = v2871;

    // 0x1410d3166: mov r8, rsi
    r8 = v2911;

    // 0x1410d316d: mov rdi, qword ptr [r9 + 0xc0]
    rdi = v2390;

    // 0x1410d3195: imul rcx, r8
    rcx = v2967;

    // 0x1410d31b4: mov rdx, r12
    rdx = v2850;

    // 0x1410d31d0: mov rdx, r12
    rdx = v2850;

    // 0x1410d31e0: mov rcx, qword ptr [r9 + 8]
    rcx = v2048;

    // 0x1410d31e8: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x1410d31f3: mov rcx, qword ptr [r9 + 0x158]
    rcx = v2059;

    // 0x1410d31fe: mov rcx, qword ptr [r9 + 0x170]
    rcx = v2049;

    // 0x1410d3232: or r8, rax
    r8 = v3183;

    // 0x1410d323f: mov rdx, rsi
    rdx = v3162;

    // 0x1410d3242: xor rdx, rax
    rdx = v3197;

    // 0x1410d3249: mov rcx, rdx
    rcx = v3208;

    // 0x1410d3250: mov r13, rdx
    r13 = v3208;

    // 0x1410d3267: mov r10, rsi
    r10 = v3162;

    // 0x1410d326a: xor r10, rdi
    r10 = v3244;

    // 0x1410d3271: mov rcx, r10
    rcx = v3255;

    // 0x1410d3278: mov rdx, r10
    rdx = v3255;

    // 0x1410d329a: mov rdi, rsi
    rdi = v3162;

    // 0x1410d329d: xor rdi, rax
    rdi = v3306;

    // 0x1410d32a4: mov rcx, rdi
    rcx = v3317;

    // 0x1410d32ab: mov r10, rdi
    r10 = v3317;

    // 0x1410d32e5: or rdx, rcx
    rdx = v3348;

    // 0x1410d32f5: mov r10, rsi
    r10 = v3162;

    // 0x1410d32f8: xor r10, rdx
    r10 = v3408;

    // 0x1410d32ff: mov rcx, r10
    rcx = v3419;

    // 0x1410d3306: mov r11, r10
    r11 = v3419;

    // 0x1410d3369: mov rdx, rsi
    rdx = v3162;

    // 0x1410d336c: mov r15, rsi
    r15 = v3162;

    // 0x1410d336f: xor r15, rbx
    r15 = v3543;

    // 0x1410d3376: mov rcx, r15
    rcx = v3556;

    // 0x1410d337d: mov r11, r15
    r11 = v3556;

    // 0x1410d3391: mov rax, rdx
    rax = v3545;

    // 0x1410d3394: mov r9, rdx
    r9 = v3545;

    // 0x1410d3397: xor rax, rsi
    rax = v3585;

    // 0x1410d339e: mov rcx, rax
    rcx = v3598;

    // 0x1410d33a5: mov rdx, rax
    rdx = v3598;

    // 0x1410d33d7: mov r11, r9
    r11 = v3589;

    // 0x1410d33de: xor r11, rsi
    r11 = v3665;

    // 0x1410d33e5: mov rcx, r11
    rcx = v3687;

    // 0x1410d33ec: mov rbx, r11
    rbx = v3687;

    // 0x1410d340d: mov r15, qword ptr [rbp - 0x30]
    r15 = v3480;

    // 0x1410d3411: imul r14, r15
    r14 = v3384;

    // 0x1410d3417: or rcx, rax
    rcx = v3658;

    // 0x1410d3427: mov rsi, r9
    rsi = v3589;

    // 0x1410d342a: xor rsi, rax
    rsi = v3765;

    // 0x1410d3431: mov rcx, rsi
    rcx = v3776;

    // 0x1410d3438: mov r11, rsi
    r11 = v3776;

    // 0x1410d3463: imul rdi, rax
    rdi = v3535;

    // 0x1410d3467: mov r11, rax
    r11 = v3837;

    // 0x1410d3483: mov r9, qword ptr [rbp - 0x18]
    r9 = v2835;

    // 0x1410d3495: mov r10, qword ptr [rbp - 0x10]
    r10 = v2807;

    // 0x1410d34a2: sub rax, rcx
    rax = v3917;

    // 0x1410d34b6: add rax, rcx
    rax = v3943;

    // 0x1410d34b9: mov rdi, qword ptr [rbp - 8]
    rdi = v2911;

    // 0x1410d34bd: imul rsi, rdi
    rsi = v3935;

    // 0x1410d34f2: sub rax, rcx
    rax = v4014;

    // 0x1410d3505: mov rbx, rcx
    rbx = v4040;

    // 0x1410d3532: imul rcx, r9
    rcx = v4078;

    // 0x1410d3556: imul rsi, rdi
    rsi = v4117;

    // 0x1410d3592: mov r12, r8
    r12 = v3995;

    // 0x1410d3595: add rax, rdi
    rax = v4182;

    // 0x1410d35a9: mov r8, qword ptr [rbp - 0x28]
    r8 = v3589;

    // 0x1410d35ad: mov rsi, r8
    rsi = v4217;

    // 0x1410d35b0: xor rsi, rax
    rsi = v4215;

    // 0x1410d35b7: mov rcx, rsi
    rcx = v4228;

    // 0x1410d35be: mov rdi, rsi
    rdi = v4228;

    // 0x1410d35e3: mov rsi, r8
    rsi = v4217;

    // 0x1410d35e6: xor rsi, rax
    rsi = v4286;

    // 0x1410d35ed: mov rcx, rsi
    rcx = v4297;

    // 0x1410d35f4: mov r8, rsi
    r8 = v4297;

    // 0x1410d35fb: shr r8, cl
    r8 = v4312;

    // 0x1410d362d: imul rax, r15
    rax = v4395;

    // 0x1410d363e: imul rdx, rcx
    rdx = v4409;

    // 0x1410d3645: mov rax, r8
    rax = v4375;

    // 0x1410d3662: mov r9, qword ptr [rbp - 0x38]
    r9 = v3134;

    // 0x1410d3666: mov r8, r9
    r8 = v4451;

    // 0x1410d3669: xor r8, rdi
    r8 = t1;

    // 0x1410d366c: imul r8, rdi
    r8 = t2;

    // 0x1410d3670: mov rcx, r8
    rcx = v4462;

    // 0x1410d3673: shr rcx, 0x3c
    rcx = t3;

    // 0x1410d3677: mov rax, r8
    rax = v4462;

    // 0x1410d367a: shr rax, 0x20
    rax = t4;

    // 0x1410d367e: shr rax, cl
    rax = t5;

    // 0x1410d3681: imul rsi, r11
    rsi = v4441;

    // 0x1410d3688: xor rax, r8
    rax = t6;

    // 0x1410d368b: imul rax, rdi
    rax = t7;

    // 0x1410d3699: mov r8, r9
    r8 = v4451;

    // 0x1410d369c: xor r8, rdi
    r8 = t8;

    // 0x1410d369f: imul r8, rdi
    r8 = t9;

    // 0x1410d36a3: mov rcx, r8
    rcx = v4525;

    // 0x1410d36a6: shr rcx, 0x3c
    rcx = t10;

    // 0x1410d36aa: mov rdx, r8
    rdx = v4525;

    // 0x1410d36ad: shr rdx, 0x20
    rdx = t11;

    // 0x1410d36b1: shr rdx, cl
    rdx = t12;

    // 0x1410d36b4: xor rdx, r8
    rdx = t13;

    // 0x1410d36b7: imul rdx, rdi
    rdx = t14;

    // 0x1410d36bb: xor rdx, rax
    rdx = t15;

    // 0x1410d36c8: mov r8, r9
    r8 = v4451;

    // 0x1410d36cb: mov r11, r9
    r11 = v4451;

    // 0x1410d36ce: xor r8, rdi
    r8 = t16;

    // 0x1410d36d1: imul r8, rdi
    r8 = t17;

    // 0x1410d36d5: mov rcx, r8
    rcx = v4585;

    // 0x1410d36d8: shr rcx, 0x3c
    rcx = t18;

    // 0x1410d36dc: mov r9, r8
    r9 = v4585;

    // 0x1410d36df: shr r9, 0x20
    r9 = t19;

    // 0x1410d36e3: shr r9, cl
    r9 = t20;

    // 0x1410d36f0: xor rcx, rdx
    rcx = t21;

    // 0x1410d36f3: xor r9, r8
    r9 = t22;

    // 0x1410d36f6: imul r9, rdi
    r9 = t23;

    // 0x1410d36fa: xor r9, rax
    r9 = t24;

    // 0x1410d3707: xor rdx, r9
    rdx = t25;

    // 0x1410d3715: mov r9, qword ptr [rbp - 8]
    r9 = v2911;

    // 0x1410d3731: imul rdi, r8
    rdi = v4678;

    // 0x1410d3735: or rdx, rcx
    rdx = t26;

    // 0x1410d3738: sete dl
    rdx = t27;

    // 0x1410d373b: and dl, r9b
    rdx = t28;

    // 0x1410d3748: mov r9, r11
    r9 = v4576;

    // 0x1410d374b: mov r14, r11
    r14 = v4576;

    // 0x1410d374e: xor r9, r8
    r9 = t29;

    // 0x1410d3751: imul r9, r8
    r9 = t30;

    // 0x1410d3755: mov rcx, r9
    rcx = v4732;

    // 0x1410d3758: shr rcx, 0x3c
    rcx = t31;

    // 0x1410d375c: mov r11, r9
    r11 = v4732;

    // 0x1410d375f: shr r11, 0x20
    r11 = t32;

    // 0x1410d3763: shr r11, cl
    r11 = t33;

    // 0x1410d3766: xor r11, r9
    r11 = t34;

    // 0x1410d3769: imul r11, r8
    r11 = t35;

    // 0x1410d376d: xor r11, rax
    r11 = t36;

    // 0x1410d3780: sete r8b
    r8 = t37;

    // 0x1410d3784: mov rbx, r8
    rbx = v4796;

    // 0x1410d3791: mov r9, r14
    r9 = v4723;

    // 0x1410d3794: xor r9, r8
    r9 = t38;

    // 0x1410d3797: imul r9, r8
    r9 = t39;

    // 0x1410d379b: mov rcx, r9
    rcx = v4811;

    // 0x1410d379e: shr rcx, 0x3c
    rcx = t40;

    // 0x1410d37a2: mov r11, r9
    r11 = v4811;

    // 0x1410d37a5: shr r11, 0x20
    r11 = t41;

    // 0x1410d37a9: shr r11, cl
    r11 = t42;

    // 0x1410d37ac: movzx ecx, dl
    rcx = t43;

    // 0x1410d37af: and ebx, ecx
    rbx = t44;

    // 0x1410d37b1: mov r15, rbx
    r15 = v4845;

    // 0x1410d37b8: xor r11, r9
    r11 = t45;

    // 0x1410d37bb: imul r11, r8
    r11 = t46;

    // 0x1410d37bf: xor r11, rax
    r11 = t47;

    // 0x1410d37c2: sub r11, rsi
    r11 = t48;

    // 0x1410d37c5: sub r11, rdi
    r11 = t49;

    // 0x1410d37d2: add rdx, r11
    rdx = t50;

    // 0x1410d37df: mov r13, qword ptr [rbp - 0x80]
    r13 = v3121;

    // 0x1410d37e3: mov rbx, r13
    rbx = v4911;

    // 0x1410d37e6: xor rbx, r11
    rbx = t51;

    // 0x1410d37e9: imul rbx, r11
    rbx = t52;

    // 0x1410d37ed: mov rcx, rbx
    rcx = v4922;

    // 0x1410d37f0: shr rcx, 0x3c
    rcx = t53;

    // 0x1410d37f4: mov rax, rbx
    rax = v4922;

    // 0x1410d37f7: shr rax, 0x20
    rax = t54;

    // 0x1410d37fb: shr rax, cl
    rax = t55;

    // 0x1410d3808: mov r14, r13
    r14 = v4911;

    // 0x1410d380b: xor r14, r9
    r14 = t56;

    // 0x1410d380e: imul r14, r9
    r14 = t57;

    // 0x1410d3812: mov rcx, r14
    rcx = v4962;

    // 0x1410d3815: shr rcx, 0x3c
    rcx = t58;

    // 0x1410d3819: mov r8, r14
    r8 = v4962;

    // 0x1410d381c: shr r8, 0x20
    r8 = t59;

    // 0x1410d3820: shr r8, cl
    r8 = t60;

    // 0x1410d3823: xor rax, rbx
    rax = t61;

    // 0x1410d3826: imul rax, r11
    rax = t62;

    // 0x1410d382a: xor r8, r14
    r8 = t63;

    // 0x1410d382d: imul r8, r9
    r8 = t64;

    // 0x1410d3831: xor rax, r8
    rax = t65;

    // 0x1410d383e: xor r11, rax
    r11 = t66;

    // 0x1410d384b: mov r9, r13
    r9 = v4911;

    // 0x1410d384e: xor r9, rax
    r9 = t67;

    // 0x1410d3851: imul r9, rax
    r9 = t68;

    // 0x1410d3855: mov rcx, r9
    rcx = v5040;

    // 0x1410d3858: shr rcx, 0x3c
    rcx = t69;

    // 0x1410d385c: mov rbx, r9
    rbx = v5040;

    // 0x1410d385f: shr rbx, 0x20
    rbx = t70;

    // 0x1410d3863: shr rbx, cl
    rbx = t71;

    // 0x1410d3866: xor rbx, r9
    rbx = t72;

    // 0x1410d3869: imul rbx, rax
    rbx = t73;

    // 0x1410d386d: xor rbx, r8
    rbx = t74;

    // 0x1410d387a: xor rcx, rbx
    rcx = t75;

    // 0x1410d387d: imul rdx, r15
    rdx = t76;

    // 0x1410d388c: lea r9, [rdi + rdx]
    r9 = t77;

    // 0x1410d3890: add r9, rsi
    r9 = t78;

    // 0x1410d389d: sub rax, r9
    rax = t79;

    // 0x1410d38a4: or rcx, r11
    rcx = t80;

    // 0x1410d38a7: sete bl
    rbx = t81;

    // 0x1410d38aa: and bl, r12b
    rbx = t82;

    // 0x1410d38b7: mov r11, r13
    r11 = v4911;

    // 0x1410d38ba: xor r11, r10
    r11 = t83;

    // 0x1410d38bd: imul r11, r10
    r11 = t84;

    // 0x1410d38c1: mov rcx, r11
    rcx = v5171;

    // 0x1410d38c4: shr rcx, 0x3c
    rcx = t85;

    // 0x1410d38c8: mov r14, r11
    r14 = v5171;

    // 0x1410d38cb: shr r14, 0x20
    r14 = t86;

    // 0x1410d38cf: shr r14, cl
    r14 = t87;

    // 0x1410d38d2: xor r14, r11
    r14 = t88;

    // 0x1410d38d5: imul r14, r10
    r14 = t89;

    // 0x1410d38d9: xor r14, r8
    r14 = t90;

    // 0x1410d38ef: sete r10b
    r10 = t91;

    // 0x1410d38f9: mov r14, r10
    r14 = v5234;

    // 0x1410d390a: mov r11, r13
    r11 = v4911;

    // 0x1410d390d: xor r11, r10
    r11 = t92;

    // 0x1410d3910: imul r11, r10
    r11 = t93;

    // 0x1410d3914: mov rcx, r11
    rcx = v5265;

    // 0x1410d3917: shr rcx, 0x3c
    rcx = t94;

    // 0x1410d391b: mov rbx, r11
    rbx = v5265;

    // 0x1410d391e: shr rbx, 0x20
    rbx = t95;

    // 0x1410d3922: shr rbx, cl
    rbx = t96;

    // 0x1410d3925: xor rbx, r11
    rbx = t97;

    // 0x1410d3928: imul rbx, r10
    rbx = t98;

    // 0x1410d392c: xor rbx, r8
    rbx = t99;

    // 0x1410d392f: sub rbx, rsi
    rbx = t100;

    // 0x1410d3932: sub rbx, rdi
    rbx = t101;

    // 0x1410d3935: sub rbx, rdx
    rbx = t102;

    // 0x1410d3938: sub rbx, rax
    rbx = v5328;

    // 0x1410d3945: add rcx, rbx
    rcx = t103;

    // 0x1410d3948: add r9, qword ptr [rbp - 0x58]
    r9 = t104;

    // 0x1410d394c: add r9, rax
    r9 = v5354;

    // 0x1410d3959: add rax, r9
    rax = t105;

    // 0x1410d3960: add rax, rcx
    rax = v5372;

    // 0x1410d3971: and rax, r13
    rax = t106;

    // 0x1410d3974: add rax, rax
    rax = t107;

    // 0x1410d3981: lea r15, [rcx + r13]
    r15 = t108;

    // 0x1410d3985: mov rdx, r15
    rdx = v5422;

    // 0x1410d3988: sub r15, rax
    r15 = t109;

    // 0x1410d398b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3589;

    // 0x1410d398f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3108;

    // 0x1410d3993: sub r12, rsi
    r12 = v5436;

    // 0x1410d3996: mov rax, qword ptr [rbp - 0x30]
    rax = v3480;

    // 0x1410d399a: imul rax, r12
    rax = v5438;

    // 0x1410d39a8: and rdx, rdi
    rdx = t110;

    // 0x1410d39ab: mov r9, r13
    r9 = v4911;

    // 0x1410d39ae: shr r9, 0x2a
    r9 = t111;

    // 0x1410d39b2: mov r8, r13
    r8 = v4911;

    // 0x1410d39b5: shr r8, 0x29
    r8 = t112;

    // 0x1410d39b9: and r8d, 0x13c7f
    r8 = t113;

    // 0x1410d39c3: adc r9d, 0
    r9 = t114;

    // 0x1410d39c7: and r15, rdi
    r15 = t115;

    // 0x1410d39cd: sbb r9d, r8d
    r9 = t116;

    // 0x1410d39d0: add r9d, 0x209e3f
    r9 = t117;

    // 0x1410d39d7: shl r9, 0x2a
    r9 = t118;

    // 0x1410d39db: lea r8, [rsi + rax]
    r8 = v5448;

    // 0x1410d39df: sub r15, r8
    r15 = t119;

    // 0x1410d39e2: add r15, r9
    r15 = t120;

    // 0x1410d39e5: imul r15, qword ptr [rbp - 0x50]
    r15 = v5554;

    // 0x1410d39ea: add rax, r15
    rax = t121;

    // 0x1410d39ed: sub r12, rax
    r12 = t122;

    // 0x1410d39f0: imul r12, qword ptr [rbp - 0x48]
    r12 = v5574;

    // 0x1410d39f5: mov rax, qword ptr [rbp - 8]
    rax = v4845;

    // 0x1410d39f9: or rax, qword ptr [rbp - 0x18]
    rax = t123;

    // 0x1410d39fd: mov rsi, rax
    rsi = v5588;

    // 0x1410d3a0a: mov ebx, r13d
    rbx = t124;

    // 0x1410d3a0d: and ebx, r10d
    rbx = t125;

    // 0x1410d3a10: mov eax, r13d
    rax = t126;

    // 0x1410d3a13: and eax, 0x3eeecc4
    rax = t127;

    // 0x1410d3a18: add eax, eax
    rax = t128;

    // 0x1410d3a1a: lea r11d, [r13 + 0x7eeecc4]
    r11 = t129;

    // 0x1410d3a21: and r11d, r10d
    r11 = t130;

    // 0x1410d3a24: neg eax
    rax = t131;

    // 0x1410d3a26: add eax, r13d
    rax = t132;

    // 0x1410d3a29: add eax, 0x7eeecc4
    rax = t133;

    // 0x1410d3a2e: and eax, r10d
    rax = t134;

    // 0x1410d3a31: mov rdi, r13
    rdi = v4911;

    // 0x1410d3a34: shr rdi, 0x1b
    rdi = t135;

    // 0x1410d3a38: mov r9d, edi
    r9 = t136;

    // 0x1410d3a3b: and r9d, r10d
    r9 = t137;

    // 0x1410d3a3e: mov rcx, r13
    rcx = v4911;

    // 0x1410d3a41: shr rcx, 0x1a
    rcx = t138;

    // 0x1410d3a45: and ecx, 0x5e978a3
    rcx = t139;

    // 0x1410d3a50: seta dl
    rdx = t140;

    // 0x1410d3a56: adc edi, 0x6f4bc51
    rdi = t141;

    // 0x1410d3a5c: mov r11d, edi
    r11 = t141;

    // 0x1410d3a5f: sub r11d, ecx
    r11 = t142;

    // 0x1410d3a62: sub r11d, edx
    r11 = t143;

    // 0x1410d3a65: mov ebx, r11d
    rbx = t143;

    // 0x1410d3a68: shl r11, 0x1b
    r11 = t144;

    // 0x1410d3a6c: or rax, r11
    rax = t145;

    // 0x1410d3a6f: and ebx, r10d
    rbx = t146;

    // 0x1410d3a72: and edi, r10d
    rdi = t147;

    // 0x1410d3a75: mov r10, r13
    r10 = v4911;

    // 0x1410d3a78: shr r10, 0x36
    r10 = t148;

    // 0x1410d3a7c: mov r11, r13
    r11 = v4911;

    // 0x1410d3a7f: shr r11, 0x35
    r11 = t149;

    // 0x1410d3a83: and r11d, 0x36f
    r11 = t150;

    // 0x1410d3a8a: add ecx, edx
    rcx = t151;

    // 0x1410d3a8c: neg ecx
    rcx = t152;

    // 0x1410d3a97: sete r14b
    r14 = t153;

    // 0x1410d3a9b: and r14d, edx
    r14 = t154;

    // 0x1410d3aa2: seta cl
    rcx = t155;

    // 0x1410d3aa5: or ecx, r14d
    rcx = t156;

    // 0x1410d3aa8: add ecx, r11d
    rcx = t157;

    // 0x1410d3aae: adc r10w, 0
    r10 = t158;

    // 0x1410d3ab3: sub r10d, ecx
    r10 = t159;

    // 0x1410d3ac0: and r9, rax
    r9 = t160;

    // 0x1410d3ac3: add r10d, 0x1b7
    r10 = t161;

    // 0x1410d3aca: shl r10, 0x36
    r10 = t162;

    // 0x1410d3ace: sub r9, r8
    r9 = t163;

    // 0x1410d3ad1: sub r9, r15
    r9 = t164;

    // 0x1410d3ad4: add r9, r10
    r9 = t165;

    // 0x1410d3ae1: mov rdx, r13
    rdx = v4911;

    // 0x1410d3ae4: and rdx, rax
    rdx = t166;

    // 0x1410d3ae7: add rdx, rdx
    rdx = t167;

    // 0x1410d3aea: add rax, r13
    rax = t168;

    // 0x1410d3aed: mov rcx, rax
    rcx = v6005;

    // 0x1410d3af0: sub rax, rdx
    rax = t169;

    // 0x1410d3afd: and rcx, rdx
    rcx = t170;

    // 0x1410d3b00: and rax, rdx
    rax = t171;

    // 0x1410d3b03: sub r9, r12
    r9 = t172;

    // 0x1410d3b06: imul r9, rsi
    r9 = t173;

    // 0x1410d3b0a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5234;

    // 0x1410d3b0e: or rdx, qword ptr [rbp - 0x10]
    rdx = v5107;

    // 0x1410d3b12: mov r11, rdx
    r11 = v6053;

    // 0x1410d3b19: mov rdx, r13
    rdx = v4911;

    // 0x1410d3b1c: shr rdx, 0x24
    rdx = t174;

    // 0x1410d3b20: mov rdi, r13
    rdi = v4911;

    // 0x1410d3b23: shr rdi, 0x23
    rdi = t175;

    // 0x1410d3b27: and edi, 0x1c81ade
    rdi = t176;

    // 0x1410d3b2d: mov r10, rcx
    r10 = v6025;

    // 0x1410d3b30: shr r10, 6
    r10 = t177;

    // 0x1410d3b39: seta bl
    rbx = t178;

    // 0x1410d3b3c: or ebx, edi
    rbx = t179;

    // 0x1410d3b45: adc edx, 0
    rdx = t180;

    // 0x1410d3b48: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3959;

    // 0x1410d3b4f: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4196;

    // 0x1410d3b56: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4650;

    // 0x1410d3b5e: sub edx, ebx
    rdx = t181;

    // 0x1410d3b60: add edx, 0x8e40d6f
    rdx = t182;

    // 0x1410d3b66: shl rdx, 0x24
    rdx = t183;

    // 0x1410d3b6a: sub rax, r8
    rax = t184;

    // 0x1410d3b6d: add rax, rdx
    rax = t185;

    // 0x1410d3b70: sub rax, r15
    rax = t186;

    // 0x1410d3b73: add r15, r8
    r15 = t187;

    // 0x1410d3b76: sub rax, r12
    rax = t188;

    // 0x1410d3b79: add r15, r12
    r15 = t189;

    // 0x1410d3b7c: sub rax, r9
    rax = t190;

    // 0x1410d3b7f: add r15, r9
    r15 = t191;

    // 0x1410d3b86: add r15, rax
    r15 = v6248;

    // 0x1410d3b89: mov r11, qword ptr [rbp - 0x38]
    r11 = v3134;

    // 0x1410d3b8d: mov ecx, r11d
    rcx = t192;

    // 0x1410d3b90: and ecx, r13d
    rcx = t193;

    // 0x1410d3b93: add ecx, ecx
    rcx = t194;

    // 0x1410d3b95: lea r8d, [r11 + r13]
    r8 = t195;

    // 0x1410d3b99: mov r14, r11
    r14 = v6268;

    // 0x1410d3b9c: mov eax, r8d
    rax = t195;

    // 0x1410d3b9f: sub r8d, ecx
    r8 = t196;

    // 0x1410d3ba2: mov r9, r11
    r9 = v6268;

    // 0x1410d3ba5: shr r9, 0x17
    r9 = t197;

    // 0x1410d3ba9: mov rcx, r13
    rcx = v4911;

    // 0x1410d3bac: shr rcx, 0x17
    rcx = t198;

    // 0x1410d3bb0: and r9d, ecx
    r9 = t199;

    // 0x1410d3bb3: mov edx, r14d
    rdx = t200;

    // 0x1410d3bbb: and edx, ecx
    rdx = t201;

    // 0x1410d3bbd: and eax, ecx
    rax = t202;

    // 0x1410d3bbf: and r8d, ecx
    r8 = t203;

    // 0x1410d3bc7: mov r12, r13
    r12 = v4911;

    // 0x1410d3bca: shr r12, 0x18
    r12 = t204;

    // 0x1410d3bce: mov rdi, r11
    rdi = v6268;

    // 0x1410d3bd1: shr rdi, 0x18
    rdi = t205;

    // 0x1410d3bd5: mov r10d, edi
    r10 = t206;

    // 0x1410d3bd8: and r10d, ebx
    r10 = t207;

    // 0x1410d3bdb: add edi, r12d
    rdi = t208;

    // 0x1410d3be2: seta sil
    rsi = t209;

    // 0x1410d3bec: seta r11b
    r11 = t210;

    // 0x1410d3bf0: add edi, esi
    rdi = t211;

    // 0x1410d3bf2: mov edx, edi
    rdx = t211;

    // 0x1410d3bf4: and edx, ebx
    rdx = t212;

    // 0x1410d3bf6: sub edi, r9d
    rdi = t213;

    // 0x1410d3bf9: sub edi, r11d
    rdi = t214;

    // 0x1410d3bfc: and ebx, edi
    rbx = t215;

    // 0x1410d3bfe: shl rdi, 0x18
    rdi = t216;

    // 0x1410d3c02: or r8, rdi
    r8 = t217;

    // 0x1410d3c05: mov rdi, r13
    rdi = v4911;

    // 0x1410d3c08: shr r13, 0x2f
    r13 = t218;

    // 0x1410d3c0c: mov rcx, r14
    rcx = v6293;

    // 0x1410d3c0f: shr rcx, 0x2f
    rcx = t219;

    // 0x1410d3c13: and ecx, r13d
    rcx = t220;

    // 0x1410d3c16: mov r13, r14
    r13 = v6293;

    // 0x1410d3c19: shr r14, 0x30
    r14 = t221;

    // 0x1410d3c1d: shr rdi, 0x30
    rdi = t222;

    // 0x1410d3c26: seta al
    rax = t223;

    // 0x1410d3c29: add r12d, esi
    r12 = t224;

    // 0x1410d3c36: sete r10b
    r10 = t225;

    // 0x1410d3c3a: and r10d, esi
    r10 = t226;

    // 0x1410d3c3d: or r10d, eax
    r10 = t227;

    // 0x1410d3c44: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2805;

    // 0x1410d3c4b: mov rbx, qword ptr [rbp - 0x70]
    rbx = v5384;

    // 0x1410d3c58: seta al
    rax = t228;

    // 0x1410d3c5b: add r9d, r11d
    r9 = t229;

    // 0x1410d3c5e: neg r9d
    r9 = t230;

    // 0x1410d3c6a: sete dl
    rdx = t231;

    // 0x1410d3c6d: and edx, r11d
    rdx = t232;

    // 0x1410d3c70: or edx, eax
    rdx = t233;

    // 0x1410d3c72: add edx, ecx
    rdx = t234;

    // 0x1410d3c74: add edi, r14d
    rdi = t235;

    // 0x1410d3c77: add edi, r10d
    rdi = t236;

    // 0x1410d3c7a: sub edi, edx
    rdi = t237;

    // 0x1410d3c86: and r8, rax
    r8 = t238;

    // 0x1410d3c89: shl rdi, 0x30
    rdi = t239;

    // 0x1410d3c8d: or r8, rdi
    r8 = t240;

    // 0x1410d3c90: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6053;

    // 0x1410d3c94: or rcx, qword ptr [rbp - 0x20]
    rcx = v5588;

    // 0x1410d3c98: mov rax, rcx
    rax = v6748;

    // 0x1410d3c9b: mov r11, rcx
    r11 = v6748;

    // 0x1410d3c9e: mov r10, qword ptr [rbp - 0x50]
    r10 = v4328;

    // 0x1410d3ca2: or rax, r10
    rax = t241;

    // 0x1410d3ca5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3480;

    // 0x1410d3ca9: or rax, rdi
    rax = t242;

    // 0x1410d3cac: mov r9, qword ptr [rbp - 0x48]
    r9 = v4346;

    // 0x1410d3cb0: or rax, r9
    rax = t243;

    // 0x1410d3cb3: mov rcx, r13
    rcx = v6520;

    // 0x1410d3cb6: sub rcx, r8
    rcx = t244;

    // 0x1410d3cb9: imul rcx, rax
    rcx = t245;

    // 0x1410d3cbd: add rcx, r8
    rcx = t246;

    // 0x1410d3cc8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3147;

    // 0x1410d3ccf: sub rdx, r8
    rdx = t247;

    // 0x1410d3cd2: mov rax, rdx
    rax = v6821;

    // 0x1410d3cd5: imul rax, rdi
    rax = v6829;

    // 0x1410d3cd9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3589;

    // 0x1410d3cdd: sub rsi, r8
    rsi = t248;

    // 0x1410d3ce0: lea rcx, [rax + r8]
    rcx = t249;

    // 0x1410d3ce4: sub rsi, rax
    rsi = t250;

    // 0x1410d3ce7: sub rdx, rax
    rdx = t251;

    // 0x1410d3cea: imul rsi, r10
    rsi = v6847;

    // 0x1410d3cee: add rcx, rsi
    rcx = t252;

    // 0x1410d3cf1: sub rdx, rsi
    rdx = t253;

    // 0x1410d3cf4: or r11, r9
    r11 = t254;

    // 0x1410d3cf7: imul rdx, r11
    rdx = t255;

    // 0x1410d3cfb: add rdx, rcx
    rdx = t256;

    // 0x1410d3d06: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4268;

    // 0x1410d3d0d: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4375;

    // 0x1410d3d28: mov rdx, rcx
    rdx = v6935;

    // 0x1410d3d38: imul rax, r9
    rax = v6927;

    // 0x1410d3d51: imul rax, rdi
    rax = v6978;

    // 0x1410d3d5f: imul rdx, rdi
    rdx = v6984;

    // 0x1410d3d70: imul rcx, r10
    rcx = v6992;

    // 0x1410d3d84: imul rsi, r9
    rsi = v7014;

    // 0x1410d3d98: imul rdi, qword ptr [rbp - 0x18]
    rdi = v7036;

    // 0x1410d3dad: imul r8, qword ptr [rbp - 8]
    r8 = t257;

    // 0x1410d3db2: sub rdx, r8
    rdx = t258;

    // 0x1410d3dbf: add r9, rdx
    r9 = t259;

    // 0x1410d3dc7: sub rdx, r9
    rdx = v7070;

    // 0x1410d3dd4: add r10, rdx
    r10 = t260;

    // 0x1410d3de9: add rax, r8
    rax = t261;

    // 0x1410d3dec: add rax, r9
    rax = v7146;

    // 0x1410d3def: add rax, r10
    rax = v7154;

    // 0x1410d3dfc: add rcx, rax
    rcx = t262;

    // 0x1410d3dff: add rcx, rbx
    rcx = t263;

    // 0x1410d3e09: pop rbp
    rbp = v2057;

    // 0x140440783: mov rsp, r12
    rsp = v6609;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6260;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    rax = v2406;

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
    rdi = v6800;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6894;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1400a6795: mov rbx, rcx
    rbx = v7214;

    // 0x1400a6798: movabs r12, 0xfc908373fbfab0f5
    r12 = 0xfc908373fbfab0f5;

    // 0x1400a67ac: movabs r13, 0x74f5ecd7e3039018
    r13 = 0x74f5ecd7e3039018;

    // 0x1400a67b6: movabs rsi, 0xffffffffffff
    rsi = 0xffffffffffff;

    // 0x1400a67ca: mov rdx, rcx
    rdx = v7214;

    // 0x1400a67cd: imul rdx, rax
    rdx = t264;

    // 0x1400a67d1: mov r14, rdx
    r14 = v7398;

    // 0x1400a67d4: shr r14, 0x20
    r14 = t265;

    // 0x1400a67d8: mov rcx, rdx
    rcx = v7398;

    // 0x1400a67db: shr rcx, 0x3c
    rcx = t266;

    // 0x1400a67df: shr r14, cl
    r14 = t267;

    // 0x1400a67e2: xor r14, rdx
    r14 = t268;

    // 0x1400a67e5: imul r14, rax
    r14 = t269;

    // 0x1400a67e9: xor r14, rbx
    r14 = t270;

    // 0x1400a67f6: imul rax, r14
    rax = t271;

    // 0x1400a6801: neg rax
    rax = t272;

    // 0x1400a6812: imul rax, r14
    rax = t273;

    // 0x1400a681d: neg rax
    rax = t274;

    // 0x1400a6820: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1400a682e: imul rax, r14
    rax = t275;

    // 0x1400a683c: xor rdi, rbx
    rdi = t276;

    // 0x1400a683f: xor rdi, rax
    rdi = t277;

    // 0x1400a6842: mov r9, rcx
    r9 = v7461;

    // 0x1400a6845: and r9, rsi
    r9 = 0x0;

    // 0x1400a6848: shr rcx, 0x30
    rcx = 0x0;

    // 0x1400a684c: imul r15, r14
    r15 = t278;

    // 0x1400a6857: sub rax, r15
    rax = t279;

    // 0x1400a685a: mov r8, rdi
    r8 = v7496;

    // 0x1400a685d: call rax
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t280;
    *(uint8_t*)0x7fff001fee4e = t281;
    *(uint8_t*)0x7fff001fee4d = t282;
    *(uint8_t*)0x7fff001fee4c = t283;
    *(uint8_t*)0x7fff001fee4b = t284;
    *(uint8_t*)0x7fff001fee4a = t285;
    *(uint8_t*)0x7fff001fee49 = t286;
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
    *(uint8_t*)0x7fff001fee77 = t287;
    *(uint8_t*)0x7fff001fee76 = t288;
    *(uint8_t*)0x7fff001fee75 = t289;
    *(uint8_t*)0x7fff001fee74 = t290;
    *(uint8_t*)0x7fff001fee73 = t291;
    *(uint8_t*)0x7fff001fee72 = t292;
    *(uint8_t*)0x7fff001fee71 = t293;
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
    *(uint8_t*)0x7fff001fee97 = t294;
    *(uint8_t*)0x7fff001fee96 = t295;
    *(uint8_t*)0x7fff001fee95 = t296;
    *(uint8_t*)0x7fff001fee94 = t297;
    *(uint8_t*)0x7fff001fee93 = t298;
    *(uint8_t*)0x7fff001fee92 = t299;
    *(uint8_t*)0x7fff001fee91 = t300;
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
    *(uint8_t*)0x7fff001feecf = t301;
    *(uint8_t*)0x7fff001feece = t302;
    *(uint8_t*)0x7fff001feecd = t303;
    *(uint8_t*)0x7fff001feecc = t304;
    *(uint8_t*)0x7fff001feecb = t305;
    *(uint8_t*)0x7fff001feeca = t306;
    *(uint8_t*)0x7fff001feec9 = t307;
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
    *(uint8_t*)0x7fff001fee27 = t308;
    *(uint8_t*)0x7fff001fee26 = t309;
    *(uint8_t*)0x7fff001fee25 = t310;
    *(uint8_t*)0x7fff001fee24 = t311;
    *(uint8_t*)0x7fff001fee23 = t312;
    *(uint8_t*)0x7fff001fee22 = t313;
    *(uint8_t*)0x7fff001fee21 = t314;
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
    *(uint8_t*)0x7fff001fef2f = t315;
    *(uint8_t*)0x7fff001fef2e = t316;
    *(uint8_t*)0x7fff001fef2d = t317;
    *(uint8_t*)0x7fff001fef2c = t318;
    *(uint8_t*)0x7fff001fef2b = t319;
    *(uint8_t*)0x7fff001fef2a = t320;
    *(uint8_t*)0x7fff001fef29 = t321;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t322;
    *(uint8_t*)0x7fff001fef3e = t323;
    *(uint8_t*)0x7fff001fef3d = t324;
    *(uint8_t*)0x7fff001fef3c = t325;
    *(uint8_t*)0x7fff001fef3b = t326;
    *(uint8_t*)0x7fff001fef3a = t327;
    *(uint8_t*)0x7fff001fef39 = t328;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t329;
    *(uint8_t*)0x7fff001fef46 = t330;
    *(uint8_t*)0x7fff001fef45 = t331;
    *(uint8_t*)0x7fff001fef44 = t332;
    *(uint8_t*)0x7fff001fef43 = t333;
    *(uint8_t*)0x7fff001fef42 = t334;
    *(uint8_t*)0x7fff001fef41 = t335;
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
    *(uint8_t*)0x7fff001fef67 = t336;
    *(uint8_t*)0x7fff001fef66 = t337;
    *(uint8_t*)0x7fff001fef65 = t338;
    *(uint8_t*)0x7fff001fef64 = t339;
    *(uint8_t*)0x7fff001fef63 = t340;
    *(uint8_t*)0x7fff001fef62 = t341;
    *(uint8_t*)0x7fff001fef61 = t342;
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
    *(uint8_t*)0x7fff001fef97 = t343;
    *(uint8_t*)0x7fff001fef96 = t344;
    *(uint8_t*)0x7fff001fef95 = t345;
    *(uint8_t*)0x7fff001fef94 = t346;
    *(uint8_t*)0x7fff001fef93 = t347;
    *(uint8_t*)0x7fff001fef92 = t348;
    *(uint8_t*)0x7fff001fef91 = t349;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t350;
    *(uint8_t*)0x7fff001fef9e = t351;
    *(uint8_t*)0x7fff001fef9d = t352;
    *(uint8_t*)0x7fff001fef9c = t353;
    *(uint8_t*)0x7fff001fef9b = t354;
    *(uint8_t*)0x7fff001fef9a = t355;
    *(uint8_t*)0x7fff001fef99 = t356;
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
    *(uint8_t*)0x7fff001fefb7 = t357;
    *(uint8_t*)0x7fff001fefb6 = t358;
    *(uint8_t*)0x7fff001fefb5 = t359;
    *(uint8_t*)0x7fff001fefb4 = t360;
    *(uint8_t*)0x7fff001fefb3 = t361;
    *(uint8_t*)0x7fff001fefb2 = t362;
    *(uint8_t*)0x7fff001fefb1 = t363;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14049769a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421f6ab5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421f6ac6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410d30e2: push rbp
    *(uint8_t*)0x7fff001fee37 = t336;
    *(uint8_t*)0x7fff001fee36 = t337;
    *(uint8_t*)0x7fff001fee35 = t338;
    *(uint8_t*)0x7fff001fee34 = t339;
    *(uint8_t*)0x7fff001fee33 = t340;
    *(uint8_t*)0x7fff001fee32 = t341;
    *(uint8_t*)0x7fff001fee31 = t342;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410d30f1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x3a;
    *(uint8_t*)0x7fff001fedde = 0xe9;
    *(uint8_t*)0x7fff001feddd = 0x15;
    *(uint8_t*)0x7fff001feddc = 0x7a;
    *(uint8_t*)0x7fff001feddb = 0xea;
    *(uint8_t*)0x7fff001fedda = 0x65;
    *(uint8_t*)0x7fff001fedd9 = 0x83;
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1410d3119: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4c628b7d38f56146;

    // 0x1410d3122: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x1410d315b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x26efa943af94aa8e;

    // 0x1410d315e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2807;

    // 0x1410d3169: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2911;

    // 0x1410d3174: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2926;

    // 0x1410d31bf: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x8;

    // 0x1410d31d7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d31d9: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1410d31e4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t364;
    *(uint8_t*)0x7fff001fee16 = t365;
    *(uint8_t*)0x7fff001fee15 = t366;
    *(uint8_t*)0x7fff001fee14 = t367;
    *(uint8_t*)0x7fff001fee13 = t368;
    *(uint8_t*)0x7fff001fee12 = t369;
    *(uint8_t*)0x7fff001fee11 = t370;
    *(uint64_t*)0x7fff001fee10 = v3108;

    // 0x1410d31ef: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t371;
    *(uint8_t*)0x7fff001fedb6 = t372;
    *(uint8_t*)0x7fff001fedb5 = t373;
    *(uint8_t*)0x7fff001fedb4 = t374;
    *(uint8_t*)0x7fff001fedb3 = t375;
    *(uint8_t*)0x7fff001fedb2 = t376;
    *(uint8_t*)0x7fff001fedb1 = t377;
    *(uint64_t*)0x7fff001fedb0 = v3121;

    // 0x1410d31fa: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t378;
    *(uint8_t*)0x7fff001fedfe = t379;
    *(uint8_t*)0x7fff001fedfd = t380;
    *(uint8_t*)0x7fff001fedfc = t381;
    *(uint8_t*)0x7fff001fedfb = t382;
    *(uint8_t*)0x7fff001fedfa = t383;
    *(uint8_t*)0x7fff001fedf9 = t384;
    *(uint64_t*)0x7fff001fedf8 = v3134;

    // 0x1410d3205: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t385;
    *(uint8_t*)0x7fff001fed86 = t386;
    *(uint8_t*)0x7fff001fed85 = t387;
    *(uint8_t*)0x7fff001fed84 = t388;
    *(uint8_t*)0x7fff001fed83 = t389;
    *(uint8_t*)0x7fff001fed82 = t390;
    *(uint8_t*)0x7fff001fed81 = t391;
    *(uint64_t*)0x7fff001fed80 = v3147;

    // 0x1410d3324: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d3331: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3480;

    // 0x1410d33da: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3589;

    // 0x1410d3456: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d34c4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3959;

    // 0x1410d34d8: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf57fab75cbbaa2bc;

    // 0x1410d3598: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0xa;
    *(uint8_t*)0x7fff001feda9 = 0x67;
    *(uint64_t*)0x7fff001feda8 = v4196;

    // 0x1410d35d2: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0xac;
    *(uint8_t*)0x7fff001fed96 = 0x44;
    *(uint8_t*)0x7fff001fed95 = 0x7b;
    *(uint8_t*)0x7fff001fed94 = 0xab;
    *(uint8_t*)0x7fff001fed93 = 0x5b;
    *(uint8_t*)0x7fff001fed92 = 0xb3;
    *(uint8_t*)0x7fff001fed91 = 0x5d;
    *(uint64_t*)0x7fff001fed90 = v4268;

    // 0x1410d3604: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4328;

    // 0x1410d360b: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4346;

    // 0x1410d3619: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x1f;
    *(uint8_t*)0x7fff001fed9e = 0xef;
    *(uint8_t*)0x7fff001fed9d = 0x7b;
    *(uint8_t*)0x7fff001fed9c = 0xc5;
    *(uint8_t*)0x7fff001fed9b = 0x98;
    *(uint8_t*)0x7fff001fed9a = 0x12;
    *(uint8_t*)0x7fff001fed99 = 0x4a;
    *(uint64_t*)0x7fff001fed98 = v4375;

    // 0x1410d370e: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4650;

    // 0x1410d372d: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4686;

    // 0x1410d377d: cmp r11, rcx
    *(bytes<0>*)<sym> = t392;

    // 0x1410d37ac: movzx ecx, dl
    *(bytes<0>*)<sym> = t393;
    *(bytes<0>*)<sym> = t394;

    // 0x1410d37af: and ebx, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x1410d37b4: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t396;
    *(uint8_t*)0x7fff001fee2e = t397;
    *(uint8_t*)0x7fff001fee2d = t398;
    *(uint8_t*)0x7fff001fee2c = t399;
    *(uint8_t*)0x7fff001fee2b = t400;
    *(uint8_t*)0x7fff001fee2a = t401;
    *(uint8_t*)0x7fff001fee29 = t402;
    *(uint64_t*)0x7fff001fee28 = v4845;

    // 0x1410d3888: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5107;

    // 0x1410d38e6: cmp r14, rcx
    *(bytes<0>*)<sym> = t403;

    // 0x1410d38fc: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5234;

    // 0x1410d3963: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t404;
    *(uint8_t*)0x7fff001fedc6 = t405;
    *(uint8_t*)0x7fff001fedc5 = t406;
    *(uint8_t*)0x7fff001fedc4 = t407;
    *(uint8_t*)0x7fff001fedc3 = t408;
    *(uint8_t*)0x7fff001fedc2 = t409;
    *(uint8_t*)0x7fff001fedc1 = t410;
    *(uint64_t*)0x7fff001fedc0 = v5384;

    // 0x1410d39b9: and r8d, 0x13c7f
    *(bytes<0>*)<sym> = t411;

    // 0x1410d39c0: cmp rdx, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x1410d39c3: adc r9d, 0
    *(bytes<0>*)<sym> = t413;

    // 0x1410d39ca: cmp rdx, r15
    *(bytes<0>*)<sym> = t414;

    // 0x1410d39cd: sbb r9d, r8d
    *(bytes<0>*)<sym> = t415;

    // 0x1410d39d0: add r9d, 0x209e3f
    *(bytes<0>*)<sym> = t416;

    // 0x1410d3a00: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t417;
    *(uint8_t*)0x7fff001fee16 = t418;
    *(uint8_t*)0x7fff001fee15 = t419;
    *(uint8_t*)0x7fff001fee14 = t420;
    *(uint8_t*)0x7fff001fee13 = t421;
    *(uint8_t*)0x7fff001fee12 = t422;
    *(uint8_t*)0x7fff001fee11 = t423;
    *(uint64_t*)0x7fff001fee10 = v5588;

    // 0x1410d3a0a: mov ebx, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x1410d3a0d: and ebx, r10d
    *(bytes<0>*)<sym> = t425;

    // 0x1410d3a10: mov eax, r13d
    *(bytes<0>*)<sym> = t424;

    // 0x1410d3a13: and eax, 0x3eeecc4
    *(bytes<0>*)<sym> = t426;

    // 0x1410d3a18: add eax, eax
    *(bytes<0>*)<sym> = t427;

    // 0x1410d3a1a: lea r11d, [r13 + 0x7eeecc4]
    *(bytes<0>*)<sym> = t428;

    // 0x1410d3a21: and r11d, r10d
    *(bytes<0>*)<sym> = t429;

    // 0x1410d3a24: neg eax
    *(bytes<0>*)<sym> = t430;

    // 0x1410d3a26: add eax, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x1410d3a29: add eax, 0x7eeecc4
    *(bytes<0>*)<sym> = t432;

    // 0x1410d3a2e: and eax, r10d
    *(bytes<0>*)<sym> = t433;

    // 0x1410d3a38: mov r9d, edi
    *(bytes<0>*)<sym> = t434;

    // 0x1410d3a3b: and r9d, r10d
    *(bytes<0>*)<sym> = t435;

    // 0x1410d3a45: and ecx, 0x5e978a3
    *(bytes<0>*)<sym> = t436;

    // 0x1410d3a4d: cmp eax, r11d
    *(bytes<0>*)<sym> = t437;

    // 0x1410d3a53: cmp r11d, ebx
    *(bytes<0>*)<sym> = t438;

    // 0x1410d3a56: adc edi, 0x6f4bc51
    *(bytes<0>*)<sym> = t439;

    // 0x1410d3a5f: sub r11d, ecx
    *(bytes<0>*)<sym> = t440;

    // 0x1410d3a62: sub r11d, edx
    *(bytes<0>*)<sym> = t441;

    // 0x1410d3a6f: and ebx, r10d
    *(bytes<0>*)<sym> = t442;

    // 0x1410d3a72: and edi, r10d
    *(bytes<0>*)<sym> = t443;

    // 0x1410d3a83: and r11d, 0x36f
    *(bytes<0>*)<sym> = t444;

    // 0x1410d3a8a: add ecx, edx
    *(bytes<0>*)<sym> = t445;

    // 0x1410d3a8c: neg ecx
    *(bytes<0>*)<sym> = t446;

    // 0x1410d3a91: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = t447;

    // 0x1410d3a9b: and r14d, edx
    *(bytes<0>*)<sym> = t448;

    // 0x1410d3aa0: cmp ebx, edi
    *(bytes<0>*)<sym> = t449;

    // 0x1410d3aa5: or ecx, r14d
    *(bytes<0>*)<sym> = t450;

    // 0x1410d3aa8: add ecx, r11d
    *(bytes<0>*)<sym> = t451;

    // 0x1410d3aab: cmp edi, r9d
    *(bytes<0>*)<sym> = t452;

    // 0x1410d3ab3: sub r10d, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x1410d3ac3: add r10d, 0x1b7
    *(bytes<0>*)<sym> = t454;

    // 0x1410d3b15: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6053;

    // 0x1410d3b27: and edi, 0x1c81ade
    *(bytes<0>*)<sym> = t455;

    // 0x1410d3b36: cmp rax, rcx
    *(bytes<0>*)<sym> = t456;

    // 0x1410d3b3c: or ebx, edi
    *(bytes<0>*)<sym> = t457;

    // 0x1410d3b3e: cmp r10d, 0xa1d2195
    *(bytes<0>*)<sym> = t458;

    // 0x1410d3b45: adc edx, 0
    *(bytes<0>*)<sym> = t459;

    // 0x1410d3b5a: mov qword ptr [rdi + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xa;
    *(uint8_t*)0x7fff001ff009 = 0x67;
    *(uint64_t*)0x7fff001ff008 = v6152;

    // 0x1410d3b5e: sub edx, ebx
    *(bytes<0>*)<sym> = t460;

    // 0x1410d3b60: add edx, 0x8e40d6f
    *(bytes<0>*)<sym> = t461;

    // 0x1410d3b8d: mov ecx, r11d
    *(bytes<0>*)<sym> = t462;

    // 0x1410d3b90: and ecx, r13d
    *(bytes<0>*)<sym> = t463;

    // 0x1410d3b93: add ecx, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x1410d3b95: lea r8d, [r11 + r13]
    *(bytes<0>*)<sym> = t465;

    // 0x1410d3b9f: sub r8d, ecx
    *(bytes<0>*)<sym> = t466;

    // 0x1410d3bb0: and r9d, ecx
    *(bytes<0>*)<sym> = t467;

    // 0x1410d3bb3: mov edx, r14d
    *(bytes<0>*)<sym> = t468;

    // 0x1410d3bbb: and edx, ecx
    *(bytes<0>*)<sym> = t469;

    // 0x1410d3bbd: and eax, ecx
    *(bytes<0>*)<sym> = t470;

    // 0x1410d3bbf: and r8d, ecx
    *(bytes<0>*)<sym> = t471;

    // 0x1410d3bd5: mov r10d, edi
    *(bytes<0>*)<sym> = t472;

    // 0x1410d3bd8: and r10d, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x1410d3bdb: add edi, r12d
    *(bytes<0>*)<sym> = t474;

    // 0x1410d3be0: cmp edx, eax
    *(bytes<0>*)<sym> = t475;

    // 0x1410d3be9: cmp r8d, eax
    *(bytes<0>*)<sym> = t476;

    // 0x1410d3bf0: add edi, esi
    *(bytes<0>*)<sym> = t477;

    // 0x1410d3bf4: and edx, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x1410d3bf6: sub edi, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x1410d3bf9: sub edi, r11d
    *(bytes<0>*)<sym> = t480;

    // 0x1410d3bfc: and ebx, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1410d3c13: and ecx, r13d
    *(bytes<0>*)<sym> = t482;

    // 0x1410d3c23: cmp r10d, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1410d3c29: add r12d, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1410d3c2f: test r12d, 0xffffff
    *(bytes<0>*)<sym> = t485;

    // 0x1410d3c3a: and r10d, esi
    *(bytes<0>*)<sym> = t486;

    // 0x1410d3c3d: or r10d, eax
    *(bytes<0>*)<sym> = t487;

    // 0x1410d3c42: cmp ebx, edx
    *(bytes<0>*)<sym> = t488;

    // 0x1410d3c4f: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t489;
    *(uint8_t*)0x7fff001fee46 = t490;
    *(uint8_t*)0x7fff001fee45 = t491;
    *(uint8_t*)0x7fff001fee44 = t492;
    *(uint8_t*)0x7fff001fee43 = t493;
    *(uint8_t*)0x7fff001fee42 = t494;
    *(uint8_t*)0x7fff001fee41 = t495;
    *(uint64_t*)0x7fff001fee40 = v6611;

    // 0x1410d3c53: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t496;
    *(uint8_t*)0x7fff001fee4e = t497;
    *(uint8_t*)0x7fff001fee4d = t498;
    *(uint8_t*)0x7fff001fee4c = t499;
    *(uint8_t*)0x7fff001fee4b = t500;
    *(uint8_t*)0x7fff001fee4a = t501;
    *(uint8_t*)0x7fff001fee49 = t502;
    *(uint64_t*)0x7fff001fee48 = v6260;

    // 0x1410d3c5b: add r9d, r11d
    *(bytes<0>*)<sym> = t503;

    // 0x1410d3c5e: neg r9d
    *(bytes<0>*)<sym> = t504;

    // 0x1410d3c63: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t505;

    // 0x1410d3c6d: and edx, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x1410d3c70: or edx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x1410d3c72: add edx, ecx
    *(bytes<0>*)<sym> = t508;

    // 0x1410d3c74: add edi, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x1410d3c77: add edi, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x1410d3c7a: sub edi, edx
    *(bytes<0>*)<sym> = t511;

    // 0x1410d3cc0: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
    *(uint64_t*)0x7fff001fef98 = v6800;

    // 0x1410d3cfe: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
    *(uint64_t*)0x7fff001fefb0 = v6894;

    // 0x1410d3d3f: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6959;

    // 0x140440786: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x7;
    *(uint64_t*)0x7fff001fee38 = 0x14044078b;

    // 0x140440793: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x7;
    *(uint64_t*)0x7fff001feff8 = 0x140440797;

    // 0x1400a6786: push r15
    *(uint8_t*)0x7fff001feff7 = t526;
    *(uint8_t*)0x7fff001feff6 = t527;
    *(uint8_t*)0x7fff001feff5 = t528;
    *(uint8_t*)0x7fff001feff4 = t529;
    *(uint8_t*)0x7fff001feff3 = t530;
    *(uint8_t*)0x7fff001feff2 = t531;
    *(uint8_t*)0x7fff001feff1 = t532;
    *(uint64_t*)0x7fff001feff0 = v7250;

    // 0x1400a6788: push r14
    *(uint8_t*)0x7fff001fefef = t533;
    *(uint8_t*)0x7fff001fefee = t534;
    *(uint8_t*)0x7fff001fefed = t535;
    *(uint8_t*)0x7fff001fefec = t536;
    *(uint8_t*)0x7fff001fefeb = t537;
    *(uint8_t*)0x7fff001fefea = t538;
    *(uint8_t*)0x7fff001fefe9 = t539;
    *(uint64_t*)0x7fff001fefe8 = v7226;

    // 0x1400a678a: push r13
    *(uint8_t*)0x7fff001fefe7 = t540;
    *(uint8_t*)0x7fff001fefe6 = t541;
    *(uint8_t*)0x7fff001fefe5 = t542;
    *(uint8_t*)0x7fff001fefe4 = t543;
    *(uint8_t*)0x7fff001fefe3 = t544;
    *(uint8_t*)0x7fff001fefe2 = t545;
    *(uint8_t*)0x7fff001fefe1 = t546;
    *(uint64_t*)0x7fff001fefe0 = v7248;

    // 0x1400a678c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7224;

    // 0x1400a678e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t547;
    *(uint8_t*)0x7fff001fefd6 = t548;
    *(uint8_t*)0x7fff001fefd5 = t549;
    *(uint8_t*)0x7fff001fefd4 = t550;
    *(uint8_t*)0x7fff001fefd3 = t551;
    *(uint8_t*)0x7fff001fefd2 = t552;
    *(uint8_t*)0x7fff001fefd1 = t553;
    *(uint64_t*)0x7fff001fefd0 = v7234;

    // 0x1400a678f: push rdi
    *(uint8_t*)0x7fff001fefcf = t554;
    *(uint8_t*)0x7fff001fefce = t555;
    *(uint8_t*)0x7fff001fefcd = t556;
    *(uint8_t*)0x7fff001fefcc = t557;
    *(uint8_t*)0x7fff001fefcb = t558;
    *(uint8_t*)0x7fff001fefca = t559;
    *(uint8_t*)0x7fff001fefc9 = t560;
    *(uint64_t*)0x7fff001fefc8 = v7266;

    // 0x1400a6790: push rbx
    *(uint8_t*)0x7fff001fefc7 = t561;
    *(uint8_t*)0x7fff001fefc6 = t562;
    *(uint8_t*)0x7fff001fefc5 = t563;
    *(uint8_t*)0x7fff001fefc4 = t564;
    *(uint8_t*)0x7fff001fefc3 = t565;
    *(uint8_t*)0x7fff001fefc2 = t566;
    *(uint8_t*)0x7fff001fefc1 = t567;
    *(uint64_t*)0x7fff001fefc0 = v7264;

    // 0x1400a685d: call rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0xa;
    *(uint8_t*)0x7fff001fef99 = 0x68;
    *(uint64_t*)0x7fff001fef98 = 0x1400a685f;

    // 0x9ecddc0c6c7be67f: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t568;
    *(uint8_t*)0x9ecddc0c6c7be67f = t568;

    // 0x9ecddc0c6c7be681: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t569;
    *(uint8_t*)0x9ecddc0c6c7be67f = t569;

    // 0x9ecddc0c6c7be683: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t570;
    *(uint8_t*)0x9ecddc0c6c7be67f = t570;

    // 0x9ecddc0c6c7be685: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t571;
    *(uint8_t*)0x9ecddc0c6c7be67f = t571;

    // 0x9ecddc0c6c7be687: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t572;
    *(uint8_t*)0x9ecddc0c6c7be67f = t572;

    // 0x9ecddc0c6c7be689: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t573;
    *(uint8_t*)0x9ecddc0c6c7be67f = t573;

    // 0x9ecddc0c6c7be68b: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t574;
    *(uint8_t*)0x9ecddc0c6c7be67f = t574;

    // 0x9ecddc0c6c7be68d: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t575;
    *(uint8_t*)0x9ecddc0c6c7be67f = t575;

    // 0x9ecddc0c6c7be68f: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t576;
    *(uint8_t*)0x9ecddc0c6c7be67f = t576;

    // 0x9ecddc0c6c7be691: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t577;
    *(uint8_t*)0x9ecddc0c6c7be67f = t577;

    // 0x9ecddc0c6c7be693: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t578;
    *(uint8_t*)0x9ecddc0c6c7be67f = t578;

    // 0x9ecddc0c6c7be695: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t579;
    *(uint8_t*)0x9ecddc0c6c7be67f = t579;

    // 0x9ecddc0c6c7be697: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t580;
    *(uint8_t*)0x9ecddc0c6c7be67f = t580;

    // 0x9ecddc0c6c7be699: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t581;
    *(uint8_t*)0x9ecddc0c6c7be67f = t581;

    // 0x9ecddc0c6c7be69b: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t582;
    *(uint8_t*)0x9ecddc0c6c7be67f = t582;

    // 0x9ecddc0c6c7be69d: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t583;
    *(uint8_t*)0x9ecddc0c6c7be67f = t583;

    // 0x9ecddc0c6c7be69f: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t584;
    *(uint8_t*)0x9ecddc0c6c7be67f = t584;

    // 0x9ecddc0c6c7be6a1: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t585;
    *(uint8_t*)0x9ecddc0c6c7be67f = t585;

    // 0x9ecddc0c6c7be6a3: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t586;
    *(uint8_t*)0x9ecddc0c6c7be67f = t586;

    // 0x9ecddc0c6c7be6a5: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t587;
    *(uint8_t*)0x9ecddc0c6c7be67f = t587;

    // 0x9ecddc0c6c7be6a7: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t588;
    *(uint8_t*)0x9ecddc0c6c7be67f = t588;

    // 0x9ecddc0c6c7be6a9: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t589;
    *(uint8_t*)0x9ecddc0c6c7be67f = t589;

    // 0x9ecddc0c6c7be6ab: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t590;
    *(uint8_t*)0x9ecddc0c6c7be67f = t590;

    // 0x9ecddc0c6c7be6ad: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t591;
    *(uint8_t*)0x9ecddc0c6c7be67f = t591;

    // 0x9ecddc0c6c7be6af: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t592;
    *(uint8_t*)0x9ecddc0c6c7be67f = t592;

    // 0x9ecddc0c6c7be6b1: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t593;
    *(uint8_t*)0x9ecddc0c6c7be67f = t593;

    // 0x9ecddc0c6c7be6b3: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t594;
    *(uint8_t*)0x9ecddc0c6c7be67f = t594;

    // 0x9ecddc0c6c7be6b5: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t595;
    *(uint8_t*)0x9ecddc0c6c7be67f = t595;

    // 0x9ecddc0c6c7be6b7: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t596;
    *(uint8_t*)0x9ecddc0c6c7be67f = t596;

    // 0x9ecddc0c6c7be6b9: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t597;
    *(uint8_t*)0x9ecddc0c6c7be67f = t597;

    // 0x9ecddc0c6c7be6bb: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t598;
    *(uint8_t*)0x9ecddc0c6c7be67f = t598;

    // 0x9ecddc0c6c7be6bd: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t599;
    *(uint8_t*)0x9ecddc0c6c7be67f = t599;

    // 0x9ecddc0c6c7be6bf: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t600;
    *(uint8_t*)0x9ecddc0c6c7be67f = t600;

    // 0x9ecddc0c6c7be6c1: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t601;
    *(uint8_t*)0x9ecddc0c6c7be67f = t601;

    // 0x9ecddc0c6c7be6c3: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t602;
    *(uint8_t*)0x9ecddc0c6c7be67f = t602;

    // 0x9ecddc0c6c7be6c5: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t603;
    *(uint8_t*)0x9ecddc0c6c7be67f = t603;

    // 0x9ecddc0c6c7be6c7: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t604;
    *(uint8_t*)0x9ecddc0c6c7be67f = t604;

    // 0x9ecddc0c6c7be6c9: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t605;
    *(uint8_t*)0x9ecddc0c6c7be67f = t605;

    // 0x9ecddc0c6c7be6cb: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t606;
    *(uint8_t*)0x9ecddc0c6c7be67f = t606;

    // 0x9ecddc0c6c7be6cd: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t607;
    *(uint8_t*)0x9ecddc0c6c7be67f = t607;

    // 0x9ecddc0c6c7be6cf: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t608;
    *(uint8_t*)0x9ecddc0c6c7be67f = t608;

    // 0x9ecddc0c6c7be6d1: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t609;
    *(uint8_t*)0x9ecddc0c6c7be67f = t609;

    // 0x9ecddc0c6c7be6d3: add byte ptr [rax], al
    *(uint8_t*)0x9ecddc0c6c7be67f = t610;
    *(uint8_t*)0x9ecddc0c6c7be67f = t610;
```
