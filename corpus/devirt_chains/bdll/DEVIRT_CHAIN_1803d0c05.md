# Devirtualized pseudocode — chain bdll_1803d0c05

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d0c05` |
| seed | `0x7bd15092d87ecbac` |
| insns_emulated | `1389` |
| expected_insns | `4069` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x1803f8d2f)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f8d2f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1236 |
| raw mem_writes | 1488 |
| stmts after lifting | 2724 |
| constant-only writes before fold | 1358 |
| constant-only writes after fold  | 1358 |
| byte-stores coalesced | 146 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 25 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xeac00006
   rcx = 0x167ddaa85f85f32d
   rdx = 0x7fff001fee40
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803f8d2f
```

## CSE common sub-expressions

```
    t1 = (0x4 + v3937)
    t2 = (v3937 >> 0x26)
    t3 = (v3939 & v3948)
    t4 = zext<?>(v3965)
    t5 = (v3966 << 0x26)
    t6 = (v3987 | v3950)
    t7 = (v4003 - v3994)
    t8 = (v3994 + v4015)
    t9 = zext<?>(v4042)
   t10 = zext<?>(v4045)
   t11 = zext<?>(v4064)
   t12 = zext<?>(v4067)
   t13 = (v4075 >> 0x16)
   t14 = zext<?>(v4084)
   t15 = zext<?>(v4087)
   t16 = concat(0x0, ((v4111 == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v4119)
   t18 = (v4122 << 0x16)
   t19 = (v4068 | v4124)
   t20 = (v4040 >> 0x2c)
   t21 = concat(0x0, ((v4157 == 1) ? 0x1 : 0x0))
   t22 = zext<?>(v4161)
   t23 = zext<?>(v4169)
   t24 = (v4170 << 0x2c)
   t25 = (v4131 & v4185)
   t26 = (v4187 - v4001)
   t27 = zext<?>(v4202)
   t28 = (v4207 ^ v4205)
   t29 = (v4209 * v4205)
   t30 = (v4220 >> 0x3c)
   t31 = (v4229 >> 0x20)
   t32 = (v4231 >> (zext<64>(extract<7:0>(v4222)) & 0x3f))
   t33 = (v4194 + v4178)
   t34 = (v4238 ^ v4216)
   t35 = (v4253 * v4205)
   t36 = (v4266 ^ v4264)
   t37 = (v4268 * v4264)
   t38 = (v4279 >> 0x3c)
   t39 = (v4288 >> 0x20)
   t40 = (v4290 >> (zext<64>(extract<7:0>(v4281)) & 0x3f))
   t41 = (v4297 ^ v4275)
   t42 = (v4304 * v4264)
   t43 = (v4260 ^ v4311)
   t44 = (v4324 ^ v4315)
   t45 = (v4335 ^ v4333)
   t46 = (v4337 * v4333)
   t47 = (v4348 >> 0x3c)
   t48 = (v4357 >> 0x20)
   t49 = (v4359 >> (zext<64>(extract<7:0>(v4350)) & 0x3f))
   t50 = (v4366 ^ v4344)
   t51 = (v4373 * v4333)
   t52 = (v4380 ^ v4322)
   t53 = (v4404 ^ v4384)
   t54 = (v4406 | v4326)
   t55 = concat(0x0, ((v4425 == 1) ? 0x1 : 0x0))
   t56 = (v4431 ^ v4429)
   t57 = (v4433 * v4429)
   t58 = (v4444 >> 0x3c)
   t59 = (v4453 >> 0x20)
   t60 = (v4455 >> (zext<64>(extract<7:0>(v4446)) & 0x3f))
   t61 = (v4462 ^ v4440)
   t62 = (v4469 * v4429)
   t63 = (v4476 ^ v4391)
   t64 = concat(0x0, ((v4495 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v4501)
   t66 = (v4509 * v4245)
   t67 = (v4522 + v4005)
   t68 = (v4526 - v4015)
   t69 = zext<?>(v4562)
   t70 = zext<?>(v4567)
   t71 = zext<?>(v4583)
   t72 = (v4584 << 0x16)
   t73 = (v4568 | v4594)
   t74 = zext<?>(v4608)
   t75 = zext<?>(v4624)
   t76 = (v4601 & v4633)
   t77 = (v4635 - v4546)
   t78 = (v4625 << 0x2c)
   t79 = (v4642 + v4650)
   t80 = (v4669 ^ v4665)
   t81 = (v4671 * v4665)
   t82 = (v4682 >> 0x3c)
   t83 = (v4691 >> 0x20)
   t84 = (v4693 >> (zext<64>(extract<7:0>(v4684)) & 0x3f))
   t85 = (v4700 ^ v4678)
   t86 = (v4203 ^ v4714)
   t87 = (v4716 * v4714)
   t88 = (v4727 >> 0x3c)
   t89 = (v4736 >> 0x20)
   t90 = (v4738 >> (zext<64>(extract<7:0>(v4729)) & 0x3f))
   t91 = (v4707 * v4665)
   t92 = (v4745 ^ v4723)
   t93 = (v4756 * v4714)
   t94 = (v4752 ^ v4763)
   t95 = (v4774 ^ v4767)
   t96 = concat(0x0, ((v4788 == 0) ? 0x1 : 0x0))
   t97 = (v4805 ^ v4803)
   t98 = (v4818 * v4803)
   t99 = (v4829 >> 0x3c)
  t100 = (v4838 >> 0x20)
  t101 = (v4840 >> (zext<64>(extract<7:0>(v4831)) & 0x3f))
  t102 = (v4847 ^ v4825)
  t103 = (v4854 * v4803)
  t104 = (v4861 ^ v4763)
  t105 = (v4872 ^ v4865)
  t106 = concat(0x0, ((v4886 == 0) ? 0x1 : 0x0))
  t107 = (v4881 | v4783)
  t108 = concat(0x0, ((v4913 == 1) ? 0x1 : 0x0))
  t109 = (v4951 ^ v4949)
  t110 = (v4953 * v4949)
  t111 = (v4964 >> 0x3c)
  t112 = (v4973 >> 0x20)
  t113 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
  t114 = (v4982 ^ v4960)
  t115 = (v5002 * v4949)
  t116 = (v5009 ^ v4763)
  t117 = concat(0x0, ((v5035 == 0) ? 0x1 : 0x0))
  t118 = concat(0x0, ((v5035 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v5073)
  t120 = zext<?>(v5092)
  t121 = (v5093 * v4657)
  t122 = (v5100 + v4552)
  t123 = (v5469 ^ v5465)
  t124 = (v5471 * v5465)
  t125 = (v5482 >> 0x3c)
  t126 = (v5491 >> 0x20)
  t127 = (v5493 >> (zext<64>(extract<7:0>(v5484)) & 0x3f))
  t128 = (v5500 ^ v5478)
  t129 = (v5516 ^ v5514)
  t130 = (v5518 * v5514)
  t131 = (v5529 >> 0x3c)
  t132 = (v5538 >> 0x20)
  t133 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
  t134 = (v5507 * v5465)
  t135 = (v5547 ^ v5525)
  t136 = (v5558 * v5514)
  t137 = (v5565 ^ v5554)
  t138 = (v5578 ^ v5576)
  t139 = (v5580 * v5576)
  t140 = (v5591 >> 0x3c)
  t141 = (v5600 >> 0x20)
  t142 = (v5602 >> (zext<64>(extract<7:0>(v5593)) & 0x3f))
  t143 = (v5616 ^ v5569)
  t144 = (v5609 ^ v5587)
  t145 = (v5625 * v5576)
  t146 = (v5632 ^ v5554)
  t147 = (v5643 ^ v5636)
  t148 = (v5645 | v5618)
  t149 = concat(0x0, ((v5702 == 1) ? 0x1 : 0x0))
  t150 = (v5708 ^ v5706)
  t151 = (v5712 * v5706)
  t152 = (v5723 >> 0x3c)
  t153 = (v5732 >> 0x20)
  t154 = (v5734 >> (zext<64>(extract<7:0>(v5725)) & 0x3f))
  t155 = (v5741 ^ v5719)
  t156 = (v5748 * v5706)
  t157 = (v5755 ^ v5554)
  t158 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
  t159 = (v5789 ^ v5787)
  t160 = (v5791 * v5787)
  t161 = (v5802 >> 0x3c)
  t162 = (v5811 >> 0x20)
  t163 = (v5813 >> (zext<64>(extract<7:0>(v5804)) & 0x3f))
  t164 = zext<?>(v5829)
  t165 = (v5820 ^ v5798)
  t166 = (v5848 * v5787)
  t167 = (v5855 ^ v5554)
  t168 = (v5956 + v5899)
  t169 = (v5958 + v5952)
  t170 = (v5966 * v5830)
  t171 = (v5952 - v5974)
  t172 = (v5999 + v5989)
  t173 = (v6019 - v6015)
  t174 = (v6029 + v6021)
  t175 = (v6041 ^ v6039)
  t176 = (v6043 * v6039)
  t177 = (v6054 >> 0x3c)
  t178 = (v6063 >> 0x20)
  t179 = (v6065 >> (zext<64>(extract<7:0>(v6056)) & 0x3f))
  t180 = (v6072 ^ v6050)
  t181 = (v6079 * v6039)
  t182 = (v6086 ^ v4763)
  t183 = (v6090 + v5989)
  t184 = (v6123 - v6015)
  t185 = (v6147 + v6139)
  t186 = (v5989 + v6561)
  t187 = (v6579 - v6015)
  t188 = (v6605 + v6597)
  t189 = (v6617 ^ v6615)
  t190 = (v6619 * v6615)
  t191 = (v6630 >> 0x3c)
  t192 = (v6639 >> 0x20)
  t193 = (v6641 >> (zext<64>(extract<7:0>(v6632)) & 0x3f))
  t194 = (v6648 ^ v6626)
  t195 = (v6664 * v6615)
  t196 = (v6671 ^ v4322)
  t197 = (v6675 + v5989)
  t198 = (v6682 - v6015)
  t199 = (v6739 + v6731)
  t200 = (v6749 + v5974)
  t201 = (v6757 + v6015)
  t202 = (v6797 + v6789)
  t203 = (v6832 * v6834)
  t204 = (v6858 - v6885)
  t205 = -(v6885)
  t206 = (v6915 | v6917)
  t207 = (v6897 * v6977)
  t208 = (v6889 + v6995)
  t209 = (v6905 - v6995)
  t210 = (v7292 * v7294)
  t211 = (v7294 + v7156)
  t212 = (v7308 * v6917)
  t213 = (v7156 - v7310)
  t214 = (v7284 + v7314)
  t215 = (v7296 + v7314)
  t216 = (v7334 - v7330)
  t217 = (v7358 + v7314)
  t218 = (v7365 - v7330)
  t219 = (v7389 + v7381)
  t220 = (v7300 - v7310)
  t221 = (v7399 - v7330)
  t222 = (v7310 + v7136)
  t223 = (v7314 + v6159)
  t224 = (v7423 - v7330)
  t225 = (v7415 + v7330)
  t226 = (v7569 | v5445)
  t227 = (v7587 * v7585)
  t228 = (v7550 + v7589)
  t229 = (v7604 - v7602)
  t230 = (v7606 + v7595)
  t231 = (v7622 * v7583)
  t232 = (v7628 - v7589)
  t233 = (v7656 + v7648)
  t234 = (v7668 - v7602)
  t235 = (v7585 - v7685)
  t236 = (v7743 + v7735)
  t237 = (v7996 * v7998)
  t238 = (v8012 - v8020)
  t239 = (v8024 * v7864)
  t240 = (v8036 + v8032)
  t241 = (v8063 | v4790)
  t242 = (v8072 | v8065)
  t243 = (v8081 - v8083)
  t244 = (v8074 | v7932)
  t245 = (v8085 * v8102)
  t246 = (v8120 + v8083)
  t247 = concat(extract<63:8>(v8124), 0x1)
  t248 = (v8219 - v8221)
  t249 = (v8252 | v5445)
  t250 = (v8268 * v8270)
  t251 = (v8259 * v8270)
  t252 = (v8282 * v8280)
  t253 = (v8286 + v8272)
  t254 = (v8307 * v8270)
  t255 = (v8309 + v8300)
  t256 = (v8284 * v8266)
  t257 = (v8325 + v8313)
  t258 = (v8335 * v8280)
  t259 = (v8327 + v8321)
  t260 = (v8337 + v8321)
  t261 = (v7576 * v8486)
  t262 = (v8466 - v8494)
  t263 = (v8478 + v8498)
  t264 = (v8522 ^ v8518)
  t265 = (v8524 * v8518)
  t266 = (v8535 >> 0x3c)
  t267 = (v8544 >> 0x20)
  t268 = (v8546 >> (zext<64>(extract<7:0>(v8537)) & 0x3f))
  t269 = (v8486 - v8494)
  t270 = (v8520 ^ v8576)
  t271 = (v8578 * v8576)
  t272 = (v8589 >> 0x3c)
  t273 = (v8598 >> 0x20)
  t274 = (v8600 >> (zext<64>(extract<7:0>(v8591)) & 0x3f))
  t275 = (v8553 ^ v8531)
  t276 = (v8614 * v8518)
  t277 = (v8607 ^ v8585)
  t278 = (v8625 * v8576)
  t279 = (v8632 ^ v8621)
  t280 = (v8643 ^ v8636)
  t281 = (v8652 + v8645)
  t282 = (v8662 + v8498)
  t283 = zext<?>(v8720)
  t284 = zext<?>(v8723)
  t285 = (v8751 >> 0x16)
  t286 = concat(0x0, (((~(v8769) & ~(v8773)) == 1) ? 0x1 : 0x0))
  t287 = zext<?>(v8777)
  t288 = zext<?>(v8786)
  t289 = zext<?>(v8795)
  t290 = (v8787 << 0x16)
  t291 = (v8724 | v8803)
  t292 = (v8654 >> 0x2c)
  t293 = zext<?>(v8831)
  t294 = concat(0x0, (((~(v8849) & ~(v8853)) == 1) ? 0x1 : 0x0))
  t295 = concat(0x0, ((v8869 == 1) ? 0x1 : 0x0))
  t296 = zext<?>(v8873)
  t297 = zext<?>(v8881)
  t298 = zext<?>(v8889)
  t299 = (v8810 & v8898)
  t300 = (v8890 << 0x2c)
  t301 = (v8900 + v8907)
  t302 = (v8914 + v8498)
  t303 = (v8494 + v8449)
  t304 = (v9011 - v9004)
  t305 = (v9021 + v9013)
  t306 = (v9023 * v8102)
  t307 = (v9037 + v9031)
  t308 = (v9303 * v6919)
  t309 = (v9297 - v9311)
  t310 = (v9323 + v9315)
  t311 = (v9345 + v9337)
  t312 = (v9369 + v9361)
  t313 = (v9395 + v9393)
  t314 = (v9432 * v9425)
  t315 = (v9438 + v9434)
  t316 = (v9465 + v9463)
  t317 = (v9475 + v9467)
  t318 = (v9477 + v9276)
  t319 = (v9485 * v5830)
  t320 = (v9276 - v9493)
  t321 = (v9509 + v9517)
  t322 = (v9537 - v9539)
  t323 = (v9541 - v9533)
  t324 = (v9557 + v9549)
  t325 = (v9517 + v6561)
  t326 = (v9571 - v9533)
  t327 = (v9595 + v9587)
  t328 = (v9609 + v9493)
  t329 = (v9617 + v9533)
  t330 = (v9641 + v9633)
  t331 = (v9695 + v9311)
  t332 = (v9745 + v9743)
  t333 = (v9747 + v6813)
  t334 = extract<63:56>(v2059)
  t335 = extract<55:48>(v2059)
  t336 = extract<47:40>(v2059)
  t337 = extract<39:32>(v2059)
  t338 = extract<31:24>(v2059)
  t339 = extract<23:16>(v2059)
  t340 = extract<15:8>(v2059)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2056)
  t349 = extract<55:48>(v2056)
  t350 = extract<47:40>(v2056)
  t351 = extract<39:32>(v2056)
  t352 = extract<31:24>(v2056)
  t353 = extract<23:16>(v2056)
  t354 = extract<15:8>(v2056)
  t355 = extract<63:56>(v2048)
  t356 = extract<55:48>(v2048)
  t357 = extract<47:40>(v2048)
  t358 = extract<39:32>(v2048)
  t359 = extract<31:24>(v2048)
  t360 = extract<23:16>(v2048)
  t361 = extract<15:8>(v2048)
  t362 = extract<63:56>(v2049)
  t363 = extract<55:48>(v2049)
  t364 = extract<47:40>(v2049)
  t365 = extract<39:32>(v2049)
  t366 = extract<31:24>(v2049)
  t367 = extract<23:16>(v2049)
  t368 = extract<15:8>(v2049)
  t369 = extract<63:56>(v2055)
  t370 = extract<55:48>(v2055)
  t371 = extract<47:40>(v2055)
  t372 = extract<39:32>(v2055)
  t373 = extract<31:24>(v2055)
  t374 = extract<23:16>(v2055)
  t375 = extract<15:8>(v2055)
  t376 = extract<63:56>(v2054)
  t377 = extract<55:48>(v2054)
  t378 = extract<47:40>(v2054)
  t379 = extract<39:32>(v2054)
  t380 = extract<31:24>(v2054)
  t381 = extract<23:16>(v2054)
  t382 = extract<15:8>(v2054)
  t383 = extract<63:56>(v2051)
  t384 = extract<55:48>(v2051)
  t385 = extract<47:40>(v2051)
  t386 = extract<39:32>(v2051)
  t387 = extract<31:24>(v2051)
  t388 = extract<23:16>(v2051)
  t389 = extract<15:8>(v2051)
  t390 = extract<63:56>(v2247)
  t391 = extract<55:48>(v2247)
  t392 = extract<47:40>(v2247)
  t393 = extract<39:32>(v2247)
  t394 = extract<31:24>(v2247)
  t395 = extract<23:16>(v2247)
  t396 = extract<15:8>(v2247)
  t397 = extract<63:56>(v2058)
  t398 = extract<55:48>(v2058)
  t399 = extract<47:40>(v2058)
  t400 = extract<39:32>(v2058)
  t401 = extract<31:24>(v2058)
  t402 = extract<23:16>(v2058)
  t403 = extract<15:8>(v2058)
  t404 = extract<63:56>(v2053)
  t405 = extract<55:48>(v2053)
  t406 = extract<47:40>(v2053)
  t407 = extract<39:32>(v2053)
  t408 = extract<31:24>(v2053)
  t409 = extract<23:16>(v2053)
  t410 = extract<15:8>(v2053)
  t411 = extract<63:56>(v2057)
  t412 = extract<55:48>(v2057)
  t413 = extract<47:40>(v2057)
  t414 = extract<39:32>(v2057)
  t415 = extract<31:24>(v2057)
  t416 = extract<23:16>(v2057)
  t417 = extract<15:8>(v2057)
  t418 = extract<63:56>(v3228)
  t419 = extract<55:48>(v3228)
  t420 = extract<47:40>(v3228)
  t421 = extract<39:32>(v3228)
  t422 = extract<31:24>(v3228)
  t423 = extract<23:16>(v3228)
  t424 = extract<15:8>(v3228)
  t425 = extract<63:56>(v3241)
  t426 = extract<55:48>(v3241)
  t427 = extract<47:40>(v3241)
  t428 = extract<39:32>(v3241)
  t429 = extract<31:24>(v3241)
  t430 = extract<23:16>(v3241)
  t431 = extract<15:8>(v3241)
  t432 = extract<63:56>(v3267)
  t433 = extract<55:48>(v3267)
  t434 = extract<47:40>(v3267)
  t435 = extract<39:32>(v3267)
  t436 = extract<31:24>(v3267)
  t437 = extract<23:16>(v3267)
  t438 = extract<15:8>(v3267)
  t439 = extract<63:56>(v3280)
  t440 = extract<55:48>(v3280)
  t441 = extract<47:40>(v3280)
  t442 = extract<39:32>(v3280)
  t443 = extract<31:24>(v3280)
  t444 = extract<23:16>(v3280)
  t445 = extract<15:8>(v3280)
  t446 = extract<63:56>(v3308)
  t447 = extract<55:48>(v3308)
  t448 = extract<47:40>(v3308)
  t449 = extract<39:32>(v3308)
  t450 = extract<31:24>(v3308)
  t451 = extract<23:16>(v3308)
  t452 = extract<15:8>(v3308)
  t453 = extract<63:56>(v3323)
  t454 = extract<55:48>(v3323)
  t455 = extract<47:40>(v3323)
  t456 = extract<39:32>(v3323)
  t457 = extract<31:24>(v3323)
  t458 = extract<23:16>(v3323)
  t459 = extract<15:8>(v3323)
  t460 = extract<63:56>(v3336)
  t461 = extract<55:48>(v3336)
  t462 = extract<47:40>(v3336)
  t463 = extract<39:32>(v3336)
  t464 = extract<31:24>(v3336)
  t465 = extract<23:16>(v3336)
  t466 = extract<15:8>(v3336)
  t467 = extract<63:56>(v3362)
  t468 = extract<55:48>(v3362)
  t469 = extract<47:40>(v3362)
  t470 = extract<39:32>(v3362)
  t471 = extract<31:24>(v3362)
  t472 = extract<23:16>(v3362)
  t473 = extract<15:8>(v3362)
  t474 = extract<63:56>(v3375)
  t475 = extract<55:48>(v3375)
  t476 = extract<47:40>(v3375)
  t477 = extract<39:32>(v3375)
  t478 = extract<31:24>(v3375)
  t479 = extract<23:16>(v3375)
  t480 = extract<15:8>(v3375)
  t481 = extract<63:56>(v3388)
  t482 = extract<55:48>(v3388)
  t483 = extract<47:40>(v3388)
  t484 = extract<39:32>(v3388)
  t485 = extract<31:24>(v3388)
  t486 = extract<23:16>(v3388)
  t487 = extract<15:8>(v3388)
  t488 = extract<63:56>(v3306)
  t489 = extract<55:48>(v3306)
  t490 = extract<47:40>(v3306)
  t491 = extract<39:32>(v3306)
  t492 = extract<31:24>(v3306)
  t493 = extract<23:16>(v3306)
  t494 = extract<15:8>(v3306)
  t495 = extract<63:56>(v3641)
  t496 = extract<55:48>(v3641)
  t497 = extract<47:40>(v3641)
  t498 = extract<39:32>(v3641)
  t499 = extract<31:24>(v3641)
  t500 = extract<23:16>(v3641)
  t501 = extract<15:8>(v3641)
  t502 = (v3950 - 0x4)
  t503 = (extract<31:0>(v3941) + zext<?>(v3959))
  t504 = extract<63:56>(v3974)
  t505 = extract<55:48>(v3974)
  t506 = extract<47:40>(v3974)
  t507 = extract<39:32>(v3974)
  t508 = extract<31:24>(v3974)
  t509 = extract<23:16>(v3974)
  t510 = extract<15:8>(v3974)
  t511 = extract<63:56>(v4019)
  t512 = extract<55:48>(v4019)
  t513 = extract<47:40>(v4019)
  t514 = extract<39:32>(v4019)
  t515 = extract<31:24>(v4019)
  t516 = extract<23:16>(v4019)
  t517 = extract<15:8>(v4019)
  t518 = extract<31:0>(v4040)
  t519 = (v4042 & 0x3fffff)
  t520 = extract<31:0>((0x20 + v4040))
  t521 = (v4064 & 0x3fffff)
  t522 = extract<31:0>(v4077)
  t523 = (v4084 & 0x3fffff)
  t524 = extract<31:24>(v4087)
  t525 = extract<23:16>(v4087)
  t526 = extract<15:8>(v4087)
  t527 = (v4067 - 0x20)
  t528 = extract<31:0>((v4117 + v4077))
  t529 = (v4119 & 0x3fffff)
  t530 = (extract<31:0>(v4159) & extract<31:0>(v4117))
  t531 = (v4161 + extract<31:0>(v4138))
  t532 = extract<31:0>(v3267)
  t533 = extract<63:56>(v4322)
  t534 = extract<55:48>(v4322)
  t535 = extract<47:40>(v4322)
  t536 = extract<39:32>(v4322)
  t537 = extract<31:24>(v4322)
  t538 = extract<23:16>(v4322)
  t539 = extract<15:8>(v4322)
  t540 = (v4480 - v4487)
  t541 = (extract<31:0>(v4499) & extract<31:0>(v4427))
  t542 = extract<63:56>(v4502)
  t543 = extract<55:48>(v4502)
  t544 = extract<47:40>(v4502)
  t545 = extract<39:32>(v4502)
  t546 = extract<31:24>(v4501)
  t547 = extract<23:16>(v4501)
  t548 = extract<15:8>(v4501)
  t549 = extract<31:0>((0x18 + v4560))
  t550 = (v4562 & 0x3fffff)
  t551 = (v4567 - v4045)
  t552 = (extract<31:0>(v4077) + zext<?>(v4577))
  t553 = (v4583 & 0x3fffff)
  t554 = (v4608 - v4087)
  t555 = (extract<31:0>(v4138) + zext<?>(v4618))
  t556 = extract<63:56>(v4667)
  t557 = extract<55:48>(v4667)
  t558 = extract<47:40>(v4667)
  t559 = extract<39:32>(v4667)
  t560 = extract<63:56>(v4915)
  t561 = extract<55:48>(v4915)
  t562 = extract<47:40>(v4915)
  t563 = extract<39:32>(v4915)
  t564 = extract<31:24>(v4915)
  t565 = extract<23:16>(v4915)
  t566 = extract<15:8>(v4915)
  t567 = extract<63:56>(v4932)
  t568 = extract<55:48>(v4932)
  t569 = extract<47:40>(v4932)
  t570 = extract<39:32>(v4932)
  t571 = extract<31:24>(v4932)
  t572 = extract<23:16>(v4932)
  t573 = extract<15:8>(v4932)
  t574 = (v5013 - v5020)
  t575 = (extract<31:0>(v5071) & extract<31:0>(v4947))
  t576 = extract<63:56>(v5074)
  t577 = extract<55:48>(v5074)
  t578 = extract<47:40>(v5074)
  t579 = extract<39:32>(v5074)
  t580 = extract<31:24>(v5073)
  t581 = extract<23:16>(v5073)
  t582 = extract<15:8>(v5073)
  t583 = (v5073 | v4501)
  t584 = (v5759 - v5766)
  t585 = (extract<31:0>(v5785) & extract<31:0>(v5704))
  t586 = extract<63:56>(v5830)
  t587 = extract<55:48>(v5830)
  t588 = extract<47:40>(v5830)
  t589 = extract<39:32>(v5830)
  t590 = extract<31:24>(v5829)
  t591 = extract<23:16>(v5829)
  t592 = extract<15:8>(v5829)
  t593 = extract<63:56>(v5899)
  t594 = extract<55:48>(v5899)
  t595 = extract<47:40>(v5899)
  t596 = extract<39:32>(v5899)
  t597 = extract<31:24>(v5899)
  t598 = extract<23:16>(v5899)
  t599 = extract<15:8>(v5899)
  t600 = extract<63:56>(v5974)
  t601 = extract<55:48>(v5974)
  t602 = extract<47:40>(v5974)
  t603 = extract<39:32>(v5974)
  t604 = extract<31:24>(v5974)
  t605 = extract<23:16>(v5974)
  t606 = extract<15:8>(v5974)
  t607 = extract<63:56>(v6813)
  t608 = extract<55:48>(v6813)
  t609 = extract<47:40>(v6813)
  t610 = extract<39:32>(v6813)
  t611 = extract<31:24>(v6813)
  t612 = extract<23:16>(v6813)
  t613 = extract<15:8>(v6813)
  t614 = extract<63:56>(v6919)
  t615 = extract<55:48>(v6919)
  t616 = extract<47:40>(v6919)
  t617 = extract<39:32>(v6919)
  t618 = extract<31:24>(v6919)
  t619 = extract<23:16>(v6919)
  t620 = extract<15:8>(v6919)
  t621 = extract<63:56>(v6941)
  t622 = extract<55:48>(v6941)
  t623 = extract<47:40>(v6941)
  t624 = extract<39:32>(v6941)
  t625 = extract<31:24>(v6941)
  t626 = extract<23:16>(v6941)
  t627 = extract<15:8>(v6941)
  t628 = extract<63:56>(v6959)
  t629 = extract<55:48>(v6959)
  t630 = extract<47:40>(v6959)
  t631 = extract<39:32>(v6959)
  t632 = extract<31:24>(v6959)
  t633 = extract<23:16>(v6959)
  t634 = extract<15:8>(v6959)
  t635 = extract<63:56>(v6977)
  t636 = extract<55:48>(v6977)
  t637 = extract<47:40>(v6977)
  t638 = extract<39:32>(v6977)
  t639 = extract<31:24>(v6977)
  t640 = extract<23:16>(v6977)
  t641 = extract<15:8>(v6977)
  t642 = extract<63:56>(v7032)
  t643 = extract<55:48>(v7032)
  t644 = extract<47:40>(v7032)
  t645 = extract<39:32>(v7032)
  t646 = extract<31:24>(v7032)
  t647 = extract<23:16>(v7032)
  t648 = extract<15:8>(v7032)
  t649 = extract<63:56>(v7527)
  t650 = extract<55:48>(v7527)
  t651 = extract<47:40>(v7527)
  t652 = extract<39:32>(v7527)
  t653 = extract<31:24>(v7527)
  t654 = extract<23:16>(v7527)
  t655 = extract<15:8>(v7527)
  t656 = extract<63:56>(v7793)
  t657 = extract<55:48>(v7793)
  t658 = extract<47:40>(v7793)
  t659 = extract<39:32>(v7793)
  t660 = extract<31:24>(v7793)
  t661 = extract<23:16>(v7793)
  t662 = extract<15:8>(v7793)
  t663 = extract<63:56>(v8044)
  t664 = extract<55:48>(v8044)
  t665 = extract<47:40>(v8044)
  t666 = extract<39:32>(v8044)
  t667 = extract<31:24>(v8044)
  t668 = extract<23:16>(v8044)
  t669 = extract<15:8>(v8044)
  t670 = extract<63:56>(v8102)
  t671 = extract<55:48>(v8102)
  t672 = extract<47:40>(v8102)
  t673 = extract<39:32>(v8102)
  t674 = extract<31:24>(v8102)
  t675 = extract<23:16>(v8102)
  t676 = extract<15:8>(v8102)
  t677 = extract<63:56>(v8124)
  t678 = extract<55:48>(v8124)
  t679 = extract<47:40>(v8124)
  t680 = extract<39:32>(v8124)
  t681 = extract<31:24>(v8124)
  t682 = extract<23:16>(v8124)
  t683 = extract<15:8>(v8124)
  t684 = extract<63:56>(v8383)
  t685 = extract<55:48>(v8383)
  t686 = extract<47:40>(v8383)
  t687 = extract<39:32>(v8383)
  t688 = extract<31:24>(v8383)
  t689 = extract<23:16>(v8383)
  t690 = extract<15:8>(v8383)
  t691 = extract<31:0>((v8654 + v7896))
  t692 = (v8720 & 0x3fffff)
  t693 = (0x1ff000 - v8723)
  t694 = (extract<31:0>(v8753) + extract<31:0>(v8775))
  t695 = (0x1fffc00 + v8777)
  t696 = (0x3fffff & v8786)
  t697 = (extract<31:0>(v8824) + 0x7)
  t698 = (0x3ffc00 - v8795)
  t699 = (v8777 & 0x3fffff)
  t700 = (extract<31:0>(v8871) & extract<31:0>(v8775))
  t701 = (v8873 | extract<31:0>(v8855))
  t702 = (v8881 + v8831)
  t703 = extract<63:56>(v9080)
  t704 = extract<55:48>(v9080)
  t705 = extract<47:40>(v9080)
  t706 = extract<39:32>(v9080)
  t707 = extract<31:24>(v9080)
  t708 = extract<23:16>(v9080)
  t709 = extract<15:8>(v9080)
  t710 = extract<63:56>(v9093)
  t711 = extract<55:48>(v9093)
  t712 = extract<47:40>(v9093)
  t713 = extract<39:32>(v9093)
  t714 = extract<31:24>(v9093)
  t715 = extract<23:16>(v9093)
  t716 = extract<15:8>(v9093)
  t717 = extract<63:56>(v9106)
  t718 = extract<55:48>(v9106)
  t719 = extract<47:40>(v9106)
  t720 = extract<39:32>(v9106)
  t721 = extract<31:24>(v9106)
  t722 = extract<23:16>(v9106)
  t723 = extract<15:8>(v9106)
  t724 = extract<63:56>(v9119)
  t725 = extract<55:48>(v9119)
  t726 = extract<47:40>(v9119)
  t727 = extract<39:32>(v9119)
  t728 = extract<31:24>(v9119)
  t729 = extract<23:16>(v9119)
  t730 = extract<15:8>(v9119)
  t731 = extract<63:56>(v9158)
  t732 = extract<55:48>(v9158)
  t733 = extract<47:40>(v9158)
  t734 = extract<39:32>(v9158)
  t735 = extract<31:24>(v9158)
  t736 = extract<23:16>(v9158)
  t737 = extract<15:8>(v9158)
  t738 = extract<63:56>(v9171)
  t739 = extract<55:48>(v9171)
  t740 = extract<47:40>(v9171)
  t741 = extract<39:32>(v9171)
  t742 = extract<31:24>(v9171)
  t743 = extract<23:16>(v9171)
  t744 = extract<15:8>(v9171)
  t745 = extract<63:56>(v8242)
  t746 = extract<55:48>(v8242)
  t747 = extract<47:40>(v8242)
  t748 = extract<39:32>(v8242)
  t749 = extract<31:24>(v8242)
  t750 = extract<23:16>(v8242)
  t751 = extract<15:8>(v8242)
  t752 = extract<63:56>(v9208)
  t753 = extract<55:48>(v9208)
  t754 = extract<47:40>(v9208)
  t755 = extract<39:32>(v9208)
  t756 = extract<31:24>(v9208)
  t757 = extract<23:16>(v9208)
  t758 = extract<15:8>(v9208)
  t759 = extract<63:56>(v8994)
  t760 = extract<55:48>(v8994)
  t761 = extract<47:40>(v8994)
  t762 = extract<39:32>(v8994)
  t763 = extract<31:24>(v8994)
  t764 = extract<23:16>(v8994)
  t765 = extract<15:8>(v8994)
  t766 = extract<63:56>(v9045)
  t767 = extract<55:48>(v9045)
  t768 = extract<47:40>(v9045)
  t769 = extract<39:32>(v9045)
  t770 = extract<31:24>(v9045)
  t771 = extract<23:16>(v9045)
  t772 = extract<15:8>(v9045)
  t773 = extract<63:56>(v9651)
  t774 = extract<55:48>(v9651)
  t775 = extract<47:40>(v9651)
  t776 = extract<39:32>(v9651)
  t777 = extract<31:24>(v9651)
  t778 = extract<23:16>(v9651)
  t779 = extract<15:8>(v9651)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18158559a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18056a6cd: mov rbp, rsp
    rbp = v2770;

    // 0x18056a6d7: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x18056a6f0: mov rsi, r11
    rsi = v2792;

    // 0x18056a6f3: xor rsi, rdx
    rsi = v2796;

    // 0x18056a6fa: mov rcx, rsi
    rcx = v2807;

    // 0x18056a701: mov rax, rsi
    rax = v2807;

    // 0x18056a70b: sub rbx, r11
    rbx = v2794;

    // 0x18056a71f: mov rsi, r11
    rsi = v2792;

    // 0x18056a722: xor rsi, rdx
    rsi = v2855;

    // 0x18056a729: mov rcx, rsi
    rcx = v2866;

    // 0x18056a730: mov rdi, rsi
    rdi = v2866;

    // 0x18056a75b: mov rdi, r11
    rdi = v2792;

    // 0x18056a75e: xor rdi, rdx
    rdi = v2922;

    // 0x18056a765: mov rcx, rdi
    rcx = v2933;

    // 0x18056a76c: mov r8, rdi
    r8 = v2933;

    // 0x18056a793: or rcx, rsi
    rcx = v2915;

    // 0x18056a7a3: mov rdi, r11
    rdi = v2792;

    // 0x18056a7a6: xor rdi, rsi
    rdi = v3016;

    // 0x18056a7ad: mov rcx, rdi
    rcx = v3027;

    // 0x18056a7b4: mov r8, rdi
    r8 = v3027;

    // 0x18056a7be: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18056a7c9: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18056a7f6: imul rbx, rax
    rbx = v2836;

    // 0x18056a82c: lea rcx, [rbx + r11]
    rcx = v3121;

    // 0x18056a837: mov rdx, r15
    rdx = v3187;

    // 0x18056a83a: sub rdx, r11
    rdx = v3189;

    // 0x18056a853: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x18056a85c: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x18056a865: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x18056a871: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x18056a87a: mov rdi, qword ptr [r12 + 0x80]
    rdi = v2049;

    // 0x18056a895: mov r9, qword ptr [r12 + 0xa0]
    r9 = v2055;

    // 0x18056a89d: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x18056a8a9: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x18056a8b1: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x18056a8c0: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2247;

    // 0x18056a8de: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x18056a8ed: mov r14, qword ptr [r12 + 0x138]
    r14 = v2053;

    // 0x18056a8fc: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x18056a92a: mov r11, rbx
    r11 = v3321;

    // 0x18056a9df: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3362;

    // 0x18056aa24: mov rdi, rsi
    rdi = v3700;

    // 0x18056aa48: mov r8, rsi
    r8 = v3740;

    // 0x18056aa76: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3254;

    // 0x18056aa90: mov r9, rdx
    r9 = v3809;

    // 0x18056aade: mov rax, qword ptr [rbp - 8]
    rax = v3308;

    // 0x18056aae2: lea rdx, [rax + 4]
    rdx = t1;

    // 0x18056aae6: shr rax, 0x26
    rax = t2;

    // 0x18056aaf4: and rdx, rsi
    rdx = t3;

    // 0x18056aafb: adc eax, 0
    rax = t4;

    // 0x18056aafe: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3228;

    // 0x18056ab06: shl rax, 0x26
    rax = t5;

    // 0x18056ab0a: or rax, rdx
    rax = t6;

    // 0x18056ab14: mov r9, rdi
    r9 = v4001;

    // 0x18056ab17: sub r9, rax
    r9 = t7;

    // 0x18056ab1a: mov r10, qword ptr [rbp - 0x78]
    r10 = v3103;

    // 0x18056ab1e: imul r10, r9
    r10 = v4005;

    // 0x18056ab22: add rax, r10
    rax = t8;

    // 0x18056ab2e: mov r8, qword ptr [rbp - 0x50]
    r8 = v3280;

    // 0x18056ab32: mov r14d, r8d
    r14 = t9;

    // 0x18056ab35: and r14d, eax
    r14 = t10;

    // 0x18056ab3f: lea r12d, [r8 + 0x20]
    r12 = t11;

    // 0x18056ab43: and r12d, eax
    r12 = t12;

    // 0x18056ab46: mov r13, r8
    r13 = v4040;

    // 0x18056ab49: shr r13, 0x16
    r13 = t13;

    // 0x18056ab4d: mov ecx, r13d
    rcx = t14;

    // 0x18056ab50: and ecx, eax
    rcx = t15;

    // 0x18056ab5b: setb cl
    rcx = t16;

    // 0x18056ab5e: lea r15d, [rcx + r13]
    r15 = t17;

    // 0x18056ab62: mov rax, r15
    rax = v4120;

    // 0x18056ab65: shl rax, 0x16
    rax = t18;

    // 0x18056ab69: or r12, rax
    r12 = t19;

    // 0x18056ab6c: shr r8, 0x2c
    r8 = t20;

    // 0x18056ab79: sete dl
    rdx = t21;

    // 0x18056ab7c: and edx, ecx
    rdx = t22;

    // 0x18056ab7e: add edx, r8d
    rdx = t23;

    // 0x18056ab81: shl rdx, 0x2c
    rdx = t24;

    // 0x18056ab8f: and r12, rax
    r12 = t25;

    // 0x18056ab92: sub r12, rdi
    r12 = t26;

    // 0x18056ab95: mov ebx, dword ptr [rbp - 0x70]
    rbx = t27;

    // 0x18056aba2: mov rax, rbx
    rax = v4203;

    // 0x18056aba5: xor rax, rdi
    rax = t28;

    // 0x18056aba8: imul rax, rdi
    rax = t29;

    // 0x18056abac: mov rcx, rax
    rcx = v4216;

    // 0x18056abaf: shr rcx, 0x3c
    rcx = t30;

    // 0x18056abb3: mov r15, rax
    r15 = v4216;

    // 0x18056abb6: shr r15, 0x20
    r15 = t31;

    // 0x18056abba: shr r15, cl
    r15 = t32;

    // 0x18056abbd: add r12, rdx
    r12 = t33;

    // 0x18056abc0: xor r15, rax
    r15 = t34;

    // 0x18056abc3: imul r15, rdi
    r15 = t35;

    // 0x18056abd1: mov rdx, rbx
    rdx = v4203;

    // 0x18056abd4: xor rdx, rax
    rdx = t36;

    // 0x18056abd7: imul rdx, rax
    rdx = t37;

    // 0x18056abdb: mov rcx, rdx
    rcx = v4275;

    // 0x18056abde: shr rcx, 0x3c
    rcx = t38;

    // 0x18056abe2: mov rdi, rdx
    rdi = v4275;

    // 0x18056abe5: shr rdi, 0x20
    rdi = t39;

    // 0x18056abe9: shr rdi, cl
    rdi = t40;

    // 0x18056abec: xor rdi, rdx
    rdi = t41;

    // 0x18056abef: imul rdi, rax
    rdi = t42;

    // 0x18056abf3: xor r15, rdi
    r15 = t43;

    // 0x18056abf6: mov rax, rdi
    rax = v4311;

    // 0x18056ac03: xor rdx, r15
    rdx = t44;

    // 0x18056ac10: mov rdi, rbx
    rdi = v4203;

    // 0x18056ac13: xor rdi, rsi
    rdi = t45;

    // 0x18056ac16: imul rdi, rsi
    rdi = t46;

    // 0x18056ac1a: mov rcx, rdi
    rcx = v4344;

    // 0x18056ac1d: shr rcx, 0x3c
    rcx = t47;

    // 0x18056ac21: mov r15, rdi
    r15 = v4344;

    // 0x18056ac24: shr r15, 0x20
    r15 = t48;

    // 0x18056ac28: shr r15, cl
    r15 = t49;

    // 0x18056ac2b: xor r15, rdi
    r15 = t50;

    // 0x18056ac2e: imul r15, rsi
    r15 = t51;

    // 0x18056ac32: xor r15, rax
    r15 = t52;

    // 0x18056ac35: mov rsi, rax
    rsi = v4322;

    // 0x18056ac49: xor rcx, r15
    rcx = t53;

    // 0x18056ac4e: or rcx, rdx
    rcx = t54;

    // 0x18056ac51: sete al
    rax = t55;

    // 0x18056ac5e: mov rdi, rbx
    rdi = v4203;

    // 0x18056ac61: xor rdi, rdx
    rdi = t56;

    // 0x18056ac64: imul rdi, rdx
    rdi = t57;

    // 0x18056ac68: mov rcx, rdi
    rcx = v4440;

    // 0x18056ac6b: shr rcx, 0x3c
    rcx = t58;

    // 0x18056ac6f: mov r15, rdi
    r15 = v4440;

    // 0x18056ac72: shr r15, 0x20
    r15 = t59;

    // 0x18056ac76: shr r15, cl
    r15 = t60;

    // 0x18056ac79: xor r15, rdi
    r15 = t61;

    // 0x18056ac7c: imul r15, rdx
    r15 = t62;

    // 0x18056ac80: xor r15, rsi
    r15 = t63;

    // 0x18056ac96: sete r15b
    r15 = t64;

    // 0x18056ac9a: and r15d, eax
    r15 = t65;

    // 0x18056ac9d: mov rax, r15
    rax = v4502;

    // 0x18056aca4: imul rax, r12
    rax = t66;

    // 0x18056aca8: add rax, r9
    rax = t67;

    // 0x18056acab: sub rax, r10
    rax = t68;

    // 0x18056acba: mov r12, rdx
    r12 = v4546;

    // 0x18056acc7: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3280;

    // 0x18056accb: lea r9d, [rcx + 0x18]
    r9 = t69;

    // 0x18056acd4: and r9d, esi
    r9 = t70;

    // 0x18056acda: adc r13d, 0
    r13 = t71;

    // 0x18056acde: mov ecx, r13d
    rcx = t71;

    // 0x18056ace1: shl r13, 0x16
    r13 = t72;

    // 0x18056ace5: or r9, r13
    r9 = t73;

    // 0x18056ace8: and ecx, esi
    rcx = t74;

    // 0x18056aced: adc r8d, 0
    r8 = t75;

    // 0x18056acfb: and r9, rcx
    r9 = t76;

    // 0x18056acfe: sub r9, rdx
    r9 = t77;

    // 0x18056ad01: shl r8, 0x2c
    r8 = t78;

    // 0x18056ad05: add r9, r8
    r9 = t79;

    // 0x18056ad12: mov r14, rbx
    r14 = v4203;

    // 0x18056ad15: mov rsi, rbx
    rsi = v4203;

    // 0x18056ad18: xor rsi, r10
    rsi = t80;

    // 0x18056ad1b: imul rsi, r10
    rsi = t81;

    // 0x18056ad1f: mov rcx, rsi
    rcx = v4678;

    // 0x18056ad22: shr rcx, 0x3c
    rcx = t82;

    // 0x18056ad26: mov rdx, rsi
    rdx = v4678;

    // 0x18056ad29: shr rdx, 0x20
    rdx = t83;

    // 0x18056ad2d: shr rdx, cl
    rdx = t84;

    // 0x18056ad30: xor rdx, rsi
    rdx = t85;

    // 0x18056ad3d: xor rbx, rdi
    rbx = t86;

    // 0x18056ad40: imul rbx, rdi
    rbx = t87;

    // 0x18056ad44: mov rcx, rbx
    rcx = v4723;

    // 0x18056ad47: shr rcx, 0x3c
    rcx = t88;

    // 0x18056ad4b: mov rsi, rbx
    rsi = v4723;

    // 0x18056ad4e: shr rsi, 0x20
    rsi = t89;

    // 0x18056ad52: shr rsi, cl
    rsi = t90;

    // 0x18056ad55: imul rdx, r10
    rdx = t91;

    // 0x18056ad59: xor rsi, rbx
    rsi = t92;

    // 0x18056ad5c: imul rsi, rdi
    rsi = t93;

    // 0x18056ad60: xor rdx, rsi
    rdx = t94;

    // 0x18056ad6f: xor r10, rdx
    r10 = t95;

    // 0x18056ad72: setne cl
    rcx = t96;

    // 0x18056ad86: mov rdi, r14
    rdi = v4667;

    // 0x18056ad90: xor rdi, rdx
    rdi = t97;

    // 0x18056ad93: imul rdi, rdx
    rdi = t98;

    // 0x18056ad97: mov rcx, rdi
    rcx = v4825;

    // 0x18056ad9a: shr rcx, 0x3c
    rcx = t99;

    // 0x18056ad9e: mov rbx, rdi
    rbx = v4825;

    // 0x18056ada1: shr rbx, 0x20
    rbx = t100;

    // 0x18056ada5: shr rbx, cl
    rbx = t101;

    // 0x18056ada8: xor rbx, rdi
    rbx = t102;

    // 0x18056adab: imul rbx, rdx
    rbx = t103;

    // 0x18056adaf: xor rbx, rsi
    rbx = t104;

    // 0x18056adbe: xor rcx, rbx
    rcx = t105;

    // 0x18056adc1: setne dl
    rdx = t106;

    // 0x18056adca: or rcx, r10
    rcx = t107;

    // 0x18056adcd: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3388;

    // 0x18056addb: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3888;

    // 0x18056ade3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3336;

    // 0x18056adea: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3903;

    // 0x18056adf2: sete dl
    rdx = t108;

    // 0x18056adff: mov r10, r14
    r10 = v4667;

    // 0x18056ae02: xor r10, rdi
    r10 = t109;

    // 0x18056ae05: imul r10, rdi
    r10 = t110;

    // 0x18056ae09: mov rcx, r10
    rcx = v4960;

    // 0x18056ae0c: shr rcx, 0x3c
    rcx = t111;

    // 0x18056ae10: mov rbx, r10
    rbx = v4960;

    // 0x18056ae13: shr rbx, 0x20
    rbx = t112;

    // 0x18056ae17: shr rbx, cl
    rbx = t113;

    // 0x18056ae1a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3761;

    // 0x18056ae22: xor rbx, r10
    rbx = t114;

    // 0x18056ae25: imul rbx, rdi
    rbx = t115;

    // 0x18056ae29: xor rbx, rsi
    rbx = t116;

    // 0x18056ae3b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3854;

    // 0x18056ae3f: mov r8, qword ptr [rbp - 0x38]
    r8 = v3922;

    // 0x18056ae47: mov rcx, qword ptr [rbp - 8]
    rcx = v4019;

    // 0x18056ae4f: setne dil
    rdi = t117;

    // 0x18056ae60: sete r10b
    r10 = t118;

    // 0x18056ae64: and r10d, edx
    r10 = t119;

    // 0x18056ae6b: or r10d, r15d
    r10 = t120;

    // 0x18056ae6e: imul r10, r9
    r10 = t121;

    // 0x18056ae7c: mov rdi, r8
    rdi = v5054;

    // 0x18056ae7f: xor rdi, rdx
    rdi = v5104;

    // 0x18056ae86: mov rcx, rdi
    rcx = v5115;

    // 0x18056ae8d: mov rax, rdi
    rax = v5115;

    // 0x18056ae97: add r10, r12
    r10 = t122;

    // 0x18056aeab: mov rdi, r8
    rdi = v5054;

    // 0x18056aeae: xor rdi, rdx
    rdi = v5163;

    // 0x18056aeb5: mov rcx, rdi
    rcx = v5174;

    // 0x18056aebc: mov r9, rdi
    r9 = v5174;

    // 0x18056aee7: mov r9, r8
    r9 = v5054;

    // 0x18056aeea: xor r9, rdx
    r9 = v5230;

    // 0x18056aef1: mov rcx, r9
    rcx = v5241;

    // 0x18056aef8: mov r11, r9
    r11 = v5241;

    // 0x18056af19: mov r12, qword ptr [rbp - 0x28]
    r12 = v3172;

    // 0x18056af2e: mov r14, rcx
    r14 = v5316;

    // 0x18056af37: or r9, rdi
    r9 = v5223;

    // 0x18056af4e: mov r9, r8
    r9 = v5054;

    // 0x18056af51: xor r9, rdi
    r9 = v5363;

    // 0x18056af58: mov rcx, r9
    rcx = v5374;

    // 0x18056af5f: mov r11, r9
    r11 = v5374;

    // 0x18056af91: mov r8, rax
    r8 = v5445;

    // 0x18056afa2: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3362;

    // 0x18056afa9: mov rdi, rbx
    rdi = v5467;

    // 0x18056afac: xor rdi, rdx
    rdi = t123;

    // 0x18056afaf: imul rdi, rdx
    rdi = t124;

    // 0x18056afb3: mov rcx, rdi
    rcx = v5478;

    // 0x18056afb6: shr rcx, 0x3c
    rcx = t125;

    // 0x18056afba: mov rax, rdi
    rax = v5478;

    // 0x18056afbd: shr rax, 0x20
    rax = t126;

    // 0x18056afc1: shr rax, cl
    rax = t127;

    // 0x18056afc4: xor rax, rdi
    rax = t128;

    // 0x18056afd1: mov r11, rbx
    r11 = v5467;

    // 0x18056afd4: xor r11, r9
    r11 = t129;

    // 0x18056afd7: imul r11, r9
    r11 = t130;

    // 0x18056afdb: mov rcx, r11
    rcx = v5525;

    // 0x18056afde: shr rcx, 0x3c
    rcx = t131;

    // 0x18056afe2: mov rdi, r11
    rdi = v5525;

    // 0x18056afe5: shr rdi, 0x20
    rdi = t132;

    // 0x18056afe9: shr rdi, cl
    rdi = t133;

    // 0x18056afec: imul rax, rdx
    rax = t134;

    // 0x18056aff0: xor rdi, r11
    rdi = t135;

    // 0x18056aff3: imul rdi, r9
    rdi = t136;

    // 0x18056aff7: xor rdi, rax
    rdi = t137;

    // 0x18056b004: mov r9, rbx
    r9 = v5467;

    // 0x18056b007: xor r9, rdx
    r9 = t138;

    // 0x18056b00a: imul r9, rdx
    r9 = t139;

    // 0x18056b00e: mov rcx, r9
    rcx = v5587;

    // 0x18056b011: shr rcx, 0x3c
    rcx = t140;

    // 0x18056b015: mov r11, r9
    r11 = v5587;

    // 0x18056b018: shr r11, 0x20
    r11 = t141;

    // 0x18056b01c: shr r11, cl
    r11 = t142;

    // 0x18056b029: xor rcx, rdi
    rcx = t143;

    // 0x18056b02c: xor r11, r9
    r11 = t144;

    // 0x18056b02f: imul r11, rdx
    r11 = t145;

    // 0x18056b033: xor r11, rax
    r11 = t146;

    // 0x18056b040: xor r9, r11
    r9 = t147;

    // 0x18056b043: mov r11, r8
    r11 = v5452;

    // 0x18056b046: or r11, r14
    r11 = v5652;

    // 0x18056b05b: imul rdi, r11
    rdi = v5665;

    // 0x18056b05f: mov r15, r11
    r15 = v5654;

    // 0x18056b068: or r9, rcx
    r9 = t148;

    // 0x18056b06b: sete dl
    rdx = t149;

    // 0x18056b078: mov r11, rbx
    r11 = v5467;

    // 0x18056b07b: mov r8, rbx
    r8 = v5467;

    // 0x18056b07e: xor r11, r9
    r11 = t150;

    // 0x18056b081: imul r11, r9
    r11 = t151;

    // 0x18056b085: mov rcx, r11
    rcx = v5719;

    // 0x18056b088: shr rcx, 0x3c
    rcx = t152;

    // 0x18056b08c: mov rbx, r11
    rbx = v5719;

    // 0x18056b08f: shr rbx, 0x20
    rbx = t153;

    // 0x18056b093: shr rbx, cl
    rbx = t154;

    // 0x18056b096: xor rbx, r11
    rbx = t155;

    // 0x18056b099: imul rbx, r9
    rbx = t156;

    // 0x18056b09d: xor rbx, rax
    rbx = t157;

    // 0x18056b0b0: sete r9b
    r9 = t158;

    // 0x18056b0b4: mov rbx, r9
    rbx = v5783;

    // 0x18056b0c1: mov r11, r8
    r11 = v5710;

    // 0x18056b0c4: xor r11, r9
    r11 = t159;

    // 0x18056b0c7: imul r11, r9
    r11 = t160;

    // 0x18056b0cb: mov rcx, r11
    rcx = v5798;

    // 0x18056b0ce: shr rcx, 0x3c
    rcx = t161;

    // 0x18056b0d2: mov r14, r11
    r14 = v5798;

    // 0x18056b0d5: shr r14, 0x20
    r14 = t162;

    // 0x18056b0d9: shr r14, cl
    r14 = t163;

    // 0x18056b0dc: mov r13, qword ptr [r10 + r13]
    r13 = v5037;

    // 0x18056b0e0: and ebx, edx
    rbx = t164;

    // 0x18056b0e9: xor r14, r11
    r14 = t165;

    // 0x18056b0ec: imul r14, r9
    r14 = t166;

    // 0x18056b0fa: mov r9, qword ptr [rbp - 0xd0]
    r9 = v2792;

    // 0x18056b101: xor r9, rdx
    r9 = v5859;

    // 0x18056b108: mov rcx, r9
    rcx = v5870;

    // 0x18056b10f: mov r10, r9
    r10 = v5870;

    // 0x18056b119: xor r14, rax
    r14 = t167;

    // 0x18056b12e: mov rax, r10
    rax = v5928;

    // 0x18056b142: mov r11, r15
    r11 = v5677;

    // 0x18056b145: imul r11, rcx
    r11 = v5948;

    // 0x18056b153: add rcx, r14
    rcx = t168;

    // 0x18056b156: add rcx, r11
    rcx = t169;

    // 0x18056b159: imul rcx, rbx
    rcx = t170;

    // 0x18056b164: sub r11, rcx
    r11 = t171;

    // 0x18056b174: add r10, r11
    r10 = t172;

    // 0x18056b177: imul r10, qword ptr [rbp - 0x78]
    r10 = v6007;

    // 0x18056b17c: mov rax, r11
    rax = v5989;

    // 0x18056b17f: sub rax, r10
    rax = t173;

    // 0x18056b18c: add r14, rax
    r14 = t174;

    // 0x18056b199: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4667;

    // 0x18056b1a0: xor rdx, rax
    rdx = t175;

    // 0x18056b1a3: imul rdx, rax
    rdx = t176;

    // 0x18056b1a7: mov rcx, rdx
    rcx = v6050;

    // 0x18056b1aa: shr rcx, 0x3c
    rcx = t177;

    // 0x18056b1ae: mov rbx, rdx
    rbx = v6050;

    // 0x18056b1b1: shr rbx, 0x20
    rbx = t178;

    // 0x18056b1b5: shr rbx, cl
    rbx = t179;

    // 0x18056b1b8: xor rbx, rdx
    rbx = t180;

    // 0x18056b1bb: imul rbx, rax
    rbx = t181;

    // 0x18056b1bf: xor rbx, rsi
    rbx = t182;

    // 0x18056b1c2: mov rax, qword ptr [rbp - 0x80]
    rax = v3069;

    // 0x18056b1c6: mov r8, r12
    r8 = v5297;

    // 0x18056b1d4: add rbx, r11
    rbx = t183;

    // 0x18056b1d7: sub rbx, r10
    rbx = t184;

    // 0x18056b1da: sub rbx, r14
    rbx = v6131;

    // 0x18056b1e7: add r9, rbx
    r9 = t185;

    // 0x18056b1f4: mov rsi, r13
    rsi = v5827;

    // 0x18056b1f7: mov rax, r13
    rax = v5827;

    // 0x18056b201: mov rcx, rax
    rcx = v6170;

    // 0x18056b208: mov rdx, rax
    rdx = v6170;

    // 0x18056b21f: mov r12, r13
    r12 = v5827;

    // 0x18056b229: mov rcx, r12
    rcx = v6217;

    // 0x18056b230: mov rax, r12
    rax = v6217;

    // 0x18056b252: mov r15, r13
    r15 = v5827;

    // 0x18056b25c: mov rcx, r15
    rcx = v6279;

    // 0x18056b263: mov r12, r15
    r12 = v6279;

    // 0x18056b29f: mov rdx, qword ptr [rbp - 8]
    rdx = v5074;

    // 0x18056b2a3: mov r13, r8
    r13 = v6099;

    // 0x18056b2c5: mov r15, rsi
    r15 = v6159;

    // 0x18056b2cf: mov rcx, r15
    rcx = v6423;

    // 0x18056b2d6: mov r12, r15
    r12 = v6423;

    // 0x18056b324: mov rcx, rsi
    rcx = v6521;

    // 0x18056b32b: mov r15, rsi
    r15 = v6521;

    // 0x18056b346: lea rcx, [r11 + r15]
    rcx = t186;

    // 0x18056b34a: sub rcx, r10
    rcx = t187;

    // 0x18056b34d: sub rcx, r14
    rcx = v6581;

    // 0x18056b350: sub rcx, r9
    rcx = v6589;

    // 0x18056b35d: add rax, rcx
    rax = t188;

    // 0x18056b36a: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4667;

    // 0x18056b371: xor rbx, rdx
    rbx = t189;

    // 0x18056b374: imul rbx, rdx
    rbx = t190;

    // 0x18056b378: mov rcx, rbx
    rcx = v6626;

    // 0x18056b37b: shr rcx, 0x3c
    rcx = t191;

    // 0x18056b37f: mov r15, rbx
    r15 = v6626;

    // 0x18056b382: shr r15, 0x20
    r15 = t192;

    // 0x18056b386: shr r15, cl
    r15 = t193;

    // 0x18056b389: mov r12, qword ptr [rbp - 0x10]
    r12 = v4502;

    // 0x18056b390: xor r15, rbx
    r15 = t194;

    // 0x18056b393: imul r15, rdx
    r15 = t195;

    // 0x18056b397: xor r15, qword ptr [rbp - 0xa8]
    r15 = t196;

    // 0x18056b39e: add r15, r11
    r15 = t197;

    // 0x18056b3a1: mov rbx, r8
    rbx = v6505;

    // 0x18056b3ac: sub r15, r10
    r15 = t198;

    // 0x18056b3af: sub r15, r14
    r15 = v6707;

    // 0x18056b3b2: sub r15, r9
    r15 = v6715;

    // 0x18056b3b5: sub r15, rax
    r15 = v6723;

    // 0x18056b3c2: add rcx, r15
    rcx = t199;

    // 0x18056b3cc: add rdi, qword ptr [rbp - 0x98]
    rdi = t200;

    // 0x18056b3d3: add rdi, r10
    rdi = t201;

    // 0x18056b3d6: add rdi, r14
    rdi = v6765;

    // 0x18056b3d9: add rdi, r9
    rdi = v6773;

    // 0x18056b3dc: add rdi, rax
    rdi = v6781;

    // 0x18056b3e9: add rax, rdi
    rax = t202;

    // 0x18056b3f0: mov r9, r12
    r9 = v6657;

    // 0x18056b3f3: add rax, rcx
    rax = v6799;

    // 0x18056b404: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3241;

    // 0x18056b408: imul rax, rdx
    rax = t203;

    // 0x18056b416: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v5054;

    // 0x18056b41d: mov rcx, rsi
    rcx = v6842;

    // 0x18056b424: add rax, rcx
    rax = v6836;

    // 0x18056b427: add rcx, rdx
    rcx = v6834;

    // 0x18056b43f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5654;

    // 0x18056b443: imul rax, rsi
    rax = v6850;

    // 0x18056b447: add rdx, rax
    rdx = v6885;

    // 0x18056b44a: sub rcx, rax
    rcx = t204;

    // 0x18056b44d: sub r8, rax
    r8 = t205;

    // 0x18056b450: mov r15, qword ptr [rbp - 0x78]
    r15 = v3103;

    // 0x18056b454: mov rax, r15
    rax = v6913;

    // 0x18056b457: mov r12, qword ptr [rbp - 0xe8]
    r12 = v5830;

    // 0x18056b45e: or rax, r12
    rax = t206;

    // 0x18056b465: mov rdi, rax
    rdi = v6919;

    // 0x18056b468: mov r11, qword ptr [rbp - 0x18]
    r11 = v6101;

    // 0x18056b46c: or rdi, r11
    rdi = v6937;

    // 0x18056b476: or rdi, rbx
    rdi = v6941;

    // 0x18056b480: or rdi, qword ptr [rbp - 8]
    rdi = v6959;

    // 0x18056b48b: imul rcx, rdi
    rcx = t207;

    // 0x18056b48f: add rdx, rcx
    rdx = t208;

    // 0x18056b492: sub r8, rcx
    r8 = t209;

    // 0x18056b499: mov r13, r9
    r13 = v6811;

    // 0x18056b4a0: add r8, rdx
    r8 = v6999;

    // 0x18056b4aa: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v2792;

    // 0x18056b4b1: mov rax, rdx
    rax = v7051;

    // 0x18056b4c3: mov r8, rdx
    r8 = v7051;

    // 0x18056b4e0: or rdx, rcx
    rdx = v7079;

    // 0x18056b4f1: mov rdi, rsi
    rdi = v6883;

    // 0x18056b4f4: imul rdi, rdx
    rdi = v7111;

    // 0x18056b532: mov rbx, r8
    rbx = v7075;

    // 0x18056b535: mov r9, r8
    r9 = v7075;

    // 0x18056b538: xor r9, rdi
    r9 = v7164;

    // 0x18056b53f: mov rcx, r9
    rcx = v7177;

    // 0x18056b546: mov r8, r9
    r8 = v7177;

    // 0x18056b55a: xor rbx, r10
    rbx = v7206;

    // 0x18056b561: mov rcx, rbx
    rcx = v7215;

    // 0x18056b568: mov r14, rbx
    r14 = v7215;

    // 0x18056b5a7: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3267;

    // 0x18056b5ab: imul r8, rcx
    r8 = t210;

    // 0x18056b5af: add rcx, rdx
    rcx = t211;

    // 0x18056b5b2: mov rbx, rcx
    rbx = v7300;

    // 0x18056b5b5: imul rbx, r12
    rbx = t212;

    // 0x18056b5b9: sub rdx, rbx
    rdx = t213;

    // 0x18056b5bc: add rdi, rdx
    rdi = t214;

    // 0x18056b5bf: imul rdi, r15
    rdi = v7322;

    // 0x18056b5c3: add r8, rdx
    r8 = t215;

    // 0x18056b5c6: sub r8, rdi
    r8 = t216;

    // 0x18056b5d7: mov r14, qword ptr [rbp - 0x80]
    r14 = v3069;

    // 0x18056b5de: add r10, rdx
    r10 = t217;

    // 0x18056b5e1: sub r10, rdi
    r10 = t218;

    // 0x18056b5e4: sub r10, r8
    r10 = v7373;

    // 0x18056b5f1: add r9, r10
    r9 = t219;

    // 0x18056b5f4: sub rcx, rbx
    rcx = t220;

    // 0x18056b5f7: sub rcx, rdi
    rcx = t221;

    // 0x18056b5fa: add rbx, rsi
    rbx = t222;

    // 0x18056b5fd: add rdx, qword ptr [rbp - 0x58]
    rdx = t223;

    // 0x18056b601: sub rdx, rdi
    rdx = t224;

    // 0x18056b604: add rbx, rdi
    rbx = t225;

    // 0x18056b607: sub rcx, r8
    rcx = v7407;

    // 0x18056b60a: sub rdx, r8
    rdx = v7431;

    // 0x18056b60d: add rbx, r8
    rbx = v7439;

    // 0x18056b610: mov r15, qword ptr [rbp - 8]
    r15 = v6370;

    // 0x18056b618: sub rcx, r9
    rcx = v7447;

    // 0x18056b61b: sub rdx, r9
    rdx = v7455;

    // 0x18056b61e: add rbx, r9
    rbx = v7463;

    // 0x18056b621: mov r12, qword ptr [rbp - 0x30]
    r12 = v6505;

    // 0x18056b629: sub rdx, rcx
    rdx = v7485;

    // 0x18056b62c: add rbx, rcx
    rbx = v7493;

    // 0x18056b633: add rbx, rdx
    rbx = v7515;

    // 0x18056b644: mov rdi, r14
    rdi = v7356;

    // 0x18056b657: mov r13, qword ptr [rbp - 0x60]
    r13 = v6919;

    // 0x18056b65b: or r13, qword ptr [rbp - 0x40]
    r13 = v7567;

    // 0x18056b65f: or r13, qword ptr [rbp - 0x68]
    r13 = t226;

    // 0x18056b663: mov r10, qword ptr [rbp - 0x50]
    r10 = v3280;

    // 0x18056b667: lea r9, [rcx + r10]
    r9 = v7583;

    // 0x18056b66b: mov rbx, r13
    rbx = v7576;

    // 0x18056b66e: imul rbx, r9
    rbx = t227;

    // 0x18056b67f: lea rax, [rsi + rbx]
    rax = t228;

    // 0x18056b683: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3254;

    // 0x18056b68a: sub r8, rax
    r8 = t229;

    // 0x18056b68d: add r8, rdx
    r8 = t230;

    // 0x18056b69a: imul r14, r10
    r14 = t231;

    // 0x18056b69e: add r14, rcx
    r14 = v7624;

    // 0x18056b6a1: sub r14, rbx
    r14 = t232;

    // 0x18056b6a8: sub r8, r14
    r8 = v7614;

    // 0x18056b6b5: add rdx, r8
    rdx = t233;

    // 0x18056b6c5: mov r11, rdi
    r11 = v7548;

    // 0x18056b6c8: sub r8, rax
    r8 = t234;

    // 0x18056b6cb: add rbx, r14
    rbx = v7589;

    // 0x18056b6ce: sub r8, r14
    r8 = v7677;

    // 0x18056b6d5: sub r9, rbx
    r9 = t235;

    // 0x18056b6d8: sub r9, rdx
    r9 = v7705;

    // 0x18056b6df: mov r14, r12
    r14 = v7501;

    // 0x18056b6e2: sub r8, rdx
    r8 = v7693;

    // 0x18056b6e5: sub r8, r9
    r8 = v7727;

    // 0x18056b6f2: add rdi, r8
    rdi = t236;

    // 0x18056b702: add rbx, r12
    rbx = v7685;

    // 0x18056b705: add rbx, rdx
    rbx = v7763;

    // 0x18056b708: add rbx, r9
    rbx = v7771;

    // 0x18056b70b: mov r15, qword ptr [rbp - 0x10]
    r15 = v6811;

    // 0x18056b713: add rbx, rdi
    rbx = v7779;

    // 0x18056b727: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3293;

    // 0x18056b732: mov rax, qword ptr [rbp - 0x38]
    rax = v5654;

    // 0x18056b736: mov rsi, rax
    rsi = v7820;

    // 0x18056b74b: add rdi, rdx
    rdi = v7816;

    // 0x18056b76a: add rbx, rdx
    rbx = v7844;

    // 0x18056b76d: mov r8, qword ptr [rbp - 0x90]
    r8 = v6977;

    // 0x18056b774: or r8, r15
    r8 = v7862;

    // 0x18056b77b: add rbx, rdi
    rbx = v7834;

    // 0x18056b78f: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3321;

    // 0x18056b7b2: or r14, r15
    r14 = v7787;

    // 0x18056b7b5: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3142;

    // 0x18056b7bc: or rdx, rdi
    rdx = v7932;

    // 0x18056b7bf: mov r9, qword ptr [rbp - 8]
    r9 = v6370;

    // 0x18056b7c3: or rdx, r9
    rdx = v7934;

    // 0x18056b7c6: or rdx, r14
    rdx = v7943;

    // 0x18056b7c9: imul rdx, rsi
    rdx = v7904;

    // 0x18056b7fc: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3323;

    // 0x18056b803: imul rsi, rdx
    rsi = t237;

    // 0x18056b807: add rsi, rcx
    rsi = v8000;

    // 0x18056b80a: add rcx, rdx
    rcx = v7998;

    // 0x18056b80d: imul rsi, rax
    rsi = v8004;

    // 0x18056b811: sub rcx, rsi
    rcx = t238;

    // 0x18056b814: imul rcx, r8
    rcx = t239;

    // 0x18056b818: add rsi, r12
    rsi = v8020;

    // 0x18056b81b: add rsi, rcx
    rsi = t240;

    // 0x18056b825: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5056;

    // 0x18056b82c: or rcx, qword ptr [rbp - 0x150]
    rcx = t241;

    // 0x18056b833: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4888;

    // 0x18056b837: or rsi, rcx
    rsi = t242;

    // 0x18056b83a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3336;

    // 0x18056b841: mov rax, qword ptr [rbp - 0x58]
    rax = v6159;

    // 0x18056b845: sub rcx, rax
    rcx = t243;

    // 0x18056b848: mov rdx, rdi
    rdx = v7932;

    // 0x18056b84b: or rsi, rdi
    rsi = t244;

    // 0x18056b84e: or rsi, r14
    rsi = v8095;

    // 0x18056b855: imul rcx, rsi
    rcx = t245;

    // 0x18056b859: add rcx, rax
    rcx = t246;

    // 0x18056b863: mov rax, qword ptr [rbp - 0x128]
    rax = v6481;

    // 0x18056b878: setne cl
    rcx = t247;

    // 0x18056b883: mov r11, r9
    r11 = v7941;

    // 0x18056b889: or rcx, r15
    rcx = v8168;

    // 0x18056b896: imul rdx, rcx
    rdx = v8188;

    // 0x18056b8a7: imul rax, qword ptr [rbp - 0x188]
    rax = v3349;

    // 0x18056b8b3: mov rcx, r10
    rcx = v7583;

    // 0x18056b8b6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3362;

    // 0x18056b8bd: sub rcx, rdx
    rcx = t248;

    // 0x18056b8c7: add r12, rdx
    r12 = v8221;

    // 0x18056b8ca: mov r8, qword ptr [rbp - 0x118]
    r8 = v6941;

    // 0x18056b8d1: or r8, qword ptr [rbp - 0x40]
    r8 = v8250;

    // 0x18056b8d5: or r8, qword ptr [rbp - 0x68]
    r8 = t249;

    // 0x18056b8e7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3375;

    // 0x18056b8ee: imul rsi, r9
    rsi = t250;

    // 0x18056b8f2: imul r8, r9
    r8 = t251;

    // 0x18056b900: mov rcx, r8
    rcx = v8276;

    // 0x18056b903: mov rax, r8
    rax = v8276;

    // 0x18056b906: imul rcx, rdi
    rcx = t252;

    // 0x18056b90a: add rcx, rsi
    rcx = t253;

    // 0x18056b91f: imul r8, r9
    r8 = t254;

    // 0x18056b923: add r8, rsi
    r8 = t255;

    // 0x18056b926: imul rax, rdx
    rax = t256;

    // 0x18056b934: add rdx, r8
    rdx = t257;

    // 0x18056b937: mov rsi, r9
    rsi = v8270;

    // 0x18056b93a: imul rsi, rdi
    rsi = t258;

    // 0x18056b93e: add rdx, rax
    rdx = t259;

    // 0x18056b941: add rsi, rax
    rsi = t260;

    // 0x18056b948: mov r10, r11
    r10 = v8172;

    // 0x18056b94b: add rcx, rdx
    rcx = v8290;

    // 0x18056b94e: sub rsi, rdx
    rsi = v8349;

    // 0x18056b955: add rsi, rcx
    rsi = v8363;

    // 0x18056b95f: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2792;

    // 0x18056b97b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7055;

    // 0x18056b989: or rcx, rax
    rcx = v8408;

    // 0x18056b9c7: add r14, r15
    r14 = v8466;

    // 0x18056b9ca: imul r13, r14
    r13 = t261;

    // 0x18056b9ce: sub r15, r13
    r15 = t262;

    // 0x18056b9d1: add r11, r15
    r11 = t263;

    // 0x18056b9e3: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4667;

    // 0x18056b9ea: mov rsi, r8
    rsi = v8520;

    // 0x18056b9ed: xor rsi, r9
    rsi = t264;

    // 0x18056b9f0: imul rsi, r9
    rsi = t265;

    // 0x18056b9f4: mov rcx, rsi
    rcx = v8531;

    // 0x18056b9f7: shr rcx, 0x3c
    rcx = t266;

    // 0x18056b9fb: mov rdx, rsi
    rdx = v8531;

    // 0x18056b9fe: shr rdx, 0x20
    rdx = t267;

    // 0x18056ba02: shr rdx, cl
    rdx = t268;

    // 0x18056ba05: sub r14, r13
    r14 = t269;

    // 0x18056ba08: sub r14, r11
    r14 = v8560;

    // 0x18056ba15: xor r8, rdi
    r8 = t270;

    // 0x18056ba18: imul r8, rdi
    r8 = t271;

    // 0x18056ba1c: mov rcx, r8
    rcx = v8585;

    // 0x18056ba1f: shr rcx, 0x3c
    rcx = t272;

    // 0x18056ba23: mov rax, r8
    rax = v8585;

    // 0x18056ba26: shr rax, 0x20
    rax = t273;

    // 0x18056ba2a: shr rax, cl
    rax = t274;

    // 0x18056ba2d: xor rdx, rsi
    rdx = t275;

    // 0x18056ba30: imul rdx, r9
    rdx = t276;

    // 0x18056ba34: xor rax, r8
    rax = t277;

    // 0x18056ba37: imul rax, rdi
    rax = t278;

    // 0x18056ba3b: xor rax, rdx
    rax = t279;

    // 0x18056ba48: xor rcx, rax
    rcx = t280;

    // 0x18056ba55: add rsi, rcx
    rsi = t281;

    // 0x18056ba58: mov rax, qword ptr [rbp - 0x20]
    rax = v3854;

    // 0x18056ba5c: add rax, r15
    rax = t282;

    // 0x18056ba5f: sub rax, r11
    rax = v8664;

    // 0x18056ba6a: sub r14, rax
    r14 = v8568;

    // 0x18056ba72: mov r8, rbx
    r8 = v7896;

    // 0x18056ba80: lea ecx, [rsi + rbx]
    rcx = t283;

    // 0x18056ba83: and ecx, edi
    rcx = t284;

    // 0x18056ba85: mov rax, rbx
    rax = v7896;

    // 0x18056ba97: mov rdx, rsi
    rdx = v8654;

    // 0x18056ba9a: shr rdx, 0x16
    rdx = t285;

    // 0x18056baa3: seta dil
    rdi = t286;

    // 0x18056baa7: add edx, edi
    rdx = t287;

    // 0x18056baa9: add eax, edx
    rax = t288;

    // 0x18056baab: and ebx, eax
    rbx = t289;

    // 0x18056baad: shl rax, 0x16
    rax = t290;

    // 0x18056bab1: or rcx, rax
    rcx = t291;

    // 0x18056bab8: shr rsi, 0x2c
    rsi = t292;

    // 0x18056babc: add esi, r8d
    rsi = t293;

    // 0x18056bac4: seta al
    rax = t294;

    // 0x18056bad0: sete r9b
    r9 = t295;

    // 0x18056bad4: and r9d, edi
    r9 = t296;

    // 0x18056bad7: or r9d, eax
    r9 = t297;

    // 0x18056bada: add r9d, esi
    r9 = t298;

    // 0x18056bae7: and rcx, rax
    rcx = t299;

    // 0x18056baea: shl r9, 0x2c
    r9 = t300;

    // 0x18056baee: add rcx, r9
    rcx = t301;

    // 0x18056baf1: add rcx, r15
    rcx = t302;

    // 0x18056baf4: add r13, qword ptr [rbp - 0x50]
    r13 = t303;

    // 0x18056baf8: sub rcx, r11
    rcx = v8922;

    // 0x18056bafb: add r13, r11
    r13 = v8930;

    // 0x18056bafe: mov rax, qword ptr [rbp - 0x20]
    rax = v8680;

    // 0x18056bb02: sub rcx, rax
    rcx = v8938;

    // 0x18056bb05: add r13, rax
    r13 = v8946;

    // 0x18056bb08: sub rcx, r14
    rcx = v8956;

    // 0x18056bb0b: add r13, r14
    r13 = v8964;

    // 0x18056bb0e: mov r14, qword ptr [rbp - 0x10]
    r14 = v6811;

    // 0x18056bb16: add r13, rcx
    r13 = v8980;

    // 0x18056bb27: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3388;

    // 0x18056bb2e: sub rdx, rax
    rdx = t304;

    // 0x18056bb3b: add rcx, rdx
    rcx = t305;

    // 0x18056bb3e: imul rcx, qword ptr [rbp - 0x48]
    rcx = t306;

    // 0x18056bb50: add rdx, rcx
    rdx = t307;

    // 0x18056bb53: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5316;

    // 0x18056bb5d: mov rax, qword ptr [rbp - 0x168]
    rax = v5423;

    // 0x18056bb64: or rax, qword ptr [rbp - 0x170]
    rax = v5343;

    // 0x18056bb6b: mov r15, qword ptr [rbp - 0xf0]
    r15 = v2673;

    // 0x18056bb72: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6813;

    // 0x18056bb79: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7032;

    // 0x18056bb84: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7527;

    // 0x18056bb8c: mov rdi, qword ptr [rbp - 0x120]
    rdi = v7793;

    // 0x18056bb9a: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7875;

    // 0x18056bba8: mov rdi, qword ptr [rbp - 0x90]
    rdi = v7977;

    // 0x18056bbb6: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v8044;

    // 0x18056bbc4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8124;

    // 0x18056bbd2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8204;

    // 0x18056bbe4: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8383;

    // 0x18056bc25: mov r10, qword ptr [rbp - 0x38]
    r10 = v5654;

    // 0x18056bc29: imul rdx, r10
    rdx = v9266;

    // 0x18056bc37: imul rdi, r10
    rdi = v9274;

    // 0x18056bc3b: imul rsi, r10
    rsi = v9258;

    // 0x18056bc4d: imul r10, rcx
    r10 = v9295;

    // 0x18056bc5e: imul rcx, qword ptr [rbp - 0x60]
    rcx = t308;

    // 0x18056bc63: sub r10, rcx
    r10 = t309;

    // 0x18056bc70: add rsi, r10
    rsi = t310;

    // 0x18056bc73: imul rsi, qword ptr [rbp - 0x18]
    rsi = 0x0;

    // 0x18056bc78: sub r10, rsi
    r10 = v9315;

    // 0x18056bc85: add r8, r10
    r8 = t311;

    // 0x18056bc88: mov rbx, qword ptr [rbp - 8]
    rbx = v6370;

    // 0x18056bc8c: imul r8, rbx
    r8 = 0x0;

    // 0x18056bc90: sub r10, r8
    r10 = v9337;

    // 0x18056bc9d: add r9, r10
    r9 = t312;

    // 0x18056bca0: mov r13, qword ptr [rbp - 0x30]
    r13 = v6505;

    // 0x18056bca4: imul r9, r13
    r9 = 0x0;

    // 0x18056bca8: sub r10, r9
    r10 = v9361;

    // 0x18056bcab: mov r11, r10
    r11 = v9385;

    // 0x18056bcb8: add r10, r11
    r10 = t313;

    // 0x18056bcbb: mov r11, r14
    r11 = v8988;

    // 0x18056bcbe: imul r10, r14
    r10 = 0x0;

    // 0x18056bcc2: or r11, rbx
    r11 = v9355;

    // 0x18056bcc5: or r11, rax
    r11 = v9247;

    // 0x18056bcc8: or r11, qword ptr [rbp - 0xa8]
    r11 = v6959;

    // 0x18056bcd9: imul rax, r11
    rax = t314;

    // 0x18056bce7: add r11, rax
    r11 = t315;

    // 0x18056bcf9: mov r12, qword ptr [rbp - 0xe0]
    r12 = v3254;

    // 0x18056bd00: mov r11, qword ptr [rbp - 0x160]
    r11 = v5899;

    // 0x18056bd07: add r11, r12
    r11 = t316;

    // 0x18056bd14: add rax, r11
    rax = t317;

    // 0x18056bd17: add rax, rdi
    rax = t318;

    // 0x18056bd1a: imul rax, qword ptr [rbp - 0xe8]
    rax = t319;

    // 0x18056bd22: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5928;

    // 0x18056bd39: sub rdi, rax
    rdi = t320;

    // 0x18056bd3c: add r11, rdi
    r11 = t321;

    // 0x18056bd3f: imul r11, qword ptr [rbp - 0x78]
    r11 = v9525;

    // 0x18056bd44: mov rbx, rdi
    rbx = v9517;

    // 0x18056bd47: mov r15, qword ptr [rbp - 0x100]
    r15 = v3056;

    // 0x18056bd4e: sub rbx, r15
    rbx = t322;

    // 0x18056bd51: sub rbx, r11
    rbx = t323;

    // 0x18056bd5e: add r14, rbx
    r14 = t324;

    // 0x18056bd61: imul r14, qword ptr [rbp - 0x18]
    r14 = 0x0;

    // 0x18056bd66: add rdi, qword ptr [rbp - 0x148]
    rdi = t325;

    // 0x18056bd6d: sub rdi, r11
    rdi = t326;

    // 0x18056bd70: sub rdi, r14
    rdi = v9579;

    // 0x18056bd7d: add rbx, rdi
    rbx = t327;

    // 0x18056bd80: imul rbx, r13
    rbx = 0x0;

    // 0x18056bd87: add rdx, rax
    rdx = t328;

    // 0x18056bd8a: add rdx, r11
    rdx = t329;

    // 0x18056bd8d: add rdx, r14
    rdx = v9625;

    // 0x18056bd9a: add rax, rdx
    rax = t330;

    // 0x18056bd9d: add rax, rbx
    rax = v9643;

    // 0x18056bda0: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2673;

    // 0x18056bdc2: mov rax, qword ptr [rbp - 0x20]
    rax = v9280;

    // 0x18056bdc9: add rax, rcx
    rax = t331;

    // 0x18056bdcc: add rax, rsi
    rax = v9703;

    // 0x18056bdcf: add rax, r8
    rax = v9711;

    // 0x18056bdd2: add rax, r9
    rax = v9719;

    // 0x18056bdd5: add rax, r10
    rax = v9727;

    // 0x18056bdd8: mov rcx, rax
    rcx = v9735;

    // 0x18056bde5: add rax, rcx
    rax = t332;

    // 0x18056bde8: add rax, qword ptr [rbp - 0x28]
    rax = t333;

    // 0x18056bdec: mov r12, rdx
    r12 = v9659;

    // 0x18056bdf6: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803f8d22: mov rbp, qword ptr [r12 + 0x198]
    rbp = v9651;

    // 0x1803f8d2a: mov rax, qword ptr [r12 + 0x78]
    rax = v9106;

    // 0x1803d0c0d: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc;
    *(uint64_t*)0x7fff001fee38 = 0x1803d0c12;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee7f = t341;
    *(uint8_t*)0x7fff001fee7e = t342;
    *(uint8_t*)0x7fff001fee7d = t343;
    *(uint8_t*)0x7fff001fee7c = t344;
    *(uint8_t*)0x7fff001fee7b = t345;
    *(uint8_t*)0x7fff001fee7a = t346;
    *(uint8_t*)0x7fff001fee79 = t347;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t348;
    *(uint8_t*)0x7fff001fee26 = t349;
    *(uint8_t*)0x7fff001fee25 = t350;
    *(uint8_t*)0x7fff001fee24 = t351;
    *(uint8_t*)0x7fff001fee23 = t352;
    *(uint8_t*)0x7fff001fee22 = t353;
    *(uint8_t*)0x7fff001fee21 = t354;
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
    *(uint8_t*)0x7fff001feebf = t355;
    *(uint8_t*)0x7fff001feebe = t356;
    *(uint8_t*)0x7fff001feebd = t357;
    *(uint8_t*)0x7fff001feebc = t358;
    *(uint8_t*)0x7fff001feebb = t359;
    *(uint8_t*)0x7fff001feeba = t360;
    *(uint8_t*)0x7fff001feeb9 = t361;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t362;
    *(uint8_t*)0x7fff001feec6 = t363;
    *(uint8_t*)0x7fff001feec5 = t364;
    *(uint8_t*)0x7fff001feec4 = t365;
    *(uint8_t*)0x7fff001feec3 = t366;
    *(uint8_t*)0x7fff001feec2 = t367;
    *(uint8_t*)0x7fff001feec1 = t368;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t369;
    *(uint8_t*)0x7fff001feee6 = t370;
    *(uint8_t*)0x7fff001feee5 = t371;
    *(uint8_t*)0x7fff001feee4 = t372;
    *(uint8_t*)0x7fff001feee3 = t373;
    *(uint8_t*)0x7fff001feee2 = t374;
    *(uint8_t*)0x7fff001feee1 = t375;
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
    *(uint8_t*)0x7fff001feeff = t376;
    *(uint8_t*)0x7fff001feefe = t377;
    *(uint8_t*)0x7fff001feefd = t378;
    *(uint8_t*)0x7fff001feefc = t379;
    *(uint8_t*)0x7fff001feefb = t380;
    *(uint8_t*)0x7fff001feefa = t381;
    *(uint8_t*)0x7fff001feef9 = t382;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t383;
    *(uint8_t*)0x7fff001fef0e = t384;
    *(uint8_t*)0x7fff001fef0d = t385;
    *(uint8_t*)0x7fff001fef0c = t386;
    *(uint8_t*)0x7fff001fef0b = t387;
    *(uint8_t*)0x7fff001fef0a = t388;
    *(uint8_t*)0x7fff001fef09 = t389;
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
    *(uint8_t*)0x7fff001fef37 = t390;
    *(uint8_t*)0x7fff001fef36 = t391;
    *(uint8_t*)0x7fff001fef35 = t392;
    *(uint8_t*)0x7fff001fef34 = t393;
    *(uint8_t*)0x7fff001fef33 = t394;
    *(uint8_t*)0x7fff001fef32 = t395;
    *(uint8_t*)0x7fff001fef31 = t396;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t397;
    *(uint8_t*)0x7fff001fef66 = t398;
    *(uint8_t*)0x7fff001fef65 = t399;
    *(uint8_t*)0x7fff001fef64 = t400;
    *(uint8_t*)0x7fff001fef63 = t401;
    *(uint8_t*)0x7fff001fef62 = t402;
    *(uint8_t*)0x7fff001fef61 = t403;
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
    *(uint8_t*)0x7fff001fef7f = t404;
    *(uint8_t*)0x7fff001fef7e = t405;
    *(uint8_t*)0x7fff001fef7d = t406;
    *(uint8_t*)0x7fff001fef7c = t407;
    *(uint8_t*)0x7fff001fef7b = t408;
    *(uint8_t*)0x7fff001fef7a = t409;
    *(uint8_t*)0x7fff001fef79 = t410;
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
    *(uint8_t*)0x7fff001fefbf = t411;
    *(uint8_t*)0x7fff001fefbe = t412;
    *(uint8_t*)0x7fff001fefbd = t413;
    *(uint8_t*)0x7fff001fefbc = t414;
    *(uint8_t*)0x7fff001fefbb = t415;
    *(uint8_t*)0x7fff001fefba = t416;
    *(uint8_t*)0x7fff001fefb9 = t417;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d0c1c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815855ab: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815855bc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18056a6cc: push rbp
    *(uint8_t*)0x7fff001fee37 = t411;
    *(uint8_t*)0x7fff001fee36 = t412;
    *(uint8_t*)0x7fff001fee35 = t413;
    *(uint8_t*)0x7fff001fee34 = t414;
    *(uint8_t*)0x7fff001fee33 = t415;
    *(uint8_t*)0x7fff001fee32 = t416;
    *(uint8_t*)0x7fff001fee31 = t417;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18056a780: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2851;

    // 0x18056a7c2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x1d;
    *(uint8_t*)0x7fff001fed36 = 0x73;
    *(uint8_t*)0x7fff001fed35 = 0x82;
    *(uint8_t*)0x7fff001fed34 = 0x16;
    *(uint8_t*)0x7fff001fed33 = 0xad;
    *(uint8_t*)0x7fff001fed32 = 0x1b;
    *(uint8_t*)0x7fff001fed31 = 0x2f;
    *(uint64_t*)0x7fff001fed30 = v3056;

    // 0x18056a7e5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18056a7f2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3103;

    // 0x18056a806: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8ea4a6a8e260f35f;

    // 0x18056a80c: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3142;

    // 0x18056a81f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8ea4a6a8e260f360;

    // 0x18056a825: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x18056a858: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t418;
    *(uint8_t*)0x7fff001fee26 = t419;
    *(uint8_t*)0x7fff001fee25 = t420;
    *(uint8_t*)0x7fff001fee24 = t421;
    *(uint8_t*)0x7fff001fee23 = t422;
    *(uint8_t*)0x7fff001fee22 = t423;
    *(uint8_t*)0x7fff001fee21 = t424;
    *(uint64_t*)0x7fff001fee20 = v3228;

    // 0x18056a861: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t425;
    *(uint8_t*)0x7fff001fedd6 = t426;
    *(uint8_t*)0x7fff001fedd5 = t427;
    *(uint8_t*)0x7fff001fedd4 = t428;
    *(uint8_t*)0x7fff001fedd3 = t429;
    *(uint8_t*)0x7fff001fedd2 = t430;
    *(uint8_t*)0x7fff001fedd1 = t431;
    *(uint64_t*)0x7fff001fedd0 = v3241;

    // 0x18056a86a: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3254;

    // 0x18056a876: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t432;
    *(uint8_t*)0x7fff001fedc6 = t433;
    *(uint8_t*)0x7fff001fedc5 = t434;
    *(uint8_t*)0x7fff001fedc4 = t435;
    *(uint8_t*)0x7fff001fedc3 = t436;
    *(uint8_t*)0x7fff001fedc2 = t437;
    *(uint8_t*)0x7fff001fedc1 = t438;
    *(uint64_t*)0x7fff001fedc0 = v3267;

    // 0x18056a882: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t439;
    *(uint8_t*)0x7fff001fede6 = t440;
    *(uint8_t*)0x7fff001fede5 = t441;
    *(uint8_t*)0x7fff001fede4 = t442;
    *(uint8_t*)0x7fff001fede3 = t443;
    *(uint8_t*)0x7fff001fede2 = t444;
    *(uint8_t*)0x7fff001fede1 = t445;
    *(uint64_t*)0x7fff001fede0 = v3280;

    // 0x18056a88e: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v3293;

    // 0x18056a8a5: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t446;
    *(uint8_t*)0x7fff001fee2e = t447;
    *(uint8_t*)0x7fff001fee2d = t448;
    *(uint8_t*)0x7fff001fee2c = t449;
    *(uint8_t*)0x7fff001fee2b = t450;
    *(uint8_t*)0x7fff001fee2a = t451;
    *(uint8_t*)0x7fff001fee29 = t452;
    *(uint64_t*)0x7fff001fee28 = v3308;

    // 0x18056a8b9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t453;
    *(uint8_t*)0x7fff001fed7e = t454;
    *(uint8_t*)0x7fff001fed7d = t455;
    *(uint8_t*)0x7fff001fed7c = t456;
    *(uint8_t*)0x7fff001fed7b = t457;
    *(uint8_t*)0x7fff001fed7a = t458;
    *(uint8_t*)0x7fff001fed79 = t459;
    *(uint64_t*)0x7fff001fed78 = v3323;

    // 0x18056a8c8: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t460;
    *(uint8_t*)0x7fff001fedae = t461;
    *(uint8_t*)0x7fff001fedad = t462;
    *(uint8_t*)0x7fff001fedac = t463;
    *(uint8_t*)0x7fff001fedab = t464;
    *(uint8_t*)0x7fff001fedaa = t465;
    *(uint8_t*)0x7fff001feda9 = t466;
    *(uint64_t*)0x7fff001feda8 = v3336;

    // 0x18056a8d7: mov qword ptr [rbp - 0x188], r13
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x60;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x4;
    *(uint64_t*)0x7fff001feca8 = v3349;

    // 0x18056a8e6: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v3362;

    // 0x18056a8f5: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t474;
    *(uint8_t*)0x7fff001fed5e = t475;
    *(uint8_t*)0x7fff001fed5d = t476;
    *(uint8_t*)0x7fff001fed5c = t477;
    *(uint8_t*)0x7fff001fed5b = t478;
    *(uint8_t*)0x7fff001fed5a = t479;
    *(uint8_t*)0x7fff001fed59 = t480;
    *(uint64_t*)0x7fff001fed58 = v3375;

    // 0x18056a904: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t481;
    *(uint8_t*)0x7fff001fed3e = t482;
    *(uint8_t*)0x7fff001fed3d = t483;
    *(uint8_t*)0x7fff001fed3c = t484;
    *(uint8_t*)0x7fff001fed3b = t485;
    *(uint8_t*)0x7fff001fed3a = t486;
    *(uint8_t*)0x7fff001fed39 = t487;
    *(uint64_t*)0x7fff001fed38 = v3388;

    // 0x18056a913: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3401;

    // 0x18056a91a: mov dword ptr [rdx + rcx], esi
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = 0x0;
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x18056a92d: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xf0;
    *(uint64_t*)0x7fff001fecb8 = v3321;

    // 0x18056a94b: mov qword ptr [rdx + r15], r9
    *(uint8_t*)0x7fff001fed27 = t488;
    *(uint8_t*)0x7fff001fed26 = t489;
    *(uint8_t*)0x7fff001fed25 = t490;
    *(uint8_t*)0x7fff001fed24 = t491;
    *(uint8_t*)0x7fff001fed23 = t492;
    *(uint8_t*)0x7fff001fed22 = t493;
    *(uint8_t*)0x7fff001fed21 = t494;
    *(uint64_t*)0x7fff001fed20 = v3306;

    // 0x18056a970: mov qword ptr [rdx + r15], rdi
    *(uint8_t*)0x7fff001fed27 = t446;
    *(uint8_t*)0x7fff001fed26 = t447;
    *(uint8_t*)0x7fff001fed25 = t448;
    *(uint8_t*)0x7fff001fed24 = t449;
    *(uint8_t*)0x7fff001fed23 = t450;
    *(uint8_t*)0x7fff001fed22 = t451;
    *(uint8_t*)0x7fff001fed21 = t452;
    *(uint64_t*)0x7fff001fed20 = v3308;

    // 0x18056a995: mov qword ptr [rdx + r15], r14
    *(uint8_t*)0x7fff001fed27 = t474;
    *(uint8_t*)0x7fff001fed26 = t475;
    *(uint8_t*)0x7fff001fed25 = t476;
    *(uint8_t*)0x7fff001fed24 = t477;
    *(uint8_t*)0x7fff001fed23 = t478;
    *(uint8_t*)0x7fff001fed22 = t479;
    *(uint8_t*)0x7fff001fed21 = t480;
    *(uint64_t*)0x7fff001fed20 = v3375;

    // 0x18056a9ba: mov qword ptr [rdx + r15], r13
    *(uint64_t*)0x7fff001fed20 = v3349;

    // 0x18056a9e6: mov qword ptr [rdx + r15], rcx
    *(uint8_t*)0x7fff001fed27 = t495;
    *(uint8_t*)0x7fff001fed26 = t496;
    *(uint8_t*)0x7fff001fed25 = t497;
    *(uint8_t*)0x7fff001fed24 = t498;
    *(uint8_t*)0x7fff001fed23 = t499;
    *(uint8_t*)0x7fff001fed22 = t500;
    *(uint8_t*)0x7fff001fed21 = t501;
    *(uint64_t*)0x7fff001fed20 = v3641;

    // 0x18056aa34: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x43;
    *(uint8_t*)0x7fff001fedb6 = 0xc0;
    *(uint8_t*)0x7fff001fedb5 = 0x48;
    *(uint8_t*)0x7fff001fedb4 = 0x62;
    *(uint8_t*)0x7fff001fedb3 = 0x9f;
    *(uint8_t*)0x7fff001fedb2 = 0x14;
    *(uint8_t*)0x7fff001fedb1 = 0xc7;
    *(uint64_t*)0x7fff001fedb0 = v3069;

    // 0x18056aa65: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3761;

    // 0x18056aab6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3854;

    // 0x18056aaba: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3172;

    // 0x18056aac6: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3888;

    // 0x18056aace: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3903;

    // 0x18056aada: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3922;

    // 0x18056aaf7: cmp rdx, 4
    *(bytes<0>*)<sym> = t502;

    // 0x18056aafb: adc eax, 0
    *(bytes<0>*)<sym> = t503;

    // 0x18056ab02: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001fed27 = t504;
    *(uint8_t*)0x7fff001fed26 = t505;
    *(uint8_t*)0x7fff001fed25 = t506;
    *(uint8_t*)0x7fff001fed24 = t507;
    *(uint8_t*)0x7fff001fed23 = t508;
    *(uint8_t*)0x7fff001fed22 = t509;
    *(uint8_t*)0x7fff001fed21 = t510;
    *(uint64_t*)0x7fff001fed20 = v3974;

    // 0x18056ab25: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t511;
    *(uint8_t*)0x7fff001fee2e = t512;
    *(uint8_t*)0x7fff001fee2d = t513;
    *(uint8_t*)0x7fff001fee2c = t514;
    *(uint8_t*)0x7fff001fee2b = t515;
    *(uint8_t*)0x7fff001fee2a = t516;
    *(uint8_t*)0x7fff001fee29 = t517;
    *(uint64_t*)0x7fff001fee28 = v4019;

    // 0x18056ab32: mov r14d, r8d
    *(bytes<0>*)<sym> = t518;

    // 0x18056ab35: and r14d, eax
    *(bytes<0>*)<sym> = t519;

    // 0x18056ab38: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x18056ab3f: lea r12d, [r8 + 0x20]
    *(bytes<0>*)<sym> = t520;

    // 0x18056ab43: and r12d, eax
    *(bytes<0>*)<sym> = t521;

    // 0x18056ab4d: mov ecx, r13d
    *(bytes<0>*)<sym> = t522;

    // 0x18056ab50: and ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x18056ab52: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = t524;
    *(uint8_t*)0x7fff001fedea = t525;
    *(uint8_t*)0x7fff001fede9 = t526;
    *(uint32_t*)0x7fff001fede8 = v4087;

    // 0x18056ab57: cmp r12d, 0x20
    *(bytes<0>*)<sym> = t527;

    // 0x18056ab5e: lea r15d, [rcx + r13]
    *(bytes<0>*)<sym> = t528;

    // 0x18056ab72: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = t529;

    // 0x18056ab7c: and edx, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x18056ab7e: add edx, r8d
    *(bytes<0>*)<sym> = t531;

    // 0x18056ab95: mov ebx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t532;

    // 0x18056ac38: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t533;
    *(uint8_t*)0x7fff001fed8e = t534;
    *(uint8_t*)0x7fff001fed8d = t535;
    *(uint8_t*)0x7fff001fed8c = t536;
    *(uint8_t*)0x7fff001fed8b = t537;
    *(uint8_t*)0x7fff001fed8a = t538;
    *(uint8_t*)0x7fff001fed89 = t539;
    *(uint64_t*)0x7fff001fed88 = v4322;

    // 0x18056ac8d: cmp r15, rcx
    *(bytes<0>*)<sym> = t540;

    // 0x18056ac9a: and r15d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x18056aca0: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t542;
    *(uint8_t*)0x7fff001fee26 = t543;
    *(uint8_t*)0x7fff001fee25 = t544;
    *(uint8_t*)0x7fff001fee24 = t545;
    *(uint8_t*)0x7fff001fee23 = t546;
    *(uint8_t*)0x7fff001fee22 = t547;
    *(uint8_t*)0x7fff001fee21 = t548;
    *(uint64_t*)0x7fff001fee20 = v4502;

    // 0x18056accb: lea r9d, [rcx + 0x18]
    *(bytes<0>*)<sym> = t549;

    // 0x18056acd4: and r9d, esi
    *(bytes<0>*)<sym> = t550;

    // 0x18056acd7: cmp r9d, r14d
    *(bytes<0>*)<sym> = t551;

    // 0x18056acda: adc r13d, 0
    *(bytes<0>*)<sym> = t552;

    // 0x18056ace8: and ecx, esi
    *(bytes<0>*)<sym> = t553;

    // 0x18056acea: cmp ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t554;

    // 0x18056aced: adc r8d, 0
    *(bytes<0>*)<sym> = t555;

    // 0x18056ad75: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4790;

    // 0x18056ad89: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t556;
    *(uint8_t*)0x7fff001fed6e = t557;
    *(uint8_t*)0x7fff001fed6d = t558;
    *(uint8_t*)0x7fff001fed6c = t559;
    *(uint8_t*)0x7fff001fed6b = t436;
    *(uint8_t*)0x7fff001fed6a = t437;
    *(uint8_t*)0x7fff001fed69 = t438;
    *(uint64_t*)0x7fff001fed68 = v4667;

    // 0x18056adc4: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4888;

    // 0x18056addf: mov qword ptr [rdi + r13], rcx
    *(uint8_t*)0x7fff001fed27 = t560;
    *(uint8_t*)0x7fff001fed26 = t561;
    *(uint8_t*)0x7fff001fed25 = t562;
    *(uint8_t*)0x7fff001fed24 = t563;
    *(uint8_t*)0x7fff001fed23 = t564;
    *(uint8_t*)0x7fff001fed22 = t565;
    *(uint8_t*)0x7fff001fed21 = t566;
    *(uint64_t*)0x7fff001fed20 = v4915;

    // 0x18056adee: mov qword ptr [rdi + r13], rcx
    *(uint8_t*)0x7fff001fed27 = t567;
    *(uint8_t*)0x7fff001fed26 = t568;
    *(uint8_t*)0x7fff001fed25 = t569;
    *(uint8_t*)0x7fff001fed24 = t570;
    *(uint8_t*)0x7fff001fed23 = t571;
    *(uint8_t*)0x7fff001fed22 = t572;
    *(uint8_t*)0x7fff001fed21 = t573;
    *(uint64_t*)0x7fff001fed20 = v4932;

    // 0x18056ae1e: mov qword ptr [r11 + r13], rcx
    *(uint64_t*)0x7fff001fed20 = v4989;

    // 0x18056ae38: cmp rbx, rcx
    *(bytes<0>*)<sym> = t574;

    // 0x18056ae43: mov qword ptr [r8 + r13], rcx
    *(uint8_t*)0x7fff001fed27 = 0x7d;
    *(uint8_t*)0x7fff001fed26 = 0xf9;
    *(uint8_t*)0x7fff001fed25 = 0xe5;
    *(uint8_t*)0x7fff001fed24 = 0xf5;
    *(uint8_t*)0x7fff001fed23 = 0xd8;
    *(uint8_t*)0x7fff001fed22 = 0x15;
    *(uint8_t*)0x7fff001fed21 = 0x56;
    *(uint64_t*)0x7fff001fed20 = v5037;

    // 0x18056ae53: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5056;

    // 0x18056ae64: and r10d, edx
    *(bytes<0>*)<sym> = t575;

    // 0x18056ae67: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t576;
    *(uint8_t*)0x7fff001fee2e = t577;
    *(uint8_t*)0x7fff001fee2d = t578;
    *(uint8_t*)0x7fff001fee2c = t579;
    *(uint8_t*)0x7fff001fee2b = t580;
    *(uint8_t*)0x7fff001fee2a = t581;
    *(uint8_t*)0x7fff001fee29 = t582;
    *(uint64_t*)0x7fff001fee28 = v5074;

    // 0x18056ae6b: or r10d, r15d
    *(bytes<0>*)<sym> = t583;

    // 0x18056af21: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v5054;

    // 0x18056af31: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5316;

    // 0x18056af3a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5343;

    // 0x18056af80: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5423;

    // 0x18056af94: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5445;

    // 0x18056b062: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5654;

    // 0x18056b0ad: cmp rbx, rcx
    *(bytes<0>*)<sym> = t584;

    // 0x18056b0e0: and ebx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x18056b0e2: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t586;
    *(uint8_t*)0x7fff001fed4e = t587;
    *(uint8_t*)0x7fff001fed4d = t588;
    *(uint8_t*)0x7fff001fed4c = t589;
    *(uint8_t*)0x7fff001fed4b = t590;
    *(uint8_t*)0x7fff001fed4a = t591;
    *(uint8_t*)0x7fff001fed49 = t592;
    *(uint64_t*)0x7fff001fed48 = v5830;

    // 0x18056b11c: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t593;
    *(uint8_t*)0x7fff001fecd6 = t594;
    *(uint8_t*)0x7fff001fecd5 = t595;
    *(uint8_t*)0x7fff001fecd4 = t596;
    *(uint8_t*)0x7fff001fecd3 = t597;
    *(uint8_t*)0x7fff001fecd2 = t598;
    *(uint8_t*)0x7fff001fecd1 = t599;
    *(uint64_t*)0x7fff001fecd0 = v5899;

    // 0x18056b131: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0x7d;
    *(uint8_t*)0x7fff001fecde = 0x20;
    *(uint8_t*)0x7fff001fecdd = 0x6e;
    *(uint8_t*)0x7fff001fecdc = 0xeb;
    *(uint8_t*)0x7fff001fecdb = 0x24;
    *(uint8_t*)0x7fff001fecda = 0x71;
    *(uint8_t*)0x7fff001fecd9 = 0x40;
    *(uint64_t*)0x7fff001fecd8 = v5928;

    // 0x18056b15d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t600;
    *(uint8_t*)0x7fff001fed9e = t601;
    *(uint8_t*)0x7fff001fed9d = t602;
    *(uint8_t*)0x7fff001fed9c = t603;
    *(uint8_t*)0x7fff001fed9b = t604;
    *(uint8_t*)0x7fff001fed9a = t605;
    *(uint8_t*)0x7fff001fed99 = t606;
    *(uint64_t*)0x7fff001fed98 = v5974;

    // 0x18056b1cc: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6101;

    // 0x18056b27a: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xa6;
    *(uint8_t*)0x7fff001fed06 = 0x1a;
    *(uint8_t*)0x7fff001fed05 = 0xcc;
    *(uint8_t*)0x7fff001fed04 = 0x65;
    *(uint8_t*)0x7fff001fed03 = 0x41;
    *(uint8_t*)0x7fff001fed02 = 0x9;
    *(uint8_t*)0x7fff001fed01 = 0xb7;
    *(uint64_t*)0x7fff001fed00 = v6310;

    // 0x18056b298: mov qword ptr [rbp - 0x138], rbx
    *(uint8_t*)0x7fff001fecff = 0x2d;
    *(uint8_t*)0x7fff001fecfe = 0x62;
    *(uint8_t*)0x7fff001fecfd = 0x9c;
    *(uint8_t*)0x7fff001fecfc = 0x58;
    *(uint8_t*)0x7fff001fecfb = 0xd4;
    *(uint8_t*)0x7fff001fecfa = 0x72;
    *(uint8_t*)0x7fff001fecf9 = 0x97;
    *(uint64_t*)0x7fff001fecf8 = v6348;

    // 0x18056b2a9: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6370;

    // 0x18056b2c1: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v6159;

    // 0x18056b2fc: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x1a;
    *(uint8_t*)0x7fff001fed0e = 0xe0;
    *(uint8_t*)0x7fff001fed0d = 0x34;
    *(uint8_t*)0x7fff001fed0c = 0xb6;
    *(uint8_t*)0x7fff001fed0b = 0x42;
    *(uint8_t*)0x7fff001fed0a = 0xa;
    *(uint8_t*)0x7fff001fed09 = 0xda;
    *(uint64_t*)0x7fff001fed08 = v6481;

    // 0x18056b33f: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x46;
    *(uint8_t*)0x7fff001fecee = 0xe0;
    *(uint8_t*)0x7fff001feced = 0x48;
    *(uint8_t*)0x7fff001fecec = 0xe6;
    *(uint8_t*)0x7fff001feceb = 0xe4;
    *(uint8_t*)0x7fff001fecea = 0x25;
    *(uint8_t*)0x7fff001fece9 = 0xbe;
    *(uint64_t*)0x7fff001fece8 = v6561;

    // 0x18056b3a4: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6505;

    // 0x18056b3f6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t607;
    *(uint8_t*)0x7fff001fee0e = t608;
    *(uint8_t*)0x7fff001fee0d = t609;
    *(uint8_t*)0x7fff001fee0c = t610;
    *(uint8_t*)0x7fff001fee0b = t611;
    *(uint8_t*)0x7fff001fee0a = t612;
    *(uint8_t*)0x7fff001fee09 = t613;
    *(uint64_t*)0x7fff001fee08 = v6813;

    // 0x18056b461: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t614;
    *(uint8_t*)0x7fff001fedd6 = t615;
    *(uint8_t*)0x7fff001fedd5 = t616;
    *(uint8_t*)0x7fff001fedd4 = t617;
    *(uint8_t*)0x7fff001fedd3 = t618;
    *(uint8_t*)0x7fff001fedd2 = t619;
    *(uint8_t*)0x7fff001fedd1 = t620;
    *(uint64_t*)0x7fff001fedd0 = v6919;

    // 0x18056b46f: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t621;
    *(uint8_t*)0x7fff001fed1e = t622;
    *(uint8_t*)0x7fff001fed1d = t623;
    *(uint8_t*)0x7fff001fed1c = t624;
    *(uint8_t*)0x7fff001fed1b = t625;
    *(uint8_t*)0x7fff001fed1a = t626;
    *(uint8_t*)0x7fff001fed19 = t627;
    *(uint64_t*)0x7fff001fed18 = v6941;

    // 0x18056b479: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t628;
    *(uint8_t*)0x7fff001fed8e = t629;
    *(uint8_t*)0x7fff001fed8d = t630;
    *(uint8_t*)0x7fff001fed8c = t631;
    *(uint8_t*)0x7fff001fed8b = t632;
    *(uint8_t*)0x7fff001fed8a = t633;
    *(uint8_t*)0x7fff001fed89 = t634;
    *(uint64_t*)0x7fff001fed88 = v6959;

    // 0x18056b484: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t635;
    *(uint8_t*)0x7fff001feda6 = t636;
    *(uint8_t*)0x7fff001feda5 = t637;
    *(uint8_t*)0x7fff001feda4 = t638;
    *(uint8_t*)0x7fff001feda3 = t639;
    *(uint8_t*)0x7fff001feda2 = t640;
    *(uint8_t*)0x7fff001feda1 = t641;
    *(uint64_t*)0x7fff001feda0 = v6977;

    // 0x18056b49c: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6811;

    // 0x18056b4a3: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t642;
    *(uint8_t*)0x7fff001fed96 = t643;
    *(uint8_t*)0x7fff001fed95 = t644;
    *(uint8_t*)0x7fff001fed94 = t645;
    *(uint8_t*)0x7fff001fed93 = t646;
    *(uint8_t*)0x7fff001fed92 = t647;
    *(uint8_t*)0x7fff001fed91 = t648;
    *(uint64_t*)0x7fff001fed90 = v7032;

    // 0x18056b4b8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7055;

    // 0x18056b4d3: cmp rcx, 4
    *(bytes<0>*)<sym> = 0x0;

    // 0x18056b636: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t649;
    *(uint8_t*)0x7fff001fedc6 = t650;
    *(uint8_t*)0x7fff001fedc5 = t651;
    *(uint8_t*)0x7fff001fedc4 = t652;
    *(uint8_t*)0x7fff001fedc3 = t653;
    *(uint8_t*)0x7fff001fedc2 = t654;
    *(uint8_t*)0x7fff001fedc1 = t655;
    *(uint64_t*)0x7fff001fedc0 = v7527;

    // 0x18056b716: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = t656;
    *(uint8_t*)0x7fff001fed16 = t657;
    *(uint8_t*)0x7fff001fed15 = t658;
    *(uint8_t*)0x7fff001fed14 = t659;
    *(uint8_t*)0x7fff001fed13 = t660;
    *(uint8_t*)0x7fff001fed12 = t661;
    *(uint8_t*)0x7fff001fed11 = t662;
    *(uint64_t*)0x7fff001fed10 = v7793;

    // 0x18056b77e: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v7875;

    // 0x18056b7eb: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v7977;

    // 0x18056b81e: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t663;
    *(uint8_t*)0x7fff001fed7e = t664;
    *(uint8_t*)0x7fff001fed7d = t665;
    *(uint8_t*)0x7fff001fed7c = t666;
    *(uint8_t*)0x7fff001fed7b = t667;
    *(uint8_t*)0x7fff001fed7a = t668;
    *(uint8_t*)0x7fff001fed79 = t669;
    *(uint64_t*)0x7fff001fed78 = v8044;

    // 0x18056b851: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t670;
    *(uint8_t*)0x7fff001fedee = t671;
    *(uint8_t*)0x7fff001feded = t672;
    *(uint8_t*)0x7fff001fedec = t673;
    *(uint8_t*)0x7fff001fedeb = t674;
    *(uint8_t*)0x7fff001fedea = t675;
    *(uint8_t*)0x7fff001fede9 = t676;
    *(uint64_t*)0x7fff001fede8 = v8102;

    // 0x18056b85c: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t677;
    *(uint8_t*)0x7fff001fedae = t678;
    *(uint8_t*)0x7fff001fedad = t679;
    *(uint8_t*)0x7fff001fedac = t680;
    *(uint8_t*)0x7fff001fedab = t681;
    *(uint8_t*)0x7fff001fedaa = t682;
    *(uint8_t*)0x7fff001feda9 = t683;
    *(uint64_t*)0x7fff001feda8 = v8124;

    // 0x18056b8af: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v8204;

    // 0x18056b958: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t684;
    *(uint8_t*)0x7fff001fed5e = t685;
    *(uint8_t*)0x7fff001fed5d = t686;
    *(uint8_t*)0x7fff001fed5c = t687;
    *(uint8_t*)0x7fff001fed5b = t688;
    *(uint8_t*)0x7fff001fed5a = t689;
    *(uint8_t*)0x7fff001fed59 = t690;
    *(uint64_t*)0x7fff001fed58 = v8383;

    // 0x18056b977: cmp rax, 0xc
    *(bytes<0>*)<sym> = 0x0;

    // 0x18056b99a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xb8;
    *(uint8_t*)0x7fff001fede6 = 0x1a;
    *(uint8_t*)0x7fff001fede5 = 0x9f;
    *(uint8_t*)0x7fff001fede4 = 0xba;
    *(uint8_t*)0x7fff001fede3 = 0xf;
    *(uint8_t*)0x7fff001fede2 = 0xfc;
    *(uint8_t*)0x7fff001fede1 = 0x20;
    *(uint64_t*)0x7fff001fede0 = v8449;

    // 0x18056ba66: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8680;

    // 0x18056ba80: lea ecx, [rsi + rbx]
    *(bytes<0>*)<sym> = t691;

    // 0x18056ba83: and ecx, edi
    *(bytes<0>*)<sym> = t692;

    // 0x18056baa0: cmp r9d, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x18056baa7: add edx, edi
    *(bytes<0>*)<sym> = t694;

    // 0x18056baa9: add eax, edx
    *(bytes<0>*)<sym> = t695;

    // 0x18056baab: and ebx, eax
    *(bytes<0>*)<sym> = t696;

    // 0x18056babc: add esi, r8d
    *(bytes<0>*)<sym> = t697;

    // 0x18056bac1: cmp r10d, ebx
    *(bytes<0>*)<sym> = t698;

    // 0x18056baca: test edx, 0x3fffff
    *(bytes<0>*)<sym> = t699;

    // 0x18056bad4: and r9d, edi
    *(bytes<0>*)<sym> = t700;

    // 0x18056bad7: or r9d, eax
    *(bytes<0>*)<sym> = t701;

    // 0x18056bada: add r9d, esi
    *(bytes<0>*)<sym> = t702;

    // 0x18056bb76: mov qword ptr [r15], rdi
    *(uint8_t*)0x7fff001fee47 = t703;
    *(uint8_t*)0x7fff001fee46 = t704;
    *(uint8_t*)0x7fff001fee45 = t705;
    *(uint8_t*)0x7fff001fee44 = t706;
    *(uint8_t*)0x7fff001fee43 = t707;
    *(uint8_t*)0x7fff001fee42 = t708;
    *(uint8_t*)0x7fff001fee41 = t709;
    *(uint64_t*)0x7fff001fee40 = v9080;

    // 0x18056bb80: mov qword ptr [r15 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t710;
    *(uint8_t*)0x7fff001fee7e = t711;
    *(uint8_t*)0x7fff001fee7d = t712;
    *(uint8_t*)0x7fff001fee7c = t713;
    *(uint8_t*)0x7fff001fee7b = t714;
    *(uint8_t*)0x7fff001fee7a = t715;
    *(uint8_t*)0x7fff001fee79 = t716;
    *(uint64_t*)0x7fff001fee78 = v9093;

    // 0x18056bb88: mov qword ptr [r15 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t717;
    *(uint8_t*)0x7fff001feebe = t718;
    *(uint8_t*)0x7fff001feebd = t719;
    *(uint8_t*)0x7fff001feebc = t720;
    *(uint8_t*)0x7fff001feebb = t721;
    *(uint8_t*)0x7fff001feeba = t722;
    *(uint8_t*)0x7fff001feeb9 = t723;
    *(uint64_t*)0x7fff001feeb8 = v9106;

    // 0x18056bb93: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t724;
    *(uint8_t*)0x7fff001feec6 = t725;
    *(uint8_t*)0x7fff001feec5 = t726;
    *(uint8_t*)0x7fff001feec4 = t727;
    *(uint8_t*)0x7fff001feec3 = t728;
    *(uint8_t*)0x7fff001feec2 = t729;
    *(uint8_t*)0x7fff001feec1 = t730;
    *(uint64_t*)0x7fff001feec0 = v9119;

    // 0x18056bba1: mov qword ptr [r15 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v9132;

    // 0x18056bbaf: mov qword ptr [r15 + 0xc0], rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v9145;

    // 0x18056bbbd: mov qword ptr [r15 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t731;
    *(uint8_t*)0x7fff001fef0e = t732;
    *(uint8_t*)0x7fff001fef0d = t733;
    *(uint8_t*)0x7fff001fef0c = t734;
    *(uint8_t*)0x7fff001fef0b = t735;
    *(uint8_t*)0x7fff001fef0a = t736;
    *(uint8_t*)0x7fff001fef09 = t737;
    *(uint64_t*)0x7fff001fef08 = v9158;

    // 0x18056bbcb: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t738;
    *(uint8_t*)0x7fff001fef36 = t739;
    *(uint8_t*)0x7fff001fef35 = t740;
    *(uint8_t*)0x7fff001fef34 = t741;
    *(uint8_t*)0x7fff001fef33 = t742;
    *(uint8_t*)0x7fff001fef32 = t743;
    *(uint8_t*)0x7fff001fef31 = t744;
    *(uint64_t*)0x7fff001fef30 = v9171;

    // 0x18056bbd6: mov qword ptr [r15 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9184;

    // 0x18056bbdd: mov qword ptr [r15 + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t745;
    *(uint8_t*)0x7fff001fef66 = t746;
    *(uint8_t*)0x7fff001fef65 = t747;
    *(uint8_t*)0x7fff001fef64 = t748;
    *(uint8_t*)0x7fff001fef63 = t749;
    *(uint8_t*)0x7fff001fef62 = t750;
    *(uint8_t*)0x7fff001fef61 = t751;
    *(uint64_t*)0x7fff001fef60 = v8242;

    // 0x18056bbeb: mov qword ptr [r15 + 0x138], rdi
    *(uint8_t*)0x7fff001fef7f = t752;
    *(uint8_t*)0x7fff001fef7e = t753;
    *(uint8_t*)0x7fff001fef7d = t754;
    *(uint8_t*)0x7fff001fef7c = t755;
    *(uint8_t*)0x7fff001fef7b = t756;
    *(uint8_t*)0x7fff001fef7a = t757;
    *(uint8_t*)0x7fff001fef79 = t758;
    *(uint64_t*)0x7fff001fef78 = v9208;

    // 0x18056bbf2: mov qword ptr [r15 + 0x170], r13
    *(uint8_t*)0x7fff001fefb7 = t759;
    *(uint8_t*)0x7fff001fefb6 = t760;
    *(uint8_t*)0x7fff001fefb5 = t761;
    *(uint8_t*)0x7fff001fefb4 = t762;
    *(uint8_t*)0x7fff001fefb3 = t763;
    *(uint8_t*)0x7fff001fefb2 = t764;
    *(uint8_t*)0x7fff001fefb1 = t765;
    *(uint64_t*)0x7fff001fefb0 = v8994;

    // 0x18056bbf9: mov qword ptr [r15 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t766;
    *(uint8_t*)0x7fff001fefbe = t767;
    *(uint8_t*)0x7fff001fefbd = t768;
    *(uint8_t*)0x7fff001fefbc = t769;
    *(uint8_t*)0x7fff001fefbb = t770;
    *(uint8_t*)0x7fff001fefba = t771;
    *(uint8_t*)0x7fff001fefb9 = t772;
    *(uint64_t*)0x7fff001fefb8 = v9045;

    // 0x18056bc3f: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xa5;
    *(uint8_t*)0x7fff001fee16 = 0x1a;
    *(uint8_t*)0x7fff001fee15 = 0x3d;
    *(uint8_t*)0x7fff001fee14 = 0x21;
    *(uint8_t*)0x7fff001fee13 = 0xdf;
    *(uint8_t*)0x7fff001fee12 = 0x49;
    *(uint8_t*)0x7fff001fee11 = 0x14;
    *(uint64_t*)0x7fff001fee10 = v9280;

    // 0x18056bcf2: mov qword ptr [r15 + 0x190], r11
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v9448;

    // 0x18056bda7: mov qword ptr [rdx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t773;
    *(uint8_t*)0x7fff001fefde = t774;
    *(uint8_t*)0x7fff001fefdd = t775;
    *(uint8_t*)0x7fff001fefdc = t776;
    *(uint8_t*)0x7fff001fefdb = t777;
    *(uint8_t*)0x7fff001fefda = t778;
    *(uint8_t*)0x7fff001fefd9 = t779;
    *(uint64_t*)0x7fff001fefd8 = v9651;

    // 0x18056bdbb: mov qword ptr [rdx + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xc6;
    *(uint8_t*)0x7fff001fefe6 = 0x39;
    *(uint8_t*)0x7fff001fefe5 = 0x6b;
    *(uint8_t*)0x7fff001fefe4 = 0x64;
    *(uint8_t*)0x7fff001fefe3 = 0xdc;
    *(uint8_t*)0x7fff001fefe2 = 0x56;
    *(uint8_t*)0x7fff001fefe1 = 0x3b;
    *(uint64_t*)0x7fff001fefe0 = v9674;
```
