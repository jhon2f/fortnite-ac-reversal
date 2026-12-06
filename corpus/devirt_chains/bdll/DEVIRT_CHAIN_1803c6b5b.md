# Devirtualized pseudocode — chain bdll_1803c6b5b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c6b5b` |
| seed | `0xa960cdb8621f75d0` |
| insns_emulated | `4000` |
| expected_insns | `1008` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a634b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2057 |
| raw mem_writes | 5985 |
| stmts after lifting | 8042 |
| constant-only writes before fold | 6461 |
| constant-only writes after fold  | 6461 |
| byte-stores coalesced | 262 |
| stmts killed by DCE | 5663 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff0c0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a634d
```

## CSE common sub-expressions

```
    t1 = (v3728 * v3574)
    t2 = (v3730 * v3747)
    t3 = (v3749 + v3753)
    t4 = (v3749 + v3604)
    t5 = (v3761 - v3757)
    t6 = (v3757 + v3743)
    t7 = zext<?>(v3791)
    t8 = zext<?>(v3794)
    t9 = zext<?>(v3809)
   t10 = zext<?>(v3812)
   t11 = (v3820 >> 0x1b)
   t12 = zext<?>(v3842)
   t13 = zext<?>(v3845)
   t14 = concat(0x0, ((v3869 == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v3877)
   t16 = (v3880 << 0x1b)
   t17 = (v3813 | v3882)
   t18 = (v3822 >> 0x36)
   t19 = concat(0x0, ((v3915 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3919)
   t21 = zext<?>(v3927)
   t22 = (v3928 << 0x36)
   t23 = (v3889 & v3945)
   t24 = (v3947 | v3938)
   t25 = (v3961 - v3954)
   t26 = (v3975 - v3954)
   t27 = (v3954 + v3971)
   t28 = (v3977 - v3971)
   t29 = zext<?>(v4102)
   t30 = zext<?>(v4107)
   t31 = concat(0x0, ((v4124 == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v4132)
   t33 = (v4135 << 0x1b)
   t34 = (v4108 | v4137)
   t35 = concat(0x0, ((v4163 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v4167)
   t37 = zext<?>(v4175)
   t38 = (v4176 << 0x36)
   t39 = (v4144 & v4193)
   t40 = (v4195 | v4186)
   t41 = (v4209 - v4202)
   t42 = (v4223 - v4202)
   t43 = (v4202 + v4219)
   t44 = (v4225 - v4219)
   t45 = zext<?>(v4422)
   t46 = zext<?>(v4427)
   t47 = zext<?>(v4443)
   t48 = zext<?>(v4446)
   t49 = (v4447 << 0x1b)
   t50 = (v4428 | v4457)
   t51 = zext<?>(v4471)
   t52 = zext<?>(v4489)
   t53 = concat(extract<63:16>(v4490), (extract<15:0>(v4487) + zext<?>(v4481)))
   t54 = zext<?>(v4501)
   t55 = (v4502 << 0x36)
   t56 = (v4464 & v4511)
   t57 = (v4513 | v4504)
   t58 = (v4527 - v4520)
   t59 = (v4543 - v4520)
   t60 = (v4537 + v4520)
   t61 = (v4545 - v4537)
   t62 = zext<?>(v4611)
   t63 = zext<?>(v4616)
   t64 = concat(0x0, ((v4633 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4641)
   t66 = (v4650 << 0x1b)
   t67 = (v4617 | v4652)
   t68 = concat(0x0, ((v4678 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4682)
   t70 = zext<?>(v4690)
   t71 = (v4659 & v4511)
   t72 = (v4691 << 0x36)
   t73 = (v4699 | v4706)
   t74 = (v4720 - v4713)
   t75 = (v4736 - v4713)
   t76 = (v4738 - v4730)
   t77 = (v4730 + v4713)
   t78 = (v4713 - v4849)
   t79 = (v4857 + v4730)
   t80 = (v4922 ^ v4920)
   t81 = (v4926 * v4920)
   t82 = (v4937 >> 0x3c)
   t83 = (v4946 >> 0x20)
   t84 = (v4948 >> (zext<64>(extract<7:0>(v4939)) & 0x3f))
   t85 = (v4955 ^ v4933)
   t86 = (v4985 * v4920)
   t87 = (v4924 ^ v4996)
   t88 = (v5000 * v4996)
   t89 = (v5011 >> 0x3c)
   t90 = (v5020 >> 0x20)
   t91 = (v5022 >> (zext<64>(extract<7:0>(v5013)) & 0x3f))
   t92 = (v5029 ^ v5007)
   t93 = (v5036 * v4996)
   t94 = (v4992 ^ v5043)
   t95 = (v5056 ^ v5054)
   t96 = (v5058 * v5054)
   t97 = (v5069 >> 0x3c)
   t98 = (v5078 >> 0x20)
   t99 = (v5080 >> (zext<64>(extract<7:0>(v5071)) & 0x3f))
  t100 = (v5094 + v5047)
  t101 = (v5087 ^ v5065)
  t102 = (v5104 * v5054)
  t103 = (v5111 ^ v5043)
  t104 = (v5124 ^ v5122)
  t105 = (v5126 * v5122)
  t106 = (v5137 >> 0x3c)
  t107 = (v5146 >> 0x20)
  t108 = (v5148 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
  t109 = (v5162 ^ v5115)
  t110 = (v5155 ^ v5133)
  t111 = (v5171 * v5122)
  t112 = (v5178 ^ v5043)
  t113 = (v5189 ^ v5182)
  t114 = (v5191 | v5164)
  t115 = concat(0x0, ((v5222 == 1) ? 0x1 : 0x0))
  t116 = (v5228 ^ v5226)
  t117 = (v5230 * v5226)
  t118 = (v5241 >> 0x3c)
  t119 = (v5250 >> 0x20)
  t120 = (v5252 >> (zext<64>(extract<7:0>(v5243)) & 0x3f))
  t121 = (v5259 ^ v5237)
  t122 = (v5266 * v5226)
  t123 = (v5273 ^ v5043)
  t124 = concat(0x0, ((v5299 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v5303)
  t126 = (v5304 * v5096)
  t127 = (v5541 - v5353)
  t128 = (v5543 + 0x49861)
  t129 = (v5749 + v5353)
  t130 = (v5353 + v5559)
  t131 = (v5778 - v5770)
  t132 = (v5788 + v5780)
  t133 = (v5802 ^ v5798)
  t134 = (v5804 * v5798)
  t135 = (v5815 >> 0x3c)
  t136 = (v5824 >> 0x20)
  t137 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t138 = (v5833 ^ v5811)
  t139 = (v5849 ^ v5847)
  t140 = (v5851 * v5847)
  t141 = (v5862 >> 0x3c)
  t142 = (v5871 >> 0x20)
  t143 = (v5873 >> (zext<64>(extract<7:0>(v5864)) & 0x3f))
  t144 = (v5840 * v5798)
  t145 = (v5880 ^ v5858)
  t146 = (v5891 * v5847)
  t147 = (v5887 ^ v5898)
  t148 = (v5911 ^ v5909)
  t149 = (v5913 * v5909)
  t150 = (v5924 >> 0x3c)
  t151 = (v5933 >> 0x20)
  t152 = (v5935 >> (zext<64>(extract<7:0>(v5926)) & 0x3f))
  t153 = (v5949 ^ v5902)
  t154 = (v5942 ^ v5920)
  t155 = (v5958 * v5909)
  t156 = (v5965 ^ v5898)
  t157 = (v5976 ^ v5969)
  t158 = (v5978 | v5951)
  t159 = (v6007 ^ v6005)
  t160 = (v6009 * v6005)
  t161 = (v6020 >> 0x3c)
  t162 = (v6029 >> 0x20)
  t163 = (v6031 >> (zext<64>(extract<7:0>(v6022)) & 0x3f))
  t164 = (v6038 ^ v6016)
  t165 = (v6045 * v6005)
  t166 = (v6052 ^ v5898)
  t167 = (v6095 - v6087)
  t168 = (v6124 ^ v6056)
  t169 = concat(0x0, ((v6138 == 1) ? 0x1 : 0x0))
  t170 = (v6133 | v5992)
  t171 = concat(0x0, ((v6154 == 0) ? 0x1 : 0x0))
  t172 = (v6263 - v6087)
  t173 = (v6298 ^ v6294)
  t174 = (v6300 * v6294)
  t175 = (v6311 >> 0x3c)
  t176 = (v6320 >> 0x20)
  t177 = (v6322 >> (zext<64>(extract<7:0>(v6313)) & 0x3f))
  t178 = (v6336 + v6286)
  t179 = (v6371 - v6363)
  t180 = (v6329 ^ v6307)
  t181 = (v6381 * v6294)
  t182 = (v6394 ^ v6392)
  t183 = (v6396 * v6392)
  t184 = (v6407 >> 0x3c)
  t185 = (v6416 >> 0x20)
  t186 = (v6418 >> (zext<64>(extract<7:0>(v6409)) & 0x3f))
  t187 = (v6425 ^ v6403)
  t188 = (v6432 * v6392)
  t189 = (v6439 ^ v6388)
  t190 = (v6452 ^ v6450)
  t191 = (v6454 * v6450)
  t192 = (v6465 >> 0x3c)
  t193 = (v6474 >> 0x20)
  t194 = (v6476 >> (zext<64>(extract<7:0>(v6467)) & 0x3f))
  t195 = (v6490 ^ v6443)
  t196 = (v6483 ^ v6461)
  t197 = (v6499 * v6450)
  t198 = (v6506 ^ v6388)
  t199 = (v6517 ^ v6510)
  t200 = (v6519 | v6492)
  t201 = concat(0x0, ((v6559 == 1) ? 0x1 : 0x0))
  t202 = (v6565 ^ v6563)
  t203 = (v6567 * v6563)
  t204 = (v6578 >> 0x3c)
  t205 = (v6587 >> 0x20)
  t206 = (v6589 >> (zext<64>(extract<7:0>(v6580)) & 0x3f))
  t207 = (v6596 ^ v6574)
  t208 = (v6625 * v6563)
  t209 = (v6632 ^ v6388)
  t210 = concat(0x0, ((v6658 == 1) ? 0x1 : 0x0))
  t211 = (v6666 ^ v6664)
  t212 = (v6668 * v6664)
  t213 = (v6679 >> 0x3c)
  t214 = (v6688 >> 0x20)
  t215 = (v6690 >> (zext<64>(extract<7:0>(v6681)) & 0x3f))
  t216 = (v6697 ^ v6675)
  t217 = (v6713 * v6664)
  t218 = (v6720 ^ v6388)
  t219 = (v6731 - v6087)
  t220 = (v6765 + v6757)
  t221 = (v5559 + v5751)
  t222 = (v6807 + v6799)
  t223 = (v6857 - v6855)
  t224 = (v6859 - v6848)
  t225 = (v6877 + v6875)
  t226 = (v7089 - v7091)
  t227 = (v7114 - v7091)
  t228 = (v7191 - v7031)
  t229 = (v7207 - v7031)
  t230 = concat(0x0, ((v7335 == 1) ? 0x1 : 0x0))
  t231 = zext<?>(v7339)
  t232 = zext<?>(v7342)
  t233 = zext<?>(v7350)
  t234 = zext<?>(v7385)
  t235 = zext<?>(v7393)
  t236 = (v7410 * v7205)
  t237 = (v7417 * v7401)
  t238 = (v7421 + v3743)
  t239 = (v7523 + v6724)
  t240 = (v7605 + v7597)
  t241 = (v7676 + v5751)
  t242 = (v7871 + v6823)
  t243 = (v9413 + v9700)
  t244 = (v13099 + v13089)
  t245 = (v13091 - v13117)
  t246 = (v13129 - v13117)
  t247 = (v13109 - v13117)
  t248 = (v13117 + v9680)
  t249 = (v12816 - v13147)
  t250 = (v13164 + v13157)
  t251 = (v13200 - v13196)
  t252 = (v13222 - v13196)
  t253 = (v13248 + v13240)
  t254 = (v13258 + v13238)
  t255 = (v13282 + v13274)
  t256 = (v13284 + v13292)
  t257 = (v13315 - v12923)
  t258 = (v13317 - v13381)
  t259 = (v13498 - v13496)
  t260 = (v13551 - v13496)
  t261 = (v13496 + v13535)
  t262 = (v13558 - v13535)
  t263 = (v13582 + v13566)
  t264 = (v14633 | v14446)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2050)
  t273 = extract<55:48>(v2050)
  t274 = extract<47:40>(v2050)
  t275 = extract<39:32>(v2050)
  t276 = extract<31:24>(v2050)
  t277 = extract<23:16>(v2050)
  t278 = extract<15:8>(v2050)
  t279 = extract<63:56>(v2056)
  t280 = extract<55:48>(v2056)
  t281 = extract<47:40>(v2056)
  t282 = extract<39:32>(v2056)
  t283 = extract<31:24>(v2056)
  t284 = extract<23:16>(v2056)
  t285 = extract<15:8>(v2056)
  t286 = extract<63:56>(v2048)
  t287 = extract<55:48>(v2048)
  t288 = extract<47:40>(v2048)
  t289 = extract<39:32>(v2048)
  t290 = extract<31:24>(v2048)
  t291 = extract<23:16>(v2048)
  t292 = extract<15:8>(v2048)
  t293 = extract<63:56>(v2049)
  t294 = extract<55:48>(v2049)
  t295 = extract<47:40>(v2049)
  t296 = extract<39:32>(v2049)
  t297 = extract<31:24>(v2049)
  t298 = extract<23:16>(v2049)
  t299 = extract<15:8>(v2049)
  t300 = extract<63:56>(v2055)
  t301 = extract<55:48>(v2055)
  t302 = extract<47:40>(v2055)
  t303 = extract<39:32>(v2055)
  t304 = extract<31:24>(v2055)
  t305 = extract<23:16>(v2055)
  t306 = extract<15:8>(v2055)
  t307 = extract<63:56>(v2054)
  t308 = extract<55:48>(v2054)
  t309 = extract<47:40>(v2054)
  t310 = extract<39:32>(v2054)
  t311 = extract<31:24>(v2054)
  t312 = extract<23:16>(v2054)
  t313 = extract<15:8>(v2054)
  t314 = extract<63:56>(v2051)
  t315 = extract<55:48>(v2051)
  t316 = extract<47:40>(v2051)
  t317 = extract<39:32>(v2051)
  t318 = extract<31:24>(v2051)
  t319 = extract<23:16>(v2051)
  t320 = extract<15:8>(v2051)
  t321 = extract<63:56>(v2247)
  t322 = extract<55:48>(v2247)
  t323 = extract<47:40>(v2247)
  t324 = extract<39:32>(v2247)
  t325 = extract<31:24>(v2247)
  t326 = extract<23:16>(v2247)
  t327 = extract<15:8>(v2247)
  t328 = extract<63:56>(v2058)
  t329 = extract<55:48>(v2058)
  t330 = extract<47:40>(v2058)
  t331 = extract<39:32>(v2058)
  t332 = extract<31:24>(v2058)
  t333 = extract<23:16>(v2058)
  t334 = extract<15:8>(v2058)
  t335 = extract<63:56>(v2053)
  t336 = extract<55:48>(v2053)
  t337 = extract<47:40>(v2053)
  t338 = extract<39:32>(v2053)
  t339 = extract<31:24>(v2053)
  t340 = extract<23:16>(v2053)
  t341 = extract<15:8>(v2053)
  t342 = extract<63:56>(v2057)
  t343 = extract<55:48>(v2057)
  t344 = extract<47:40>(v2057)
  t345 = extract<39:32>(v2057)
  t346 = extract<31:24>(v2057)
  t347 = extract<23:16>(v2057)
  t348 = extract<15:8>(v2057)
  t349 = extract<63:56>(v3457)
  t350 = extract<55:48>(v3457)
  t351 = extract<47:40>(v3457)
  t352 = extract<39:32>(v3457)
  t353 = extract<31:24>(v3457)
  t354 = extract<23:16>(v3457)
  t355 = extract<15:8>(v3457)
  t356 = extract<63:56>(v3470)
  t357 = extract<55:48>(v3470)
  t358 = extract<47:40>(v3470)
  t359 = extract<39:32>(v3470)
  t360 = extract<31:24>(v3470)
  t361 = extract<23:16>(v3470)
  t362 = extract<15:8>(v3470)
  t363 = extract<63:56>(v3496)
  t364 = extract<55:48>(v3496)
  t365 = extract<47:40>(v3496)
  t366 = extract<39:32>(v3496)
  t367 = extract<31:24>(v3496)
  t368 = extract<23:16>(v3496)
  t369 = extract<15:8>(v3496)
  t370 = extract<63:56>(v3509)
  t371 = extract<55:48>(v3509)
  t372 = extract<47:40>(v3509)
  t373 = extract<39:32>(v3509)
  t374 = extract<31:24>(v3509)
  t375 = extract<23:16>(v3509)
  t376 = extract<15:8>(v3509)
  t377 = extract<63:56>(v3522)
  t378 = extract<55:48>(v3522)
  t379 = extract<47:40>(v3522)
  t380 = extract<39:32>(v3522)
  t381 = extract<31:24>(v3522)
  t382 = extract<23:16>(v3522)
  t383 = extract<15:8>(v3522)
  t384 = extract<63:56>(v3535)
  t385 = extract<55:48>(v3535)
  t386 = extract<47:40>(v3535)
  t387 = extract<39:32>(v3535)
  t388 = extract<31:24>(v3535)
  t389 = extract<23:16>(v3535)
  t390 = extract<15:8>(v3535)
  t391 = extract<63:56>(v3548)
  t392 = extract<55:48>(v3548)
  t393 = extract<47:40>(v3548)
  t394 = extract<39:32>(v3548)
  t395 = extract<31:24>(v3548)
  t396 = extract<23:16>(v3548)
  t397 = extract<15:8>(v3548)
  t398 = extract<63:56>(v3561)
  t399 = extract<55:48>(v3561)
  t400 = extract<47:40>(v3561)
  t401 = extract<39:32>(v3561)
  t402 = extract<31:24>(v3561)
  t403 = extract<23:16>(v3561)
  t404 = extract<15:8>(v3561)
  t405 = extract<63:56>(v3574)
  t406 = extract<55:48>(v3574)
  t407 = extract<47:40>(v3574)
  t408 = extract<39:32>(v3574)
  t409 = extract<31:24>(v3574)
  t410 = extract<23:16>(v3574)
  t411 = extract<15:8>(v3574)
  t412 = extract<31:0>(v3743)
  t413 = (v3791 & 0x7ffffff)
  t414 = extract<31:24>(v3794)
  t415 = extract<23:16>(v3794)
  t416 = extract<15:8>(v3794)
  t417 = extract<31:0>((0x10 + v3743))
  t418 = (v3809 & 0x7ffffff)
  t419 = extract<63:56>(v3743)
  t420 = extract<55:48>(v3743)
  t421 = extract<47:40>(v3743)
  t422 = extract<39:32>(v3743)
  t423 = extract<31:24>(v3743)
  t424 = extract<23:16>(v3743)
  t425 = extract<15:8>(v3743)
  t426 = extract<31:0>(v3835)
  t427 = (v3842 & 0x7ffffff)
  t428 = extract<31:24>(v3845)
  t429 = extract<23:16>(v3845)
  t430 = extract<15:8>(v3845)
  t431 = (v3812 - 0x10)
  t432 = extract<31:0>((v3875 + v3835))
  t433 = (v3877 & 0x7ffffff)
  t434 = (extract<31:0>(v3917) & extract<31:0>(v3875))
  t435 = (v3919 + extract<31:0>(v3896))
  t436 = extract<63:56>(v4087)
  t437 = extract<55:48>(v4087)
  t438 = extract<47:40>(v4087)
  t439 = extract<39:32>(v4087)
  t440 = extract<31:24>(v4087)
  t441 = extract<23:16>(v4087)
  t442 = extract<15:8>(v4087)
  t443 = extract<31:0>((0x18 + v4100))
  t444 = (v4102 & 0x7ffffff)
  t445 = (v4107 - 0x18)
  t446 = extract<31:0>((v4130 + v3835))
  t447 = (v4132 & 0x7ffffff)
  t448 = (extract<31:0>(v4165) & extract<31:0>(v4130))
  t449 = (v4167 + extract<31:0>(v3936))
  t450 = extract<31:0>((0x20 + v4100))
  t451 = (v4422 & 0x7ffffff)
  t452 = (v4427 - v3794)
  t453 = (v4443 + zext<?>(v4437))
  t454 = (v4446 & 0x7ffffff)
  t455 = (v4471 - v3845)
  t456 = extract<31:0>(v4487)
  t457 = (extract<15:0>(v4487) + zext<?>(v4481))
  t458 = zext<?>(v4500)
  t459 = extract<31:0>((0x30 + v4100))
  t460 = (v4611 & 0x7ffffff)
  t461 = (v4616 - 0x30)
  t462 = (extract<31:0>(v3835) + extract<31:0>(v4639))
  t463 = (v4641 & 0x7ffffff)
  t464 = (extract<31:0>(v4680) & extract<31:0>(v4639))
  t465 = (v4682 + extract<31:0>(v4487))
  t466 = (v5277 - v5284)
  t467 = (extract<31:0>(v5301) & extract<31:0>(v5224))
  t468 = extract<63:56>(v5751)
  t469 = extract<55:48>(v5751)
  t470 = extract<47:40>(v5751)
  t471 = extract<39:32>(v5751)
  t472 = extract<31:24>(v5751)
  t473 = extract<23:16>(v5751)
  t474 = extract<15:8>(v5751)
  t475 = extract<63:56>(v5985)
  t476 = extract<55:48>(v5985)
  t477 = extract<47:40>(v5985)
  t478 = extract<39:32>(v5985)
  t479 = extract<31:24>(v5985)
  t480 = extract<23:16>(v5985)
  t481 = extract<15:8>(v5985)
  t482 = ((v6138 == 1) ? 0x1 : 0x0)
  t483 = extract<31:0>(v6140)
  t484 = (v6636 - v6643)
  t485 = extract<63:56>(v6823)
  t486 = extract<55:48>(v6823)
  t487 = extract<47:40>(v6823)
  t488 = extract<39:32>(v6823)
  t489 = extract<31:24>(v6823)
  t490 = extract<23:16>(v6823)
  t491 = extract<15:8>(v6823)
  t492 = extract<63:56>(v6831)
  t493 = extract<55:48>(v6831)
  t494 = extract<47:40>(v6831)
  t495 = extract<39:32>(v6831)
  t496 = extract<31:24>(v6831)
  t497 = extract<23:16>(v6831)
  t498 = extract<15:8>(v6831)
  t499 = extract<63:56>(v7172)
  t500 = extract<55:48>(v7172)
  t501 = extract<47:40>(v7172)
  t502 = extract<39:32>(v7172)
  t503 = extract<31:24>(v7172)
  t504 = extract<23:16>(v7172)
  t505 = extract<15:8>(v7172)
  t506 = (v7339 & extract<31:0>(v7337))
  t507 = (0x1 | v7342)
  t508 = (0x49 & v7350)
  t509 = (v7385 & 0x1)
  t510 = extract<63:56>(v7425)
  t511 = extract<55:48>(v7425)
  t512 = extract<47:40>(v7425)
  t513 = extract<39:32>(v7425)
  t514 = extract<31:24>(v7425)
  t515 = extract<23:16>(v7425)
  t516 = extract<15:8>(v7425)
  t517 = extract<63:56>(v7684)
  t518 = extract<55:48>(v7684)
  t519 = extract<47:40>(v7684)
  t520 = extract<39:32>(v7684)
  t521 = extract<31:24>(v7684)
  t522 = extract<23:16>(v7684)
  t523 = extract<15:8>(v7684)
  t524 = extract<63:56>(v7935)
  t525 = extract<55:48>(v7935)
  t526 = extract<47:40>(v7935)
  t527 = extract<39:32>(v7935)
  t528 = extract<31:24>(v7935)
  t529 = extract<23:16>(v7935)
  t530 = extract<15:8>(v7935)
  t531 = extract<63:56>(v7939)
  t532 = extract<55:48>(v7939)
  t533 = extract<47:40>(v7939)
  t534 = extract<39:32>(v7939)
  t535 = extract<31:24>(v7939)
  t536 = extract<23:16>(v7939)
  t537 = extract<15:8>(v7939)
  t538 = extract<63:56>(v7955)
  t539 = extract<55:48>(v7955)
  t540 = extract<47:40>(v7955)
  t541 = extract<39:32>(v7955)
  t542 = extract<31:24>(v7955)
  t543 = extract<23:16>(v7955)
  t544 = extract<15:8>(v7955)
  t545 = extract<63:56>(v7947)
  t546 = extract<55:48>(v7947)
  t547 = extract<47:40>(v7947)
  t548 = extract<39:32>(v7947)
  t549 = extract<31:24>(v7947)
  t550 = extract<23:16>(v7947)
  t551 = extract<15:8>(v7947)
  t552 = extract<63:56>(v8288)
  t553 = extract<55:48>(v8288)
  t554 = extract<47:40>(v8288)
  t555 = extract<39:32>(v8288)
  t556 = extract<31:24>(v8288)
  t557 = extract<23:16>(v8288)
  t558 = extract<15:8>(v8288)
  t559 = extract<63:56>(v8233)
  t560 = extract<55:48>(v8233)
  t561 = extract<47:40>(v8233)
  t562 = extract<39:32>(v8233)
  t563 = extract<31:24>(v8233)
  t564 = extract<23:16>(v8233)
  t565 = extract<15:8>(v8233)
  t566 = extract<63:56>(v8303)
  t567 = extract<55:48>(v8303)
  t568 = extract<47:40>(v8303)
  t569 = extract<39:32>(v8303)
  t570 = extract<31:24>(v8303)
  t571 = extract<23:16>(v8303)
  t572 = extract<15:8>(v8303)
  t573 = extract<63:56>(v8300)
  t574 = extract<55:48>(v8300)
  t575 = extract<47:40>(v8300)
  t576 = extract<39:32>(v8300)
  t577 = extract<31:24>(v8300)
  t578 = extract<23:16>(v8300)
  t579 = extract<15:8>(v8300)
  t580 = extract<63:56>(v8495)
  t581 = extract<55:48>(v8495)
  t582 = extract<47:40>(v8495)
  t583 = extract<39:32>(v8495)
  t584 = extract<31:24>(v8495)
  t585 = extract<23:16>(v8495)
  t586 = extract<15:8>(v8495)
  t587 = extract<63:56>(v8294)
  t588 = extract<55:48>(v8294)
  t589 = extract<47:40>(v8294)
  t590 = extract<39:32>(v8294)
  t591 = extract<31:24>(v8294)
  t592 = extract<23:16>(v8294)
  t593 = extract<15:8>(v8294)
  t594 = extract<63:56>(v7959)
  t595 = extract<55:48>(v7959)
  t596 = extract<47:40>(v7959)
  t597 = extract<39:32>(v7959)
  t598 = extract<31:24>(v7959)
  t599 = extract<23:16>(v7959)
  t600 = extract<15:8>(v7959)
  t601 = extract<63:56>(v7969)
  t602 = extract<55:48>(v7969)
  t603 = extract<47:40>(v7969)
  t604 = extract<39:32>(v7969)
  t605 = extract<31:24>(v7969)
  t606 = extract<23:16>(v7969)
  t607 = extract<15:8>(v7969)
  t608 = extract<63:56>(v9335)
  t609 = extract<55:48>(v9335)
  t610 = extract<47:40>(v9335)
  t611 = extract<39:32>(v9335)
  t612 = extract<31:24>(v9335)
  t613 = extract<23:16>(v9335)
  t614 = extract<15:8>(v9335)
  t615 = extract<63:56>(v9348)
  t616 = extract<55:48>(v9348)
  t617 = extract<47:40>(v9348)
  t618 = extract<39:32>(v9348)
  t619 = extract<31:24>(v9348)
  t620 = extract<23:16>(v9348)
  t621 = extract<15:8>(v9348)
  t622 = extract<63:56>(v9719)
  t623 = extract<55:48>(v9719)
  t624 = extract<47:40>(v9719)
  t625 = extract<39:32>(v9719)
  t626 = extract<31:24>(v9719)
  t627 = extract<23:16>(v9719)
  t628 = extract<15:8>(v9719)
  t629 = extract<63:56>(v13296)
  t630 = extract<55:48>(v13296)
  t631 = extract<47:40>(v13296)
  t632 = extract<39:32>(v13296)
  t633 = extract<31:24>(v13296)
  t634 = extract<23:16>(v13296)
  t635 = extract<15:8>(v13296)
  t636 = extract<63:56>(v13586)
  t637 = extract<55:48>(v13586)
  t638 = extract<47:40>(v13586)
  t639 = extract<39:32>(v13586)
  t640 = extract<31:24>(v13586)
  t641 = extract<23:16>(v13586)
  t642 = extract<15:8>(v13586)
  t643 = extract<63:56>(v14440)
  t644 = extract<55:48>(v14440)
  t645 = extract<47:40>(v14440)
  t646 = extract<39:32>(v14440)
  t647 = extract<31:24>(v14440)
  t648 = extract<23:16>(v14440)
  t649 = extract<15:8>(v14440)
  t650 = extract<63:56>(v14444)
  t651 = extract<55:48>(v14444)
  t652 = extract<47:40>(v14444)
  t653 = extract<39:32>(v14444)
  t654 = extract<31:24>(v14444)
  t655 = extract<23:16>(v14444)
  t656 = extract<15:8>(v14444)
  t657 = extract<63:56>(v14460)
  t658 = extract<55:48>(v14460)
  t659 = extract<47:40>(v14460)
  t660 = extract<39:32>(v14460)
  t661 = extract<31:24>(v14460)
  t662 = extract<23:16>(v14460)
  t663 = extract<15:8>(v14460)
  t664 = extract<63:56>(v14474)
  t665 = extract<55:48>(v14474)
  t666 = extract<47:40>(v14474)
  t667 = extract<39:32>(v14474)
  t668 = extract<31:24>(v14474)
  t669 = extract<23:16>(v14474)
  t670 = extract<15:8>(v14474)
  t671 = extract<63:56>(v14452)
  t672 = extract<55:48>(v14452)
  t673 = extract<47:40>(v14452)
  t674 = extract<39:32>(v14452)
  t675 = extract<31:24>(v14452)
  t676 = extract<23:16>(v14452)
  t677 = extract<15:8>(v14452)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180218123: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1805178ac: mov rbp, rsp
    rbp = v2770;

    // 0x1805178b6: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1805178be: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180517921: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180517984: mov rdi, r15
    rdi = v2982;

    // 0x180517987: xor rdi, rsi
    rdi = v2997;

    // 0x18051798e: mov rcx, rdi
    rcx = v3008;

    // 0x180517995: mov r8, rdi
    r8 = v3008;

    // 0x18051799f: add rdx, rax
    rdx = v2972;

    // 0x1805179a9: mov r14, r8
    r14 = v3052;

    // 0x1805179b6: mov rsi, r15
    rsi = v2982;

    // 0x1805179b9: xor rsi, rax
    rsi = v3058;

    // 0x1805179c0: mov rcx, rsi
    rcx = v3069;

    // 0x1805179c7: mov rdi, rsi
    rdi = v3069;

    // 0x1805179ef: mov r11, r10
    r11 = v2900;

    // 0x180517a2e: mov r8, r15
    r8 = v2982;

    // 0x180517a31: xor r8, rdi
    r8 = v3178;

    // 0x180517a38: mov rcx, r8
    rcx = v3189;

    // 0x180517a3f: mov r10, r8
    r10 = v3189;

    // 0x180517a7f: mov r8, r15
    r8 = v2982;

    // 0x180517a82: xor r8, rdi
    r8 = v3282;

    // 0x180517a89: mov rcx, r8
    rcx = v3293;

    // 0x180517a90: mov r10, r8
    r10 = v3293;

    // 0x180517ada: lea r14, [r11 + rcx]
    r14 = v3400;

    // 0x180517ae2: imul rcx, r13
    rcx = v3404;

    // 0x180517b03: mov r10, rsi
    r10 = v3429;

    // 0x180517b0a: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x180517b15: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180517b21: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x180517b2d: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180517b39: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x180517b45: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x180517b54: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180517b63: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180517b6f: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180517b7e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180517b8d: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180517bba: add r11, rdi
    r11 = v3604;

    // 0x180517bcb: add r9, r15
    r9 = v3111;

    // 0x180517bda: imul rax, rbx
    rax = v3633;

    // 0x180517be8: mov r12, r13
    r12 = v3393;

    // 0x180517beb: imul r12, r14
    r12 = v3402;

    // 0x180517bf2: add r12, r15
    r12 = v3704;

    // 0x180517bf5: imul r11, rbx
    r11 = v3708;

    // 0x180517c03: mov r15, rsi
    r15 = v3574;

    // 0x180517c0d: imul rcx, rsi
    rcx = t1;

    // 0x180517c1b: imul r15, rdx
    r15 = t2;

    // 0x180517c26: lea r8, [r15 + rdx]
    r8 = t3;

    // 0x180517c2a: imul r8, r13
    r8 = v3755;

    // 0x180517c2e: add r15, rdi
    r15 = t4;

    // 0x180517c31: sub r15, r8
    r15 = t5;

    // 0x180517c34: add r8, rcx
    r8 = t6;

    // 0x180517c37: imul r15, rbx
    r15 = v3769;

    // 0x180517c40: mov eax, ecx
    rax = t7;

    // 0x180517c42: and eax, edx
    rax = t8;

    // 0x180517c47: lea eax, [rcx + 0x10]
    rax = t9;

    // 0x180517c4a: and eax, edx
    rax = t10;

    // 0x180517c4c: mov r10, rcx
    r10 = v3743;

    // 0x180517c4f: mov rsi, rcx
    rsi = v3743;

    // 0x180517c59: shr r10, 0x1b
    r10 = t11;

    // 0x180517c5d: mov ecx, r10d
    rcx = t12;

    // 0x180517c60: and ecx, edx
    rcx = t13;

    // 0x180517c6a: setb cl
    rcx = t14;

    // 0x180517c6d: lea edi, [rcx + r10]
    rdi = t15;

    // 0x180517c71: mov rdx, rdi
    rdx = v3878;

    // 0x180517c74: shl rdx, 0x1b
    rdx = t16;

    // 0x180517c78: or rax, rdx
    rax = t17;

    // 0x180517c7b: shr rsi, 0x36
    rsi = t18;

    // 0x180517c87: sete dl
    rdx = t19;

    // 0x180517c8a: and edx, ecx
    rdx = t20;

    // 0x180517c8c: add edx, esi
    rdx = t21;

    // 0x180517c8e: mov rdi, rsi
    rdi = v3896;

    // 0x180517c91: shl rdx, 0x36
    rdx = t22;

    // 0x180517c9f: and rax, rcx
    rax = t23;

    // 0x180517ca2: or rax, rdx
    rax = t24;

    // 0x180517cac: sub rcx, rax
    rcx = t25;

    // 0x180517caf: imul rcx, r13
    rcx = v3963;

    // 0x180517cba: sub rdx, rax
    rdx = t26;

    // 0x180517cbd: add rax, rcx
    rax = t27;

    // 0x180517cc0: sub rdx, rcx
    rdx = t28;

    // 0x180517cdc: imul rdx, rbx
    rdx = v3993;

    // 0x180517cee: mov r9, qword ptr [rbp - 0x78]
    r9 = v3535;

    // 0x180517cf6: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3743;

    // 0x180517cfd: lea eax, [r11 + 0x18]
    rax = t29;

    // 0x180517d06: and eax, ecx
    rax = t30;

    // 0x180517d0d: setb cl
    rcx = t31;

    // 0x180517d10: lea edx, [rcx + r10]
    rdx = t32;

    // 0x180517d14: mov rsi, rdx
    rsi = v4133;

    // 0x180517d17: shl rsi, 0x1b
    rsi = t33;

    // 0x180517d1b: or rax, rsi
    rax = t34;

    // 0x180517d26: sete sil
    rsi = t35;

    // 0x180517d2a: and esi, ecx
    rsi = t36;

    // 0x180517d2c: add esi, edi
    rsi = t37;

    // 0x180517d2e: mov r12, rdi
    r12 = v3936;

    // 0x180517d31: shl rsi, 0x36
    rsi = t38;

    // 0x180517d3f: and rax, rcx
    rax = t39;

    // 0x180517d42: or rax, rsi
    rax = t40;

    // 0x180517d4c: sub rcx, rax
    rcx = t41;

    // 0x180517d4f: imul rcx, r13
    rcx = v4211;

    // 0x180517d5a: sub rdx, rax
    rdx = t42;

    // 0x180517d5d: add rax, rcx
    rax = t43;

    // 0x180517d60: sub rdx, rcx
    rdx = t44;

    // 0x180517d63: imul rdx, rbx
    rdx = v4241;

    // 0x180517d67: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3576;

    // 0x180517d7d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2794;

    // 0x180517d95: imul rcx, r13
    rcx = v4291;

    // 0x180517d99: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3606;

    // 0x180517da3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2982;

    // 0x180517da7: add r9, rdx
    r9 = v4274;

    // 0x180517dad: imul rax, rbx
    rax = v4307;

    // 0x180517db1: mov r15, rbx
    r15 = v3677;

    // 0x180517dd7: imul r14, r13
    r14 = v4366;

    // 0x180517dde: add rax, rdx
    rax = v4349;

    // 0x180517de4: imul rcx, rbx
    rcx = v4386;

    // 0x180517deb: lea ecx, [r11 + 0x20]
    rcx = t45;

    // 0x180517df4: and ecx, edi
    rcx = t46;

    // 0x180517df9: mov edx, r10d
    rdx = t47;

    // 0x180517dfc: adc edx, 0
    rdx = t48;

    // 0x180517dff: mov esi, edx
    rsi = t48;

    // 0x180517e01: shl rdx, 0x1b
    rdx = t49;

    // 0x180517e05: or rcx, rdx
    rcx = t50;

    // 0x180517e08: and esi, edi
    rsi = t51;

    // 0x180517e0d: mov r8, r12
    r8 = v4184;

    // 0x180517e10: mov edx, r8d
    rdx = t52;

    // 0x180517e13: adc dx, 0
    rdx = t53;

    // 0x180517e17: movzx edx, dx
    rdx = t54;

    // 0x180517e1a: shl rdx, 0x36
    rdx = t55;

    // 0x180517e28: and rcx, r14
    rcx = t56;

    // 0x180517e2b: or rcx, rdx
    rcx = t57;

    // 0x180517e35: sub rdx, rcx
    rdx = t58;

    // 0x180517e38: imul rdx, r13
    rdx = v4529;

    // 0x180517e43: mov rsi, r12
    rsi = v4541;

    // 0x180517e46: sub rsi, rcx
    rsi = t59;

    // 0x180517e49: lea rdi, [rdx + rcx]
    rdi = t60;

    // 0x180517e4d: sub rsi, rdx
    rsi = t61;

    // 0x180517e6d: imul rsi, rbx
    rsi = v4555;

    // 0x180517e75: lea ebx, [r11 + 0x30]
    rbx = t62;

    // 0x180517e7e: and ebx, edx
    rbx = t63;

    // 0x180517e85: setb dl
    rdx = t64;

    // 0x180517e88: add r10d, edx
    r10 = t65;

    // 0x180517e8b: mov rsi, r10
    rsi = v4642;

    // 0x180517e8e: shl rsi, 0x1b
    rsi = t66;

    // 0x180517e92: or rbx, rsi
    rbx = t67;

    // 0x180517e9e: sete sil
    rsi = t68;

    // 0x180517ea2: and esi, edx
    rsi = t69;

    // 0x180517ea4: add esi, r8d
    rsi = t70;

    // 0x180517ea7: and rbx, r14
    rbx = t71;

    // 0x180517eaa: shl rsi, 0x36
    rsi = t72;

    // 0x180517eae: or rbx, rsi
    rbx = t73;

    // 0x180517eb8: sub r10, rbx
    r10 = t74;

    // 0x180517ebb: imul r10, r13
    r10 = v4722;

    // 0x180517ebf: mov rdi, r12
    rdi = v4541;

    // 0x180517ec2: mov rdx, r12
    rdx = v4541;

    // 0x180517ec5: sub rdx, rbx
    rdx = t75;

    // 0x180517ec8: sub rdx, r10
    rdx = t76;

    // 0x180517ecb: imul rdx, r15
    rdx = v4746;

    // 0x180517ecf: lea rsi, [r10 + rbx]
    rsi = t77;

    // 0x180517ef4: mov r12, qword ptr [rbp - 0x10]
    r12 = v2794;

    // 0x180517efb: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2792;

    // 0x180517f15: mov r14, qword ptr [rbp - 0x40]
    r14 = v2919;

    // 0x180517f19: imul rax, r14
    rax = v4833;

    // 0x180517f1d: mov rcx, rdi
    rcx = v4734;

    // 0x180517f23: sub rbx, rcx
    rbx = t78;

    // 0x180517f26: add rbx, r10
    rbx = t79;

    // 0x180517f29: mov r10, qword ptr [rbp - 0x50]
    r10 = v2887;

    // 0x180517f31: add rcx, rbx
    rcx = v4849;

    // 0x180517f38: add rbx, rax
    rbx = v4843;

    // 0x180517f3b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3535;

    // 0x180517f3f: mov r8, rcx
    r8 = v4906;

    // 0x180517f42: mov r9, qword ptr [rbp - 0x38]
    r9 = v3591;

    // 0x180517f46: sub r8, r9
    r8 = v4908;

    // 0x180517f53: mov rdx, rcx
    rdx = v4906;

    // 0x180517f56: mov rdi, rcx
    rdi = v4906;

    // 0x180517f59: xor rdx, rax
    rdx = t80;

    // 0x180517f5c: imul rdx, rax
    rdx = t81;

    // 0x180517f60: mov rcx, rdx
    rcx = v4933;

    // 0x180517f63: shr rcx, 0x3c
    rcx = t82;

    // 0x180517f67: mov rsi, rdx
    rsi = v4933;

    // 0x180517f6a: shr rsi, 0x20
    rsi = t83;

    // 0x180517f6e: shr rsi, cl
    rsi = t84;

    // 0x180517f75: add r8, r9
    r8 = v4910;

    // 0x180517f7f: xor rsi, rdx
    rsi = t85;

    // 0x180517f82: imul rsi, rax
    rsi = t86;

    // 0x180517f90: mov r11, rdi
    r11 = v4924;

    // 0x180517f93: xor rdi, rax
    rdi = t87;

    // 0x180517f96: imul rdi, rax
    rdi = t88;

    // 0x180517f9a: mov rcx, rdi
    rcx = v5007;

    // 0x180517f9d: shr rcx, 0x3c
    rcx = t89;

    // 0x180517fa1: mov rdx, rdi
    rdx = v5007;

    // 0x180517fa4: shr rdx, 0x20
    rdx = t90;

    // 0x180517fa8: shr rdx, cl
    rdx = t91;

    // 0x180517fab: xor rdx, rdi
    rdx = t92;

    // 0x180517fae: imul rdx, rax
    rdx = t93;

    // 0x180517fb2: xor rsi, rdx
    rsi = t94;

    // 0x180517fbf: mov r9, r11
    r9 = v4998;

    // 0x180517fc2: xor r9, r8
    r9 = t95;

    // 0x180517fc5: imul r9, r8
    r9 = t96;

    // 0x180517fc9: mov rcx, r9
    rcx = v5065;

    // 0x180517fcc: shr rcx, 0x3c
    rcx = t97;

    // 0x180517fd0: mov rdi, r9
    rdi = v5065;

    // 0x180517fd3: shr rdi, 0x20
    rdi = t98;

    // 0x180517fd7: shr rdi, cl
    rdi = t99;

    // 0x180517fe4: add rax, rsi
    rax = t100;

    // 0x180517fe7: xor rdi, r9
    rdi = t101;

    // 0x180517fea: imul rdi, r8
    rdi = t102;

    // 0x180517fee: xor rdi, rdx
    rdi = t103;

    // 0x180517ffb: mov r8, r11
    r8 = v4998;

    // 0x180517ffe: xor r8, rsi
    r8 = t104;

    // 0x180518001: imul r8, rsi
    r8 = t105;

    // 0x180518005: mov rcx, r8
    rcx = v5133;

    // 0x180518008: shr rcx, 0x3c
    rcx = t106;

    // 0x18051800c: mov r9, r8
    r9 = v5133;

    // 0x18051800f: shr r9, 0x20
    r9 = t107;

    // 0x180518013: shr r9, cl
    r9 = t108;

    // 0x180518020: xor rcx, rdi
    rcx = t109;

    // 0x180518023: xor r9, r8
    r9 = t110;

    // 0x180518026: imul r9, rsi
    r9 = t111;

    // 0x18051802a: xor r9, rdx
    r9 = t112;

    // 0x180518037: xor rdi, r9
    rdi = t113;

    // 0x180518044: or rdi, rcx
    rdi = t114;

    // 0x180518047: sete sil
    rsi = t115;

    // 0x180518055: mov r8, r11
    r8 = v4998;

    // 0x180518058: xor r8, rdi
    r8 = t116;

    // 0x18051805b: imul r8, rdi
    r8 = t117;

    // 0x18051805f: mov rcx, r8
    rcx = v5237;

    // 0x180518062: shr rcx, 0x3c
    rcx = t118;

    // 0x180518066: mov r9, r8
    r9 = v5237;

    // 0x180518069: shr r9, 0x20
    r9 = t119;

    // 0x18051806d: shr r9, cl
    r9 = t120;

    // 0x180518070: xor r9, r8
    r9 = t121;

    // 0x180518073: imul r9, rdi
    r9 = t122;

    // 0x180518077: xor r9, rdx
    r9 = t123;

    // 0x18051808a: sete r15b
    r15 = t124;

    // 0x18051808e: and r15d, esi
    r15 = t125;

    // 0x18051809b: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2900;

    // 0x1805180a2: mov rdi, r8
    rdi = v5313;

    // 0x1805180a5: xor rdi, rdx
    rdi = v5311;

    // 0x1805180ac: mov rcx, rdi
    rcx = v5324;

    // 0x1805180b3: mov rsi, rdi
    rsi = v5324;

    // 0x1805180bd: imul r15, rax
    r15 = t126;

    // 0x1805180d2: mov rdi, r8
    rdi = v5313;

    // 0x1805180d5: xor rdi, rdx
    rdi = v5368;

    // 0x1805180dc: mov rcx, rdi
    rcx = v5379;

    // 0x1805180e3: mov rax, rdi
    rax = v5379;

    // 0x18051810e: mov rdi, r8
    rdi = v5313;

    // 0x180518111: mov r11, r8
    r11 = v5313;

    // 0x180518114: xor rdi, rsi
    rdi = v5435;

    // 0x18051811b: mov rcx, rdi
    rcx = v5448;

    // 0x180518122: mov r8, rdi
    r8 = v5448;

    // 0x180518143: mov rsi, r12
    rsi = v4804;

    // 0x180518152: mov r9, r14
    r9 = v4841;

    // 0x180518166: sub r14, r15
    r14 = t127;

    // 0x180518169: add r14, 0x49861
    r14 = t128;

    // 0x180518170: imul r14, rdi
    r14 = v5551;

    // 0x180518184: mov rdi, r11
    rdi = v5439;

    // 0x180518187: xor rdi, rsi
    rdi = v5572;

    // 0x18051818e: mov rcx, rdi
    rcx = v5583;

    // 0x180518195: mov r8, rdi
    r8 = v5583;

    // 0x1805181be: mov rdi, rdx
    rdi = v5654;

    // 0x1805181cb: mov rsi, r11
    rsi = v5439;

    // 0x1805181ce: xor rsi, rdx
    rsi = v5658;

    // 0x1805181d5: mov rcx, rsi
    rcx = v5669;

    // 0x1805181dc: mov r8, rsi
    r8 = v5669;

    // 0x1805181ec: mov r11, rdi
    r11 = v5700;

    // 0x180518201: mov rax, qword ptr [rbp - 0xc8]
    rax = v3444;

    // 0x180518208: add rax, r15
    rax = t129;

    // 0x18051820f: add r15, r14
    r15 = t130;

    // 0x180518212: mov rax, r8
    rax = v5731;

    // 0x180518215: sub rax, r15
    rax = t131;

    // 0x180518222: add r13, rax
    r13 = t132;

    // 0x18051822f: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3496;

    // 0x180518236: mov rax, r9
    rax = v5800;

    // 0x180518239: xor rax, rsi
    rax = t133;

    // 0x18051823c: imul rax, rsi
    rax = t134;

    // 0x180518240: mov rcx, rax
    rcx = v5811;

    // 0x180518243: shr rcx, 0x3c
    rcx = t135;

    // 0x180518247: mov rdx, rax
    rdx = v5811;

    // 0x18051824a: shr rdx, 0x20
    rdx = t136;

    // 0x18051824e: shr rdx, cl
    rdx = t137;

    // 0x180518251: xor rdx, rax
    rdx = t138;

    // 0x18051825e: mov r8, r9
    r8 = v5800;

    // 0x180518261: xor r8, rdi
    r8 = t139;

    // 0x180518264: imul r8, rdi
    r8 = t140;

    // 0x180518268: mov rcx, r8
    rcx = v5858;

    // 0x18051826b: shr rcx, 0x3c
    rcx = t141;

    // 0x18051826f: mov rax, r8
    rax = v5858;

    // 0x180518272: shr rax, 0x20
    rax = t142;

    // 0x180518276: shr rax, cl
    rax = t143;

    // 0x180518279: imul rdx, rsi
    rdx = t144;

    // 0x18051827d: xor rax, r8
    rax = t145;

    // 0x180518280: imul rax, rdi
    rax = t146;

    // 0x180518284: xor rdx, rax
    rdx = t147;

    // 0x180518291: mov rdi, r9
    rdi = v5800;

    // 0x180518294: xor rdi, rsi
    rdi = t148;

    // 0x180518297: imul rdi, rsi
    rdi = t149;

    // 0x18051829b: mov rcx, rdi
    rcx = v5920;

    // 0x18051829e: shr rcx, 0x3c
    rcx = t150;

    // 0x1805182a2: mov r8, rdi
    r8 = v5920;

    // 0x1805182a5: shr r8, 0x20
    r8 = t151;

    // 0x1805182a9: shr r8, cl
    r8 = t152;

    // 0x1805182b6: xor rcx, rdx
    rcx = t153;

    // 0x1805182b9: xor r8, rdi
    r8 = t154;

    // 0x1805182bc: imul r8, rsi
    r8 = t155;

    // 0x1805182c0: xor r8, rax
    r8 = t156;

    // 0x1805182cd: xor rdx, r8
    rdx = t157;

    // 0x1805182d0: or rdx, rcx
    rdx = t158;

    // 0x1805182d3: mov r8, rdx
    r8 = v5985;

    // 0x1805182e7: mov rsi, r9
    rsi = v5800;

    // 0x1805182ea: xor rsi, rdx
    rsi = t159;

    // 0x1805182ed: imul rsi, rdx
    rsi = t160;

    // 0x1805182f1: mov rcx, rsi
    rcx = v6016;

    // 0x1805182f4: shr rcx, 0x3c
    rcx = t161;

    // 0x1805182f8: mov rdi, rsi
    rdi = v6016;

    // 0x1805182fb: shr rdi, 0x20
    rdi = t162;

    // 0x1805182ff: shr rdi, cl
    rdi = t163;

    // 0x180518302: xor rdi, rsi
    rdi = t164;

    // 0x180518305: imul rdi, rdx
    rdi = t165;

    // 0x180518309: xor rdi, rax
    rdi = t166;

    // 0x18051831d: add r15, r13
    r15 = v5770;

    // 0x18051832a: sub rcx, r15
    rcx = t167;

    // 0x180518338: mov r9, rcx
    r9 = v6118;

    // 0x180518347: xor rax, rdi
    rax = t168;

    // 0x18051834a: sete cl
    rcx = t169;

    // 0x180518353: or rax, r8
    rax = t170;

    // 0x18051835b: setne al
    rax = t171;

    // 0x180518364: mov rdi, rax
    rdi = v6167;

    // 0x180518371: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2982;

    // 0x180518375: xor rdx, rax
    rdx = v6176;

    // 0x18051837c: mov rcx, rdx
    rcx = v6187;

    // 0x180518383: mov rsi, rdx
    rsi = v6187;

    // 0x18051838a: shr rsi, cl
    rsi = v6202;

    // 0x1805183a3: mov rdx, rsi
    rdx = v6245;

    // 0x1805183a6: sub rdx, r15
    rdx = t172;

    // 0x1805183a9: mov r8, r9
    r8 = v6122;

    // 0x1805183b3: sub rdx, r9
    rdx = v6265;

    // 0x1805183c0: mov r13, qword ptr [rbp - 0x108]
    r13 = v3561;

    // 0x1805183c7: mov rax, r13
    rax = v6296;

    // 0x1805183ca: xor rax, r10
    rax = t173;

    // 0x1805183cd: imul rax, r10
    rax = t174;

    // 0x1805183d1: mov rcx, rax
    rcx = v6307;

    // 0x1805183d4: shr rcx, 0x3c
    rcx = t175;

    // 0x1805183d8: mov rsi, rax
    rsi = v6307;

    // 0x1805183db: shr rsi, 0x20
    rsi = t176;

    // 0x1805183df: shr rsi, cl
    rsi = t177;

    // 0x1805183ec: add r9, rdx
    r9 = t178;

    // 0x1805183fb: add rcx, r15
    rcx = v6087;

    // 0x180518408: sub r11, rcx
    r11 = t179;

    // 0x18051840b: xor rsi, rax
    rsi = t180;

    // 0x18051840e: imul rsi, r10
    rsi = t181;

    // 0x18051841c: mov r10, r13
    r10 = v6296;

    // 0x18051841f: xor r10, rax
    r10 = t182;

    // 0x180518422: imul r10, rax
    r10 = t183;

    // 0x180518426: mov rcx, r10
    rcx = v6403;

    // 0x180518429: shr rcx, 0x3c
    rcx = t184;

    // 0x18051842d: mov rdx, r10
    rdx = v6403;

    // 0x180518430: shr rdx, 0x20
    rdx = t185;

    // 0x180518434: shr rdx, cl
    rdx = t186;

    // 0x180518437: xor rdx, r10
    rdx = t187;

    // 0x18051843a: imul rdx, rax
    rdx = t188;

    // 0x18051843e: xor rdx, rsi
    rdx = t189;

    // 0x18051844b: mov rax, r13
    rax = v6296;

    // 0x18051844e: xor rax, r8
    rax = t190;

    // 0x180518451: imul rax, r8
    rax = t191;

    // 0x180518455: mov rcx, rax
    rcx = v6461;

    // 0x180518458: shr rcx, 0x3c
    rcx = t192;

    // 0x18051845c: mov r10, rax
    r10 = v6461;

    // 0x18051845f: shr r10, 0x20
    r10 = t193;

    // 0x180518463: shr r10, cl
    r10 = t194;

    // 0x180518470: xor rcx, rdx
    rcx = t195;

    // 0x180518473: xor r10, rax
    r10 = t196;

    // 0x180518476: imul r10, r8
    r10 = t197;

    // 0x18051847a: xor r10, rsi
    r10 = t198;

    // 0x180518487: xor rax, r10
    rax = t199;

    // 0x18051848a: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x18051848e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3429;

    // 0x1805184a0: or rax, rcx
    rax = t200;

    // 0x1805184a3: sete dl
    rdx = t201;

    // 0x1805184b0: mov r8, r13
    r8 = v6296;

    // 0x1805184b3: xor r8, rax
    r8 = t202;

    // 0x1805184b6: imul r8, rax
    r8 = t203;

    // 0x1805184ba: mov rcx, r8
    rcx = v6574;

    // 0x1805184bd: shr rcx, 0x3c
    rcx = t204;

    // 0x1805184c1: mov r10, r8
    r10 = v6574;

    // 0x1805184c4: shr r10, 0x20
    r10 = t205;

    // 0x1805184c8: shr r10, cl
    r10 = t206;

    // 0x1805184cb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4879;

    // 0x1805184cf: mov r12, qword ptr [rbp - 0x100]
    r12 = v4966;

    // 0x1805184dd: xor r10, r8
    r10 = t207;

    // 0x1805184e0: imul r10, rax
    r10 = t208;

    // 0x1805184e4: xor r10, rsi
    r10 = t209;

    // 0x1805184f6: sete cl
    rcx = t210;

    // 0x1805184f9: mov rax, rcx
    rax = v6660;

    // 0x180518506: mov r10, r13
    r10 = v6296;

    // 0x180518509: xor r10, r8
    r10 = t211;

    // 0x18051850c: imul r10, r8
    r10 = t212;

    // 0x180518510: mov rcx, r10
    rcx = v6675;

    // 0x180518513: shr rcx, 0x3c
    rcx = t213;

    // 0x180518517: mov r13, r10
    r13 = v6675;

    // 0x18051851a: shr r13, 0x20
    r13 = t214;

    // 0x18051851e: shr r13, cl
    r13 = t215;

    // 0x180518526: xor r13, r10
    r13 = t216;

    // 0x180518529: imul r13, r8
    r13 = t217;

    // 0x18051852d: xor r13, rsi
    r13 = t218;

    // 0x180518530: mov rcx, r13
    rcx = v6724;

    // 0x180518533: sub rcx, r15
    rcx = t219;

    // 0x180518536: sub rcx, qword ptr [rbp - 0xe8]
    rcx = v6733;

    // 0x18051853d: sub rcx, r9
    rcx = v6741;

    // 0x180518540: sub rcx, r11
    rcx = v6749;

    // 0x18051854d: add rdx, rcx
    rdx = t220;

    // 0x180518550: add r14, qword ptr [rbp - 0x40]
    r14 = t221;

    // 0x180518554: add r14, qword ptr [rbp - 0xf0]
    r14 = v6775;

    // 0x18051855b: add r14, qword ptr [rbp - 0x50]
    r14 = v6783;

    // 0x18051855f: add r14, r11
    r14 = v6791;

    // 0x18051856c: add rcx, r14
    rcx = t222;

    // 0x180518573: mov r11, rax
    r11 = v6706;

    // 0x180518576: add rcx, rdx
    rcx = v6809;

    // 0x180518579: mov rax, rcx
    rax = v6823;

    // 0x18051858a: mov r14, qword ptr [rbp - 0x10]
    r14 = v2794;

    // 0x180518591: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2792;

    // 0x180518598: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3457;

    // 0x18051859f: sub rsi, rdx
    rsi = t223;

    // 0x1805185a2: sub rsi, rcx
    rsi = t224;

    // 0x1805185a5: mov r8, rsi
    r8 = v6867;

    // 0x1805185b2: add rsi, r8
    rsi = t225;

    // 0x1805185e9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6105;

    // 0x1805185ef: mov r12, qword ptr [rbp - 0x118]
    r12 = v2673;

    // 0x180518600: mov rdx, r11
    rdx = v6821;

    // 0x180518603: mov rax, qword ptr [rbp - 0x20]
    rax = v6537;

    // 0x180518607: or rdx, rax
    rdx = v6968;

    // 0x18051860a: or rbx, qword ptr [rbp - 0x38]
    rbx = v5700;

    // 0x18051860e: mov r10, rdx
    r10 = v6970;

    // 0x180518611: or r10, rbx
    r10 = v6977;

    // 0x180518614: mov r15, qword ptr [rbp - 0x28]
    r15 = v6216;

    // 0x180518618: or r10, r15
    r10 = v6993;

    // 0x18051861f: add rsi, r9
    rsi = v6897;

    // 0x180518636: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3470;

    // 0x18051863d: sub rcx, r9
    rcx = v7056;

    // 0x180518644: add rcx, r9
    rcx = v7038;

    // 0x18051864c: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3496;

    // 0x180518653: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3548;

    // 0x18051865a: sub r9, rsi
    r9 = t226;

    // 0x18051865d: or rbx, r15
    rbx = v6993;

    // 0x180518660: mov rcx, rbx
    rcx = v7101;

    // 0x180518667: mov r15, qword ptr [rbp - 0x138]
    r15 = v3522;

    // 0x18051866e: sub r15, rsi
    r15 = t227;

    // 0x180518671: add rsi, rcx
    rsi = v7091;

    // 0x180518674: sub r15, rcx
    r15 = v7116;

    // 0x180518677: sub r9, rcx
    r9 = v7093;

    // 0x18051867e: add rsi, r15
    rsi = v7124;

    // 0x180518681: sub r9, r15
    r9 = v7140;

    // 0x180518688: add r9, rsi
    r9 = v7152;

    // 0x180518690: mov r9, qword ptr [rbp - 0x140]
    r9 = v3509;

    // 0x180518697: sub r9, r8
    r9 = t228;

    // 0x18051869e: mov r15, qword ptr [rbp - 0x120]
    r15 = v3574;

    // 0x1805186a5: mov rcx, r15
    rcx = v7205;

    // 0x1805186a8: sub rcx, r8
    rcx = t229;

    // 0x1805186ab: lea rsi, [rbx + r8]
    rsi = v7031;

    // 0x1805186af: sub rcx, rbx
    rcx = v7209;

    // 0x1805186b2: sub r9, rbx
    r9 = v7193;

    // 0x1805186b9: add rsi, rcx
    rsi = v7217;

    // 0x1805186bc: sub r9, rcx
    r9 = v7227;

    // 0x1805186c3: add r9, rsi
    r9 = v7239;

    // 0x1805186ce: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2900;

    // 0x1805186d5: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3535;

    // 0x1805186d9: sub rcx, rsi
    rcx = v7280;

    // 0x1805186e0: add rcx, rsi
    rcx = v7278;

    // 0x1805186fb: sete cl
    rcx = t230;

    // 0x1805186fe: mov eax, dword ptr [rbp - 0x84]
    rax = t231;

    // 0x180518704: and eax, ecx
    rax = t232;

    // 0x180518706: or ebx, eax
    rbx = t233;

    // 0x180518714: or ecx, ebx
    rcx = t233;

    // 0x18051871c: or ebx, ecx
    rbx = t233;

    // 0x180518722: and ecx, ebx
    rcx = t234;

    // 0x180518724: and ecx, 1
    rcx = t235;

    // 0x180518727: or rcx, rdx
    rcx = v7394;

    // 0x180518737: imul rdx, r15
    rdx = t236;

    // 0x18051873b: imul rdx, rcx
    rdx = t237;

    // 0x18051873f: add rdx, qword ptr [rbp - 0xb8]
    rdx = t238;

    // 0x180518763: add rdx, qword ptr [rbp - 0x80]
    rdx = v2982;

    // 0x18051877d: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3444;

    // 0x180518798: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5700;

    // 0x1805187a0: sub r9, rcx
    r9 = v7491;

    // 0x1805187b0: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6105;

    // 0x1805187b8: mov rax, qword ptr [rbp - 0x70]
    rax = v6245;

    // 0x1805187bf: sub rax, rsi
    rax = v7549;

    // 0x1805187cf: add r9, r13
    r9 = t239;

    // 0x1805187d2: mov r15, qword ptr [rbp - 0x28]
    r15 = v6216;

    // 0x1805187da: sub r9, rsi
    r9 = v7575;

    // 0x1805187dd: sub r9, r8
    r9 = v7589;

    // 0x1805187ea: add rax, r9
    rax = t240;

    // 0x1805187ed: add rcx, rdx
    rcx = v7482;

    // 0x1805187f0: add rcx, rsi
    rcx = v7615;

    // 0x1805187f3: add rcx, r8
    rcx = v7623;

    // 0x180518807: add rdx, rax
    rdx = v7641;

    // 0x18051881c: mov r10, qword ptr [rbp - 0x148]
    r10 = v3483;

    // 0x180518826: add rax, qword ptr [rbp - 0x40]
    rax = t241;

    // 0x18051883c: mov r9, qword ptr [rbp - 0x68]
    r9 = v5523;

    // 0x180518840: imul rcx, r9
    rcx = v7703;

    // 0x18051884e: imul r9, rax
    r9 = v7711;

    // 0x180518863: sub r9, rdx
    r9 = v7713;

    // 0x180518877: sub r9, rsi
    r9 = v7731;

    // 0x18051888b: sub r9, rax
    r9 = v7753;

    // 0x1805188a0: sub r9, r8
    r9 = v7775;

    // 0x1805188a3: mov rbx, r9
    rbx = v7797;

    // 0x1805188ba: add rcx, rdx
    rcx = v7821;

    // 0x1805188bd: add rcx, rsi
    rcx = v7829;

    // 0x1805188c0: add rcx, rax
    rcx = v7837;

    // 0x1805188c3: add rcx, r8
    rcx = v7845;

    // 0x1805188c6: add rcx, r9
    rcx = v7853;

    // 0x1805188d6: add rax, qword ptr [rbp - 0x48]
    rax = t242;

    // 0x1805188e1: pop rbp
    rbp = v2057;

    // 0x1803d9de9: mov rsp, r12
    rsp = v6944;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7006;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7070;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7172;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7259;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7294;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7425;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7461;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800117ed: mov rsi, r9
    rsi = v7941;

    // 0x1800117f0: mov rbx, r8
    rbx = v7919;

    // 0x1800117f3: mov rdi, rcx
    rdi = v7927;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v6605;

    // 0x18001181c: mov r15, rax
    r15 = v8077;

    // 0x180011823: mov r8, r15
    r8 = v8087;

    // 0x18001182a: mov rcx, r15
    rcx = v8087;

    // 0x180011848: xor r8, r15
    r8 = v8109;

    // 0x18001184f: xor r8, rax
    r8 = v8127;

    // 0x180011856: or rbx, rdx
    rbx = v7929;

    // 0x180011871: xor r11, rdx
    r11 = v8158;

    // 0x180011881: xor rcx, r10
    rcx = v8079;

    // 0x18001188f: mov r8, rsi
    r8 = v8071;

    // 0x180011898: mov rcx, rbx
    rcx = v8145;

    // 0x18001189b: mov rdx, rdi
    rdx = v8075;

    // 0x180291f30: mov rax, rcx
    rax = v8231;

    // 0x180011976: pop rbx
    rbx = v7947;

    // 0x180011977: pop rdi
    rdi = v7913;

    // 0x180011978: pop rsi
    rsi = v7955;

    // 0x180011979: pop r12
    r12 = v7949;

    // 0x18001197b: pop r14
    r14 = v7939;

    // 0x18001197d: pop r15
    r15 = v7935;

    // 0x180390143: pop rax
    rax = v8247;

    // 0x18039025e: pop rbx
    rbx = v8288;

    // 0x18039025f: pop rax
    rax = v8371;

    // 0x1803901b4: pop rax
    rax = v8498;

    // 0x180af0569: mov rax, qword ptr [r12]
    rax = v8925;

    // 0x18046e74f: mov rbp, rsp
    rbp = v9018;

    // 0x18046e759: mov rax, qword ptr [r12]
    rax = v8958;

    // 0x18046e764: mov r15, qword ptr [r12 + 0xc0]
    r15 = v8646;

    // 0x18046e76c: mov r14, qword ptr [r12 + 0x198]
    r14 = v8979;

    // 0x18046e7b8: mov rdx, rax
    rdx = v9117;

    // 0x18046e7cf: imul rsi, rdi
    rsi = v9137;

    // 0x18046e7de: mov rsi, rdx
    rsi = v9178;

    // 0x18046e7f7: imul rdx, rsi
    rdx = v9202;

    // 0x18046e80b: mov rdx, qword ptr [r12 + 8]
    rdx = v8291;

    // 0x18046e844: mov rdx, qword ptr [r12 + 0x38]
    rdx = v8224;

    // 0x18046e850: mov rdx, qword ptr [r12 + 0x78]
    rdx = v8231;

    // 0x18046e85c: mov rdx, qword ptr [r12 + 0x80]
    rdx = v8233;

    // 0x18046e86b: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v8300;

    // 0x18046e87a: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v8263;

    // 0x18046e889: mov rdx, qword ptr [r12 + 0x170]
    rdx = v8659;

    // 0x18046e8b3: mov rbx, qword ptr [r12 + 0x138]
    rbx = v7959;

    // 0x18046e8d3: mov r8, rdx
    r8 = v9417;

    // 0x18046e8d6: xor r8, rdi
    r8 = v9419;

    // 0x18046e8dd: mov rcx, r8
    rcx = v9430;

    // 0x18046e8e4: mov rsi, r8
    rsi = v9430;

    // 0x18046e8f8: mov r10, rdx
    r10 = v9417;

    // 0x18046e8fb: xor r10, r9
    r10 = v9459;

    // 0x18046e902: mov rcx, r10
    rcx = v9470;

    // 0x18046e909: mov r11, r10
    r11 = v9470;

    // 0x18046e93b: mov r9, rdx
    r9 = v9417;

    // 0x18046e93e: xor r9, r8
    r9 = v9537;

    // 0x18046e945: mov rcx, r9
    rcx = v9548;

    // 0x18046e94c: mov r10, r9
    r10 = v9548;

    // 0x18046e977: mov r10, rdx
    r10 = v9417;

    // 0x18046e97a: xor r10, r9
    r10 = v9604;

    // 0x18046e981: mov rcx, r10
    rcx = v9615;

    // 0x18046e988: mov r11, r10
    r11 = v9615;

    // 0x18046e98f: shr r11, cl
    r11 = v9630;

    // 0x18046e9d4: add rbx, rsi
    rbx = t243;

    // 0x18046ea02: mov r12, r15
    r12 = v9053;

    // 0x18046ea0f: mov r9, rdx
    r9 = v9417;

    // 0x18046ea16: mov r10, rdx
    r10 = v9417;

    // 0x18046eaae: imul rsi, rdx
    rsi = v9769;

    // 0x18046eacb: mov r8, rax
    r8 = v9117;

    // 0x18046eade: mov r9, qword ptr [rbp - 0x38]
    r9 = v9113;

    // 0x18046eae2: imul rcx, r9
    rcx = v10075;

    // 0x18046eafa: mov r11, r10
    r11 = v10151;

    // 0x18046eb33: mov r15, r11
    r15 = v10153;

    // 0x18046eb40: imul rdi, rcx
    rdi = v10120;

    // 0x18046eb64: mov rsi, r14
    rsi = v9055;

    // 0x18046eb6a: mov rdx, rax
    rdx = v9117;

    // 0x18046eb7d: imul rdi, rcx
    rdi = v10286;

    // 0x18046eb94: mov rdx, rax
    rdx = v9117;

    // 0x18046eba7: imul rdi, rcx
    rdi = v10335;

    // 0x18046ebbe: mov rdx, rax
    rdx = v9117;

    // 0x18046ebd1: imul rdi, rcx
    rdi = v10384;

    // 0x18046ebd8: mov rdx, r12
    rdx = v9767;

    // 0x18046ec0a: imul r12, r9
    r12 = v10466;

    // 0x18046ec2e: imul rcx, r10
    rcx = v10505;

    // 0x18046ec65: mov r11, rsi
    r11 = v10568;

    // 0x18046ec6f: mov rcx, r11
    rcx = v10581;

    // 0x18046ec76: mov r10, r11
    r10 = v10581;

    // 0x18046ec80: imul rdi, r15
    rdi = v10544;

    // 0x18046ec98: mov r11, rsi
    r11 = v10568;

    // 0x18046eca2: mov rcx, r11
    rcx = v10644;

    // 0x18046eca9: mov rax, r11
    rax = v10644;

    // 0x18046ecbd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9244;

    // 0x18046ecc1: mov r13, rdx
    r13 = v10675;

    // 0x18046eccb: mov rcx, r13
    rcx = v10686;

    // 0x18046ecd2: mov rdi, r13
    rdi = v10686;

    // 0x18046ecf4: mov r15, rdx
    r15 = v10675;

    // 0x18046ecfe: mov rcx, r15
    rcx = v10748;

    // 0x18046ed05: mov r11, r15
    r11 = v10748;

    // 0x18046ed0c: shr r11, cl
    r11 = v10763;

    // 0x18046ed23: mov r13, rdx
    r13 = v10675;

    // 0x18046ed2d: mov rcx, r13
    rcx = v10806;

    // 0x18046ed34: mov r9, r13
    r9 = v10806;

    // 0x18046ed63: mov r15, rdx
    r15 = v10675;

    // 0x18046ed6d: mov rcx, r15
    rcx = v10884;

    // 0x18046ed74: mov r13, r15
    r13 = v10884;

    // 0x18046ed8b: mov r9, rcx
    r9 = v10915;

    // 0x18046edac: mov rdi, rcx
    rdi = v10955;

    // 0x18046edc8: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9178;

    // 0x18046edcc: imul rdx, rcx
    rdx = v10979;

    // 0x18046edde: imul rdx, rcx
    rdx = v11004;

    // 0x18046ee00: mov r11, rcx
    r11 = v11049;

    // 0x18046ee03: mov rcx, r9
    rcx = v10922;

    // 0x18046ee1a: mov r9, rsi
    r9 = v10568;

    // 0x18046ee24: mov rcx, r9
    rcx = v11090;

    // 0x18046ee2b: mov r15, r9
    r15 = v11090;

    // 0x18046ee73: mov rdi, rsi
    rdi = v10568;

    // 0x18046ee7d: mov rcx, rdi
    rcx = v11185;

    // 0x18046ee84: mov r9, rdi
    r9 = v11185;

    // 0x18046eec3: mov rcx, rsi
    rcx = v11267;

    // 0x18046eeca: mov rdi, rsi
    rdi = v11267;

    // 0x18046ef07: mov r15, qword ptr [rbp - 0x60]
    r15 = v9374;

    // 0x18046ef0b: mov r9, r15
    r9 = v11351;

    // 0x18046ef15: mov rcx, r9
    rcx = v11362;

    // 0x18046ef1c: mov rdx, r9
    rdx = v11362;

    // 0x18046ef30: mov rax, r15
    rax = v11351;

    // 0x18046ef3a: mov rcx, rax
    rcx = v11402;

    // 0x18046ef41: mov r13, rax
    r13 = v11402;

    // 0x18046ef73: mov rdi, r15
    rdi = v11351;

    // 0x18046ef7d: mov rcx, rdi
    rcx = v11480;

    // 0x18046ef84: mov r10, rdi
    r10 = v11480;

    // 0x18046efbf: mov r13, qword ptr [rbp - 0x78]
    r13 = v10265;

    // 0x18046efc6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10172;

    // 0x18046efcc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11006;

    // 0x18046efd0: sub rsi, r11
    rsi = v11598;

    // 0x18046efe0: mov r11, rsi
    r11 = v11600;

    // 0x18046efea: imul rdi, rcx
    rdi = v11610;

    // 0x18046f014: mov r9, r15
    r9 = v11351;

    // 0x18046f01e: mov rcx, r9
    rcx = v11672;

    // 0x18046f025: mov r10, r9
    r10 = v11672;

    // 0x18046f039: mov r8, qword ptr [rbp - 0x28]
    r8 = v10417;

    // 0x18046f06e: mov r10, rcx
    r10 = v11758;

    // 0x18046f07b: mov r8, r15
    r8 = v11351;

    // 0x18046f085: mov rcx, r8
    rcx = v11773;

    // 0x18046f08c: mov r9, r8
    r9 = v11773;

    // 0x18046f0c2: lea rcx, [rdi + rsi]
    rcx = v11633;

    // 0x18046f0ca: mov rax, r11
    rax = v11618;

    // 0x18046f0e7: mov r15, rbx
    r15 = v11756;

    // 0x18046f0ea: mov r9, rbx
    r9 = v11756;

    // 0x18046f0ed: xor r9, rdx
    r9 = v11903;

    // 0x18046f0f4: mov rcx, r9
    rcx = v11916;

    // 0x18046f0fb: mov rax, r9
    rax = v11916;

    // 0x18046f102: shr rax, cl
    rax = v11931;

    // 0x18046f112: xor rbx, r9
    rbx = v11952;

    // 0x18046f119: mov rcx, rbx
    rcx = v11961;

    // 0x18046f120: mov r14, rbx
    r14 = v11961;

    // 0x18046f135: mov r12, qword ptr [rbp - 0xc0]
    r12 = v10153;

    // 0x18046f149: imul r8, rcx
    r8 = v11895;

    // 0x18046f16e: mov r9, r15
    r9 = v11905;

    // 0x18046f171: xor r9, rdx
    r9 = v12059;

    // 0x18046f178: mov rcx, r9
    rcx = v12070;

    // 0x18046f17f: mov rbx, r9
    rbx = v12070;

    // 0x18046f1ae: mov rbx, r15
    rbx = v11905;

    // 0x18046f1b8: xor rbx, rdx
    rbx = v12129;

    // 0x18046f1bf: mov rcx, rbx
    rcx = v12151;

    // 0x18046f1c6: mov r14, rbx
    r14 = v12151;

    // 0x18046f1ff: xor r15, r14
    r15 = v12233;

    // 0x18046f206: mov rcx, r15
    rcx = v12242;

    // 0x18046f20d: mov r10, r15
    r10 = v12242;

    // 0x18046f227: sub r10, rsi
    r10 = v12297;

    // 0x18046f23a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10989;

    // 0x18046f245: add rcx, qword ptr [rbp - 0x50]
    rcx = v12333;

    // 0x18046f266: mov r11, rcx
    r11 = v12377;

    // 0x18046f26d: add rsi, rax
    rsi = v12367;

    // 0x18046f270: mov r10, rsi
    r10 = v12401;

    // 0x18046f287: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10955;

    // 0x18046f292: mov r9, qword ptr [rbp - 0x78]
    r9 = v10265;

    // 0x18046f2a5: mov r8, qword ptr [rbp - 0x10]
    r8 = v10172;

    // 0x18046f2b8: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v11325;

    // 0x18046f2d4: mov rcx, r8
    rcx = v12498;

    // 0x18046f2d9: mov r14, qword ptr [rbp - 0x70]
    r14 = v11804;

    // 0x18046f2e4: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9083;

    // 0x18046f2eb: or rdi, rcx
    rdi = v12564;

    // 0x18046f2f1: or rdi, r13
    rdi = v12591;

    // 0x18046f2fe: imul rcx, rdi
    rcx = v12605;

    // 0x18046f30c: mov rax, rdi
    rax = v12598;

    // 0x18046f30f: mul rdx
    rax = v12611;

    // 0x18046f312: add rdx, rcx
    rdx = v12607;

    // 0x18046f32f: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9270;

    // 0x18046f33a: mov r8, qword ptr [rbp - 0x108]
    r8 = v9257;

    // 0x18046f348: mov rcx, rdx
    rcx = v12661;

    // 0x18046f34b: add rcx, r8
    rcx = v12656;

    // 0x18046f34e: add rcx, rsi
    rcx = v12650;

    // 0x18046f351: mov rbx, qword ptr [rbp - 0x80]
    rbx = v8921;

    // 0x18046f366: imul rsi, rdi
    rsi = v12707;

    // 0x18046f374: mov rax, rdi
    rax = v12598;

    // 0x18046f377: mul rdx
    rax = v12713;

    // 0x18046f37a: add rdx, rsi
    rdx = v12709;

    // 0x18046f39b: mov rdx, qword ptr [rbp - 0x118]
    rdx = v9296;

    // 0x18046f3a6: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9283;

    // 0x18046f3b4: add rdx, rcx
    rdx = v12769;

    // 0x18046f3b7: add rdx, rsi
    rdx = v12763;

    // 0x18046f3c2: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9767;

    // 0x18046f3c9: mov rax, r8
    rax = v12816;

    // 0x18046f3cc: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10185;

    // 0x18046f3d3: sub rax, rdx
    rax = v12818;

    // 0x18046f3d6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10003;

    // 0x18046f3e0: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v12832;

    // 0x18046f3e8: mov rsi, rcx
    rsi = v12840;

    // 0x18046f3fb: add rdx, rsi
    rdx = v12844;

    // 0x18046f40e: mov r10, qword ptr [rbp - 0x30]
    r10 = v9178;

    // 0x18046f412: imul rax, r10
    rax = v12881;

    // 0x18046f416: mov rsi, qword ptr [rbp - 0x130]
    rsi = v9309;

    // 0x18046f420: mov rcx, rdx
    rcx = v12863;

    // 0x18046f423: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9244;

    // 0x18046f427: mov r13, qword ptr [rbp - 0xa0]
    r13 = v11905;

    // 0x18046f42e: sub rdx, r13
    rdx = v12907;

    // 0x18046f431: imul rdx, r10
    rdx = v12911;

    // 0x18046f435: add rdx, r13
    rdx = v12919;

    // 0x18046f444: mov rax, rsi
    rax = v12947;

    // 0x18046f447: mov r12, qword ptr [rbp - 0x18]
    r12 = v11552;

    // 0x18046f44f: add rcx, rax
    rcx = v12939;

    // 0x18046f452: sub r13, rax
    r13 = v12955;

    // 0x18046f455: sub rsi, rax
    rsi = v12947;

    // 0x18046f458: mov rax, r13
    rax = v12979;

    // 0x18046f45b: mov r15, qword ptr [rbp - 0x20]
    r15 = v11620;

    // 0x18046f45f: imul rax, r15
    rax = v12995;

    // 0x18046f46c: mov rax, rsi
    rax = v13011;

    // 0x18046f473: add rcx, rax
    rcx = v13029;

    // 0x18046f476: sub r13, rax
    r13 = v13019;

    // 0x18046f479: mov rax, r11
    rax = v12388;

    // 0x18046f47c: or rax, qword ptr [rbp - 0x28]
    rax = v12016;

    // 0x18046f484: add r13, rcx
    r13 = v13033;

    // 0x18046f495: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9322;

    // 0x18046f4a0: mov r11, qword ptr [rbp - 0x138]
    r11 = v9700;

    // 0x18046f4aa: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9348;

    // 0x18046f4b1: add rsi, r11
    rsi = t244;

    // 0x18046f4b7: imul rsi, r10
    rsi = v13101;

    // 0x18046f4bb: sub rcx, rsi
    rcx = t245;

    // 0x18046f4be: mov r10, qword ptr [rbp - 0x140]
    r10 = v9719;

    // 0x18046f4c5: sub r10, rsi
    r10 = t246;

    // 0x18046f4c8: sub r11, rsi
    r11 = t247;

    // 0x18046f4cb: add rsi, qword ptr [rbp - 0x148]
    rsi = t248;

    // 0x18046f4df: sub r8, rsi
    r8 = t249;

    // 0x18046f4e2: add r8, rdi
    r8 = t250;

    // 0x18046f4e5: mov r13, r12
    r13 = v12965;

    // 0x18046f4ec: mov rdi, r10
    rdi = v13131;

    // 0x18046f4ef: sub rdi, rcx
    rdi = v13186;

    // 0x18046f4f2: imul rdi, r15
    rdi = v13188;

    // 0x18046f4f6: sub r11, rcx
    r11 = v13139;

    // 0x18046f4f9: sub r11, rdi
    r11 = t251;

    // 0x18046f500: mov r12, r14
    r12 = v12562;

    // 0x18046f503: sub r8, rcx
    r8 = v13172;

    // 0x18046f506: sub r8, rdi
    r8 = t252;

    // 0x18046f509: mov r10, rdi
    r10 = v13196;

    // 0x18046f50c: sub r8, r11
    r8 = v13230;

    // 0x18046f519: add rdi, r8
    rdi = t253;

    // 0x18046f51c: add rsi, rcx
    rsi = v13147;

    // 0x18046f51f: add rsi, r10
    rsi = t254;

    // 0x18046f522: add rsi, r11
    rsi = v13266;

    // 0x18046f52f: add rcx, rsi
    rcx = t255;

    // 0x18046f532: imul rdi, rax
    rdi = v13250;

    // 0x18046f536: add rcx, rdi
    rcx = t256;

    // 0x18046f53d: mov r14, qword ptr [rbp - 0x158]
    r14 = v9335;

    // 0x18046f544: sub r14, rdx
    r14 = t257;

    // 0x18046f547: mov rsi, r13
    rsi = v13180;

    // 0x18046f55e: sub rcx, rsi
    rcx = v13340;

    // 0x18046f57e: imul rdi, r15
    rdi = v13358;

    // 0x18046f582: lea r10, [rsi + rdi]
    r10 = v13377;

    // 0x18046f586: sub r14, r10
    r14 = t258;

    // 0x18046f592: mov r13, qword ptr [rbp - 0x68]
    r13 = v9244;

    // 0x18046f596: mov r11, r13
    r11 = v13414;

    // 0x18046f59f: sub r11, rsi
    r11 = v13425;

    // 0x18046f5a5: mov rcx, r14
    rcx = v13383;

    // 0x18046f5ac: add r10, rcx
    r10 = v13391;

    // 0x18046f5af: sub r11, rcx
    r11 = v13441;

    // 0x18046f5b2: imul r11, rax
    r11 = v13463;

    // 0x18046f5b9: mov r14, rbx
    r14 = v12683;

    // 0x18046f5c3: mov rsi, qword ptr [rbp - 0x88]
    rsi = v9348;

    // 0x18046f5ca: mov rcx, qword ptr [rbp - 0x160]
    rcx = v9361;

    // 0x18046f5d1: sub rcx, rsi
    rcx = t259;

    // 0x18046f5d4: mov r10, qword ptr [rbp - 0x30]
    r10 = v9178;

    // 0x18046f5d8: mov rdx, r10
    rdx = v13508;

    // 0x18046f5de: or rdx, r12
    rdx = v13512;

    // 0x18046f5e1: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11552;

    // 0x18046f5e5: or rdx, rbx
    rdx = v13519;

    // 0x18046f5e8: imul rdx, rcx
    rdx = v13500;

    // 0x18046f5f9: mov rdi, r13
    rdi = v13414;

    // 0x18046f5ff: sub rdi, rsi
    rdi = t260;

    // 0x18046f602: add rsi, rdx
    rsi = t261;

    // 0x18046f605: sub rdi, rdx
    rdi = t262;

    // 0x18046f608: imul rdi, rax
    rdi = v13574;

    // 0x18046f60c: add rdi, rsi
    rdi = t263;

    // 0x18046f624: mov r11, qword ptr [rbp - 0x60]
    r11 = v9374;

    // 0x18046f62c: mov r8, r10
    r8 = v13508;

    // 0x18046f62f: imul r8, r11
    r8 = v13609;

    // 0x18046f63d: mov rdx, r8
    rdx = v13617;

    // 0x18046f66c: sub r8, rdi
    r8 = v13637;

    // 0x18046f675: mov r8, qword ptr [rbp - 0xd8]
    r8 = v11646;

    // 0x18046f67c: add r8, rsi
    r8 = v13677;

    // 0x18046f682: imul r8, r15
    r8 = v13695;

    // 0x18046f686: mov rcx, r11
    rcx = v13685;

    // 0x18046f693: sub rsi, rcx
    rsi = v13729;

    // 0x18046f696: imul rsi, rax
    rsi = v13737;

    // 0x18046f69a: add rdi, rdx
    rdi = v13629;

    // 0x18046f6a0: add rdi, rcx
    rdi = v13725;

    // 0x18046f6a3: add rdi, rsi
    rdi = v13745;

    // 0x18046f6b0: mov r8, qword ptr [rbp - 0x168]
    r8 = v9400;

    // 0x18046f6b7: mov rcx, r8
    rcx = v13783;

    // 0x18046f6c8: mov rax, r8
    rax = v13783;

    // 0x18046f6ce: mov r13, rax
    r13 = v13795;

    // 0x18046f6d1: add rdx, rcx
    rdx = v13787;

    // 0x18046f6d4: mov r14, qword ptr [rbp - 0x90]
    r14 = v9387;

    // 0x18046f6df: add r15, rdx
    r15 = v13802;

    // 0x18046f6e2: mov r9, qword ptr [rbp - 0x48]
    r9 = v12469;

    // 0x18046f6ea: mov r11, r9
    r11 = v13826;

    // 0x18046f6fb: mov r10, r9
    r10 = v13835;

    // 0x18046f70c: mov rax, r9
    rax = v13835;

    // 0x18046f712: mov rcx, rax
    rcx = v13851;

    // 0x18046f715: add rdx, r10
    rdx = v13843;

    // 0x18046f71c: mov r10, r11
    r10 = v13866;

    // 0x18046f723: add r10, rdx
    r10 = v13858;

    // 0x18046f726: add rcx, r13
    rcx = v13800;

    // 0x18046f744: mov rax, r8
    rax = v13783;

    // 0x18046f747: mov rbx, r8
    rbx = v13783;

    // 0x18046f74d: mov r8, rax
    r8 = v13912;

    // 0x18046f750: add rdx, r13
    rdx = v13902;

    // 0x18046f757: add r15, rdx
    r15 = v13919;

    // 0x18046f768: mov rax, r9
    rax = v13835;

    // 0x18046f76e: mov r14, rax
    r14 = v13947;

    // 0x18046f771: add rdx, rsi
    rdx = v13939;

    // 0x18046f778: add r11, rdx
    r11 = v13954;

    // 0x18046f77b: add r8, rax
    r8 = v13947;

    // 0x18046f79b: add rcx, r8
    rcx = v14026;

    // 0x18046f7a1: mov r13, qword ptr [rbp - 0x10]
    r13 = v12564;

    // 0x18046f7a5: or r13, qword ptr [rbp - 0x50]
    r13 = v14046;

    // 0x18046f7ad: mov rax, rbx
    rax = v13910;

    // 0x18046f7bd: mov rsi, rax
    rsi = v14063;

    // 0x18046f7c0: add rdx, r12
    rdx = v14055;

    // 0x18046f7c3: mov rbx, qword ptr [rbp - 0x90]
    rbx = v9387;

    // 0x18046f7ce: add rbx, rdx
    rbx = v14070;

    // 0x18046f7d1: add rsi, r14
    rsi = v13952;

    // 0x18046f7d7: sub rsi, r8
    rsi = v14092;

    // 0x18046f7da: sbb rbx, r15
    rbx = v14100;

    // 0x18046f7dd: mov rax, r13
    rax = v14048;

    // 0x18046f7e7: or rdx, rbx
    rdx = v14126;

    // 0x18046f7ea: add rax, rcx
    rax = v14030;

    // 0x18046f7f0: mov r12, qword ptr [rbp - 0x80]
    r12 = v8921;

    // 0x18046f82c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9178;

    // 0x18046f83a: imul rdi, rax
    rdi = v14224;

    // 0x18046f850: sub rdi, rax
    rdi = v14226;

    // 0x18046f860: imul rcx, qword ptr [rbp - 0x20]
    rcx = v14254;

    // 0x18046f87a: sub rdi, rdx
    rdi = v14266;

    // 0x18046f88a: imul rsi, qword ptr [rbp - 0x28]
    rsi = v14298;

    // 0x18046f892: mov r8, rdi
    r8 = v14310;

    // 0x18046f8a7: add rax, qword ptr [rbp - 0x170]
    rax = v9225;

    // 0x18046f8b1: add rax, rdx
    rax = v14342;

    // 0x18046f8b7: add rax, rdi
    rax = v14358;

    // 0x18046f8d2: pop rbp
    rbp = v7969;

    // 0x1803bb974: mov rsp, r12
    rsp = v14158;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8291;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13062;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13296;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13475;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v8160;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8303;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8300;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v13586;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8495;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8297;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8294;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v7959;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13773;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v7969;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v8249;

    // 0x18012540a: mov rdi, r8
    rdi = v14424;

    // 0x18012540d: mov rsi, rcx
    rsi = v14432;

    // 0x18012541a: mov r10, r8
    r10 = v14424;

    // 0x18012541d: imul r10, rax
    r10 = 0x0;

    // 0x180125421: mov rbx, r10
    rbx = v14584;

    // 0x180125428: mov rcx, r10
    rcx = v14584;

    // 0x180125432: mov r8, rdx
    r8 = v14434;

    // 0x180125435: xor rbx, r10
    rbx = v14606;

    // 0x18012543c: xor rbx, rdi
    rbx = v14622;

    // 0x180125443: or r8, r9
    r8 = t264;

    // 0x18012545e: xor rcx, rdi
    rcx = v14653;

    // 0x180125461: xor rcx, rax
    rcx = v14655;

    // 0x18012546e: imul rax, rbx
    rax = 0x0;

    // 0x180125479: sub r9, rax
    r9 = v14675;

    // 0x18012547c: mov rdx, rsi
    rdx = v14578;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t265;
    *(uint8_t*)0x7fff001fee4e = t266;
    *(uint8_t*)0x7fff001fee4d = t267;
    *(uint8_t*)0x7fff001fee4c = t268;
    *(uint8_t*)0x7fff001fee4b = t269;
    *(uint8_t*)0x7fff001fee4a = t270;
    *(uint8_t*)0x7fff001fee49 = t271;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t272;
    *(uint8_t*)0x7fff001fee7e = t273;
    *(uint8_t*)0x7fff001fee7d = t274;
    *(uint8_t*)0x7fff001fee7c = t275;
    *(uint8_t*)0x7fff001fee7b = t276;
    *(uint8_t*)0x7fff001fee7a = t277;
    *(uint8_t*)0x7fff001fee79 = t278;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t279;
    *(uint8_t*)0x7fff001fee26 = t280;
    *(uint8_t*)0x7fff001fee25 = t281;
    *(uint8_t*)0x7fff001fee24 = t282;
    *(uint8_t*)0x7fff001fee23 = t283;
    *(uint8_t*)0x7fff001fee22 = t284;
    *(uint8_t*)0x7fff001fee21 = t285;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t286;
    *(uint8_t*)0x7fff001feebe = t287;
    *(uint8_t*)0x7fff001feebd = t288;
    *(uint8_t*)0x7fff001feebc = t289;
    *(uint8_t*)0x7fff001feebb = t290;
    *(uint8_t*)0x7fff001feeba = t291;
    *(uint8_t*)0x7fff001feeb9 = t292;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t293;
    *(uint8_t*)0x7fff001feec6 = t294;
    *(uint8_t*)0x7fff001feec5 = t295;
    *(uint8_t*)0x7fff001feec4 = t296;
    *(uint8_t*)0x7fff001feec3 = t297;
    *(uint8_t*)0x7fff001feec2 = t298;
    *(uint8_t*)0x7fff001feec1 = t299;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t300;
    *(uint8_t*)0x7fff001feee6 = t301;
    *(uint8_t*)0x7fff001feee5 = t302;
    *(uint8_t*)0x7fff001feee4 = t303;
    *(uint8_t*)0x7fff001feee3 = t304;
    *(uint8_t*)0x7fff001feee2 = t305;
    *(uint8_t*)0x7fff001feee1 = t306;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t307;
    *(uint8_t*)0x7fff001feefe = t308;
    *(uint8_t*)0x7fff001feefd = t309;
    *(uint8_t*)0x7fff001feefc = t310;
    *(uint8_t*)0x7fff001feefb = t311;
    *(uint8_t*)0x7fff001feefa = t312;
    *(uint8_t*)0x7fff001feef9 = t313;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t314;
    *(uint8_t*)0x7fff001fef0e = t315;
    *(uint8_t*)0x7fff001fef0d = t316;
    *(uint8_t*)0x7fff001fef0c = t317;
    *(uint8_t*)0x7fff001fef0b = t318;
    *(uint8_t*)0x7fff001fef0a = t319;
    *(uint8_t*)0x7fff001fef09 = t320;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t321;
    *(uint8_t*)0x7fff001fef36 = t322;
    *(uint8_t*)0x7fff001fef35 = t323;
    *(uint8_t*)0x7fff001fef34 = t324;
    *(uint8_t*)0x7fff001fef33 = t325;
    *(uint8_t*)0x7fff001fef32 = t326;
    *(uint8_t*)0x7fff001fef31 = t327;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t328;
    *(uint8_t*)0x7fff001fef66 = t329;
    *(uint8_t*)0x7fff001fef65 = t330;
    *(uint8_t*)0x7fff001fef64 = t331;
    *(uint8_t*)0x7fff001fef63 = t332;
    *(uint8_t*)0x7fff001fef62 = t333;
    *(uint8_t*)0x7fff001fef61 = t334;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t335;
    *(uint8_t*)0x7fff001fef7e = t336;
    *(uint8_t*)0x7fff001fef7d = t337;
    *(uint8_t*)0x7fff001fef7c = t338;
    *(uint8_t*)0x7fff001fef7b = t339;
    *(uint8_t*)0x7fff001fef7a = t340;
    *(uint8_t*)0x7fff001fef79 = t341;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t342;
    *(uint8_t*)0x7fff001fefbe = t343;
    *(uint8_t*)0x7fff001fefbd = t344;
    *(uint8_t*)0x7fff001fefbc = t345;
    *(uint8_t*)0x7fff001fefbb = t346;
    *(uint8_t*)0x7fff001fefba = t347;
    *(uint8_t*)0x7fff001fefb9 = t348;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803c6b72: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180218134: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180218145: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1805178ab: push rbp
    *(uint8_t*)0x7fff001fee37 = t342;
    *(uint8_t*)0x7fff001fee36 = t343;
    *(uint8_t*)0x7fff001fee35 = t344;
    *(uint8_t*)0x7fff001fee34 = t345;
    *(uint8_t*)0x7fff001fee33 = t346;
    *(uint8_t*)0x7fff001fee32 = t347;
    *(uint8_t*)0x7fff001fee31 = t348;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1805178dd: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x180517900: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf300ab1f111cccaf;

    // 0x180517907: mov dword ptr [rbp - 0x14], esi
    *(uint32_t*)0x7fff001fee1c = 0x1;

    // 0x180517916: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf300ab1f111cccb0;

    // 0x18051791d: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2887;

    // 0x180517936: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1a27323c5134352;

    // 0x18051793d: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2919;

    // 0x18051794b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1a27323c5134351;

    // 0x18051794e: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x180517973: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v2900;

    // 0x180517a14: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180517a1a: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x180517a50: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3056;

    // 0x180517a65: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180517a6c: mov dword ptr [rbp - 0x8c], edi
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180517a9c: mov dword ptr [rbp - 0x28], ebx
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180517ab5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180517abc: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x180517aca: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x180517af2: cmp qword ptr [rbp - 0x10], rdi
    *(bytes<0>*)<sym> = 0x504cf2d868652fb4;

    // 0x180517b06: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3429;

    // 0x180517b0e: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3444;

    // 0x180517b1a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t349;
    *(uint8_t*)0x7fff001fed26 = t350;
    *(uint8_t*)0x7fff001fed25 = t351;
    *(uint8_t*)0x7fff001fed24 = t352;
    *(uint8_t*)0x7fff001fed23 = t353;
    *(uint8_t*)0x7fff001fed22 = t354;
    *(uint8_t*)0x7fff001fed21 = t355;
    *(uint64_t*)0x7fff001fed20 = v3457;

    // 0x180517b26: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t356;
    *(uint8_t*)0x7fff001fed06 = t357;
    *(uint8_t*)0x7fff001fed05 = t358;
    *(uint8_t*)0x7fff001fed04 = t359;
    *(uint8_t*)0x7fff001fed03 = t360;
    *(uint8_t*)0x7fff001fed02 = t361;
    *(uint8_t*)0x7fff001fed01 = t362;
    *(uint64_t*)0x7fff001fed00 = v3470;

    // 0x180517b32: mov qword ptr [rbp - 0x148], rsi
    *(uint64_t*)0x7fff001fece8 = v3483;

    // 0x180517b3e: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t363;
    *(uint8_t*)0x7fff001fed86 = t364;
    *(uint8_t*)0x7fff001fed85 = t365;
    *(uint8_t*)0x7fff001fed84 = t366;
    *(uint8_t*)0x7fff001fed83 = t367;
    *(uint8_t*)0x7fff001fed82 = t368;
    *(uint8_t*)0x7fff001fed81 = t369;
    *(uint64_t*)0x7fff001fed80 = v3496;

    // 0x180517b4d: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t370;
    *(uint8_t*)0x7fff001fecf6 = t371;
    *(uint8_t*)0x7fff001fecf5 = t372;
    *(uint8_t*)0x7fff001fecf4 = t373;
    *(uint8_t*)0x7fff001fecf3 = t374;
    *(uint8_t*)0x7fff001fecf2 = t375;
    *(uint8_t*)0x7fff001fecf1 = t376;
    *(uint64_t*)0x7fff001fecf0 = v3509;

    // 0x180517b5c: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t377;
    *(uint8_t*)0x7fff001fecfe = t378;
    *(uint8_t*)0x7fff001fecfd = t379;
    *(uint8_t*)0x7fff001fecfc = t380;
    *(uint8_t*)0x7fff001fecfb = t381;
    *(uint8_t*)0x7fff001fecfa = t382;
    *(uint8_t*)0x7fff001fecf9 = t383;
    *(uint64_t*)0x7fff001fecf8 = v3522;

    // 0x180517b6b: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t384;
    *(uint8_t*)0x7fff001fedbe = t385;
    *(uint8_t*)0x7fff001fedbd = t386;
    *(uint8_t*)0x7fff001fedbc = t387;
    *(uint8_t*)0x7fff001fedbb = t388;
    *(uint8_t*)0x7fff001fedba = t389;
    *(uint8_t*)0x7fff001fedb9 = t390;
    *(uint64_t*)0x7fff001fedb8 = v3535;

    // 0x180517b77: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t391;
    *(uint8_t*)0x7fff001fed0e = t392;
    *(uint8_t*)0x7fff001fed0d = t393;
    *(uint8_t*)0x7fff001fed0c = t394;
    *(uint8_t*)0x7fff001fed0b = t395;
    *(uint8_t*)0x7fff001fed0a = t396;
    *(uint8_t*)0x7fff001fed09 = t397;
    *(uint64_t*)0x7fff001fed08 = v3548;

    // 0x180517b86: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t398;
    *(uint8_t*)0x7fff001fed2e = t399;
    *(uint8_t*)0x7fff001fed2d = t400;
    *(uint8_t*)0x7fff001fed2c = t401;
    *(uint8_t*)0x7fff001fed2b = t402;
    *(uint8_t*)0x7fff001fed2a = t403;
    *(uint8_t*)0x7fff001fed29 = t404;
    *(uint64_t*)0x7fff001fed28 = v3561;

    // 0x180517b9d: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3576;

    // 0x180517baf: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3591;

    // 0x180517bc0: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v3606;

    // 0x180517bc7: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v2982;

    // 0x180517be1: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v2673;

    // 0x180517c06: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t405;
    *(uint8_t*)0x7fff001fed16 = t406;
    *(uint8_t*)0x7fff001fed15 = t407;
    *(uint8_t*)0x7fff001fed14 = t408;
    *(uint8_t*)0x7fff001fed13 = t409;
    *(uint8_t*)0x7fff001fed12 = t410;
    *(uint8_t*)0x7fff001fed11 = t411;
    *(uint64_t*)0x7fff001fed10 = v3574;

    // 0x180517c40: mov eax, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x180517c42: and eax, edx
    *(bytes<0>*)<sym> = t413;

    // 0x180517c44: mov dword ptr [rbp - 0x60], eax
    *(uint8_t*)0x7fff001fedd3 = t414;
    *(uint8_t*)0x7fff001fedd2 = t415;
    *(uint8_t*)0x7fff001fedd1 = t416;
    *(uint32_t*)0x7fff001fedd0 = v3794;

    // 0x180517c47: lea eax, [rcx + 0x10]
    *(bytes<0>*)<sym> = t417;

    // 0x180517c4a: and eax, edx
    *(bytes<0>*)<sym> = t418;

    // 0x180517c52: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t419;
    *(uint8_t*)0x7fff001fed7e = t420;
    *(uint8_t*)0x7fff001fed7d = t421;
    *(uint8_t*)0x7fff001fed7c = t422;
    *(uint8_t*)0x7fff001fed7b = t423;
    *(uint8_t*)0x7fff001fed7a = t424;
    *(uint8_t*)0x7fff001fed79 = t425;
    *(uint64_t*)0x7fff001fed78 = v3743;

    // 0x180517c5d: mov ecx, r10d
    *(bytes<0>*)<sym> = t426;

    // 0x180517c60: and ecx, edx
    *(bytes<0>*)<sym> = t427;

    // 0x180517c62: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t428;
    *(uint8_t*)0x7fff001fedca = t429;
    *(uint8_t*)0x7fff001fedc9 = t430;
    *(uint32_t*)0x7fff001fedc8 = v3845;

    // 0x180517c67: cmp eax, 0x10
    *(bytes<0>*)<sym> = t431;

    // 0x180517c6d: lea edi, [rcx + r10]
    *(bytes<0>*)<sym> = t432;

    // 0x180517c81: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = t433;

    // 0x180517c8a: and edx, ecx
    *(bytes<0>*)<sym> = t434;

    // 0x180517c8c: add edx, esi
    *(bytes<0>*)<sym> = t435;

    // 0x180517cf2: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001fed57 = t436;
    *(uint8_t*)0x7fff001fed56 = t437;
    *(uint8_t*)0x7fff001fed55 = t438;
    *(uint8_t*)0x7fff001fed54 = t439;
    *(uint8_t*)0x7fff001fed53 = t440;
    *(uint8_t*)0x7fff001fed52 = t441;
    *(uint8_t*)0x7fff001fed51 = t442;
    *(uint64_t*)0x7fff001fed50 = v4087;

    // 0x180517cfd: lea eax, [r11 + 0x18]
    *(bytes<0>*)<sym> = t443;

    // 0x180517d06: and eax, ecx
    *(bytes<0>*)<sym> = t444;

    // 0x180517d0a: cmp eax, 0x18
    *(bytes<0>*)<sym> = t445;

    // 0x180517d10: lea edx, [rcx + r10]
    *(bytes<0>*)<sym> = t446;

    // 0x180517d20: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t447;

    // 0x180517d2a: and esi, ecx
    *(bytes<0>*)<sym> = t448;

    // 0x180517d2c: add esi, edi
    *(bytes<0>*)<sym> = t449;

    // 0x180517d6b: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001fed50 = v4253;

    // 0x180517deb: lea ecx, [r11 + 0x20]
    *(bytes<0>*)<sym> = t450;

    // 0x180517df4: and ecx, edi
    *(bytes<0>*)<sym> = t451;

    // 0x180517df6: cmp ecx, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t452;

    // 0x180517df9: mov edx, r10d
    *(bytes<0>*)<sym> = t426;

    // 0x180517dfc: adc edx, 0
    *(bytes<0>*)<sym> = t453;

    // 0x180517e08: and esi, edi
    *(bytes<0>*)<sym> = t454;

    // 0x180517e0a: cmp esi, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t455;

    // 0x180517e10: mov edx, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x180517e17: movzx edx, dx
    *(bytes<0>*)<sym> = t457;
    *(bytes<0>*)<sym> = t458;

    // 0x180517e75: lea ebx, [r11 + 0x30]
    *(bytes<0>*)<sym> = t459;

    // 0x180517e7e: and ebx, edx
    *(bytes<0>*)<sym> = t460;

    // 0x180517e82: cmp ebx, 0x30
    *(bytes<0>*)<sym> = t461;

    // 0x180517e88: add r10d, edx
    *(bytes<0>*)<sym> = t462;

    // 0x180517e97: test r10d, 0x7ffffff
    *(bytes<0>*)<sym> = t463;

    // 0x180517ea2: and esi, edx
    *(bytes<0>*)<sym> = t464;

    // 0x180517ea4: add esi, r8d
    *(bytes<0>*)<sym> = t465;

    // 0x180517ee6: movups xmmword ptr [rcx + rax], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x180517f34: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4879;

    // 0x180517f78: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v4966;

    // 0x180518087: cmp r9, rcx
    *(bytes<0>*)<sym> = t466;

    // 0x18051808e: and r15d, esi
    *(bytes<0>*)<sym> = t467;

    // 0x180518158: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5523;

    // 0x1805181b8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x81a55db9ac4838d7;

    // 0x1805181ef: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5700;

    // 0x1805181fd: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5731;

    // 0x18051820b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t468;
    *(uint8_t*)0x7fff001fedf6 = t469;
    *(uint8_t*)0x7fff001fedf5 = t470;
    *(uint8_t*)0x7fff001fedf4 = t471;
    *(uint8_t*)0x7fff001fedf3 = t472;
    *(uint8_t*)0x7fff001fedf2 = t473;
    *(uint8_t*)0x7fff001fedf1 = t474;
    *(uint64_t*)0x7fff001fedf0 = v5751;

    // 0x1805182d6: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t475;
    *(uint8_t*)0x7fff001fed3e = t476;
    *(uint8_t*)0x7fff001fed3d = t477;
    *(uint8_t*)0x7fff001fed3c = t478;
    *(uint8_t*)0x7fff001fed3b = t479;
    *(uint8_t*)0x7fff001fed3a = t480;
    *(uint8_t*)0x7fff001fed39 = t481;
    *(uint64_t*)0x7fff001fed38 = v5985;

    // 0x180518310: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v6063;

    // 0x180518330: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6105;

    // 0x18051834d: mov dword ptr [rbp - 0x84], ecx
    *(uint8_t*)0x7fff001fedac = t482;
    *(uint32_t*)0x7fff001fedac = t483;

    // 0x180518390: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6216;

    // 0x18051839f: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6245;

    // 0x1805183ac: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v6122;

    // 0x1805183f7: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6350;

    // 0x180518498: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6537;

    // 0x1805184d6: mov qword ptr [rbx + rcx], r12
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v6605;

    // 0x1805184f3: cmp r10, rax
    *(bytes<0>*)<sym> = t484;

    // 0x18051857c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t485;
    *(uint8_t*)0x7fff001fedee = t486;
    *(uint8_t*)0x7fff001feded = t487;
    *(uint8_t*)0x7fff001fedec = t488;
    *(uint8_t*)0x7fff001fedeb = t489;
    *(uint8_t*)0x7fff001fedea = t490;
    *(uint8_t*)0x7fff001fede9 = t491;
    *(uint64_t*)0x7fff001fede8 = v6823;

    // 0x1805185f6: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t492;
    *(uint8_t*)0x7fff001fee46 = t493;
    *(uint8_t*)0x7fff001fee45 = t494;
    *(uint8_t*)0x7fff001fee44 = t495;
    *(uint8_t*)0x7fff001fee43 = t496;
    *(uint8_t*)0x7fff001fee42 = t497;
    *(uint8_t*)0x7fff001fee41 = t498;
    *(uint64_t*)0x7fff001fee40 = v6831;

    // 0x180518631: mov qword ptr [r12 + 8], rsi
    *(uint64_t*)0x7fff001fee48 = v7006;

    // 0x180518647: mov qword ptr [r12 + 0x38], rcx
    *(uint64_t*)0x7fff001fee78 = v7070;

    // 0x18051868b: mov qword ptr [r12 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t499;
    *(uint8_t*)0x7fff001feebe = t500;
    *(uint8_t*)0x7fff001feebd = t501;
    *(uint8_t*)0x7fff001feebc = t502;
    *(uint8_t*)0x7fff001feebb = t503;
    *(uint8_t*)0x7fff001feeba = t504;
    *(uint8_t*)0x7fff001feeb9 = t505;
    *(uint64_t*)0x7fff001feeb8 = v7172;

    // 0x1805186c6: mov qword ptr [r12 + 0x80], r9
    *(uint64_t*)0x7fff001feec0 = v7259;

    // 0x1805186e3: mov qword ptr [r12 + 0xc8], rcx
    *(uint64_t*)0x7fff001fef08 = v7294;

    // 0x1805186f3: cmp qword ptr [rbp - 0xf8], 0
    *(bytes<0>*)<sym> = v5985;

    // 0x1805186fe: mov eax, dword ptr [rbp - 0x84]
    *(bytes<0>*)<sym> = t483;

    // 0x180518704: and eax, ecx
    *(bytes<0>*)<sym> = t506;

    // 0x180518706: or ebx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x180518722: and ecx, ebx
    *(bytes<0>*)<sym> = t508;

    // 0x180518724: and ecx, 1
    *(bytes<0>*)<sym> = t509;

    // 0x180518746: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t510;
    *(uint8_t*)0x7fff001fef7e = t511;
    *(uint8_t*)0x7fff001fef7d = t512;
    *(uint8_t*)0x7fff001fef7c = t513;
    *(uint8_t*)0x7fff001fef7b = t514;
    *(uint8_t*)0x7fff001fef7a = t515;
    *(uint8_t*)0x7fff001fef79 = t516;
    *(uint64_t*)0x7fff001fef78 = v7425;

    // 0x180518767: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v7461;

    // 0x18051880a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7653;

    // 0x18051882a: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t517;
    *(uint8_t*)0x7fff001fefe6 = t518;
    *(uint8_t*)0x7fff001fefe5 = t519;
    *(uint8_t*)0x7fff001fefe4 = t520;
    *(uint8_t*)0x7fff001fefe3 = t521;
    *(uint8_t*)0x7fff001fefe2 = t522;
    *(uint8_t*)0x7fff001fefe1 = t523;
    *(uint64_t*)0x7fff001fefe0 = v7684;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t524;
    *(uint8_t*)0x7fff001feff6 = t525;
    *(uint8_t*)0x7fff001feff5 = t526;
    *(uint8_t*)0x7fff001feff4 = t527;
    *(uint8_t*)0x7fff001feff3 = t528;
    *(uint8_t*)0x7fff001feff2 = t529;
    *(uint8_t*)0x7fff001feff1 = t530;
    *(uint64_t*)0x7fff001feff0 = v7935;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t531;
    *(uint8_t*)0x7fff001fefee = t532;
    *(uint8_t*)0x7fff001fefed = t533;
    *(uint8_t*)0x7fff001fefec = t534;
    *(uint8_t*)0x7fff001fefeb = t535;
    *(uint8_t*)0x7fff001fefea = t536;
    *(uint8_t*)0x7fff001fefe9 = t537;
    *(uint64_t*)0x7fff001fefe8 = v7939;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v7949;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t538;
    *(uint8_t*)0x7fff001fefde = t539;
    *(uint8_t*)0x7fff001fefdd = t540;
    *(uint8_t*)0x7fff001fefdc = t541;
    *(uint8_t*)0x7fff001fefdb = t542;
    *(uint8_t*)0x7fff001fefda = t543;
    *(uint8_t*)0x7fff001fefd9 = t544;
    *(uint64_t*)0x7fff001fefd8 = v7955;

    // 0x1800117e7: push rdi
    *(uint64_t*)0x7fff001fefd0 = v7913;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t545;
    *(uint8_t*)0x7fff001fefce = t546;
    *(uint8_t*)0x7fff001fefcd = t547;
    *(uint8_t*)0x7fff001fefcc = t548;
    *(uint8_t*)0x7fff001fefcb = t549;
    *(uint8_t*)0x7fff001fefca = t550;
    *(uint8_t*)0x7fff001fefc9 = t551;
    *(uint64_t*)0x7fff001fefc8 = v7947;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x2e48bbe28f5e03db;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v8071;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001ff0ff = 0xf5;
    *(uint8_t*)0x7fff001ff0fe = 0xfc;
    *(uint8_t*)0x7fff001ff0fd = 0xf7;
    *(uint8_t*)0x7fff001ff0fc = 0x3d;
    *(uint8_t*)0x7fff001ff0fb = 0xcf;
    *(uint8_t*)0x7fff001ff0fa = 0x12;
    *(uint8_t*)0x7fff001ff0f9 = 0xff;
    *(uint64_t*)0x7fff001ff0f8 = v8191;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint16_t*)0x7fff001ff0e0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x7f;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x1f;
    *(uint8_t*)0x7fff001fee49 = 0xf0;
    *(uint64_t*)0x7fff001fee48 = v8291;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v8247;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v8357;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v8224;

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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x1f;
    *(uint8_t*)0x7fff001fee29 = 0xf0;
    *(uint64_t*)0x7fff001fee28 = v8371;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t552;
    *(uint8_t*)0x7fff001fee26 = t553;
    *(uint8_t*)0x7fff001fee25 = t554;
    *(uint8_t*)0x7fff001fee24 = t555;
    *(uint8_t*)0x7fff001fee23 = t556;
    *(uint8_t*)0x7fff001fee22 = t557;
    *(uint8_t*)0x7fff001fee21 = t558;
    *(uint64_t*)0x7fff001fee20 = v8288;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v8482;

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
    *(uint64_t*)0x7fff001feeb8 = v8231;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t559;
    *(uint8_t*)0x7fff001feec6 = t560;
    *(uint8_t*)0x7fff001feec5 = t561;
    *(uint8_t*)0x7fff001feec4 = t562;
    *(uint8_t*)0x7fff001feec3 = t563;
    *(uint8_t*)0x7fff001feec2 = t564;
    *(uint8_t*)0x7fff001feec1 = t565;
    *(uint64_t*)0x7fff001feec0 = v8233;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0xd1;
    *(uint8_t*)0x7fff001feece = 0xb7;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0x1d;
    *(uint8_t*)0x7fff001feecb = 0x70;
    *(uint8_t*)0x7fff001feeca = 0xa1;
    *(uint8_t*)0x7fff001feec9 = 0xfc;
    *(uint64_t*)0x7fff001feec8 = v8160;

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
    *(uint8_t*)0x7fff001feee7 = t566;
    *(uint8_t*)0x7fff001feee6 = t567;
    *(uint8_t*)0x7fff001feee5 = t568;
    *(uint8_t*)0x7fff001feee4 = t569;
    *(uint8_t*)0x7fff001feee3 = t570;
    *(uint8_t*)0x7fff001feee2 = t571;
    *(uint8_t*)0x7fff001feee1 = t572;
    *(uint64_t*)0x7fff001feee0 = v8303;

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
    *(uint8_t*)0x7fff001feeff = t573;
    *(uint8_t*)0x7fff001feefe = t574;
    *(uint8_t*)0x7fff001feefd = t575;
    *(uint8_t*)0x7fff001feefc = t576;
    *(uint8_t*)0x7fff001feefb = t577;
    *(uint8_t*)0x7fff001feefa = t578;
    *(uint8_t*)0x7fff001feef9 = t579;
    *(uint64_t*)0x7fff001feef8 = v8300;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8498;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v8646;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v8263;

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
    *(uint8_t*)0x7fff001fef37 = t580;
    *(uint8_t*)0x7fff001fef36 = t581;
    *(uint8_t*)0x7fff001fef35 = t582;
    *(uint8_t*)0x7fff001fef34 = t583;
    *(uint8_t*)0x7fff001fef33 = t584;
    *(uint8_t*)0x7fff001fef32 = t585;
    *(uint8_t*)0x7fff001fef31 = t586;
    *(uint64_t*)0x7fff001fef30 = v8495;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8297;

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
    *(uint8_t*)0x7fff001fef67 = t587;
    *(uint8_t*)0x7fff001fef66 = t588;
    *(uint8_t*)0x7fff001fef65 = t589;
    *(uint8_t*)0x7fff001fef64 = t590;
    *(uint8_t*)0x7fff001fef63 = t591;
    *(uint8_t*)0x7fff001fef62 = t592;
    *(uint8_t*)0x7fff001fef61 = t593;
    *(uint64_t*)0x7fff001fef60 = v8294;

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
    *(uint8_t*)0x7fff001fef7f = t594;
    *(uint8_t*)0x7fff001fef7e = t595;
    *(uint8_t*)0x7fff001fef7d = t596;
    *(uint8_t*)0x7fff001fef7c = t597;
    *(uint8_t*)0x7fff001fef7b = t598;
    *(uint8_t*)0x7fff001fef7a = t599;
    *(uint8_t*)0x7fff001fef79 = t600;
    *(uint64_t*)0x7fff001fef78 = v7959;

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
    *(uint64_t*)0x7fff001fefb0 = v8659;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t601;
    *(uint8_t*)0x7fff001fefbe = t602;
    *(uint8_t*)0x7fff001fefbd = t603;
    *(uint8_t*)0x7fff001fefbc = t604;
    *(uint8_t*)0x7fff001fefbb = t605;
    *(uint8_t*)0x7fff001fefba = t606;
    *(uint8_t*)0x7fff001fefb9 = t607;
    *(uint64_t*)0x7fff001fefb8 = v7969;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v8249;

    // 0x1803d9e15: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8925;

    // 0x180af057a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8958;

    // 0x180af058b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8979;

    // 0x18046e74e: push rbp
    *(uint8_t*)0x7fff001fee37 = t601;
    *(uint8_t*)0x7fff001fee36 = t602;
    *(uint8_t*)0x7fff001fee35 = t603;
    *(uint8_t*)0x7fff001fee34 = t604;
    *(uint8_t*)0x7fff001fee33 = t605;
    *(uint8_t*)0x7fff001fee32 = t606;
    *(uint8_t*)0x7fff001fee31 = t607;
    *(uint64_t*)0x7fff001fee30 = v7969;

    // 0x18046e75d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x98;
    *(uint8_t*)0x7fff001fed9e = 0xcf;
    *(uint8_t*)0x7fff001fed9d = 0x66;
    *(uint8_t*)0x7fff001fed9c = 0xb0;
    *(uint8_t*)0x7fff001fed9b = 0x64;
    *(uint8_t*)0x7fff001fed9a = 0x1e;
    *(uint8_t*)0x7fff001fed99 = 0x64;
    *(uint64_t*)0x7fff001fed98 = v9040;

    // 0x18046e78d: cmp r14, rax
    *(bytes<0>*)<sym> = 0x899b897f67b7dd27;

    // 0x18046e794: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9083;

    // 0x18046e7a7: cmp r14, rax
    *(bytes<0>*)<sym> = 0x899b897f67b7dd28;

    // 0x18046e7cb: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9113;

    // 0x18046e7e1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9178;

    // 0x18046e7fb: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v8921;

    // 0x18046e804: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0xcf;
    *(uint8_t*)0x7fff001fecc6 = 0xe5;
    *(uint8_t*)0x7fff001fecc5 = 0xb3;
    *(uint8_t*)0x7fff001fecc4 = 0x7f;
    *(uint8_t*)0x7fff001fecc3 = 0xec;
    *(uint8_t*)0x7fff001fecc2 = 0xf2;
    *(uint8_t*)0x7fff001fecc1 = 0x9a;
    *(uint64_t*)0x7fff001fecc0 = v9225;

    // 0x18046e810: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf0;
    *(uint64_t*)0x7fff001fedc8 = v9244;

    // 0x18046e819: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9257;

    // 0x18046e825: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9270;

    // 0x18046e831: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v9283;

    // 0x18046e83d: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v9296;

    // 0x18046e849: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9309;

    // 0x18046e855: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xf0;
    *(uint64_t*)0x7fff001fece0 = v9322;

    // 0x18046e864: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t608;
    *(uint8_t*)0x7fff001fecde = t609;
    *(uint8_t*)0x7fff001fecdd = t610;
    *(uint8_t*)0x7fff001fecdc = t611;
    *(uint8_t*)0x7fff001fecdb = t612;
    *(uint8_t*)0x7fff001fecda = t613;
    *(uint8_t*)0x7fff001fecd9 = t614;
    *(uint64_t*)0x7fff001fecd8 = v9335;

    // 0x18046e873: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t615;
    *(uint8_t*)0x7fff001fedae = t616;
    *(uint8_t*)0x7fff001fedad = t617;
    *(uint8_t*)0x7fff001fedac = t618;
    *(uint8_t*)0x7fff001fedab = t619;
    *(uint8_t*)0x7fff001fedaa = t620;
    *(uint8_t*)0x7fff001feda9 = t621;
    *(uint64_t*)0x7fff001feda8 = v9348;

    // 0x18046e882: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x80;
    *(uint8_t*)0x7fff001fecd2 = 0x29;
    *(uint8_t*)0x7fff001fecd1 = 0x1f;
    *(uint64_t*)0x7fff001fecd0 = v9361;

    // 0x18046e891: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v9374;

    // 0x18046e89d: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9387;

    // 0x18046e8ac: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9400;

    // 0x18046e9b9: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x9a;
    *(uint8_t*)0x7fff001fecee = 0xcf;
    *(uint8_t*)0x7fff001feced = 0x42;
    *(uint8_t*)0x7fff001fecec = 0xf2;
    *(uint8_t*)0x7fff001feceb = 0x80;
    *(uint8_t*)0x7fff001fecea = 0x41;
    *(uint8_t*)0x7fff001fece9 = 0xe5;
    *(uint64_t*)0x7fff001fece8 = v9680;

    // 0x18046e9cd: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x96;
    *(uint8_t*)0x7fff001fecfe = 0xf1;
    *(uint8_t*)0x7fff001fecfd = 0xe3;
    *(uint8_t*)0x7fff001fecfc = 0x8f;
    *(uint8_t*)0x7fff001fecfb = 0x55;
    *(uint8_t*)0x7fff001fecfa = 0x83;
    *(uint8_t*)0x7fff001fecf9 = 0x88;
    *(uint64_t*)0x7fff001fecf8 = v9700;

    // 0x18046e9d7: mov qword ptr [rbp - 0x140], rbx
    *(uint8_t*)0x7fff001fecf7 = t622;
    *(uint8_t*)0x7fff001fecf6 = t623;
    *(uint8_t*)0x7fff001fecf5 = t624;
    *(uint8_t*)0x7fff001fecf4 = t625;
    *(uint8_t*)0x7fff001fecf3 = t626;
    *(uint8_t*)0x7fff001fecf2 = t627;
    *(uint8_t*)0x7fff001fecf1 = t628;
    *(uint64_t*)0x7fff001fecf0 = v9719;

    // 0x18046ea49: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x10;

    // 0x18046ea56: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18046ea69: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18046ea93: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x57;
    *(uint8_t*)0x7fff001fed46 = 0x9;
    *(uint8_t*)0x7fff001fed45 = 0xe4;
    *(uint8_t*)0x7fff001fed44 = 0x52;
    *(uint8_t*)0x7fff001fed43 = 0xac;
    *(uint8_t*)0x7fff001fed42 = 0x7b;
    *(uint8_t*)0x7fff001fed41 = 0x7a;
    *(uint64_t*)0x7fff001fed40 = v10003;

    // 0x18046eaa7: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10050;

    // 0x18046eaf3: cmp r14, r8
    *(bytes<0>*)<sym> = 0x2310a96c0cb9efc6;

    // 0x18046eb0a: cmp r14, r8
    *(bytes<0>*)<sym> = 0x52e71015da6b1a84;

    // 0x18046eb11: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v10172;

    // 0x18046eb19: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v10185;

    // 0x18046eb2a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x52e71015da6b1a83;

    // 0x18046eb36: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10153;

    // 0x18046eb57: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x18046ebdb: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v9767;

    // 0x18046ebe5: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10417;

    // 0x18046ebf3: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0xfa;
    *(uint8_t*)0x7fff001fedbe = 0x3e;
    *(uint8_t*)0x7fff001fedbd = 0x7a;
    *(uint8_t*)0x7fff001fedbc = 0x5c;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x30;
    *(uint8_t*)0x7fff001fedb9 = 0xb9;
    *(uint64_t*)0x7fff001fedb8 = v10265;

    // 0x18046ed4b: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v10837;

    // 0x18046ed8e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xab;
    *(uint8_t*)0x7fff001fed66 = 0x85;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0x85;
    *(uint8_t*)0x7fff001fed63 = 0x3;
    *(uint8_t*)0x7fff001fed62 = 0x71;
    *(uint8_t*)0x7fff001fed61 = 0xbe;
    *(uint64_t*)0x7fff001fed60 = v10915;

    // 0x18046edaf: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x76;
    *(uint8_t*)0x7fff001fed6e = 0xf9;
    *(uint8_t*)0x7fff001fed6d = 0x91;
    *(uint8_t*)0x7fff001fed6c = 0x75;
    *(uint8_t*)0x7fff001fed6b = 0x2b;
    *(uint8_t*)0x7fff001fed6a = 0xd6;
    *(uint8_t*)0x7fff001fed69 = 0x5d;
    *(uint64_t*)0x7fff001fed68 = v10955;

    // 0x18046edd0: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10989;

    // 0x18046ede2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v11006;

    // 0x18046ede9: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xf4;
    *(uint8_t*)0x7fff001fed0e = 0xa6;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0x7e;
    *(uint8_t*)0x7fff001fed0b = 0xbf;
    *(uint8_t*)0x7fff001fed0a = 0x28;
    *(uint8_t*)0x7fff001fed09 = 0x57;
    *(uint64_t*)0x7fff001fed08 = v11021;

    // 0x18046ee0c: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18046ee5c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xd5;
    *(uint8_t*)0x7fff001fed7e = 0x60;
    *(uint8_t*)0x7fff001fed7d = 0x4b;
    *(uint8_t*)0x7fff001fed7c = 0x88;
    *(uint8_t*)0x7fff001fed7b = 0x2;
    *(uint8_t*)0x7fff001fed7a = 0x9c;
    *(uint8_t*)0x7fff001fed79 = 0xb5;
    *(uint64_t*)0x7fff001fed78 = v11150;

    // 0x18046ee66: mov byte ptr [rbp - 4], dl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18046eea5: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x53;
    *(uint8_t*)0x7fff001fed86 = 0x1e;
    *(uint8_t*)0x7fff001fed85 = 0x30;
    *(uint8_t*)0x7fff001fed84 = 0xb3;
    *(uint8_t*)0x7fff001fed83 = 0x63;
    *(uint8_t*)0x7fff001fed82 = 0xb5;
    *(uint8_t*)0x7fff001fed81 = 0x7b;
    *(uint64_t*)0x7fff001fed80 = v11234;

    // 0x18046eeaf: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x18046eef0: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x40;
    *(uint8_t*)0x7fff001fed8e = 0xba;
    *(uint8_t*)0x7fff001fed8d = 0xce;
    *(uint8_t*)0x7fff001fed8c = 0x1f;
    *(uint8_t*)0x7fff001fed8b = 0x9a;
    *(uint8_t*)0x7fff001fed8a = 0xa5;
    *(uint8_t*)0x7fff001fed89 = 0xcb;
    *(uint64_t*)0x7fff001fed88 = v11325;

    // 0x18046eefa: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x18046efb3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11552;

    // 0x18046efbb: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v11570;

    // 0x18046efe6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11620;

    // 0x18046efff: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v11646;

    // 0x18046f03d: mov dword ptr [rcx + r8], r14d
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x0;
    *(uint32_t*)0x7fff001fecb0 = 0x0;

    // 0x18046f05a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x770e444c4158cf16;

    // 0x18046f09d: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11804;

    // 0x18046f0c6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11870;

    // 0x18046f145: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12016;

    // 0x18046f15d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7993c63e25b52c86;

    // 0x18046f19d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa26005a01fd0b16e;

    // 0x18046f1b1: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11905;

    // 0x18046f1ef: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3f629bdcbcd701e5;

    // 0x18046f269: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12377;

    // 0x18046f273: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x65;
    *(uint8_t*)0x7fff001fedde = 0x40;
    *(uint8_t*)0x7fff001feddd = 0x81;
    *(uint8_t*)0x7fff001feddc = 0x9f;
    *(uint8_t*)0x7fff001feddb = 0x5;
    *(uint8_t*)0x7fff001fedda = 0x53;
    *(uint8_t*)0x7fff001fedd9 = 0x5e;
    *(uint64_t*)0x7fff001fedd8 = v12401;

    // 0x18046f283: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12438;

    // 0x18046f29c: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12469;

    // 0x18046f2e0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12564;

    // 0x18046f355: mov qword ptr [rbx], r10
    *(uint8_t*)0x7fff001fee47 = 0x65;
    *(uint8_t*)0x7fff001fee46 = 0x40;
    *(uint8_t*)0x7fff001fee45 = 0x81;
    *(uint8_t*)0x7fff001fee44 = 0x9f;
    *(uint8_t*)0x7fff001fee43 = 0x5;
    *(uint8_t*)0x7fff001fee42 = 0x53;
    *(uint8_t*)0x7fff001fee41 = 0x5e;
    *(uint64_t*)0x7fff001fee40 = v12409;

    // 0x18046f358: mov qword ptr [rbx + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v12660;

    // 0x18046f397: mov qword ptr [rbx + 0x20], rcx
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v12675;

    // 0x18046f3ba: mov qword ptr [rbx + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v12773;

    // 0x18046f3be: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v12786;

    // 0x18046f487: mov qword ptr [rbx + 0x38], r13
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v13062;

    // 0x18046f539: mov qword ptr [rbx + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t629;
    *(uint8_t*)0x7fff001feebe = t630;
    *(uint8_t*)0x7fff001feebd = t631;
    *(uint8_t*)0x7fff001feebc = t632;
    *(uint8_t*)0x7fff001feebb = t633;
    *(uint8_t*)0x7fff001feeba = t634;
    *(uint8_t*)0x7fff001feeb9 = t635;
    *(uint64_t*)0x7fff001feeb8 = v13296;

    // 0x18046f5bc: mov qword ptr [rbx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v13475;

    // 0x18046f60f: mov qword ptr [r14 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t636;
    *(uint8_t*)0x7fff001fef0e = t637;
    *(uint8_t*)0x7fff001fef0d = t638;
    *(uint8_t*)0x7fff001fef0c = t639;
    *(uint8_t*)0x7fff001fef0b = t640;
    *(uint8_t*)0x7fff001fef0a = t641;
    *(uint8_t*)0x7fff001fef09 = t642;
    *(uint64_t*)0x7fff001fef08 = v13586;

    // 0x18046f7f4: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x7f;
    *(uint8_t*)0x7fff001fefb3 = 0xff;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xff;
    *(uint64_t*)0x7fff001fefb0 = v13773;

    // 0x18046f7fc: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14142;

    // 0x18046f804: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v14150;

    // 0x18046f824: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14203;

    // 0x1803bb977: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb9;
    *(uint64_t*)0x7fff001fee38 = 0x1803bb97c;

    // 0x1803bb984: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xb9;
    *(uint64_t*)0x7fff001feff8 = 0x1803bb989;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t643;
    *(uint8_t*)0x7fff001feff6 = t644;
    *(uint8_t*)0x7fff001feff5 = t645;
    *(uint8_t*)0x7fff001feff4 = t646;
    *(uint8_t*)0x7fff001feff3 = t647;
    *(uint8_t*)0x7fff001feff2 = t648;
    *(uint8_t*)0x7fff001feff1 = t649;
    *(uint64_t*)0x7fff001feff0 = v14440;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t650;
    *(uint8_t*)0x7fff001fefee = t651;
    *(uint8_t*)0x7fff001fefed = t652;
    *(uint8_t*)0x7fff001fefec = t653;
    *(uint8_t*)0x7fff001fefeb = t654;
    *(uint8_t*)0x7fff001fefea = t655;
    *(uint8_t*)0x7fff001fefe9 = t656;
    *(uint64_t*)0x7fff001fefe8 = v14444;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t657;
    *(uint8_t*)0x7fff001fefe6 = t658;
    *(uint8_t*)0x7fff001fefe5 = t659;
    *(uint8_t*)0x7fff001fefe4 = t660;
    *(uint8_t*)0x7fff001fefe3 = t661;
    *(uint8_t*)0x7fff001fefe2 = t662;
    *(uint8_t*)0x7fff001fefe1 = t663;
    *(uint64_t*)0x7fff001fefe0 = v14460;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x7f;
    *(uint8_t*)0x7fff001fefdc = 0xff;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x1f;
    *(uint8_t*)0x7fff001fefd9 = 0xf0;
    *(uint64_t*)0x7fff001fefd8 = v14418;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t664;
    *(uint8_t*)0x7fff001fefd6 = t665;
    *(uint8_t*)0x7fff001fefd5 = t666;
    *(uint8_t*)0x7fff001fefd4 = t667;
    *(uint8_t*)0x7fff001fefd3 = t668;
    *(uint8_t*)0x7fff001fefd2 = t669;
    *(uint8_t*)0x7fff001fefd1 = t670;
    *(uint64_t*)0x7fff001fefd0 = v14474;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t671;
    *(uint8_t*)0x7fff001fefce = t672;
    *(uint8_t*)0x7fff001fefcd = t673;
    *(uint8_t*)0x7fff001fefcc = t674;
    *(uint8_t*)0x7fff001fefcb = t675;
    *(uint8_t*)0x7fff001fefca = t676;
    *(uint8_t*)0x7fff001fefc9 = t677;
    *(uint64_t*)0x7fff001fefc8 = v14452;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a634b: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
