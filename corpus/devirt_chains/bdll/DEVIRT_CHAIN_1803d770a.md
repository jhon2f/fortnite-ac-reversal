# Devirtualized pseudocode — chain bdll_1803d770a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d770a` |
| seed | `0x1d99eb665e854581` |
| insns_emulated | `4000` |
| expected_insns | `1003` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16ee` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 939 |
| raw mem_writes | 7122 |
| stmts after lifting | 8061 |
| constant-only writes before fold | 7019 |
| constant-only writes after fold  | 7019 |
| byte-stores coalesced | 121 |
| stmts killed by DCE | 6421 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x16f0
```

## CSE common sub-expressions

```
    t1 = (v2822 + v2805)
    t2 = (v2837 - v2829)
    t3 = (v2969 + v2829)
    t4 = (v3036 + v2839)
    t5 = (v3204 + v2839)
    t6 = (v4152 - v3622)
    t7 = (v4154 + v4143)
    t8 = (v4170 + v4162)
    t9 = (v4220 + v4212)
   t10 = (v4234 + v2782)
   t11 = (v4238 + 0xffffffffffffff10)
   t12 = (v4248 - v4240)
   t13 = (v4202 + v4250)
   t14 = (v4325 - v4240)
   t15 = (v4327 + v4318)
   t16 = (v4335 - v4268)
   t17 = (v4351 + v4343)
   t18 = (v4268 + v4240)
   t19 = (v4402 ^ v4398)
   t20 = (v4404 * v4398)
   t21 = (v4415 >> 0x3c)
   t22 = (v4424 >> 0x20)
   t23 = (v4426 >> (zext<64>(extract<7:0>(v4417)) & 0x3f))
   t24 = (v4433 ^ v4411)
   t25 = (v4454 * v4398)
   t26 = (v4467 ^ v4465)
   t27 = (v4471 * v4465)
   t28 = (v4482 >> 0x3c)
   t29 = (v4491 >> 0x20)
   t30 = (v4493 >> (zext<64>(extract<7:0>(v4484)) & 0x3f))
   t31 = (v4500 ^ v4478)
   t32 = (v4507 * v4465)
   t33 = (v4514 ^ v4461)
   t34 = (v4400 ^ v4525)
   t35 = (v4527 * v4525)
   t36 = (v4538 >> 0x3c)
   t37 = (v4547 >> 0x20)
   t38 = (v4549 >> (zext<64>(extract<7:0>(v4540)) & 0x3f))
   t39 = (v4563 + v4518)
   t40 = (v4556 ^ v4534)
   t41 = (v4573 * v4525)
   t42 = (v4580 ^ v4461)
   t43 = (v4593 ^ v4591)
   t44 = (v4595 * v4591)
   t45 = (v4606 >> 0x3c)
   t46 = (v4615 >> 0x20)
   t47 = (v4617 >> (zext<64>(extract<7:0>(v4608)) & 0x3f))
   t48 = (v4631 ^ v4584)
   t49 = (v4624 ^ v4602)
   t50 = (v4640 * v4591)
   t51 = (v4647 ^ v4461)
   t52 = (v4658 ^ v4651)
   t53 = (v4660 | v4633)
   t54 = concat(0x0, ((v4718 == 1) ? 0x1 : 0x0))
   t55 = (v4724 ^ v4722)
   t56 = (v4726 * v4722)
   t57 = (v4737 >> 0x3c)
   t58 = (v4746 >> 0x20)
   t59 = (v4748 >> (zext<64>(extract<7:0>(v4739)) & 0x3f))
   t60 = (v4755 ^ v4733)
   t61 = (v4762 * v4722)
   t62 = (v4769 ^ v4461)
   t63 = concat(0x0, ((v4795 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v4799)
   t65 = (v4800 * v4565)
   t66 = (v4815 ^ v4811)
   t67 = (v4817 * v4811)
   t68 = (v4828 >> 0x3c)
   t69 = (v4837 >> 0x20)
   t70 = (v4839 >> (zext<64>(extract<7:0>(v4830)) & 0x3f))
   t71 = (v4855 ^ v4853)
   t72 = (v4857 * v4853)
   t73 = (v4868 >> 0x3c)
   t74 = (v4877 >> 0x20)
   t75 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t76 = (v4846 ^ v4824)
   t77 = (v4893 * v4811)
   t78 = (v4886 ^ v4864)
   t79 = (v4904 * v4853)
   t80 = (v4946 - v4807)
   t81 = (v4948 + 0x5d6e4)
   t82 = (v4911 ^ v4900)
   t83 = (v4975 ^ v4968)
   t84 = concat(0x0, ((v4989 == 1) ? 0x1 : 0x0))
   t85 = (v5002 ^ v5000)
   t86 = (v5004 * v5000)
   t87 = (v5015 >> 0x3c)
   t88 = (v5024 >> 0x20)
   t89 = (v5026 >> (zext<64>(extract<7:0>(v5017)) & 0x3f))
   t90 = (v5033 ^ v5011)
   t91 = (v5040 * v5000)
   t92 = (v5047 ^ v4900)
   t93 = (v5058 ^ v5051)
   t94 = concat(0x0, ((v5072 == 1) ? 0x1 : 0x0))
   t95 = (v4813 ^ v5087)
   t96 = (v5089 * v5087)
   t97 = (v5100 >> 0x3c)
   t98 = (v5109 >> 0x20)
   t99 = (v5111 >> (zext<64>(extract<7:0>(v5102)) & 0x3f))
  t100 = (v5067 | v4984)
  t101 = (v5118 ^ v5096)
  t102 = (v5132 * v5087)
  t103 = (v5139 ^ v4900)
  t104 = (v5150 ^ v5143)
  t105 = (v5152 | v5125)
  t106 = concat(0x0, ((v5168 == 0) ? 0x1 : 0x0))
  t107 = zext<?>(v5174)
  t108 = zext<?>(v5182)
  t109 = zext<?>(v5232)
  t110 = (v5271 + v4807)
  t111 = (v5273 + v4964)
  t112 = (v5264 - v5294)
  t113 = (v5314 ^ v5310)
  t114 = (v5316 * v5310)
  t115 = (v5327 >> 0x3c)
  t116 = (v5336 >> 0x20)
  t117 = (v5338 >> (zext<64>(extract<7:0>(v5329)) & 0x3f))
  t118 = (v5352 + v5302)
  t119 = (v5345 ^ v5323)
  t120 = (v5362 * v5310)
  t121 = (v5375 ^ v5373)
  t122 = (v5379 * v5373)
  t123 = (v5390 >> 0x3c)
  t124 = (v5399 >> 0x20)
  t125 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
  t126 = (v5408 ^ v5386)
  t127 = (v5415 * v5373)
  t128 = (v5354 * v5240)
  t129 = (v5294 + v5426)
  t130 = (v5462 - v5454)
  t131 = (v5422 ^ v5369)
  t132 = concat(0x0, ((v5522 == 0) ? 0x1 : 0x0))
  t133 = concat(extract<63:8>(v5240), ((v5522 == 1) ? 0x1 : 0x0))
  t134 = (v5545 ^ v5543)
  t135 = (v5549 * v5543)
  t136 = (v5560 >> 0x3c)
  t137 = (v5569 >> 0x20)
  t138 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
  t139 = (v5578 ^ v5556)
  t140 = (v5585 * v5543)
  t141 = (v5592 ^ v5369)
  t142 = concat(0x0, ((v5625 == 0) ? 0x1 : 0x0))
  t143 = concat(0x0, ((v5625 == 1) ? 0x1 : 0x0))
  t144 = (v5657 ^ v5655)
  t145 = (v5661 * v5655)
  t146 = (v5672 >> 0x3c)
  t147 = (v5681 >> 0x20)
  t148 = (v5683 >> (zext<64>(extract<7:0>(v5674)) & 0x3f))
  t149 = (v5690 ^ v5668)
  t150 = (v5697 * v5655)
  t151 = zext<?>(v5708)
  t152 = concat(extract<63:8>(v5709), (((v5522 == 1) ? 0x1 : 0x0) & ((v5625 == 1) ? 0x1 : 0x0)))
  t153 = concat(extract<63:8>(v5709), ((((v5522 == 1) ? 0x1 : 0x0) & ((v5625 == 1) ? 0x1 : 0x0)) & 0x1))
  t154 = (v5704 ^ v5369)
  t155 = concat(0x0, ((v5754 == 0) ? 0x1 : 0x0))
  t156 = concat(0x0, ((v5754 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5771)
  t158 = (v5783 ^ v5781)
  t159 = (v5785 * v5781)
  t160 = (v5796 >> 0x3c)
  t161 = (v5805 >> 0x20)
  t162 = (v5807 >> (zext<64>(extract<7:0>(v5798)) & 0x3f))
  t163 = (v5814 ^ v5792)
  t164 = (v5835 * v5781)
  t165 = (v5842 ^ v5369)
  t166 = (v5864 - v5454)
  t167 = (v5877 - v5885)
  t168 = (v5895 + v5887)
  t169 = zext<?>(v5906)
  t170 = zext<?>(v5909)
  t171 = (v5959 * v5917)
  t172 = (v5885 + v5961)
  t173 = (v5454 + v5978)
  t174 = (v5993 - v5991)
  t175 = concat(0x0, ((v5157 == 1) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v5157 == 1) ? 0x1 : 0x0) & v5084))
  t177 = zext<?>(v6285)
  t178 = zext<?>(v6288)
  t179 = zext<?>(v6375)
  t180 = concat(extract<63:8>(v6330), 0x1)
  t181 = concat(extract<63:8>(v6330), 0xf5)
  t182 = zext<?>(v6394)
  t183 = zext<?>(v6404)
  t184 = zext<?>(v6412)
  t185 = (v6516 - v5454)
  t186 = (v6518 - v5485)
  t187 = (v6526 - v5961)
  t188 = (v6550 + v6542)
  t189 = (v4964 + v5275)
  t190 = (v6560 + v5426)
  t191 = (v6568 + v5978)
  t192 = (v6592 + v6584)
  t193 = (v6647 - v6640)
  t194 = (v6657 + v6649)
  t195 = (v6688 | v6686)
  t196 = (v6697 | v6392)
  t197 = (v6659 * v6733)
  t198 = (v6669 + v6740)
  t199 = (v6782 * v6420)
  t200 = -(v6813)
  t201 = (v6829 - v6813)
  t202 = (v6831 + v6839)
  t203 = (v6841 - v6825)
  t204 = (v6849 * v5233)
  t205 = (v6857 + v6825)
  t206 = (v6813 + v6861)
  t207 = (v6879 | v6392)
  t208 = -(v6861)
  t209 = (v6895 * v6888)
  t210 = (v6903 + v6877)
  t211 = (v6949 * v6951)
  t212 = (v6951 + v6957)
  t213 = (v6953 + v6957)
  t214 = (v6942 * v6959)
  t215 = (v6967 - v6975)
  t216 = (v6979 * v6392)
  t217 = (v6959 - v6975)
  t218 = (v6993 - v6987)
  t219 = (v6975 + v7009)
  t220 = (v7011 + v6987)
  t221 = (v7050 | v5524)
  t222 = (v7059 | v7052)
  t223 = (v7077 * v7075)
  t224 = (v7083 + v7079)
  t225 = (v7085 * v6839)
  t226 = (v6733 * v3310)
  t227 = (v7108 + v7009)
  t228 = (v7144 * v7146)
  t229 = (v7152 * v7148)
  t230 = (v7158 * v7148)
  t231 = (v7154 + v7146)
  t232 = (v7172 * v7146)
  t233 = (v7178 * v7146)
  t234 = (v7174 + v7160)
  t235 = (v7180 + v7160)
  t236 = zext<?>(v7260)
  t237 = concat(extract<63:8>(v7261), (((v4989 == 1) ? 0x1 : 0x0) & ((v5157 == 1) ? 0x1 : 0x0)))
  t238 = zext<?>(v7271)
  t239 = zext<?>(v7276)
  t240 = zext<?>(v7284)
  t241 = concat(extract<63:8>(v7285), (((v5754 == 1) ? 0x1 : 0x0) & ((v5522 == 1) ? 0x1 : 0x0)))
  t242 = concat(extract<63:8>(v7285), ((((v5754 == 1) ? 0x1 : 0x0) & ((v5522 == 1) ? 0x1 : 0x0)) & 0x1))
  t243 = zext<?>(v7331)
  t244 = zext<?>(v7336)
  t245 = (v7351 | v7277)
  t246 = (v7358 | v7337)
  t247 = (v7252 * v7395)
  t248 = (v7395 * v7240)
  t249 = extract<127:64>((zext<?>(v7395) * 0xf332dfb9c9192b08))
  t250 = (v7407 + v7402)
  t251 = (v7406 + v7236)
  t252 = (v7411 + zext<?>(v7421))
  t253 = (v7515 + v5846)
  t254 = (v7523 * v6991)
  t255 = (v7505 - v7531)
  t256 = (v7545 + v7543)
  t257 = (v7547 + v6509)
  t258 = (v7563 + v7531)
  t259 = (v7579 + v7571)
  t260 = (v7618 + v5275)
  t261 = (v7663 * v5233)
  t262 = (v7659 - v7671)
  t263 = (v7683 + v7675)
  t264 = (v7675 - v7693)
  t265 = (v7697 + v7705)
  t266 = (v7707 * v6991)
  t267 = (v7697 - v7709)
  t268 = (v7721 + v7713)
  t269 = (v7735 + v7705)
  t270 = (v7755 + v7671)
  t271 = (v7763 + v7693)
  t272 = (v7771 + v7709)
  t273 = (v7795 + v6619)
  t274 = (v7811 + v7803)
  t275 = zext<?>(v7905)
  t276 = extract<63:56>(v2059)
  t277 = extract<55:48>(v2059)
  t278 = extract<47:40>(v2059)
  t279 = extract<39:32>(v2059)
  t280 = extract<31:24>(v2059)
  t281 = extract<23:16>(v2059)
  t282 = extract<15:8>(v2059)
  t283 = extract<63:56>(v2050)
  t284 = extract<55:48>(v2050)
  t285 = extract<47:40>(v2050)
  t286 = extract<39:32>(v2050)
  t287 = extract<31:24>(v2050)
  t288 = extract<23:16>(v2050)
  t289 = extract<15:8>(v2050)
  t290 = extract<63:56>(v2056)
  t291 = extract<55:48>(v2056)
  t292 = extract<47:40>(v2056)
  t293 = extract<39:32>(v2056)
  t294 = extract<31:24>(v2056)
  t295 = extract<23:16>(v2056)
  t296 = extract<15:8>(v2056)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2049)
  t305 = extract<55:48>(v2049)
  t306 = extract<47:40>(v2049)
  t307 = extract<39:32>(v2049)
  t308 = extract<31:24>(v2049)
  t309 = extract<23:16>(v2049)
  t310 = extract<15:8>(v2049)
  t311 = extract<63:56>(v2055)
  t312 = extract<55:48>(v2055)
  t313 = extract<47:40>(v2055)
  t314 = extract<39:32>(v2055)
  t315 = extract<31:24>(v2055)
  t316 = extract<23:16>(v2055)
  t317 = extract<15:8>(v2055)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2051)
  t326 = extract<55:48>(v2051)
  t327 = extract<47:40>(v2051)
  t328 = extract<39:32>(v2051)
  t329 = extract<31:24>(v2051)
  t330 = extract<23:16>(v2051)
  t331 = extract<15:8>(v2051)
  t332 = extract<63:56>(v2247)
  t333 = extract<55:48>(v2247)
  t334 = extract<47:40>(v2247)
  t335 = extract<39:32>(v2247)
  t336 = extract<31:24>(v2247)
  t337 = extract<23:16>(v2247)
  t338 = extract<15:8>(v2247)
  t339 = extract<63:56>(v2058)
  t340 = extract<55:48>(v2058)
  t341 = extract<47:40>(v2058)
  t342 = extract<39:32>(v2058)
  t343 = extract<31:24>(v2058)
  t344 = extract<23:16>(v2058)
  t345 = extract<15:8>(v2058)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v2805)
  t361 = extract<55:48>(v2805)
  t362 = extract<47:40>(v2805)
  t363 = extract<39:32>(v2805)
  t364 = extract<31:24>(v2805)
  t365 = extract<23:16>(v2805)
  t366 = extract<15:8>(v2805)
  t367 = extract<63:56>(v2971)
  t368 = extract<55:48>(v2971)
  t369 = extract<47:40>(v2971)
  t370 = extract<39:32>(v2971)
  t371 = extract<31:24>(v2971)
  t372 = extract<23:16>(v2971)
  t373 = extract<15:8>(v2971)
  t374 = extract<63:56>(v2839)
  t375 = extract<55:48>(v2839)
  t376 = extract<47:40>(v2839)
  t377 = extract<39:32>(v2839)
  t378 = extract<31:24>(v2839)
  t379 = extract<23:16>(v2839)
  t380 = extract<15:8>(v2839)
  t381 = extract<63:56>(v3074)
  t382 = extract<55:48>(v3074)
  t383 = extract<47:40>(v3074)
  t384 = extract<39:32>(v3074)
  t385 = extract<31:24>(v3074)
  t386 = extract<23:16>(v3074)
  t387 = extract<15:8>(v3074)
  t388 = extract<63:56>(v3087)
  t389 = extract<55:48>(v3087)
  t390 = extract<47:40>(v3087)
  t391 = extract<39:32>(v3087)
  t392 = extract<31:24>(v3087)
  t393 = extract<23:16>(v3087)
  t394 = extract<15:8>(v3087)
  t395 = extract<63:56>(v3113)
  t396 = extract<55:48>(v3113)
  t397 = extract<47:40>(v3113)
  t398 = extract<39:32>(v3113)
  t399 = extract<31:24>(v3113)
  t400 = extract<23:16>(v3113)
  t401 = extract<15:8>(v3113)
  t402 = extract<63:56>(v3126)
  t403 = extract<55:48>(v3126)
  t404 = extract<47:40>(v3126)
  t405 = extract<39:32>(v3126)
  t406 = extract<31:24>(v3126)
  t407 = extract<23:16>(v3126)
  t408 = extract<15:8>(v3126)
  t409 = extract<63:56>(v3139)
  t410 = extract<55:48>(v3139)
  t411 = extract<47:40>(v3139)
  t412 = extract<39:32>(v3139)
  t413 = extract<31:24>(v3139)
  t414 = extract<23:16>(v3139)
  t415 = extract<15:8>(v3139)
  t416 = extract<63:56>(v3165)
  t417 = extract<55:48>(v3165)
  t418 = extract<47:40>(v3165)
  t419 = extract<39:32>(v3165)
  t420 = extract<31:24>(v3165)
  t421 = extract<23:16>(v3165)
  t422 = extract<15:8>(v3165)
  t423 = extract<63:56>(v3310)
  t424 = extract<55:48>(v3310)
  t425 = extract<47:40>(v3310)
  t426 = extract<39:32>(v3310)
  t427 = extract<31:24>(v3310)
  t428 = extract<23:16>(v3310)
  t429 = extract<15:8>(v3310)
  t430 = (v4773 - v4780)
  t431 = (extract<31:0>(v4797) & extract<31:0>(v4720))
  t432 = extract<31:0>(v4991)
  t433 = ((v5157 == 1) ? 0x1 : 0x0)
  t434 = (extract<31:0>(v5172) & 0x1)
  t435 = (v5174 & 0x1)
  t436 = (v5182 & 0x1)
  t437 = extract<63:56>(v5233)
  t438 = extract<55:48>(v5233)
  t439 = extract<47:40>(v5233)
  t440 = extract<39:32>(v5233)
  t441 = extract<31:24>(v5232)
  t442 = extract<23:16>(v5232)
  t443 = extract<15:8>(v5232)
  t444 = extract<63:56>(v5275)
  t445 = extract<55:48>(v5275)
  t446 = extract<47:40>(v5275)
  t447 = extract<39:32>(v5275)
  t448 = extract<31:24>(v5275)
  t449 = extract<23:16>(v5275)
  t450 = extract<15:8>(v5275)
  t451 = extract<63:56>(v5426)
  t452 = extract<55:48>(v5426)
  t453 = extract<47:40>(v5426)
  t454 = extract<39:32>(v5426)
  t455 = extract<31:24>(v5426)
  t456 = extract<23:16>(v5426)
  t457 = extract<15:8>(v5426)
  t458 = extract<63:56>(v5485)
  t459 = extract<55:48>(v5485)
  t460 = extract<47:40>(v5485)
  t461 = extract<39:32>(v5485)
  t462 = extract<31:24>(v5485)
  t463 = extract<23:16>(v5485)
  t464 = extract<15:8>(v5485)
  t465 = (v5500 - v5507)
  t466 = ((v5522 == 1) ? 0x1 : 0x0)
  t467 = (v5596 - v5603)
  t468 = extract<31:0>(v5537)
  t469 = (v5725 - v5732)
  t470 = extract<31:0>(v5769)
  t471 = ((v5754 == 1) ? 0x1 : 0x0)
  t472 = extract<63:56>(v5846)
  t473 = extract<55:48>(v5846)
  t474 = extract<47:40>(v5846)
  t475 = extract<39:32>(v5846)
  t476 = extract<31:24>(v5846)
  t477 = extract<23:16>(v5846)
  t478 = extract<15:8>(v5846)
  t479 = extract<63:56>(v5454)
  t480 = extract<55:48>(v5454)
  t481 = extract<47:40>(v5454)
  t482 = extract<39:32>(v5454)
  t483 = extract<31:24>(v5454)
  t484 = extract<23:16>(v5454)
  t485 = extract<15:8>(v5454)
  t486 = ((((v5522 == 1) ? 0x1 : 0x0) & ((v5625 == 1) ? 0x1 : 0x0)) & 0x1)
  t487 = zext<?>(v5905)
  t488 = (v5906 & v5771)
  t489 = extract<63:56>(v5961)
  t490 = extract<55:48>(v5961)
  t491 = extract<47:40>(v5961)
  t492 = extract<39:32>(v5961)
  t493 = extract<31:24>(v5961)
  t494 = extract<23:16>(v5961)
  t495 = extract<15:8>(v5961)
  t496 = extract<63:56>(v5978)
  t497 = extract<55:48>(v5978)
  t498 = extract<47:40>(v5978)
  t499 = extract<39:32>(v5978)
  t500 = extract<31:24>(v5978)
  t501 = extract<23:16>(v5978)
  t502 = extract<15:8>(v5978)
  t503 = (((v5157 == 1) ? 0x1 : 0x0) & v5084)
  t504 = zext<?>(v6284)
  t505 = (v6285 & extract<31:0>(v4991))
  t506 = extract<63:56>(v6296)
  t507 = extract<55:48>(v6296)
  t508 = extract<47:40>(v6296)
  t509 = extract<39:32>(v6296)
  t510 = extract<31:24>(v6288)
  t511 = extract<23:16>(v6288)
  t512 = extract<15:8>(v6288)
  t513 = (0xf4 & v6288)
  t514 = (v6375 | v5909)
  t515 = (0xf5 & v6394)
  t516 = (v6404 & 0x1)
  t517 = extract<63:56>(v6619)
  t518 = extract<55:48>(v6619)
  t519 = extract<47:40>(v6619)
  t520 = extract<39:32>(v6619)
  t521 = extract<31:24>(v6619)
  t522 = extract<23:16>(v6619)
  t523 = extract<15:8>(v6619)
  t524 = extract<63:56>(v6744)
  t525 = extract<55:48>(v6744)
  t526 = extract<47:40>(v6744)
  t527 = extract<39:32>(v6744)
  t528 = extract<31:24>(v6744)
  t529 = extract<23:16>(v6744)
  t530 = extract<15:8>(v6744)
  t531 = extract<63:56>(v6794)
  t532 = extract<55:48>(v6794)
  t533 = extract<47:40>(v6794)
  t534 = extract<39:32>(v6794)
  t535 = extract<31:24>(v6794)
  t536 = extract<23:16>(v6794)
  t537 = extract<15:8>(v6794)
  t538 = extract<63:56>(v6907)
  t539 = extract<55:48>(v6907)
  t540 = extract<47:40>(v6907)
  t541 = extract<39:32>(v6907)
  t542 = extract<31:24>(v6907)
  t543 = extract<23:16>(v6907)
  t544 = extract<15:8>(v6907)
  t545 = extract<63:56>(v7031)
  t546 = extract<55:48>(v7031)
  t547 = extract<47:40>(v7031)
  t548 = extract<39:32>(v7031)
  t549 = extract<31:24>(v7031)
  t550 = extract<23:16>(v7031)
  t551 = extract<15:8>(v7031)
  t552 = extract<63:56>(v7093)
  t553 = extract<55:48>(v7093)
  t554 = extract<47:40>(v7093)
  t555 = extract<39:32>(v7093)
  t556 = extract<31:24>(v7093)
  t557 = extract<23:16>(v7093)
  t558 = extract<15:8>(v7093)
  t559 = extract<63:56>(v7112)
  t560 = extract<55:48>(v7112)
  t561 = extract<47:40>(v7112)
  t562 = extract<39:32>(v7112)
  t563 = extract<31:24>(v7112)
  t564 = extract<23:16>(v7112)
  t565 = extract<15:8>(v7112)
  t566 = (((v4989 == 1) ? 0x1 : 0x0) & ((v5157 == 1) ? 0x1 : 0x0))
  t567 = zext<?>(v7270)
  t568 = (extract<31:0>(v7274) & v7271)
  t569 = ((((v5754 == 1) ? 0x1 : 0x0) & ((v5522 == 1) ? 0x1 : 0x0)) & 0x1)
  t570 = zext<?>(v7330)
  t571 = (extract<31:0>(v7334) & v7331)
  t572 = extract<63:56>(v7226)
  t573 = extract<55:48>(v7226)
  t574 = extract<47:40>(v7226)
  t575 = extract<39:32>(v7226)
  t576 = extract<31:24>(v7226)
  t577 = extract<23:16>(v7226)
  t578 = extract<15:8>(v7226)
  t579 = extract<63:56>(v7419)
  t580 = extract<55:48>(v7419)
  t581 = extract<47:40>(v7419)
  t582 = extract<39:32>(v7419)
  t583 = extract<31:24>(v7419)
  t584 = extract<23:16>(v7419)
  t585 = extract<15:8>(v7419)
  t586 = extract<63:56>(v7427)
  t587 = extract<55:48>(v7427)
  t588 = extract<47:40>(v7427)
  t589 = extract<39:32>(v7427)
  t590 = extract<31:24>(v7427)
  t591 = extract<23:16>(v7427)
  t592 = extract<15:8>(v7427)
  t593 = extract<63:56>(v7595)
  t594 = extract<55:48>(v7595)
  t595 = extract<47:40>(v7595)
  t596 = extract<39:32>(v7595)
  t597 = extract<31:24>(v7595)
  t598 = extract<23:16>(v7595)
  t599 = extract<15:8>(v7595)
  t600 = extract<63:56>(v7626)
  t601 = extract<55:48>(v7626)
  t602 = extract<47:40>(v7626)
  t603 = extract<39:32>(v7626)
  t604 = extract<31:24>(v7626)
  t605 = extract<23:16>(v7626)
  t606 = extract<15:8>(v7626)
  t607 = concat(v7460, v7461, v7462, v7463, v7464, v7465, v7466, v7467, v7449, v7450, v7451, v7452, v7453, v7454, v7455, v7456)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181266f53: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806a63bf: mov rbp, rsp
    rbp = v2770;

    // 0x1806a63c9: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1806a63d8: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1806a63e4: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1806a63f9: add rax, rcx
    rax = t1;

    // 0x1806a6406: sub r8, rax
    r8 = t2;

    // 0x1806a6436: mov rdi, rsi
    rdi = v2894;

    // 0x1806a6479: add rcx, rax
    rcx = t3;

    // 0x1806a647c: mov rdx, rcx
    rdx = v2971;

    // 0x1806a64ad: or r11, rdi
    r11 = v2896;

    // 0x1806a64b7: add rax, r8
    rax = t4;

    // 0x1806a64c1: imul rax, r11
    rax = v3038;

    // 0x1806a64c5: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1806a64d0: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1806a64d9: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1806a64e5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1806a64f1: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1806a64fd: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1806a650c: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x1806a651b: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1806a6527: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1806a6554: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1806a656a: mov rdx, rdi
    rdx = v3206;

    // 0x1806a656d: xor rdx, rax
    rdx = v3208;

    // 0x1806a6574: mov rcx, rdx
    rcx = v3219;

    // 0x1806a657b: mov r9, rdx
    r9 = v3219;

    // 0x1806a6592: mov r15, rdi
    r15 = v3206;

    // 0x1806a6595: xor r15, r10
    r15 = v3255;

    // 0x1806a659c: mov rcx, r15
    rcx = v3266;

    // 0x1806a65a3: mov rdx, r15
    rdx = v3266;

    // 0x1806a65b8: add rsi, r8
    rsi = t5;

    // 0x1806a65f2: mov r10, rdi
    r10 = v3206;

    // 0x1806a65f5: xor r10, r9
    r10 = v3375;

    // 0x1806a65fc: mov rcx, r10
    rcx = v3397;

    // 0x1806a6603: mov r15, r10
    r15 = v3397;

    // 0x1806a6643: xor rdi, r9
    rdi = v3494;

    // 0x1806a664a: mov rcx, rdi
    rcx = v3503;

    // 0x1806a6651: mov r15, rdi
    r15 = v3503;

    // 0x1806a6658: shr r15, cl
    r15 = v3518;

    // 0x1806a6692: imul rbx, rax
    rbx = v3021;

    // 0x1806a669d: mov rcx, rdx
    rcx = v3618;

    // 0x1806a66aa: mov r9, rcx
    r9 = v3624;

    // 0x1806a66b3: imul r9, r11
    r9 = v3634;

    // 0x1806a66e0: imul r10, rax
    r10 = v3686;

    // 0x1806a66e4: mov rbx, rcx
    rbx = v3624;

    // 0x1806a66ed: imul rbx, r11
    rbx = v3694;

    // 0x1806a6712: imul r10, rax
    r10 = v3744;

    // 0x1806a6716: mov r9, rcx
    r9 = v3624;

    // 0x1806a671f: imul r9, r11
    r9 = v3758;

    // 0x1806a6744: imul r10, rax
    r10 = v3799;

    // 0x1806a6748: mov r9, rcx
    r9 = v3624;

    // 0x1806a6751: imul r9, r11
    r9 = v3813;

    // 0x1806a6790: imul r10, rax
    r10 = v3859;

    // 0x1806a6794: mov r9, rcx
    r9 = v3624;

    // 0x1806a679d: imul r9, r11
    r9 = v3892;

    // 0x1806a67dc: imul r10, rax
    r10 = v3942;

    // 0x1806a67e0: mov r9, rcx
    r9 = v3624;

    // 0x1806a67e9: imul r9, r11
    r9 = v3975;

    // 0x1806a67fe: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3100;

    // 0x1806a6818: imul r9, rax
    r9 = v4035;

    // 0x1806a681c: mov r10, rcx
    r10 = v3624;

    // 0x1806a6825: imul r10, r11
    r10 = v4049;

    // 0x1806a684c: imul rdi, rax
    rdi = v4090;

    // 0x1806a6853: imul rcx, r11
    rcx = v4102;

    // 0x1806a686c: mov r8, qword ptr [rbp - 0x38]
    r8 = v2805;

    // 0x1806a6870: mov rsi, r8
    rsi = v4150;

    // 0x1806a6873: sub rsi, r15
    rsi = t6;

    // 0x1806a6876: add rsi, rcx
    rsi = t7;

    // 0x1806a6883: add r9, rsi
    r9 = t8;

    // 0x1806a68a4: mov rdi, r15
    rdi = v3622;

    // 0x1806a68aa: imul r9, rax
    r9 = v4172;

    // 0x1806a68ae: add r9, rdi
    r9 = t9;

    // 0x1806a68b1: mov r14, qword ptr [rbp - 0x20]
    r14 = v2926;

    // 0x1806a68b5: imul r9, r14
    r9 = v4224;

    // 0x1806a68b9: lea rsi, [r9 + rbp]
    rsi = t10;

    // 0x1806a68bd: add rsi, -0xf0
    rsi = t11;

    // 0x1806a68c4: mov rdx, r8
    rdx = v4150;

    // 0x1806a68c7: sub rdx, rsi
    rdx = t12;

    // 0x1806a68ca: add rcx, rdx
    rcx = t13;

    // 0x1806a68cd: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2894;

    // 0x1806a68d1: imul rcx, rdx
    rcx = v4258;

    // 0x1806a690e: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2792;

    // 0x1806a6915: sub r10, rsi
    r10 = t14;

    // 0x1806a6918: add r10, r9
    r10 = t15;

    // 0x1806a691b: sub r10, rcx
    r10 = t16;

    // 0x1806a6928: add r9, r10
    r9 = t17;

    // 0x1806a692b: add rcx, rsi
    rcx = t18;

    // 0x1806a6936: mov rbx, rcx
    rbx = v4373;

    // 0x1806a6939: mov r11, rcx
    r11 = v4373;

    // 0x1806a6950: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3113;

    // 0x1806a6957: mov r9, r10
    r9 = v4400;

    // 0x1806a695a: xor r9, r8
    r9 = t19;

    // 0x1806a695d: imul r9, r8
    r9 = t20;

    // 0x1806a6961: mov rcx, r9
    rcx = v4411;

    // 0x1806a6964: shr rcx, 0x3c
    rcx = t21;

    // 0x1806a6968: mov rsi, r9
    rsi = v4411;

    // 0x1806a696b: shr rsi, 0x20
    rsi = t22;

    // 0x1806a696f: shr rsi, cl
    rsi = t23;

    // 0x1806a6972: imul rbx, rax
    rbx = v4390;

    // 0x1806a6979: mov r15, rbx
    r15 = v4444;

    // 0x1806a697c: xor rsi, r9
    rsi = t24;

    // 0x1806a697f: imul rsi, r8
    rsi = t25;

    // 0x1806a698d: mov rdi, r10
    rdi = v4400;

    // 0x1806a6990: mov rbx, r10
    rbx = v4400;

    // 0x1806a6993: xor rdi, rax
    rdi = t26;

    // 0x1806a6996: imul rdi, rax
    rdi = t27;

    // 0x1806a699a: mov rcx, rdi
    rcx = v4478;

    // 0x1806a699d: shr rcx, 0x3c
    rcx = t28;

    // 0x1806a69a1: mov r8, rdi
    r8 = v4478;

    // 0x1806a69a4: shr r8, 0x20
    r8 = t29;

    // 0x1806a69a8: shr r8, cl
    r8 = t30;

    // 0x1806a69ab: xor r8, rdi
    r8 = t31;

    // 0x1806a69ae: imul r8, rax
    r8 = t32;

    // 0x1806a69b2: xor r8, rsi
    r8 = t33;

    // 0x1806a69bf: xor r10, r9
    r10 = t34;

    // 0x1806a69c2: imul r10, r9
    r10 = t35;

    // 0x1806a69c6: mov rcx, r10
    rcx = v4534;

    // 0x1806a69c9: shr rcx, 0x3c
    rcx = t36;

    // 0x1806a69cd: mov rdi, r10
    rdi = v4534;

    // 0x1806a69d0: shr rdi, 0x20
    rdi = t37;

    // 0x1806a69d4: shr rdi, cl
    rdi = t38;

    // 0x1806a69e1: add rax, r8
    rax = t39;

    // 0x1806a69e4: xor rdi, r10
    rdi = t40;

    // 0x1806a69e7: imul rdi, r9
    rdi = t41;

    // 0x1806a69eb: xor rdi, rsi
    rdi = t42;

    // 0x1806a69f8: mov r9, rbx
    r9 = v4469;

    // 0x1806a69fb: xor r9, r8
    r9 = t43;

    // 0x1806a69fe: imul r9, r8
    r9 = t44;

    // 0x1806a6a02: mov rcx, r9
    rcx = v4602;

    // 0x1806a6a05: shr rcx, 0x3c
    rcx = t45;

    // 0x1806a6a09: mov r10, r9
    r10 = v4602;

    // 0x1806a6a0c: shr r10, 0x20
    r10 = t46;

    // 0x1806a6a10: shr r10, cl
    r10 = t47;

    // 0x1806a6a1d: xor rcx, rdi
    rcx = t48;

    // 0x1806a6a20: xor r10, r9
    r10 = t49;

    // 0x1806a6a23: imul r10, r8
    r10 = t50;

    // 0x1806a6a27: xor r10, rsi
    r10 = t51;

    // 0x1806a6a34: xor r8, r10
    r8 = t52;

    // 0x1806a6a37: mov r10, r14
    r10 = v4232;

    // 0x1806a6a3a: imul r15, r14
    r15 = v4452;

    // 0x1806a6a55: or r8, rcx
    r8 = t53;

    // 0x1806a6a58: sete dil
    rdi = t54;

    // 0x1806a6a66: mov r9, rbx
    r9 = v4469;

    // 0x1806a6a69: xor r9, r8
    r9 = t55;

    // 0x1806a6a6c: imul r9, r8
    r9 = t56;

    // 0x1806a6a70: mov rcx, r9
    rcx = v4733;

    // 0x1806a6a73: shr rcx, 0x3c
    rcx = t57;

    // 0x1806a6a77: mov rbx, r9
    rbx = v4733;

    // 0x1806a6a7a: shr rbx, 0x20
    rbx = t58;

    // 0x1806a6a7e: shr rbx, cl
    rbx = t59;

    // 0x1806a6a81: xor rbx, r9
    rbx = t60;

    // 0x1806a6a84: imul rbx, r8
    rbx = t61;

    // 0x1806a6a88: xor rbx, rsi
    rbx = t62;

    // 0x1806a6a9b: sete r9b
    r9 = t63;

    // 0x1806a6a9f: and r9d, edi
    r9 = t64;

    // 0x1806a6aa2: imul r9, rax
    r9 = t65;

    // 0x1806a6ab0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3074;

    // 0x1806a6ab4: mov rdi, rdx
    rdi = v4813;

    // 0x1806a6ab7: xor rdi, rsi
    rdi = t66;

    // 0x1806a6aba: imul rdi, rsi
    rdi = t67;

    // 0x1806a6abe: mov rcx, rdi
    rcx = v4824;

    // 0x1806a6ac1: shr rcx, 0x3c
    rcx = t68;

    // 0x1806a6ac5: mov rax, rdi
    rax = v4824;

    // 0x1806a6ac8: shr rax, 0x20
    rax = t69;

    // 0x1806a6acc: shr rax, cl
    rax = t70;

    // 0x1806a6ad9: mov r11, rdx
    r11 = v4813;

    // 0x1806a6adc: xor r11, r8
    r11 = t71;

    // 0x1806a6adf: imul r11, r8
    r11 = t72;

    // 0x1806a6ae3: mov rcx, r11
    rcx = v4864;

    // 0x1806a6ae6: shr rcx, 0x3c
    rcx = t73;

    // 0x1806a6aea: mov rbx, r11
    rbx = v4864;

    // 0x1806a6aed: shr rbx, 0x20
    rbx = t74;

    // 0x1806a6af1: shr rbx, cl
    rbx = t75;

    // 0x1806a6af4: xor rax, rdi
    rax = t76;

    // 0x1806a6af7: imul rax, rsi
    rax = t77;

    // 0x1806a6afb: xor rbx, r11
    rbx = t78;

    // 0x1806a6afe: imul rbx, r8
    rbx = t79;

    // 0x1806a6b09: mov r12, qword ptr [rbp - 0x50]
    r12 = v2818;

    // 0x1806a6b21: sub r14, r9
    r14 = t80;

    // 0x1806a6b24: add r14, 0x5d6e4
    r14 = t81;

    // 0x1806a6b2b: imul r14, r12
    r14 = v4956;

    // 0x1806a6b2f: xor rbx, rax
    rbx = t82;

    // 0x1806a6b3e: xor rsi, rbx
    rsi = t83;

    // 0x1806a6b41: sete cl
    rcx = t84;

    // 0x1806a6b51: mov r13, rdx
    r13 = v4813;

    // 0x1806a6b54: xor r13, r11
    r13 = t85;

    // 0x1806a6b57: imul r13, r11
    r13 = t86;

    // 0x1806a6b5b: mov rcx, r13
    rcx = v5011;

    // 0x1806a6b5e: shr rcx, 0x3c
    rcx = t87;

    // 0x1806a6b62: mov rbx, r13
    rbx = v5011;

    // 0x1806a6b65: shr rbx, 0x20
    rbx = t88;

    // 0x1806a6b69: shr rbx, cl
    rbx = t89;

    // 0x1806a6b6c: xor rbx, r13
    rbx = t90;

    // 0x1806a6b6f: imul rbx, r11
    rbx = t91;

    // 0x1806a6b73: xor rbx, rax
    rbx = t92;

    // 0x1806a6b82: xor r11, rbx
    r11 = t93;

    // 0x1806a6b85: sete cl
    rcx = t94;

    // 0x1806a6b99: xor rdx, rbx
    rdx = t95;

    // 0x1806a6b9c: imul rdx, rbx
    rdx = t96;

    // 0x1806a6ba0: mov rcx, rdx
    rcx = v5096;

    // 0x1806a6ba3: shr rcx, 0x3c
    rcx = t97;

    // 0x1806a6ba7: mov r13, rdx
    r13 = v5096;

    // 0x1806a6baa: shr r13, 0x20
    r13 = t98;

    // 0x1806a6bae: shr r13, cl
    r13 = t99;

    // 0x1806a6bb1: or r11, rsi
    r11 = t100;

    // 0x1806a6bb4: xor r13, rdx
    r13 = t101;

    // 0x1806a6bb7: imul r13, rbx
    r13 = t102;

    // 0x1806a6bbb: xor r13, rax
    r13 = t103;

    // 0x1806a6bc8: xor rax, r13
    rax = t104;

    // 0x1806a6bcf: or rax, r11
    rax = t105;

    // 0x1806a6bd7: setne al
    rax = t106;

    // 0x1806a6bda: and eax, r10d
    rax = t107;

    // 0x1806a6bdd: and eax, dword ptr [rbp - 0x28]
    rax = t108;

    // 0x1806a6be0: mov rdi, rax
    rdi = v5183;

    // 0x1806a6bed: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3206;

    // 0x1806a6bf4: xor r11, rsi
    r11 = v5192;

    // 0x1806a6bfb: mov rcx, r11
    rcx = v5203;

    // 0x1806a6c02: mov rax, r11
    rax = v5203;

    // 0x1806a6c0c: and edi, dword ptr [rbp - 0x40]
    rdi = t109;

    // 0x1806a6c0f: mov rbx, rdi
    rbx = v5233;

    // 0x1806a6c21: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3061;

    // 0x1806a6c28: mov r10, r9
    r10 = v4807;

    // 0x1806a6c2b: add rcx, r9
    rcx = t110;

    // 0x1806a6c32: add r10, r14
    r10 = t111;

    // 0x1806a6c35: sub rax, r10
    rax = t112;

    // 0x1806a6c42: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3139;

    // 0x1806a6c49: mov r11, rdi
    r11 = v5312;

    // 0x1806a6c4c: xor r11, rsi
    r11 = t113;

    // 0x1806a6c4f: imul r11, rsi
    r11 = t114;

    // 0x1806a6c53: mov rcx, r11
    rcx = v5323;

    // 0x1806a6c56: shr rcx, 0x3c
    rcx = t115;

    // 0x1806a6c5a: mov rdx, r11
    rdx = v5323;

    // 0x1806a6c5d: shr rdx, 0x20
    rdx = t116;

    // 0x1806a6c61: shr rdx, cl
    rdx = t117;

    // 0x1806a6c6e: add r8, rax
    r8 = t118;

    // 0x1806a6c71: xor rdx, r11
    rdx = t119;

    // 0x1806a6c74: imul rdx, rsi
    rdx = t120;

    // 0x1806a6c82: mov rsi, rdi
    rsi = v5312;

    // 0x1806a6c85: mov r13, rdi
    r13 = v5312;

    // 0x1806a6c88: xor rsi, rax
    rsi = t121;

    // 0x1806a6c8b: imul rsi, rax
    rsi = t122;

    // 0x1806a6c8f: mov rcx, rsi
    rcx = v5386;

    // 0x1806a6c92: shr rcx, 0x3c
    rcx = t123;

    // 0x1806a6c96: mov r11, rsi
    r11 = v5386;

    // 0x1806a6c99: shr r11, 0x20
    r11 = t124;

    // 0x1806a6c9d: shr r11, cl
    r11 = t125;

    // 0x1806a6ca0: xor r11, rsi
    r11 = t126;

    // 0x1806a6ca3: imul r11, rax
    r11 = t127;

    // 0x1806a6ca7: imul r8, rbx
    r8 = t128;

    // 0x1806a6cb2: mov r12, qword ptr [rbp - 0x50]
    r12 = v2818;

    // 0x1806a6cb9: mov r9, qword ptr [rbp - 0x58]
    r9 = v2894;

    // 0x1806a6cc0: add r10, r8
    r10 = t129;

    // 0x1806a6ccd: sub rcx, r10
    rcx = t130;

    // 0x1806a6cd7: imul rcx, rax
    rcx = v5464;

    // 0x1806a6cdf: xor r11, rdx
    r11 = t131;

    // 0x1806a6cf1: setne cl
    rcx = t132;

    // 0x1806a6cf8: sete bl
    rbx = t133;

    // 0x1806a6d08: mov rsi, r13
    rsi = v5377;

    // 0x1806a6d0b: mov rax, r13
    rax = v5377;

    // 0x1806a6d0e: xor rsi, rdi
    rsi = t134;

    // 0x1806a6d11: imul rsi, rdi
    rsi = t135;

    // 0x1806a6d15: mov rcx, rsi
    rcx = v5556;

    // 0x1806a6d18: shr rcx, 0x3c
    rcx = t136;

    // 0x1806a6d1c: mov r11, rsi
    r11 = v5556;

    // 0x1806a6d1f: shr r11, 0x20
    r11 = t137;

    // 0x1806a6d23: shr r11, cl
    r11 = t138;

    // 0x1806a6d26: xor r11, rsi
    r11 = t139;

    // 0x1806a6d29: imul r11, rdi
    r11 = t140;

    // 0x1806a6d2d: xor r11, rdx
    r11 = t141;

    // 0x1806a6d41: setne dil
    rdi = t142;

    // 0x1806a6d4c: sete cl
    rcx = t143;

    // 0x1806a6d4f: mov r13, rcx
    r13 = v5640;

    // 0x1806a6d63: mov rsi, rax
    rsi = v5547;

    // 0x1806a6d66: mov rdi, rax
    rdi = v5547;

    // 0x1806a6d69: xor rsi, r8
    rsi = t144;

    // 0x1806a6d6c: imul rsi, r8
    rsi = t145;

    // 0x1806a6d70: mov rcx, rsi
    rcx = v5668;

    // 0x1806a6d73: shr rcx, 0x3c
    rcx = t146;

    // 0x1806a6d77: mov r11, rsi
    r11 = v5668;

    // 0x1806a6d7a: shr r11, 0x20
    r11 = t147;

    // 0x1806a6d7e: shr r11, cl
    r11 = t148;

    // 0x1806a6d81: xor r11, rsi
    r11 = t149;

    // 0x1806a6d84: imul r11, r8
    r11 = t150;

    // 0x1806a6d88: mov eax, ebx
    rax = t151;

    // 0x1806a6d8a: and al, r13b
    rax = t152;

    // 0x1806a6d8d: and al, r9b
    rax = t153;

    // 0x1806a6d90: xor r11, rdx
    r11 = t154;

    // 0x1806a6da5: setne r8b
    r8 = t155;

    // 0x1806a6db0: sete sil
    rsi = t156;

    // 0x1806a6db4: mov ebx, esi
    rbx = t157;

    // 0x1806a6dc3: mov r13, rdi
    r13 = v5659;

    // 0x1806a6dc6: xor r13, rsi
    r13 = t158;

    // 0x1806a6dc9: imul r13, rsi
    r13 = t159;

    // 0x1806a6dcd: mov rcx, r13
    rcx = v5792;

    // 0x1806a6dd0: shr rcx, 0x3c
    rcx = t160;

    // 0x1806a6dd4: mov rdi, r13
    rdi = v5792;

    // 0x1806a6dd7: shr rdi, 0x20
    rdi = t161;

    // 0x1806a6ddb: shr rdi, cl
    rdi = t162;

    // 0x1806a6de8: mov r8, qword ptr [rbp - 0x48]
    r8 = v4691;

    // 0x1806a6df0: xor rdi, r13
    rdi = t163;

    // 0x1806a6df3: imul rdi, rsi
    rdi = t164;

    // 0x1806a6df7: xor rdi, rdx
    rdi = t165;

    // 0x1806a6dfe: mov rcx, rdi
    rcx = v5846;

    // 0x1806a6e08: sub rcx, r10
    rcx = t166;

    // 0x1806a6e0b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5485;

    // 0x1806a6e0f: sub rcx, rdi
    rcx = t167;

    // 0x1806a6e1c: add r9, rcx
    r9 = t168;

    // 0x1806a6e1f: movzx eax, al
    rax = t169;

    // 0x1806a6e22: and eax, ebx
    rax = t170;

    // 0x1806a6e24: mov r8, rax
    r8 = v5910;

    // 0x1806a6e31: mov rsi, r11
    rsi = v5833;

    // 0x1806a6e34: xor rsi, rdx
    rsi = v5919;

    // 0x1806a6e3b: mov rcx, rsi
    rcx = v5930;

    // 0x1806a6e42: mov rax, rsi
    rax = v5930;

    // 0x1806a6e4c: mov rcx, r9
    rcx = v5897;

    // 0x1806a6e4f: imul rcx, r8
    rcx = t171;

    // 0x1806a6e5a: mov r9, r8
    r9 = v5917;

    // 0x1806a6e5d: lea r8, [rdi + rcx]
    r8 = t172;

    // 0x1806a6e68: lea rcx, [r10 + r8]
    rcx = t173;

    // 0x1806a6e76: sub r8, rcx
    r8 = t174;

    // 0x1806a6e8a: mov r10, r11
    r10 = v5833;

    // 0x1806a6e8d: xor r10, rsi
    r10 = v6014;

    // 0x1806a6e94: mov rcx, r10
    rcx = v6025;

    // 0x1806a6e9b: mov rdi, r10
    rdi = v6025;

    // 0x1806a6ec6: mov r10, r11
    r10 = v5833;

    // 0x1806a6ec9: xor r10, rax
    r10 = v6081;

    // 0x1806a6ed0: mov rcx, r10
    rcx = v6092;

    // 0x1806a6ed7: mov r13, r10
    r13 = v6092;

    // 0x1806a6efb: mov r15, qword ptr [rbp - 0x90]
    r15 = v4303;

    // 0x1806a6f20: mov r10, r11
    r10 = v5833;

    // 0x1806a6f23: xor r10, rsi
    r10 = v6185;

    // 0x1806a6f2a: mov rcx, r10
    rcx = v6196;

    // 0x1806a6f31: mov r13, r10
    r13 = v6196;

    // 0x1806a6f62: mov r10, rcx
    r10 = v6266;

    // 0x1806a6f65: mov al, byte ptr [rbp - 1]
    rax = t175;

    // 0x1806a6f68: and al, byte ptr [rbp - 0xa8]
    rax = t176;

    // 0x1806a6f6e: movzx eax, al
    rax = t177;

    // 0x1806a6f71: and eax, dword ptr [rbp - 0x38]
    rax = t178;

    // 0x1806a6f74: or rax, qword ptr [rbp - 0xd0]
    rax = v6289;

    // 0x1806a6f82: or eax, dword ptr [rbp - 0x70]
    rax = t178;

    // 0x1806a6f85: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3360;

    // 0x1806a6f8c: or ecx, eax
    rcx = t178;

    // 0x1806a6f8e: mov rax, qword ptr [rbp - 0x150]
    rax = v2864;

    // 0x1806a6f99: mov rsi, r12
    rsi = v5441;

    // 0x1806a6fa9: and eax, ecx
    rax = t179;

    // 0x1806a6fab: mov cl, byte ptr [rbp - 3]
    rcx = t180;

    // 0x1806a6fae: or cl, r13b
    rcx = t181;

    // 0x1806a6fb1: mov r12, r9
    r12 = v5976;

    // 0x1806a6fb4: or eax, r12d
    rax = t182;

    // 0x1806a6fbb: and r13d, eax
    r13 = t183;

    // 0x1806a6fbe: and r13d, 1
    r13 = t184;

    // 0x1806a6fc2: or r13d, r10d
    r13 = t184;

    // 0x1806a6fc5: mov rax, qword ptr [rbp - 0x78]
    rax = v3152;

    // 0x1806a6fc9: sub rax, r11
    rax = v6427;

    // 0x1806a6fd0: add rax, r11
    rax = v5833;

    // 0x1806a6fe1: xor r11, rdx
    r11 = v6460;

    // 0x1806a6fe8: mov rcx, r11
    rcx = v6469;

    // 0x1806a6fef: mov r15, r11
    r15 = v6469;

    // 0x1806a7003: mov rax, r15
    rax = v6509;

    // 0x1806a7006: sub rax, qword ptr [rbp - 0x108]
    rax = t185;

    // 0x1806a700d: sub rax, qword ptr [rbp - 0x18]
    rax = t186;

    // 0x1806a7011: sub rax, qword ptr [rbp - 0x110]
    rax = t187;

    // 0x1806a7018: sub rax, r8
    rax = v6534;

    // 0x1806a7025: add rdx, rax
    rdx = t188;

    // 0x1806a7028: add r14, qword ptr [rbp - 0x40]
    r14 = t189;

    // 0x1806a702c: add r14, qword ptr [rbp - 0x128]
    r14 = t190;

    // 0x1806a7033: add r14, qword ptr [rbp - 0x118]
    r14 = t191;

    // 0x1806a703a: add r14, r8
    r14 = v6576;

    // 0x1806a7047: add rbx, r14
    rbx = t192;

    // 0x1806a704a: mov r8, r10
    r8 = v6273;

    // 0x1806a7058: add rbx, rdx
    rbx = v6594;

    // 0x1806a706c: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3087;

    // 0x1806a7073: sub rcx, rax
    rcx = t193;

    // 0x1806a7080: add rdi, rcx
    rdi = t194;

    // 0x1806a7090: mov rax, qword ptr [rbp - 0x10]
    rax = v6159;

    // 0x1806a7094: or r8, rax
    r8 = v6677;

    // 0x1806a7097: mov r10, qword ptr [rbp - 0x20]
    r10 = v5472;

    // 0x1806a709b: mov r11, qword ptr [rbp - 0x100]
    r11 = v6296;

    // 0x1806a70a2: or r11, r10
    r11 = t195;

    // 0x1806a70a5: mov rdx, r11
    rdx = v6690;

    // 0x1806a70a8: or rdx, r12
    rdx = t196;

    // 0x1806a70ab: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3479;

    // 0x1806a70af: or rdx, rcx
    rdx = v6699;

    // 0x1806a70b2: mov r14, qword ptr [rbp - 0x60]
    r14 = v3360;

    // 0x1806a70b6: or rdx, r14
    rdx = v6708;

    // 0x1806a70b9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3581;

    // 0x1806a70bd: or rdx, rsi
    rdx = v6717;

    // 0x1806a70c0: or rdx, r8
    rdx = v6726;

    // 0x1806a70c3: imul rdi, rdx
    rdi = t197;

    // 0x1806a70c7: add r9, rdi
    r9 = t198;

    // 0x1806a70ca: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x1806a70d8: mov r9, rax
    r9 = v6752;

    // 0x1806a70db: mov rax, qword ptr [rbp - 0xb0]
    rax = v3113;

    // 0x1806a70e2: mov rdi, qword ptr [rbp - 0x140]
    rdi = v4373;

    // 0x1806a70e9: sub rax, rdi
    rax = v6778;

    // 0x1806a70ec: imul rax, r13
    rax = t199;

    // 0x1806a70f0: add rax, rdi
    rax = v6790;

    // 0x1806a70f7: mov rax, qword ptr [rbp - 0x170]
    rax = v3126;

    // 0x1806a70fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3206;

    // 0x1806a7105: sub rdi, rax
    rdi = t200;

    // 0x1806a7108: imul rdi, qword ptr [rbp - 0x88]
    rdi = v6817;

    // 0x1806a7110: mov r13, qword ptr [rbp - 0x148]
    r13 = v3667;

    // 0x1806a7117: sub r13, rax
    r13 = t201;

    // 0x1806a711a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v2792;

    // 0x1806a7121: add r13, rbx
    r13 = t202;

    // 0x1806a7124: sub r13, rdi
    r13 = t203;

    // 0x1806a7127: imul r13, qword ptr [rbp - 0x30]
    r13 = t204;

    // 0x1806a712c: add r13, rdi
    r13 = t205;

    // 0x1806a712f: add rax, r13
    rax = t206;

    // 0x1806a7132: mov rdi, rax
    rdi = v6869;

    // 0x1806a7135: mov rax, r10
    rax = v6686;

    // 0x1806a7138: or rax, r12
    rax = t207;

    // 0x1806a713b: or rax, r8
    rax = v6881;

    // 0x1806a713e: neg r13
    r13 = t208;

    // 0x1806a7141: imul r13, rax
    r13 = t209;

    // 0x1806a7145: add r13, rdi
    r13 = t210;

    // 0x1806a714f: or r11, rcx
    r11 = v6690;

    // 0x1806a7152: mov rax, r14
    rax = v6715;

    // 0x1806a7155: or rax, rsi
    rax = v6724;

    // 0x1806a7158: or rax, r11
    rax = v6926;

    // 0x1806a7165: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3139;

    // 0x1806a716c: imul rsi, rdi
    rsi = t211;

    // 0x1806a7170: mov r14, qword ptr [rbp - 0x158]
    r14 = v2839;

    // 0x1806a7177: add rdi, r14
    rdi = t212;

    // 0x1806a717a: add rsi, r14
    rsi = t213;

    // 0x1806a717d: imul rax, rdi
    rax = t214;

    // 0x1806a7181: sub rsi, rax
    rsi = t215;

    // 0x1806a7184: imul rsi, r12
    rsi = t216;

    // 0x1806a7188: mov r13, r12
    r13 = v6392;

    // 0x1806a718b: sub rdi, rax
    rdi = t217;

    // 0x1806a718e: sub rdi, rsi
    rdi = t218;

    // 0x1806a7191: mov r14, qword ptr [rbp - 0x178]
    r14 = v2971;

    // 0x1806a7198: add rax, r14
    rax = t219;

    // 0x1806a719b: add rax, rsi
    rax = t220;

    // 0x1806a71a2: add rax, rdi
    rax = v7019;

    // 0x1806a71ac: mov rcx, qword ptr [rbp - 0x120]
    rcx = v5756;

    // 0x1806a71b3: or rcx, qword ptr [rbp - 0x28]
    rcx = t221;

    // 0x1806a71b7: mov rax, qword ptr [rbp - 0x130]
    rax = v5627;

    // 0x1806a71be: or rax, rcx
    rax = t222;

    // 0x1806a71c1: or rax, r8
    rax = v7061;

    // 0x1806a71c4: mov rcx, rax
    rcx = v7068;

    // 0x1806a71d1: imul rax, rcx
    rax = t223;

    // 0x1806a71df: add rsi, rax
    rsi = t224;

    // 0x1806a71e2: imul rsi, rbx
    rsi = t225;

    // 0x1806a71ed: imul rdx, qword ptr [rbp - 0x168]
    rdx = t226;

    // 0x1806a71f5: add rdx, r14
    rdx = t227;

    // 0x1806a71ff: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6441;

    // 0x1806a720a: mov rdx, r12
    rdx = v6392;

    // 0x1806a720d: mov r8, qword ptr [rbp - 0x180]
    r8 = v3165;

    // 0x1806a7214: imul rdx, r8
    rdx = t228;

    // 0x1806a7222: imul rax, rdx
    rax = t229;

    // 0x1806a7230: imul rdi, rdx
    rdi = t230;

    // 0x1806a7234: add rax, r8
    rax = t231;

    // 0x1806a7241: imul rdx, r8
    rdx = t232;

    // 0x1806a724f: imul rsi, r8
    rsi = t233;

    // 0x1806a7253: add rdx, rdi
    rdx = t234;

    // 0x1806a7256: add rsi, rdi
    rsi = t235;

    // 0x1806a725e: add rax, rdx
    rax = v7164;

    // 0x1806a7261: sub rsi, rdx
    rsi = v7192;

    // 0x1806a7264: mov r9, qword ptr [rbp - 0xf8]
    r9 = v6273;

    // 0x1806a726f: add rsi, rax
    rsi = v7204;

    // 0x1806a727c: mov r14, qword ptr [rbp - 0x188]
    r14 = v3191;

    // 0x1806a728b: mov r8, qword ptr [rbp - 0x190]
    r8 = v3178;

    // 0x1806a7295: mov eax, dword ptr [rbp - 0x38]
    rax = t236;

    // 0x1806a7298: and al, byte ptr [rbp - 1]
    rax = t237;

    // 0x1806a729b: movzx eax, al
    rax = t238;

    // 0x1806a729e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5074;

    // 0x1806a72a5: and edi, eax
    rdi = t239;

    // 0x1806a72a7: mov ebx, dword ptr [rbp - 0x7c]
    rbx = t240;

    // 0x1806a72aa: and bl, byte ptr [rbp - 2]
    rbx = t241;

    // 0x1806a72ad: mov r10, qword ptr [rbp - 0x50]
    r10 = v2818;

    // 0x1806a72b7: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4303;

    // 0x1806a72c0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2894;

    // 0x1806a72c6: and bl, dl
    rbx = t242;

    // 0x1806a72c8: movzx edx, bl
    rdx = t243;

    // 0x1806a72cb: mov rbx, qword ptr [rbp - 0x138]
    rbx = v5640;

    // 0x1806a72d2: and ebx, edx
    rbx = t244;

    // 0x1806a72d4: or rcx, qword ptr [rbp - 0xd0]
    rcx = v2956;

    // 0x1806a72db: or rcx, rax
    rcx = v7316;

    // 0x1806a72de: or rcx, rdi
    rcx = t245;

    // 0x1806a72e1: or rcx, rbx
    rcx = t246;

    // 0x1806a72e4: or rcx, qword ptr [rbp - 0x60]
    rcx = v7365;

    // 0x1806a72e8: mov rax, qword ptr [rbp - 0x68]
    rax = v3581;

    // 0x1806a72ec: or rax, qword ptr [rbp - 0x70]
    rax = v3479;

    // 0x1806a72f0: or rax, rcx
    rax = v7372;

    // 0x1806a72f3: or rax, r9
    rax = v7388;

    // 0x1806a72f6: imul r8, rax
    r8 = t247;

    // 0x1806a72fa: mul r14
    rax = t248;
    rdx = t249;

    // 0x1806a72fd: add rdx, r8
    rdx = t250;

    // 0x1806a7300: add rax, r12
    rax = t251;

    // 0x1806a7303: adc rdx, r11
    rdx = t252;

    // 0x1806a7306: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2673;

    // 0x1806a7332: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3061;

    // 0x1806a7349: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4928;

    // 0x1806a7350: imul rdx, rcx
    rdx = v7491;

    // 0x1806a7364: add rsi, qword ptr [rbp - 0x48]
    rsi = t253;

    // 0x1806a7368: imul rsi, r13
    rsi = t254;

    // 0x1806a736c: sub rdi, rsi
    rdi = t255;

    // 0x1806a736f: mov r8, rdi
    r8 = v7535;

    // 0x1806a737c: add rdi, r8
    rdi = t256;

    // 0x1806a737f: add rdi, r15
    rdi = t257;

    // 0x1806a7385: add rdx, rsi
    rdx = t258;

    // 0x1806a7392: add rax, rdx
    rax = t259;

    // 0x1806a7399: mov rbx, r9
    rbx = v7220;

    // 0x1806a739c: add rax, rdi
    rax = v7581;

    // 0x1806a73b1: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3100;

    // 0x1806a73bb: add rax, qword ptr [rbp - 0x40]
    rax = t260;

    // 0x1806a73d1: mov rdx, rcx
    rdx = v7499;

    // 0x1806a73d4: imul rax, rcx
    rax = v7645;

    // 0x1806a73e2: imul rdx, rcx
    rdx = v7653;

    // 0x1806a73e6: mov rcx, rdx
    rcx = v7655;

    // 0x1806a73f6: imul rdx, qword ptr [rbp - 0x30]
    rdx = t261;

    // 0x1806a73fb: sub rcx, rdx
    rcx = t262;

    // 0x1806a7408: add rsi, rcx
    rsi = t263;

    // 0x1806a740b: imul rsi, qword ptr [rbp - 0x20]
    rsi = v7685;

    // 0x1806a7410: sub rcx, rsi
    rcx = t264;

    // 0x1806a741d: lea r8, [rcx + rdi]
    r8 = t265;

    // 0x1806a7421: imul r8, r13
    r8 = t266;

    // 0x1806a7425: sub rcx, r8
    rcx = t267;

    // 0x1806a7432: add r9, rcx
    r9 = t268;

    // 0x1806a743a: sub rcx, r9
    rcx = v7713;

    // 0x1806a743d: add rcx, rdi
    rcx = t269;

    // 0x1806a7447: add rax, rdx
    rax = t270;

    // 0x1806a744a: add rax, rsi
    rax = t271;

    // 0x1806a744d: add rax, r8
    rax = t272;

    // 0x1806a7450: add rax, r9
    rax = v7779;

    // 0x1806a7453: add rax, rcx
    rax = v7787;

    // 0x1806a7456: add rax, qword ptr [rbp - 0x18]
    rax = t273;

    // 0x1806a7464: add rcx, rax
    rcx = t274;

    // 0x1806a746e: pop rbp
    rbp = v2057;

    // 0x1803bdd56: mov rsp, r12
    rsp = v7435;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6744;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6794;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6907;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7031;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7112;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7131;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7226;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t275;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803bdd66: call qword ptr [rax + 0x10]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t276;
    *(uint8_t*)0x7fff001fee4e = t277;
    *(uint8_t*)0x7fff001fee4d = t278;
    *(uint8_t*)0x7fff001fee4c = t279;
    *(uint8_t*)0x7fff001fee4b = t280;
    *(uint8_t*)0x7fff001fee4a = t281;
    *(uint8_t*)0x7fff001fee49 = t282;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t283;
    *(uint8_t*)0x7fff001fee7e = t284;
    *(uint8_t*)0x7fff001fee7d = t285;
    *(uint8_t*)0x7fff001fee7c = t286;
    *(uint8_t*)0x7fff001fee7b = t287;
    *(uint8_t*)0x7fff001fee7a = t288;
    *(uint8_t*)0x7fff001fee79 = t289;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t290;
    *(uint8_t*)0x7fff001fee26 = t291;
    *(uint8_t*)0x7fff001fee25 = t292;
    *(uint8_t*)0x7fff001fee24 = t293;
    *(uint8_t*)0x7fff001fee23 = t294;
    *(uint8_t*)0x7fff001fee22 = t295;
    *(uint8_t*)0x7fff001fee21 = t296;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t297;
    *(uint8_t*)0x7fff001feebe = t298;
    *(uint8_t*)0x7fff001feebd = t299;
    *(uint8_t*)0x7fff001feebc = t300;
    *(uint8_t*)0x7fff001feebb = t301;
    *(uint8_t*)0x7fff001feeba = t302;
    *(uint8_t*)0x7fff001feeb9 = t303;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t304;
    *(uint8_t*)0x7fff001feec6 = t305;
    *(uint8_t*)0x7fff001feec5 = t306;
    *(uint8_t*)0x7fff001feec4 = t307;
    *(uint8_t*)0x7fff001feec3 = t308;
    *(uint8_t*)0x7fff001feec2 = t309;
    *(uint8_t*)0x7fff001feec1 = t310;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t311;
    *(uint8_t*)0x7fff001feee6 = t312;
    *(uint8_t*)0x7fff001feee5 = t313;
    *(uint8_t*)0x7fff001feee4 = t314;
    *(uint8_t*)0x7fff001feee3 = t315;
    *(uint8_t*)0x7fff001feee2 = t316;
    *(uint8_t*)0x7fff001feee1 = t317;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t318;
    *(uint8_t*)0x7fff001feefe = t319;
    *(uint8_t*)0x7fff001feefd = t320;
    *(uint8_t*)0x7fff001feefc = t321;
    *(uint8_t*)0x7fff001feefb = t322;
    *(uint8_t*)0x7fff001feefa = t323;
    *(uint8_t*)0x7fff001feef9 = t324;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t325;
    *(uint8_t*)0x7fff001fef0e = t326;
    *(uint8_t*)0x7fff001fef0d = t327;
    *(uint8_t*)0x7fff001fef0c = t328;
    *(uint8_t*)0x7fff001fef0b = t329;
    *(uint8_t*)0x7fff001fef0a = t330;
    *(uint8_t*)0x7fff001fef09 = t331;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t332;
    *(uint8_t*)0x7fff001fef36 = t333;
    *(uint8_t*)0x7fff001fef35 = t334;
    *(uint8_t*)0x7fff001fef34 = t335;
    *(uint8_t*)0x7fff001fef33 = t336;
    *(uint8_t*)0x7fff001fef32 = t337;
    *(uint8_t*)0x7fff001fef31 = t338;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t346;
    *(uint8_t*)0x7fff001fef7e = t347;
    *(uint8_t*)0x7fff001fef7d = t348;
    *(uint8_t*)0x7fff001fef7c = t349;
    *(uint8_t*)0x7fff001fef7b = t350;
    *(uint8_t*)0x7fff001fef7a = t351;
    *(uint8_t*)0x7fff001fef79 = t352;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t353;
    *(uint8_t*)0x7fff001fefbe = t354;
    *(uint8_t*)0x7fff001fefbd = t355;
    *(uint8_t*)0x7fff001fefbc = t356;
    *(uint8_t*)0x7fff001fefbb = t357;
    *(uint8_t*)0x7fff001fefba = t358;
    *(uint8_t*)0x7fff001fefb9 = t359;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d7721: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181266f64: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181266f75: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1806a63be: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806a63d1: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1806a63e0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t360;
    *(uint8_t*)0x7fff001fedfe = t361;
    *(uint8_t*)0x7fff001fedfd = t362;
    *(uint8_t*)0x7fff001fedfc = t363;
    *(uint8_t*)0x7fff001fedfb = t364;
    *(uint8_t*)0x7fff001fedfa = t365;
    *(uint8_t*)0x7fff001fedf9 = t366;
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1806a6415: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2a6e1aa4a704e7d5;

    // 0x1806a641c: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2864;

    // 0x1806a642f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2a6e1aa4a704e7d6;

    // 0x1806a6439: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2894;

    // 0x1806a6449: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x49b362e380bc905a;

    // 0x1806a6450: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2926;

    // 0x1806a6461: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x49b362e380bc9059;

    // 0x1806a6468: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2956;

    // 0x1806a647f: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t367;
    *(uint8_t*)0x7fff001fecbe = t368;
    *(uint8_t*)0x7fff001fecbd = t369;
    *(uint8_t*)0x7fff001fecbc = t370;
    *(uint8_t*)0x7fff001fecbb = t371;
    *(uint8_t*)0x7fff001fecba = t372;
    *(uint8_t*)0x7fff001fecb9 = t373;
    *(uint64_t*)0x7fff001fecb8 = v2971;

    // 0x1806a64ba: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t374;
    *(uint8_t*)0x7fff001fecde = t375;
    *(uint8_t*)0x7fff001fecdd = t376;
    *(uint8_t*)0x7fff001fecdc = t377;
    *(uint8_t*)0x7fff001fecdb = t378;
    *(uint8_t*)0x7fff001fecda = t379;
    *(uint8_t*)0x7fff001fecd9 = t380;
    *(uint64_t*)0x7fff001fecd8 = v2839;

    // 0x1806a64c9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xf6;
    *(uint8_t*)0x7fff001fed5e = 0x2d;
    *(uint8_t*)0x7fff001fed5d = 0x21;
    *(uint8_t*)0x7fff001fed5c = 0xb4;
    *(uint8_t*)0x7fff001fed5b = 0xba;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xba;
    *(uint64_t*)0x7fff001fed58 = v3061;

    // 0x1806a64d5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t381;
    *(uint8_t*)0x7fff001fee06 = t382;
    *(uint8_t*)0x7fff001fee05 = t383;
    *(uint8_t*)0x7fff001fee04 = t384;
    *(uint8_t*)0x7fff001fee03 = t385;
    *(uint8_t*)0x7fff001fee02 = t386;
    *(uint8_t*)0x7fff001fee01 = t387;
    *(uint64_t*)0x7fff001fee00 = v3074;

    // 0x1806a64de: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t388;
    *(uint8_t*)0x7fff001fecd6 = t389;
    *(uint8_t*)0x7fff001fecd5 = t390;
    *(uint8_t*)0x7fff001fecd4 = t391;
    *(uint8_t*)0x7fff001fecd3 = t392;
    *(uint8_t*)0x7fff001fecd2 = t393;
    *(uint8_t*)0x7fff001fecd1 = t394;
    *(uint64_t*)0x7fff001fecd0 = v3087;

    // 0x1806a64ea: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x7f;
    *(uint8_t*)0x7fff001fed72 = 0xff;
    *(uint8_t*)0x7fff001fed71 = 0xb6;
    *(uint64_t*)0x7fff001fed70 = v3100;

    // 0x1806a64f6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t395;
    *(uint8_t*)0x7fff001fed86 = t396;
    *(uint8_t*)0x7fff001fed85 = t397;
    *(uint8_t*)0x7fff001fed84 = t398;
    *(uint8_t*)0x7fff001fed83 = t399;
    *(uint8_t*)0x7fff001fed82 = t400;
    *(uint8_t*)0x7fff001fed81 = t401;
    *(uint64_t*)0x7fff001fed80 = v3113;

    // 0x1806a6505: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t402;
    *(uint8_t*)0x7fff001fecc6 = t403;
    *(uint8_t*)0x7fff001fecc5 = t404;
    *(uint8_t*)0x7fff001fecc4 = t405;
    *(uint8_t*)0x7fff001fecc3 = t406;
    *(uint8_t*)0x7fff001fecc2 = t407;
    *(uint8_t*)0x7fff001fecc1 = t408;
    *(uint64_t*)0x7fff001fecc0 = v3126;

    // 0x1806a6514: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t409;
    *(uint8_t*)0x7fff001fed9e = t410;
    *(uint8_t*)0x7fff001fed9d = t411;
    *(uint8_t*)0x7fff001fed9c = t412;
    *(uint8_t*)0x7fff001fed9b = t413;
    *(uint8_t*)0x7fff001fed9a = t414;
    *(uint8_t*)0x7fff001fed99 = t415;
    *(uint64_t*)0x7fff001fed98 = v3139;

    // 0x1806a6523: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3152;

    // 0x1806a652f: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t416;
    *(uint8_t*)0x7fff001fecb6 = t417;
    *(uint8_t*)0x7fff001fecb5 = t418;
    *(uint8_t*)0x7fff001fecb4 = t419;
    *(uint8_t*)0x7fff001fecb3 = t420;
    *(uint8_t*)0x7fff001fecb2 = t421;
    *(uint8_t*)0x7fff001fecb1 = t422;
    *(uint64_t*)0x7fff001fecb0 = v3165;

    // 0x1806a653e: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3178;

    // 0x1806a654d: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3191;

    // 0x1806a65bb: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t423;
    *(uint8_t*)0x7fff001fecce = t424;
    *(uint8_t*)0x7fff001feccd = t425;
    *(uint8_t*)0x7fff001feccc = t426;
    *(uint8_t*)0x7fff001feccb = t427;
    *(uint8_t*)0x7fff001fecca = t428;
    *(uint8_t*)0x7fff001fecc9 = t429;
    *(uint64_t*)0x7fff001fecc8 = v3310;

    // 0x1806a65d3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806a65da: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3360;

    // 0x1806a65eb: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3206;

    // 0x1806a6617: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3306;

    // 0x1806a662a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806a6631: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3479;

    // 0x1806a665e: mov dword ptr [rbp - 0x40], r8d
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x1806a6678: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806a667e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3581;

    // 0x1806a668a: mov dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x1806a66d5: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0xb;
    *(uint8_t*)0x7fff001fecee = 0xbe;
    *(uint8_t*)0x7fff001feced = 0x9f;
    *(uint8_t*)0x7fff001fecec = 0x3e;
    *(uint8_t*)0x7fff001feceb = 0x36;
    *(uint8_t*)0x7fff001fecea = 0xed;
    *(uint8_t*)0x7fff001fece9 = 0x23;
    *(uint64_t*)0x7fff001fece8 = v3667;

    // 0x1806a66f1: mov qword ptr [rbx + r10], r9
    *(uint64_t*)0x7fff001fed40 = v3654;

    // 0x1806a6755: mov dword ptr [r9 + r10], ebx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1806a67a1: mov qword ptr [r9 + r10], rbx
    *(uint64_t*)0x7fff001fed40 = v3878;

    // 0x1806a67ed: mov qword ptr [r9 + r10], rbx
    *(uint64_t*)0x7fff001fed40 = v3961;

    // 0x1806a685a: movdqu xmmword ptr [rcx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0xc;
    *(uint8_t*)0x7fff001fed46 = 0xcd;
    *(uint8_t*)0x7fff001fed45 = 0x20;
    *(uint8_t*)0x7fff001fed44 = 0x46;
    *(uint8_t*)0x7fff001fed43 = 0x36;
    *(uint8_t*)0x7fff001fed42 = 0xe6;
    *(uint8_t*)0x7fff001fed41 = 0xd4;
    *(uint128_t*)0x7fff001fed40 = 0xccd204636e6d4f8;

    // 0x1806a6893: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x7d;
    *(uint8_t*)0x7fff001fede6 = 0xa8;
    *(uint8_t*)0x7fff001fede5 = 0x3b;
    *(uint8_t*)0x7fff001fede4 = 0x19;
    *(uint8_t*)0x7fff001fede3 = 0x12;
    *(uint8_t*)0x7fff001fede2 = 0x5e;
    *(uint8_t*)0x7fff001fede1 = 0x77;
    *(uint64_t*)0x7fff001fede0 = v2818;

    // 0x1806a68df: cmp r13, r9
    *(bytes<0>*)<sym> = 0xbaf617c1b029dabf;

    // 0x1806a68e2: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1806a68f3: cmp r13, r9
    *(bytes<0>*)<sym> = 0xbaf617c1b029dac0;

    // 0x1806a68fa: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4303;

    // 0x1806a693c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4373;

    // 0x1806a6a4f: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4691;

    // 0x1806a6a98: cmp rbx, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1806a6a9f: and r9d, edi
    *(bytes<0>*)<sym> = t431;

    // 0x1806a6b02: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x1806a6b10: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4928;

    // 0x1806a6b44: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = t432;

    // 0x1806a6b88: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5074;

    // 0x1806a6bcb: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t433;
    *(uint8_t*)0x7fff001fee2f = t433;

    // 0x1806a6bda: and eax, r10d
    *(bytes<0>*)<sym> = t434;

    // 0x1806a6bdd: and eax, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t435;

    // 0x1806a6c0c: and edi, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t436;

    // 0x1806a6c12: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t437;
    *(uint8_t*)0x7fff001fee06 = t438;
    *(uint8_t*)0x7fff001fee05 = t439;
    *(uint8_t*)0x7fff001fee04 = t440;
    *(uint8_t*)0x7fff001fee03 = t441;
    *(uint8_t*)0x7fff001fee02 = t442;
    *(uint8_t*)0x7fff001fee01 = t443;
    *(uint64_t*)0x7fff001fee00 = v5233;

    // 0x1806a6c2e: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t444;
    *(uint8_t*)0x7fff001fedf6 = t445;
    *(uint8_t*)0x7fff001fedf5 = t446;
    *(uint8_t*)0x7fff001fedf4 = t447;
    *(uint8_t*)0x7fff001fedf3 = t448;
    *(uint8_t*)0x7fff001fedf2 = t449;
    *(uint8_t*)0x7fff001fedf1 = t450;
    *(uint64_t*)0x7fff001fedf0 = v5275;

    // 0x1806a6cab: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t451;
    *(uint8_t*)0x7fff001fed0e = t452;
    *(uint8_t*)0x7fff001fed0d = t453;
    *(uint8_t*)0x7fff001fed0c = t454;
    *(uint8_t*)0x7fff001fed0b = t455;
    *(uint8_t*)0x7fff001fed0a = t456;
    *(uint8_t*)0x7fff001fed09 = t457;
    *(uint64_t*)0x7fff001fed08 = v5426;

    // 0x1806a6cd3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5472;

    // 0x1806a6cdb: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t458;
    *(uint8_t*)0x7fff001fee1e = t459;
    *(uint8_t*)0x7fff001fee1d = t460;
    *(uint8_t*)0x7fff001fee1c = t461;
    *(uint8_t*)0x7fff001fee1b = t462;
    *(uint8_t*)0x7fff001fee1a = t463;
    *(uint8_t*)0x7fff001fee19 = t464;
    *(uint64_t*)0x7fff001fee18 = v5485;

    // 0x1806a6cee: cmp r11, rax
    *(bytes<0>*)<sym> = t465;

    // 0x1806a6cf4: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5524;

    // 0x1806a6cfb: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t466;
    *(uint8_t*)0x7fff001fee2e = t466;

    // 0x1806a6d3e: cmp r11, rsi
    *(bytes<0>*)<sym> = t467;

    // 0x1806a6d45: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5627;

    // 0x1806a6d52: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v5640;

    // 0x1806a6d88: mov eax, ebx
    *(bytes<0>*)<sym> = t468;

    // 0x1806a6da2: cmp r11, rcx
    *(bytes<0>*)<sym> = t469;

    // 0x1806a6da9: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5756;

    // 0x1806a6db4: mov ebx, esi
    *(bytes<0>*)<sym> = t470;

    // 0x1806a6db6: mov dword ptr [rbp - 0x7c], esi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = t471;
    *(uint32_t*)0x7fff001fedb4 = t470;

    // 0x1806a6dfa: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t472;
    *(uint8_t*)0x7fff001fedee = t473;
    *(uint8_t*)0x7fff001feded = t474;
    *(uint8_t*)0x7fff001fedec = t475;
    *(uint8_t*)0x7fff001fedeb = t476;
    *(uint8_t*)0x7fff001fedea = t477;
    *(uint8_t*)0x7fff001fede9 = t478;
    *(uint64_t*)0x7fff001fede8 = v5846;

    // 0x1806a6e01: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t479;
    *(uint8_t*)0x7fff001fed2e = t480;
    *(uint8_t*)0x7fff001fed2d = t481;
    *(uint8_t*)0x7fff001fed2c = t482;
    *(uint8_t*)0x7fff001fed2b = t483;
    *(uint8_t*)0x7fff001fed2a = t484;
    *(uint8_t*)0x7fff001fed29 = t485;
    *(uint64_t*)0x7fff001fed28 = v5454;

    // 0x1806a6e1f: movzx eax, al
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x1806a6e22: and eax, ebx
    *(bytes<0>*)<sym> = t488;

    // 0x1806a6e53: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t489;
    *(uint8_t*)0x7fff001fed26 = t490;
    *(uint8_t*)0x7fff001fed25 = t491;
    *(uint8_t*)0x7fff001fed24 = t492;
    *(uint8_t*)0x7fff001fed23 = t493;
    *(uint8_t*)0x7fff001fed22 = t494;
    *(uint8_t*)0x7fff001fed21 = t495;
    *(uint64_t*)0x7fff001fed20 = v5961;

    // 0x1806a6e61: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t496;
    *(uint8_t*)0x7fff001fed1e = t497;
    *(uint8_t*)0x7fff001fed1d = t498;
    *(uint8_t*)0x7fff001fed1c = t499;
    *(uint8_t*)0x7fff001fed1b = t500;
    *(uint8_t*)0x7fff001fed1a = t501;
    *(uint8_t*)0x7fff001fed19 = t502;
    *(uint64_t*)0x7fff001fed18 = v5978;

    // 0x1806a6f08: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6159;

    // 0x1806a6f52: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd92a1b673eaaef83;

    // 0x1806a6f6e: movzx eax, al
    *(bytes<0>*)<sym> = t503;
    *(bytes<0>*)<sym> = t504;

    // 0x1806a6f71: and eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t505;

    // 0x1806a6f7b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t506;
    *(uint8_t*)0x7fff001fed36 = t507;
    *(uint8_t*)0x7fff001fed35 = t508;
    *(uint8_t*)0x7fff001fed34 = t509;
    *(uint8_t*)0x7fff001fed33 = t510;
    *(uint8_t*)0x7fff001fed32 = t511;
    *(uint8_t*)0x7fff001fed31 = t512;
    *(uint64_t*)0x7fff001fed30 = v6296;

    // 0x1806a6f95: or qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5524;

    // 0x1806a6fa9: and eax, ecx
    *(bytes<0>*)<sym> = t513;

    // 0x1806a6fb4: or eax, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x1806a6fbb: and r13d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x1806a6fbe: and r13d, 1
    *(bytes<0>*)<sym> = t516;

    // 0x1806a6fd3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6441;

    // 0x1806a704d: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6273;

    // 0x1806a705b: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t517;
    *(uint8_t*)0x7fff001fee1e = t518;
    *(uint8_t*)0x7fff001fee1d = t519;
    *(uint8_t*)0x7fff001fee1c = t520;
    *(uint8_t*)0x7fff001fee1b = t521;
    *(uint8_t*)0x7fff001fee1a = t522;
    *(uint8_t*)0x7fff001fee19 = t523;
    *(uint64_t*)0x7fff001fee18 = v6619;

    // 0x1806a70d1: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t517;
    *(uint8_t*)0x7fff001fee46 = t518;
    *(uint8_t*)0x7fff001fee45 = t519;
    *(uint8_t*)0x7fff001fee44 = t520;
    *(uint8_t*)0x7fff001fee43 = t521;
    *(uint8_t*)0x7fff001fee42 = t522;
    *(uint8_t*)0x7fff001fee41 = t523;
    *(uint64_t*)0x7fff001fee40 = v6619;

    // 0x1806a70d4: mov qword ptr [rax + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t524;
    *(uint8_t*)0x7fff001fee7e = t525;
    *(uint8_t*)0x7fff001fee7d = t526;
    *(uint8_t*)0x7fff001fee7c = t527;
    *(uint8_t*)0x7fff001fee7b = t528;
    *(uint8_t*)0x7fff001fee7a = t529;
    *(uint8_t*)0x7fff001fee79 = t530;
    *(uint64_t*)0x7fff001fee78 = v6744;

    // 0x1806a70f3: mov qword ptr [r9 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t531;
    *(uint8_t*)0x7fff001feebe = t532;
    *(uint8_t*)0x7fff001feebd = t533;
    *(uint8_t*)0x7fff001feebc = t534;
    *(uint8_t*)0x7fff001feebb = t535;
    *(uint8_t*)0x7fff001feeba = t536;
    *(uint8_t*)0x7fff001feeb9 = t537;
    *(uint64_t*)0x7fff001feeb8 = v6794;

    // 0x1806a7148: mov qword ptr [r9 + 0x80], r13
    *(uint8_t*)0x7fff001feec7 = t538;
    *(uint8_t*)0x7fff001feec6 = t539;
    *(uint8_t*)0x7fff001feec5 = t540;
    *(uint8_t*)0x7fff001feec4 = t541;
    *(uint8_t*)0x7fff001feec3 = t542;
    *(uint8_t*)0x7fff001feec2 = t543;
    *(uint8_t*)0x7fff001feec1 = t544;
    *(uint64_t*)0x7fff001feec0 = v6907;

    // 0x1806a71a5: mov qword ptr [r9 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t545;
    *(uint8_t*)0x7fff001feefe = t546;
    *(uint8_t*)0x7fff001feefd = t547;
    *(uint8_t*)0x7fff001feefc = t548;
    *(uint8_t*)0x7fff001feefb = t549;
    *(uint8_t*)0x7fff001feefa = t550;
    *(uint8_t*)0x7fff001feef9 = t551;
    *(uint64_t*)0x7fff001feef8 = v7031;

    // 0x1806a71e6: mov qword ptr [r9 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = t552;
    *(uint8_t*)0x7fff001fef06 = t553;
    *(uint8_t*)0x7fff001fef05 = t554;
    *(uint8_t*)0x7fff001fef04 = t555;
    *(uint8_t*)0x7fff001fef03 = t556;
    *(uint8_t*)0x7fff001fef02 = t557;
    *(uint8_t*)0x7fff001fef01 = t558;
    *(uint64_t*)0x7fff001fef00 = v7093;

    // 0x1806a71f8: mov qword ptr [r9 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t559;
    *(uint8_t*)0x7fff001fef0e = t560;
    *(uint8_t*)0x7fff001fef0d = t561;
    *(uint8_t*)0x7fff001fef0c = t562;
    *(uint8_t*)0x7fff001fef0b = t563;
    *(uint8_t*)0x7fff001fef0a = t564;
    *(uint8_t*)0x7fff001fef09 = t565;
    *(uint64_t*)0x7fff001fef08 = v7112;

    // 0x1806a7203: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7131;

    // 0x1806a7295: mov eax, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t432;

    // 0x1806a729b: movzx eax, al
    *(bytes<0>*)<sym> = t566;
    *(bytes<0>*)<sym> = t567;

    // 0x1806a72a5: and edi, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1806a72a7: mov ebx, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t470;

    // 0x1806a72c8: movzx edx, bl
    *(bytes<0>*)<sym> = t569;
    *(bytes<0>*)<sym> = t570;

    // 0x1806a72d2: and ebx, edx
    *(bytes<0>*)<sym> = t571;

    // 0x1806a730d: mov qword ptr [r12 + 0x178], rsi
    *(uint8_t*)0x7fff001fefbf = t572;
    *(uint8_t*)0x7fff001fefbe = t573;
    *(uint8_t*)0x7fff001fefbd = t574;
    *(uint8_t*)0x7fff001fefbc = t575;
    *(uint8_t*)0x7fff001fefbb = t576;
    *(uint8_t*)0x7fff001fefba = t577;
    *(uint8_t*)0x7fff001fefb9 = t578;
    *(uint64_t*)0x7fff001fefb8 = v7226;

    // 0x1806a7315: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = t579;
    *(uint8_t*)0x7fff001fefc6 = t580;
    *(uint8_t*)0x7fff001fefc5 = t581;
    *(uint8_t*)0x7fff001fefc4 = t582;
    *(uint8_t*)0x7fff001fefc3 = t583;
    *(uint8_t*)0x7fff001fefc2 = t584;
    *(uint8_t*)0x7fff001fefc1 = t585;
    *(uint64_t*)0x7fff001fefc0 = v7419;

    // 0x1806a731d: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001fefcf = t586;
    *(uint8_t*)0x7fff001fefce = t587;
    *(uint8_t*)0x7fff001fefcd = t588;
    *(uint8_t*)0x7fff001fefcc = t589;
    *(uint8_t*)0x7fff001fefcb = t590;
    *(uint8_t*)0x7fff001fefca = t591;
    *(uint8_t*)0x7fff001fefc9 = t592;
    *(uint64_t*)0x7fff001fefc8 = v7427;

    // 0x1806a739f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t593;
    *(uint8_t*)0x7fff001fefde = t594;
    *(uint8_t*)0x7fff001fefdd = t595;
    *(uint8_t*)0x7fff001fefdc = t596;
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint64_t*)0x7fff001fefd8 = v7595;

    // 0x1806a73bf: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t600;
    *(uint8_t*)0x7fff001fefe6 = t601;
    *(uint8_t*)0x7fff001fefe5 = t602;
    *(uint8_t*)0x7fff001fefe4 = t603;
    *(uint8_t*)0x7fff001fefe3 = t604;
    *(uint8_t*)0x7fff001fefe2 = t605;
    *(uint8_t*)0x7fff001fefe1 = t606;
    *(uint64_t*)0x7fff001fefe0 = v7626;

    // 0x1803bdd59: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x1803bdd5e;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t607;

    // 0x1803bdd66: call qword ptr [rax + 0x10]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x1803bdd69;

    // 0x16ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
