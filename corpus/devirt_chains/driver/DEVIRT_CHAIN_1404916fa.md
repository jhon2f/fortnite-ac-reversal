# Devirtualized pseudocode — chain driver_1404916fa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404916fa` |
| seed | `0x26e17db4cd71428b` |
| insns_emulated | `3880` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x843e786b4621793a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 934 |
| raw mem_writes | 6901 |
| stmts after lifting | 2253 |
| constant-only writes before fold | 959 |
| constant-only writes after fold  | 959 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 507 |
| CSE duplicate RHS avoided | 85 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xbff089a1567d96c0
   rcx = 0x93b7a3109dc41474
   rdx = 0x843e786b46216318
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x843e786b4621793c
```

## CSE common sub-expressions

```
    t1 = (v3652 - v2919)
    t2 = (v4081 ^ v4077)
    t3 = (v4083 * v4077)
    t4 = (v4094 >> 0x3c)
    t5 = (v4120 >> 0x38)
    t6 = zext<?>(v4131)
    t7 = (v4124 >> (zext<64>(extract<7:0>(v4096)) & 0x3f))
    t8 = (v4134 ^ v4090)
    t9 = (v4141 * v4077)
   t10 = (v4154 ^ v4152)
   t11 = (v4156 * v4152)
   t12 = (v4167 >> 0x3c)
   t13 = (v4187 >> 0x38)
   t14 = zext<?>(v4198)
   t15 = (v4191 >> (zext<64>(extract<7:0>(v4169)) & 0x3f))
   t16 = (v4201 ^ v4163)
   t17 = (v4208 * v4152)
   t18 = (v4215 ^ v4148)
   t19 = (v4226 + v4219)
   t20 = (v4238 ^ v4236)
   t21 = (v4240 * v4236)
   t22 = (v4251 >> 0x3c)
   t23 = (v4260 >> 0x38)
   t24 = zext<?>(v4271)
   t25 = (v4264 >> (zext<64>(extract<7:0>(v4253)) & 0x3f))
   t26 = (v4274 ^ v4247)
   t27 = (v4281 * v4236)
   t28 = (v4288 ^ v4148)
   t29 = (v4299 ^ v4292)
   t30 = (v4310 ^ v4308)
   t31 = (v4312 * v4308)
   t32 = (v4323 >> 0x3c)
   t33 = (v4332 >> 0x38)
   t34 = zext<?>(v4343)
   t35 = (v4336 >> (zext<64>(extract<7:0>(v4325)) & 0x3f))
   t36 = (v4346 ^ v4319)
   t37 = (v4353 * v4308)
   t38 = (v4360 ^ v4148)
   t39 = (v4371 ^ v4364)
   t40 = (v4373 | v4301)
   t41 = concat(0x0, ((v4392 == 1) ? 0x1 : 0x0))
   t42 = (v4398 ^ v4396)
   t43 = (v4400 * v4396)
   t44 = (v4411 >> 0x3c)
   t45 = (v4420 >> 0x38)
   t46 = zext<?>(v4431)
   t47 = (v4424 >> (zext<64>(extract<7:0>(v4413)) & 0x3f))
   t48 = (v4434 ^ v4407)
   t49 = (v4441 * v4396)
   t50 = (v4448 ^ v4148)
   t51 = concat(0x0, ((v4474 == 1) ? 0x1 : 0x0))
   t52 = (v4484 ^ v4480)
   t53 = (v4486 * v4480)
   t54 = (v4497 >> 0x3c)
   t55 = (v4523 >> 0x1e)
   t56 = zext<?>(v4534)
   t57 = (v4527 >> (zext<64>(extract<7:0>(v4499)) & 0x3f))
   t58 = zext<?>(v4544)
   t59 = (v4537 ^ v4493)
   t60 = (v4563 * v4480)
   t61 = (v4576 ^ v4574)
   t62 = (v4578 * v4574)
   t63 = (v4589 >> 0x3c)
   t64 = (v4598 >> 0x1e)
   t65 = zext<?>(v4609)
   t66 = (v4602 >> (zext<64>(extract<7:0>(v4591)) & 0x3f))
   t67 = (v4612 ^ v4585)
   t68 = (v4619 * v4574)
   t69 = (v4626 ^ v4570)
   t70 = (v4637 ^ v4630)
   t71 = (v4648 ^ v4646)
   t72 = (v4650 * v4646)
   t73 = (v4661 >> 0x3c)
   t74 = (v4670 >> 0x1e)
   t75 = zext<?>(v4681)
   t76 = (v4674 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
   t77 = (v4684 ^ v4657)
   t78 = (v4691 * v4646)
   t79 = (v4698 ^ v4570)
   t80 = (v4709 ^ v4702)
   t81 = (v4228 * v4545)
   t82 = (v4742 - v4718)
   t83 = (v4711 | v4639)
   t84 = concat(extract<63:8>(v4545), ((v4761 == 1) ? 0x1 : 0x0))
   t85 = (v4767 ^ v4765)
   t86 = (v4769 * v4765)
   t87 = (v4780 >> 0x3c)
   t88 = (v4789 >> 0x1e)
   t89 = zext<?>(v4800)
   t90 = (v4793 >> (zext<64>(extract<7:0>(v4782)) & 0x3f))
   t91 = (v4803 ^ v4776)
   t92 = (v4810 * v4765)
   t93 = concat(0x0, (0x1 & ((v4761 == 1) ? 0x1 : 0x0)))
   t94 = (v4817 ^ v4570)
   t95 = concat(0x0, ((v4843 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4850)
   t97 = zext<?>(v4853)
   t98 = (v4874 ^ v4872)
   t99 = (v4876 * v4872)
  t100 = (v4887 >> 0x3c)
  t101 = (v4896 >> 0x1e)
  t102 = zext<?>(v4909)
  t103 = (v4902 >> (zext<64>(extract<7:0>(v4889)) & 0x3f))
  t104 = (v4912 ^ v4898)
  t105 = (v4919 * v4872)
  t106 = (v4926 ^ v4570)
  t107 = (v4752 + v4718)
  t108 = (v4930 - v4937)
  t109 = (v4953 + v4945)
  t110 = (v4967 ^ v4963)
  t111 = (v4969 * v4963)
  t112 = (v4980 >> 0x3c)
  t113 = (v5017 >> 0x1e)
  t114 = zext<?>(v5028)
  t115 = (v5021 >> (zext<64>(extract<7:0>(v4982)) & 0x3f))
  t116 = (v4955 * v4854)
  t117 = (v5038 + v4937)
  t118 = (v5031 ^ v4976)
  t119 = (v5050 * v4963)
  t120 = (v5063 ^ v5061)
  t121 = (v5067 * v5061)
  t122 = (v5078 >> 0x3c)
  t123 = (v5087 >> 0x1e)
  t124 = zext<?>(v5098)
  t125 = (v5091 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
  t126 = (v5101 ^ v5074)
  t127 = (v5108 * v5061)
  t128 = (v5115 ^ v5057)
  t129 = (v5126 ^ v5119)
  t130 = (v5137 ^ v5135)
  t131 = (v5139 * v5135)
  t132 = (v5150 >> 0x3c)
  t133 = (v5159 >> 0x1e)
  t134 = zext<?>(v5170)
  t135 = (v5163 >> (zext<64>(extract<7:0>(v5152)) & 0x3f))
  t136 = (v5173 ^ v5146)
  t137 = (v5180 * v5135)
  t138 = (v5187 ^ v5057)
  t139 = (v5198 ^ v5191)
  t140 = (v5218 - v5042)
  t141 = (v5200 | v5128)
  t142 = concat(extract<63:8>(v5128), ((v5261 == 1) ? 0x1 : 0x0))
  t143 = (v5267 ^ v5265)
  t144 = (v5269 * v5265)
  t145 = (v5280 >> 0x3c)
  t146 = (v5289 >> 0x1e)
  t147 = zext<?>(v5300)
  t148 = (v5293 >> (zext<64>(extract<7:0>(v5282)) & 0x3f))
  t149 = concat(extract<63:8>(v5128), (((v5261 == 1) ? 0x1 : 0x0) & 0x1))
  t150 = (v5303 ^ v5276)
  t151 = (v5334 * v5265)
  t152 = (v5341 ^ v5057)
  t153 = concat(0x0, ((v5367 == 1) ? 0x1 : 0x0))
  t154 = (v5375 ^ v5373)
  t155 = (v5377 * v5373)
  t156 = (v5388 >> 0x3c)
  t157 = (v5397 >> 0x1e)
  t158 = zext<?>(v5408)
  t159 = (v5401 >> (zext<64>(extract<7:0>(v5390)) & 0x3f))
  t160 = zext<?>(v5419)
  t161 = zext<?>(v5422)
  t162 = (v5411 ^ v5384)
  t163 = (v5443 * v5373)
  t164 = (v5450 ^ v5057)
  t165 = (v5472 - v5042)
  t166 = (v5474 - v5241)
  t167 = (v5490 + v5482)
  t168 = (v5502 ^ v5500)
  t169 = (v5504 * v5500)
  t170 = (v5515 >> 0x3c)
  t171 = (v5543 >> 0x20)
  t172 = zext<?>(v5554)
  t173 = (v5547 >> (zext<64>(extract<7:0>(v5517)) & 0x3f))
  t174 = (v5557 ^ v5511)
  t175 = (v5573 ^ v5571)
  t176 = (v5575 * v5571)
  t177 = (v5586 >> 0x3c)
  t178 = (v5595 >> 0x20)
  t179 = zext<?>(v5606)
  t180 = (v5599 >> (zext<64>(extract<7:0>(v5588)) & 0x3f))
  t181 = (v5564 * v5500)
  t182 = (v5609 ^ v5582)
  t183 = (v5620 * v5571)
  t184 = (v5627 ^ v5616)
  t185 = (v5640 ^ v5638)
  t186 = (v5644 * v5638)
  t187 = (v5655 >> 0x3c)
  t188 = (v5664 >> 0x20)
  t189 = zext<?>(v5675)
  t190 = (v5668 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
  t191 = (v5685 ^ v5631)
  t192 = (v5678 ^ v5651)
  t193 = (v5694 * v5638)
  t194 = (v5701 ^ v5616)
  t195 = (v5712 ^ v5705)
  t196 = (v5492 * v5430)
  t197 = (v5736 + v5721)
  t198 = (v5738 + v5042)
  t199 = (v5748 - v5740)
  t200 = (v5714 | v5687)
  t201 = concat(extract<63:8>(v5631), ((v5780 == 1) ? 0x1 : 0x0))
  t202 = (v5786 ^ v5784)
  t203 = (v5788 * v5784)
  t204 = (v5799 >> 0x3c)
  t205 = (v5808 >> 0x20)
  t206 = zext<?>(v5819)
  t207 = (v5812 >> (zext<64>(extract<7:0>(v5801)) & 0x3f))
  t208 = concat(extract<63:8>(v5631), (((v5780 == 1) ? 0x1 : 0x0) & 0x1))
  t209 = (v5822 ^ v5795)
  t210 = (v5836 * v5784)
  t211 = (v5843 ^ v5616)
  t212 = concat(0x0, ((v5869 == 1) ? 0x1 : 0x0))
  t213 = (v5642 ^ v5875)
  t214 = (v5877 * v5875)
  t215 = (v5888 >> 0x3c)
  t216 = (v5897 >> 0x20)
  t217 = zext<?>(v5908)
  t218 = (v5901 >> (zext<64>(extract<7:0>(v5890)) & 0x3f))
  t219 = zext<?>(v5919)
  t220 = zext<?>(v5922)
  t221 = (v5911 ^ v5884)
  t222 = (v5930 * v5875)
  t223 = (v5937 ^ v5616)
  t224 = (v5959 - v5042)
  t225 = (v5961 - v5241)
  t226 = (v5969 - v5721)
  t227 = (v5977 - v5771)
  t228 = (v5993 + v5985)
  t229 = (v5740 + v2805)
  t230 = (v6003 + v5771)
  t231 = (v5995 * v5923)
  t232 = (v6011 + v6023)
  t233 = (v6025 + v6019)
  t234 = (v6052 | v4724)
  t235 = (v6054 | v4545)
  t236 = (v6093 + v6131)
  t237 = (v6135 * v6133)
  t238 = (v6141 | v6143)
  t239 = (v6152 + v6093)
  t240 = (v6154 - v6137)
  t241 = (v6162 * v6145)
  t242 = (v6193 >> 0x1c)
  t243 = (v6093 + v6195)
  t244 = (v6202 - v6137)
  t245 = (v6204 - v6170)
  t246 = (v6133 - v6137)
  t247 = (v6220 - v6170)
  t248 = (v6137 + v6111)
  t249 = (v6236 + v6170)
  t250 = (v6228 - v6254)
  t251 = (v6244 + v6254)
  t252 = (v6258 * v5923)
  t253 = (v6266 + v6274)
  t254 = (v5923 | v6252)
  t255 = (v6195 - v6191)
  t256 = (v6341 * v6317)
  t257 = (v6349 + v6191)
  t258 = zext<?>(v6372)
  t259 = (v6373 + v6382)
  t260 = (v6382 + v6398)
  t261 = (v6124 | v6143)
  t262 = (v6415 | v5423)
  t263 = (v6400 * v6417)
  t264 = (v6390 - v6424)
  t265 = (v6424 + v6299)
  t266 = (v6444 + v6436)
  t267 = (v6428 * v6317)
  t268 = (v6446 + v6454)
  t269 = (v6468 * v6417)
  t270 = (v6480 - v6488)
  t271 = (v6488 + v6103)
  t272 = (v6492 * v6317)
  t273 = (v6500 + v6508)
  t274 = (v6549 | v6317)
  t275 = (v6541 * v6551)
  t276 = (v6558 + v3594)
  t277 = zext<?>(v6583)
  t278 = zext<?>(v6586)
  t279 = (v6587 << 0x9)
  t280 = zext<?>(v6601)
  t281 = (v6602 << 0x9)
  t282 = (v6609 | v6594)
  t283 = (v6625 & v6627)
  t284 = (v6627 >> 0x27)
  t285 = (v6623 >> 0x1)
  t286 = zext<?>(v6650)
  t287 = zext<?>(v6653)
  t288 = zext<?>(v6661)
  t289 = (v6662 << 0x27)
  t290 = (v6629 | v6670)
  t291 = (v6684 - v6677)
  t292 = (v6694 * v6686)
  t293 = (v6700 - v6677)
  t294 = (v6677 + v6696)
  t295 = (v6702 - v6696)
  t296 = (v6686 - v6696)
  t297 = (v6718 * v6054)
  t298 = (v6710 + v6734)
  t299 = (v6726 - v6734)
  t300 = (v6145 | v6317)
  t301 = (v6746 * v6754)
  t302 = (v6761 + v6738)
  t303 = (v6786 - v6788)
  t304 = (v6790 * v6551)
  t305 = (v6802 - v6398)
  t306 = (v6804 * v6551)
  t307 = (v6812 + v6398)
  t308 = (v6855 * v6857)
  t309 = (v6857 + v6837)
  t310 = (v6408 * v6863)
  t311 = (v6859 + v6837)
  t312 = (v6875 - v6871)
  t313 = (v6883 * v5423)
  t314 = (v6863 - v6871)
  t315 = (v6895 - v6891)
  t316 = (v6871 + v6847)
  t317 = (v6911 + v6891)
  t318 = (v6903 * v6317)
  t319 = (v6919 + v6927)
  t320 = (v6798 + v6788)
  t321 = (v6788 + v6837)
  t322 = (v6947 * v6417)
  t323 = (v6963 & v6959)
  t324 = (v6965 + v6965)
  t325 = (v6959 + v6784)
  t326 = (v6980 - v6972)
  t327 = (v7000 & v6998)
  t328 = (v6988 & v6998)
  t329 = (v6990 & v6998)
  t330 = (v7023 >> 0x25)
  t331 = (v6961 >> 0x24)
  t332 = zext<?>(v7039)
  t333 = concat(0x0, (((~(v7056) & ~(v7060)) == 1) ? 0x1 : 0x0))
  t334 = zext<?>(v7064)
  t335 = zext<?>(v7206)
  t336 = zext<?>(v7215)
  t337 = (v7016 + v6837)
  t338 = zext<?>(v7232)
  t339 = (v7233 << 0x25)
  t340 = (v7224 + v7241)
  t341 = (v7248 - v6955)
  t342 = (v7256 * v6317)
  t343 = (v6955 + v6847)
  t344 = (v7268 + v7264)
  t345 = (v7297 + v7295)
  t346 = (v7307 - v7299)
  t347 = (v7319 + v7317)
  t348 = (v7309 * v7329)
  t349 = (v7321 + v7331)
  t350 = (v7356 + v5941)
  t351 = (v7383 * v7385)
  t352 = (v7391 * v7385)
  t353 = (v7397 + v7393)
  t354 = (v7399 * v6054)
  t355 = (v7393 - v7407)
  t356 = (v7419 + v7411)
  t357 = (v7411 - v7429)
  t358 = (v7441 + v7433)
  t359 = (v7443 * v5423)
  t360 = (v7433 - v7451)
  t361 = (v7463 + v7455)
  t362 = (v7455 - v7473)
  t363 = (v7477 + v7485)
  t364 = (v7487 + 0x44453)
  t365 = (v7495 * v7329)
  t366 = (v7387 + v2954)
  t367 = (v7507 + v7407)
  t368 = (v7515 + v7429)
  t369 = (v7523 + v7451)
  t370 = (v7531 + v7473)
  t371 = (v7539 + v7503)
  t372 = (v7555 + v7547)
  t373 = (v7557 + v7082)
  t374 = (v7713 * v7711)
  t375 = (v7719 >> 0x20)
  t376 = (v7728 >> 0x3c)
  t377 = (v7721 >> (zext<64>(extract<7:0>(v7730)) & 0x3f))
  t378 = (v7737 ^ v7715)
  t379 = (v7744 * v7711)
  t380 = (v7751 ^ v7655)
  t381 = (v7709 << 0x1c)
  t382 = (v7762 | v7605)
  t383 = concat(extract<63:8>(v7649), 0x0)
  t384 = (v7780 * v7755)
  t385 = (v7786 ^ v7655)
  t386 = (v7788 ^ v7782)
  t387 = (v7802 * v7755)
  t388 = (v7808 - v7804)
  t389 = extract<63:56>(v2048)
  t390 = extract<55:48>(v2048)
  t391 = extract<47:40>(v2048)
  t392 = extract<39:32>(v2048)
  t393 = extract<31:24>(v2048)
  t394 = extract<23:16>(v2048)
  t395 = extract<15:8>(v2048)
  t396 = extract<63:56>(v2050)
  t397 = extract<55:48>(v2050)
  t398 = extract<47:40>(v2050)
  t399 = extract<39:32>(v2050)
  t400 = extract<31:24>(v2050)
  t401 = extract<23:16>(v2050)
  t402 = extract<15:8>(v2050)
  t403 = extract<63:56>(v2054)
  t404 = extract<55:48>(v2054)
  t405 = extract<47:40>(v2054)
  t406 = extract<39:32>(v2054)
  t407 = extract<31:24>(v2054)
  t408 = extract<23:16>(v2054)
  t409 = extract<15:8>(v2054)
  t410 = extract<63:56>(v2058)
  t411 = extract<55:48>(v2058)
  t412 = extract<47:40>(v2058)
  t413 = extract<39:32>(v2058)
  t414 = extract<31:24>(v2058)
  t415 = extract<23:16>(v2058)
  t416 = extract<15:8>(v2058)
  t417 = extract<63:56>(v2056)
  t418 = extract<55:48>(v2056)
  t419 = extract<47:40>(v2056)
  t420 = extract<39:32>(v2056)
  t421 = extract<31:24>(v2056)
  t422 = extract<23:16>(v2056)
  t423 = extract<15:8>(v2056)
  t424 = extract<63:56>(v2051)
  t425 = extract<55:48>(v2051)
  t426 = extract<47:40>(v2051)
  t427 = extract<39:32>(v2051)
  t428 = extract<31:24>(v2051)
  t429 = extract<23:16>(v2051)
  t430 = extract<15:8>(v2051)
  t431 = extract<63:56>(v2053)
  t432 = extract<55:48>(v2053)
  t433 = extract<47:40>(v2053)
  t434 = extract<39:32>(v2053)
  t435 = extract<31:24>(v2053)
  t436 = extract<23:16>(v2053)
  t437 = extract<15:8>(v2053)
  t438 = extract<63:56>(v2055)
  t439 = extract<55:48>(v2055)
  t440 = extract<47:40>(v2055)
  t441 = extract<39:32>(v2055)
  t442 = extract<31:24>(v2055)
  t443 = extract<23:16>(v2055)
  t444 = extract<15:8>(v2055)
  t445 = extract<63:56>(v2057)
  t446 = extract<55:48>(v2057)
  t447 = extract<47:40>(v2057)
  t448 = extract<39:32>(v2057)
  t449 = extract<31:24>(v2057)
  t450 = extract<23:16>(v2057)
  t451 = extract<15:8>(v2057)
  t452 = extract<63:56>(v2403)
  t453 = extract<55:48>(v2403)
  t454 = extract<47:40>(v2403)
  t455 = extract<39:32>(v2403)
  t456 = extract<31:24>(v2403)
  t457 = extract<23:16>(v2403)
  t458 = extract<15:8>(v2403)
  t459 = extract<63:56>(v2059)
  t460 = extract<55:48>(v2059)
  t461 = extract<47:40>(v2059)
  t462 = extract<39:32>(v2059)
  t463 = extract<31:24>(v2059)
  t464 = extract<23:16>(v2059)
  t465 = extract<15:8>(v2059)
  t466 = extract<63:56>(v2049)
  t467 = extract<55:48>(v2049)
  t468 = extract<47:40>(v2049)
  t469 = extract<39:32>(v2049)
  t470 = extract<31:24>(v2049)
  t471 = extract<23:16>(v2049)
  t472 = extract<15:8>(v2049)
  t473 = extract<63:56>(v2818)
  t474 = extract<55:48>(v2818)
  t475 = extract<47:40>(v2818)
  t476 = extract<39:32>(v2818)
  t477 = extract<31:24>(v2818)
  t478 = extract<23:16>(v2818)
  t479 = extract<15:8>(v2818)
  t480 = extract<63:56>(v2831)
  t481 = extract<55:48>(v2831)
  t482 = extract<47:40>(v2831)
  t483 = extract<39:32>(v2831)
  t484 = extract<31:24>(v2831)
  t485 = extract<23:16>(v2831)
  t486 = extract<15:8>(v2831)
  t487 = extract<63:56>(v2941)
  t488 = extract<55:48>(v2941)
  t489 = extract<47:40>(v2941)
  t490 = extract<39:32>(v2941)
  t491 = extract<31:24>(v2941)
  t492 = extract<23:16>(v2941)
  t493 = extract<15:8>(v2941)
  t494 = extract<63:56>(v2967)
  t495 = extract<55:48>(v2967)
  t496 = extract<47:40>(v2967)
  t497 = extract<39:32>(v2967)
  t498 = extract<31:24>(v2967)
  t499 = extract<23:16>(v2967)
  t500 = extract<15:8>(v2967)
  t501 = extract<63:56>(v2993)
  t502 = extract<55:48>(v2993)
  t503 = extract<47:40>(v2993)
  t504 = extract<39:32>(v2993)
  t505 = extract<31:24>(v2993)
  t506 = extract<23:16>(v2993)
  t507 = extract<15:8>(v2993)
  t508 = extract<63:56>(v3006)
  t509 = extract<55:48>(v3006)
  t510 = extract<47:40>(v3006)
  t511 = extract<39:32>(v3006)
  t512 = extract<31:24>(v3006)
  t513 = extract<23:16>(v3006)
  t514 = extract<15:8>(v3006)
  t515 = extract<63:56>(v3019)
  t516 = extract<55:48>(v3019)
  t517 = extract<47:40>(v3019)
  t518 = extract<39:32>(v3019)
  t519 = extract<31:24>(v3019)
  t520 = extract<23:16>(v3019)
  t521 = extract<15:8>(v3019)
  t522 = extract<63:56>(v3032)
  t523 = extract<55:48>(v3032)
  t524 = extract<47:40>(v3032)
  t525 = extract<39:32>(v3032)
  t526 = extract<31:24>(v3032)
  t527 = extract<23:16>(v3032)
  t528 = extract<15:8>(v3032)
  t529 = extract<63:56>(v3045)
  t530 = extract<55:48>(v3045)
  t531 = extract<47:40>(v3045)
  t532 = extract<39:32>(v3045)
  t533 = extract<31:24>(v3045)
  t534 = extract<23:16>(v3045)
  t535 = extract<15:8>(v3045)
  t536 = extract<63:56>(v3058)
  t537 = extract<55:48>(v3058)
  t538 = extract<47:40>(v3058)
  t539 = extract<39:32>(v3058)
  t540 = extract<31:24>(v3058)
  t541 = extract<23:16>(v3058)
  t542 = extract<15:8>(v3058)
  t543 = extract<63:56>(v2919)
  t544 = extract<55:48>(v2919)
  t545 = extract<47:40>(v2919)
  t546 = extract<39:32>(v2919)
  t547 = extract<31:24>(v2919)
  t548 = extract<23:16>(v2919)
  t549 = extract<15:8>(v2919)
  t550 = extract<63:56>(v3520)
  t551 = extract<55:48>(v3520)
  t552 = extract<47:40>(v3520)
  t553 = extract<39:32>(v3520)
  t554 = extract<31:24>(v3520)
  t555 = extract<23:16>(v3520)
  t556 = extract<15:8>(v3520)
  t557 = extract<31:0>(v4096)
  t558 = extract<31:0>(v4169)
  t559 = extract<31:0>(v4253)
  t560 = extract<31:0>(v4325)
  t561 = extract<31:0>(v4413)
  t562 = (v4452 - v4459)
  t563 = extract<31:0>(v4499)
  t564 = (extract<31:0>(v4478) & extract<31:0>(v4394))
  t565 = extract<63:56>(v4545)
  t566 = extract<55:48>(v4545)
  t567 = extract<47:40>(v4545)
  t568 = extract<39:32>(v4545)
  t569 = extract<31:24>(v4544)
  t570 = extract<23:16>(v4544)
  t571 = extract<15:8>(v4544)
  t572 = extract<31:0>(v4591)
  t573 = extract<31:0>(v4663)
  t574 = extract<31:0>(v4782)
  t575 = (v4828 - v4835)
  t576 = (0x1 & ((v4761 == 1) ? 0x1 : 0x0))
  t577 = zext<?>(v4849)
  t578 = (extract<31:0>(v4847) & v4850)
  t579 = extract<63:56>(v4854)
  t580 = extract<55:48>(v4854)
  t581 = extract<47:40>(v4854)
  t582 = extract<39:32>(v4854)
  t583 = extract<31:24>(v4853)
  t584 = extract<23:16>(v4853)
  t585 = extract<15:8>(v4853)
  t586 = extract<31:0>(v4889)
  t587 = extract<31:0>(v4982)
  t588 = extract<31:0>(v5080)
  t589 = extract<31:0>(v5152)
  t590 = extract<63:56>(v5241)
  t591 = extract<55:48>(v5241)
  t592 = extract<47:40>(v5241)
  t593 = extract<39:32>(v5241)
  t594 = extract<31:24>(v5241)
  t595 = extract<23:16>(v5241)
  t596 = extract<15:8>(v5241)
  t597 = extract<31:0>(v5282)
  t598 = (v5345 - v5352)
  t599 = extract<31:0>(v5390)
  t600 = (((v5261 == 1) ? 0x1 : 0x0) & 0x1)
  t601 = zext<?>(v5418)
  t602 = (extract<31:0>(v5371) & v5419)
  t603 = extract<63:56>(v5423)
  t604 = extract<55:48>(v5423)
  t605 = extract<47:40>(v5423)
  t606 = extract<39:32>(v5423)
  t607 = extract<31:24>(v5422)
  t608 = extract<23:16>(v5422)
  t609 = extract<15:8>(v5422)
  t610 = extract<63:56>(v5454)
  t611 = extract<55:48>(v5454)
  t612 = extract<47:40>(v5454)
  t613 = extract<39:32>(v5454)
  t614 = extract<31:24>(v5454)
  t615 = extract<23:16>(v5454)
  t616 = extract<15:8>(v5454)
  t617 = extract<31:0>(v5517)
  t618 = extract<31:0>(v5588)
  t619 = extract<31:0>(v5657)
  t620 = extract<31:0>(v5801)
  t621 = (v5847 - v5854)
  t622 = extract<31:0>(v5890)
  t623 = (((v5780 == 1) ? 0x1 : 0x0) & 0x1)
  t624 = zext<?>(v5918)
  t625 = (extract<31:0>(v5873) & v5919)
  t626 = extract<63:56>(v5941)
  t627 = extract<55:48>(v5941)
  t628 = extract<47:40>(v5941)
  t629 = extract<39:32>(v5941)
  t630 = extract<31:24>(v5941)
  t631 = extract<23:16>(v5941)
  t632 = extract<15:8>(v5941)
  t633 = extract<63:56>(v6033)
  t634 = extract<55:48>(v6033)
  t635 = extract<47:40>(v6033)
  t636 = extract<39:32>(v6033)
  t637 = extract<31:24>(v6033)
  t638 = extract<23:16>(v6033)
  t639 = extract<15:8>(v6033)
  t640 = extract<63:56>(v6054)
  t641 = extract<55:48>(v6054)
  t642 = extract<47:40>(v6054)
  t643 = extract<39:32>(v6054)
  t644 = extract<31:24>(v6054)
  t645 = extract<23:16>(v6054)
  t646 = extract<15:8>(v6054)
  t647 = extract<63:56>(v5923)
  t648 = extract<55:48>(v5923)
  t649 = extract<47:40>(v5923)
  t650 = extract<39:32>(v5923)
  t651 = extract<31:24>(v5922)
  t652 = extract<23:16>(v5922)
  t653 = extract<15:8>(v5922)
  t654 = extract<63:56>(v6353)
  t655 = extract<55:48>(v6353)
  t656 = extract<47:40>(v6353)
  t657 = extract<39:32>(v6353)
  t658 = extract<31:24>(v6353)
  t659 = extract<23:16>(v6353)
  t660 = extract<15:8>(v6353)
  t661 = (extract<31:0>(v6339) & 0xfffffff)
  t662 = extract<63:56>(v6512)
  t663 = extract<55:48>(v6512)
  t664 = extract<47:40>(v6512)
  t665 = extract<39:32>(v6512)
  t666 = extract<31:24>(v6512)
  t667 = extract<23:16>(v6512)
  t668 = extract<15:8>(v6512)
  t669 = extract<63:56>(v6562)
  t670 = extract<55:48>(v6562)
  t671 = extract<47:40>(v6562)
  t672 = extract<39:32>(v6562)
  t673 = extract<31:24>(v6562)
  t674 = extract<23:16>(v6562)
  t675 = extract<15:8>(v6562)
  t676 = extract<31:0>(v6581)
  t677 = (v6583 & 0x7ffff)
  t678 = (extract<31:0>(v6581) & 0xf80000)
  t679 = extract<31:0>((v6636 + v6643))
  t680 = (extract<31:0>(v6636) & extract<31:0>(v6643))
  t681 = (v6650 - v6653)
  t682 = extract<63:56>(v6765)
  t683 = extract<55:48>(v6765)
  t684 = extract<47:40>(v6765)
  t685 = extract<39:32>(v6765)
  t686 = extract<31:24>(v6765)
  t687 = extract<23:16>(v6765)
  t688 = extract<15:8>(v6765)
  t689 = extract<63:56>(v6816)
  t690 = extract<55:48>(v6816)
  t691 = extract<47:40>(v6816)
  t692 = extract<39:32>(v6816)
  t693 = extract<31:24>(v6816)
  t694 = extract<23:16>(v6816)
  t695 = extract<15:8>(v6816)
  t696 = (extract<31:0>(v7032) & 0x21069e2)
  t697 = (v7016 - v7009)
  t698 = (extract<31:0>(v7062) | v7039)
  t699 = (v7009 - v7002)
  t700 = extract<63:56>(v7082)
  t701 = extract<55:48>(v7082)
  t702 = extract<47:40>(v7082)
  t703 = extract<39:32>(v7082)
  t704 = extract<31:24>(v7082)
  t705 = extract<23:16>(v7082)
  t706 = extract<15:8>(v7082)
  t707 = extract<63:56>(v6289)
  t708 = extract<55:48>(v6289)
  t709 = extract<47:40>(v6289)
  t710 = extract<39:32>(v6289)
  t711 = extract<31:24>(v6289)
  t712 = extract<23:16>(v6289)
  t713 = extract<15:8>(v6289)
  t714 = extract<63:56>(v6458)
  t715 = extract<55:48>(v6458)
  t716 = extract<47:40>(v6458)
  t717 = extract<39:32>(v6458)
  t718 = extract<31:24>(v6458)
  t719 = extract<23:16>(v6458)
  t720 = extract<15:8>(v6458)
  t721 = extract<63:56>(v7117)
  t722 = extract<55:48>(v7117)
  t723 = extract<47:40>(v7117)
  t724 = extract<39:32>(v7117)
  t725 = extract<31:24>(v7117)
  t726 = extract<23:16>(v7117)
  t727 = extract<15:8>(v7117)
  t728 = extract<63:56>(v6939)
  t729 = extract<55:48>(v6939)
  t730 = extract<47:40>(v6939)
  t731 = extract<39:32>(v6939)
  t732 = extract<31:24>(v6939)
  t733 = extract<23:16>(v6939)
  t734 = extract<15:8>(v6939)
  t735 = extract<63:56>(v7141)
  t736 = extract<55:48>(v7141)
  t737 = extract<47:40>(v7141)
  t738 = extract<39:32>(v7141)
  t739 = extract<31:24>(v7141)
  t740 = extract<23:16>(v7141)
  t741 = extract<15:8>(v7141)
  t742 = extract<63:56>(v7154)
  t743 = extract<55:48>(v7154)
  t744 = extract<47:40>(v7154)
  t745 = extract<39:32>(v7154)
  t746 = extract<31:24>(v7154)
  t747 = extract<23:16>(v7154)
  t748 = extract<15:8>(v7154)
  t749 = extract<63:56>(v7167)
  t750 = extract<55:48>(v7167)
  t751 = extract<47:40>(v7167)
  t752 = extract<39:32>(v7167)
  t753 = extract<31:24>(v7167)
  t754 = extract<23:16>(v7167)
  t755 = extract<15:8>(v7167)
  t756 = extract<63:56>(v7180)
  t757 = extract<55:48>(v7180)
  t758 = extract<47:40>(v7180)
  t759 = extract<39:32>(v7180)
  t760 = extract<31:24>(v7180)
  t761 = extract<23:16>(v7180)
  t762 = extract<15:8>(v7180)
  t763 = extract<63:56>(v6931)
  t764 = extract<55:48>(v6931)
  t765 = extract<47:40>(v6931)
  t766 = extract<39:32>(v6931)
  t767 = extract<31:24>(v6931)
  t768 = extract<23:16>(v6931)
  t769 = extract<15:8>(v6931)
  t770 = (extract<31:0>(v7025) + zext<?>(v7074))
  t771 = (v7206 - v7064)
  t772 = (v7215 + 0x10834f1)
  t773 = extract<63:56>(v7276)
  t774 = extract<55:48>(v7276)
  t775 = extract<47:40>(v7276)
  t776 = extract<39:32>(v7276)
  t777 = extract<31:24>(v7276)
  t778 = extract<23:16>(v7276)
  t779 = extract<15:8>(v7276)
  t780 = extract<63:56>(v7335)
  t781 = extract<55:48>(v7335)
  t782 = extract<47:40>(v7335)
  t783 = extract<39:32>(v7335)
  t784 = extract<31:24>(v7335)
  t785 = extract<23:16>(v7335)
  t786 = extract<15:8>(v7335)
  t787 = extract<63:56>(v7364)
  t788 = extract<55:48>(v7364)
  t789 = extract<47:40>(v7364)
  t790 = extract<39:32>(v7364)
  t791 = extract<31:24>(v7364)
  t792 = extract<23:16>(v7364)
  t793 = extract<15:8>(v7364)
  t794 = extract<63:56>(v7619)
  t795 = extract<55:48>(v7619)
  t796 = extract<47:40>(v7619)
  t797 = extract<39:32>(v7619)
  t798 = extract<31:24>(v7619)
  t799 = extract<23:16>(v7619)
  t800 = extract<15:8>(v7619)
  t801 = extract<63:56>(v7649)
  t802 = extract<55:48>(v7649)
  t803 = extract<47:40>(v7649)
  t804 = extract<39:32>(v7649)
  t805 = extract<31:24>(v7649)
  t806 = extract<23:16>(v7649)
  t807 = extract<15:8>(v7649)
  t808 = extract<7:0>(v7804)
  t809 = (0x2 * extract<7:0>(v7804))
  t810 = (0x3 * extract<7:0>(v7804))
  t811 = (0x4 * extract<7:0>(v7804))
  t812 = (0x5 * extract<7:0>(v7804))
  t813 = (0x6 * extract<7:0>(v7804))
  t814 = (0x7 * extract<7:0>(v7804))
  t815 = (0x8 * extract<7:0>(v7804))
  t816 = (0x9 * extract<7:0>(v7804))
  t817 = (0xa * extract<7:0>(v7804))
  t818 = (0xb * extract<7:0>(v7804))
  t819 = (0xc * extract<7:0>(v7804))
  t820 = (0xd * extract<7:0>(v7804))
  t821 = (0xe * extract<7:0>(v7804))
  t822 = (0xf * extract<7:0>(v7804))
  t823 = (0x10 * extract<7:0>(v7804))
  t824 = (0x11 * extract<7:0>(v7804))
  t825 = (0x12 * extract<7:0>(v7804))
  t826 = (0x13 * extract<7:0>(v7804))
  t827 = (0x14 * extract<7:0>(v7804))
  t828 = (0x15 * extract<7:0>(v7804))
  t829 = (0x16 * extract<7:0>(v7804))
  t830 = (0x17 * extract<7:0>(v7804))
  t831 = (0x18 * extract<7:0>(v7804))
  t832 = (0x19 * extract<7:0>(v7804))
  t833 = (0x1a * extract<7:0>(v7804))
  t834 = (0x1b * extract<7:0>(v7804))
  t835 = (0x1c * extract<7:0>(v7804))
  t836 = (0x1d * extract<7:0>(v7804))
  t837 = (0x1e * extract<7:0>(v7804))
  t838 = (0x1f * extract<7:0>(v7804))
  t839 = (0x20 * extract<7:0>(v7804))
  t840 = (0x21 * extract<7:0>(v7804))
  t841 = (0x22 * extract<7:0>(v7804))
  t842 = (0x23 * extract<7:0>(v7804))
  t843 = (0x24 * extract<7:0>(v7804))
  t844 = (0x25 * extract<7:0>(v7804))
  t845 = (0x26 * extract<7:0>(v7804))
  t846 = (0x27 * extract<7:0>(v7804))
  t847 = (0x28 * extract<7:0>(v7804))
  t848 = (0x29 * extract<7:0>(v7804))
  t849 = (0x2a * extract<7:0>(v7804))
  t850 = (0x2b * extract<7:0>(v7804))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142967231: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c8d815: mov rbp, rsp
    rbp = v2783;

    // 0x141c8d81f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141c8d82a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141c8d836: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141c8d84b: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x141c8d853: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2744;

    // 0x141c8d885: mov rdx, rax
    rdx = v2891;

    // 0x141c8d898: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141c8d89d: imul rsi, rdi
    rsi = v2911;

    // 0x141c8d8a7: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x141c8d8b3: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141c8d8c2: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141c8d8ce: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x141c8d8dd: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x141c8d8e9: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x141c8d8f5: mov r13, qword ptr [r12 + 0x120]
    r13 = v2057;

    // 0x141c8d904: mov r10, qword ptr [r12 + 0x150]
    r10 = v2403;

    // 0x141c8d910: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x141c8d91f: mov r10, qword ptr [r12 + 0x170]
    r10 = v2049;

    // 0x141c8d92e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x141c8d958: mov r10, rax
    r10 = v2891;

    // 0x141c8d96b: imul r11, rdi
    r11 = v3118;

    // 0x141c8d990: mov r10, rax
    r10 = v2891;

    // 0x141c8d9a3: imul r11, rdi
    r11 = v3180;

    // 0x141c8d9c8: mov r10, rax
    r10 = v2891;

    // 0x141c8d9db: imul r11, rdi
    r11 = v3242;

    // 0x141c8da00: mov r10, rax
    r10 = v2891;

    // 0x141c8da13: imul r11, rdi
    r11 = v3304;

    // 0x141c8da38: mov r10, rax
    r10 = v2891;

    // 0x141c8da4b: imul r11, rdi
    r11 = v3366;

    // 0x141c8da70: mov r10, rax
    r10 = v2891;

    // 0x141c8da83: imul r11, rdi
    r11 = v3428;

    // 0x141c8daa8: mov r10, rax
    r10 = v2891;

    // 0x141c8dabb: imul r11, rdi
    r11 = v3490;

    // 0x141c8dacf: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3032;

    // 0x141c8daf1: mov r11, r10
    r11 = v3544;

    // 0x141c8db0f: mov rbx, r10
    rbx = v3586;

    // 0x141c8db30: imul r8, rdi
    r8 = v3615;

    // 0x141c8db53: mov r10, rdx
    r10 = v3652;

    // 0x141c8db56: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2954;

    // 0x141c8db70: imul r11, rdi
    r11 = v3676;

    // 0x141c8db7a: mov r13, r9
    r13 = v2919;

    // 0x141c8db7d: sub rdx, r9
    rdx = t1;

    // 0x141c8db80: mov r9, rdx
    r9 = v3706;

    // 0x141c8dba9: mov r15, r10
    r15 = v3752;

    // 0x141c8dbcc: mov r10, rdx
    r10 = v3733;

    // 0x141c8dbd3: imul r8, r9
    r8 = v3714;

    // 0x141c8dbd7: mov r9, qword ptr [r8 + r13]
    r9 = v3594;

    // 0x141c8dbf8: imul r8, rdi
    r8 = v3817;

    // 0x141c8dc1c: imul rdx, r15
    rdx = v3856;

    // 0x141c8dc4a: imul r11, r10
    r11 = v3906;

    // 0x141c8dc4e: mov r14, r10
    r14 = v3788;

    // 0x141c8dc66: mov r10, rcx
    r10 = v2859;

    // 0x141c8dc90: imul rbx, r15
    rbx = v3989;

    // 0x141c8dcb4: imul rax, r14
    rax = v4028;

    // 0x141c8dcc9: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2967;

    // 0x141c8dccd: mov r15, rsi
    r15 = v4079;

    // 0x141c8dcd0: xor r15, r14
    r15 = t2;

    // 0x141c8dcd3: imul r15, r14
    r15 = t3;

    // 0x141c8dcd7: mov rdx, r15
    rdx = v4090;

    // 0x141c8dcda: shr rdx, 0x3c
    rdx = t4;

    // 0x141c8dce5: mov rbx, r15
    rbx = v4090;

    // 0x141c8dcea: shr rbx, cl
    rbx = t5;

    // 0x141c8dced: mov ecx, edx
    rcx = t6;

    // 0x141c8dcef: shr rbx, cl
    rbx = t7;

    // 0x141c8dcf2: xor rbx, r15
    rbx = t8;

    // 0x141c8dcf5: imul rbx, r14
    rbx = t9;

    // 0x141c8dd03: mov r15, rsi
    r15 = v4079;

    // 0x141c8dd06: xor r15, r14
    r15 = t10;

    // 0x141c8dd09: imul r15, r14
    r15 = t11;

    // 0x141c8dd0d: mov rdx, r15
    rdx = v4163;

    // 0x141c8dd10: shr rdx, 0x3c
    rdx = t12;

    // 0x141c8dd1b: mov r12, r15
    r12 = v4163;

    // 0x141c8dd20: shr r12, cl
    r12 = t13;

    // 0x141c8dd23: mov ecx, edx
    rcx = t14;

    // 0x141c8dd25: shr r12, cl
    r12 = t15;

    // 0x141c8dd28: xor r12, r15
    r12 = t16;

    // 0x141c8dd2b: imul r12, r14
    r12 = t17;

    // 0x141c8dd2f: xor r12, rbx
    r12 = t18;

    // 0x141c8dd3c: add r14, r12
    r14 = t19;

    // 0x141c8dd49: mov r13, rsi
    r13 = v4079;

    // 0x141c8dd4c: xor r13, r15
    r13 = t20;

    // 0x141c8dd4f: imul r13, r15
    r13 = t21;

    // 0x141c8dd53: mov rdx, r13
    rdx = v4247;

    // 0x141c8dd56: shr rdx, 0x3c
    rdx = t22;

    // 0x141c8dd5a: mov r12, r13
    r12 = v4247;

    // 0x141c8dd5f: shr r12, cl
    r12 = t23;

    // 0x141c8dd62: mov ecx, edx
    rcx = t24;

    // 0x141c8dd64: shr r12, cl
    r12 = t25;

    // 0x141c8dd67: xor r12, r13
    r12 = t26;

    // 0x141c8dd6a: imul r12, r15
    r12 = t27;

    // 0x141c8dd6e: xor r12, rbx
    r12 = t28;

    // 0x141c8dd7b: xor r13, r12
    r13 = t29;

    // 0x141c8dd88: mov rdx, rsi
    rdx = v4079;

    // 0x141c8dd8b: xor rdx, r15
    rdx = t30;

    // 0x141c8dd8e: imul rdx, r15
    rdx = t31;

    // 0x141c8dd92: mov r11, rdx
    r11 = v4319;

    // 0x141c8dd95: shr r11, 0x3c
    r11 = t32;

    // 0x141c8dd99: mov r12, rdx
    r12 = v4319;

    // 0x141c8dd9e: shr r12, cl
    r12 = t33;

    // 0x141c8dda1: mov ecx, r11d
    rcx = t34;

    // 0x141c8dda4: shr r12, cl
    r12 = t35;

    // 0x141c8dda7: xor r12, rdx
    r12 = t36;

    // 0x141c8ddaa: imul r12, r15
    r12 = t37;

    // 0x141c8ddae: xor r12, rbx
    r12 = t38;

    // 0x141c8ddbb: xor rcx, r12
    rcx = t39;

    // 0x141c8ddc1: or rcx, r13
    rcx = t40;

    // 0x141c8ddc4: sete r15b
    r15 = t41;

    // 0x141c8ddd2: mov r12, rsi
    r12 = v4079;

    // 0x141c8ddd5: xor r12, r11
    r12 = t42;

    // 0x141c8ddd8: imul r12, r11
    r12 = t43;

    // 0x141c8dddc: mov rdx, r12
    rdx = v4407;

    // 0x141c8dddf: shr rdx, 0x3c
    rdx = t44;

    // 0x141c8dde3: mov r13, r12
    r13 = v4407;

    // 0x141c8dde8: shr r13, cl
    r13 = t45;

    // 0x141c8ddeb: mov ecx, edx
    rcx = t46;

    // 0x141c8dded: shr r13, cl
    r13 = t47;

    // 0x141c8ddf0: xor r13, r12
    r13 = t48;

    // 0x141c8ddf3: imul r13, r11
    r13 = t49;

    // 0x141c8ddf7: xor r13, rbx
    r13 = t50;

    // 0x141c8de09: sete cl
    rcx = t51;

    // 0x141c8de0c: mov rsi, rcx
    rsi = v4476;

    // 0x141c8de19: mov r9, qword ptr [rbp - 0x30]
    r9 = v2993;

    // 0x141c8de1d: mov r12, r9
    r12 = v4482;

    // 0x141c8de20: xor r12, r11
    r12 = t52;

    // 0x141c8de23: imul r12, r11
    r12 = t53;

    // 0x141c8de27: mov rdx, r12
    rdx = v4493;

    // 0x141c8de2a: shr rdx, 0x3c
    rdx = t54;

    // 0x141c8de35: mov rbx, r12
    rbx = v4493;

    // 0x141c8de3a: shr rbx, cl
    rbx = t55;

    // 0x141c8de3d: mov ecx, edx
    rcx = t56;

    // 0x141c8de3f: shr rbx, cl
    rbx = t57;

    // 0x141c8de42: and esi, r15d
    rsi = t58;

    // 0x141c8de49: xor rbx, r12
    rbx = t59;

    // 0x141c8de4c: imul rbx, r11
    rbx = t60;

    // 0x141c8de5a: mov r15, r9
    r15 = v4482;

    // 0x141c8de5d: xor r15, r11
    r15 = t61;

    // 0x141c8de60: imul r15, r11
    r15 = t62;

    // 0x141c8de64: mov rdx, r15
    rdx = v4585;

    // 0x141c8de67: shr rdx, 0x3c
    rdx = t63;

    // 0x141c8de6b: mov r12, r15
    r12 = v4585;

    // 0x141c8de70: shr r12, cl
    r12 = t64;

    // 0x141c8de73: mov ecx, edx
    rcx = t65;

    // 0x141c8de75: shr r12, cl
    r12 = t66;

    // 0x141c8de78: xor r12, r15
    r12 = t67;

    // 0x141c8de7b: imul r12, r11
    r12 = t68;

    // 0x141c8de7f: xor r12, rbx
    r12 = t69;

    // 0x141c8de8c: xor r13, r12
    r13 = t70;

    // 0x141c8de99: mov r15, r9
    r15 = v4482;

    // 0x141c8de9c: xor r15, r11
    r15 = t71;

    // 0x141c8de9f: imul r15, r11
    r15 = t72;

    // 0x141c8dea3: mov rdx, r15
    rdx = v4657;

    // 0x141c8dea6: shr rdx, 0x3c
    rdx = t73;

    // 0x141c8deaa: mov r12, r15
    r12 = v4657;

    // 0x141c8deaf: shr r12, cl
    r12 = t74;

    // 0x141c8deb2: mov ecx, edx
    rcx = t75;

    // 0x141c8deb4: shr r12, cl
    r12 = t76;

    // 0x141c8deb7: xor r12, r15
    r12 = t77;

    // 0x141c8deba: imul r12, r11
    r12 = t78;

    // 0x141c8debe: xor r12, rbx
    r12 = t79;

    // 0x141c8decb: xor rcx, r12
    rcx = t80;

    // 0x141c8dece: imul r14, rsi
    r14 = t81;

    // 0x141c8dee5: sub r15, r14
    r15 = t82;

    // 0x141c8dee8: imul r15, rdx
    r15 = v4744;

    // 0x141c8deec: or rcx, r13
    rcx = t83;

    // 0x141c8deef: sete sil
    rsi = t84;

    // 0x141c8defd: mov rdx, r9
    rdx = v4482;

    // 0x141c8df00: xor rdx, r12
    rdx = t85;

    // 0x141c8df03: imul rdx, r12
    rdx = t86;

    // 0x141c8df07: mov r11, rdx
    r11 = v4776;

    // 0x141c8df0a: shr r11, 0x3c
    r11 = t87;

    // 0x141c8df0e: mov r13, rdx
    r13 = v4776;

    // 0x141c8df13: shr r13, cl
    r13 = t88;

    // 0x141c8df16: mov ecx, r11d
    rcx = t89;

    // 0x141c8df19: shr r13, cl
    r13 = t90;

    // 0x141c8df1c: xor r13, rdx
    r13 = t91;

    // 0x141c8df1f: imul r13, r12
    r13 = t92;

    // 0x141c8df23: and dil, sil
    rdi = t93;

    // 0x141c8df26: xor r13, rbx
    r13 = t94;

    // 0x141c8df3c: sete r8b
    r8 = t95;

    // 0x141c8df40: movzx ecx, dil
    rcx = t96;

    // 0x141c8df44: and r8d, ecx
    r8 = t97;

    // 0x141c8df55: mov rcx, r9
    rcx = v4482;

    // 0x141c8df58: xor rcx, rsi
    rcx = t98;

    // 0x141c8df5b: imul rcx, rsi
    rcx = t99;

    // 0x141c8df5f: mov rdx, rcx
    rdx = v4883;

    // 0x141c8df62: shr rdx, 0x3c
    rdx = t100;

    // 0x141c8df66: mov rdi, rcx
    rdi = v4883;

    // 0x141c8df69: mov r9, rcx
    r9 = v4883;

    // 0x141c8df6e: shr rdi, cl
    rdi = t101;

    // 0x141c8df71: mov ecx, edx
    rcx = t102;

    // 0x141c8df73: shr rdi, cl
    rdi = t103;

    // 0x141c8df76: xor rdi, r9
    rdi = t104;

    // 0x141c8df79: imul rdi, rsi
    rdi = t105;

    // 0x141c8df7d: xor rdi, rbx
    rdi = t106;

    // 0x141c8df80: add r15, r14
    r15 = t107;

    // 0x141c8df83: sub rdi, r15
    rdi = t108;

    // 0x141c8df90: add r13, rdi
    r13 = t109;

    // 0x141c8df9d: mov r9, qword ptr [rbp - 0x78]
    r9 = v2941;

    // 0x141c8dfa1: mov r11, r9
    r11 = v4965;

    // 0x141c8dfa4: xor r11, rsi
    r11 = t110;

    // 0x141c8dfa7: imul r11, rsi
    r11 = t111;

    // 0x141c8dfab: mov rdx, r11
    rdx = v4976;

    // 0x141c8dfae: shr rdx, 0x3c
    rdx = t112;

    // 0x141c8dfbd: mov rdi, r11
    rdi = v4976;

    // 0x141c8dfc2: shr rdi, cl
    rdi = t113;

    // 0x141c8dfc5: mov ecx, edx
    rcx = t114;

    // 0x141c8dfc7: shr rdi, cl
    rdi = t115;

    // 0x141c8dfca: imul r13, r8
    r13 = t116;

    // 0x141c8dfce: add r13, r15
    r13 = t117;

    // 0x141c8dfd1: xor rdi, r11
    rdi = t118;

    // 0x141c8dfd4: imul rdi, rsi
    rdi = t119;

    // 0x141c8dfe2: mov r11, r9
    r11 = v4965;

    // 0x141c8dfe5: mov r15, r9
    r15 = v4965;

    // 0x141c8dfe8: xor r11, rsi
    r11 = t120;

    // 0x141c8dfeb: imul r11, rsi
    r11 = t121;

    // 0x141c8dfef: mov rdx, r11
    rdx = v5074;

    // 0x141c8dff2: shr rdx, 0x3c
    rdx = t122;

    // 0x141c8dff6: mov rbx, r11
    rbx = v5074;

    // 0x141c8dffb: shr rbx, cl
    rbx = t123;

    // 0x141c8dffe: mov ecx, edx
    rcx = t124;

    // 0x141c8e000: shr rbx, cl
    rbx = t125;

    // 0x141c8e003: xor rbx, r11
    rbx = t126;

    // 0x141c8e006: imul rbx, rsi
    rbx = t127;

    // 0x141c8e00a: xor rbx, rdi
    rbx = t128;

    // 0x141c8e017: xor rsi, rbx
    rsi = t129;

    // 0x141c8e024: mov rbx, r9
    rbx = v4965;

    // 0x141c8e027: xor rbx, r11
    rbx = t130;

    // 0x141c8e02a: imul rbx, r11
    rbx = t131;

    // 0x141c8e02e: mov rdx, rbx
    rdx = v5146;

    // 0x141c8e031: shr rdx, 0x3c
    rdx = t132;

    // 0x141c8e035: mov r14, rbx
    r14 = v5146;

    // 0x141c8e03a: shr r14, cl
    r14 = t133;

    // 0x141c8e03d: mov ecx, edx
    rcx = t134;

    // 0x141c8e03f: shr r14, cl
    r14 = t135;

    // 0x141c8e042: xor r14, rbx
    r14 = t136;

    // 0x141c8e045: imul r14, r11
    r14 = t137;

    // 0x141c8e049: xor r14, rdi
    r14 = t138;

    // 0x141c8e056: xor rcx, r14
    rcx = t139;

    // 0x141c8e059: mov r9, qword ptr [rbp - 8]
    r9 = v3754;

    // 0x141c8e06d: sub r12, r13
    r12 = t140;

    // 0x141c8e077: imul r12, rdx
    r12 = v5220;

    // 0x141c8e07f: or rcx, rsi
    rcx = t141;

    // 0x141c8e082: sete sil
    rsi = t142;

    // 0x141c8e090: mov rbx, r15
    rbx = v5065;

    // 0x141c8e093: xor rbx, r10
    rbx = t143;

    // 0x141c8e096: imul rbx, r10
    rbx = t144;

    // 0x141c8e09a: mov rdx, rbx
    rdx = v5276;

    // 0x141c8e09d: shr rdx, 0x3c
    rdx = t145;

    // 0x141c8e0a1: mov r14, rbx
    r14 = v5276;

    // 0x141c8e0a6: shr r14, cl
    r14 = t146;

    // 0x141c8e0a9: mov ecx, edx
    rcx = t147;

    // 0x141c8e0ab: shr r14, cl
    r14 = t148;

    // 0x141c8e0b8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3947;

    // 0x141c8e0bc: mov r8, qword ptr [rbp - 0x50]
    r8 = v4058;

    // 0x141c8e0c4: and sil, r9b
    rsi = t149;

    // 0x141c8e0c7: xor r14, rbx
    r14 = t150;

    // 0x141c8e0ca: imul r14, r10
    r14 = t151;

    // 0x141c8e0ce: xor r14, rdi
    r14 = t152;

    // 0x141c8e0e0: sete dl
    rdx = t153;

    // 0x141c8e0e3: mov r9, rdx
    r9 = v5369;

    // 0x141c8e0f0: mov r10, r15
    r10 = v5065;

    // 0x141c8e0f3: xor r10, r8
    r10 = t154;

    // 0x141c8e0f6: imul r10, r8
    r10 = t155;

    // 0x141c8e0fa: mov rdx, r10
    rdx = v5384;

    // 0x141c8e0fd: shr rdx, 0x3c
    rdx = t156;

    // 0x141c8e101: mov r11, r10
    r11 = v5384;

    // 0x141c8e106: shr r11, cl
    r11 = t157;

    // 0x141c8e109: mov ecx, edx
    rcx = t158;

    // 0x141c8e10b: shr r11, cl
    r11 = t159;

    // 0x141c8e10e: movzx eax, sil
    rax = t160;

    // 0x141c8e112: and r9d, eax
    r9 = t161;

    // 0x141c8e115: mov r14, r9
    r14 = v5423;

    // 0x141c8e11c: xor r11, r10
    r11 = t162;

    // 0x141c8e11f: imul r11, r8
    r11 = t163;

    // 0x141c8e123: xor r11, rdi
    r11 = t164;

    // 0x141c8e12a: mov rax, r11
    rax = v5454;

    // 0x141c8e12d: sub rax, r13
    rax = t165;

    // 0x141c8e130: sub rax, r12
    rax = t166;

    // 0x141c8e13d: add r9, rax
    r9 = t167;

    // 0x141c8e14a: mov r10, r15
    r10 = v5065;

    // 0x141c8e14d: xor r10, rsi
    r10 = t168;

    // 0x141c8e150: imul r10, rsi
    r10 = t169;

    // 0x141c8e154: mov rdx, r10
    rdx = v5511;

    // 0x141c8e157: shr rdx, 0x3c
    rdx = t170;

    // 0x141c8e15b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3968;

    // 0x141c8e165: mov r8, r10
    r8 = v5511;

    // 0x141c8e16a: shr r8, cl
    r8 = t171;

    // 0x141c8e16d: mov ecx, edx
    rcx = t172;

    // 0x141c8e16f: shr r8, cl
    r8 = t173;

    // 0x141c8e172: xor r8, r10
    r8 = t174;

    // 0x141c8e17f: mov rbx, r15
    rbx = v5065;

    // 0x141c8e182: xor rbx, r11
    rbx = t175;

    // 0x141c8e185: imul rbx, r11
    rbx = t176;

    // 0x141c8e189: mov rdx, rbx
    rdx = v5582;

    // 0x141c8e18c: shr rdx, 0x3c
    rdx = t177;

    // 0x141c8e190: mov r10, rbx
    r10 = v5582;

    // 0x141c8e195: shr r10, cl
    r10 = t178;

    // 0x141c8e198: mov ecx, edx
    rcx = t179;

    // 0x141c8e19a: shr r10, cl
    r10 = t180;

    // 0x141c8e19d: imul r8, rsi
    r8 = t181;

    // 0x141c8e1a1: xor r10, rbx
    r10 = t182;

    // 0x141c8e1a4: imul r10, r11
    r10 = t183;

    // 0x141c8e1a8: xor r10, r8
    r10 = t184;

    // 0x141c8e1b5: mov r11, r15
    r11 = v5065;

    // 0x141c8e1b8: mov r12, r15
    r12 = v5065;

    // 0x141c8e1bb: xor r11, rsi
    r11 = t185;

    // 0x141c8e1be: imul r11, rsi
    r11 = t186;

    // 0x141c8e1c2: mov rdx, r11
    rdx = v5651;

    // 0x141c8e1c5: shr rdx, 0x3c
    rdx = t187;

    // 0x141c8e1c9: mov rbx, r11
    rbx = v5651;

    // 0x141c8e1ce: shr rbx, cl
    rbx = t188;

    // 0x141c8e1d1: mov ecx, edx
    rcx = t189;

    // 0x141c8e1d3: shr rbx, cl
    rbx = t190;

    // 0x141c8e1e0: xor rcx, r10
    rcx = t191;

    // 0x141c8e1e3: xor rbx, r11
    rbx = t192;

    // 0x141c8e1e6: imul rbx, rsi
    rbx = t193;

    // 0x141c8e1ea: xor rbx, r8
    rbx = t194;

    // 0x141c8e1f7: xor rdx, rbx
    rdx = t195;

    // 0x141c8e1fa: imul r9, r14
    r9 = t196;

    // 0x141c8e200: mov r14, qword ptr [rbp - 0x48]
    r14 = v3788;

    // 0x141c8e207: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5241;

    // 0x141c8e20b: lea r15, [rsi + r9]
    r15 = t197;

    // 0x141c8e20f: add r15, r13
    r15 = t198;

    // 0x141c8e21c: sub rsi, r15
    rsi = t199;

    // 0x141c8e226: imul rsi, rdi
    rsi = v5750;

    // 0x141c8e22a: or rdx, rcx
    rdx = t200;

    // 0x141c8e22d: sete r10b
    r10 = t201;

    // 0x141c8e23b: mov rdx, r12
    rdx = v5642;

    // 0x141c8e23e: xor rdx, rdi
    rdx = t202;

    // 0x141c8e241: imul rdx, rdi
    rdx = t203;

    // 0x141c8e245: mov r11, rdx
    r11 = v5795;

    // 0x141c8e248: shr r11, 0x3c
    r11 = t204;

    // 0x141c8e24c: mov rbx, rdx
    rbx = v5795;

    // 0x141c8e251: shr rbx, cl
    rbx = t205;

    // 0x141c8e254: mov ecx, r11d
    rcx = t206;

    // 0x141c8e257: shr rbx, cl
    rbx = t207;

    // 0x141c8e25a: and r10b, r14b
    r10 = t208;

    // 0x141c8e25d: xor rbx, rdx
    rbx = t209;

    // 0x141c8e260: imul rbx, rdi
    rbx = t210;

    // 0x141c8e264: xor rbx, r8
    rbx = t211;

    // 0x141c8e276: sete dl
    rdx = t212;

    // 0x141c8e279: mov rbx, rdx
    rbx = v5871;

    // 0x141c8e286: xor r12, rdi
    r12 = t213;

    // 0x141c8e289: imul r12, rdi
    r12 = t214;

    // 0x141c8e28d: mov rdx, r12
    rdx = v5884;

    // 0x141c8e290: shr rdx, 0x3c
    rdx = t215;

    // 0x141c8e294: mov r14, r12
    r14 = v5884;

    // 0x141c8e299: shr r14, cl
    r14 = t216;

    // 0x141c8e29c: mov ecx, edx
    rcx = t217;

    // 0x141c8e29e: shr r14, cl
    r14 = t218;

    // 0x141c8e2a1: movzx eax, r10b
    rax = t219;

    // 0x141c8e2a5: and ebx, eax
    rbx = t220;

    // 0x141c8e2a7: xor r14, r12
    r14 = t221;

    // 0x141c8e2aa: imul r14, rdi
    r14 = t222;

    // 0x141c8e2ae: xor r14, r8
    r14 = t223;

    // 0x141c8e2b5: mov rax, r14
    rax = v5941;

    // 0x141c8e2b8: sub rax, r13
    rax = t224;

    // 0x141c8e2bb: sub rax, qword ptr [rbp - 0x20]
    rax = t225;

    // 0x141c8e2bf: sub rax, r9
    rax = t226;

    // 0x141c8e2c2: sub rax, rsi
    rax = t227;

    // 0x141c8e2cf: add rcx, rax
    rcx = t228;

    // 0x141c8e2d2: add r15, qword ptr [rbp - 0xa0]
    r15 = t229;

    // 0x141c8e2d9: add r15, rsi
    r15 = t230;

    // 0x141c8e2dc: imul rcx, rbx
    rcx = t231;

    // 0x141c8e2ea: add r15, rax
    r15 = t232;

    // 0x141c8e2ed: add r15, rcx
    r15 = t233;

    // 0x141c8e2f4: mov r13, qword ptr [rbp - 0x38]
    r13 = v4854;

    // 0x141c8e2f8: or r13, qword ptr [rbp - 0x40]
    r13 = t234;

    // 0x141c8e30a: mov r10, qword ptr [rbp - 0x18]
    r10 = v3968;

    // 0x141c8e332: mov rsi, rcx
    rsi = v6103;

    // 0x141c8e339: or r13, qword ptr [rbp - 0x58]
    r13 = t235;

    // 0x141c8e33d: mov rax, qword ptr [rbp - 0x90]
    rax = v2818;

    // 0x141c8e344: lea rdx, [r15 + rax]
    rdx = t236;

    // 0x141c8e348: mov r14, r13
    r14 = v6124;

    // 0x141c8e34b: imul r14, rdx
    r14 = t237;

    // 0x141c8e34f: mov r11, qword ptr [rbp - 8]
    r11 = v5423;

    // 0x141c8e353: mov r12, qword ptr [rbp - 0x30]
    r12 = v5228;

    // 0x141c8e357: or r11, r12
    r11 = t238;

    // 0x141c8e35a: mov rax, qword ptr [rbp - 0x10]
    rax = v3032;

    // 0x141c8e35e: add rax, r15
    rax = t239;

    // 0x141c8e361: sub rax, r14
    rax = t240;

    // 0x141c8e364: imul rax, r11
    rax = t241;

    // 0x141c8e371: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3019;

    // 0x141c8e378: mov rdi, r9
    rdi = v6191;

    // 0x141c8e37b: shr rdi, cl
    rdi = t242;

    // 0x141c8e37e: lea rcx, [r15 + rdi]
    rcx = t243;

    // 0x141c8e382: sub rcx, r14
    rcx = t244;

    // 0x141c8e385: sub rcx, rax
    rcx = t245;

    // 0x141c8e388: sub rdx, r14
    rdx = t246;

    // 0x141c8e38b: sub rdx, rax
    rdx = t247;

    // 0x141c8e38e: add r14, rsi
    r14 = t248;

    // 0x141c8e391: add r14, rax
    r14 = t249;

    // 0x141c8e394: mov r8, qword ptr [rbp - 0x28]
    r8 = v5758;

    // 0x141c8e398: imul rcx, r8
    rcx = v6212;

    // 0x141c8e39c: sub rdx, rcx
    rdx = t250;

    // 0x141c8e39f: add r14, rcx
    r14 = t251;

    // 0x141c8e3a2: imul rdx, rbx
    rdx = t252;

    // 0x141c8e3ad: add r14, rdx
    r14 = t253;

    // 0x141c8e3cd: or rbx, r8
    rbx = t254;

    // 0x141c8e3da: mov r10, r9
    r10 = v6191;

    // 0x141c8e3dd: sub rdi, r9
    rdi = t255;

    // 0x141c8e3e0: imul rdi, rbx
    rdi = t256;

    // 0x141c8e3e4: add rdi, r9
    rdi = t257;

    // 0x141c8e3eb: and r10d, eax
    r10 = t258;

    // 0x141c8e3fb: add r10, rax
    r10 = t259;

    // 0x141c8e3fe: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2831;

    // 0x141c8e405: add rax, r9
    rax = t260;

    // 0x141c8e408: or r13, r12
    r13 = t261;

    // 0x141c8e40b: mov rdx, r13
    rdx = v6408;

    // 0x141c8e40e: or rdx, qword ptr [rbp - 8]
    rdx = t262;

    // 0x141c8e412: imul rax, rdx
    rax = t263;

    // 0x141c8e416: sub r10, rax
    r10 = t264;

    // 0x141c8e419: add rax, rcx
    rax = t265;

    // 0x141c8e426: add r12, rax
    r12 = t266;

    // 0x141c8e429: imul r10, rbx
    r10 = t267;

    // 0x141c8e42d: add r12, r10
    r12 = t268;

    // 0x141c8e430: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2844;

    // 0x141c8e437: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2980;

    // 0x141c8e441: add rax, r15
    rax = v6093;

    // 0x141c8e444: imul rcx, rdx
    rcx = t269;

    // 0x141c8e448: sub rax, rcx
    rax = t270;

    // 0x141c8e44b: add rcx, qword ptr [rbp - 0x40]
    rcx = t271;

    // 0x141c8e44f: imul rax, rbx
    rax = t272;

    // 0x141c8e453: add rcx, rax
    rcx = t273;

    // 0x141c8e45a: mov rax, qword ptr [rbp - 0x60]
    rax = v3544;

    // 0x141c8e465: add rax, r10
    rax = v6533;

    // 0x141c8e468: mov r15, rdx
    r15 = v6417;

    // 0x141c8e46b: or r15, rbx
    r15 = t274;

    // 0x141c8e46e: imul rax, r15
    rax = t275;

    // 0x141c8e472: add rax, qword ptr [rbp - 0xc0]
    rax = t276;

    // 0x141c8e47d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2818;

    // 0x141c8e484: mov eax, ecx
    rax = t277;

    // 0x141c8e486: and eax, 0x7ffff
    rax = t278;

    // 0x141c8e48b: shl rax, 9
    rax = t279;

    // 0x141c8e48f: and ecx, 0xf80000
    rcx = t280;

    // 0x141c8e495: shl rcx, 9
    rcx = t281;

    // 0x141c8e499: or rcx, rax
    rcx = t282;

    // 0x141c8e49c: mov r8, rcx
    r8 = v6616;

    // 0x141c8e4a9: mov r10, qword ptr [rbp - 0x80]
    r10 = v2967;

    // 0x141c8e4ad: and rcx, r10
    rcx = t283;

    // 0x141c8e4b0: shr r10, 0x27
    r10 = t284;

    // 0x141c8e4b4: shr r8, 1
    r8 = t285;

    // 0x141c8e4b7: lea eax, [r10 + r8]
    rax = t286;

    // 0x141c8e4bb: and r10d, r8d
    r10 = t287;

    // 0x141c8e4be: sub eax, r10d
    rax = t288;

    // 0x141c8e4c1: shl rax, 0x27
    rax = t289;

    // 0x141c8e4c5: or rcx, rax
    rcx = t290;

    // 0x141c8e4c8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3006;

    // 0x141c8e4cc: sub rdi, rcx
    rdi = t291;

    // 0x141c8e4cf: mov rax, qword ptr [rbp - 0x58]
    rax = v4545;

    // 0x141c8e4d3: imul rax, rdi
    rax = t292;

    // 0x141c8e4d7: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3071;

    // 0x141c8e4de: sub r10, rcx
    r10 = t293;

    // 0x141c8e4e1: add rcx, rax
    rcx = t294;

    // 0x141c8e4e4: sub r10, rax
    r10 = t295;

    // 0x141c8e4e7: sub rdi, rax
    rdi = t296;

    // 0x141c8e4ea: imul r10, qword ptr [rbp - 0x38]
    r10 = t297;

    // 0x141c8e4ef: add rcx, r10
    rcx = t298;

    // 0x141c8e4f2: sub rdi, r10
    rdi = t299;

    // 0x141c8e4f5: or r11, rbx
    r11 = t300;

    // 0x141c8e4f8: imul rdi, r11
    rdi = t301;

    // 0x141c8e4fc: add rdi, rcx
    rdi = t302;

    // 0x141c8e503: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2941;

    // 0x141c8e507: mov r10, rdi
    r10 = v6784;

    // 0x141c8e50a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3058;

    // 0x141c8e511: sub r10, r8
    r10 = t303;

    // 0x141c8e514: imul r10, r15
    r10 = t304;

    // 0x141c8e518: mov rax, qword ptr [rbp - 0x10]
    rax = v3032;

    // 0x141c8e51c: sub rax, r9
    rax = t305;

    // 0x141c8e51f: imul rax, r15
    rax = t306;

    // 0x141c8e523: add rax, r9
    rax = t307;

    // 0x141c8e54e: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3045;

    // 0x141c8e555: imul rax, rcx
    rax = t308;

    // 0x141c8e559: add rcx, r11
    rcx = t309;

    // 0x141c8e55c: imul r13, rcx
    r13 = t310;

    // 0x141c8e560: add rax, r11
    rax = t311;

    // 0x141c8e563: sub rax, r13
    rax = t312;

    // 0x141c8e566: imul rax, qword ptr [rbp - 8]
    rax = t313;

    // 0x141c8e56b: sub rcx, r13
    rcx = t314;

    // 0x141c8e56e: sub rcx, rax
    rcx = t315;

    // 0x141c8e571: add r13, r15
    r13 = t316;

    // 0x141c8e574: add r13, rax
    r13 = t317;

    // 0x141c8e577: imul rcx, rbx
    rcx = t318;

    // 0x141c8e57b: add r13, rcx
    r13 = t319;

    // 0x141c8e57e: add r10, r8
    r10 = t320;

    // 0x141c8e581: add r8, r11
    r8 = t321;

    // 0x141c8e584: imul r8, rdx
    r8 = t322;

    // 0x141c8e592: mov r9, rdi
    r9 = v6784;

    // 0x141c8e595: mov rcx, rdi
    rcx = v6784;

    // 0x141c8e598: and rcx, rdx
    rcx = t323;

    // 0x141c8e59b: add rcx, rcx
    rcx = t324;

    // 0x141c8e59e: add rdx, rdi
    rdx = t325;

    // 0x141c8e5a1: mov rdi, rdx
    rdi = v6980;

    // 0x141c8e5a4: sub rdx, rcx
    rdx = t326;

    // 0x141c8e5b1: mov rcx, r9
    rcx = v6961;

    // 0x141c8e5b4: and rcx, rsi
    rcx = t327;

    // 0x141c8e5b7: and rdi, rsi
    rdi = t328;

    // 0x141c8e5ba: and rdx, rsi
    rdx = t329;

    // 0x141c8e5bd: mov rsi, r9
    rsi = v6961;

    // 0x141c8e5c0: shr rsi, 0x25
    rsi = t330;

    // 0x141c8e5c4: shr r9, 0x24
    r9 = t331;

    // 0x141c8e5c8: and r9d, 0x21069e2
    r9 = t332;

    // 0x141c8e5d4: seta al
    rax = t333;

    // 0x141c8e5d7: or eax, r9d
    rax = t334;

    // 0x141c8e5dd: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x141c8e5e4: mov r9, qword ptr [rbp - 0x20]
    r9 = v6033;

    // 0x141c8e5f3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6512;

    // 0x141c8e602: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6562;

    // 0x141c8e60d: mov rdi, qword ptr [rbp - 0x70]
    rdi = v6765;

    // 0x141c8e618: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6353;

    // 0x141c8e623: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6816;

    // 0x141c8e635: mov r12, rcx
    r12 = v7080;

    // 0x141c8e638: adc esi, 0
    rsi = t335;

    // 0x141c8e63b: sub esi, eax
    rsi = t336;

    // 0x141c8e63d: add rdx, r11
    rdx = t337;

    // 0x141c8e640: add esi, 0x10834f1
    rsi = t338;

    // 0x141c8e646: shl rsi, 0x25
    rsi = t339;

    // 0x141c8e64a: add rdx, rsi
    rdx = t340;

    // 0x141c8e64d: sub rdx, r8
    rdx = t341;

    // 0x141c8e650: imul rdx, rbx
    rdx = t342;

    // 0x141c8e654: add r8, r15
    r8 = t343;

    // 0x141c8e657: add r8, rdx
    r8 = t344;

    // 0x141c8e661: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2805;

    // 0x141c8e668: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5454;

    // 0x141c8e66c: add rcx, rdx
    rcx = t345;

    // 0x141c8e679: sub rax, rcx
    rax = t346;

    // 0x141c8e67c: mov rsi, rcx
    rsi = v7299;

    // 0x141c8e689: add rcx, rsi
    rcx = t347;

    // 0x141c8e68c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5923;

    // 0x141c8e693: imul rax, r10
    rax = t348;

    // 0x141c8e697: add rcx, rax
    rcx = t349;

    // 0x141c8e6af: add rax, qword ptr [rbp - 0x48]
    rax = t350;

    // 0x141c8e6c5: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4545;

    // 0x141c8e6c9: imul rax, rcx
    rax = t351;

    // 0x141c8e6d7: imul rdx, rcx
    rdx = t352;

    // 0x141c8e6e5: add rcx, rdx
    rcx = t353;

    // 0x141c8e6e8: imul rcx, qword ptr [rbp - 0x38]
    rcx = t354;

    // 0x141c8e6ed: sub rdx, rcx
    rdx = t355;

    // 0x141c8e6fa: add rsi, rdx
    rsi = t356;

    // 0x141c8e6fd: imul rsi, qword ptr [rbp - 0x30]
    rsi = v7421;

    // 0x141c8e702: sub rdx, rsi
    rdx = t357;

    // 0x141c8e70f: add rdi, rdx
    rdi = t358;

    // 0x141c8e712: imul rdi, qword ptr [rbp - 8]
    rdi = t359;

    // 0x141c8e717: sub rdx, rdi
    rdx = t360;

    // 0x141c8e724: add r8, rdx
    r8 = t361;

    // 0x141c8e727: imul r8, qword ptr [rbp - 0x28]
    r8 = v7465;

    // 0x141c8e72c: sub rdx, r8
    rdx = t362;

    // 0x141c8e739: add rdx, r11
    rdx = t363;

    // 0x141c8e73c: add rdx, 0x44453
    rdx = t364;

    // 0x141c8e743: imul rdx, r10
    rdx = t365;

    // 0x141c8e747: add rax, qword ptr [rbp - 0x98]
    rax = t366;

    // 0x141c8e74e: add rax, rcx
    rax = t367;

    // 0x141c8e751: add rax, rsi
    rax = t368;

    // 0x141c8e754: add rax, rdi
    rax = t369;

    // 0x141c8e757: add rax, r8
    rax = t370;

    // 0x141c8e75a: add rax, rdx
    rax = t371;

    // 0x141c8e767: add rcx, rax
    rcx = t372;

    // 0x141c8e76a: add rcx, r9
    rcx = t373;

    // 0x141c8e774: pop rbp
    rbp = v2057;

    // 0x1404744d4: mov rsp, r12
    rsp = v7204;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6289;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6458;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7117;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6939;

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
    rax = v7141;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7154;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7167;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7180;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6931;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7276;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008ed4e: mov rax, rcx
    rax = v7599;

    // 0x14008ed51: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008ed5b: mov r10, rdx
    r10 = v7655;

    // 0x14008ed5e: imul r10, r9
    r10 = t374;

    // 0x14008ed62: mov r11, r10
    r11 = v7715;

    // 0x14008ed65: shr r11, 0x20
    r11 = t375;

    // 0x14008ed69: mov rcx, r10
    rcx = v7715;

    // 0x14008ed6c: shr rcx, 0x3c
    rcx = t376;

    // 0x14008ed70: shr r11, cl
    r11 = t377;

    // 0x14008ed73: xor r11, r10
    r11 = t378;

    // 0x14008ed76: imul r11, r9
    r11 = t379;

    // 0x14008ed7a: xor r11, rdx
    r11 = t380;

    // 0x14008ed7d: shl rax, 0x1c
    rax = t381;

    // 0x14008ed81: or rax, r8
    rax = t382;

    // 0x14008ed84: mov bl, byte ptr [rax + 8]
    rbx = t383;

    // 0x14008ed87: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x14008ed9a: imul rax, r11
    rax = t384;

    // 0x14008eda8: xor rcx, rdx
    rcx = t385;

    // 0x14008edab: xor rcx, rax
    rcx = t386;

    // 0x14008edb8: imul rax, r11
    rax = t387;

    // 0x14008edc3: sub rdx, rax
    rdx = t388;

    // 0x14008edc6: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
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
    *(uint8_t*)0x7fff001fee77 = t396;
    *(uint8_t*)0x7fff001fee76 = t397;
    *(uint8_t*)0x7fff001fee75 = t398;
    *(uint8_t*)0x7fff001fee74 = t399;
    *(uint8_t*)0x7fff001fee73 = t400;
    *(uint8_t*)0x7fff001fee72 = t401;
    *(uint8_t*)0x7fff001fee71 = t402;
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
    *(uint8_t*)0x7fff001fee97 = t403;
    *(uint8_t*)0x7fff001fee96 = t404;
    *(uint8_t*)0x7fff001fee95 = t405;
    *(uint8_t*)0x7fff001fee94 = t406;
    *(uint8_t*)0x7fff001fee93 = t407;
    *(uint8_t*)0x7fff001fee92 = t408;
    *(uint8_t*)0x7fff001fee91 = t409;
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
    *(uint8_t*)0x7fff001feecf = t410;
    *(uint8_t*)0x7fff001feece = t411;
    *(uint8_t*)0x7fff001feecd = t412;
    *(uint8_t*)0x7fff001feecc = t413;
    *(uint8_t*)0x7fff001feecb = t414;
    *(uint8_t*)0x7fff001feeca = t415;
    *(uint8_t*)0x7fff001feec9 = t416;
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
    *(uint8_t*)0x7fff001fee27 = t417;
    *(uint8_t*)0x7fff001fee26 = t418;
    *(uint8_t*)0x7fff001fee25 = t419;
    *(uint8_t*)0x7fff001fee24 = t420;
    *(uint8_t*)0x7fff001fee23 = t421;
    *(uint8_t*)0x7fff001fee22 = t422;
    *(uint8_t*)0x7fff001fee21 = t423;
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
    *(uint8_t*)0x7fff001fef2f = t424;
    *(uint8_t*)0x7fff001fef2e = t425;
    *(uint8_t*)0x7fff001fef2d = t426;
    *(uint8_t*)0x7fff001fef2c = t427;
    *(uint8_t*)0x7fff001fef2b = t428;
    *(uint8_t*)0x7fff001fef2a = t429;
    *(uint8_t*)0x7fff001fef29 = t430;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t431;
    *(uint8_t*)0x7fff001fef3e = t432;
    *(uint8_t*)0x7fff001fef3d = t433;
    *(uint8_t*)0x7fff001fef3c = t434;
    *(uint8_t*)0x7fff001fef3b = t435;
    *(uint8_t*)0x7fff001fef3a = t436;
    *(uint8_t*)0x7fff001fef39 = t437;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t438;
    *(uint8_t*)0x7fff001fef46 = t439;
    *(uint8_t*)0x7fff001fef45 = t440;
    *(uint8_t*)0x7fff001fef44 = t441;
    *(uint8_t*)0x7fff001fef43 = t442;
    *(uint8_t*)0x7fff001fef42 = t443;
    *(uint8_t*)0x7fff001fef41 = t444;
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
    *(uint8_t*)0x7fff001fef67 = t445;
    *(uint8_t*)0x7fff001fef66 = t446;
    *(uint8_t*)0x7fff001fef65 = t447;
    *(uint8_t*)0x7fff001fef64 = t448;
    *(uint8_t*)0x7fff001fef63 = t449;
    *(uint8_t*)0x7fff001fef62 = t450;
    *(uint8_t*)0x7fff001fef61 = t451;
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
    *(uint8_t*)0x7fff001fef97 = t452;
    *(uint8_t*)0x7fff001fef96 = t453;
    *(uint8_t*)0x7fff001fef95 = t454;
    *(uint8_t*)0x7fff001fef94 = t455;
    *(uint8_t*)0x7fff001fef93 = t456;
    *(uint8_t*)0x7fff001fef92 = t457;
    *(uint8_t*)0x7fff001fef91 = t458;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t459;
    *(uint8_t*)0x7fff001fef9e = t460;
    *(uint8_t*)0x7fff001fef9d = t461;
    *(uint8_t*)0x7fff001fef9c = t462;
    *(uint8_t*)0x7fff001fef9b = t463;
    *(uint8_t*)0x7fff001fef9a = t464;
    *(uint8_t*)0x7fff001fef99 = t465;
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
    *(uint8_t*)0x7fff001fefb7 = t466;
    *(uint8_t*)0x7fff001fefb6 = t467;
    *(uint8_t*)0x7fff001fefb5 = t468;
    *(uint8_t*)0x7fff001fefb4 = t469;
    *(uint8_t*)0x7fff001fefb3 = t470;
    *(uint8_t*)0x7fff001fefb2 = t471;
    *(uint8_t*)0x7fff001fefb1 = t472;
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

    // 0x140491711: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142967242: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142967250: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142967265: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141c8d814: push rbp
    *(uint8_t*)0x7fff001fee37 = t445;
    *(uint8_t*)0x7fff001fee36 = t446;
    *(uint8_t*)0x7fff001fee35 = t447;
    *(uint8_t*)0x7fff001fee34 = t448;
    *(uint8_t*)0x7fff001fee33 = t449;
    *(uint8_t*)0x7fff001fee32 = t450;
    *(uint8_t*)0x7fff001fee31 = t451;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c8d823: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xb1;
    *(uint8_t*)0x7fff001fed96 = 0xd3;
    *(uint8_t*)0x7fff001fed95 = 0xd1;
    *(uint8_t*)0x7fff001fed94 = 0xcd;
    *(uint8_t*)0x7fff001fed93 = 0x65;
    *(uint8_t*)0x7fff001fed92 = 0xef;
    *(uint8_t*)0x7fff001fed91 = 0xfe;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x141c8d82f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t473;
    *(uint8_t*)0x7fff001feda6 = t474;
    *(uint8_t*)0x7fff001feda5 = t475;
    *(uint8_t*)0x7fff001feda4 = t476;
    *(uint8_t*)0x7fff001feda3 = t477;
    *(uint8_t*)0x7fff001feda2 = t478;
    *(uint8_t*)0x7fff001feda1 = t479;
    *(uint64_t*)0x7fff001feda0 = v2818;

    // 0x141c8d83b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t480;
    *(uint8_t*)0x7fff001fed56 = t481;
    *(uint8_t*)0x7fff001fed55 = t482;
    *(uint8_t*)0x7fff001fed54 = t483;
    *(uint8_t*)0x7fff001fed53 = t484;
    *(uint8_t*)0x7fff001fed52 = t485;
    *(uint8_t*)0x7fff001fed51 = t486;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x141c8d847: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2844;

    // 0x141c8d874: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xa49d756208b93f7e;

    // 0x141c8d8af: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t487;
    *(uint8_t*)0x7fff001fedbe = t488;
    *(uint8_t*)0x7fff001fedbd = t489;
    *(uint8_t*)0x7fff001fedbc = t490;
    *(uint8_t*)0x7fff001fedbb = t491;
    *(uint8_t*)0x7fff001fedba = t492;
    *(uint8_t*)0x7fff001fedb9 = t493;
    *(uint64_t*)0x7fff001fedb8 = v2941;

    // 0x141c8d8bb: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2954;

    // 0x141c8d8ca: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t494;
    *(uint8_t*)0x7fff001fedb6 = t495;
    *(uint8_t*)0x7fff001fedb5 = t496;
    *(uint8_t*)0x7fff001fedb4 = t497;
    *(uint8_t*)0x7fff001fedb3 = t498;
    *(uint8_t*)0x7fff001fedb2 = t499;
    *(uint8_t*)0x7fff001fedb1 = t500;
    *(uint64_t*)0x7fff001fedb0 = v2967;

    // 0x141c8d8d6: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2980;

    // 0x141c8d8e5: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t501;
    *(uint8_t*)0x7fff001fee06 = t502;
    *(uint8_t*)0x7fff001fee05 = t503;
    *(uint8_t*)0x7fff001fee04 = t504;
    *(uint8_t*)0x7fff001fee03 = t505;
    *(uint8_t*)0x7fff001fee02 = t506;
    *(uint8_t*)0x7fff001fee01 = t507;
    *(uint64_t*)0x7fff001fee00 = v2993;

    // 0x141c8d8f1: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t508;
    *(uint8_t*)0x7fff001fedc6 = t509;
    *(uint8_t*)0x7fff001fedc5 = t510;
    *(uint8_t*)0x7fff001fedc4 = t511;
    *(uint8_t*)0x7fff001fedc3 = t512;
    *(uint8_t*)0x7fff001fedc2 = t513;
    *(uint8_t*)0x7fff001fedc1 = t514;
    *(uint64_t*)0x7fff001fedc0 = v3006;

    // 0x141c8d8fd: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = t515;
    *(uint8_t*)0x7fff001fed86 = t516;
    *(uint8_t*)0x7fff001fed85 = t517;
    *(uint8_t*)0x7fff001fed84 = t518;
    *(uint8_t*)0x7fff001fed83 = t519;
    *(uint8_t*)0x7fff001fed82 = t520;
    *(uint8_t*)0x7fff001fed81 = t521;
    *(uint64_t*)0x7fff001fed80 = v3019;

    // 0x141c8d90c: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t522;
    *(uint8_t*)0x7fff001fee26 = t523;
    *(uint8_t*)0x7fff001fee25 = t524;
    *(uint8_t*)0x7fff001fee24 = t525;
    *(uint8_t*)0x7fff001fee23 = t526;
    *(uint8_t*)0x7fff001fee22 = t527;
    *(uint8_t*)0x7fff001fee21 = t528;
    *(uint64_t*)0x7fff001fee20 = v3032;

    // 0x141c8d918: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t529;
    *(uint8_t*)0x7fff001fed6e = t530;
    *(uint8_t*)0x7fff001fed6d = t531;
    *(uint8_t*)0x7fff001fed6c = t532;
    *(uint8_t*)0x7fff001fed6b = t533;
    *(uint8_t*)0x7fff001fed6a = t534;
    *(uint8_t*)0x7fff001fed69 = t535;
    *(uint64_t*)0x7fff001fed68 = v3045;

    // 0x141c8d927: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = t536;
    *(uint8_t*)0x7fff001fed4e = t537;
    *(uint8_t*)0x7fff001fed4d = t538;
    *(uint8_t*)0x7fff001fed4c = t539;
    *(uint8_t*)0x7fff001fed4b = t540;
    *(uint8_t*)0x7fff001fed4a = t541;
    *(uint8_t*)0x7fff001fed49 = t542;
    *(uint64_t*)0x7fff001fed48 = v3058;

    // 0x141c8d936: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x3f;
    *(uint8_t*)0x7fff001fed5e = 0x53;
    *(uint8_t*)0x7fff001fed5d = 0x87;
    *(uint8_t*)0x7fff001fed5c = 0x5e;
    *(uint8_t*)0x7fff001fed5b = 0x3b;
    *(uint8_t*)0x7fff001fed5a = 0x25;
    *(uint8_t*)0x7fff001fed59 = 0x5f;
    *(uint64_t*)0x7fff001fed58 = v3071;

    // 0x141c8d947: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fed47 = t508;
    *(uint8_t*)0x7fff001fed46 = t509;
    *(uint8_t*)0x7fff001fed45 = t510;
    *(uint8_t*)0x7fff001fed44 = t511;
    *(uint8_t*)0x7fff001fed43 = t512;
    *(uint8_t*)0x7fff001fed42 = t513;
    *(uint8_t*)0x7fff001fed41 = t514;
    *(uint64_t*)0x7fff001fed40 = v3006;

    // 0x141c8d97f: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fed47 = t543;
    *(uint8_t*)0x7fff001fed46 = t544;
    *(uint8_t*)0x7fff001fed45 = t545;
    *(uint8_t*)0x7fff001fed44 = t546;
    *(uint8_t*)0x7fff001fed43 = t547;
    *(uint8_t*)0x7fff001fed42 = t548;
    *(uint8_t*)0x7fff001fed41 = t549;
    *(uint64_t*)0x7fff001fed40 = v2919;

    // 0x141c8d9b7: mov qword ptr [r10 + r8], rdx
    *(uint8_t*)0x7fff001fed47 = t501;
    *(uint8_t*)0x7fff001fed46 = t502;
    *(uint8_t*)0x7fff001fed45 = t503;
    *(uint8_t*)0x7fff001fed44 = t504;
    *(uint8_t*)0x7fff001fed43 = t505;
    *(uint8_t*)0x7fff001fed42 = t506;
    *(uint8_t*)0x7fff001fed41 = t507;
    *(uint64_t*)0x7fff001fed40 = v2993;

    // 0x141c8d9ef: mov qword ptr [r10 + r8], r15
    *(uint64_t*)0x7fff001fed40 = v2844;

    // 0x141c8da27: mov qword ptr [r10 + r8], rsi
    *(uint8_t*)0x7fff001fed47 = t487;
    *(uint8_t*)0x7fff001fed46 = t488;
    *(uint8_t*)0x7fff001fed45 = t489;
    *(uint8_t*)0x7fff001fed44 = t490;
    *(uint8_t*)0x7fff001fed43 = t491;
    *(uint8_t*)0x7fff001fed42 = t492;
    *(uint8_t*)0x7fff001fed41 = t493;
    *(uint64_t*)0x7fff001fed40 = v2941;

    // 0x141c8da5f: mov qword ptr [r10 + r8], rbx
    *(uint8_t*)0x7fff001fed47 = t529;
    *(uint8_t*)0x7fff001fed46 = t530;
    *(uint8_t*)0x7fff001fed45 = t531;
    *(uint8_t*)0x7fff001fed44 = t532;
    *(uint8_t*)0x7fff001fed43 = t533;
    *(uint8_t*)0x7fff001fed42 = t534;
    *(uint8_t*)0x7fff001fed41 = t535;
    *(uint64_t*)0x7fff001fed40 = v3045;

    // 0x141c8da97: mov qword ptr [r10 + r8], r13
    *(uint8_t*)0x7fff001fed47 = t515;
    *(uint8_t*)0x7fff001fed46 = t516;
    *(uint8_t*)0x7fff001fed45 = t517;
    *(uint8_t*)0x7fff001fed44 = t518;
    *(uint8_t*)0x7fff001fed43 = t519;
    *(uint8_t*)0x7fff001fed42 = t520;
    *(uint8_t*)0x7fff001fed41 = t521;
    *(uint64_t*)0x7fff001fed40 = v3019;

    // 0x141c8dad3: mov qword ptr [r10 + r8], rdx
    *(uint8_t*)0x7fff001fed47 = t550;
    *(uint8_t*)0x7fff001fed46 = t551;
    *(uint8_t*)0x7fff001fed45 = t552;
    *(uint8_t*)0x7fff001fed44 = t553;
    *(uint8_t*)0x7fff001fed43 = t554;
    *(uint8_t*)0x7fff001fed42 = t555;
    *(uint8_t*)0x7fff001fed41 = t556;
    *(uint64_t*)0x7fff001fed40 = v3520;

    // 0x141c8daf4: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3544;

    // 0x141c8db05: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xf0;
    *(uint64_t*)0x7fff001feda8 = v2857;

    // 0x141c8db34: mov qword ptr [r8 + rbx], r10
    *(uint64_t*)0x7fff001fed40 = v3607;

    // 0x141c8db38: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0xac;
    *(uint8_t*)0x7fff001fed76 = 0x11;
    *(uint8_t*)0x7fff001fed75 = 0x51;
    *(uint8_t*)0x7fff001fed74 = 0xda;
    *(uint8_t*)0x7fff001fed73 = 0x8f;
    *(uint8_t*)0x7fff001fed72 = 0xf9;
    *(uint8_t*)0x7fff001fed71 = 0x6c;
    *(uint64_t*)0x7fff001fed70 = v3594;

    // 0x141c8db8f: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x1c5b8aae0bb08aaa;

    // 0x141c8dba2: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x4090888acb00ffc4;

    // 0x141c8dbb6: mov qword ptr [r11 + r8], rbx
    *(uint8_t*)0x7fff001fed47 = 0xac;
    *(uint8_t*)0x7fff001fed46 = 0x11;
    *(uint8_t*)0x7fff001fed45 = 0x51;
    *(uint8_t*)0x7fff001fed44 = 0xda;
    *(uint8_t*)0x7fff001fed43 = 0x8f;
    *(uint8_t*)0x7fff001fed42 = 0xf9;
    *(uint8_t*)0x7fff001fed41 = 0x6c;
    *(uint64_t*)0x7fff001fed40 = v3594;

    // 0x141c8dbc4: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x4090888acb00ffc3;

    // 0x141c8dc20: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3754;

    // 0x141c8dc51: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v3788;

    // 0x141c8dc58: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3947;

    // 0x141c8dcbb: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v4058;

    // 0x141c8dced: mov ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x141c8dd14: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141c8dd23: mov ecx, edx
    *(bytes<0>*)<sym> = t558;

    // 0x141c8dd62: mov ecx, edx
    *(bytes<0>*)<sym> = t559;

    // 0x141c8dda1: mov ecx, r11d
    *(bytes<0>*)<sym> = t560;

    // 0x141c8ddeb: mov ecx, edx
    *(bytes<0>*)<sym> = t561;

    // 0x141c8de06: cmp r13, rax
    *(bytes<0>*)<sym> = t562;

    // 0x141c8de3d: mov ecx, edx
    *(bytes<0>*)<sym> = t563;

    // 0x141c8de42: and esi, r15d
    *(bytes<0>*)<sym> = t564;

    // 0x141c8de45: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t565;
    *(uint8_t*)0x7fff001fedde = t566;
    *(uint8_t*)0x7fff001feddd = t567;
    *(uint8_t*)0x7fff001feddc = t568;
    *(uint8_t*)0x7fff001feddb = t569;
    *(uint8_t*)0x7fff001fedda = t570;
    *(uint8_t*)0x7fff001fedd9 = t571;
    *(uint64_t*)0x7fff001fedd8 = v4545;

    // 0x141c8de73: mov ecx, edx
    *(bytes<0>*)<sym> = t572;

    // 0x141c8deb2: mov ecx, edx
    *(bytes<0>*)<sym> = t573;

    // 0x141c8ded7: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4724;

    // 0x141c8df16: mov ecx, r11d
    *(bytes<0>*)<sym> = t574;

    // 0x141c8df33: cmp r13, rcx
    *(bytes<0>*)<sym> = t575;

    // 0x141c8df40: movzx ecx, dil
    *(bytes<0>*)<sym> = t576;
    *(bytes<0>*)<sym> = t577;

    // 0x141c8df44: and r8d, ecx
    *(bytes<0>*)<sym> = t578;

    // 0x141c8df47: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t579;
    *(uint8_t*)0x7fff001fedfe = t580;
    *(uint8_t*)0x7fff001fedfd = t581;
    *(uint8_t*)0x7fff001fedfc = t582;
    *(uint8_t*)0x7fff001fedfb = t583;
    *(uint8_t*)0x7fff001fedfa = t584;
    *(uint8_t*)0x7fff001fedf9 = t585;
    *(uint64_t*)0x7fff001fedf8 = v4854;

    // 0x141c8df71: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x141c8dfb2: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3968;

    // 0x141c8dfc5: mov ecx, edx
    *(bytes<0>*)<sym> = t587;

    // 0x141c8dffe: mov ecx, edx
    *(bytes<0>*)<sym> = t588;

    // 0x141c8e03d: mov ecx, edx
    *(bytes<0>*)<sym> = t589;

    // 0x141c8e073: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5228;

    // 0x141c8e07b: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t590;
    *(uint8_t*)0x7fff001fee16 = t591;
    *(uint8_t*)0x7fff001fee15 = t592;
    *(uint8_t*)0x7fff001fee14 = t593;
    *(uint8_t*)0x7fff001fee13 = t594;
    *(uint8_t*)0x7fff001fee12 = t595;
    *(uint8_t*)0x7fff001fee11 = t596;
    *(uint64_t*)0x7fff001fee10 = v5241;

    // 0x141c8e0a9: mov ecx, edx
    *(bytes<0>*)<sym> = t597;

    // 0x141c8e0c0: mov qword ptr [rcx + rdx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xed;
    *(uint64_t*)0x7fff001ff008 = v5314;

    // 0x141c8e0dd: cmp r14, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x141c8e109: mov ecx, edx
    *(bytes<0>*)<sym> = t599;

    // 0x141c8e10e: movzx eax, sil
    *(bytes<0>*)<sym> = t600;
    *(bytes<0>*)<sym> = t601;

    // 0x141c8e112: and r9d, eax
    *(bytes<0>*)<sym> = t602;

    // 0x141c8e118: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t603;
    *(uint8_t*)0x7fff001fee2e = t604;
    *(uint8_t*)0x7fff001fee2d = t605;
    *(uint8_t*)0x7fff001fee2c = t606;
    *(uint8_t*)0x7fff001fee2b = t607;
    *(uint8_t*)0x7fff001fee2a = t608;
    *(uint8_t*)0x7fff001fee29 = t609;
    *(uint64_t*)0x7fff001fee28 = v5423;

    // 0x141c8e126: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t610;
    *(uint8_t*)0x7fff001fede6 = t611;
    *(uint8_t*)0x7fff001fede5 = t612;
    *(uint8_t*)0x7fff001fede4 = t613;
    *(uint8_t*)0x7fff001fede3 = t614;
    *(uint8_t*)0x7fff001fede2 = t615;
    *(uint8_t*)0x7fff001fede1 = t616;
    *(uint64_t*)0x7fff001fede0 = v5454;

    // 0x141c8e16d: mov ecx, edx
    *(bytes<0>*)<sym> = t617;

    // 0x141c8e198: mov ecx, edx
    *(bytes<0>*)<sym> = t618;

    // 0x141c8e1d1: mov ecx, edx
    *(bytes<0>*)<sym> = t619;

    // 0x141c8e222: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5758;

    // 0x141c8e254: mov ecx, r11d
    *(bytes<0>*)<sym> = t620;

    // 0x141c8e273: cmp rbx, rcx
    *(bytes<0>*)<sym> = t621;

    // 0x141c8e29c: mov ecx, edx
    *(bytes<0>*)<sym> = t622;

    // 0x141c8e2a1: movzx eax, r10b
    *(bytes<0>*)<sym> = t623;
    *(bytes<0>*)<sym> = t624;

    // 0x141c8e2a5: and ebx, eax
    *(bytes<0>*)<sym> = t625;

    // 0x141c8e2b1: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t626;
    *(uint8_t*)0x7fff001fedee = t627;
    *(uint8_t*)0x7fff001feded = t628;
    *(uint8_t*)0x7fff001fedec = t629;
    *(uint8_t*)0x7fff001fedeb = t630;
    *(uint8_t*)0x7fff001fedea = t631;
    *(uint8_t*)0x7fff001fede9 = t632;
    *(uint64_t*)0x7fff001fede8 = v5941;

    // 0x141c8e2f0: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t633;
    *(uint8_t*)0x7fff001fee16 = t634;
    *(uint8_t*)0x7fff001fee15 = t635;
    *(uint8_t*)0x7fff001fee14 = t636;
    *(uint8_t*)0x7fff001fee13 = t637;
    *(uint8_t*)0x7fff001fee12 = t638;
    *(uint8_t*)0x7fff001fee11 = t639;
    *(uint64_t*)0x7fff001fee10 = v6033;

    // 0x141c8e2fc: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t640;
    *(uint8_t*)0x7fff001fedfe = t641;
    *(uint8_t*)0x7fff001fedfd = t642;
    *(uint8_t*)0x7fff001fedfc = t643;
    *(uint8_t*)0x7fff001fedfb = t644;
    *(uint8_t*)0x7fff001fedfa = t645;
    *(uint8_t*)0x7fff001fedf9 = t646;
    *(uint64_t*)0x7fff001fedf8 = v6054;

    // 0x141c8e335: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x4c;
    *(uint8_t*)0x7fff001fedf6 = 0x11;
    *(uint8_t*)0x7fff001fedf5 = 0xce;
    *(uint8_t*)0x7fff001fedf4 = 0x62;
    *(uint8_t*)0x7fff001fedf3 = 0x8f;
    *(uint8_t*)0x7fff001fedf2 = 0x7e;
    *(uint8_t*)0x7fff001fedf1 = 0x6f;
    *(uint64_t*)0x7fff001fedf0 = v6103;

    // 0x141c8e3a6: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t647;
    *(uint8_t*)0x7fff001fed8e = t648;
    *(uint8_t*)0x7fff001fed8d = t649;
    *(uint8_t*)0x7fff001fed8c = t650;
    *(uint8_t*)0x7fff001fed8b = t651;
    *(uint8_t*)0x7fff001fed8a = t652;
    *(uint8_t*)0x7fff001fed89 = t653;
    *(uint64_t*)0x7fff001fed88 = v5923;

    // 0x141c8e3e7: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t654;
    *(uint8_t*)0x7fff001fee1e = t655;
    *(uint8_t*)0x7fff001fee1d = t656;
    *(uint8_t*)0x7fff001fee1c = t657;
    *(uint8_t*)0x7fff001fee1b = t658;
    *(uint8_t*)0x7fff001fee1a = t659;
    *(uint8_t*)0x7fff001fee19 = t660;
    *(uint64_t*)0x7fff001fee18 = v6353;

    // 0x141c8e3eb: and r10d, eax
    *(bytes<0>*)<sym> = t661;

    // 0x141c8e456: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t662;
    *(uint8_t*)0x7fff001fedce = t663;
    *(uint8_t*)0x7fff001fedcd = t664;
    *(uint8_t*)0x7fff001fedcc = t665;
    *(uint8_t*)0x7fff001fedcb = t666;
    *(uint8_t*)0x7fff001fedca = t667;
    *(uint8_t*)0x7fff001fedc9 = t668;
    *(uint64_t*)0x7fff001fedc8 = v6512;

    // 0x141c8e479: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t669;
    *(uint8_t*)0x7fff001fedd6 = t670;
    *(uint8_t*)0x7fff001fedd5 = t671;
    *(uint8_t*)0x7fff001fedd4 = t672;
    *(uint8_t*)0x7fff001fedd3 = t673;
    *(uint8_t*)0x7fff001fedd2 = t674;
    *(uint8_t*)0x7fff001fedd1 = t675;
    *(uint64_t*)0x7fff001fedd0 = v6562;

    // 0x141c8e484: mov eax, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x141c8e486: and eax, 0x7ffff
    *(bytes<0>*)<sym> = t677;

    // 0x141c8e48f: and ecx, 0xf80000
    *(bytes<0>*)<sym> = t678;

    // 0x141c8e4b7: lea eax, [r10 + r8]
    *(bytes<0>*)<sym> = t679;

    // 0x141c8e4bb: and r10d, r8d
    *(bytes<0>*)<sym> = t680;

    // 0x141c8e4be: sub eax, r10d
    *(bytes<0>*)<sym> = t681;

    // 0x141c8e4ff: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t682;
    *(uint8_t*)0x7fff001fedc6 = t683;
    *(uint8_t*)0x7fff001fedc5 = t684;
    *(uint8_t*)0x7fff001fedc4 = t685;
    *(uint8_t*)0x7fff001fedc3 = t686;
    *(uint8_t*)0x7fff001fedc2 = t687;
    *(uint8_t*)0x7fff001fedc1 = t688;
    *(uint64_t*)0x7fff001fedc0 = v6765;

    // 0x141c8e526: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t689;
    *(uint8_t*)0x7fff001fee26 = t690;
    *(uint8_t*)0x7fff001fee25 = t691;
    *(uint8_t*)0x7fff001fee24 = t692;
    *(uint8_t*)0x7fff001fee23 = t693;
    *(uint8_t*)0x7fff001fee22 = t694;
    *(uint8_t*)0x7fff001fee21 = t695;
    *(uint64_t*)0x7fff001fee20 = v6816;

    // 0x141c8e5c8: and r9d, 0x21069e2
    *(bytes<0>*)<sym> = t696;

    // 0x141c8e5d1: cmp rdx, rdi
    *(bytes<0>*)<sym> = t697;

    // 0x141c8e5d7: or eax, r9d
    *(bytes<0>*)<sym> = t698;

    // 0x141c8e5da: cmp rdi, rcx
    *(bytes<0>*)<sym> = t699;

    // 0x141c8e5e8: mov qword ptr [rcx], r9
    *(uint8_t*)0x7fff001fee47 = t700;
    *(uint8_t*)0x7fff001fee46 = t701;
    *(uint8_t*)0x7fff001fee45 = t702;
    *(uint8_t*)0x7fff001fee44 = t703;
    *(uint8_t*)0x7fff001fee43 = t704;
    *(uint8_t*)0x7fff001fee42 = t705;
    *(uint8_t*)0x7fff001fee41 = t706;
    *(uint64_t*)0x7fff001fee40 = v7082;

    // 0x141c8e5eb: mov qword ptr [rcx + 8], r14
    *(uint8_t*)0x7fff001fee4f = t707;
    *(uint8_t*)0x7fff001fee4e = t708;
    *(uint8_t*)0x7fff001fee4d = t709;
    *(uint8_t*)0x7fff001fee4c = t710;
    *(uint8_t*)0x7fff001fee4b = t711;
    *(uint8_t*)0x7fff001fee4a = t712;
    *(uint8_t*)0x7fff001fee49 = t713;
    *(uint64_t*)0x7fff001fee48 = v6289;

    // 0x141c8e5ef: mov qword ptr [rcx + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t714;
    *(uint8_t*)0x7fff001fee76 = t715;
    *(uint8_t*)0x7fff001fee75 = t716;
    *(uint8_t*)0x7fff001fee74 = t717;
    *(uint8_t*)0x7fff001fee73 = t718;
    *(uint8_t*)0x7fff001fee72 = t719;
    *(uint8_t*)0x7fff001fee71 = t720;
    *(uint64_t*)0x7fff001fee70 = v6458;

    // 0x141c8e5f7: mov qword ptr [rcx + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t721;
    *(uint8_t*)0x7fff001fee8e = t722;
    *(uint8_t*)0x7fff001fee8d = t723;
    *(uint8_t*)0x7fff001fee8c = t724;
    *(uint8_t*)0x7fff001fee8b = t725;
    *(uint8_t*)0x7fff001fee8a = t726;
    *(uint8_t*)0x7fff001fee89 = t727;
    *(uint64_t*)0x7fff001fee88 = v7117;

    // 0x141c8e5fb: mov qword ptr [rcx + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t728;
    *(uint8_t*)0x7fff001feece = t729;
    *(uint8_t*)0x7fff001feecd = t730;
    *(uint8_t*)0x7fff001feecc = t731;
    *(uint8_t*)0x7fff001feecb = t732;
    *(uint8_t*)0x7fff001feeca = t733;
    *(uint8_t*)0x7fff001feec9 = t734;
    *(uint64_t*)0x7fff001feec8 = v6939;

    // 0x141c8e606: mov qword ptr [rcx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t735;
    *(uint8_t*)0x7fff001fef36 = t736;
    *(uint8_t*)0x7fff001fef35 = t737;
    *(uint8_t*)0x7fff001fef34 = t738;
    *(uint8_t*)0x7fff001fef33 = t739;
    *(uint8_t*)0x7fff001fef32 = t740;
    *(uint8_t*)0x7fff001fef31 = t741;
    *(uint64_t*)0x7fff001fef30 = v7141;

    // 0x141c8e611: mov qword ptr [rcx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t742;
    *(uint8_t*)0x7fff001fef46 = t743;
    *(uint8_t*)0x7fff001fef45 = t744;
    *(uint8_t*)0x7fff001fef44 = t745;
    *(uint8_t*)0x7fff001fef43 = t746;
    *(uint8_t*)0x7fff001fef42 = t747;
    *(uint8_t*)0x7fff001fef41 = t748;
    *(uint64_t*)0x7fff001fef40 = v7154;

    // 0x141c8e61c: mov qword ptr [rcx + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t749;
    *(uint8_t*)0x7fff001fef66 = t750;
    *(uint8_t*)0x7fff001fef65 = t751;
    *(uint8_t*)0x7fff001fef64 = t752;
    *(uint8_t*)0x7fff001fef63 = t753;
    *(uint8_t*)0x7fff001fef62 = t754;
    *(uint8_t*)0x7fff001fef61 = t755;
    *(uint64_t*)0x7fff001fef60 = v7167;

    // 0x141c8e627: mov qword ptr [rcx + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t756;
    *(uint8_t*)0x7fff001fef96 = t757;
    *(uint8_t*)0x7fff001fef95 = t758;
    *(uint8_t*)0x7fff001fef94 = t759;
    *(uint8_t*)0x7fff001fef93 = t760;
    *(uint8_t*)0x7fff001fef92 = t761;
    *(uint8_t*)0x7fff001fef91 = t762;
    *(uint64_t*)0x7fff001fef90 = v7180;

    // 0x141c8e62e: mov qword ptr [rcx + 0x158], r13
    *(uint8_t*)0x7fff001fef9f = t763;
    *(uint8_t*)0x7fff001fef9e = t764;
    *(uint8_t*)0x7fff001fef9d = t765;
    *(uint8_t*)0x7fff001fef9c = t766;
    *(uint8_t*)0x7fff001fef9b = t767;
    *(uint8_t*)0x7fff001fef9a = t768;
    *(uint8_t*)0x7fff001fef99 = t769;
    *(uint64_t*)0x7fff001fef98 = v6931;

    // 0x141c8e638: adc esi, 0
    *(bytes<0>*)<sym> = t770;

    // 0x141c8e63b: sub esi, eax
    *(bytes<0>*)<sym> = t771;

    // 0x141c8e640: add esi, 0x10834f1
    *(bytes<0>*)<sym> = t772;

    // 0x141c8e65a: mov qword ptr [rcx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t773;
    *(uint8_t*)0x7fff001fefb6 = t774;
    *(uint8_t*)0x7fff001fefb5 = t775;
    *(uint8_t*)0x7fff001fefb4 = t776;
    *(uint8_t*)0x7fff001fefb3 = t777;
    *(uint8_t*)0x7fff001fefb2 = t778;
    *(uint8_t*)0x7fff001fefb1 = t779;
    *(uint64_t*)0x7fff001fefb0 = v7276;

    // 0x141c8e69a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t780;
    *(uint8_t*)0x7fff001fefde = t781;
    *(uint8_t*)0x7fff001fefdd = t782;
    *(uint8_t*)0x7fff001fefdc = t783;
    *(uint8_t*)0x7fff001fefdb = t784;
    *(uint8_t*)0x7fff001fefda = t785;
    *(uint8_t*)0x7fff001fefd9 = t786;
    *(uint64_t*)0x7fff001fefd8 = v7335;

    // 0x141c8e6b3: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t787;
    *(uint8_t*)0x7fff001fefe6 = t788;
    *(uint8_t*)0x7fff001fefe5 = t789;
    *(uint8_t*)0x7fff001fefe4 = t790;
    *(uint8_t*)0x7fff001fefe3 = t791;
    *(uint8_t*)0x7fff001fefe2 = t792;
    *(uint8_t*)0x7fff001fefe1 = t793;
    *(uint64_t*)0x7fff001fefe0 = v7364;

    // 0x1404744d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x44;
    *(uint64_t*)0x7fff001fee38 = 0x1404744dc;

    // 0x1404744e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x44;
    *(uint64_t*)0x7fff001feff8 = 0x1404744e8;

    // 0x14008ed48: push rsi
    *(uint8_t*)0x7fff001feff7 = t794;
    *(uint8_t*)0x7fff001feff6 = t795;
    *(uint8_t*)0x7fff001feff5 = t796;
    *(uint8_t*)0x7fff001feff4 = t797;
    *(uint8_t*)0x7fff001feff3 = t798;
    *(uint8_t*)0x7fff001feff2 = t799;
    *(uint8_t*)0x7fff001feff1 = t800;
    *(uint64_t*)0x7fff001feff0 = v7619;

    // 0x14008ed49: push rbx
    *(uint8_t*)0x7fff001fefef = t801;
    *(uint8_t*)0x7fff001fefee = t802;
    *(uint8_t*)0x7fff001fefed = t803;
    *(uint8_t*)0x7fff001fefec = t804;
    *(uint8_t*)0x7fff001fefeb = t805;
    *(uint8_t*)0x7fff001fefea = t806;
    *(uint8_t*)0x7fff001fefe9 = t807;
    *(uint64_t*)0x7fff001fefe8 = v7649;

    // 0x14008edc6: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x8;
    *(uint8_t*)0x7fff001fefb9 = 0xed;
    *(uint64_t*)0x7fff001fefb8 = 0x14008edc8;

    // 0x843e786b46216318: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t808;
    *(uint8_t*)0xbff089a1567d96c0 = t808;

    // 0x843e786b4621631a: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t809;
    *(uint8_t*)0xbff089a1567d96c0 = t809;

    // 0x843e786b4621631c: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t810;
    *(uint8_t*)0xbff089a1567d96c0 = t810;

    // 0x843e786b4621631e: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t811;
    *(uint8_t*)0xbff089a1567d96c0 = t811;

    // 0x843e786b46216320: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t812;
    *(uint8_t*)0xbff089a1567d96c0 = t812;

    // 0x843e786b46216322: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t813;
    *(uint8_t*)0xbff089a1567d96c0 = t813;

    // 0x843e786b46216324: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t814;
    *(uint8_t*)0xbff089a1567d96c0 = t814;

    // 0x843e786b46216326: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t815;
    *(uint8_t*)0xbff089a1567d96c0 = t815;

    // 0x843e786b46216328: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t816;
    *(uint8_t*)0xbff089a1567d96c0 = t816;

    // 0x843e786b4621632a: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t817;
    *(uint8_t*)0xbff089a1567d96c0 = t817;

    // 0x843e786b4621632c: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t818;
    *(uint8_t*)0xbff089a1567d96c0 = t818;

    // 0x843e786b4621632e: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t819;
    *(uint8_t*)0xbff089a1567d96c0 = t819;

    // 0x843e786b46216330: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t820;
    *(uint8_t*)0xbff089a1567d96c0 = t820;

    // 0x843e786b46216332: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t821;
    *(uint8_t*)0xbff089a1567d96c0 = t821;

    // 0x843e786b46216334: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t822;
    *(uint8_t*)0xbff089a1567d96c0 = t822;

    // 0x843e786b46216336: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t823;
    *(uint8_t*)0xbff089a1567d96c0 = t823;

    // 0x843e786b46216338: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t824;
    *(uint8_t*)0xbff089a1567d96c0 = t824;

    // 0x843e786b4621633a: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t825;
    *(uint8_t*)0xbff089a1567d96c0 = t825;

    // 0x843e786b4621633c: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t826;
    *(uint8_t*)0xbff089a1567d96c0 = t826;

    // 0x843e786b4621633e: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t827;
    *(uint8_t*)0xbff089a1567d96c0 = t827;

    // 0x843e786b46216340: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t828;
    *(uint8_t*)0xbff089a1567d96c0 = t828;

    // 0x843e786b46216342: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t829;
    *(uint8_t*)0xbff089a1567d96c0 = t829;

    // 0x843e786b46216344: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t830;
    *(uint8_t*)0xbff089a1567d96c0 = t830;

    // 0x843e786b46216346: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t831;
    *(uint8_t*)0xbff089a1567d96c0 = t831;

    // 0x843e786b46216348: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t832;
    *(uint8_t*)0xbff089a1567d96c0 = t832;

    // 0x843e786b4621634a: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t833;
    *(uint8_t*)0xbff089a1567d96c0 = t833;

    // 0x843e786b4621634c: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t834;
    *(uint8_t*)0xbff089a1567d96c0 = t834;

    // 0x843e786b4621634e: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t835;
    *(uint8_t*)0xbff089a1567d96c0 = t835;

    // 0x843e786b46216350: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t836;
    *(uint8_t*)0xbff089a1567d96c0 = t836;

    // 0x843e786b46216352: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t837;
    *(uint8_t*)0xbff089a1567d96c0 = t837;

    // 0x843e786b46216354: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t838;
    *(uint8_t*)0xbff089a1567d96c0 = t838;

    // 0x843e786b46216356: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t839;
    *(uint8_t*)0xbff089a1567d96c0 = t839;

    // 0x843e786b46216358: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t840;
    *(uint8_t*)0xbff089a1567d96c0 = t840;

    // 0x843e786b4621635a: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t841;
    *(uint8_t*)0xbff089a1567d96c0 = t841;

    // 0x843e786b4621635c: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t842;
    *(uint8_t*)0xbff089a1567d96c0 = t842;

    // 0x843e786b4621635e: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t843;
    *(uint8_t*)0xbff089a1567d96c0 = t843;

    // 0x843e786b46216360: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t844;
    *(uint8_t*)0xbff089a1567d96c0 = t844;

    // 0x843e786b46216362: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t845;
    *(uint8_t*)0xbff089a1567d96c0 = t845;

    // 0x843e786b46216364: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t846;
    *(uint8_t*)0xbff089a1567d96c0 = t846;

    // 0x843e786b46216366: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t847;
    *(uint8_t*)0xbff089a1567d96c0 = t847;

    // 0x843e786b46216368: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t848;
    *(uint8_t*)0xbff089a1567d96c0 = t848;

    // 0x843e786b4621636a: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t849;
    *(uint8_t*)0xbff089a1567d96c0 = t849;

    // 0x843e786b4621636c: add byte ptr [rax], al
    *(uint8_t*)0xbff089a1567d96c0 = t850;
    *(uint8_t*)0xbff089a1567d96c0 = t850;
```
