# Devirtualized pseudocode — chain driver_14046f62e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046f62e` |
| seed | `0xcc570071d501a751` |
| insns_emulated | `3709` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cefa2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 976 |
| raw mem_writes | 6387 |
| stmts after lifting | 2215 |
| constant-only writes before fold | 1199 |
| constant-only writes after fold  | 1199 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 587 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cefa4
```

## CSE common sub-expressions

```
    t1 = (v4146 ^ v4144)
    t2 = (v4148 * v4144)
    t3 = (v4159 >> 0x3c)
    t4 = (v4168 >> 0x20)
    t5 = (v4170 >> (zext<64>(extract<7:0>(v4161)) & 0x3f))
    t6 = (v4177 ^ v4155)
    t7 = (v4193 ^ v4191)
    t8 = (v4195 * v4191)
    t9 = (v4206 >> 0x3c)
   t10 = (v4215 >> 0x20)
   t11 = (v4217 >> (zext<64>(extract<7:0>(v4208)) & 0x3f))
   t12 = (v4184 * v4144)
   t13 = (v4224 ^ v4202)
   t14 = (v4235 * v4191)
   t15 = (v4248 ^ v4246)
   t16 = (v4250 * v4246)
   t17 = (v4261 >> 0x3c)
   t18 = (v4270 >> 0x20)
   t19 = (v4272 >> (zext<64>(extract<7:0>(v4263)) & 0x3f))
   t20 = (v4279 ^ v4257)
   t21 = (v4286 * v4246)
   t22 = (v4293 ^ v4231)
   t23 = (v4304 ^ v4297)
   t24 = (v4315 ^ v4313)
   t25 = (v4317 * v4313)
   t26 = (v4328 >> 0x3c)
   t27 = (v4337 >> 0x20)
   t28 = (v4339 >> (zext<64>(extract<7:0>(v4330)) & 0x3f))
   t29 = (v4346 ^ v4324)
   t30 = (v4353 * v4313)
   t31 = (v4360 ^ v4231)
   t32 = (v4371 ^ v4364)
   t33 = (v4242 ^ v4231)
   t34 = (v4471 + v4453)
   t35 = (v4373 | v4306)
   t36 = concat(0x0, ((v4493 == 1) ? 0x1 : 0x0))
   t37 = (v2910 ^ v4497)
   t38 = (v4499 * v4497)
   t39 = (v4510 >> 0x3c)
   t40 = (v4519 >> 0x20)
   t41 = (v4521 >> (zext<64>(extract<7:0>(v4512)) & 0x3f))
   t42 = (v4528 ^ v4506)
   t43 = (v4535 * v4497)
   t44 = (v4542 ^ v4231)
   t45 = concat(0x0, ((v4561 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4567)
   t47 = (v4590 ^ v4588)
   t48 = (v4592 * v4588)
   t49 = (v4603 >> 0x3c)
   t50 = (v4612 >> 0x20)
   t51 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t52 = (v4621 ^ v4599)
   t53 = (v4637 ^ v4635)
   t54 = (v4639 * v4635)
   t55 = (v4650 >> 0x3c)
   t56 = (v4659 >> 0x20)
   t57 = (v4661 >> (zext<64>(extract<7:0>(v4652)) & 0x3f))
   t58 = (v4628 * v4588)
   t59 = (v4668 ^ v4646)
   t60 = (v4679 * v4635)
   t61 = (v4686 ^ v4675)
   t62 = (v4699 ^ v4697)
   t63 = (v4701 * v4697)
   t64 = (v4712 >> 0x3c)
   t65 = (v4721 >> 0x20)
   t66 = (v4723 >> (zext<64>(extract<7:0>(v4714)) & 0x3f))
   t67 = (v4737 ^ v4690)
   t68 = (v4730 ^ v4708)
   t69 = (v4746 * v4697)
   t70 = (v4753 ^ v4675)
   t71 = (v4764 ^ v4757)
   t72 = (v4473 * v4575)
   t73 = (v4788 - v4773)
   t74 = (v4766 | v4739)
   t75 = concat(0x0, ((v4820 == 1) ? 0x1 : 0x0))
   t76 = (v4826 ^ v4824)
   t77 = (v4828 * v4824)
   t78 = (v4839 >> 0x3c)
   t79 = (v4848 >> 0x20)
   t80 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t81 = concat(0x0, (((v4820 == 1) ? 0x1 : 0x0) & 0x1))
   t82 = (v4857 ^ v4835)
   t83 = (v4871 * v4824)
   t84 = (v4878 ^ v4675)
   t85 = concat(0x0, ((v4904 == 1) ? 0x1 : 0x0))
   t86 = (v3010 ^ v4910)
   t87 = (v4912 * v4910)
   t88 = (v4923 >> 0x3c)
   t89 = (v4932 >> 0x20)
   t90 = (v4934 >> (zext<64>(extract<7:0>(v4925)) & 0x3f))
   t91 = zext<?>(v4949)
   t92 = zext<?>(v4952)
   t93 = (v4941 ^ v4919)
   t94 = (v4971 * v4910)
   t95 = (v4978 ^ v4675)
   t96 = (v4811 + v4773)
   t97 = (v5008 - v5000)
   t98 = (v5018 + v5010)
   t99 = (v5020 * v4953)
  t100 = (v5028 + v5000)
  t101 = -(v5153)
  t102 = (v5163 - v5032)
  t103 = concat(extract<63:8>(v4919), 0x0)
  t104 = (v5488 + v5500)
  t105 = (v5556 + v5548)
  t106 = (v5566 * v2945)
  t107 = (v5574 ^ v5572)
  t108 = (v5576 * v5572)
  t109 = (v5587 >> 0x3c)
  t110 = (v5596 >> 0x20)
  t111 = (v5598 >> (zext<64>(extract<7:0>(v5589)) & 0x3f))
  t112 = (v5614 ^ v5612)
  t113 = (v5616 * v5612)
  t114 = (v5627 >> 0x3c)
  t115 = (v5636 >> 0x20)
  t116 = (v5638 >> (zext<64>(extract<7:0>(v5629)) & 0x3f))
  t117 = (v5605 ^ v5583)
  t118 = (v5652 * v5572)
  t119 = (v5645 ^ v5623)
  t120 = (v5663 * v5612)
  t121 = (v5659 ^ v5670)
  t122 = concat(0xe92a54a5b8aa4a, ((v5717 == 1) ? 0x1 : 0x0))
  t123 = (v5727 ^ v5725)
  t124 = (v5729 * v5725)
  t125 = (v5740 >> 0x3c)
  t126 = (v5749 >> 0x20)
  t127 = (v5751 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
  t128 = (v5758 ^ v5736)
  t129 = (v5765 * v5725)
  t130 = (v5772 ^ v5670)
  t131 = concat(0x0, ((v5798 == 1) ? 0x1 : 0x0))
  t132 = (v5817 ^ v5815)
  t133 = (v5819 * v5815)
  t134 = (v5830 >> 0x3c)
  t135 = (v5839 >> 0x20)
  t136 = (v5841 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
  t137 = (v5848 ^ v5826)
  t138 = (v5870 * v5815)
  t139 = zext<?>(v5881)
  t140 = concat(extract<63:8>(v5882), (((v5717 == 1) ? 0x1 : 0x0) & ((v5798 == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v5882), 0x0)
  t142 = (v5877 ^ v5670)
  t143 = concat(0x0, ((v5920 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5924)
  t145 = (v5936 ^ v5934)
  t146 = (v5938 * v5934)
  t147 = (v5949 >> 0x3c)
  t148 = (v5958 >> 0x20)
  t149 = (v5960 >> (zext<64>(extract<7:0>(v5951)) & 0x3f))
  t150 = (v5967 ^ v5945)
  t151 = (v5974 * v5934)
  t152 = (v5981 ^ v5670)
  t153 = (v6003 - v5032)
  t154 = (v6039 + v6031)
  t155 = (v5032 + v2792)
  t156 = (v6129 * v6119)
  t157 = (v6219 - v6135)
  t158 = (v6119 - v6253)
  t159 = (v6280 - v6135)
  t160 = (v6282 + v6273)
  t161 = (v6318 + v6310)
  t162 = (v6328 * v6115)
  t163 = (v6330 - v6135)
  t164 = (v6408 + v6094)
  t165 = (v6410 + 0xf772)
  t166 = (v6461 - v6463)
  t167 = (v6473 | v6475)
  t168 = (v6484 * v6465)
  t169 = (v6463 + v6486)
  t170 = (v6492 - v6499)
  t171 = (v6517 + v6507)
  t172 = (v6465 - v6533)
  t173 = -(v6515)
  t174 = (v6675 | v6127)
  t175 = (v6705 * v6665)
  t176 = (v6846 * v6838)
  t177 = (v6859 - v6855)
  t178 = (v7049 * v7051)
  t179 = zext<?>(v7121)
  t180 = concat(extract<63:8>(v7122), (((v5920 == 1) ? 0x1 : 0x0) & ((v5717 == 1) ? 0x1 : 0x0)))
  t181 = concat(extract<63:8>(v7122), 0x0)
  t182 = (v7364 * v4568)
  t183 = (v7370 + v7366)
  t184 = (v7384 * v7386)
  t185 = (v7386 - v7338)
  t186 = (v7402 + v7400)
  t187 = (v7406 - v7404)
  t188 = (v7408 * v7416)
  t189 = (v7366 - v7380)
  t190 = (v7430 + v7422)
  t191 = (v7432 * v7416)
  t192 = (v7416 * v7392)
  t193 = (v7356 - v7444)
  t194 = (v7456 + v7448)
  t195 = (v7392 - v7472)
  t196 = (v7472 + v7338)
  t197 = (v7388 - v7338)
  t198 = (v7490 - v7444)
  t199 = (v7561 - v7402)
  t200 = (v7563 - v7418)
  t201 = (v7581 + v7579)
  t202 = (v7418 + v7404)
  t203 = (v7599 + v7591)
  t204 = (v7636 + v4982)
  t205 = (v7663 * v4568)
  t206 = (v7422 - v7440)
  t207 = (v7677 + v7669)
  t208 = (v7699 + v7691)
  t209 = (v7721 + v7713)
  t210 = (v7743 + v7735)
  t211 = (v7757 + v2932)
  t212 = (v7759 + v7380)
  t213 = (v7767 + v7440)
  t214 = (v7815 + v7807)
  t215 = (v7817 + v6418)
  t216 = (v7987 * v7985)
  t217 = (v7993 >> 0x20)
  t218 = (v8002 >> 0x3c)
  t219 = (v7995 >> (zext<64>(extract<7:0>(v8004)) & 0x3f))
  t220 = (v8011 ^ v7989)
  t221 = (v8018 * v7985)
  t222 = (v8025 ^ v7983)
  t223 = (v8036 * v8029)
  t224 = (v8042 ^ v7983)
  t225 = (v8044 ^ v8038)
  t226 = (v8058 * v8029)
  t227 = (v8064 ^ v8060)
  t228 = (v8073 * v8029)
  t229 = (v8079 - v8075)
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
  t314 = extract<63:56>(v2805)
  t315 = extract<55:48>(v2805)
  t316 = extract<47:40>(v2805)
  t317 = extract<39:32>(v2805)
  t318 = extract<31:24>(v2805)
  t319 = extract<23:16>(v2805)
  t320 = extract<15:8>(v2805)
  t321 = extract<63:56>(v2818)
  t322 = extract<55:48>(v2818)
  t323 = extract<47:40>(v2818)
  t324 = extract<39:32>(v2818)
  t325 = extract<31:24>(v2818)
  t326 = extract<23:16>(v2818)
  t327 = extract<15:8>(v2818)
  t328 = extract<63:56>(v2945)
  t329 = extract<55:48>(v2945)
  t330 = extract<47:40>(v2945)
  t331 = extract<39:32>(v2945)
  t332 = extract<31:24>(v2945)
  t333 = extract<23:16>(v2945)
  t334 = extract<15:8>(v2945)
  t335 = extract<63:56>(v2971)
  t336 = extract<55:48>(v2971)
  t337 = extract<47:40>(v2971)
  t338 = extract<39:32>(v2971)
  t339 = extract<31:24>(v2971)
  t340 = extract<23:16>(v2971)
  t341 = extract<15:8>(v2971)
  t342 = extract<63:56>(v2984)
  t343 = extract<55:48>(v2984)
  t344 = extract<47:40>(v2984)
  t345 = extract<39:32>(v2984)
  t346 = extract<31:24>(v2984)
  t347 = extract<23:16>(v2984)
  t348 = extract<15:8>(v2984)
  t349 = extract<63:56>(v3038)
  t350 = extract<55:48>(v3038)
  t351 = extract<47:40>(v3038)
  t352 = extract<39:32>(v3038)
  t353 = extract<31:24>(v3038)
  t354 = extract<23:16>(v3038)
  t355 = extract<15:8>(v3038)
  t356 = extract<63:56>(v4453)
  t357 = extract<55:48>(v4453)
  t358 = extract<47:40>(v4453)
  t359 = extract<39:32>(v4453)
  t360 = extract<31:24>(v4453)
  t361 = extract<23:16>(v4453)
  t362 = extract<15:8>(v4453)
  t363 = (v4546 - v4553)
  t364 = (extract<31:0>(v4565) & extract<31:0>(v4495))
  t365 = extract<63:56>(v4568)
  t366 = extract<55:48>(v4568)
  t367 = extract<47:40>(v4568)
  t368 = extract<39:32>(v4568)
  t369 = extract<31:24>(v4567)
  t370 = extract<23:16>(v4567)
  t371 = extract<15:8>(v4567)
  t372 = (v4882 - v4889)
  t373 = (((v4820 == 1) ? 0x1 : 0x0) & 0x1)
  t374 = zext<?>(v4948)
  t375 = (extract<31:0>(v4908) & v4949)
  t376 = extract<63:56>(v4953)
  t377 = extract<55:48>(v4953)
  t378 = extract<47:40>(v4953)
  t379 = extract<39:32>(v4953)
  t380 = extract<31:24>(v4952)
  t381 = extract<23:16>(v4952)
  t382 = extract<15:8>(v4952)
  t383 = extract<63:56>(v4982)
  t384 = extract<55:48>(v4982)
  t385 = extract<47:40>(v4982)
  t386 = extract<39:32>(v4982)
  t387 = extract<31:24>(v4982)
  t388 = extract<23:16>(v4982)
  t389 = extract<15:8>(v4982)
  t390 = (v5702 - v5709)
  t391 = ((v5717 == 1) ? 0x1 : 0x0)
  t392 = (v5776 - v5783)
  t393 = extract<31:0>(v5719)
  t394 = (v5898 - v5905)
  t395 = extract<31:0>(v5922)
  t396 = ((v5920 == 1) ? 0x1 : 0x0)
  t397 = extract<63:56>(v5985)
  t398 = extract<55:48>(v5985)
  t399 = extract<47:40>(v5985)
  t400 = extract<39:32>(v5985)
  t401 = extract<31:24>(v5985)
  t402 = extract<23:16>(v5985)
  t403 = extract<15:8>(v5985)
  t404 = extract<63:56>(v6418)
  t405 = extract<55:48>(v6418)
  t406 = extract<47:40>(v6418)
  t407 = extract<39:32>(v6418)
  t408 = extract<31:24>(v6418)
  t409 = extract<23:16>(v6418)
  t410 = extract<15:8>(v6418)
  t411 = extract<63:56>(v6400)
  t412 = extract<55:48>(v6400)
  t413 = extract<47:40>(v6400)
  t414 = extract<39:32>(v6400)
  t415 = extract<31:24>(v6400)
  t416 = extract<23:16>(v6400)
  t417 = extract<15:8>(v6400)
  t418 = extract<63:56>(v6642)
  t419 = extract<55:48>(v6642)
  t420 = extract<47:40>(v6642)
  t421 = extract<39:32>(v6642)
  t422 = extract<31:24>(v6642)
  t423 = extract<23:16>(v6642)
  t424 = extract<15:8>(v6642)
  t425 = extract<63:56>(v6718)
  t426 = extract<55:48>(v6718)
  t427 = extract<47:40>(v6718)
  t428 = extract<39:32>(v6718)
  t429 = extract<31:24>(v6718)
  t430 = extract<23:16>(v6718)
  t431 = extract<15:8>(v6718)
  t432 = extract<63:56>(v6887)
  t433 = extract<55:48>(v6887)
  t434 = extract<47:40>(v6887)
  t435 = extract<39:32>(v6887)
  t436 = extract<31:24>(v6887)
  t437 = extract<23:16>(v6887)
  t438 = extract<15:8>(v6887)
  t439 = extract<63:56>(v7061)
  t440 = extract<55:48>(v7061)
  t441 = extract<47:40>(v7061)
  t442 = extract<39:32>(v7061)
  t443 = extract<31:24>(v7061)
  t444 = extract<23:16>(v7061)
  t445 = extract<15:8>(v7061)
  t446 = extract<63:56>(v7540)
  t447 = extract<55:48>(v7540)
  t448 = extract<47:40>(v7540)
  t449 = extract<39:32>(v7540)
  t450 = extract<31:24>(v7540)
  t451 = extract<23:16>(v7540)
  t452 = extract<15:8>(v7540)
  t453 = extract<63:56>(v7615)
  t454 = extract<55:48>(v7615)
  t455 = extract<47:40>(v7615)
  t456 = extract<39:32>(v7615)
  t457 = extract<31:24>(v7615)
  t458 = extract<23:16>(v7615)
  t459 = extract<15:8>(v7615)
  t460 = extract<63:56>(v7644)
  t461 = extract<55:48>(v7644)
  t462 = extract<47:40>(v7644)
  t463 = extract<39:32>(v7644)
  t464 = extract<31:24>(v7644)
  t465 = extract<23:16>(v7644)
  t466 = extract<15:8>(v7644)
  t467 = extract<63:56>(v7879)
  t468 = extract<55:48>(v7879)
  t469 = extract<47:40>(v7879)
  t470 = extract<39:32>(v7879)
  t471 = extract<31:24>(v7879)
  t472 = extract<23:16>(v7879)
  t473 = extract<15:8>(v7879)
  t474 = extract<63:56>(v7911)
  t475 = extract<55:48>(v7911)
  t476 = extract<47:40>(v7911)
  t477 = extract<39:32>(v7911)
  t478 = extract<31:24>(v7911)
  t479 = extract<23:16>(v7911)
  t480 = extract<15:8>(v7911)
  t481 = extract<63:56>(v7909)
  t482 = extract<55:48>(v7909)
  t483 = extract<47:40>(v7909)
  t484 = extract<39:32>(v7909)
  t485 = extract<31:24>(v7909)
  t486 = extract<23:16>(v7909)
  t487 = extract<15:8>(v7909)
  t488 = extract<7:0>(v8075)
  t489 = (0x2 * extract<7:0>(v8075))
  t490 = (0x3 * extract<7:0>(v8075))
  t491 = (0x4 * extract<7:0>(v8075))
  t492 = (0x5 * extract<7:0>(v8075))
  t493 = (0x6 * extract<7:0>(v8075))
  t494 = (0x7 * extract<7:0>(v8075))
  t495 = (0x8 * extract<7:0>(v8075))
  t496 = (0x9 * extract<7:0>(v8075))
  t497 = (0xa * extract<7:0>(v8075))
  t498 = (0xb * extract<7:0>(v8075))
  t499 = (0xc * extract<7:0>(v8075))
  t500 = (0xd * extract<7:0>(v8075))
  t501 = (0xe * extract<7:0>(v8075))
  t502 = (0xf * extract<7:0>(v8075))
  t503 = (0x10 * extract<7:0>(v8075))
  t504 = (0x11 * extract<7:0>(v8075))
  t505 = (0x12 * extract<7:0>(v8075))
  t506 = (0x13 * extract<7:0>(v8075))
  t507 = (0x14 * extract<7:0>(v8075))
  t508 = (0x15 * extract<7:0>(v8075))
  t509 = (0x16 * extract<7:0>(v8075))
  t510 = (0x17 * extract<7:0>(v8075))
  t511 = (0x18 * extract<7:0>(v8075))
  t512 = (0x19 * extract<7:0>(v8075))
  t513 = (0x1a * extract<7:0>(v8075))
  t514 = (0x1b * extract<7:0>(v8075))
  t515 = (0x1c * extract<7:0>(v8075))
  t516 = (0x1d * extract<7:0>(v8075))
  t517 = (0x1e * extract<7:0>(v8075))
  t518 = (0x1f * extract<7:0>(v8075))
  t519 = (0x20 * extract<7:0>(v8075))
  t520 = (0x21 * extract<7:0>(v8075))
  t521 = (0x22 * extract<7:0>(v8075))
  t522 = (0x23 * extract<7:0>(v8075))
  t523 = (0x24 * extract<7:0>(v8075))
  t524 = (0x25 * extract<7:0>(v8075))
  t525 = (0x26 * extract<7:0>(v8075))
  t526 = (0x27 * extract<7:0>(v8075))
  t527 = (0x28 * extract<7:0>(v8075))
  t528 = (0x29 * extract<7:0>(v8075))
  t529 = (0x2a * extract<7:0>(v8075))
  t530 = (0x2b * extract<7:0>(v8075))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426b88cf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1411a7881: mov rbp, rsp
    rbp = v2770;

    // 0x1411a788b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1411a7896: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1411a78a2: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1411a78b7: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1411a78bf: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1411a78ee: mov rax, rdx
    rax = v2876;

    // 0x1411a78f1: mov r11, rdx
    r11 = v2876;

    // 0x1411a78f7: mov rdx, rax
    rdx = v2882;

    // 0x1411a790a: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x1411a790f: imul rsi, rdi
    rsi = v2902;

    // 0x1411a7919: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1411a7928: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1411a7937: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1411a7946: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1411a7955: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1411a7964: mov rdx, r12
    rdx = v2673;

    // 0x1411a796e: mov r12, qword ptr [r12 + 0x158]
    r12 = v2059;

    // 0x1411a7992: mov r8, qword ptr [rdx + 0x170]
    r8 = v2049;

    // 0x1411a79ae: mov rdx, r11
    rdx = v2880;

    // 0x1411a79b1: sub rdx, rcx
    rdx = v3055;

    // 0x1411a79b4: imul rdx, rdi
    rdx = v3057;

    // 0x1411a79cf: mov rdx, rax
    rdx = v2882;

    // 0x1411a79e2: imul r8, rdi
    r8 = v3103;

    // 0x1411a7a0e: mov rdx, rax
    rdx = v2882;

    // 0x1411a7a21: imul r8, rdi
    r8 = v3167;

    // 0x1411a7a46: mov rcx, rax
    rcx = v2882;

    // 0x1411a7a81: mov r14, r11
    r14 = v3273;

    // 0x1411a7a9d: imul r8, rcx
    r8 = v3229;

    // 0x1411a7aa4: mov r11, r9
    r11 = v2844;

    // 0x1411a7ae4: imul rdx, rdi
    rdx = v3356;

    // 0x1411a7b0c: mov r8, rax
    r8 = v2882;

    // 0x1411a7b12: sub r8, r9
    r8 = v3409;

    // 0x1411a7b25: add rdx, r9
    rdx = v3435;

    // 0x1411a7b2c: add rdx, r10
    rdx = v3443;

    // 0x1411a7b44: mov rdx, r10
    rdx = v3467;

    // 0x1411a7b47: sub rdx, r9
    rdx = v3469;

    // 0x1411a7b4a: imul rdx, rcx
    rdx = v3471;

    // 0x1411a7b71: imul r8, rcx
    r8 = v3521;

    // 0x1411a7b8d: mov rax, r9
    rax = v3465;

    // 0x1411a7b9c: mov rcx, rax
    rcx = v3564;

    // 0x1411a7b9f: mov r8, rax
    r8 = v3564;

    // 0x1411a7bbf: mov rdx, rcx
    rdx = v3633;

    // 0x1411a7bc6: or r9, rdx
    r9 = v3576;

    // 0x1411a7bc9: mov rdx, r8
    rdx = v3585;

    // 0x1411a7bd0: mov r8, rdx
    r8 = v3659;

    // 0x1411a7bfe: add r9, rdx
    r9 = v3726;

    // 0x1411a7c0e: mov rcx, r11
    rcx = v3314;

    // 0x1411a7c1b: mov rdx, r14
    rdx = v3275;

    // 0x1411a7c22: sub rcx, r9
    rcx = v3772;

    // 0x1411a7c60: imul r14, rdi
    r14 = v3843;

    // 0x1411a7c88: mov r8, rdx
    r8 = v3780;

    // 0x1411a7c9f: sub rax, rcx
    rax = v3916;

    // 0x1411a7cb2: add r14, rcx
    r14 = v3942;

    // 0x1411a7cb9: add r14, rdx
    r14 = v3950;

    // 0x1411a7cea: imul rax, rdi
    rax = v4009;

    // 0x1411a7d22: sub rcx, rdx
    rcx = v4069;

    // 0x1411a7d35: add rax, rdx
    rax = v4095;

    // 0x1411a7d49: add rcx, r8
    rcx = v4113;

    // 0x1411a7d5a: mov r8, rbx
    r8 = v2910;

    // 0x1411a7d5d: xor r8, rax
    r8 = t1;

    // 0x1411a7d60: imul r8, rax
    r8 = t2;

    // 0x1411a7d64: mov rcx, r8
    rcx = v4155;

    // 0x1411a7d67: shr rcx, 0x3c
    rcx = t3;

    // 0x1411a7d6b: mov rdx, r8
    rdx = v4155;

    // 0x1411a7d6e: shr rdx, 0x20
    rdx = t4;

    // 0x1411a7d72: shr rdx, cl
    rdx = t5;

    // 0x1411a7d75: xor rdx, r8
    rdx = t6;

    // 0x1411a7d82: mov r10, rbx
    r10 = v2910;

    // 0x1411a7d85: xor r10, r8
    r10 = t7;

    // 0x1411a7d88: imul r10, r8
    r10 = t8;

    // 0x1411a7d8c: mov rcx, r10
    rcx = v4202;

    // 0x1411a7d8f: shr rcx, 0x3c
    rcx = t9;

    // 0x1411a7d93: mov rsi, r10
    rsi = v4202;

    // 0x1411a7d96: shr rsi, 0x20
    rsi = t10;

    // 0x1411a7d9a: shr rsi, cl
    rsi = t11;

    // 0x1411a7d9d: imul rdx, rax
    rdx = t12;

    // 0x1411a7da1: xor rsi, r10
    rsi = t13;

    // 0x1411a7da4: imul rsi, r8
    rsi = t14;

    // 0x1411a7db2: mov r8, rbx
    r8 = v2910;

    // 0x1411a7db5: xor r8, rax
    r8 = t15;

    // 0x1411a7db8: imul r8, rax
    r8 = t16;

    // 0x1411a7dbc: mov rcx, r8
    rcx = v4257;

    // 0x1411a7dbf: shr rcx, 0x3c
    rcx = t17;

    // 0x1411a7dc3: mov r10, r8
    r10 = v4257;

    // 0x1411a7dc6: shr r10, 0x20
    r10 = t18;

    // 0x1411a7dca: shr r10, cl
    r10 = t19;

    // 0x1411a7dcd: xor r10, r8
    r10 = t20;

    // 0x1411a7dd0: imul r10, rax
    r10 = t21;

    // 0x1411a7dd4: xor r10, rdx
    r10 = t22;

    // 0x1411a7de1: xor r8, r10
    r8 = t23;

    // 0x1411a7dee: mov r10, rbx
    r10 = v2910;

    // 0x1411a7df1: xor r10, rax
    r10 = t24;

    // 0x1411a7df4: imul r10, rax
    r10 = t25;

    // 0x1411a7df8: mov rcx, r10
    rcx = v4324;

    // 0x1411a7dfb: shr rcx, 0x3c
    rcx = t26;

    // 0x1411a7dff: mov r15, r10
    r15 = v4324;

    // 0x1411a7e02: shr r15, 0x20
    r15 = t27;

    // 0x1411a7e06: shr r15, cl
    r15 = t28;

    // 0x1411a7e09: xor r15, r10
    r15 = t29;

    // 0x1411a7e0c: imul r15, rax
    r15 = t30;

    // 0x1411a7e10: xor r15, rdx
    r15 = t31;

    // 0x1411a7e1d: xor rcx, r15
    rcx = t32;

    // 0x1411a7e24: mov rax, qword ptr [rbp - 0x10]
    rax = v3796;

    // 0x1411a7e46: mov r10, qword ptr [rbp - 0x60]
    r10 = v3551;

    // 0x1411a7e56: mov r11, r10
    r11 = v4425;

    // 0x1411a7e59: xor rsi, rdx
    rsi = t33;

    // 0x1411a7e6d: add rax, rsi
    rax = t34;

    // 0x1411a7e73: or rcx, r8
    rcx = t35;

    // 0x1411a7e76: sete r10b
    r10 = t36;

    // 0x1411a7e84: xor rbx, r8
    rbx = t37;

    // 0x1411a7e87: imul rbx, r8
    rbx = t38;

    // 0x1411a7e8b: mov rcx, rbx
    rcx = v4506;

    // 0x1411a7e8e: shr rcx, 0x3c
    rcx = t39;

    // 0x1411a7e92: mov r13, rbx
    r13 = v4506;

    // 0x1411a7e95: shr r13, 0x20
    r13 = t40;

    // 0x1411a7e99: shr r13, cl
    r13 = t41;

    // 0x1411a7e9c: xor r13, rbx
    r13 = t42;

    // 0x1411a7e9f: imul r13, r8
    r13 = t43;

    // 0x1411a7ea3: xor r13, rdx
    r13 = t44;

    // 0x1411a7eb8: sete cl
    rcx = t45;

    // 0x1411a7ebb: and ecx, r10d
    rcx = t46;

    // 0x1411a7ebe: mov rsi, rcx
    rsi = v4568;

    // 0x1411a7ecf: mov r10, r12
    r10 = v3010;

    // 0x1411a7ed2: xor r10, r8
    r10 = t47;

    // 0x1411a7ed5: imul r10, r8
    r10 = t48;

    // 0x1411a7ed9: mov rcx, r10
    rcx = v4599;

    // 0x1411a7edc: shr rcx, 0x3c
    rcx = t49;

    // 0x1411a7ee0: mov rdx, r10
    rdx = v4599;

    // 0x1411a7ee3: shr rdx, 0x20
    rdx = t50;

    // 0x1411a7ee7: shr rdx, cl
    rdx = t51;

    // 0x1411a7eea: xor rdx, r10
    rdx = t52;

    // 0x1411a7ef7: mov r13, r12
    r13 = v3010;

    // 0x1411a7efa: xor r13, rbx
    r13 = t53;

    // 0x1411a7efd: imul r13, rbx
    r13 = t54;

    // 0x1411a7f01: mov rcx, r13
    rcx = v4646;

    // 0x1411a7f04: shr rcx, 0x3c
    rcx = t55;

    // 0x1411a7f08: mov r10, r13
    r10 = v4646;

    // 0x1411a7f0b: shr r10, 0x20
    r10 = t56;

    // 0x1411a7f0f: shr r10, cl
    r10 = t57;

    // 0x1411a7f12: imul rdx, r8
    rdx = t58;

    // 0x1411a7f16: xor r10, r13
    r10 = t59;

    // 0x1411a7f19: imul r10, rbx
    r10 = t60;

    // 0x1411a7f1d: xor r10, rdx
    r10 = t61;

    // 0x1411a7f2a: mov rbx, r12
    rbx = v3010;

    // 0x1411a7f2d: xor rbx, r8
    rbx = t62;

    // 0x1411a7f30: imul rbx, r8
    rbx = t63;

    // 0x1411a7f34: mov rcx, rbx
    rcx = v4708;

    // 0x1411a7f37: shr rcx, 0x3c
    rcx = t64;

    // 0x1411a7f3b: mov r13, rbx
    r13 = v4708;

    // 0x1411a7f3e: shr r13, 0x20
    r13 = t65;

    // 0x1411a7f42: shr r13, cl
    r13 = t66;

    // 0x1411a7f4f: xor rcx, r10
    rcx = t67;

    // 0x1411a7f52: xor r13, rbx
    r13 = t68;

    // 0x1411a7f55: imul r13, r8
    r13 = t69;

    // 0x1411a7f59: xor r13, rdx
    r13 = t70;

    // 0x1411a7f66: xor r10, r13
    r10 = t71;

    // 0x1411a7f69: imul rax, rsi
    rax = t72;

    // 0x1411a7f6f: mov r15, qword ptr [rbp - 0x28]
    r15 = v2846;

    // 0x1411a7f80: sub r8, rax
    r8 = t73;

    // 0x1411a7f8d: imul r8, rsi
    r8 = v4790;

    // 0x1411a7f91: or r10, rcx
    r10 = t74;

    // 0x1411a7f94: sete bl
    rbx = t75;

    // 0x1411a7fa1: mov rsi, r12
    rsi = v3010;

    // 0x1411a7fa4: xor rsi, r10
    rsi = t76;

    // 0x1411a7fa7: imul rsi, r10
    rsi = t77;

    // 0x1411a7fab: mov rcx, rsi
    rcx = v4835;

    // 0x1411a7fae: shr rcx, 0x3c
    rcx = t78;

    // 0x1411a7fb2: mov r13, rsi
    r13 = v4835;

    // 0x1411a7fb5: shr r13, 0x20
    r13 = t79;

    // 0x1411a7fb9: shr r13, cl
    r13 = t80;

    // 0x1411a7fbc: and bl, dil
    rbx = t81;

    // 0x1411a7fbf: xor r13, rsi
    r13 = t82;

    // 0x1411a7fc2: imul r13, r10
    r13 = t83;

    // 0x1411a7fc6: xor r13, rdx
    r13 = t84;

    // 0x1411a7fd8: sete sil
    rsi = t85;

    // 0x1411a7fdc: mov r10, rsi
    r10 = v4906;

    // 0x1411a7fe9: xor r12, rsi
    r12 = t86;

    // 0x1411a7fec: imul r12, rsi
    r12 = t87;

    // 0x1411a7ff0: mov rcx, r12
    rcx = v4919;

    // 0x1411a7ff3: shr rcx, 0x3c
    rcx = t88;

    // 0x1411a7ff7: mov rdi, r12
    rdi = v4919;

    // 0x1411a7ffa: shr rdi, 0x20
    rdi = t89;

    // 0x1411a7ffe: shr rdi, cl
    rdi = t90;

    // 0x1411a8001: movzx ecx, bl
    rcx = t91;

    // 0x1411a8004: and r10d, ecx
    r10 = t92;

    // 0x1411a800b: xor rdi, r12
    rdi = t93;

    // 0x1411a800e: imul rdi, rsi
    rdi = t94;

    // 0x1411a8012: xor rdi, rdx
    rdi = t95;

    // 0x1411a801c: add r8, rax
    r8 = t96;

    // 0x1411a801f: mov rax, rdi
    rax = v4982;

    // 0x1411a8022: sub rax, r8
    rax = t97;

    // 0x1411a802f: add rdi, rax
    rdi = t98;

    // 0x1411a8032: imul rdi, r10
    rdi = t99;

    // 0x1411a8036: add rdi, r8
    rdi = t100;

    // 0x1411a8043: mov rsi, r11
    rsi = v4451;

    // 0x1411a8046: xor rsi, rdx
    rsi = v5040;

    // 0x1411a804d: mov rcx, rsi
    rcx = v5051;

    // 0x1411a8054: mov rax, rsi
    rax = v5051;

    // 0x1411a806b: mov r10, r11
    r10 = v4451;

    // 0x1411a806e: xor r10, r8
    r10 = v5087;

    // 0x1411a8075: mov rcx, r10
    rcx = v5098;

    // 0x1411a807c: mov rsi, r10
    rsi = v5098;

    // 0x1411a8094: mov r8, qword ptr [rbp - 0x68]
    r8 = v3780;

    // 0x1411a809b: mov rdx, rdi
    rdx = v5032;

    // 0x1411a809e: neg rdx
    rdx = t101;

    // 0x1411a80ab: sub r10, rdi
    r10 = t102;

    // 0x1411a80d4: mov r15, r10
    r15 = v5225;

    // 0x1411a80e8: mov r10, r11
    r10 = v4451;

    // 0x1411a80eb: mov r13, r11
    r13 = v4451;

    // 0x1411a80ee: xor r10, rax
    r10 = v5240;

    // 0x1411a80f5: mov rcx, r10
    rcx = v5253;

    // 0x1411a80fc: mov rbx, r10
    rbx = v5253;

    // 0x1411a8124: lea rax, [r9 + rax]
    rax = v5310;

    // 0x1411a8128: sete r12b
    r12 = t103;

    // 0x1411a813a: mov r10, r11
    r10 = v4451;

    // 0x1411a813d: xor r10, r9
    r10 = v5320;

    // 0x1411a8144: mov rcx, r10
    rcx = v5331;

    // 0x1411a814b: mov rbx, r10
    rbx = v5331;

    // 0x1411a8155: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4393;

    // 0x1411a8196: mov r10, r13
    r10 = v5244;

    // 0x1411a8199: xor r10, r9
    r10 = v5428;

    // 0x1411a81a0: mov rcx, r10
    rcx = v5439;

    // 0x1411a81a7: mov rbx, r10
    rbx = v5439;

    // 0x1411a81c8: mov rcx, rdx
    rcx = v5155;

    // 0x1411a81cb: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5186;

    // 0x1411a81cf: sub rcx, rsi
    rcx = v5496;

    // 0x1411a81d2: add r13, rcx
    r13 = t104;

    // 0x1411a81e3: sub rdx, rsi
    rdx = v5155;

    // 0x1411a81e6: sub rdx, r13
    rdx = v5540;

    // 0x1411a81f3: add r11, rdx
    r11 = t105;

    // 0x1411a8200: imul r15, qword ptr [rbp - 0x98]
    r15 = t106;

    // 0x1411a8212: mov rbx, r15
    rbx = v5568;

    // 0x1411a8215: xor rbx, r8
    rbx = t107;

    // 0x1411a8218: imul rbx, r8
    rbx = t108;

    // 0x1411a821c: mov rcx, rbx
    rcx = v5583;

    // 0x1411a821f: shr rcx, 0x3c
    rcx = t109;

    // 0x1411a8223: mov r9, rbx
    r9 = v5583;

    // 0x1411a8226: shr r9, 0x20
    r9 = t110;

    // 0x1411a822a: shr r9, cl
    r9 = t111;

    // 0x1411a8237: mov rax, r15
    rax = v5568;

    // 0x1411a823a: xor rax, r12
    rax = t112;

    // 0x1411a823d: imul rax, r12
    rax = t113;

    // 0x1411a8241: mov rcx, rax
    rcx = v5623;

    // 0x1411a8244: shr rcx, 0x3c
    rcx = t114;

    // 0x1411a8248: mov rdx, rax
    rdx = v5623;

    // 0x1411a824b: shr rdx, 0x20
    rdx = t115;

    // 0x1411a824f: shr rdx, cl
    rdx = t116;

    // 0x1411a8252: xor r9, rbx
    r9 = t117;

    // 0x1411a8255: imul r9, r8
    r9 = t118;

    // 0x1411a8259: xor rdx, rax
    rdx = t119;

    // 0x1411a825c: imul rdx, r12
    rdx = t120;

    // 0x1411a8260: mov rax, qword ptr [rbp - 0x28]
    rax = v2846;

    // 0x1411a8264: mov r10, qword ptr [rbp - 0x58]
    r10 = v3254;

    // 0x1411a8276: xor r9, rdx
    r9 = t121;

    // 0x1411a8286: sete r12b
    r12 = t122;

    // 0x1411a8298: mov r8, r15
    r8 = v5568;

    // 0x1411a829b: xor r8, rax
    r8 = t123;

    // 0x1411a829e: imul r8, rax
    r8 = t124;

    // 0x1411a82a2: mov rcx, r8
    rcx = v5736;

    // 0x1411a82a5: shr rcx, 0x3c
    rcx = t125;

    // 0x1411a82a9: mov r9, r8
    r9 = v5736;

    // 0x1411a82ac: shr r9, 0x20
    r9 = t126;

    // 0x1411a82b0: shr r9, cl
    r9 = t127;

    // 0x1411a82b3: xor r9, r8
    r9 = t128;

    // 0x1411a82b6: imul r9, rax
    r9 = t129;

    // 0x1411a82ba: xor r9, rdx
    r9 = t130;

    // 0x1411a82cc: sete cl
    rcx = t131;

    // 0x1411a82cf: mov rax, rcx
    rax = v5800;

    // 0x1411a82e3: mov r8, r15
    r8 = v5568;

    // 0x1411a82e6: xor r8, rsi
    r8 = t132;

    // 0x1411a82e9: imul r8, rsi
    r8 = t133;

    // 0x1411a82ed: mov rcx, r8
    rcx = v5826;

    // 0x1411a82f0: shr rcx, 0x3c
    rcx = t134;

    // 0x1411a82f4: mov r9, r8
    r9 = v5826;

    // 0x1411a82f7: shr r9, 0x20
    r9 = t135;

    // 0x1411a82fb: shr r9, cl
    r9 = t136;

    // 0x1411a8308: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4125;

    // 0x1411a8310: xor r9, r8
    r9 = t137;

    // 0x1411a8313: imul r9, rsi
    r9 = t138;

    // 0x1411a8317: mov r14d, r12d
    r14 = t139;

    // 0x1411a831a: and r14b, al
    r14 = t140;

    // 0x1411a831d: and r14b, r10b
    r14 = t141;

    // 0x1411a8320: xor r9, rdx
    r9 = t142;

    // 0x1411a8332: sete cl
    rcx = t143;

    // 0x1411a8335: mov esi, ecx
    rsi = t144;

    // 0x1411a8344: mov r8, r15
    r8 = v5568;

    // 0x1411a8347: xor r8, rax
    r8 = t145;

    // 0x1411a834a: imul r8, rax
    r8 = t146;

    // 0x1411a834e: mov rcx, r8
    rcx = v5945;

    // 0x1411a8351: shr rcx, 0x3c
    rcx = t147;

    // 0x1411a8355: mov r9, r8
    r9 = v5945;

    // 0x1411a8358: shr r9, 0x20
    r9 = t148;

    // 0x1411a835c: shr r9, cl
    r9 = t149;

    // 0x1411a835f: xor r9, r8
    r9 = t150;

    // 0x1411a8362: imul r9, rax
    r9 = t151;

    // 0x1411a8366: xor r9, rdx
    r9 = t152;

    // 0x1411a836d: mov rax, r9
    rax = v5985;

    // 0x1411a8370: sub rax, rdi
    rax = t153;

    // 0x1411a8373: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5186;

    // 0x1411a8377: sub rax, rdx
    rax = v6005;

    // 0x1411a837a: sub rax, r11
    rax = v6015;

    // 0x1411a837d: sub rax, r13
    rax = v6023;

    // 0x1411a838a: add rcx, rax
    rcx = t154;

    // 0x1411a838d: add rdi, qword ptr [rbp - 0x88]
    rdi = t155;

    // 0x1411a8394: add rdi, rdx
    rdi = v6049;

    // 0x1411a8397: add rdi, r13
    rdi = v6057;

    // 0x1411a839a: add rdi, r11
    rdi = v6065;

    // 0x1411a83a8: add rdi, rcx
    rdi = v6073;

    // 0x1411a83ab: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3564;

    // 0x1411a83bc: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2805;

    // 0x1411a83c3: mov rcx, r14
    rcx = v6115;

    // 0x1411a83c6: sub rcx, rsi
    rcx = v6117;

    // 0x1411a83c9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4953;

    // 0x1411a83cd: mov r8, rbx
    r8 = v6127;

    // 0x1411a83d0: imul r8, rcx
    r8 = t156;

    // 0x1411a83d4: add rsi, r8
    rsi = v6131;

    // 0x1411a83df: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3598;

    // 0x1411a83e9: mov r11, r9
    r11 = v6162;

    // 0x1411a83f0: or rax, r11
    rax = v6108;

    // 0x1411a841c: sub rax, rsi
    rax = t157;

    // 0x1411a841f: add rax, r11
    rax = v6233;

    // 0x1411a8427: add r8, rax
    r8 = v6131;

    // 0x1411a842a: sub rcx, r8
    rcx = t158;

    // 0x1411a8437: mov r10, qword ptr [rbp - 0x28]
    r10 = v2846;

    // 0x1411a843e: mov r8, qword ptr [rbp - 0x78]
    r8 = v3314;

    // 0x1411a8442: sub r8, rsi
    r8 = t159;

    // 0x1411a8445: add r8, rdx
    r8 = t160;

    // 0x1411a844d: sub r8, rax
    r8 = v6290;

    // 0x1411a8450: sub r8, rcx
    r8 = v6302;

    // 0x1411a845d: add rdx, r8
    rdx = t161;

    // 0x1411a846a: imul r8, r14
    r8 = t162;

    // 0x1411a846e: sub r8, rsi
    r8 = t163;

    // 0x1411a8471: add rsi, rax
    rsi = v6135;

    // 0x1411a8474: sub r8, rax
    r8 = v6334;

    // 0x1411a8477: add rsi, rcx
    rsi = v6342;

    // 0x1411a847a: sub r8, rcx
    r8 = v6350;

    // 0x1411a847d: mov r13, qword ptr [rbp - 0x20]
    r13 = v5685;

    // 0x1411a8485: add rsi, rdx
    rsi = v6358;

    // 0x1411a8488: sub r8, rdx
    r8 = v6366;

    // 0x1411a848f: add r8, rsi
    r8 = v6380;

    // 0x1411a849c: add rax, rdi
    rax = t164;

    // 0x1411a849f: add rax, 0xf772
    rax = t165;

    // 0x1411a84a9: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x1411a84b7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v2818;

    // 0x1411a84be: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2984;

    // 0x1411a84c5: sub rsi, rcx
    rsi = t166;

    // 0x1411a84c8: mov r9, rbx
    r9 = v6127;

    // 0x1411a84cb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4798;

    // 0x1411a84d2: or r9, r11
    r9 = t167;

    // 0x1411a84d5: mov rdx, r9
    rdx = v6477;

    // 0x1411a84d8: imul rdx, rsi
    rdx = t168;

    // 0x1411a84e9: add rcx, rdx
    rcx = t169;

    // 0x1411a84ec: sub rdi, rcx
    rdi = t170;

    // 0x1411a84ef: mov r8, rcx
    r8 = v6499;

    // 0x1411a84fc: add rcx, rdi
    rcx = t171;

    // 0x1411a84ff: mov r10, qword ptr [rbp - 0x40]
    r10 = v5173;

    // 0x1411a8507: add rdx, rcx
    rdx = v6486;

    // 0x1411a850a: sub rsi, rdx
    rsi = t172;

    // 0x1411a8511: sub rdx, r8
    rdx = t173;

    // 0x1411a8514: sub rdx, rcx
    rdx = v6551;

    // 0x1411a8517: add rcx, r8
    rcx = v6515;

    // 0x1411a851a: mov r8, qword ptr [rbp - 0x10]
    r8 = v5518;

    // 0x1411a851e: mov rdi, r8
    rdi = v6575;

    // 0x1411a8525: sub rdx, rdi
    rdx = v6559;

    // 0x1411a8528: sub rsi, rdi
    rsi = v6541;

    // 0x1411a852b: add rcx, rdi
    rcx = v6567;

    // 0x1411a8532: sub rsi, rdx
    rsi = v6591;

    // 0x1411a8535: add rcx, rdx
    rcx = v6599;

    // 0x1411a8543: add rcx, rsi
    rcx = v6619;

    // 0x1411a854a: mov rsi, qword ptr [rbp - 0x108]
    rsi = v3069;

    // 0x1411a8551: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2831;

    // 0x1411a8555: sub rdi, rsi
    rdi = v6663;

    // 0x1411a8558: mov rcx, r10
    rcx = v6527;

    // 0x1411a855b: or rcx, r11
    rcx = v6475;

    // 0x1411a855e: or r12, r13
    r12 = v6374;

    // 0x1411a8561: or rcx, rbx
    rcx = t174;

    // 0x1411a8564: mov rdx, r12
    rdx = v6682;

    // 0x1411a8567: or rdx, rcx
    rdx = v6689;

    // 0x1411a856a: or rdx, r8
    rdx = v6698;

    // 0x1411a856d: mov rax, r8
    rax = v6575;

    // 0x1411a8570: imul rdx, rdi
    rdx = t175;

    // 0x1411a8574: add rdx, rsi
    rdx = v6714;

    // 0x1411a8580: mov rdi, rsi
    rdi = v6661;

    // 0x1411a8583: or rdi, rdx
    rdi = v6737;

    // 0x1411a8586: add rdx, rsi
    rdx = v6737;

    // 0x1411a8596: add rdi, rsi
    rdi = v6756;

    // 0x1411a85b8: or rdx, r8
    rdx = v6822;

    // 0x1411a85bb: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2945;

    // 0x1411a85c2: sub rdi, rdx
    rdi = v6836;

    // 0x1411a85c5: or rcx, rax
    rcx = v6689;

    // 0x1411a85c8: mov rbx, rax
    rbx = v6712;

    // 0x1411a85cb: imul rcx, rdi
    rcx = t176;

    // 0x1411a85cf: sub r15, rdx
    r15 = v5568;

    // 0x1411a85d2: add rdx, rcx
    rdx = v6855;

    // 0x1411a85d5: sub r15, rcx
    r15 = t177;

    // 0x1411a85dc: add r15, rdx
    r15 = v6867;

    // 0x1411a85e6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2958;

    // 0x1411a85ed: mov rcx, rdx
    rcx = v6906;

    // 0x1411a85f0: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3133;

    // 0x1411a85f7: sub rcx, rdi
    rcx = v6908;

    // 0x1411a85fe: add rdi, r9
    rdi = v6920;

    // 0x1411a8608: sub rdx, rdi
    rdx = v6932;

    // 0x1411a860b: add rdx, qword ptr [rbp - 0x60]
    rdx = v3551;

    // 0x1411a8613: add r9, rdx
    r9 = v6955;

    // 0x1411a8616: sub rcx, r9
    rcx = v6912;

    // 0x1411a8619: mov r8, qword ptr [rbp - 0x70]
    r8 = v4410;

    // 0x1411a861d: sub r8, rdi
    r8 = v6975;

    // 0x1411a8624: sub r8, rdx
    r8 = v6977;

    // 0x1411a862b: add rax, rcx
    rax = v6995;

    // 0x1411a862e: sub r8, rcx
    r8 = v6987;

    // 0x1411a8639: add r8, rax
    r8 = v6999;

    // 0x1411a864d: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2971;

    // 0x1411a8654: imul rax, rcx
    rax = t178;

    // 0x1411a865c: add rax, rcx
    rax = v7051;

    // 0x1411a8666: mov r12, r14
    r12 = v6437;

    // 0x1411a8673: mov r10, qword ptr [rbp - 0x128]
    r10 = v3025;

    // 0x1411a867a: sub r10, rcx
    r10 = v7086;

    // 0x1411a8682: mov r8, qword ptr [rbp - 0x130]
    r8 = v3012;

    // 0x1411a8689: sbb r8, rdi
    r8 = v7098;

    // 0x1411a868c: mov r14, qword ptr [rbp - 0x28]
    r14 = v2846;

    // 0x1411a8698: mov ebx, dword ptr [rbp - 0x44]
    rbx = t179;

    // 0x1411a869b: and bl, byte ptr [rbp - 1]
    rbx = t180;

    // 0x1411a86a4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3254;

    // 0x1411a86a8: and bl, dl
    rbx = t181;

    // 0x1411a86ad: or rdx, rax
    rdx = v7133;

    // 0x1411a86b3: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5800;

    // 0x1411a86bd: or r9, rdx
    r9 = v7156;

    // 0x1411a86cc: mov rax, qword ptr [rbp - 0xc0]
    rax = v5225;

    // 0x1411a86d5: or rax, r9
    rax = v7174;

    // 0x1411a86d8: mov r9, rax
    r9 = v7208;

    // 0x1411a86e2: add rdx, r8
    rdx = v7222;

    // 0x1411a86e5: add rax, rcx
    rax = v7084;

    // 0x1411a8705: mov rax, r14
    rax = v7108;

    // 0x1411a8722: sub rdx, rsi
    rdx = v7276;

    // 0x1411a8732: imul rcx, r11
    rcx = v7326;

    // 0x1411a8736: add rcx, rsi
    rcx = v7334;

    // 0x1411a8739: mov rax, qword ptr [rbp - 0x78]
    rax = v3314;

    // 0x1411a874d: imul rdx, qword ptr [rbp - 0x80]
    rdx = t182;

    // 0x1411a875c: add rsi, rdx
    rsi = t183;

    // 0x1411a875f: imul rsi, r11
    rsi = v7372;

    // 0x1411a876d: mov rbx, qword ptr [rbp - 0x138]
    rbx = v3038;

    // 0x1411a8774: imul r11, rbx
    r11 = t184;

    // 0x1411a8778: sub rbx, rcx
    rbx = t185;

    // 0x1411a877b: mov r13, qword ptr [rbp - 0x88]
    r13 = v2792;

    // 0x1411a8782: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4453;

    // 0x1411a8789: lea r10, [r9 + r13]
    r10 = t186;

    // 0x1411a8797: sub r8, r10
    r8 = t187;

    // 0x1411a879a: mov r15, qword ptr [rbp - 0x50]
    r15 = v4953;

    // 0x1411a879e: imul r8, r15
    r8 = t188;

    // 0x1411a87a2: sub rdx, rsi
    rdx = t189;

    // 0x1411a87af: add rdi, rdx
    rdi = t190;

    // 0x1411a87b2: imul rdi, r15
    rdi = t191;

    // 0x1411a87b6: imul r15, rbx
    r15 = t192;

    // 0x1411a87ba: sub rax, r15
    rax = t193;

    // 0x1411a87c7: add r12, rax
    r12 = t194;

    // 0x1411a87ca: mov r14, qword ptr [rbp - 0x40]
    r14 = v5173;

    // 0x1411a87d2: lea rax, [r15 + r12]
    rax = v7444;

    // 0x1411a87d6: sub rbx, rax
    rbx = t195;

    // 0x1411a87d9: add rax, rcx
    rax = t196;

    // 0x1411a87dc: sub r11, rcx
    r11 = t197;

    // 0x1411a87df: sub r11, r15
    r11 = t198;

    // 0x1411a87e2: sub r11, r12
    r11 = v7498;

    // 0x1411a87e5: mov r15, qword ptr [rbp - 0x10]
    r15 = v5518;

    // 0x1411a87ed: add rax, rbx
    rax = v7482;

    // 0x1411a87f0: sub r11, rbx
    r11 = v7506;

    // 0x1411a87f8: add r11, rax
    r11 = v7520;

    // 0x1411a87fb: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1411a880a: mov rax, qword ptr [rbp - 0x30]
    rax = v5985;

    // 0x1411a880e: sub rax, r9
    rax = t199;

    // 0x1411a8811: sub rax, r8
    rax = t200;

    // 0x1411a8814: mov rcx, rax
    rcx = v7571;

    // 0x1411a8821: add rax, rcx
    rax = t201;

    // 0x1411a8824: add r8, r10
    r8 = t202;

    // 0x1411a8831: add rcx, r8
    rcx = t203;

    // 0x1411a8834: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6083;

    // 0x1411a883f: add rcx, rax
    rcx = v7601;

    // 0x1411a8857: add rax, qword ptr [rbp - 0xe0]
    rax = t204;

    // 0x1411a8870: imul r11, qword ptr [rbp - 0x80]
    r11 = t205;

    // 0x1411a8875: sub rdx, rdi
    rdx = t206;

    // 0x1411a8882: add rax, rdx
    rax = t207;

    // 0x1411a8889: sub rdx, rax
    rdx = v7669;

    // 0x1411a8896: add rcx, rdx
    rcx = t208;

    // 0x1411a889d: sub rdx, rcx
    rdx = v7691;

    // 0x1411a88aa: add r8, rdx
    r8 = t209;

    // 0x1411a88b2: sub rdx, r8
    rdx = v7713;

    // 0x1411a88bf: add r10, rdx
    r10 = t210;

    // 0x1411a88c6: mov rdx, r11
    rdx = v7665;

    // 0x1411a88c9: add rdx, qword ptr [rbp - 0x118]
    rdx = t211;

    // 0x1411a88d0: add rdx, rsi
    rdx = t212;

    // 0x1411a88d3: add rdx, rdi
    rdx = t213;

    // 0x1411a88d6: add rdx, rax
    rdx = v7775;

    // 0x1411a88d9: add rdx, rcx
    rdx = v7783;

    // 0x1411a88dc: add rdx, r8
    rdx = v7791;

    // 0x1411a88df: add rdx, r10
    rdx = v7799;

    // 0x1411a88ec: add rax, rdx
    rax = t214;

    // 0x1411a88ef: add rax, qword ptr [rbp - 0x18]
    rax = t215;

    // 0x1411a88fa: pop rbp
    rbp = v2057;

    // 0x140455094: mov rsp, r12
    rsp = v7548;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6400;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6642;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6718;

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
    r9 = v6887;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7030;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7061;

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
    rdx = v7540;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v7915;

    // 0x1401b0888: mov rdi, rcx
    rdi = v7859;

    // 0x1401b0895: mov rdx, rcx
    rdx = v7859;

    // 0x1401b0898: imul rdx, rax
    rdx = t216;

    // 0x1401b089c: mov rbx, rdx
    rbx = v7989;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t217;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v7989;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t218;

    // 0x1401b08aa: shr rbx, cl
    rbx = t219;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t220;

    // 0x1401b08b0: imul rbx, rax
    rbx = t221;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t222;

    // 0x1401b08c1: imul rax, rbx
    rax = t223;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t224;

    // 0x1401b08d2: xor rcx, rax
    rcx = t225;

    // 0x1401b08df: imul rax, rbx
    rax = t226;

    // 0x1401b08ed: xor r8, rax
    r8 = t227;

    // 0x1401b08fa: imul rax, rbx
    rax = t228;

    // 0x1401b0905: sub r9, rax
    r9 = t229;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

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

    // 0x14046f645: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426b88e0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426b88f1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1411a7880: push rbp
    *(uint8_t*)0x7fff001fee37 = t286;
    *(uint8_t*)0x7fff001fee36 = t287;
    *(uint8_t*)0x7fff001fee35 = t288;
    *(uint8_t*)0x7fff001fee34 = t289;
    *(uint8_t*)0x7fff001fee33 = t290;
    *(uint8_t*)0x7fff001fee32 = t291;
    *(uint8_t*)0x7fff001fee31 = t292;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1411a788f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x60;
    *(uint8_t*)0x7fff001fedae = 0xb6;
    *(uint8_t*)0x7fff001fedad = 0x9f;
    *(uint8_t*)0x7fff001fedac = 0x5b;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0x2b;
    *(uint8_t*)0x7fff001feda9 = 0x41;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x1411a789b: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t314;
    *(uint8_t*)0x7fff001fed46 = t315;
    *(uint8_t*)0x7fff001fed45 = t316;
    *(uint8_t*)0x7fff001fed44 = t317;
    *(uint8_t*)0x7fff001fed43 = t318;
    *(uint8_t*)0x7fff001fed42 = t319;
    *(uint8_t*)0x7fff001fed41 = t320;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x1411a78a7: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t321;
    *(uint8_t*)0x7fff001fed36 = t322;
    *(uint8_t*)0x7fff001fed35 = t323;
    *(uint8_t*)0x7fff001fed34 = t324;
    *(uint8_t*)0x7fff001fed33 = t325;
    *(uint8_t*)0x7fff001fed32 = t326;
    *(uint8_t*)0x7fff001fed31 = t327;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1411a78b3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2831;

    // 0x1411a78e0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x10c07cab3684f76c;

    // 0x1411a7921: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v2932;

    // 0x1411a7930: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t328;
    *(uint8_t*)0x7fff001fed9e = t329;
    *(uint8_t*)0x7fff001fed9d = t330;
    *(uint8_t*)0x7fff001fed9c = t331;
    *(uint8_t*)0x7fff001fed9b = t332;
    *(uint8_t*)0x7fff001fed9a = t333;
    *(uint8_t*)0x7fff001fed99 = t334;
    *(uint64_t*)0x7fff001fed98 = v2945;

    // 0x1411a793f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2958;

    // 0x1411a794e: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v2971;

    // 0x1411a795d: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t342;
    *(uint8_t*)0x7fff001fed3e = t343;
    *(uint8_t*)0x7fff001fed3d = t344;
    *(uint8_t*)0x7fff001fed3c = t345;
    *(uint8_t*)0x7fff001fed3b = t346;
    *(uint8_t*)0x7fff001fed3a = t347;
    *(uint8_t*)0x7fff001fed39 = t348;
    *(uint64_t*)0x7fff001fed38 = v2984;

    // 0x1411a7967: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1411a797d: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3012;

    // 0x1411a798b: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3025;

    // 0x1411a7999: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t349;
    *(uint8_t*)0x7fff001fecfe = t350;
    *(uint8_t*)0x7fff001fecfd = t351;
    *(uint8_t*)0x7fff001fecfc = t352;
    *(uint8_t*)0x7fff001fecfb = t353;
    *(uint8_t*)0x7fff001fecfa = t354;
    *(uint8_t*)0x7fff001fecf9 = t355;
    *(uint64_t*)0x7fff001fecf8 = v3038;

    // 0x1411a79bb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3069;

    // 0x1411a79fa: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3133;

    // 0x1411a7a35: mov qword ptr [rdx + rcx], r11
    *(uint64_t*)0x7fff001fece0 = v3133;

    // 0x1411a7a66: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9e2af3e46c164d7e;

    // 0x1411a7a7a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe29b2959adef337e;

    // 0x1411a7a8e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe29b2959adef337d;

    // 0x1411a7a94: mov byte ptr [rbp - 3], cl
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1411a7b4e: movdqu xmmword ptr [rdx + r9], xmm0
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

    // 0x1411a7b89: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3551;

    // 0x1411a7ba2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3564;

    // 0x1411a7bad: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3598;

    // 0x1411a7bb6: cmp r9d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411a7bd3: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3659;

    // 0x1411a7bdc: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411a7c11: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xf0;
    *(uint64_t*)0x7fff001fedb8 = v3314;

    // 0x1411a7c32: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3796;

    // 0x1411a7c8b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3780;

    // 0x1411a7cd6: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x6a;
    *(uint8_t*)0x7fff001fee0e = 0x81;
    *(uint8_t*)0x7fff001fee0d = 0xc5;
    *(uint8_t*)0x7fff001fee0c = 0xad;
    *(uint8_t*)0x7fff001fee0b = 0xf2;
    *(uint8_t*)0x7fff001fee0a = 0xaf;
    *(uint8_t*)0x7fff001fee09 = 0xc3;
    *(uint64_t*)0x7fff001fee08 = v2846;

    // 0x1411a7d4c: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4125;

    // 0x1411a7e20: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3254;

    // 0x1411a7e2c: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4393;

    // 0x1411a7e42: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4410;

    // 0x1411a7e5c: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t356;
    *(uint8_t*)0x7fff001fed4e = t357;
    *(uint8_t*)0x7fff001fed4d = t358;
    *(uint8_t*)0x7fff001fed4c = t359;
    *(uint8_t*)0x7fff001fed4b = t360;
    *(uint8_t*)0x7fff001fed4a = t361;
    *(uint8_t*)0x7fff001fed49 = t362;
    *(uint64_t*)0x7fff001fed48 = v4453;

    // 0x1411a7eb0: cmp r13, rcx
    *(bytes<0>*)<sym> = t363;

    // 0x1411a7ebb: and ecx, r10d
    *(bytes<0>*)<sym> = t364;

    // 0x1411a7ec1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t365;
    *(uint8_t*)0x7fff001fedb6 = t366;
    *(uint8_t*)0x7fff001fedb5 = t367;
    *(uint8_t*)0x7fff001fedb4 = t368;
    *(uint8_t*)0x7fff001fedb3 = t369;
    *(uint8_t*)0x7fff001fedb2 = t370;
    *(uint8_t*)0x7fff001fedb1 = t371;
    *(uint64_t*)0x7fff001fedb0 = v4568;

    // 0x1411a7f86: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4798;

    // 0x1411a7fd5: cmp r13, rcx
    *(bytes<0>*)<sym> = t372;

    // 0x1411a8001: movzx ecx, bl
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x1411a8004: and r10d, ecx
    *(bytes<0>*)<sym> = t375;

    // 0x1411a8007: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t376;
    *(uint8_t*)0x7fff001fede6 = t377;
    *(uint8_t*)0x7fff001fede5 = t378;
    *(uint8_t*)0x7fff001fede4 = t379;
    *(uint8_t*)0x7fff001fede3 = t380;
    *(uint8_t*)0x7fff001fede2 = t381;
    *(uint8_t*)0x7fff001fede1 = t382;
    *(uint64_t*)0x7fff001fede0 = v4953;

    // 0x1411a8015: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t383;
    *(uint8_t*)0x7fff001fed56 = t384;
    *(uint8_t*)0x7fff001fed55 = t385;
    *(uint8_t*)0x7fff001fed54 = t386;
    *(uint8_t*)0x7fff001fed53 = t387;
    *(uint8_t*)0x7fff001fed52 = t388;
    *(uint8_t*)0x7fff001fed51 = t389;
    *(uint64_t*)0x7fff001fed50 = v4982;

    // 0x1411a80b1: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5173;

    // 0x1411a80b9: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5186;

    // 0x1411a80cd: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x15a9fa413717b45f;

    // 0x1411a80d7: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5225;

    // 0x1411a811a: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbefd6dd5735751df;

    // 0x1411a812c: mov byte ptr [rbp - 2], r12b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1411a8181: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1eadf8b7fe47cc32;

    // 0x1411a8188: mov dword ptr [rbp - 0x48], r8d
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1411a81db: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5518;

    // 0x1411a826e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5685;

    // 0x1411a8283: cmp r9, rax
    *(bytes<0>*)<sym> = t390;

    // 0x1411a828a: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = t391;
    *(uint8_t*)0x7fff001fee2f = t391;

    // 0x1411a82c9: cmp r9, rax
    *(bytes<0>*)<sym> = t392;

    // 0x1411a82d2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5800;

    // 0x1411a830c: mov qword ptr [rcx + r14], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v5857;

    // 0x1411a8317: mov r14d, r12d
    *(bytes<0>*)<sym> = t393;

    // 0x1411a832f: cmp r9, rax
    *(bytes<0>*)<sym> = t394;

    // 0x1411a8335: mov esi, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x1411a8337: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = t396;
    *(uint32_t*)0x7fff001fedec = t395;

    // 0x1411a8369: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t397;
    *(uint8_t*)0x7fff001fee06 = t398;
    *(uint8_t*)0x7fff001fee05 = t399;
    *(uint8_t*)0x7fff001fee04 = t400;
    *(uint8_t*)0x7fff001fee03 = t401;
    *(uint8_t*)0x7fff001fee02 = t402;
    *(uint8_t*)0x7fff001fee01 = t403;
    *(uint64_t*)0x7fff001fee00 = v5985;

    // 0x1411a83d9: cmp eax, 0x11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411a83f6: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1411a84a5: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t404;
    *(uint8_t*)0x7fff001fee1e = t405;
    *(uint8_t*)0x7fff001fee1d = t406;
    *(uint8_t*)0x7fff001fee1c = t407;
    *(uint8_t*)0x7fff001fee1b = t408;
    *(uint8_t*)0x7fff001fee1a = t409;
    *(uint8_t*)0x7fff001fee19 = t410;
    *(uint64_t*)0x7fff001fee18 = v6418;

    // 0x1411a84b0: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fee47 = t404;
    *(uint8_t*)0x7fff001fee46 = t405;
    *(uint8_t*)0x7fff001fee45 = t406;
    *(uint8_t*)0x7fff001fee44 = t407;
    *(uint8_t*)0x7fff001fee43 = t408;
    *(uint8_t*)0x7fff001fee42 = t409;
    *(uint8_t*)0x7fff001fee41 = t410;
    *(uint64_t*)0x7fff001fee40 = v6418;

    // 0x1411a84b3: mov qword ptr [r14 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t411;
    *(uint8_t*)0x7fff001fee4e = t412;
    *(uint8_t*)0x7fff001fee4d = t413;
    *(uint8_t*)0x7fff001fee4c = t414;
    *(uint8_t*)0x7fff001fee4b = t415;
    *(uint8_t*)0x7fff001fee4a = t416;
    *(uint8_t*)0x7fff001fee49 = t417;
    *(uint64_t*)0x7fff001fee48 = v6400;

    // 0x1411a8538: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6083;

    // 0x1411a8546: mov qword ptr [r14 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t418;
    *(uint8_t*)0x7fff001fee76 = t419;
    *(uint8_t*)0x7fff001fee75 = t420;
    *(uint8_t*)0x7fff001fee74 = t421;
    *(uint8_t*)0x7fff001fee73 = t422;
    *(uint8_t*)0x7fff001fee72 = t423;
    *(uint8_t*)0x7fff001fee71 = t424;
    *(uint64_t*)0x7fff001fee70 = v6642;

    // 0x1411a8577: mov qword ptr [r14 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t425;
    *(uint8_t*)0x7fff001fee8e = t426;
    *(uint8_t*)0x7fff001fee8d = t427;
    *(uint8_t*)0x7fff001fee8c = t428;
    *(uint8_t*)0x7fff001fee8b = t429;
    *(uint8_t*)0x7fff001fee8a = t430;
    *(uint8_t*)0x7fff001fee89 = t431;
    *(uint64_t*)0x7fff001fee88 = v6718;

    // 0x1411a858f: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0xfffffffff8000001;

    // 0x1411a85a0: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6748;

    // 0x1411a85df: mov qword ptr [r14 + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t432;
    *(uint8_t*)0x7fff001fef2e = t433;
    *(uint8_t*)0x7fff001fef2d = t434;
    *(uint8_t*)0x7fff001fef2c = t435;
    *(uint8_t*)0x7fff001fef2b = t436;
    *(uint8_t*)0x7fff001fef2a = t437;
    *(uint8_t*)0x7fff001fef29 = t438;
    *(uint64_t*)0x7fff001fef28 = v6887;

    // 0x1411a8631: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6682;

    // 0x1411a863c: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7030;

    // 0x1411a865f: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t439;
    *(uint8_t*)0x7fff001fef3e = t440;
    *(uint8_t*)0x7fff001fef3d = t441;
    *(uint8_t*)0x7fff001fef3c = t442;
    *(uint8_t*)0x7fff001fef3b = t443;
    *(uint8_t*)0x7fff001fef3a = t444;
    *(uint8_t*)0x7fff001fef39 = t445;
    *(uint64_t*)0x7fff001fef38 = v7061;

    // 0x1411a8698: mov ebx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = t395;

    // 0x1411a86eb: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7234;

    // 0x1411a86f3: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7242;

    // 0x1411a8802: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t446;
    *(uint8_t*)0x7fff001fefb6 = t447;
    *(uint8_t*)0x7fff001fefb5 = t448;
    *(uint8_t*)0x7fff001fefb4 = t449;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
    *(uint64_t*)0x7fff001fefb0 = v7540;

    // 0x1411a8842: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t453;
    *(uint8_t*)0x7fff001fefde = t454;
    *(uint8_t*)0x7fff001fefdd = t455;
    *(uint8_t*)0x7fff001fefdc = t456;
    *(uint8_t*)0x7fff001fefdb = t457;
    *(uint8_t*)0x7fff001fefda = t458;
    *(uint8_t*)0x7fff001fefd9 = t459;
    *(uint64_t*)0x7fff001fefd8 = v7615;

    // 0x1411a885e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t460;
    *(uint8_t*)0x7fff001fefe6 = t461;
    *(uint8_t*)0x7fff001fefe5 = t462;
    *(uint8_t*)0x7fff001fefe4 = t463;
    *(uint8_t*)0x7fff001fefe3 = t464;
    *(uint8_t*)0x7fff001fefe2 = t465;
    *(uint8_t*)0x7fff001fefe1 = t466;
    *(uint64_t*)0x7fff001fefe0 = v7644;

    // 0x140455097: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x50;
    *(uint64_t*)0x7fff001fee38 = 0x14045509c;

    // 0x1404550a4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x50;
    *(uint64_t*)0x7fff001feff8 = 0x1404550a8;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t467;
    *(uint8_t*)0x7fff001feff6 = t468;
    *(uint8_t*)0x7fff001feff5 = t469;
    *(uint8_t*)0x7fff001feff4 = t470;
    *(uint8_t*)0x7fff001feff3 = t471;
    *(uint8_t*)0x7fff001feff2 = t472;
    *(uint8_t*)0x7fff001feff1 = t473;
    *(uint64_t*)0x7fff001feff0 = v7879;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t474;
    *(uint8_t*)0x7fff001fefee = t475;
    *(uint8_t*)0x7fff001fefed = t476;
    *(uint8_t*)0x7fff001fefec = t477;
    *(uint8_t*)0x7fff001fefeb = t478;
    *(uint8_t*)0x7fff001fefea = t479;
    *(uint8_t*)0x7fff001fefe9 = t480;
    *(uint64_t*)0x7fff001fefe8 = v7911;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t481;
    *(uint8_t*)0x7fff001fefe6 = t482;
    *(uint8_t*)0x7fff001fefe5 = t483;
    *(uint8_t*)0x7fff001fefe4 = t484;
    *(uint8_t*)0x7fff001fefe3 = t485;
    *(uint8_t*)0x7fff001fefe2 = t486;
    *(uint8_t*)0x7fff001fefe1 = t487;
    *(uint64_t*)0x7fff001fefe0 = v7909;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0x9;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b090d;

    // 0x8f704458a60cdb32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;
```
