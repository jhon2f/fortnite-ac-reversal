# Devirtualized pseudocode — chain driver_140432326

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140432326` |
| seed | `0x1fd99f49be3ec27a` |
| insns_emulated | `3813` |
| expected_insns | `1193` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6500d427427ceaa6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1133 |
| raw mem_writes | 6539 |
| stmts after lifting | 2702 |
| constant-only writes before fold | 1245 |
| constant-only writes after fold  | 1245 |
| byte-stores coalesced | 151 |
| stmts killed by DCE | 698 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0x6500d427427cd6e8
   rcx = 0xaa2ad70dcd4a9f28
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x6500d427427ceaa8
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2054), 0x1)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v3185 + v3364)
    t4 = zext<?>(v3442)
    t5 = concat(extract<63:8>(v3443), 0x1)
    t6 = (v3474 * v3172)
    t7 = zext<?>(v3922)
    t8 = (v4185 ^ v4181)
    t9 = (v4187 * v4181)
   t10 = (v4198 >> 0x3c)
   t11 = (v4207 >> 0x20)
   t12 = (v4209 >> (zext<64>(extract<7:0>(v4200)) & 0x3f))
   t13 = (v4236 ^ v4234)
   t14 = (v4238 * v4234)
   t15 = (v4249 >> 0x3c)
   t16 = (v4258 >> 0x20)
   t17 = (v4260 >> (zext<64>(extract<7:0>(v4251)) & 0x3f))
   t18 = (v4216 ^ v4194)
   t19 = (v4274 * v4181)
   t20 = (v4267 ^ v4245)
   t21 = (v4285 * v4234)
   t22 = (v4292 ^ v4281)
   t23 = (v4303 ^ v4296)
   t24 = (v4314 ^ v4312)
   t25 = (v4316 * v4312)
   t26 = (v4327 >> 0x3c)
   t27 = (v4336 >> 0x20)
   t28 = (v4338 >> (zext<64>(extract<7:0>(v4329)) & 0x3f))
   t29 = (v4345 ^ v4323)
   t30 = (v4352 * v4312)
   t31 = (v4359 ^ v4281)
   t32 = (v4370 ^ v4363)
   t33 = (v4372 | v4305)
   t34 = concat(0x0, ((v4391 == 1) ? 0x1 : 0x0))
   t35 = (v4183 ^ v4395)
   t36 = (v4397 * v4395)
   t37 = (v4408 >> 0x3c)
   t38 = (v4417 >> 0x20)
   t39 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t40 = (v4426 ^ v4404)
   t41 = (v4433 * v4395)
   t42 = (v4440 ^ v4281)
   t43 = concat(0x0, ((v4466 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4515)
   t45 = (v4740 + v4742)
   t46 = (v4740 ^ v4757)
   t47 = (v4759 * v4757)
   t48 = (v4770 >> 0x3c)
   t49 = (v4779 >> 0x20)
   t50 = (v4781 >> (zext<64>(extract<7:0>(v4772)) & 0x3f))
   t51 = (v4788 ^ v4766)
   t52 = (v4799 * v4757)
   t53 = (v4806 ^ v4281)
   t54 = (v4832 ^ v4830)
   t55 = (v4834 * v4830)
   t56 = (v4845 >> 0x3c)
   t57 = (v4854 >> 0x20)
   t58 = (v4856 >> (zext<64>(extract<7:0>(v4847)) & 0x3f))
   t59 = (v4872 ^ v4870)
   t60 = (v4874 * v4870)
   t61 = (v4885 >> 0x3c)
   t62 = (v4894 >> 0x20)
   t63 = (v4896 >> (zext<64>(extract<7:0>(v4887)) & 0x3f))
   t64 = (v4863 ^ v4841)
   t65 = (v4910 * v4830)
   t66 = (v4903 ^ v4881)
   t67 = (v4921 * v4870)
   t68 = (v4943 * v4744)
   t69 = (v4960 - v4945)
   t70 = (v4525 + v4962)
   t71 = (v5000 + v4817)
   t72 = (v5002 * v4516)
   t73 = (v5036 - v5010)
   t74 = (v4928 ^ v4917)
   t75 = (v5057 ^ v5050)
   t76 = (v5072 ^ v5070)
   t77 = (v5074 * v5070)
   t78 = (v5085 >> 0x3c)
   t79 = (v5094 >> 0x20)
   t80 = (v5096 >> (zext<64>(extract<7:0>(v5087)) & 0x3f))
   t81 = (v5103 ^ v5081)
   t82 = (v5110 * v5070)
   t83 = (v5117 ^ v4917)
   t84 = (v5128 ^ v5121)
   t85 = (v5130 | v5059)
   t86 = concat(extract<63:8>(v5059), ((v5146 == 1) ? 0x1 : 0x0))
   t87 = (v5152 ^ v5150)
   t88 = (v5165 * v5150)
   t89 = (v5176 >> 0x3c)
   t90 = (v5185 >> 0x20)
   t91 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t92 = (v5194 ^ v5172)
   t93 = (v5201 * v5150)
   t94 = (v5208 ^ v4917)
   t95 = concat(0x0, ((v5236 == 1) ? 0x1 : 0x0))
   t96 = (v5270 ^ v5268)
   t97 = (v5272 * v5268)
   t98 = (v5283 >> 0x3c)
   t99 = (v5292 >> 0x20)
  t100 = (v5294 >> (zext<64>(extract<7:0>(v5285)) & 0x3f))
  t101 = (v5301 ^ v5279)
  t102 = (v5308 * v5268)
  t103 = (v5315 ^ v4917)
  t104 = (v5345 - v5337)
  t105 = (v5355 + v5347)
  t106 = (v5369 ^ v5365)
  t107 = (v5371 * v5365)
  t108 = (v5382 >> 0x3c)
  t109 = (v5391 >> 0x20)
  t110 = (v5393 >> (zext<64>(extract<7:0>(v5384)) & 0x3f))
  t111 = (v5400 ^ v5378)
  t112 = (v5419 * v5365)
  t113 = (v5432 ^ v5430)
  t114 = (v5434 * v5430)
  t115 = (v5445 >> 0x3c)
  t116 = (v5454 >> 0x20)
  t117 = (v5456 >> (zext<64>(extract<7:0>(v5447)) & 0x3f))
  t118 = (v5463 ^ v5441)
  t119 = (v5470 * v5430)
  t120 = (v5426 ^ v5477)
  t121 = (v5367 ^ v5488)
  t122 = (v5492 * v5488)
  t123 = (v5503 >> 0x3c)
  t124 = (v5512 >> 0x20)
  t125 = (v5514 >> (zext<64>(extract<7:0>(v5505)) & 0x3f))
  t126 = (v5528 ^ v5481)
  t127 = (v5521 ^ v5499)
  t128 = (v5550 * v5488)
  t129 = (v5557 ^ v5477)
  t130 = (v5570 ^ v5568)
  t131 = (v5574 * v5568)
  t132 = (v5585 >> 0x3c)
  t133 = (v5594 >> 0x20)
  t134 = (v5596 >> (zext<64>(extract<7:0>(v5587)) & 0x3f))
  t135 = (v5610 ^ v5561)
  t136 = (v5603 ^ v5581)
  t137 = (v5632 * v5568)
  t138 = (v5639 ^ v5477)
  t139 = (v5650 ^ v5643)
  t140 = (v5700 - v5411)
  t141 = (v5727 | v5537)
  t142 = (v5729 | v5659)
  t143 = concat(0x0, ((v5748 == 1) ? 0x1 : 0x0))
  t144 = (v5754 ^ v5752)
  t145 = (v5756 * v5752)
  t146 = (v5767 >> 0x3c)
  t147 = (v5776 >> 0x20)
  t148 = (v5778 >> (zext<64>(extract<7:0>(v5769)) & 0x3f))
  t149 = (v5785 ^ v5763)
  t150 = (v5792 * v5752)
  t151 = (v5799 ^ v5477)
  t152 = (v5821 - v5411)
  t153 = (v5881 + v5831)
  t154 = (v5998 - v5990)
  t155 = concat(extract<63:8>(v5572), 0x0)
  t156 = (v6245 - v5411)
  t157 = (v6284 + v6276)
  t158 = (v5990 + v2792)
  t159 = (v6310 + v6302)
  t160 = zext<?>(v6320)
  t161 = concat(extract<63:8>(v6321), 0x0)
  t162 = (v6384 & v6380)
  t163 = (v6382 >> 0x1a)
  t164 = (v6422 & v6380)
  t165 = (v6540 >> 0x34)
  t166 = (v6795 - v6764)
  t167 = (v6862 - v6818)
  t168 = concat(0x0, ((v5236 == 0) ? 0x1 : 0x0))
  t169 = concat(0x0, (((v5236 == 0) ? 0x1 : 0x0) | ((v5135 == 0) ? 0x1 : 0x0)))
  t170 = concat(0x0, ((v5064 == 0) ? 0x1 : 0x0))
  t171 = concat(0x0, (((v5064 == 0) ? 0x1 : 0x0) | 0x1))
  t172 = concat(0x0, ((((v5236 == 0) ? 0x1 : 0x0) | ((v5135 == 0) ? 0x1 : 0x0)) | (((v5064 == 0) ? 0x1 : 0x0) | 0x1)))
  t173 = concat(0x0, (0x79 & ((((v5236 == 0) ? 0x1 : 0x0) | ((v5135 == 0) ? 0x1 : 0x0)) | (((v5064 == 0) ? 0x1 : 0x0) | 0x1))))
  t174 = (v7044 - v7046)
  t175 = zext<?>(v7057)
  t176 = (v7048 * v7071)
  t177 = (v7078 + v7046)
  t178 = (v7101 - v7103)
  t179 = (v7105 * v7071)
  t180 = (v7113 + v7103)
  t181 = (v7144 - v7142)
  t182 = (v6958 + v7142)
  t183 = (v7314 | v5530)
  t184 = (v7316 | v5612)
  t185 = concat(extract<63:8>(v7341), ((v7346 == 0) ? 0x1 : 0x0))
  t186 = concat(extract<63:8>(v7341), (((v7346 == 0) ? 0x1 : 0x0) | 0x1))
  t187 = concat(extract<63:8>(v7341), ((((v7346 == 0) ? 0x1 : 0x0) | 0x1) & 0x79))
  t188 = zext<?>(v7378)
  t189 = (v7359 * v7381)
  t190 = (v7388 + v3406)
  t191 = zext<?>(v7411)
  t192 = extract<63:0>(v3922)
  t193 = -(v7414)
  t194 = extract<63:0>(v7411)
  t195 = -((v7426 + zext<?>(v7420)))
  t196 = concat(extract<63:8>(v7381), 0x0)
  t197 = zext<?>(v7454)
  t198 = (v7430 * v7504)
  t199 = (v7504 * v7418)
  t200 = extract<127:64>((zext<?>(v7504) * zext<?>(v7418)))
  t201 = (v7516 + v7511)
  t202 = (v7515 + v7414)
  t203 = ((v7520 + v7426) + zext<?>(v7530))
  t204 = (v7566 * v7071)
  t205 = (v7572 + v7568)
  t206 = (v7574 * v3081)
  t207 = (v7607 * v7611)
  t208 = (v7605 - v7613)
  t209 = zext<?>(v7625)
  t210 = (v7626 + v7617)
  t211 = (v7617 + v7609)
  t212 = (v7630 - v7588)
  t213 = (v7640 - v7588)
  t214 = (v7613 + v7588)
  t215 = (v7732 + v7724)
  t216 = (v7750 - v7752)
  t217 = (v7754 * v7071)
  t218 = (v7762 + v7752)
  t219 = (v7794 - v6764)
  t220 = (v7796 * v7787)
  t221 = (v7804 + v6764)
  t222 = (v7827 - v7829)
  t223 = (v7831 * v7071)
  t224 = (v7839 + v7829)
  t225 = (v7851 - v7853)
  t226 = (v7855 * v7071)
  t227 = (v7863 + v7853)
  t228 = (v7957 - v7959)
  t229 = (v7886 * v7961)
  t230 = (v8253 - v7959)
  t231 = (v7969 + v7959)
  t232 = (v8255 - v7969)
  t233 = (v7961 - v7969)
  t234 = (v8324 + v4797)
  t235 = (v8343 + v2792)
  t236 = (v8336 - v8345)
  t237 = (v8372 + v8364)
  t238 = (v8382 - v8384)
  t239 = (v8404 * v8406)
  t240 = (v8412 + v8408)
  t241 = (v8438 - v8430)
  t242 = (v8454 - v8430)
  t243 = (v8246 - v8430)
  t244 = (v8597 + v5803)
  t245 = (v8635 + v8627)
  t246 = (v8686 + v8345)
  t247 = (v8715 + v5319)
  t248 = (v8770 * v8406)
  t249 = (v8784 + v8776)
  t250 = (v8806 + v8798)
  t251 = (v8828 + v8820)
  t252 = (v8850 + v8842)
  t253 = (v8772 + v8731)
  t254 = (v8904 + v6361)
  t255 = (v8920 + v8912)
  t256 = zext<?>(v8986)
  t257 = (v9101 * v9099)
  t258 = (v9107 >> 0x20)
  t259 = (v9116 >> 0x3c)
  t260 = (v9109 >> (zext<64>(extract<7:0>(v9118)) & 0x3f))
  t261 = (v9125 ^ v9103)
  t262 = (v9132 * v9099)
  t263 = (v9139 ^ v9015)
  t264 = (v9163 * v9143)
  t265 = (v9169 ^ v9015)
  t266 = (v9171 ^ v9165)
  t267 = (v9143 * v9097)
  t268 = (v9189 - v9185)
  t269 = extract<63:56>(v2048)
  t270 = extract<55:48>(v2048)
  t271 = extract<47:40>(v2048)
  t272 = extract<39:32>(v2048)
  t273 = extract<31:24>(v2048)
  t274 = extract<23:16>(v2048)
  t275 = extract<15:8>(v2048)
  t276 = extract<63:56>(v2050)
  t277 = extract<55:48>(v2050)
  t278 = extract<47:40>(v2050)
  t279 = extract<39:32>(v2050)
  t280 = extract<31:24>(v2050)
  t281 = extract<23:16>(v2050)
  t282 = extract<15:8>(v2050)
  t283 = extract<63:56>(v2054)
  t284 = extract<55:48>(v2054)
  t285 = extract<47:40>(v2054)
  t286 = extract<39:32>(v2054)
  t287 = extract<31:24>(v2054)
  t288 = extract<23:16>(v2054)
  t289 = extract<15:8>(v2054)
  t290 = extract<63:56>(v2058)
  t291 = extract<55:48>(v2058)
  t292 = extract<47:40>(v2058)
  t293 = extract<39:32>(v2058)
  t294 = extract<31:24>(v2058)
  t295 = extract<23:16>(v2058)
  t296 = extract<15:8>(v2058)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2051)
  t305 = extract<55:48>(v2051)
  t306 = extract<47:40>(v2051)
  t307 = extract<39:32>(v2051)
  t308 = extract<31:24>(v2051)
  t309 = extract<23:16>(v2051)
  t310 = extract<15:8>(v2051)
  t311 = extract<63:56>(v2053)
  t312 = extract<55:48>(v2053)
  t313 = extract<47:40>(v2053)
  t314 = extract<39:32>(v2053)
  t315 = extract<31:24>(v2053)
  t316 = extract<23:16>(v2053)
  t317 = extract<15:8>(v2053)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2057)
  t326 = extract<55:48>(v2057)
  t327 = extract<47:40>(v2057)
  t328 = extract<39:32>(v2057)
  t329 = extract<31:24>(v2057)
  t330 = extract<23:16>(v2057)
  t331 = extract<15:8>(v2057)
  t332 = extract<63:56>(v2403)
  t333 = extract<55:48>(v2403)
  t334 = extract<47:40>(v2403)
  t335 = extract<39:32>(v2403)
  t336 = extract<31:24>(v2403)
  t337 = extract<23:16>(v2403)
  t338 = extract<15:8>(v2403)
  t339 = extract<63:56>(v2059)
  t340 = extract<55:48>(v2059)
  t341 = extract<47:40>(v2059)
  t342 = extract<39:32>(v2059)
  t343 = extract<31:24>(v2059)
  t344 = extract<23:16>(v2059)
  t345 = extract<15:8>(v2059)
  t346 = extract<63:56>(v2049)
  t347 = extract<55:48>(v2049)
  t348 = extract<47:40>(v2049)
  t349 = extract<39:32>(v2049)
  t350 = extract<31:24>(v2049)
  t351 = extract<23:16>(v2049)
  t352 = extract<15:8>(v2049)
  t353 = extract<63:56>(v2805)
  t354 = extract<55:48>(v2805)
  t355 = extract<47:40>(v2805)
  t356 = extract<39:32>(v2805)
  t357 = extract<31:24>(v2805)
  t358 = extract<23:16>(v2805)
  t359 = extract<15:8>(v2805)
  t360 = extract<63:56>(v3014)
  t361 = extract<55:48>(v3014)
  t362 = extract<47:40>(v3014)
  t363 = extract<39:32>(v3014)
  t364 = extract<31:24>(v3014)
  t365 = extract<23:16>(v3014)
  t366 = extract<15:8>(v3014)
  t367 = extract<63:56>(v3029)
  t368 = extract<55:48>(v3029)
  t369 = extract<47:40>(v3029)
  t370 = extract<39:32>(v3029)
  t371 = extract<31:24>(v3029)
  t372 = extract<23:16>(v3029)
  t373 = extract<15:8>(v3029)
  t374 = extract<63:56>(v3081)
  t375 = extract<55:48>(v3081)
  t376 = extract<47:40>(v3081)
  t377 = extract<39:32>(v3081)
  t378 = extract<31:24>(v3081)
  t379 = extract<23:16>(v3081)
  t380 = extract<15:8>(v3081)
  t381 = extract<63:56>(v3107)
  t382 = extract<55:48>(v3107)
  t383 = extract<47:40>(v3107)
  t384 = extract<39:32>(v3107)
  t385 = extract<31:24>(v3107)
  t386 = extract<23:16>(v3107)
  t387 = extract<15:8>(v3107)
  t388 = extract<63:56>(v3120)
  t389 = extract<55:48>(v3120)
  t390 = extract<47:40>(v3120)
  t391 = extract<39:32>(v3120)
  t392 = extract<31:24>(v3120)
  t393 = extract<23:16>(v3120)
  t394 = extract<15:8>(v3120)
  t395 = extract<63:56>(v3133)
  t396 = extract<55:48>(v3133)
  t397 = extract<47:40>(v3133)
  t398 = extract<39:32>(v3133)
  t399 = extract<31:24>(v3133)
  t400 = extract<23:16>(v3133)
  t401 = extract<15:8>(v3133)
  t402 = extract<63:56>(v3146)
  t403 = extract<55:48>(v3146)
  t404 = extract<47:40>(v3146)
  t405 = extract<39:32>(v3146)
  t406 = extract<31:24>(v3146)
  t407 = extract<23:16>(v3146)
  t408 = extract<15:8>(v3146)
  t409 = extract<63:56>(v3159)
  t410 = extract<55:48>(v3159)
  t411 = extract<47:40>(v3159)
  t412 = extract<39:32>(v3159)
  t413 = extract<31:24>(v3159)
  t414 = extract<23:16>(v3159)
  t415 = extract<15:8>(v3159)
  t416 = extract<63:56>(v3172)
  t417 = extract<55:48>(v3172)
  t418 = extract<47:40>(v3172)
  t419 = extract<39:32>(v3172)
  t420 = extract<31:24>(v3172)
  t421 = extract<23:16>(v3172)
  t422 = extract<15:8>(v3172)
  t423 = extract<63:56>(v3383)
  t424 = extract<55:48>(v3383)
  t425 = extract<47:40>(v3383)
  t426 = extract<39:32>(v3383)
  t427 = extract<31:24>(v3383)
  t428 = extract<23:16>(v3383)
  t429 = extract<15:8>(v3383)
  t430 = extract<31:0>(v2897)
  t431 = extract<63:56>(v3476)
  t432 = extract<55:48>(v3476)
  t433 = extract<47:40>(v3476)
  t434 = extract<39:32>(v3476)
  t435 = extract<31:24>(v3476)
  t436 = extract<23:16>(v3476)
  t437 = extract<15:8>(v3476)
  t438 = concat(v3190, v3191, v3192, v3193, v3194, v3195, v3196, v3197, v3494, v3495, v3496, v3497, v3498, v3499, v3500, v3501)
  t439 = (v4444 - v4451)
  t440 = extract<63:56>(v4470)
  t441 = extract<55:48>(v4470)
  t442 = extract<47:40>(v4470)
  t443 = extract<39:32>(v4470)
  t444 = extract<31:24>(v4470)
  t445 = extract<23:16>(v4470)
  t446 = extract<15:8>(v4470)
  t447 = extract<63:56>(v4485)
  t448 = extract<55:48>(v4485)
  t449 = extract<47:40>(v4485)
  t450 = extract<39:32>(v4485)
  t451 = extract<31:24>(v4485)
  t452 = extract<23:16>(v4485)
  t453 = extract<15:8>(v4485)
  t454 = extract<63:56>(v4500)
  t455 = extract<55:48>(v4500)
  t456 = extract<47:40>(v4500)
  t457 = extract<39:32>(v4500)
  t458 = extract<31:24>(v4500)
  t459 = extract<23:16>(v4500)
  t460 = extract<15:8>(v4500)
  t461 = (extract<31:0>(v4513) & extract<31:0>(v4393))
  t462 = extract<63:56>(v4529)
  t463 = extract<55:48>(v4529)
  t464 = extract<47:40>(v4529)
  t465 = extract<39:32>(v4529)
  t466 = extract<31:24>(v4529)
  t467 = extract<23:16>(v4529)
  t468 = extract<15:8>(v4529)
  t469 = extract<63:56>(v4601)
  t470 = extract<55:48>(v4601)
  t471 = extract<47:40>(v4601)
  t472 = extract<39:32>(v4601)
  t473 = extract<31:24>(v4601)
  t474 = extract<23:16>(v4601)
  t475 = extract<15:8>(v4601)
  t476 = extract<63:56>(v4678)
  t477 = extract<55:48>(v4678)
  t478 = extract<47:40>(v4678)
  t479 = extract<39:32>(v4678)
  t480 = extract<31:24>(v4678)
  t481 = extract<23:16>(v4678)
  t482 = extract<15:8>(v4678)
  t483 = extract<63:56>(v4744)
  t484 = extract<55:48>(v4744)
  t485 = extract<47:40>(v4744)
  t486 = extract<39:32>(v4744)
  t487 = extract<31:24>(v4744)
  t488 = extract<23:16>(v4744)
  t489 = extract<15:8>(v4744)
  t490 = extract<63:56>(v4810)
  t491 = extract<55:48>(v4810)
  t492 = extract<47:40>(v4810)
  t493 = extract<39:32>(v4810)
  t494 = extract<31:24>(v4810)
  t495 = extract<23:16>(v4810)
  t496 = extract<15:8>(v4810)
  t497 = extract<63:56>(v4516)
  t498 = extract<55:48>(v4516)
  t499 = extract<47:40>(v4516)
  t500 = extract<39:32>(v4516)
  t501 = extract<31:24>(v4515)
  t502 = extract<23:16>(v4515)
  t503 = extract<15:8>(v4515)
  t504 = extract<63:56>(v4945)
  t505 = extract<55:48>(v4945)
  t506 = extract<47:40>(v4945)
  t507 = extract<39:32>(v4945)
  t508 = extract<31:24>(v4945)
  t509 = extract<23:16>(v4945)
  t510 = extract<15:8>(v4945)
  t511 = extract<63:56>(v4962)
  t512 = extract<55:48>(v4962)
  t513 = extract<47:40>(v4962)
  t514 = extract<39:32>(v4962)
  t515 = extract<31:24>(v4962)
  t516 = extract<23:16>(v4962)
  t517 = extract<15:8>(v4962)
  t518 = extract<63:56>(v4981)
  t519 = extract<55:48>(v4981)
  t520 = extract<47:40>(v4981)
  t521 = extract<39:32>(v4981)
  t522 = extract<31:24>(v4981)
  t523 = extract<23:16>(v4981)
  t524 = extract<15:8>(v4981)
  t525 = ((v5064 == 0) ? 0x1 : 0x0)
  t526 = ((v5135 == 0) ? 0x1 : 0x0)
  t527 = extract<63:56>(v4797)
  t528 = extract<55:48>(v4797)
  t529 = extract<47:40>(v4797)
  t530 = extract<39:32>(v4797)
  t531 = extract<31:24>(v4797)
  t532 = extract<23:16>(v4797)
  t533 = extract<15:8>(v4797)
  t534 = (v5221 - v5228)
  t535 = ((v5236 == 0) ? 0x1 : 0x0)
  t536 = extract<63:56>(v5319)
  t537 = extract<55:48>(v5319)
  t538 = extract<47:40>(v5319)
  t539 = extract<39:32>(v5319)
  t540 = extract<31:24>(v5319)
  t541 = extract<23:16>(v5319)
  t542 = extract<15:8>(v5319)
  t543 = extract<63:56>(v5530)
  t544 = extract<55:48>(v5530)
  t545 = extract<47:40>(v5530)
  t546 = extract<39:32>(v5530)
  t547 = extract<31:24>(v5530)
  t548 = extract<23:16>(v5530)
  t549 = extract<15:8>(v5530)
  t550 = extract<63:56>(v5612)
  t551 = extract<55:48>(v5612)
  t552 = extract<47:40>(v5612)
  t553 = extract<39:32>(v5612)
  t554 = extract<31:24>(v5612)
  t555 = extract<23:16>(v5612)
  t556 = extract<15:8>(v5612)
  t557 = extract<63:56>(v5652)
  t558 = extract<55:48>(v5652)
  t559 = extract<47:40>(v5652)
  t560 = extract<39:32>(v5652)
  t561 = extract<31:24>(v5652)
  t562 = extract<23:16>(v5652)
  t563 = extract<15:8>(v5652)
  t564 = extract<63:56>(v5803)
  t565 = extract<55:48>(v5803)
  t566 = extract<47:40>(v5803)
  t567 = extract<39:32>(v5803)
  t568 = extract<31:24>(v5803)
  t569 = extract<23:16>(v5803)
  t570 = extract<15:8>(v5803)
  t571 = extract<31:0>(v6114)
  t572 = extract<63:56>(v6361)
  t573 = extract<55:48>(v6361)
  t574 = extract<47:40>(v6361)
  t575 = extract<39:32>(v6361)
  t576 = extract<31:24>(v6361)
  t577 = extract<23:16>(v6361)
  t578 = extract<15:8>(v6361)
  t579 = (0x79 & ((((v5236 == 0) ? 0x1 : 0x0) | ((v5135 == 0) ? 0x1 : 0x0)) | (((v5064 == 0) ? 0x1 : 0x0) | 0x1)))
  t580 = zext<?>(v7056)
  t581 = extract<63:56>(v7058)
  t582 = extract<55:48>(v7058)
  t583 = extract<47:40>(v7058)
  t584 = extract<39:32>(v7058)
  t585 = extract<31:24>(v7057)
  t586 = extract<23:16>(v7057)
  t587 = extract<15:8>(v7057)
  t588 = extract<63:56>(v7082)
  t589 = extract<55:48>(v7082)
  t590 = extract<47:40>(v7082)
  t591 = extract<39:32>(v7082)
  t592 = extract<31:24>(v7082)
  t593 = extract<23:16>(v7082)
  t594 = extract<15:8>(v7082)
  t595 = extract<63:56>(v7117)
  t596 = extract<55:48>(v7117)
  t597 = extract<47:40>(v7117)
  t598 = extract<39:32>(v7117)
  t599 = extract<31:24>(v7117)
  t600 = extract<23:16>(v7117)
  t601 = extract<15:8>(v7117)
  t602 = ((((v7346 == 0) ? 0x1 : 0x0) | 0x1) & 0x79)
  t603 = zext<?>(v7377)
  t604 = extract<63:56>(v7392)
  t605 = extract<55:48>(v7392)
  t606 = extract<47:40>(v7392)
  t607 = extract<39:32>(v7392)
  t608 = extract<31:24>(v7392)
  t609 = extract<23:16>(v7392)
  t610 = extract<15:8>(v7392)
  t611 = concat(extract<31:0>((v3922 >> 0x60)), extract<31:0>((v3922 >> 0x40)), extract<31:0>((v3922 >> 0x60)), extract<31:0>((v3922 >> 0x40)))
  t612 = extract<31:0>(v7447)
  t613 = extract<63:56>(v7528)
  t614 = extract<55:48>(v7528)
  t615 = extract<47:40>(v7528)
  t616 = extract<39:32>(v7528)
  t617 = extract<31:24>(v7528)
  t618 = extract<23:16>(v7528)
  t619 = extract<15:8>(v7528)
  t620 = extract<63:56>(v7547)
  t621 = extract<55:48>(v7547)
  t622 = extract<47:40>(v7547)
  t623 = extract<39:32>(v7547)
  t624 = extract<31:24>(v7547)
  t625 = extract<23:16>(v7547)
  t626 = extract<15:8>(v7547)
  t627 = (extract<31:0>(v3146) * 0xe16e0673)
  t628 = extract<63:56>(v7766)
  t629 = extract<55:48>(v7766)
  t630 = extract<47:40>(v7766)
  t631 = extract<39:32>(v7766)
  t632 = extract<31:24>(v7766)
  t633 = extract<23:16>(v7766)
  t634 = extract<15:8>(v7766)
  t635 = extract<63:56>(v7808)
  t636 = extract<55:48>(v7808)
  t637 = extract<47:40>(v7808)
  t638 = extract<39:32>(v7808)
  t639 = extract<31:24>(v7808)
  t640 = extract<23:16>(v7808)
  t641 = extract<15:8>(v7808)
  t642 = extract<63:56>(v7867)
  t643 = extract<55:48>(v7867)
  t644 = extract<47:40>(v7867)
  t645 = extract<39:32>(v7867)
  t646 = extract<31:24>(v7867)
  t647 = extract<23:16>(v7867)
  t648 = extract<15:8>(v7867)
  t649 = extract<63:56>(v8030)
  t650 = extract<55:48>(v8030)
  t651 = extract<47:40>(v8030)
  t652 = extract<39:32>(v8030)
  t653 = extract<31:24>(v8030)
  t654 = extract<23:16>(v8030)
  t655 = extract<15:8>(v8030)
  t656 = extract<63:56>(v8067)
  t657 = extract<55:48>(v8067)
  t658 = extract<47:40>(v8067)
  t659 = extract<39:32>(v8067)
  t660 = extract<31:24>(v8067)
  t661 = extract<23:16>(v8067)
  t662 = extract<15:8>(v8067)
  t663 = extract<63:56>(v8080)
  t664 = extract<55:48>(v8080)
  t665 = extract<47:40>(v8080)
  t666 = extract<39:32>(v8080)
  t667 = extract<31:24>(v8080)
  t668 = extract<23:16>(v8080)
  t669 = extract<15:8>(v8080)
  t670 = extract<63:56>(v7306)
  t671 = extract<55:48>(v7306)
  t672 = extract<47:40>(v7306)
  t673 = extract<39:32>(v7306)
  t674 = extract<31:24>(v7306)
  t675 = extract<23:16>(v7306)
  t676 = extract<15:8>(v7306)
  t677 = extract<63:56>(v8104)
  t678 = extract<55:48>(v8104)
  t679 = extract<47:40>(v8104)
  t680 = extract<39:32>(v8104)
  t681 = extract<31:24>(v8104)
  t682 = extract<23:16>(v8104)
  t683 = extract<15:8>(v8104)
  t684 = extract<63:56>(v8117)
  t685 = extract<55:48>(v8117)
  t686 = extract<47:40>(v8117)
  t687 = extract<39:32>(v8117)
  t688 = extract<31:24>(v8117)
  t689 = extract<23:16>(v8117)
  t690 = extract<15:8>(v8117)
  t691 = extract<63:56>(v8130)
  t692 = extract<55:48>(v8130)
  t693 = extract<47:40>(v8130)
  t694 = extract<39:32>(v8130)
  t695 = extract<31:24>(v8130)
  t696 = extract<23:16>(v8130)
  t697 = extract<15:8>(v8130)
  t698 = extract<63:56>(v7582)
  t699 = extract<55:48>(v7582)
  t700 = extract<47:40>(v7582)
  t701 = extract<39:32>(v7582)
  t702 = extract<31:24>(v7582)
  t703 = extract<23:16>(v7582)
  t704 = extract<15:8>(v7582)
  t705 = extract<63:56>(v7742)
  t706 = extract<55:48>(v7742)
  t707 = extract<47:40>(v7742)
  t708 = extract<39:32>(v7742)
  t709 = extract<31:24>(v7742)
  t710 = extract<23:16>(v7742)
  t711 = extract<15:8>(v7742)
  t712 = extract<63:56>(v8165)
  t713 = extract<55:48>(v8165)
  t714 = extract<47:40>(v8165)
  t715 = extract<39:32>(v8165)
  t716 = extract<31:24>(v8165)
  t717 = extract<23:16>(v8165)
  t718 = extract<15:8>(v8165)
  t719 = extract<63:56>(v8178)
  t720 = extract<55:48>(v8178)
  t721 = extract<47:40>(v8178)
  t722 = extract<39:32>(v8178)
  t723 = extract<31:24>(v8178)
  t724 = extract<23:16>(v8178)
  t725 = extract<15:8>(v8178)
  t726 = extract<63:56>(v7843)
  t727 = extract<55:48>(v7843)
  t728 = extract<47:40>(v7843)
  t729 = extract<39:32>(v7843)
  t730 = extract<31:24>(v7843)
  t731 = extract<23:16>(v7843)
  t732 = extract<15:8>(v7843)
  t733 = extract<63:56>(v8202)
  t734 = extract<55:48>(v8202)
  t735 = extract<47:40>(v8202)
  t736 = extract<39:32>(v8202)
  t737 = extract<31:24>(v8202)
  t738 = extract<23:16>(v8202)
  t739 = extract<15:8>(v8202)
  t740 = extract<63:56>(v8305)
  t741 = extract<55:48>(v8305)
  t742 = extract<47:40>(v8305)
  t743 = extract<39:32>(v8305)
  t744 = extract<31:24>(v8305)
  t745 = extract<23:16>(v8305)
  t746 = extract<15:8>(v8305)
  t747 = extract<63:56>(v8345)
  t748 = extract<55:48>(v8345)
  t749 = extract<47:40>(v8345)
  t750 = extract<39:32>(v8345)
  t751 = extract<31:24>(v8345)
  t752 = extract<23:16>(v8345)
  t753 = extract<15:8>(v8345)
  t754 = extract<63:56>(v8572)
  t755 = extract<55:48>(v8572)
  t756 = extract<47:40>(v8572)
  t757 = extract<39:32>(v8572)
  t758 = extract<31:24>(v8572)
  t759 = extract<23:16>(v8572)
  t760 = extract<15:8>(v8572)
  t761 = extract<63:56>(v8696)
  t762 = extract<55:48>(v8696)
  t763 = extract<47:40>(v8696)
  t764 = extract<39:32>(v8696)
  t765 = extract<31:24>(v8696)
  t766 = extract<23:16>(v8696)
  t767 = extract<15:8>(v8696)
  t768 = concat(v8133, v8134, v8135, v8136, v8137, v8138, v8139, v8140, v8120, v8121, v8122, v8123, v8124, v8125, v8126, v8127)
  t769 = extract<63:56>(v8970)
  t770 = extract<55:48>(v8970)
  t771 = extract<47:40>(v8970)
  t772 = extract<39:32>(v8970)
  t773 = extract<31:24>(v8970)
  t774 = extract<23:16>(v8970)
  t775 = extract<15:8>(v8970)
  t776 = extract<63:56>(v8978)
  t777 = extract<55:48>(v8978)
  t778 = extract<47:40>(v8978)
  t779 = extract<39:32>(v8978)
  t780 = extract<31:24>(v8978)
  t781 = extract<23:16>(v8978)
  t782 = extract<15:8>(v8978)
  t783 = extract<63:56>(v9011)
  t784 = extract<55:48>(v9011)
  t785 = extract<47:40>(v9011)
  t786 = extract<39:32>(v9011)
  t787 = extract<31:24>(v9011)
  t788 = extract<23:16>(v9011)
  t789 = extract<15:8>(v9011)
  t790 = extract<63:56>(v9009)
  t791 = extract<55:48>(v9009)
  t792 = extract<47:40>(v9009)
  t793 = extract<39:32>(v9009)
  t794 = extract<31:24>(v9009)
  t795 = extract<23:16>(v9009)
  t796 = extract<15:8>(v9009)
  t797 = extract<7:0>(v9191)
  t798 = (0x2 * extract<7:0>(v9191))
  t799 = (0x3 * extract<7:0>(v9191))
  t800 = (0x4 * extract<7:0>(v9191))
  t801 = (0x5 * extract<7:0>(v9191))
  t802 = (0x6 * extract<7:0>(v9191))
  t803 = (0x7 * extract<7:0>(v9191))
  t804 = (0x8 * extract<7:0>(v9191))
  t805 = (0x9 * extract<7:0>(v9191))
  t806 = (0xa * extract<7:0>(v9191))
  t807 = (0xb * extract<7:0>(v9191))
  t808 = (0xc * extract<7:0>(v9191))
  t809 = (0xd * extract<7:0>(v9191))
  t810 = (0xe * extract<7:0>(v9191))
  t811 = (0xf * extract<7:0>(v9191))
  t812 = (0x10 * extract<7:0>(v9191))
  t813 = (0x11 * extract<7:0>(v9191))
  t814 = (0x12 * extract<7:0>(v9191))
  t815 = (0x13 * extract<7:0>(v9191))
  t816 = (0x14 * extract<7:0>(v9191))
  t817 = (0x15 * extract<7:0>(v9191))
  t818 = (0x16 * extract<7:0>(v9191))
  t819 = (0x17 * extract<7:0>(v9191))
  t820 = (0x18 * extract<7:0>(v9191))
  t821 = (0x19 * extract<7:0>(v9191))
  t822 = (0x1a * extract<7:0>(v9191))
  t823 = (0x1b * extract<7:0>(v9191))
  t824 = (0x1c * extract<7:0>(v9191))
  t825 = (0x1d * extract<7:0>(v9191))
  t826 = (0x1e * extract<7:0>(v9191))
  t827 = (0x1f * extract<7:0>(v9191))
  t828 = (0x20 * extract<7:0>(v9191))
  t829 = (0x21 * extract<7:0>(v9191))
  t830 = (0x22 * extract<7:0>(v9191))
  t831 = (0x23 * extract<7:0>(v9191))
  t832 = (0x24 * extract<7:0>(v9191))
  t833 = (0x25 * extract<7:0>(v9191))
  t834 = (0x26 * extract<7:0>(v9191))
  t835 = (0x27 * extract<7:0>(v9191))
  t836 = (0x28 * extract<7:0>(v9191))
  t837 = (0x29 * extract<7:0>(v9191))
  t838 = (0x2a * extract<7:0>(v9191))
  t839 = (0x2b * extract<7:0>(v9191))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401dee4c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141319800: mov rbp, rsp
    rbp = v2770;

    // 0x14131980a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141319815: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14131982a: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x141319832: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141319851: mov rax, rdx
    rax = v2846;

    // 0x141319854: mov r15, rdx
    r15 = v2846;

    // 0x141319878: setb r14b
    r14 = t1;

    // 0x141319893: mov rax, rdi
    rax = v2920;

    // 0x1413198bb: mov rdx, r9
    rdx = v2833;

    // 0x1413198be: setb bl
    rbx = t2;

    // 0x1413198c4: or bl, al
    rbx = t2;

    // 0x1413198c9: imul rsi, rax
    rsi = v2879;

    // 0x1413198cd: mov rbx, rax
    rbx = v2979;

    // 0x1413198da: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1413198ef: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1413198fb: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141319928: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141319937: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141319943: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x141319952: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x14131995e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x14131996d: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x141319979: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x141319988: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141319997: mov r10, qword ptr [r12 + 0x30]
    r10 = v2050;

    // 0x1413199b7: mov rdi, r15
    rdi = v2856;

    // 0x1413199ca: imul r9, rbx
    r9 = v3229;

    // 0x141319a07: mov rdi, r8
    rdi = v2831;

    // 0x141319a50: add r10, rdi
    r10 = t3;

    // 0x141319a6c: mov r13, r10
    r13 = v3406;

    // 0x141319a8a: mov ebx, r14d
    rbx = t4;

    // 0x141319a8d: or bl, r15b
    rbx = t5;

    // 0x141319a94: imul r10, r9
    r10 = v3326;

    // 0x141319aa8: imul r10, rsi
    r10 = t6;

    // 0x141319aeb: mov rbx, r11
    rbx = v2952;

    // 0x141319af6: add rcx, r9
    rcx = v3506;

    // 0x141319b1d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2920;

    // 0x141319b35: sub rdi, r10
    rdi = v3619;

    // 0x141319b48: add rcx, r10
    rcx = v3645;

    // 0x141319b53: add rcx, r9
    rcx = v3653;

    // 0x141319ba1: sub r11, rdi
    r11 = v3743;

    // 0x141319bbe: add r10, rdi
    r10 = v3686;

    // 0x141319bc8: sub r11, rbx
    r11 = v3786;

    // 0x141319bd8: add rdi, r9
    rdi = v3702;

    // 0x141319bdb: add rdi, rbx
    rdi = v3816;

    // 0x141319bef: add r9, r10
    r9 = v3834;

    // 0x141319c0d: mov rax, qword ptr [rbp - 0x10]
    rax = v2846;

    // 0x141319c11: mov rdi, rax
    rdi = v3876;

    // 0x141319c24: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2979;

    // 0x141319c28: imul r9, rsi
    r9 = v3890;

    // 0x141319c3c: movdqu xmm0, xmmword ptr [rdi + rcx]
    zmm0 = t7;

    // 0x141319c4e: mov rcx, rax
    rcx = v3876;

    // 0x141319c61: imul rdi, rsi
    rdi = v3946;

    // 0x141319c78: mov rcx, rax
    rcx = v3876;

    // 0x141319c8b: imul rdi, rsi
    rdi = v3995;

    // 0x141319ca2: mov rcx, rax
    rcx = v3876;

    // 0x141319cb5: imul rdi, rsi
    rdi = v4044;

    // 0x141319cd0: mov rcx, rax
    rcx = v3876;

    // 0x141319ce3: imul rdi, rsi
    rdi = v4104;

    // 0x141319cfa: mov rcx, rax
    rcx = v3876;

    // 0x141319d0d: imul rdi, rsi
    rdi = v4153;

    // 0x141319d21: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3029;

    // 0x141319d25: mov rbx, rdx
    rbx = v4183;

    // 0x141319d28: xor rbx, r10
    rbx = t8;

    // 0x141319d2b: imul rbx, r10
    rbx = t9;

    // 0x141319d2f: mov rcx, rbx
    rcx = v4194;

    // 0x141319d32: shr rcx, 0x3c
    rcx = t10;

    // 0x141319d36: mov rdi, rbx
    rdi = v4194;

    // 0x141319d39: shr rdi, 0x20
    rdi = t11;

    // 0x141319d3d: shr rdi, cl
    rdi = t12;

    // 0x141319d51: mov rax, rdx
    rax = v4183;

    // 0x141319d54: xor rax, r12
    rax = t13;

    // 0x141319d57: imul rax, r12
    rax = t14;

    // 0x141319d5b: mov rcx, rax
    rcx = v4245;

    // 0x141319d5e: shr rcx, 0x3c
    rcx = t15;

    // 0x141319d62: mov rsi, rax
    rsi = v4245;

    // 0x141319d65: shr rsi, 0x20
    rsi = t16;

    // 0x141319d69: shr rsi, cl
    rsi = t17;

    // 0x141319d6c: xor rdi, rbx
    rdi = t18;

    // 0x141319d6f: imul rdi, r10
    rdi = t19;

    // 0x141319d73: xor rsi, rax
    rsi = t20;

    // 0x141319d76: imul rsi, r12
    rsi = t21;

    // 0x141319d7a: xor rsi, rdi
    rsi = t22;

    // 0x141319d87: xor rax, rsi
    rax = t23;

    // 0x141319d94: mov r10, rdx
    r10 = v4183;

    // 0x141319d97: xor r10, rsi
    r10 = t24;

    // 0x141319d9a: imul r10, rsi
    r10 = t25;

    // 0x141319d9e: mov rcx, r10
    rcx = v4323;

    // 0x141319da1: shr rcx, 0x3c
    rcx = t26;

    // 0x141319da5: mov rbx, r10
    rbx = v4323;

    // 0x141319da8: shr rbx, 0x20
    rbx = t27;

    // 0x141319dac: shr rbx, cl
    rbx = t28;

    // 0x141319daf: xor rbx, r10
    rbx = t29;

    // 0x141319db2: imul rbx, rsi
    rbx = t30;

    // 0x141319db6: xor rbx, rdi
    rbx = t31;

    // 0x141319dc3: xor rcx, rbx
    rcx = t32;

    // 0x141319dc8: or rcx, rax
    rcx = t33;

    // 0x141319dcb: sete bl
    rbx = t34;

    // 0x141319dd8: xor rdx, rax
    rdx = t35;

    // 0x141319ddb: imul rdx, rax
    rdx = t36;

    // 0x141319ddf: mov rcx, rdx
    rcx = v4404;

    // 0x141319de2: shr rcx, 0x3c
    rcx = t37;

    // 0x141319de6: mov r10, rdx
    r10 = v4404;

    // 0x141319de9: shr r10, 0x20
    r10 = t38;

    // 0x141319ded: shr r10, cl
    r10 = t39;

    // 0x141319df0: xor r10, rdx
    r10 = t40;

    // 0x141319df3: imul r10, rax
    r10 = t41;

    // 0x141319df7: xor r10, rdi
    r10 = t42;

    // 0x141319e14: mov rax, qword ptr [rax + r9]
    rax = v3476;

    // 0x141319e29: mov rax, qword ptr [rax + r11]
    rax = v3476;

    // 0x141319e3e: mov rax, qword ptr [rax + r14]
    rax = v3476;

    // 0x141319e49: sete r12b
    r12 = t43;

    // 0x141319e4d: and r12d, ebx
    r12 = t44;

    // 0x141319e5a: mov rbx, qword ptr [rax + r15]
    rbx = v3476;

    // 0x141319e68: mov rax, qword ptr [rax + r13]
    rax = v3476;

    // 0x141319e7d: mov r15, qword ptr [rbp - 0x58]
    r15 = v2964;

    // 0x141319e84: mov r9, qword ptr [rbp - 0x10]
    r9 = v2846;

    // 0x141319e88: mov rcx, r9
    rcx = v4553;

    // 0x141319e9b: mov r10, qword ptr [rbp - 0x20]
    r10 = v2979;

    // 0x141319e9f: imul rsi, r10
    rsi = v4567;

    // 0x141319ea3: mov rdx, r8
    rdx = v2831;

    // 0x141319eb6: mov rax, qword ptr [rcx + rax]
    rax = v3476;

    // 0x141319ece: mov rcx, r9
    rcx = v4553;

    // 0x141319ed1: mov r8, r9
    r8 = v4553;

    // 0x141319ee4: imul rsi, r10
    rsi = v4637;

    // 0x141319eff: mov rax, qword ptr [rcx + rax]
    rax = v3476;

    // 0x141319f17: mov rcx, r8
    rcx = v4625;

    // 0x141319f2a: imul rax, r10
    rax = v4712;

    // 0x141319f34: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3029;

    // 0x141319f38: mov r13, qword ptr [rbp - 0x40]
    r13 = v3364;

    // 0x141319f3c: lea r14, [rsi + r13]
    r14 = t45;

    // 0x141319f51: xor rsi, rax
    rsi = t46;

    // 0x141319f54: imul rsi, rax
    rsi = t47;

    // 0x141319f58: mov rcx, rsi
    rcx = v4766;

    // 0x141319f5b: shr rcx, 0x3c
    rcx = t48;

    // 0x141319f5f: mov rdx, rsi
    rdx = v4766;

    // 0x141319f62: shr rdx, 0x20
    rdx = t49;

    // 0x141319f66: shr rdx, cl
    rdx = t50;

    // 0x141319f73: mov r11, qword ptr [rcx + r9]
    r11 = v3476;

    // 0x141319f77: xor rdx, rsi
    rdx = t51;

    // 0x141319f7a: imul rdx, rax
    rdx = t52;

    // 0x141319f7e: xor rdx, rdi
    rdx = t53;

    // 0x141319f81: mov r10, rdx
    r10 = v4810;

    // 0x141319f92: mov rdi, r11
    rdi = v4797;

    // 0x141319f95: xor rdi, rdx
    rdi = t54;

    // 0x141319f98: imul rdi, rdx
    rdi = t55;

    // 0x141319f9c: mov rcx, rdi
    rcx = v4841;

    // 0x141319f9f: shr rcx, 0x3c
    rcx = t56;

    // 0x141319fa3: mov rsi, rdi
    rsi = v4841;

    // 0x141319fa6: shr rsi, 0x20
    rsi = t57;

    // 0x141319faa: shr rsi, cl
    rsi = t58;

    // 0x141319fb7: mov r8, r11
    r8 = v4797;

    // 0x141319fba: xor r8, rax
    r8 = t59;

    // 0x141319fbd: imul r8, rax
    r8 = t60;

    // 0x141319fc1: mov rcx, r8
    rcx = v4881;

    // 0x141319fc4: shr rcx, 0x3c
    rcx = t61;

    // 0x141319fc8: mov r9, r8
    r9 = v4881;

    // 0x141319fcb: shr r9, 0x20
    r9 = t62;

    // 0x141319fcf: shr r9, cl
    r9 = t63;

    // 0x141319fd2: xor rsi, rdi
    rsi = t64;

    // 0x141319fd5: imul rsi, rdx
    rsi = t65;

    // 0x141319fd9: xor r9, r8
    r9 = t66;

    // 0x141319fdc: imul r9, rax
    r9 = t67;

    // 0x141319fe7: mov rcx, r12
    rcx = v4516;

    // 0x141319fea: imul rcx, r14
    rcx = t68;

    // 0x141319ff5: mov rax, r13
    rax = v4742;

    // 0x141319ff8: sub rax, rcx
    rax = t69;

    // 0x141319fff: add rbx, rax
    rbx = t70;

    // 0x14131a013: add r8, r10
    r8 = t71;

    // 0x14131a016: imul r8, r12
    r8 = t72;

    // 0x14131a01d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2952;

    // 0x14131a031: sub rdi, r8
    rdi = t73;

    // 0x14131a038: xor r9, rsi
    r9 = t74;

    // 0x14131a045: xor rax, r9
    rax = t75;

    // 0x14131a056: mov r9, r11
    r9 = v4797;

    // 0x14131a059: xor r9, rdx
    r9 = t76;

    // 0x14131a05c: imul r9, rdx
    r9 = t77;

    // 0x14131a060: mov rcx, r9
    rcx = v5081;

    // 0x14131a063: shr rcx, 0x3c
    rcx = t78;

    // 0x14131a067: mov r10, r9
    r10 = v5081;

    // 0x14131a06a: shr r10, 0x20
    r10 = t79;

    // 0x14131a06e: shr r10, cl
    r10 = t80;

    // 0x14131a071: xor r10, r9
    r10 = t81;

    // 0x14131a074: imul r10, rdx
    r10 = t82;

    // 0x14131a078: xor r10, rsi
    r10 = t83;

    // 0x14131a085: xor rcx, r10
    rcx = t84;

    // 0x14131a08c: or rcx, rax
    rcx = t85;

    // 0x14131a08f: sete al
    rax = t86;

    // 0x14131a09c: mov r9, r11
    r9 = v4797;

    // 0x14131a0a6: xor r9, rdx
    r9 = t87;

    // 0x14131a0a9: imul r9, rdx
    r9 = t88;

    // 0x14131a0ad: mov rcx, r9
    rcx = v5172;

    // 0x14131a0b0: shr rcx, 0x3c
    rcx = t89;

    // 0x14131a0b4: mov r10, r9
    r10 = v5172;

    // 0x14131a0b7: shr r10, 0x20
    r10 = t90;

    // 0x14131a0bb: shr r10, cl
    r10 = t91;

    // 0x14131a0be: xor r10, r9
    r10 = t92;

    // 0x14131a0c1: imul r10, rdx
    r10 = t93;

    // 0x14131a0c5: mov rdx, rbx
    rdx = v5016;

    // 0x14131a0ca: xor r10, rsi
    r10 = t94;

    // 0x14131a0df: sete cl
    rcx = t95;

    // 0x14131a0eb: mov r10, rcx
    r10 = v5248;

    // 0x14131a0ff: mov rdx, r11
    rdx = v4797;

    // 0x14131a102: xor rdx, rax
    rdx = t96;

    // 0x14131a105: imul rdx, rax
    rdx = t97;

    // 0x14131a109: mov rcx, rdx
    rcx = v5279;

    // 0x14131a10c: shr rcx, 0x3c
    rcx = t98;

    // 0x14131a110: mov r9, rdx
    r9 = v5279;

    // 0x14131a113: shr r9, 0x20
    r9 = t99;

    // 0x14131a117: shr r9, cl
    r9 = t100;

    // 0x14131a11a: xor r9, rdx
    r9 = t101;

    // 0x14131a11d: imul r9, rax
    r9 = t102;

    // 0x14131a121: xor r9, rsi
    r9 = t103;

    // 0x14131a12b: add rdi, r8
    rdi = v5010;

    // 0x14131a12e: mov rax, r9
    rax = v5319;

    // 0x14131a131: sub rax, rdi
    rax = t104;

    // 0x14131a13e: add rsi, rax
    rsi = t105;

    // 0x14131a14b: mov r9, qword ptr [rbp - 0x28]
    r9 = v2805;

    // 0x14131a14f: mov r8, r9
    r8 = v5367;

    // 0x14131a152: xor r8, rax
    r8 = t106;

    // 0x14131a155: imul r8, rax
    r8 = t107;

    // 0x14131a159: mov rcx, r8
    rcx = v5378;

    // 0x14131a15c: shr rcx, 0x3c
    rcx = t108;

    // 0x14131a160: mov rdx, r8
    rdx = v5378;

    // 0x14131a163: shr rdx, 0x20
    rdx = t109;

    // 0x14131a167: shr rdx, cl
    rdx = t110;

    // 0x14131a16e: add rsi, rdi
    rsi = v5337;

    // 0x14131a171: xor rdx, r8
    rdx = t111;

    // 0x14131a174: imul rdx, rax
    rdx = t112;

    // 0x14131a182: mov r8, r9
    r8 = v5367;

    // 0x14131a185: xor r8, rdi
    r8 = t113;

    // 0x14131a188: imul r8, rdi
    r8 = t114;

    // 0x14131a18c: mov rcx, r8
    rcx = v5441;

    // 0x14131a18f: shr rcx, 0x3c
    rcx = t115;

    // 0x14131a193: mov rax, r8
    rax = v5441;

    // 0x14131a196: shr rax, 0x20
    rax = t116;

    // 0x14131a19a: shr rax, cl
    rax = t117;

    // 0x14131a19d: xor rax, r8
    rax = t118;

    // 0x14131a1a0: imul rax, rdi
    rax = t119;

    // 0x14131a1a4: xor rdx, rax
    rdx = t120;

    // 0x14131a1b1: mov r11, r9
    r11 = v5367;

    // 0x14131a1b4: xor r9, r8
    r9 = t121;

    // 0x14131a1b7: imul r9, r8
    r9 = t122;

    // 0x14131a1bb: mov rcx, r9
    rcx = v5499;

    // 0x14131a1be: shr rcx, 0x3c
    rcx = t123;

    // 0x14131a1c2: mov rdi, r9
    rdi = v5499;

    // 0x14131a1c5: shr rdi, 0x20
    rdi = t124;

    // 0x14131a1c9: shr rdi, cl
    rdi = t125;

    // 0x14131a1d6: xor rcx, rdx
    rcx = t126;

    // 0x14131a1d9: mov r10, rcx
    r10 = v5530;

    // 0x14131a1e3: xor rdi, r9
    rdi = t127;

    // 0x14131a1e6: imul rdi, r8
    rdi = t128;

    // 0x14131a1ea: xor rdi, rax
    rdi = t129;

    // 0x14131a1f7: mov r8, r11
    r8 = v5490;

    // 0x14131a1fa: mov r13, r11
    r13 = v5490;

    // 0x14131a1fd: xor r8, rdx
    r8 = t130;

    // 0x14131a200: imul r8, rdx
    r8 = t131;

    // 0x14131a204: mov rcx, r8
    rcx = v5581;

    // 0x14131a207: shr rcx, 0x3c
    rcx = t132;

    // 0x14131a20b: mov r9, r8
    r9 = v5581;

    // 0x14131a20e: shr r9, 0x20
    r9 = t133;

    // 0x14131a212: shr r9, cl
    r9 = t134;

    // 0x14131a21f: xor rcx, rdi
    rcx = t135;

    // 0x14131a222: mov r11, rcx
    r11 = v5612;

    // 0x14131a22c: xor r9, r8
    r9 = t136;

    // 0x14131a22f: imul r9, rdx
    r9 = t137;

    // 0x14131a233: xor r9, rax
    r9 = t138;

    // 0x14131a240: xor rcx, r9
    rcx = t139;

    // 0x14131a243: mov r8, rcx
    r8 = v5652;

    // 0x14131a24d: mov rdx, r15
    rdx = v4544;

    // 0x14131a25a: mov r12, r15
    r12 = v4544;

    // 0x14131a25d: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2920;

    // 0x14131a26d: sub rdi, rsi
    rdi = t140;

    // 0x14131a27e: mov rcx, r11
    rcx = v5619;

    // 0x14131a281: or rcx, r10
    rcx = t141;

    // 0x14131a287: or rcx, r8
    rcx = t142;

    // 0x14131a28a: sete r14b
    r14 = t143;

    // 0x14131a298: mov r8, r13
    r8 = v5572;

    // 0x14131a29b: xor r8, rdx
    r8 = t144;

    // 0x14131a29e: imul r8, rdx
    r8 = t145;

    // 0x14131a2a2: mov rcx, r8
    rcx = v5763;

    // 0x14131a2a5: shr rcx, 0x3c
    rcx = t146;

    // 0x14131a2a9: mov r9, r8
    r9 = v5763;

    // 0x14131a2ac: shr r9, 0x20
    r9 = t147;

    // 0x14131a2b0: shr r9, cl
    r9 = t148;

    // 0x14131a2b3: xor r9, r8
    r9 = t149;

    // 0x14131a2b6: imul r9, rdx
    r9 = t150;

    // 0x14131a2ba: xor r9, rax
    r9 = t151;

    // 0x14131a2c4: mov rax, r9
    rax = v5803;

    // 0x14131a2c7: sub rax, rsi
    rax = t152;

    // 0x14131a2ca: sub rax, rdi
    rax = v5823;

    // 0x14131a2d7: mov r11, qword ptr [rbp - 0x88]
    r11 = v2818;

    // 0x14131a2de: mov r10, r11
    r10 = v5841;

    // 0x14131a2e8: mov rcx, r10
    rcx = v5852;

    // 0x14131a2ef: mov r9, r10
    r9 = v5852;

    // 0x14131a303: add r8, rax
    r8 = t153;

    // 0x14131a317: mov rdx, r11
    rdx = v5841;

    // 0x14131a31a: mov r15, r11
    r15 = v5841;

    // 0x14131a324: mov rcx, rdx
    rcx = v5915;

    // 0x14131a32b: mov r10, rdx
    r10 = v5915;

    // 0x14131a34a: mov r12, qword ptr [rbp - 0x50]
    r12 = v3440;

    // 0x14131a355: add r11, rsi
    r11 = v5411;

    // 0x14131a362: sub r14, r11
    r14 = t154;

    // 0x14131a38e: mov rdx, r15
    rdx = v5906;

    // 0x14131a398: mov rcx, rdx
    rcx = v6057;

    // 0x14131a39f: mov r10, rdx
    r10 = v6057;

    // 0x14131a3c0: sete r13b
    r13 = t155;

    // 0x14131a3d2: mov rdx, r15
    rdx = v5906;

    // 0x14131a3dc: mov rcx, rdx
    rcx = v6131;

    // 0x14131a3e3: mov r10, rdx
    r10 = v6131;

    // 0x14131a414: mov rdx, r15
    rdx = v5906;

    // 0x14131a41e: mov rcx, rdx
    rcx = v6205;

    // 0x14131a425: mov r10, rdx
    r10 = v6205;

    // 0x14131a439: sub r10, rsi
    r10 = t156;

    // 0x14131a43c: sub r10, rdi
    r10 = v6252;

    // 0x14131a43f: sub r10, r8
    r10 = v6260;

    // 0x14131a442: sub r10, r14
    r10 = v6268;

    // 0x14131a44f: add rax, r10
    rax = t157;

    // 0x14131a452: add r11, qword ptr [rbp - 0xa8]
    r11 = t158;

    // 0x14131a459: add r11, r14
    r11 = v6294;

    // 0x14131a466: add rdx, r11
    rdx = t159;

    // 0x14131a469: mov ecx, r13d
    rcx = t160;

    // 0x14131a46c: and cl, byte ptr [rbp - 1]
    rcx = t161;

    // 0x14131a46f: and cl, bl
    rcx = t161;

    // 0x14131a47f: add rdx, rax
    rdx = v6312;

    // 0x14131a48e: mov r9, qword ptr [rbp - 0x48]
    r9 = v3120;

    // 0x14131a492: mov rsi, r9
    rsi = v6382;

    // 0x14131a495: and rsi, rax
    rsi = t162;

    // 0x14131a498: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3094;

    // 0x14131a49c: mov r13, rdx
    r13 = v6393;

    // 0x14131a4a2: mov rdi, rdx
    rdi = v6393;

    // 0x14131a4a5: mov r11, rdx
    r11 = v6393;

    // 0x14131a4af: shr r9, 0x1a
    r9 = t163;

    // 0x14131a4b3: and r9, rax
    r9 = t164;

    // 0x14131a4be: mov r14, rsi
    r14 = v6386;

    // 0x14131a4c9: mov r8, r14
    r8 = v6453;

    // 0x14131a4d0: mov rcx, r9
    rcx = v6429;

    // 0x14131a4d7: mov r10, rcx
    r10 = v6468;

    // 0x14131a4de: add r10, rsi
    r10 = v6449;

    // 0x14131a4e1: mov r12, r10
    r12 = v6481;

    // 0x14131a4e4: add r10, r8
    r10 = v6459;

    // 0x14131a4f0: add rbx, rbx
    rbx = v6501;

    // 0x14131a4fd: add r8, r10
    r8 = v6516;

    // 0x14131a500: mov r15, r8
    r15 = v6518;

    // 0x14131a503: sub r8, rbx
    r8 = v6518;

    // 0x14131a50a: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3120;

    // 0x14131a50e: shr rdx, 0x34
    rdx = t165;

    // 0x14131a536: mov rbx, rdi
    rbx = v6562;

    // 0x14131a58b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v5248;

    // 0x14131a592: mov rcx, r15
    rcx = v6771;

    // 0x14131a595: mov r12, qword ptr [rbp - 0x80]
    r12 = v5018;

    // 0x14131a599: or rcx, r12
    rcx = v6775;

    // 0x14131a5a0: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2805;

    // 0x14131a5a4: sub rsi, rbx
    rsi = t166;

    // 0x14131a5b9: lea rax, [rbx + rcx]
    rax = v6764;

    // 0x14131a5cd: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5710;

    // 0x14131a5d8: add rcx, r13
    rcx = v6840;

    // 0x14131a5db: sub rsi, rcx
    rsi = v6797;

    // 0x14131a5de: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3014;

    // 0x14131a5e5: mov rcx, rdx
    rcx = v6860;

    // 0x14131a5e8: sub rcx, rax
    rcx = t167;

    // 0x14131a5eb: sub rcx, r13
    rcx = v6864;

    // 0x14131a5ee: add r13, rax
    r13 = v6818;

    // 0x14131a5f1: mov rax, rsi
    rax = v6852;

    // 0x14131a5f4: mov r11, qword ptr [rbp - 0x30]
    r11 = v5955;

    // 0x14131a5fc: sub rcx, rax
    rcx = v6872;

    // 0x14131a5ff: sub rsi, rax
    rsi = v6852;

    // 0x14131a602: add r13, rax
    r13 = v6880;

    // 0x14131a605: mov rax, qword ptr [rbp - 0x10]
    rax = v6008;

    // 0x14131a60d: sub rsi, rcx
    rsi = v6904;

    // 0x14131a610: add r13, rcx
    r13 = v6912;

    // 0x14131a613: mov r8, qword ptr [rbp - 0x18]
    r8 = v6339;

    // 0x14131a61b: add r13, rsi
    r13 = v6934;

    // 0x14131a62f: or rax, rdi
    rax = v6838;

    // 0x14131a632: or r12, rax
    r12 = v6966;

    // 0x14131a635: or r8, r11
    r8 = v6890;

    // 0x14131a638: or r12, r8
    r12 = v6980;

    // 0x14131a63b: or r8, rax
    r8 = v6966;

    // 0x14131a63e: mov sil, byte ptr [rbp - 5]
    rsi = t168;

    // 0x14131a642: or sil, byte ptr [rbp - 6]
    rsi = t169;

    // 0x14131a649: mov cl, byte ptr [rbp - 7]
    rcx = t170;

    // 0x14131a64c: or cl, al
    rcx = t171;

    // 0x14131a64e: or sil, cl
    rsi = t172;

    // 0x14131a658: and al, sil
    rax = t173;

    // 0x14131a65b: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2818;

    // 0x14131a662: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4529;

    // 0x14131a669: sub rsi, rcx
    rsi = t174;

    // 0x14131a66c: movzx eax, al
    rax = t175;

    // 0x14131a673: or r8, rax
    r8 = v7058;

    // 0x14131a676: imul rsi, r8
    rsi = t176;

    // 0x14131a67a: add rsi, rcx
    rsi = t177;

    // 0x14131a681: mov rax, rdx
    rax = v6860;

    // 0x14131a684: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4678;

    // 0x14131a68b: sub rax, rcx
    rax = t178;

    // 0x14131a68e: imul rax, r8
    rax = t179;

    // 0x14131a692: add rax, rcx
    rax = t180;

    // 0x14131a69c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4981;

    // 0x14131a6a8: mov r9, qword ptr [rbp - 0x100]
    r9 = v4945;

    // 0x14131a6af: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4744;

    // 0x14131a6b6: sub rsi, r9
    rsi = t181;

    // 0x14131a6b9: sub rsi, rdx
    rsi = v7146;

    // 0x14131a6bf: add rax, qword ptr [rbp - 0x40]
    rax = v4962;

    // 0x14131a6c3: or r12, r15
    r12 = v6771;

    // 0x14131a6ca: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3383;

    // 0x14131a6d5: add rcx, r10
    rcx = v6958;

    // 0x14131a6df: add r10, r9
    r10 = t182;

    // 0x14131a6e2: or r11, rdi
    r11 = v6838;

    // 0x14131a6e5: mov rcx, r11
    rcx = v7223;

    // 0x14131a6ec: sub rax, rcx
    rax = v7164;

    // 0x14131a6ef: sub rax, rdx
    rax = v7236;

    // 0x14131a6f2: add r10, rdx
    r10 = v7215;

    // 0x14131a6f5: sub rsi, rcx
    rsi = v7154;

    // 0x14131a6f8: add r10, rcx
    r10 = v7252;

    // 0x14131a6fb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6008;

    // 0x14131a703: sub rsi, rax
    rsi = v7260;

    // 0x14131a706: add r10, rax
    r10 = v7268;

    // 0x14131a709: mov rax, rsi
    rax = v7282;

    // 0x14131a70c: mov r9, qword ptr [rbp - 0x18]
    r9 = v6339;

    // 0x14131a714: add r10, rax
    r10 = v7290;

    // 0x14131a717: mov rax, qword ptr [rbp - 0xe0]
    rax = v5652;

    // 0x14131a71e: or rax, qword ptr [rbp - 0xe8]
    rax = t183;

    // 0x14131a725: or r9, rcx
    r9 = v7276;

    // 0x14131a731: or rax, qword ptr [rbp - 0xf0]
    rax = t184;

    // 0x14131a738: setne al
    rax = t185;

    // 0x14131a750: or al, dl
    rax = t186;

    // 0x14131a752: and al, sil
    rax = t187;

    // 0x14131a755: movzx eax, al
    rax = t188;

    // 0x14131a758: or rax, r9
    rax = v7379;

    // 0x14131a75b: imul rcx, rax
    rcx = t189;

    // 0x14131a75f: add rcx, qword ptr [rbp - 0x170]
    rcx = t190;

    // 0x14131a76a: pshufd xmm1, xmm0, 0xee
    zmm1 = t191;

    // 0x14131a76f: movq rcx, xmm0
    rcx = t192;

    // 0x14131a774: mov r14, qword ptr [rbp - 0x178]
    r14 = v3055;

    // 0x14131a77b: sub r14, rcx
    r14 = t193;

    // 0x14131a77e: movq r12, xmm1
    r12 = t194;

    // 0x14131a783: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3068;

    // 0x14131a78a: sbb rsi, r12
    rsi = t195;

    // 0x14131a78d: mov al, byte ptr [rbp - 2]
    rax = t196;

    // 0x14131a790: and al, byte ptr [rbp - 3]
    rax = t196;

    // 0x14131a793: and al, byte ptr [rbp - 1]
    rax = t196;

    // 0x14131a796: mov edx, eax
    rdx = t197;

    // 0x14131a798: mov rax, qword ptr [rbp - 0x38]
    rax = v2920;

    // 0x14131a79c: mov r15, qword ptr [rbp - 0x50]
    r15 = v3440;

    // 0x14131a7ac: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2964;

    // 0x14131a7b7: mov rax, qword ptr [rbp - 0x28]
    rax = v7058;

    // 0x14131a7bb: or rax, rdx
    rax = v7502;

    // 0x14131a7be: imul rsi, rax
    rsi = t198;

    // 0x14131a7c2: mul r14
    rax = t199;
    rdx = t200;

    // 0x14131a7c5: add rdx, rsi
    rdx = t201;

    // 0x14131a7c8: add rax, rcx
    rax = t202;

    // 0x14131a7cf: adc rdx, r12
    rdx = t203;

    // 0x14131a7e0: imul rax, r8
    rax = t204;

    // 0x14131a7ee: add r14, rax
    r14 = t205;

    // 0x14131a7f1: imul r14, qword ptr [rbp - 0x188]
    r14 = t206;

    // 0x14131a806: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3094;

    // 0x14131a81b: mov r15, rdx
    r15 = v7597;

    // 0x14131a81e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4516;

    // 0x14131a825: imul rdi, rdx
    rdi = t207;

    // 0x14131a829: sub rcx, rdi
    rcx = t208;

    // 0x14131a82c: imul esi, dword ptr [rbp - 0x68], 0xe16e0673
    rsi = t209;

    // 0x14131a833: add rsi, rcx
    rsi = t210;

    // 0x14131a836: mov rax, qword ptr [rbp - 0x168]
    rax = v3728;

    // 0x14131a83d: add rax, rcx
    rax = v7617;

    // 0x14131a840: add rcx, r15
    rcx = t211;

    // 0x14131a843: sub rsi, r12
    rsi = t212;

    // 0x14131a84b: sub rax, r12
    rax = t213;

    // 0x14131a84e: sub rax, rsi
    rax = v7668;

    // 0x14131a855: sub rcx, rsi
    rcx = v7648;

    // 0x14131a858: sub rcx, rax
    rcx = v7688;

    // 0x14131a85f: add rdi, r12
    rdi = t214;

    // 0x14131a862: add rdi, rsi
    rdi = v7708;

    // 0x14131a865: add rdi, rax
    rdi = v7716;

    // 0x14131a872: add r9, rdi
    r9 = t215;

    // 0x14131a875: add r9, rcx
    r9 = v7734;

    // 0x14131a878: mov rax, qword ptr [rbp - 0xa0]
    rax = v3107;

    // 0x14131a87f: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4601;

    // 0x14131a886: sub rax, rcx
    rax = t216;

    // 0x14131a889: imul rax, r8
    rax = t217;

    // 0x14131a88d: add rax, rcx
    rax = t218;

    // 0x14131a897: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7172;

    // 0x14131a89b: or rcx, rdx
    rcx = v7611;

    // 0x14131a89e: mov rax, qword ptr [rbp - 0x48]
    rax = v3120;

    // 0x14131a8a2: sub rax, rbx
    rax = t219;

    // 0x14131a8a5: imul rax, rcx
    rax = t220;

    // 0x14131a8a9: add rax, rbx
    rax = t221;

    // 0x14131a8b0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3133;

    // 0x14131a8b7: mov rax, qword ptr [rbp - 0x140]
    rax = v4485;

    // 0x14131a8be: sub rsi, rax
    rsi = t222;

    // 0x14131a8c1: imul rsi, r8
    rsi = t223;

    // 0x14131a8c5: add rsi, rax
    rsi = t224;

    // 0x14131a8c8: mov rax, qword ptr [rbp - 0x68]
    rax = v3146;

    // 0x14131a8cc: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4470;

    // 0x14131a8d3: sub rax, rcx
    rax = t225;

    // 0x14131a8d6: imul rax, r8
    rax = t226;

    // 0x14131a8da: add rax, rcx
    rax = t227;

    // 0x14131a8e1: or r11, qword ptr [rbp - 0x28]
    r11 = v7058;

    // 0x14131a8ef: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2818;

    // 0x14131a8f6: mov rcx, rdx
    rcx = v7895;

    // 0x14131a902: mov rax, r15
    rax = v7914;

    // 0x14131a912: mov rdi, rdx
    rdi = v7895;

    // 0x14131a91e: mov r12, qword ptr [rbp - 0x190]
    r12 = v3159;

    // 0x14131a925: mov r8, qword ptr [rbp - 0x158]
    r8 = v4500;

    // 0x14131a92c: sub r12, r8
    r12 = t228;

    // 0x14131a92f: imul r11, r12
    r11 = t229;

    // 0x14131a933: mov rcx, rdx
    rcx = v7895;

    // 0x14131a951: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2673;

    // 0x14131a958: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v6361;

    // 0x14131a966: mov rdx, qword ptr [rbp - 0x98]
    rdx = v7196;

    // 0x14131a971: mov rdx, qword ptr [rbp - 0x70]
    rdx = v7082;

    // 0x14131a979: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7117;

    // 0x14131a98b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7392;

    // 0x14131a996: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7528;

    // 0x14131a9a1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7547;

    // 0x14131a9ba: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7766;

    // 0x14131a9c8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7808;

    // 0x14131a9da: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7867;

    // 0x14131a9f7: mov rax, rcx
    rax = v8246;

    // 0x14131a9fa: sub rax, r8
    rax = t230;

    // 0x14131a9fd: lea rdx, [r11 + r8]
    rdx = t231;

    // 0x14131aa01: sub rax, r11
    rax = t232;

    // 0x14131aa04: sub r12, r11
    r12 = t233;

    // 0x14131aa0c: add rdx, rax
    rdx = v8263;

    // 0x14131aa0f: sub r12, rax
    r12 = v8273;

    // 0x14131aa17: add r12, rdx
    r12 = v8285;

    // 0x14131aa2b: add rax, qword ptr [rbp - 0x130]
    rax = t234;

    // 0x14131aa40: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4810;

    // 0x14131aa44: add rsi, qword ptr [rbp - 0xa8]
    rsi = t235;

    // 0x14131aa4f: sub rdx, rsi
    rdx = t236;

    // 0x14131aa5c: add rdi, rdx
    rdi = t237;

    // 0x14131aa5f: mov rbx, qword ptr [rbp - 0x198]
    rbx = v3172;

    // 0x14131aa66: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3133;

    // 0x14131aa6d: sub rbx, r10
    rbx = t238;

    // 0x14131aa70: mov r8, qword ptr [rbp - 0x78]
    r8 = v6777;

    // 0x14131aa86: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4516;

    // 0x14131aa8d: imul rsi, r12
    rsi = t239;

    // 0x14131aa9b: add r15, rsi
    r15 = t240;

    // 0x14131aaa6: add r10, r8
    r10 = v8384;

    // 0x14131aab3: sub r9, r10
    r9 = t241;

    // 0x14131aab6: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5710;

    // 0x14131aac1: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v3476;

    // 0x14131aac8: sub r14, r10
    r14 = t242;

    // 0x14131aacb: sub rcx, r10
    rcx = t243;

    // 0x14131aace: add r10, r9
    r10 = v8430;

    // 0x14131aad1: sub r14, r9
    r14 = v8456;

    // 0x14131aad4: sub rcx, r9
    rcx = v8464;

    // 0x14131aad7: add r9, r8
    r9 = v8426;

    // 0x14131aada: mov r8, rbx
    r8 = v8386;

    // 0x14131aadd: sub r8, r9
    r8 = v8504;

    // 0x14131aae0: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5955;

    // 0x14131aae8: add r10, r14
    r10 = v8472;

    // 0x14131aaeb: sub rcx, r14
    rcx = v8488;

    // 0x14131aaee: sub r8, r14
    r8 = v8506;

    // 0x14131aaf1: mov r14, qword ptr [rbp - 0x10]
    r14 = v6008;

    // 0x14131aaf9: add r10, rcx
    r10 = v8520;

    // 0x14131aafc: sub r8, rcx
    r8 = v8536;

    // 0x14131aaff: mov r13, qword ptr [rbp - 0x18]
    r13 = v6339;

    // 0x14131ab07: add r8, r10
    r8 = v8550;

    // 0x14131ab0a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2673;

    // 0x14131ab18: mov r10, qword ptr [rbp - 0xa8]
    r10 = v2792;

    // 0x14131ab1f: mov rcx, r10
    rcx = v8593;

    // 0x14131ab22: sub rcx, rax
    rcx = v8595;

    // 0x14131ab32: add rcx, qword ptr [rbp - 0x128]
    rcx = t244;

    // 0x14131ab3d: sub rcx, r8
    rcx = v8615;

    // 0x14131ab4a: add r9, rcx
    r9 = t245;

    // 0x14131ab4d: add r8, rax
    r8 = v8396;

    // 0x14131ab5a: add rax, r8
    rax = v8653;

    // 0x14131ab61: add rax, r9
    rax = v8655;

    // 0x14131ab75: add rax, qword ptr [rbp - 0x20]
    rax = t246;

    // 0x14131ab79: add rax, rdi
    rax = v8688;

    // 0x14131ab8d: add rax, qword ptr [rbp - 0x150]
    rax = t247;

    // 0x14131ab9c: mov rdi, r10
    rdi = v8593;

    // 0x14131ab9f: mov r10, qword ptr [rbp - 0x1a0]
    r10 = v3042;

    // 0x14131abb6: add rcx, rax
    rcx = v8743;

    // 0x14131abca: imul rax, r12
    rax = t248;

    // 0x14131abce: sub rsi, r15
    rsi = v8408;

    // 0x14131abdb: add rcx, rsi
    rcx = t249;

    // 0x14131abe2: sub rsi, rcx
    rsi = v8776;

    // 0x14131abef: add rdi, rsi
    rdi = t250;

    // 0x14131abf6: sub rsi, rdi
    rsi = v8798;

    // 0x14131ac03: add r8, rsi
    r8 = t251;

    // 0x14131ac0a: sub rsi, r8
    rsi = v8820;

    // 0x14131ac17: add r9, rsi
    r9 = t252;

    // 0x14131ac1e: add rax, r10
    rax = t253;

    // 0x14131ac21: add rax, r15
    rax = v8864;

    // 0x14131ac24: add rax, rcx
    rax = v8872;

    // 0x14131ac27: add rax, rdi
    rax = v8880;

    // 0x14131ac2a: add rax, r8
    rax = v8888;

    // 0x14131ac2d: add rax, r9
    rax = v8896;

    // 0x14131ac30: add rax, qword ptr [rbp - 0xc0]
    rax = t254;

    // 0x14131ac41: add rcx, rax
    rcx = t255;

    // 0x14131ac44: mov r12, rdx
    r12 = v8580;

    // 0x14131ac4e: pop rbp
    rbp = v2057;

    // 0x14046a076: mov rsp, r12
    rsp = v8930;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6948;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8054;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8067;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8080;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7306;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = t256;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7582;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7742;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8165;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8178;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7843;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8202;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8305;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8572;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14010e4f9: mov rsi, r8
    rsi = v8964;

    // 0x14010e4fc: mov rax, rcx
    rax = v8958;

    // 0x14010e4ff: movabs r8, 0xa54ed725191fd339
    r8 = 0xa54ed725191fd339;

    // 0x14010e509: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14010e513: mov r10, rdx
    r10 = v9015;

    // 0x14010e516: imul r10, r9
    r10 = t257;

    // 0x14010e51a: mov rbx, r10
    rbx = v9103;

    // 0x14010e51d: shr rbx, 0x20
    rbx = t258;

    // 0x14010e521: mov rcx, r10
    rcx = v9103;

    // 0x14010e524: shr rcx, 0x3c
    rcx = t259;

    // 0x14010e528: shr rbx, cl
    rbx = t260;

    // 0x14010e52b: xor rbx, r10
    rbx = t261;

    // 0x14010e52e: imul rbx, r9
    rbx = t262;

    // 0x14010e532: xor rbx, rdx
    rbx = t263;

    // 0x14010e538: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14010e54b: imul rax, rbx
    rax = t264;

    // 0x14010e559: xor rdi, rdx
    rdi = t265;

    // 0x14010e55c: xor rdi, rax
    rdi = t266;

    // 0x14010e55f: imul rbx, r8
    rbx = t267;

    // 0x14010e56a: sub rax, rbx
    rax = t268;

    // 0x14010e56d: mov rcx, rdi
    rcx = v9178;

    // 0x14010e570: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t269;
    *(uint8_t*)0x7fff001fee4e = t270;
    *(uint8_t*)0x7fff001fee4d = t271;
    *(uint8_t*)0x7fff001fee4c = t272;
    *(uint8_t*)0x7fff001fee4b = t273;
    *(uint8_t*)0x7fff001fee4a = t274;
    *(uint8_t*)0x7fff001fee49 = t275;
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
    *(uint8_t*)0x7fff001fee77 = t276;
    *(uint8_t*)0x7fff001fee76 = t277;
    *(uint8_t*)0x7fff001fee75 = t278;
    *(uint8_t*)0x7fff001fee74 = t279;
    *(uint8_t*)0x7fff001fee73 = t280;
    *(uint8_t*)0x7fff001fee72 = t281;
    *(uint8_t*)0x7fff001fee71 = t282;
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
    *(uint8_t*)0x7fff001fee97 = t283;
    *(uint8_t*)0x7fff001fee96 = t284;
    *(uint8_t*)0x7fff001fee95 = t285;
    *(uint8_t*)0x7fff001fee94 = t286;
    *(uint8_t*)0x7fff001fee93 = t287;
    *(uint8_t*)0x7fff001fee92 = t288;
    *(uint8_t*)0x7fff001fee91 = t289;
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
    *(uint8_t*)0x7fff001feecf = t290;
    *(uint8_t*)0x7fff001feece = t291;
    *(uint8_t*)0x7fff001feecd = t292;
    *(uint8_t*)0x7fff001feecc = t293;
    *(uint8_t*)0x7fff001feecb = t294;
    *(uint8_t*)0x7fff001feeca = t295;
    *(uint8_t*)0x7fff001feec9 = t296;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t304;
    *(uint8_t*)0x7fff001fef2e = t305;
    *(uint8_t*)0x7fff001fef2d = t306;
    *(uint8_t*)0x7fff001fef2c = t307;
    *(uint8_t*)0x7fff001fef2b = t308;
    *(uint8_t*)0x7fff001fef2a = t309;
    *(uint8_t*)0x7fff001fef29 = t310;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t311;
    *(uint8_t*)0x7fff001fef3e = t312;
    *(uint8_t*)0x7fff001fef3d = t313;
    *(uint8_t*)0x7fff001fef3c = t314;
    *(uint8_t*)0x7fff001fef3b = t315;
    *(uint8_t*)0x7fff001fef3a = t316;
    *(uint8_t*)0x7fff001fef39 = t317;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t318;
    *(uint8_t*)0x7fff001fef46 = t319;
    *(uint8_t*)0x7fff001fef45 = t320;
    *(uint8_t*)0x7fff001fef44 = t321;
    *(uint8_t*)0x7fff001fef43 = t322;
    *(uint8_t*)0x7fff001fef42 = t323;
    *(uint8_t*)0x7fff001fef41 = t324;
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
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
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
    *(uint8_t*)0x7fff001fef97 = t332;
    *(uint8_t*)0x7fff001fef96 = t333;
    *(uint8_t*)0x7fff001fef95 = t334;
    *(uint8_t*)0x7fff001fef94 = t335;
    *(uint8_t*)0x7fff001fef93 = t336;
    *(uint8_t*)0x7fff001fef92 = t337;
    *(uint8_t*)0x7fff001fef91 = t338;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t339;
    *(uint8_t*)0x7fff001fef9e = t340;
    *(uint8_t*)0x7fff001fef9d = t341;
    *(uint8_t*)0x7fff001fef9c = t342;
    *(uint8_t*)0x7fff001fef9b = t343;
    *(uint8_t*)0x7fff001fef9a = t344;
    *(uint8_t*)0x7fff001fef99 = t345;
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
    *(uint8_t*)0x7fff001fefb7 = t346;
    *(uint8_t*)0x7fff001fefb6 = t347;
    *(uint8_t*)0x7fff001fefb5 = t348;
    *(uint8_t*)0x7fff001fefb4 = t349;
    *(uint8_t*)0x7fff001fefb3 = t350;
    *(uint8_t*)0x7fff001fefb2 = t351;
    *(uint8_t*)0x7fff001fefb1 = t352;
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

    // 0x14043233d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401dee5d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401dee6e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413197ff: push rbp
    *(uint8_t*)0x7fff001fee37 = t325;
    *(uint8_t*)0x7fff001fee36 = t326;
    *(uint8_t*)0x7fff001fee35 = t327;
    *(uint8_t*)0x7fff001fee34 = t328;
    *(uint8_t*)0x7fff001fee33 = t329;
    *(uint8_t*)0x7fff001fee32 = t330;
    *(uint8_t*)0x7fff001fee31 = t331;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14131980e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xd8;
    *(uint8_t*)0x7fff001fed8e = 0xd5;
    *(uint8_t*)0x7fff001fed8d = 0x70;
    *(uint8_t*)0x7fff001fed8c = 0xfb;
    *(uint8_t*)0x7fff001fed8b = 0xe4;
    *(uint8_t*)0x7fff001fed8a = 0x7b;
    *(uint8_t*)0x7fff001fed89 = 0xe4;
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x14131981a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t353;
    *(uint8_t*)0x7fff001fee0e = t354;
    *(uint8_t*)0x7fff001fee0d = t355;
    *(uint8_t*)0x7fff001fee0c = t356;
    *(uint8_t*)0x7fff001fee0b = t357;
    *(uint8_t*)0x7fff001fee0a = t358;
    *(uint8_t*)0x7fff001fee09 = t359;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x141319823: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x141319857: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x141319875: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdede8415836b3e2d;

    // 0x14131988c: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdede8415836b3e2e;

    // 0x141319896: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2920;

    // 0x1413198a7: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xfc3bb164c915efc8;

    // 0x1413198b8: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xfc3bb164c915efc7;

    // 0x1413198d0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2979;

    // 0x1413198df: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t360;
    *(uint8_t*)0x7fff001feda6 = t361;
    *(uint8_t*)0x7fff001feda5 = t362;
    *(uint8_t*)0x7fff001feda4 = t363;
    *(uint8_t*)0x7fff001feda3 = t364;
    *(uint8_t*)0x7fff001feda2 = t365;
    *(uint8_t*)0x7fff001feda1 = t366;
    *(uint64_t*)0x7fff001feda0 = v3014;

    // 0x1413198f7: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t367;
    *(uint8_t*)0x7fff001fee1e = t368;
    *(uint8_t*)0x7fff001fee1d = t369;
    *(uint8_t*)0x7fff001fee1c = t370;
    *(uint8_t*)0x7fff001fee1b = t371;
    *(uint8_t*)0x7fff001fee1a = t372;
    *(uint8_t*)0x7fff001fee19 = t373;
    *(uint64_t*)0x7fff001fee18 = v3029;

    // 0x141319903: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x1;
    *(uint8_t*)0x7fff001fec93 = 0x40;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x3d;
    *(uint64_t*)0x7fff001fec90 = v3042;

    // 0x141319912: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3055;

    // 0x141319921: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3068;

    // 0x141319930: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t374;
    *(uint8_t*)0x7fff001fecae = t375;
    *(uint8_t*)0x7fff001fecad = t376;
    *(uint8_t*)0x7fff001fecac = t377;
    *(uint8_t*)0x7fff001fecab = t378;
    *(uint8_t*)0x7fff001fecaa = t379;
    *(uint8_t*)0x7fff001feca9 = t380;
    *(uint64_t*)0x7fff001feca8 = v3081;

    // 0x14131993f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3094;

    // 0x14131994b: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t381;
    *(uint8_t*)0x7fff001fed96 = t382;
    *(uint8_t*)0x7fff001fed95 = t383;
    *(uint8_t*)0x7fff001fed94 = t384;
    *(uint8_t*)0x7fff001fed93 = t385;
    *(uint8_t*)0x7fff001fed92 = t386;
    *(uint8_t*)0x7fff001fed91 = t387;
    *(uint64_t*)0x7fff001fed90 = v3107;

    // 0x14131995a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t388;
    *(uint8_t*)0x7fff001fedee = t389;
    *(uint8_t*)0x7fff001feded = t390;
    *(uint8_t*)0x7fff001fedec = t391;
    *(uint8_t*)0x7fff001fedeb = t392;
    *(uint8_t*)0x7fff001fedea = t393;
    *(uint8_t*)0x7fff001fede9 = t394;
    *(uint64_t*)0x7fff001fede8 = v3120;

    // 0x141319966: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t395;
    *(uint8_t*)0x7fff001fed5e = t396;
    *(uint8_t*)0x7fff001fed5d = t397;
    *(uint8_t*)0x7fff001fed5c = t398;
    *(uint8_t*)0x7fff001fed5b = t399;
    *(uint8_t*)0x7fff001fed5a = t400;
    *(uint8_t*)0x7fff001fed59 = t401;
    *(uint64_t*)0x7fff001fed58 = v3133;

    // 0x141319975: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t402;
    *(uint8_t*)0x7fff001fedce = t403;
    *(uint8_t*)0x7fff001fedcd = t404;
    *(uint8_t*)0x7fff001fedcc = t405;
    *(uint8_t*)0x7fff001fedcb = t406;
    *(uint8_t*)0x7fff001fedca = t407;
    *(uint8_t*)0x7fff001fedc9 = t408;
    *(uint64_t*)0x7fff001fedc8 = v3146;

    // 0x141319981: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t409;
    *(uint8_t*)0x7fff001feca6 = t410;
    *(uint8_t*)0x7fff001feca5 = t411;
    *(uint8_t*)0x7fff001feca4 = t412;
    *(uint8_t*)0x7fff001feca3 = t413;
    *(uint8_t*)0x7fff001feca2 = t414;
    *(uint8_t*)0x7fff001feca1 = t415;
    *(uint64_t*)0x7fff001feca0 = v3159;

    // 0x141319990: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = t416;
    *(uint8_t*)0x7fff001fec9e = t417;
    *(uint8_t*)0x7fff001fec9d = t418;
    *(uint8_t*)0x7fff001fec9c = t419;
    *(uint8_t*)0x7fff001fec9b = t420;
    *(uint8_t*)0x7fff001fec9a = t421;
    *(uint8_t*)0x7fff001fec99 = t422;
    *(uint64_t*)0x7fff001fec98 = v3172;

    // 0x1413199a6: movups xmmword ptr [rdi + rcx], xmm0
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint128_t*)0x7fff001fec70 = 0x0;

    // 0x1413199ec: mov dword ptr [r9 + rcx], edi
    *(uint32_t*)0x7fff001fec70 = 0xa8c2f882;

    // 0x141319a38: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0xec;
    *(uint8_t*)0x7fff001fecd6 = 0x68;
    *(uint8_t*)0x7fff001fecd5 = 0x20;
    *(uint8_t*)0x7fff001fecd4 = 0xae;
    *(uint8_t*)0x7fff001fecd3 = 0x74;
    *(uint8_t*)0x7fff001fecd2 = 0x4d;
    *(uint8_t*)0x7fff001fecd1 = 0x37;
    *(uint64_t*)0x7fff001fecd0 = v3343;

    // 0x141319a4c: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3364;

    // 0x141319a53: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t423;
    *(uint8_t*)0x7fff001fed9e = t424;
    *(uint8_t*)0x7fff001fed9d = t425;
    *(uint8_t*)0x7fff001fed9c = t426;
    *(uint8_t*)0x7fff001fed9b = t427;
    *(uint8_t*)0x7fff001fed9a = t428;
    *(uint8_t*)0x7fff001fed99 = t429;
    *(uint64_t*)0x7fff001fed98 = v3383;

    // 0x141319a6f: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = 0xa2;
    *(uint8_t*)0x7fff001fecc6 = 0x1;
    *(uint8_t*)0x7fff001fecc5 = 0x79;
    *(uint8_t*)0x7fff001fecc4 = 0x29;
    *(uint8_t*)0x7fff001fecc3 = 0xbb;
    *(uint8_t*)0x7fff001fecc2 = 0xea;
    *(uint8_t*)0x7fff001fecc1 = 0xb0;
    *(uint64_t*)0x7fff001fecc0 = v3406;

    // 0x141319a83: cmp rdx, r10
    *(bytes<0>*)<sym> = 0xa6ce0fbcd81bd300;

    // 0x141319a8a: mov ebx, r14d
    *(bytes<0>*)<sym> = t430;

    // 0x141319aac: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t431;
    *(uint8_t*)0x7fff001fec8e = t432;
    *(uint8_t*)0x7fff001fec8d = t433;
    *(uint8_t*)0x7fff001fec8c = t434;
    *(uint8_t*)0x7fff001fec8b = t435;
    *(uint8_t*)0x7fff001fec8a = t436;
    *(uint8_t*)0x7fff001fec89 = t437;
    *(uint64_t*)0x7fff001fec88 = v3476;

    // 0x141319abd: mov qword ptr [r9 + rcx], r10
    *(uint8_t*)0x7fff001fec77 = t431;
    *(uint8_t*)0x7fff001fec76 = t432;
    *(uint8_t*)0x7fff001fec75 = t433;
    *(uint8_t*)0x7fff001fec74 = t434;
    *(uint8_t*)0x7fff001fec73 = t435;
    *(uint8_t*)0x7fff001fec72 = t436;
    *(uint8_t*)0x7fff001fec71 = t437;
    *(uint64_t*)0x7fff001fec70 = v3476;

    // 0x141319aee: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2952;

    // 0x141319b4f: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3440;

    // 0x141319b97: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3728;

    // 0x141319bfc: mov qword ptr [rdi + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x10;
    *(uint8_t*)0x7fff001ff009 = 0xe4;
    *(uint64_t*)0x7fff001ff008 = v3846;

    // 0x141319c3c: movdqu xmm0, xmmword ptr [rdi + rcx]
    *(bytes<0>*)<sym> = t438;

    // 0x141319ccc: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x8e;
    *(uint8_t*)0x7fff001fedde = 0x53;
    *(uint8_t*)0x7fff001feddd = 0xc7;
    *(uint8_t*)0x7fff001feddc = 0xdf;
    *(uint8_t*)0x7fff001feddb = 0x4b;
    *(uint8_t*)0x7fff001fedda = 0x49;
    *(uint8_t*)0x7fff001fedd9 = 0x68;
    *(uint64_t*)0x7fff001fedd8 = v2964;

    // 0x141319d40: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x141319e07: cmp r10, rax
    *(bytes<0>*)<sym> = t439;

    // 0x141319e18: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t440;
    *(uint8_t*)0x7fff001fecee = t441;
    *(uint8_t*)0x7fff001feced = t442;
    *(uint8_t*)0x7fff001fecec = t443;
    *(uint8_t*)0x7fff001feceb = t444;
    *(uint8_t*)0x7fff001fecea = t445;
    *(uint8_t*)0x7fff001fece9 = t446;
    *(uint64_t*)0x7fff001fece8 = v4470;

    // 0x141319e2d: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t447;
    *(uint8_t*)0x7fff001fecf6 = t448;
    *(uint8_t*)0x7fff001fecf5 = t449;
    *(uint8_t*)0x7fff001fecf4 = t450;
    *(uint8_t*)0x7fff001fecf3 = t451;
    *(uint8_t*)0x7fff001fecf2 = t452;
    *(uint8_t*)0x7fff001fecf1 = t453;
    *(uint64_t*)0x7fff001fecf0 = v4485;

    // 0x141319e42: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t454;
    *(uint8_t*)0x7fff001fecde = t455;
    *(uint8_t*)0x7fff001fecdd = t456;
    *(uint8_t*)0x7fff001fecdc = t457;
    *(uint8_t*)0x7fff001fecdb = t458;
    *(uint8_t*)0x7fff001fecda = t459;
    *(uint8_t*)0x7fff001fecd9 = t460;
    *(uint64_t*)0x7fff001fecd8 = v4500;

    // 0x141319e4d: and r12d, ebx
    *(bytes<0>*)<sym> = t461;

    // 0x141319e6c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t462;
    *(uint8_t*)0x7fff001fed1e = t463;
    *(uint8_t*)0x7fff001fed1d = t464;
    *(uint8_t*)0x7fff001fed1c = t465;
    *(uint8_t*)0x7fff001fed1b = t466;
    *(uint8_t*)0x7fff001fed1a = t467;
    *(uint8_t*)0x7fff001fed19 = t468;
    *(uint64_t*)0x7fff001fed18 = v4529;

    // 0x141319eba: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t469;
    *(uint8_t*)0x7fff001fecfe = t470;
    *(uint8_t*)0x7fff001fecfd = t471;
    *(uint8_t*)0x7fff001fecfc = t472;
    *(uint8_t*)0x7fff001fecfb = t473;
    *(uint8_t*)0x7fff001fecfa = t474;
    *(uint8_t*)0x7fff001fecf9 = t475;
    *(uint64_t*)0x7fff001fecf8 = v4601;

    // 0x141319eeb: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v4581;

    // 0x141319f03: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t476;
    *(uint8_t*)0x7fff001fed26 = t477;
    *(uint8_t*)0x7fff001fed25 = t478;
    *(uint8_t*)0x7fff001fed24 = t479;
    *(uint8_t*)0x7fff001fed23 = t480;
    *(uint8_t*)0x7fff001fed22 = t481;
    *(uint8_t*)0x7fff001fed21 = t482;
    *(uint64_t*)0x7fff001fed20 = v4678;

    // 0x141319f40: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t483;
    *(uint8_t*)0x7fff001fed2e = t484;
    *(uint8_t*)0x7fff001fed2d = t485;
    *(uint8_t*)0x7fff001fed2c = t486;
    *(uint8_t*)0x7fff001fed2b = t487;
    *(uint8_t*)0x7fff001fed2a = t488;
    *(uint8_t*)0x7fff001fed29 = t489;
    *(uint64_t*)0x7fff001fed28 = v4744;

    // 0x141319f84: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t490;
    *(uint8_t*)0x7fff001fee16 = t491;
    *(uint8_t*)0x7fff001fee15 = t492;
    *(uint8_t*)0x7fff001fee14 = t493;
    *(uint8_t*)0x7fff001fee13 = t494;
    *(uint8_t*)0x7fff001fee12 = t495;
    *(uint8_t*)0x7fff001fee11 = t496;
    *(uint64_t*)0x7fff001fee10 = v4810;

    // 0x141319fe0: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = t497;
    *(uint8_t*)0x7fff001fed6e = t498;
    *(uint8_t*)0x7fff001fed6d = t499;
    *(uint8_t*)0x7fff001fed6c = t500;
    *(uint8_t*)0x7fff001fed6b = t501;
    *(uint8_t*)0x7fff001fed6a = t502;
    *(uint8_t*)0x7fff001fed69 = t503;
    *(uint64_t*)0x7fff001fed68 = v4516;

    // 0x141319fee: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t504;
    *(uint8_t*)0x7fff001fed36 = t505;
    *(uint8_t*)0x7fff001fed35 = t506;
    *(uint8_t*)0x7fff001fed34 = t507;
    *(uint8_t*)0x7fff001fed33 = t508;
    *(uint8_t*)0x7fff001fed32 = t509;
    *(uint8_t*)0x7fff001fed31 = t510;
    *(uint64_t*)0x7fff001fed30 = v4945;

    // 0x141319ffb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t511;
    *(uint8_t*)0x7fff001fedf6 = t512;
    *(uint8_t*)0x7fff001fedf5 = t513;
    *(uint8_t*)0x7fff001fedf4 = t514;
    *(uint8_t*)0x7fff001fedf3 = t515;
    *(uint8_t*)0x7fff001fedf2 = t516;
    *(uint8_t*)0x7fff001fedf1 = t517;
    *(uint64_t*)0x7fff001fedf0 = v4962;

    // 0x14131a002: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t518;
    *(uint8_t*)0x7fff001fed3e = t519;
    *(uint8_t*)0x7fff001fed3d = t520;
    *(uint8_t*)0x7fff001fed3c = t521;
    *(uint8_t*)0x7fff001fed3b = t522;
    *(uint8_t*)0x7fff001fed3a = t523;
    *(uint8_t*)0x7fff001fed39 = t524;
    *(uint64_t*)0x7fff001fed38 = v4981;

    // 0x14131a023: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v5018;

    // 0x14131a048: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = t525;
    *(uint8_t*)0x7fff001fee29 = t525;

    // 0x14131a088: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = t526;
    *(uint8_t*)0x7fff001fee2a = t526;

    // 0x14131a09f: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t527;
    *(uint8_t*)0x7fff001fed06 = t528;
    *(uint8_t*)0x7fff001fed05 = t529;
    *(uint8_t*)0x7fff001fed04 = t530;
    *(uint8_t*)0x7fff001fed03 = t531;
    *(uint8_t*)0x7fff001fed02 = t532;
    *(uint8_t*)0x7fff001fed01 = t533;
    *(uint64_t*)0x7fff001fed00 = v4797;

    // 0x14131a0d7: cmp r10, rax
    *(bytes<0>*)<sym> = t534;

    // 0x14131a0e5: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = t535;
    *(uint8_t*)0x7fff001fee2b = t535;

    // 0x14131a0ee: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5248;

    // 0x14131a124: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t536;
    *(uint8_t*)0x7fff001fece6 = t537;
    *(uint8_t*)0x7fff001fece5 = t538;
    *(uint8_t*)0x7fff001fece4 = t539;
    *(uint8_t*)0x7fff001fece3 = t540;
    *(uint8_t*)0x7fff001fece2 = t541;
    *(uint8_t*)0x7fff001fece1 = t542;
    *(uint64_t*)0x7fff001fece0 = v5319;

    // 0x14131a1dc: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t543;
    *(uint8_t*)0x7fff001fed4e = t544;
    *(uint8_t*)0x7fff001fed4d = t545;
    *(uint8_t*)0x7fff001fed4c = t546;
    *(uint8_t*)0x7fff001fed4b = t547;
    *(uint8_t*)0x7fff001fed4a = t548;
    *(uint8_t*)0x7fff001fed49 = t549;
    *(uint64_t*)0x7fff001fed48 = v5530;

    // 0x14131a225: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t550;
    *(uint8_t*)0x7fff001fed46 = t551;
    *(uint8_t*)0x7fff001fed45 = t552;
    *(uint8_t*)0x7fff001fed44 = t553;
    *(uint8_t*)0x7fff001fed43 = t554;
    *(uint8_t*)0x7fff001fed42 = t555;
    *(uint8_t*)0x7fff001fed41 = t556;
    *(uint64_t*)0x7fff001fed40 = v5612;

    // 0x14131a246: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t557;
    *(uint8_t*)0x7fff001fed56 = t558;
    *(uint8_t*)0x7fff001fed55 = t559;
    *(uint8_t*)0x7fff001fed54 = t560;
    *(uint8_t*)0x7fff001fed53 = t561;
    *(uint8_t*)0x7fff001fed52 = t562;
    *(uint8_t*)0x7fff001fed51 = t563;
    *(uint64_t*)0x7fff001fed50 = v5652;

    // 0x14131a255: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x78;

    // 0x14131a273: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5710;

    // 0x14131a2bd: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = t564;
    *(uint8_t*)0x7fff001fed0e = t565;
    *(uint8_t*)0x7fff001fed0d = t566;
    *(uint8_t*)0x7fff001fed0c = t567;
    *(uint8_t*)0x7fff001fed0b = t568;
    *(uint8_t*)0x7fff001fed0a = t569;
    *(uint8_t*)0x7fff001fed09 = t570;
    *(uint64_t*)0x7fff001fed08 = v5803;

    // 0x14131a33f: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5955;

    // 0x14131a368: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6008;

    // 0x14131a37d: cmp r10, rax
    *(bytes<0>*)<sym> = 0xb62303720ae5f312;

    // 0x14131a380: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14131a3bd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x1f5d84f1572571de;

    // 0x14131a3c4: mov byte ptr [rbp - 3], r13b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x14131a401: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8daf82d3b5f5076d;

    // 0x14131a407: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14131a469: mov ecx, r13d
    *(bytes<0>*)<sym> = t571;

    // 0x14131a477: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6339;

    // 0x14131a482: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t572;
    *(uint8_t*)0x7fff001fed76 = t573;
    *(uint8_t*)0x7fff001fed75 = t574;
    *(uint8_t*)0x7fff001fed74 = t575;
    *(uint8_t*)0x7fff001fed73 = t576;
    *(uint8_t*)0x7fff001fed72 = t577;
    *(uint8_t*)0x7fff001fed71 = t578;
    *(uint64_t*)0x7fff001fed70 = v6361;

    // 0x14131a547: cmp rsi, r12
    *(bytes<0>*)<sym> = v6449;

    // 0x14131a558: cmp rdi, r12
    *(bytes<0>*)<sym> = v6562;

    // 0x14131a571: cmp r15, r10
    *(bytes<0>*)<sym> = v6578;

    // 0x14131a579: cmp r15, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14131a59c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6777;

    // 0x14131a66c: movzx eax, al
    *(bytes<0>*)<sym> = t579;
    *(bytes<0>*)<sym> = t580;

    // 0x14131a66f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t581;
    *(uint8_t*)0x7fff001fee0e = t582;
    *(uint8_t*)0x7fff001fee0d = t583;
    *(uint8_t*)0x7fff001fee0c = t584;
    *(uint8_t*)0x7fff001fee0b = t585;
    *(uint8_t*)0x7fff001fee0a = t586;
    *(uint8_t*)0x7fff001fee09 = t587;
    *(uint64_t*)0x7fff001fee08 = v7058;

    // 0x14131a67d: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t588;
    *(uint8_t*)0x7fff001fedc6 = t589;
    *(uint8_t*)0x7fff001fedc5 = t590;
    *(uint8_t*)0x7fff001fedc4 = t591;
    *(uint8_t*)0x7fff001fedc3 = t592;
    *(uint8_t*)0x7fff001fedc2 = t593;
    *(uint8_t*)0x7fff001fedc1 = t594;
    *(uint64_t*)0x7fff001fedc0 = v7082;

    // 0x14131a695: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t595;
    *(uint8_t*)0x7fff001feda6 = t596;
    *(uint8_t*)0x7fff001feda5 = t597;
    *(uint8_t*)0x7fff001feda4 = t598;
    *(uint8_t*)0x7fff001feda3 = t599;
    *(uint8_t*)0x7fff001feda2 = t600;
    *(uint8_t*)0x7fff001feda1 = t601;
    *(uint64_t*)0x7fff001feda0 = v7117;

    // 0x14131a6c6: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7172;

    // 0x14131a6d8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v7196;

    // 0x14131a755: movzx eax, al
    *(bytes<0>*)<sym> = t602;
    *(bytes<0>*)<sym> = t603;

    // 0x14131a766: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t604;
    *(uint8_t*)0x7fff001fedf6 = t605;
    *(uint8_t*)0x7fff001fedf5 = t606;
    *(uint8_t*)0x7fff001fedf4 = t607;
    *(uint8_t*)0x7fff001fedf3 = t608;
    *(uint8_t*)0x7fff001fedf2 = t609;
    *(uint8_t*)0x7fff001fedf1 = t610;
    *(uint64_t*)0x7fff001fedf0 = v7392;

    // 0x14131a76a: pshufd xmm1, xmm0, 0xee
    *(bytes<0>*)<sym> = t611;

    // 0x14131a796: mov edx, eax
    *(bytes<0>*)<sym> = t612;

    // 0x14131a7cb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t613;
    *(uint8_t*)0x7fff001fedfe = t614;
    *(uint8_t*)0x7fff001fedfd = t615;
    *(uint8_t*)0x7fff001fedfc = t616;
    *(uint8_t*)0x7fff001fedfb = t617;
    *(uint8_t*)0x7fff001fedfa = t618;
    *(uint8_t*)0x7fff001fedf9 = t619;
    *(uint64_t*)0x7fff001fedf8 = v7528;

    // 0x14131a7d2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t620;
    *(uint8_t*)0x7fff001fede6 = t621;
    *(uint8_t*)0x7fff001fede5 = t622;
    *(uint8_t*)0x7fff001fede4 = t623;
    *(uint8_t*)0x7fff001fede3 = t624;
    *(uint8_t*)0x7fff001fede2 = t625;
    *(uint8_t*)0x7fff001fede1 = t626;
    *(uint64_t*)0x7fff001fede0 = v7547;

    // 0x14131a82c: imul esi, dword ptr [rbp - 0x68], 0xe16e0673
    *(bytes<0>*)<sym> = t627;

    // 0x14131a890: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t628;
    *(uint8_t*)0x7fff001fed96 = t629;
    *(uint8_t*)0x7fff001fed95 = t630;
    *(uint8_t*)0x7fff001fed94 = t631;
    *(uint8_t*)0x7fff001fed93 = t632;
    *(uint8_t*)0x7fff001fed92 = t633;
    *(uint8_t*)0x7fff001fed91 = t634;
    *(uint64_t*)0x7fff001fed90 = v7766;

    // 0x14131a8ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t635;
    *(uint8_t*)0x7fff001fedee = t636;
    *(uint8_t*)0x7fff001feded = t637;
    *(uint8_t*)0x7fff001fedec = t638;
    *(uint8_t*)0x7fff001fedeb = t639;
    *(uint8_t*)0x7fff001fedea = t640;
    *(uint8_t*)0x7fff001fede9 = t641;
    *(uint64_t*)0x7fff001fede8 = v7808;

    // 0x14131a8dd: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t642;
    *(uint8_t*)0x7fff001fedce = t643;
    *(uint8_t*)0x7fff001fedcd = t644;
    *(uint8_t*)0x7fff001fedcc = t645;
    *(uint8_t*)0x7fff001fedcb = t646;
    *(uint8_t*)0x7fff001fedca = t647;
    *(uint8_t*)0x7fff001fedc9 = t648;
    *(uint64_t*)0x7fff001fedc8 = v7867;

    // 0x14131a946: cmp r15, rax
    *(bytes<0>*)<sym> = 0xfffffffffffff800;

    // 0x14131a94e: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x17cb3ad59c;

    // 0x14131a95f: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = t649;
    *(uint8_t*)0x7fff001fee46 = t650;
    *(uint8_t*)0x7fff001fee45 = t651;
    *(uint8_t*)0x7fff001fee44 = t652;
    *(uint8_t*)0x7fff001fee43 = t653;
    *(uint8_t*)0x7fff001fee42 = t654;
    *(uint8_t*)0x7fff001fee41 = t655;
    *(uint64_t*)0x7fff001fee40 = v8030;

    // 0x14131a962: mov qword ptr [rdi + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x4c;
    *(uint8_t*)0x7fff001fee4e = 0xe9;
    *(uint8_t*)0x7fff001fee4d = 0xba;
    *(uint8_t*)0x7fff001fee4c = 0x25;
    *(uint8_t*)0x7fff001fee4b = 0xcc;
    *(uint8_t*)0x7fff001fee4a = 0x47;
    *(uint8_t*)0x7fff001fee49 = 0x65;
    *(uint64_t*)0x7fff001fee48 = v6948;

    // 0x14131a96d: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xf0;
    *(uint64_t*)0x7fff001fee70 = v8054;

    // 0x14131a975: mov qword ptr [rdi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t656;
    *(uint8_t*)0x7fff001fee8e = t657;
    *(uint8_t*)0x7fff001fee8d = t658;
    *(uint8_t*)0x7fff001fee8c = t659;
    *(uint8_t*)0x7fff001fee8b = t660;
    *(uint8_t*)0x7fff001fee8a = t661;
    *(uint8_t*)0x7fff001fee89 = t662;
    *(uint64_t*)0x7fff001fee88 = v8067;

    // 0x14131a980: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t663;
    *(uint8_t*)0x7fff001fee96 = t664;
    *(uint8_t*)0x7fff001fee95 = t665;
    *(uint8_t*)0x7fff001fee94 = t666;
    *(uint8_t*)0x7fff001fee93 = t667;
    *(uint8_t*)0x7fff001fee92 = t668;
    *(uint8_t*)0x7fff001fee91 = t669;
    *(uint64_t*)0x7fff001fee90 = v8080;

    // 0x14131a984: mov qword ptr [rdi + 0x88], r10
    *(uint8_t*)0x7fff001feecf = t670;
    *(uint8_t*)0x7fff001feece = t671;
    *(uint8_t*)0x7fff001feecd = t672;
    *(uint8_t*)0x7fff001feecc = t673;
    *(uint8_t*)0x7fff001feecb = t674;
    *(uint8_t*)0x7fff001feeca = t675;
    *(uint8_t*)0x7fff001feec9 = t676;
    *(uint64_t*)0x7fff001feec8 = v7306;

    // 0x14131a98f: mov qword ptr [rdi + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t677;
    *(uint8_t*)0x7fff001feeee = t678;
    *(uint8_t*)0x7fff001feeed = t679;
    *(uint8_t*)0x7fff001feeec = t680;
    *(uint8_t*)0x7fff001feeeb = t681;
    *(uint8_t*)0x7fff001feeea = t682;
    *(uint8_t*)0x7fff001feee9 = t683;
    *(uint64_t*)0x7fff001feee8 = v8104;

    // 0x14131a99a: mov qword ptr [rdi + 0xd8], rdx
    *(uint8_t*)0x7fff001fef1f = t684;
    *(uint8_t*)0x7fff001fef1e = t685;
    *(uint8_t*)0x7fff001fef1d = t686;
    *(uint8_t*)0x7fff001fef1c = t687;
    *(uint8_t*)0x7fff001fef1b = t688;
    *(uint8_t*)0x7fff001fef1a = t689;
    *(uint8_t*)0x7fff001fef19 = t690;
    *(uint64_t*)0x7fff001fef18 = v8117;

    // 0x14131a9a5: mov qword ptr [rdi + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = t691;
    *(uint8_t*)0x7fff001fef26 = t692;
    *(uint8_t*)0x7fff001fef25 = t693;
    *(uint8_t*)0x7fff001fef24 = t694;
    *(uint8_t*)0x7fff001fef23 = t695;
    *(uint8_t*)0x7fff001fef22 = t696;
    *(uint8_t*)0x7fff001fef21 = t697;
    *(uint64_t*)0x7fff001fef20 = v8130;

    // 0x14131a9ac: mov qword ptr [rdi + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t698;
    *(uint8_t*)0x7fff001fef2e = t699;
    *(uint8_t*)0x7fff001fef2d = t700;
    *(uint8_t*)0x7fff001fef2c = t701;
    *(uint8_t*)0x7fff001fef2b = t702;
    *(uint8_t*)0x7fff001fef2a = t703;
    *(uint8_t*)0x7fff001fef29 = t704;
    *(uint64_t*)0x7fff001fef28 = v7582;

    // 0x14131a9b3: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t705;
    *(uint8_t*)0x7fff001fef36 = t706;
    *(uint8_t*)0x7fff001fef35 = t707;
    *(uint8_t*)0x7fff001fef34 = t708;
    *(uint8_t*)0x7fff001fef33 = t709;
    *(uint8_t*)0x7fff001fef32 = t710;
    *(uint8_t*)0x7fff001fef31 = t711;
    *(uint64_t*)0x7fff001fef30 = v7742;

    // 0x14131a9c1: mov qword ptr [rdi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t712;
    *(uint8_t*)0x7fff001fef3e = t713;
    *(uint8_t*)0x7fff001fef3d = t714;
    *(uint8_t*)0x7fff001fef3c = t715;
    *(uint8_t*)0x7fff001fef3b = t716;
    *(uint8_t*)0x7fff001fef3a = t717;
    *(uint8_t*)0x7fff001fef39 = t718;
    *(uint64_t*)0x7fff001fef38 = v8165;

    // 0x14131a9cc: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t719;
    *(uint8_t*)0x7fff001fef46 = t720;
    *(uint8_t*)0x7fff001fef45 = t721;
    *(uint8_t*)0x7fff001fef44 = t722;
    *(uint8_t*)0x7fff001fef43 = t723;
    *(uint8_t*)0x7fff001fef42 = t724;
    *(uint8_t*)0x7fff001fef41 = t725;
    *(uint64_t*)0x7fff001fef40 = v8178;

    // 0x14131a9d3: mov qword ptr [rdi + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t726;
    *(uint8_t*)0x7fff001fef66 = t727;
    *(uint8_t*)0x7fff001fef65 = t728;
    *(uint8_t*)0x7fff001fef64 = t729;
    *(uint8_t*)0x7fff001fef63 = t730;
    *(uint8_t*)0x7fff001fef62 = t731;
    *(uint8_t*)0x7fff001fef61 = t732;
    *(uint64_t*)0x7fff001fef60 = v7843;

    // 0x14131a9de: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t733;
    *(uint8_t*)0x7fff001fef96 = t734;
    *(uint8_t*)0x7fff001fef95 = t735;
    *(uint8_t*)0x7fff001fef94 = t736;
    *(uint8_t*)0x7fff001fef93 = t737;
    *(uint8_t*)0x7fff001fef92 = t738;
    *(uint8_t*)0x7fff001fef91 = t739;
    *(uint64_t*)0x7fff001fef90 = v8202;

    // 0x14131aa1a: mov qword ptr [rdi + 0x158], r12
    *(uint8_t*)0x7fff001fef9f = t740;
    *(uint8_t*)0x7fff001fef9e = t741;
    *(uint8_t*)0x7fff001fef9d = t742;
    *(uint8_t*)0x7fff001fef9c = t743;
    *(uint8_t*)0x7fff001fef9b = t744;
    *(uint8_t*)0x7fff001fef9a = t745;
    *(uint8_t*)0x7fff001fef99 = t746;
    *(uint64_t*)0x7fff001fef98 = v8305;

    // 0x14131aa4b: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t747;
    *(uint8_t*)0x7fff001fee16 = t748;
    *(uint8_t*)0x7fff001fee15 = t749;
    *(uint8_t*)0x7fff001fee14 = t750;
    *(uint8_t*)0x7fff001fee13 = t751;
    *(uint8_t*)0x7fff001fee12 = t752;
    *(uint8_t*)0x7fff001fee11 = t753;
    *(uint64_t*)0x7fff001fee10 = v8345;

    // 0x14131ab11: mov qword ptr [rdx + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t754;
    *(uint8_t*)0x7fff001fefb6 = t755;
    *(uint8_t*)0x7fff001fefb5 = t756;
    *(uint8_t*)0x7fff001fefb4 = t757;
    *(uint8_t*)0x7fff001fefb3 = t758;
    *(uint8_t*)0x7fff001fefb2 = t759;
    *(uint8_t*)0x7fff001fefb1 = t760;
    *(uint64_t*)0x7fff001fefb0 = v8572;

    // 0x14131ab64: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8667;

    // 0x14131ab7c: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t761;
    *(uint8_t*)0x7fff001fefe6 = t762;
    *(uint8_t*)0x7fff001fefe5 = t763;
    *(uint8_t*)0x7fff001fefe4 = t764;
    *(uint8_t*)0x7fff001fefe3 = t765;
    *(uint8_t*)0x7fff001fefe2 = t766;
    *(uint8_t*)0x7fff001fefe1 = t767;
    *(uint64_t*)0x7fff001fefe0 = v8696;

    // 0x14131abb9: mov qword ptr [rdx + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8751;

    // 0x14046a079: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xa0;
    *(uint64_t*)0x7fff001fee38 = 0x14046a07e;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    *(bytes<0>*)<sym> = t768;

    // 0x14046a086: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xa0;
    *(uint64_t*)0x7fff001feff8 = 0x14046a08a;

    // 0x14010e4f0: push r14
    *(uint8_t*)0x7fff001feff7 = t769;
    *(uint8_t*)0x7fff001feff6 = t770;
    *(uint8_t*)0x7fff001feff5 = t771;
    *(uint8_t*)0x7fff001feff4 = t772;
    *(uint8_t*)0x7fff001feff3 = t773;
    *(uint8_t*)0x7fff001feff2 = t774;
    *(uint8_t*)0x7fff001feff1 = t775;
    *(uint64_t*)0x7fff001feff0 = v8970;

    // 0x14010e4f2: push rsi
    *(uint8_t*)0x7fff001fefef = t776;
    *(uint8_t*)0x7fff001fefee = t777;
    *(uint8_t*)0x7fff001fefed = t778;
    *(uint8_t*)0x7fff001fefec = t779;
    *(uint8_t*)0x7fff001fefeb = t780;
    *(uint8_t*)0x7fff001fefea = t781;
    *(uint8_t*)0x7fff001fefe9 = t782;
    *(uint64_t*)0x7fff001fefe8 = v8978;

    // 0x14010e4f3: push rdi
    *(uint8_t*)0x7fff001fefe7 = t783;
    *(uint8_t*)0x7fff001fefe6 = t784;
    *(uint8_t*)0x7fff001fefe5 = t785;
    *(uint8_t*)0x7fff001fefe4 = t786;
    *(uint8_t*)0x7fff001fefe3 = t787;
    *(uint8_t*)0x7fff001fefe2 = t788;
    *(uint8_t*)0x7fff001fefe1 = t789;
    *(uint64_t*)0x7fff001fefe0 = v9011;

    // 0x14010e4f4: push rbx
    *(uint8_t*)0x7fff001fefdf = t790;
    *(uint8_t*)0x7fff001fefde = t791;
    *(uint8_t*)0x7fff001fefdd = t792;
    *(uint8_t*)0x7fff001fefdc = t793;
    *(uint8_t*)0x7fff001fefdb = t794;
    *(uint8_t*)0x7fff001fefda = t795;
    *(uint8_t*)0x7fff001fefd9 = t796;
    *(uint64_t*)0x7fff001fefd8 = v9009;

    // 0x14010e535: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff04f = 0x4c;
    *(uint8_t*)0x7fff001ff04e = 0xe9;
    *(uint8_t*)0x7fff001ff04d = 0xba;
    *(uint8_t*)0x7fff001ff04c = 0x25;
    *(uint8_t*)0x7fff001ff04b = 0xcc;
    *(uint8_t*)0x7fff001ff04a = 0x47;
    *(uint8_t*)0x7fff001ff049 = 0x65;
    *(uint64_t*)0x7fff001ff048 = v9095;

    // 0x14010e570: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x10;
    *(uint8_t*)0x7fff001fefa9 = 0xe5;
    *(uint64_t*)0x7fff001fefa8 = 0x14010e572;

    // 0x6500d427427cd6e8: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t797;
    *(uint8_t*)0x6500d427427cd6e8 = t797;

    // 0x6500d427427cd6ea: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t798;
    *(uint8_t*)0x6500d427427cd6e8 = t798;

    // 0x6500d427427cd6ec: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t799;
    *(uint8_t*)0x6500d427427cd6e8 = t799;

    // 0x6500d427427cd6ee: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t800;
    *(uint8_t*)0x6500d427427cd6e8 = t800;

    // 0x6500d427427cd6f0: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t801;
    *(uint8_t*)0x6500d427427cd6e8 = t801;

    // 0x6500d427427cd6f2: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t802;
    *(uint8_t*)0x6500d427427cd6e8 = t802;

    // 0x6500d427427cd6f4: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t803;
    *(uint8_t*)0x6500d427427cd6e8 = t803;

    // 0x6500d427427cd6f6: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t804;
    *(uint8_t*)0x6500d427427cd6e8 = t804;

    // 0x6500d427427cd6f8: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t805;
    *(uint8_t*)0x6500d427427cd6e8 = t805;

    // 0x6500d427427cd6fa: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t806;
    *(uint8_t*)0x6500d427427cd6e8 = t806;

    // 0x6500d427427cd6fc: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t807;
    *(uint8_t*)0x6500d427427cd6e8 = t807;

    // 0x6500d427427cd6fe: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t808;
    *(uint8_t*)0x6500d427427cd6e8 = t808;

    // 0x6500d427427cd700: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t809;
    *(uint8_t*)0x6500d427427cd6e8 = t809;

    // 0x6500d427427cd702: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t810;
    *(uint8_t*)0x6500d427427cd6e8 = t810;

    // 0x6500d427427cd704: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t811;
    *(uint8_t*)0x6500d427427cd6e8 = t811;

    // 0x6500d427427cd706: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t812;
    *(uint8_t*)0x6500d427427cd6e8 = t812;

    // 0x6500d427427cd708: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t813;
    *(uint8_t*)0x6500d427427cd6e8 = t813;

    // 0x6500d427427cd70a: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t814;
    *(uint8_t*)0x6500d427427cd6e8 = t814;

    // 0x6500d427427cd70c: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t815;
    *(uint8_t*)0x6500d427427cd6e8 = t815;

    // 0x6500d427427cd70e: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t816;
    *(uint8_t*)0x6500d427427cd6e8 = t816;

    // 0x6500d427427cd710: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t817;
    *(uint8_t*)0x6500d427427cd6e8 = t817;

    // 0x6500d427427cd712: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t818;
    *(uint8_t*)0x6500d427427cd6e8 = t818;

    // 0x6500d427427cd714: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t819;
    *(uint8_t*)0x6500d427427cd6e8 = t819;

    // 0x6500d427427cd716: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t820;
    *(uint8_t*)0x6500d427427cd6e8 = t820;

    // 0x6500d427427cd718: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t821;
    *(uint8_t*)0x6500d427427cd6e8 = t821;

    // 0x6500d427427cd71a: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t822;
    *(uint8_t*)0x6500d427427cd6e8 = t822;

    // 0x6500d427427cd71c: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t823;
    *(uint8_t*)0x6500d427427cd6e8 = t823;

    // 0x6500d427427cd71e: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t824;
    *(uint8_t*)0x6500d427427cd6e8 = t824;

    // 0x6500d427427cd720: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t825;
    *(uint8_t*)0x6500d427427cd6e8 = t825;

    // 0x6500d427427cd722: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t826;
    *(uint8_t*)0x6500d427427cd6e8 = t826;

    // 0x6500d427427cd724: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t827;
    *(uint8_t*)0x6500d427427cd6e8 = t827;

    // 0x6500d427427cd726: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t828;
    *(uint8_t*)0x6500d427427cd6e8 = t828;

    // 0x6500d427427cd728: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t829;
    *(uint8_t*)0x6500d427427cd6e8 = t829;

    // 0x6500d427427cd72a: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t830;
    *(uint8_t*)0x6500d427427cd6e8 = t830;

    // 0x6500d427427cd72c: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t831;
    *(uint8_t*)0x6500d427427cd6e8 = t831;

    // 0x6500d427427cd72e: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t832;
    *(uint8_t*)0x6500d427427cd6e8 = t832;

    // 0x6500d427427cd730: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t833;
    *(uint8_t*)0x6500d427427cd6e8 = t833;

    // 0x6500d427427cd732: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t834;
    *(uint8_t*)0x6500d427427cd6e8 = t834;

    // 0x6500d427427cd734: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t835;
    *(uint8_t*)0x6500d427427cd6e8 = t835;

    // 0x6500d427427cd736: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t836;
    *(uint8_t*)0x6500d427427cd6e8 = t836;

    // 0x6500d427427cd738: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t837;
    *(uint8_t*)0x6500d427427cd6e8 = t837;

    // 0x6500d427427cd73a: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t838;
    *(uint8_t*)0x6500d427427cd6e8 = t838;

    // 0x6500d427427cd73c: add byte ptr [rax], al
    *(uint8_t*)0x6500d427427cd6e8 = t839;
    *(uint8_t*)0x6500d427427cd6e8 = t839;
```
