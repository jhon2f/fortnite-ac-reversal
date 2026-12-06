# Devirtualized pseudocode — chain driver_14049af75

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049af75` |
| seed | `0xed060d20ce3d6a17` |
| insns_emulated | `3820` |
| expected_insns | `921` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xd59cda004d48822` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 898 |
| raw mem_writes | 6761 |
| stmts after lifting | 2123 |
| constant-only writes before fold | 1065 |
| constant-only writes after fold  | 1065 |
| byte-stores coalesced | 105 |
| stmts killed by DCE | 529 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.25 |

## Final register state (meta.final_regs)

```
   rax = 0x11b8eb7f98bb8098
   rcx = 0x614fed4876129592
   rdx = 0xd59cda004d4722e
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0xd59cda004d48824
```

## CSE common sub-expressions

```
    t1 = (v3513 + v3494)
    t2 = (v4169 ^ v4167)
    t3 = (v4171 * v4167)
    t4 = (v4182 >> 0x3c)
    t5 = (v4191 >> 0x20)
    t6 = (v4193 >> (zext<64>(extract<7:0>(v4184)) & 0x3f))
    t7 = (v4200 ^ v4178)
    t8 = (v4216 ^ v4214)
    t9 = (v4218 * v4214)
   t10 = (v4229 >> 0x3c)
   t11 = (v4238 >> 0x20)
   t12 = (v4240 >> (zext<64>(extract<7:0>(v4231)) & 0x3f))
   t13 = (v4207 * v4167)
   t14 = (v4247 ^ v4225)
   t15 = (v4258 * v4214)
   t16 = (v4254 ^ v4265)
   t17 = (v4278 ^ v4276)
   t18 = (v4280 * v4276)
   t19 = (v4291 >> 0x3c)
   t20 = (v4300 >> 0x20)
   t21 = (v4302 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t22 = (v4316 ^ v4269)
   t23 = (v4309 ^ v4287)
   t24 = (v4325 * v4276)
   t25 = (v4332 ^ v4265)
   t26 = (v4343 ^ v4336)
   t27 = (v4345 | v4318)
   t28 = (v4361 ^ v4359)
   t29 = (v4363 * v4359)
   t30 = (v4374 >> 0x3c)
   t31 = (v4383 >> 0x20)
   t32 = (v4385 >> (zext<64>(extract<7:0>(v4376)) & 0x3f))
   t33 = (v4392 ^ v4370)
   t34 = (v4399 * v4359)
   t35 = (v4406 ^ v4265)
   t36 = (v4417 ^ v4410)
   t37 = (v4419 | v4352)
   t38 = concat(0x0, ((v4501 == 1) ? 0x1 : 0x0))
   t39 = (v4507 ^ v4505)
   t40 = (v4509 * v4505)
   t41 = (v4520 >> 0x3c)
   t42 = (v4529 >> 0x20)
   t43 = (v4531 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
   t44 = zext<?>(v4640)
   t45 = (v4538 ^ v4516)
   t46 = (v4659 * v4505)
   t47 = (v4666 ^ v4265)
   t48 = (v4688 - v4454)
   t49 = (v4690 - v4485)
   t50 = (v4706 + v4698)
   t51 = (v4708 * v4641)
   t52 = (v4485 + v4716)
   t53 = (v4724 - v4720)
   t54 = (v4742 ^ v4740)
   t55 = (v4744 * v4740)
   t56 = (v4755 >> 0x3c)
   t57 = (v4764 >> 0x20)
   t58 = (v4766 >> (zext<64>(extract<7:0>(v4757)) & 0x3f))
   t59 = (v4773 ^ v4751)
   t60 = (v4800 ^ v4798)
   t61 = (v4802 * v4798)
   t62 = (v4813 >> 0x3c)
   t63 = (v4822 >> 0x20)
   t64 = (v4824 >> (zext<64>(extract<7:0>(v4815)) & 0x3f))
   t65 = (v4780 * v4740)
   t66 = (v4831 ^ v4809)
   t67 = (v4842 * v4798)
   t68 = (v4838 ^ v4849)
   t69 = (v4862 ^ v4860)
   t70 = (v4864 * v4860)
   t71 = (v4875 >> 0x3c)
   t72 = (v4884 >> 0x20)
   t73 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
   t74 = (v4900 ^ v4853)
   t75 = (v4893 ^ v4871)
   t76 = (v4909 * v4860)
   t77 = (v4916 ^ v4849)
   t78 = (v4927 ^ v4920)
   t79 = (v4929 | v4902)
   t80 = (v4945 ^ v4943)
   t81 = (v4947 * v4943)
   t82 = (v4958 >> 0x3c)
   t83 = (v4967 >> 0x20)
   t84 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
   t85 = (v4976 ^ v4954)
   t86 = (v4983 * v4943)
   t87 = (v4990 ^ v4849)
   t88 = (v5001 ^ v4994)
   t89 = (v5003 | v4936)
   t90 = concat(0x0, ((v5034 == 1) ? 0x1 : 0x0))
   t91 = (v4165 ^ v5049)
   t92 = (v5051 * v5049)
   t93 = (v5062 >> 0x3c)
   t94 = (v5071 >> 0x20)
   t95 = (v5073 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
   t96 = (v5080 ^ v5058)
   t97 = (v5087 * v5049)
   t98 = (v5094 ^ v4849)
   t99 = (v5116 - v4454)
  t100 = (v5118 - v4485)
  t101 = (v5126 - v4716)
  t102 = (v5150 + v5142)
  t103 = (v5168 + v4720)
  t104 = (v5192 + v5184)
  t105 = (v5227 & v5229)
  t106 = (v5231 + v5231)
  t107 = (v5246 + v5229)
  t108 = (v5248 - v5238)
  t109 = (v5292 & v5290)
  t110 = (v5256 & v5290)
  t111 = (v5308 >> 0x2a)
  t112 = (v5317 >> 0x29)
  t113 = zext<?>(v5326)
  t114 = zext<?>(v5342)
  t115 = (v5266 & v5290)
  t116 = zext<?>(v5377)
  t117 = zext<?>(v5386)
  t118 = zext<?>(v5400)
  t119 = zext<?>(v5408)
  t120 = zext<?>(v5417)
  t121 = zext<?>(v5426)
  t122 = (v5427 << 0x2a)
  t123 = (v5442 - v5444)
  t124 = (v5446 + v5435)
  t125 = zext<?>(v5462)
  t126 = zext<?>(v5465)
  t127 = (v5466 + v5466)
  t128 = (v5481 + v5229)
  t129 = (v5483 - v5473)
  t130 = (v5507 | v4472)
  t131 = (v5444 + v5503)
  t132 = (v5526 - v5516)
  t133 = (v5528 * v5509)
  t134 = (v5542 & v5540)
  t135 = (v5493 & v5540)
  t136 = (v5558 >> 0x21)
  t137 = (v5491 >> 0x20)
  t138 = zext<?>(v5574)
  t139 = zext<?>(v5590)
  t140 = (v5495 & v5540)
  t141 = zext<?>(v5614)
  t142 = zext<?>(v5623)
  t143 = (v5624 << 0x21)
  t144 = (v5599 - v5516)
  t145 = (v5639 + v5632)
  t146 = (v5647 - v5536)
  t147 = (v5503 + v5536)
  t148 = (v5536 + v5516)
  t149 = -(v5696)
  t150 = (v5776 - v5769)
  t151 = concat(extract<63:8>(v5544), 0x0)
  t152 = (v5890 * v5883)
  t153 = (v5892 + v5841)
  t154 = (v5859 * v5883)
  t155 = (v5915 + v5841)
  t156 = (v6291 - v6284)
  t157 = (v6293 * v5883)
  t158 = (v6301 + v6284)
  t159 = zext<?>(v6335)
  t160 = (v6373 * v6375)
  t161 = (v6377 + v6383)
  t162 = (v6383 + v6375)
  t163 = (v5824 | v6411)
  t164 = (v6420 * v6413)
  t165 = (v6442 + v6428)
  t166 = -(v6476)
  t167 = (v6490 - v6486)
  t168 = (v6498 * v6333)
  t169 = (v6506 + v6486)
  t170 = (v6510 + v6476)
  t171 = (v6476 * v6468)
  t172 = (v6520 - v6510)
  t173 = -(v6510)
  t174 = (v6562 << 0x2a)
  t175 = (v6564 + v5351)
  t176 = (v6571 >> 0x4)
  t177 = (v6596 - v6615)
  t178 = zext<?>(v6644)
  t179 = zext<?>(v6647)
  t180 = zext<?>(v6657)
  t181 = zext<?>(v6660)
  t182 = zext<?>(v6668)
  t183 = zext<?>(v6677)
  t184 = zext<?>(v6686)
  t185 = zext<?>(v6694)
  t186 = zext<?>(v6703)
  t187 = zext<?>(v6706)
  t188 = zext<?>(v6715)
  t189 = (v6723 >> 0x1b)
  t190 = zext<?>(v6732)
  t191 = zext<?>(v6735)
  t192 = (v6743 >> 0x1a)
  t193 = zext<?>(v6752)
  t194 = concat(0x0, (((~(v6769) & ~(v6773)) == 1) ? 0x1 : 0x0))
  t195 = zext<?>(v6785)
  t196 = zext<?>(v6796)
  t197 = zext<?>(v6805)
  t198 = (v6806 << 0x1b)
  t199 = (v6716 | v6816)
  t200 = zext<?>(v6830)
  t201 = zext<?>(v6838)
  t202 = (v6846 >> 0x36)
  t203 = (v6642 >> 0x35)
  t204 = zext<?>(v6862)
  t205 = zext<?>(v6870)
  t206 = zext<?>(v6878)
  t207 = concat(0x0, ((v6899 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v6903)
  t209 = concat(0x0, (((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v6928)
  t211 = zext<?>(v6936)
  t212 = concat(extract<63:16>(v6848), (extract<15:0>(v6848) + zext<?>(v6946)))
  t213 = zext<?>(v7060)
  t214 = (v7069 & v6823)
  t215 = zext<?>(v7078)
  t216 = (v7079 << 0x36)
  t217 = (v7071 | v7087)
  t218 = (v7101 * v6615)
  t219 = (v7109 + v6615)
  t220 = (v7103 * v7094)
  t221 = (v7094 - v7111)
  t222 = (v7113 - v7111)
  t223 = (v7139 - v7111)
  t224 = (v7111 + v7127)
  t225 = (v7131 - v7127)
  t226 = (v7141 - v7127)
  t227 = (v7127 + v7109)
  t228 = (v7105 - v7173)
  t229 = (v7157 * v7189)
  t230 = (v7149 + v7191)
  t231 = (v7165 - v7191)
  t232 = (v7181 - v7191)
  t233 = (v7270 + v4670)
  t234 = (v7286 + v7268)
  t235 = (v7278 * v7189)
  t236 = (v7288 - v7296)
  t237 = (v7308 + v7300)
  t238 = (v7318 + v7296)
  t239 = (v7440 * v7189)
  t240 = (v7430 - v7442)
  t241 = (v7454 + v7446)
  t242 = (v7468 + v7438)
  t243 = (v7504 + v7442)
  t244 = (v7536 + v7528)
  t245 = (v7538 + v5208)
  t246 = (v7694 * v7692)
  t247 = (v7700 >> 0x20)
  t248 = (v7709 >> 0x3c)
  t249 = (v7702 >> (zext<64>(extract<7:0>(v7711)) & 0x3f))
  t250 = (v7718 ^ v7696)
  t251 = (v7725 * v7692)
  t252 = (v7732 ^ v7636)
  t253 = concat(extract<63:8>(v7630), vip_ctx_208)
  t254 = (v7747 * v7736)
  t255 = (v7753 ^ v7636)
  t256 = (v7755 ^ v7749)
  t257 = (v7769 * v7736)
  t258 = (v7775 - v7771)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2058)
  t281 = extract<55:48>(v2058)
  t282 = extract<47:40>(v2058)
  t283 = extract<39:32>(v2058)
  t284 = extract<31:24>(v2058)
  t285 = extract<23:16>(v2058)
  t286 = extract<15:8>(v2058)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2403)
  t323 = extract<55:48>(v2403)
  t324 = extract<47:40>(v2403)
  t325 = extract<39:32>(v2403)
  t326 = extract<31:24>(v2403)
  t327 = extract<23:16>(v2403)
  t328 = extract<15:8>(v2403)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v3515)
  t344 = extract<55:48>(v3515)
  t345 = extract<47:40>(v3515)
  t346 = extract<39:32>(v3515)
  t347 = extract<31:24>(v3515)
  t348 = extract<23:16>(v3515)
  t349 = extract<15:8>(v3515)
  t350 = extract<63:56>(v4545)
  t351 = extract<55:48>(v4545)
  t352 = extract<47:40>(v4545)
  t353 = extract<39:32>(v4545)
  t354 = extract<31:24>(v4545)
  t355 = extract<23:16>(v4545)
  t356 = extract<15:8>(v4545)
  t357 = extract<63:56>(v4558)
  t358 = extract<55:48>(v4558)
  t359 = extract<47:40>(v4558)
  t360 = extract<39:32>(v4558)
  t361 = extract<31:24>(v4558)
  t362 = extract<23:16>(v4558)
  t363 = extract<15:8>(v4558)
  t364 = extract<63:56>(v4571)
  t365 = extract<55:48>(v4571)
  t366 = extract<47:40>(v4571)
  t367 = extract<39:32>(v4571)
  t368 = extract<31:24>(v4571)
  t369 = extract<23:16>(v4571)
  t370 = extract<15:8>(v4571)
  t371 = extract<63:56>(v4584)
  t372 = extract<55:48>(v4584)
  t373 = extract<47:40>(v4584)
  t374 = extract<39:32>(v4584)
  t375 = extract<31:24>(v4584)
  t376 = extract<23:16>(v4584)
  t377 = extract<15:8>(v4584)
  t378 = extract<63:56>(v4597)
  t379 = extract<55:48>(v4597)
  t380 = extract<47:40>(v4597)
  t381 = extract<39:32>(v4597)
  t382 = extract<31:24>(v4597)
  t383 = extract<23:16>(v4597)
  t384 = extract<15:8>(v4597)
  t385 = extract<63:56>(v4610)
  t386 = extract<55:48>(v4610)
  t387 = extract<47:40>(v4610)
  t388 = extract<39:32>(v4610)
  t389 = extract<31:24>(v4610)
  t390 = extract<23:16>(v4610)
  t391 = extract<15:8>(v4610)
  t392 = (extract<31:0>(v4503) & 0x1)
  t393 = extract<63:56>(v4641)
  t394 = extract<55:48>(v4641)
  t395 = extract<47:40>(v4641)
  t396 = extract<39:32>(v4641)
  t397 = extract<31:24>(v4640)
  t398 = extract<23:16>(v4640)
  t399 = extract<15:8>(v4640)
  t400 = extract<63:56>(v4670)
  t401 = extract<55:48>(v4670)
  t402 = extract<47:40>(v4670)
  t403 = extract<39:32>(v4670)
  t404 = extract<31:24>(v4670)
  t405 = extract<23:16>(v4670)
  t406 = extract<15:8>(v4670)
  t407 = extract<63:56>(v5098)
  t408 = extract<55:48>(v5098)
  t409 = extract<47:40>(v5098)
  t410 = extract<39:32>(v5098)
  t411 = extract<31:24>(v5098)
  t412 = extract<23:16>(v5098)
  t413 = extract<15:8>(v5098)
  t414 = extract<63:56>(v5208)
  t415 = extract<55:48>(v5208)
  t416 = extract<47:40>(v5208)
  t417 = extract<39:32>(v5208)
  t418 = extract<31:24>(v5208)
  t419 = extract<23:16>(v5208)
  t420 = extract<15:8>(v5208)
  t421 = (extract<31:0>(v5319) & 0x3cbed3)
  t422 = (v5301 - v5294)
  t423 = (extract<31:0>(v5310) + zext<?>(v5336))
  t424 = (v5301 - v5351)
  t425 = extract<63:56>(v5351)
  t426 = extract<55:48>(v5351)
  t427 = extract<47:40>(v5351)
  t428 = extract<39:32>(v5351)
  t429 = extract<31:24>(v5351)
  t430 = extract<23:16>(v5351)
  t431 = extract<15:8>(v5351)
  t432 = (v5342 - (v5326 + zext<?>(v5360)))
  t433 = extract<31:0>((0x1e5f69 + v5378))
  t434 = extract<63:56>(v5387)
  t435 = extract<55:48>(v5387)
  t436 = extract<47:40>(v5387)
  t437 = extract<39:32>(v5387)
  t438 = extract<31:24>((0x1e5f69 + v5378))
  t439 = extract<23:16>((0x1e5f69 + v5378))
  t440 = extract<15:8>((0x1e5f69 + v5378))
  t441 = (v5386 | 0x3)
  t442 = -(v5400)
  t443 = (v5408 + v5377)
  t444 = (v5417 + 0x1e5f6c)
  t445 = extract<31:0>(v5229)
  t446 = (v5462 & 0xca60f3af)
  t447 = (extract<31:0>(v5567) & 0x3ba87cb7)
  t448 = (v5551 - v5544)
  t449 = (extract<31:0>(v5560) + zext<?>(v5584))
  t450 = (v5551 - v5599)
  t451 = (v5590 - (v5574 + zext<?>(v5608)))
  t452 = (v5614 + 0x5dd43e5b)
  t453 = extract<63:56>(v5737)
  t454 = extract<55:48>(v5737)
  t455 = extract<47:40>(v5737)
  t456 = extract<39:32>(v5737)
  t457 = extract<31:24>(v5737)
  t458 = extract<23:16>(v5737)
  t459 = extract<15:8>(v5737)
  t460 = extract<63:56>(v5896)
  t461 = extract<55:48>(v5896)
  t462 = extract<47:40>(v5896)
  t463 = extract<39:32>(v5896)
  t464 = extract<31:24>(v5896)
  t465 = extract<23:16>(v5896)
  t466 = extract<15:8>(v5896)
  t467 = extract<63:56>(v5919)
  t468 = extract<55:48>(v5919)
  t469 = extract<47:40>(v5919)
  t470 = extract<39:32>(v5919)
  t471 = extract<31:24>(v5919)
  t472 = extract<23:16>(v5919)
  t473 = extract<15:8>(v5919)
  t474 = extract<63:56>(v6305)
  t475 = extract<55:48>(v6305)
  t476 = extract<47:40>(v6305)
  t477 = extract<39:32>(v6305)
  t478 = extract<31:24>(v6305)
  t479 = extract<23:16>(v6305)
  t480 = extract<15:8>(v6305)
  t481 = (0xff & v4640)
  t482 = extract<63:56>(v6625)
  t483 = extract<55:48>(v6625)
  t484 = extract<47:40>(v6625)
  t485 = extract<39:32>(v6625)
  t486 = extract<31:24>(v6625)
  t487 = extract<23:16>(v6625)
  t488 = extract<15:8>(v6625)
  t489 = extract<31:0>(v6642)
  t490 = (v6644 & 0x7ffffff)
  t491 = (v6657 & 0x36c63a0)
  t492 = (v6660 + v6660)
  t493 = (0x36c63a0 + extract<31:0>(v6642))
  t494 = (v6677 & 0x7ffffff)
  t495 = -(v6668)
  t496 = extract<31:0>((v6642 + v6695))
  t497 = (v6703 + 0x36c63a0)
  t498 = (v6706 & 0x7ffffff)
  t499 = extract<31:0>(v6725)
  t500 = (v6732 & 0x7ffffff)
  t501 = (extract<31:0>(v6745) & 0x59c931a)
  t502 = (v6715 - v6686)
  t503 = (v6686 - v6647)
  t504 = ((extract<31:0>(v6725) + 0x2ce498d) + zext<?>(v6779))
  t505 = (v6785 - v6752)
  t506 = (v6796 - extract<31:0>(v6775))
  t507 = (v6805 & 0x7ffffff)
  t508 = (v6785 & 0x7ffffff)
  t509 = (extract<31:0>(v6855) & 0x3ce)
  t510 = (v6752 | extract<31:0>(v6775))
  t511 = -(v6870)
  t512 = (v6878 & 0x7ffffff)
  t513 = (extract<31:0>(v6901) & extract<31:0>(v6775))
  t514 = (v6830 - v6838)
  t515 = (extract<31:0>(v6926) | v6903)
  t516 = (v6928 | v6862)
  t517 = (v6838 - v6735)
  t518 = extract<63:56>(v6954)
  t519 = extract<55:48>(v6954)
  t520 = extract<47:40>(v6954)
  t521 = extract<39:32>(v6954)
  t522 = extract<31:24>(v6954)
  t523 = extract<23:16>(v6954)
  t524 = extract<15:8>(v6954)
  t525 = extract<63:56>(v6967)
  t526 = extract<55:48>(v6967)
  t527 = extract<47:40>(v6967)
  t528 = extract<39:32>(v6967)
  t529 = extract<31:24>(v6967)
  t530 = extract<23:16>(v6967)
  t531 = extract<15:8>(v6967)
  t532 = extract<63:56>(v6980)
  t533 = extract<55:48>(v6980)
  t534 = extract<47:40>(v6980)
  t535 = extract<39:32>(v6980)
  t536 = extract<31:24>(v6980)
  t537 = extract<23:16>(v6980)
  t538 = extract<15:8>(v6980)
  t539 = extract<63:56>(v6993)
  t540 = extract<55:48>(v6993)
  t541 = extract<47:40>(v6993)
  t542 = extract<39:32>(v6993)
  t543 = extract<31:24>(v6993)
  t544 = extract<23:16>(v6993)
  t545 = extract<15:8>(v6993)
  t546 = extract<63:56>(v7006)
  t547 = extract<55:48>(v7006)
  t548 = extract<47:40>(v7006)
  t549 = extract<39:32>(v7006)
  t550 = extract<31:24>(v7006)
  t551 = extract<23:16>(v7006)
  t552 = extract<15:8>(v7006)
  t553 = extract<63:56>(v6450)
  t554 = extract<55:48>(v6450)
  t555 = extract<47:40>(v6450)
  t556 = extract<39:32>(v6450)
  t557 = extract<31:24>(v6450)
  t558 = extract<23:16>(v6450)
  t559 = extract<15:8>(v6450)
  t560 = extract<63:56>(v6607)
  t561 = extract<55:48>(v6607)
  t562 = extract<47:40>(v6607)
  t563 = extract<39:32>(v6607)
  t564 = extract<31:24>(v6607)
  t565 = extract<23:16>(v6607)
  t566 = extract<15:8>(v6607)
  t567 = (extract<31:0>(v7041) - v6936)
  t568 = (v7060 + 0x1e7)
  t569 = extract<63:56>(v7247)
  t570 = extract<55:48>(v7247)
  t571 = extract<47:40>(v7247)
  t572 = extract<39:32>(v7247)
  t573 = extract<31:24>(v7247)
  t574 = extract<23:16>(v7247)
  t575 = extract<15:8>(v7247)
  t576 = extract<63:56>(v7332)
  t577 = extract<55:48>(v7332)
  t578 = extract<47:40>(v7332)
  t579 = extract<39:32>(v7332)
  t580 = extract<31:24>(v7332)
  t581 = extract<23:16>(v7332)
  t582 = extract<15:8>(v7332)
  t583 = extract<63:56>(v7600)
  t584 = extract<55:48>(v7600)
  t585 = extract<47:40>(v7600)
  t586 = extract<39:32>(v7600)
  t587 = extract<31:24>(v7600)
  t588 = extract<23:16>(v7600)
  t589 = extract<15:8>(v7600)
  t590 = extract<63:56>(v7630)
  t591 = extract<55:48>(v7630)
  t592 = extract<47:40>(v7630)
  t593 = extract<39:32>(v7630)
  t594 = extract<31:24>(v7630)
  t595 = extract<23:16>(v7630)
  t596 = extract<15:8>(v7630)
  t597 = extract<7:0>(v7771)
  t598 = (0x2 * extract<7:0>(v7771))
  t599 = (0x3 * extract<7:0>(v7771))
  t600 = (0x4 * extract<7:0>(v7771))
  t601 = (0x5 * extract<7:0>(v7771))
  t602 = (0x6 * extract<7:0>(v7771))
  t603 = (0x7 * extract<7:0>(v7771))
  t604 = (0x8 * extract<7:0>(v7771))
  t605 = (0x9 * extract<7:0>(v7771))
  t606 = (0xa * extract<7:0>(v7771))
  t607 = (0xb * extract<7:0>(v7771))
  t608 = (0xc * extract<7:0>(v7771))
  t609 = (0xd * extract<7:0>(v7771))
  t610 = (0xe * extract<7:0>(v7771))
  t611 = (0xf * extract<7:0>(v7771))
  t612 = (0x10 * extract<7:0>(v7771))
  t613 = (0x11 * extract<7:0>(v7771))
  t614 = (0x12 * extract<7:0>(v7771))
  t615 = (0x13 * extract<7:0>(v7771))
  t616 = (0x14 * extract<7:0>(v7771))
  t617 = (0x15 * extract<7:0>(v7771))
  t618 = (0x16 * extract<7:0>(v7771))
  t619 = (0x17 * extract<7:0>(v7771))
  t620 = (0x18 * extract<7:0>(v7771))
  t621 = (0x19 * extract<7:0>(v7771))
  t622 = (0x1a * extract<7:0>(v7771))
  t623 = (0x1b * extract<7:0>(v7771))
  t624 = (0x1c * extract<7:0>(v7771))
  t625 = (0x1d * extract<7:0>(v7771))
  t626 = (0x1e * extract<7:0>(v7771))
  t627 = (0x1f * extract<7:0>(v7771))
  t628 = (0x20 * extract<7:0>(v7771))
  t629 = (0x21 * extract<7:0>(v7771))
  t630 = (0x22 * extract<7:0>(v7771))
  t631 = (0x23 * extract<7:0>(v7771))
  t632 = (0x24 * extract<7:0>(v7771))
  t633 = (0x25 * extract<7:0>(v7771))
  t634 = (0x26 * extract<7:0>(v7771))
  t635 = (0x27 * extract<7:0>(v7771))
  t636 = (0x28 * extract<7:0>(v7771))
  t637 = (0x29 * extract<7:0>(v7771))
  t638 = (0x2a * extract<7:0>(v7771))
  t639 = (0x2b * extract<7:0>(v7771))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14136f580: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d0ab44: mov rbp, rsp
    rbp = v2770;

    // 0x141d0ab4e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141d0ab56: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141d0ab89: mov rcx, rdx
    rcx = v2792;

    // 0x141d0ab8c: mov r14, rdx
    r14 = v2792;

    // 0x141d0abb6: imul rdi, rsi
    rdi = v2873;

    // 0x141d0abf1: imul rdi, r8
    rdi = v2939;

    // 0x141d0abf5: mov r9, r8
    r9 = v2910;

    // 0x141d0ac28: mov r10, r8
    r10 = v3014;

    // 0x141d0ac4b: mov r13, rax
    r13 = v3045;

    // 0x141d0ac78: imul rdi, r9
    rdi = v3083;

    // 0x141d0ac89: mov r9, r11
    r9 = v2794;

    // 0x141d0ac9f: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141d0acca: mov rax, r10
    rax = v3016;

    // 0x141d0acd1: add rdx, r8
    rdx = v3163;

    // 0x141d0ace2: mov rdx, rcx
    rdx = v3171;

    // 0x141d0ace5: mov rbx, rcx
    rbx = v3171;

    // 0x141d0acef: mov rcx, rdx
    rcx = v3222;

    // 0x141d0acf6: mov rdi, rdx
    rdi = v3222;

    // 0x141d0ad0d: mov r11, rbx
    r11 = v3213;

    // 0x141d0ad17: mov rcx, r11
    rcx = v3269;

    // 0x141d0ad1e: mov rdx, r11
    rdx = v3269;

    // 0x141d0ad40: mov r11, rbx
    r11 = v3213;

    // 0x141d0ad43: mov r8, rbx
    r8 = v3213;

    // 0x141d0ad4d: mov rcx, r11
    rcx = v3333;

    // 0x141d0ad54: mov rbx, r11
    rbx = v3333;

    // 0x141d0ad5b: shr rbx, cl
    rbx = v3348;

    // 0x141d0ad8c: mov r11, r8
    r11 = v3324;

    // 0x141d0ad9a: mov rcx, r11
    rcx = v3421;

    // 0x141d0ada1: mov rbx, r11
    rbx = v3421;

    // 0x141d0addb: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141d0ade0: add rdi, r11
    rdi = t1;

    // 0x141d0adfa: mov r11, r8
    r11 = v3324;

    // 0x141d0ae04: mov rcx, r11
    rcx = v3561;

    // 0x141d0ae0b: mov rbx, r11
    rbx = v3561;

    // 0x141d0ae31: mov r8, rdx
    r8 = v3625;

    // 0x141d0ae34: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d0ae46: mov r11, rcx
    r11 = v3629;

    // 0x141d0ae49: mov rbx, rcx
    rbx = v3629;

    // 0x141d0ae4c: xor r11, r10
    r11 = v3631;

    // 0x141d0ae53: mov rcx, r11
    rcx = v3644;

    // 0x141d0ae5a: mov rdx, r11
    rdx = v3644;

    // 0x141d0ae7f: mov r10, rbx
    r10 = v3635;

    // 0x141d0ae82: xor r10, rdi
    r10 = v3702;

    // 0x141d0ae89: mov rcx, r10
    rcx = v3713;

    // 0x141d0ae90: mov r11, r10
    r11 = v3713;

    // 0x141d0ae97: shr r11, cl
    r11 = v3728;

    // 0x141d0aec2: mov r10, rbx
    r10 = v3635;

    // 0x141d0aec5: mov r13, rbx
    r13 = v3635;

    // 0x141d0aec8: xor r10, rdi
    r10 = v3780;

    // 0x141d0aecf: mov rcx, r10
    rcx = v3793;

    // 0x141d0aed6: mov r11, r10
    r11 = v3793;

    // 0x141d0aef7: mov rdi, rcx
    rdi = v3842;

    // 0x141d0af1f: sub r14, r15
    r14 = v3897;

    // 0x141d0af22: imul r14, rcx
    r14 = v3899;

    // 0x141d0af36: mov r10, r13
    r10 = v3784;

    // 0x141d0af40: xor r10, rdi
    r10 = v3920;

    // 0x141d0af47: mov rcx, r10
    rcx = v3942;

    // 0x141d0af4e: mov r11, r10
    r11 = v3942;

    // 0x141d0af7e: mov r8, rcx
    r8 = v4023;

    // 0x141d0af8f: mov r10, r13
    r10 = v3784;

    // 0x141d0af92: xor r10, rdi
    r10 = v4029;

    // 0x141d0af99: mov rcx, r10
    rcx = v4040;

    // 0x141d0afa0: mov rbx, r10
    rbx = v4040;

    // 0x141d0afbb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d0afc6: mov r11, r15
    r11 = v3862;

    // 0x141d0afc9: add rax, r15
    rax = v4105;

    // 0x141d0afd3: add r11, r14
    r11 = v3907;

    // 0x141d0afe6: mov r13, qword ptr [r12 + 0x50]
    r13 = v2054;

    // 0x141d0aff5: mov rax, r13
    rax = v4165;

    // 0x141d0aff8: xor rax, rdi
    rax = t2;

    // 0x141d0affb: imul rax, rdi
    rax = t3;

    // 0x141d0afff: mov rcx, rax
    rcx = v4178;

    // 0x141d0b002: shr rcx, 0x3c
    rcx = t4;

    // 0x141d0b006: mov rdx, rax
    rdx = v4178;

    // 0x141d0b009: shr rdx, 0x20
    rdx = t5;

    // 0x141d0b00d: shr rdx, cl
    rdx = t6;

    // 0x141d0b010: xor rdx, rax
    rdx = t7;

    // 0x141d0b01d: mov rbx, r13
    rbx = v4165;

    // 0x141d0b020: xor rbx, r10
    rbx = t8;

    // 0x141d0b023: imul rbx, r10
    rbx = t9;

    // 0x141d0b027: mov rcx, rbx
    rcx = v4225;

    // 0x141d0b02a: shr rcx, 0x3c
    rcx = t10;

    // 0x141d0b02e: mov rax, rbx
    rax = v4225;

    // 0x141d0b031: shr rax, 0x20
    rax = t11;

    // 0x141d0b035: shr rax, cl
    rax = t12;

    // 0x141d0b038: imul rdx, rdi
    rdx = t13;

    // 0x141d0b03c: xor rax, rbx
    rax = t14;

    // 0x141d0b03f: imul rax, r10
    rax = t15;

    // 0x141d0b043: xor rdx, rax
    rdx = t16;

    // 0x141d0b050: mov r10, r13
    r10 = v4165;

    // 0x141d0b053: xor r10, rdi
    r10 = t17;

    // 0x141d0b056: imul r10, rdi
    r10 = t18;

    // 0x141d0b05a: mov rcx, r10
    rcx = v4287;

    // 0x141d0b05d: shr rcx, 0x3c
    rcx = t19;

    // 0x141d0b061: mov rbx, r10
    rbx = v4287;

    // 0x141d0b064: shr rbx, 0x20
    rbx = t20;

    // 0x141d0b068: shr rbx, cl
    rbx = t21;

    // 0x141d0b075: xor rcx, rdx
    rcx = t22;

    // 0x141d0b078: xor rbx, r10
    rbx = t23;

    // 0x141d0b07b: imul rbx, rdi
    rbx = t24;

    // 0x141d0b07f: xor rbx, rax
    rbx = t25;

    // 0x141d0b08c: xor rdx, rbx
    rdx = t26;

    // 0x141d0b08f: or rdx, rcx
    rdx = t27;

    // 0x141d0b09c: mov r10, r13
    r10 = v4165;

    // 0x141d0b09f: xor r10, rdi
    r10 = t28;

    // 0x141d0b0a2: imul r10, rdi
    r10 = t29;

    // 0x141d0b0a6: mov rcx, r10
    rcx = v4370;

    // 0x141d0b0a9: shr rcx, 0x3c
    rcx = t30;

    // 0x141d0b0ad: mov rbx, r10
    rbx = v4370;

    // 0x141d0b0b0: shr rbx, 0x20
    rbx = t31;

    // 0x141d0b0b4: shr rbx, cl
    rbx = t32;

    // 0x141d0b0b7: xor rbx, r10
    rbx = t33;

    // 0x141d0b0ba: imul rbx, rdi
    rbx = t34;

    // 0x141d0b0be: xor rbx, rax
    rbx = t35;

    // 0x141d0b0cb: xor rcx, rbx
    rcx = t36;

    // 0x141d0b0ce: mov rdi, rsi
    rdi = v4157;

    // 0x141d0b0d9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2910;

    // 0x141d0b0e2: add r11, rdi
    r11 = v4139;

    // 0x141d0b0f9: imul r8, rdi
    r8 = v4464;

    // 0x141d0b0ff: or rcx, rdx
    rcx = t37;

    // 0x141d0b102: sete dil
    rdi = t38;

    // 0x141d0b110: mov r10, r13
    r10 = v4165;

    // 0x141d0b113: xor r10, rdx
    r10 = t39;

    // 0x141d0b116: imul r10, rdx
    r10 = t40;

    // 0x141d0b11a: mov rcx, r10
    rcx = v4516;

    // 0x141d0b11d: shr rcx, 0x3c
    rcx = t41;

    // 0x141d0b121: mov rbx, r10
    rbx = v4516;

    // 0x141d0b124: shr rbx, 0x20
    rbx = t42;

    // 0x141d0b128: shr rbx, cl
    rbx = t43;

    // 0x141d0b12b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141d0b134: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141d0b140: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141d0b14c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141d0b15b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141d0b16a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141d0b179: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2964;

    // 0x141d0b17d: mov r9, qword ptr [rbp - 0x30]
    r9 = v3190;

    // 0x141d0b181: mov r15, qword ptr [rbp - 0x20]
    r15 = v3477;

    // 0x141d0b189: and edi, esi
    rdi = t44;

    // 0x141d0b18f: xor rbx, r10
    rbx = t45;

    // 0x141d0b192: imul rbx, rdx
    rbx = t46;

    // 0x141d0b196: xor rbx, rax
    rbx = t47;

    // 0x141d0b1a0: mov rax, rbx
    rax = v4670;

    // 0x141d0b1a3: sub rax, r11
    rax = t48;

    // 0x141d0b1a6: sub rax, r8
    rax = t49;

    // 0x141d0b1b3: add rsi, rax
    rsi = t50;

    // 0x141d0b1b6: imul rsi, rdi
    rsi = t51;

    // 0x141d0b1ba: lea r10, [r8 + rsi]
    r10 = t52;

    // 0x141d0b1cb: sub rdi, r10
    rdi = t53;

    // 0x141d0b1d8: mov rax, r13
    rax = v4165;

    // 0x141d0b1db: xor rax, rbx
    rax = t54;

    // 0x141d0b1de: imul rax, rbx
    rax = t55;

    // 0x141d0b1e2: mov rcx, rax
    rcx = v4751;

    // 0x141d0b1e5: shr rcx, 0x3c
    rcx = t56;

    // 0x141d0b1e9: mov r9, rax
    r9 = v4751;

    // 0x141d0b1ec: shr r9, 0x20
    r9 = t57;

    // 0x141d0b1f0: shr r9, cl
    r9 = t58;

    // 0x141d0b1f3: xor r9, rax
    r9 = t59;

    // 0x141d0b207: mov rax, r13
    rax = v4165;

    // 0x141d0b20a: xor rax, r12
    rax = t60;

    // 0x141d0b20d: imul rax, r12
    rax = t61;

    // 0x141d0b211: mov rcx, rax
    rcx = v4809;

    // 0x141d0b214: shr rcx, 0x3c
    rcx = t62;

    // 0x141d0b218: mov rdx, rax
    rdx = v4809;

    // 0x141d0b21b: shr rdx, 0x20
    rdx = t63;

    // 0x141d0b21f: shr rdx, cl
    rdx = t64;

    // 0x141d0b222: imul r9, rbx
    r9 = t65;

    // 0x141d0b226: xor rdx, rax
    rdx = t66;

    // 0x141d0b229: imul rdx, r12
    rdx = t67;

    // 0x141d0b22d: xor r9, rdx
    r9 = t68;

    // 0x141d0b23a: mov rbx, r13
    rbx = v4165;

    // 0x141d0b23d: xor rbx, rax
    rbx = t69;

    // 0x141d0b240: imul rbx, rax
    rbx = t70;

    // 0x141d0b244: mov rcx, rbx
    rcx = v4871;

    // 0x141d0b247: shr rcx, 0x3c
    rcx = t71;

    // 0x141d0b24b: mov r12, rbx
    r12 = v4871;

    // 0x141d0b24e: shr r12, 0x20
    r12 = t72;

    // 0x141d0b252: shr r12, cl
    r12 = t73;

    // 0x141d0b25f: xor rcx, r9
    rcx = t74;

    // 0x141d0b262: xor r12, rbx
    r12 = t75;

    // 0x141d0b265: imul r12, rax
    r12 = t76;

    // 0x141d0b269: xor r12, rdx
    r12 = t77;

    // 0x141d0b276: xor r9, r12
    r9 = t78;

    // 0x141d0b279: or r9, rcx
    r9 = t79;

    // 0x141d0b286: mov rbx, r13
    rbx = v4165;

    // 0x141d0b289: xor rbx, rax
    rbx = t80;

    // 0x141d0b28c: imul rbx, rax
    rbx = t81;

    // 0x141d0b290: mov rcx, rbx
    rcx = v4954;

    // 0x141d0b293: shr rcx, 0x3c
    rcx = t82;

    // 0x141d0b297: mov r12, rbx
    r12 = v4954;

    // 0x141d0b29a: shr r12, 0x20
    r12 = t83;

    // 0x141d0b29e: shr r12, cl
    r12 = t84;

    // 0x141d0b2a1: xor r12, rbx
    r12 = t85;

    // 0x141d0b2a4: imul r12, rax
    r12 = t86;

    // 0x141d0b2a8: xor r12, rdx
    r12 = t87;

    // 0x141d0b2b5: xor rax, r12
    rax = t88;

    // 0x141d0b2b8: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3016;

    // 0x141d0b2c8: mov r15, rcx
    r15 = v5021;

    // 0x141d0b2cb: or rax, r9
    rax = t89;

    // 0x141d0b2d3: sete al
    rax = t90;

    // 0x141d0b2d8: mov rbx, rax
    rbx = v5040;

    // 0x141d0b2e5: xor r13, rax
    r13 = t91;

    // 0x141d0b2e8: imul r13, rax
    r13 = t92;

    // 0x141d0b2ec: mov rcx, r13
    rcx = v5058;

    // 0x141d0b2ef: shr rcx, 0x3c
    rcx = t93;

    // 0x141d0b2f3: mov r9, r13
    r9 = v5058;

    // 0x141d0b2f6: shr r9, 0x20
    r9 = t94;

    // 0x141d0b2fa: shr r9, cl
    r9 = t95;

    // 0x141d0b2fd: xor r9, r13
    r9 = t96;

    // 0x141d0b300: imul r9, rax
    r9 = t97;

    // 0x141d0b304: xor r9, rdx
    r9 = t98;

    // 0x141d0b30e: mov rax, r9
    rax = v5098;

    // 0x141d0b311: sub rax, r11
    rax = t99;

    // 0x141d0b314: sub rax, r8
    rax = t100;

    // 0x141d0b317: sub rax, rsi
    rax = t101;

    // 0x141d0b31a: sub rax, rdi
    rax = v5134;

    // 0x141d0b327: add rcx, rax
    rcx = t102;

    // 0x141d0b331: add r14, qword ptr [rbp - 0x40]
    r14 = v5160;

    // 0x141d0b335: add r14, r10
    r14 = t103;

    // 0x141d0b338: add r14, rdi
    r14 = v5176;

    // 0x141d0b345: add rax, r14
    rax = t104;

    // 0x141d0b34c: mov r14, rbx
    r14 = v5047;

    // 0x141d0b34f: add rax, rcx
    rax = v5194;

    // 0x141d0b360: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4558;

    // 0x141d0b364: and rax, rdi
    rax = t105;

    // 0x141d0b367: add rax, rax
    rax = t106;

    // 0x141d0b374: add rdx, rdi
    rdx = t107;

    // 0x141d0b377: mov rcx, rdx
    rcx = v5248;

    // 0x141d0b37a: sub rdx, rax
    rdx = t108;

    // 0x141d0b37d: mov r9, rdx
    r9 = v5258;

    // 0x141d0b380: mov rax, qword ptr [rbp - 0x80]
    rax = v4069;

    // 0x141d0b384: or rax, qword ptr [rbp - 0x90]
    rax = v3879;

    // 0x141d0b38b: mov r8, rax
    r8 = v5270;

    // 0x141d0b39f: mov rax, rdi
    rax = v5229;

    // 0x141d0b3a2: and rax, r10
    rax = t109;

    // 0x141d0b3a5: and rcx, r10
    rcx = t110;

    // 0x141d0b3a8: mov rdx, rdi
    rdx = v5229;

    // 0x141d0b3ab: shr rdx, 0x2a
    rdx = t111;

    // 0x141d0b3af: mov rsi, rdi
    rsi = v5229;

    // 0x141d0b3b2: shr rsi, 0x29
    rsi = t112;

    // 0x141d0b3b6: and esi, 0x3cbed3
    rsi = t113;

    // 0x141d0b3bf: adc edx, 0
    rdx = t114;

    // 0x141d0b3c2: and r9, r10
    r9 = t115;

    // 0x141d0b3cc: sbb edx, esi
    rdx = t116;

    // 0x141d0b3ce: lea eax, [rdx + 0x1e5f69]
    rax = t117;

    // 0x141d0b3d8: or eax, 3
    rax = t118;

    // 0x141d0b3db: neg eax
    rax = t119;

    // 0x141d0b3dd: add eax, edx
    rax = t120;

    // 0x141d0b3df: add eax, 0x1e5f6c
    rax = t121;

    // 0x141d0b3e4: shl rax, 0x2a
    rax = t122;

    // 0x141d0b3e8: mov rsi, r9
    rsi = v5351;

    // 0x141d0b3eb: mov r11, qword ptr [rbp - 0x38]
    r11 = v4545;

    // 0x141d0b3ef: sub rsi, r11
    rsi = t123;

    // 0x141d0b3f2: add rsi, rax
    rsi = t124;

    // 0x141d0b3f5: mov ecx, edi
    rcx = t125;

    // 0x141d0b3f7: and ecx, 0xca60f3af
    rcx = t126;

    // 0x141d0b3fd: add rcx, rcx
    rcx = t127;

    // 0x141d0b40a: add rax, rdi
    rax = t128;

    // 0x141d0b40d: mov r10, rdi
    r10 = v5229;

    // 0x141d0b410: mov rdi, rax
    rdi = v5483;

    // 0x141d0b413: sub rax, rcx
    rax = t129;

    // 0x141d0b416: imul rsi, r8
    rsi = v5454;

    // 0x141d0b41a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4641;

    // 0x141d0b41e: or rdx, qword ptr [rbp - 0x58]
    rdx = t130;

    // 0x141d0b422: add r11, rsi
    r11 = t131;

    // 0x141d0b425: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3324;

    // 0x141d0b429: mov r12, rbx
    r12 = v5524;

    // 0x141d0b42c: sub r12, r11
    r12 = t132;

    // 0x141d0b42f: imul r12, rdx
    r12 = t133;

    // 0x141d0b43d: mov r8, r10
    r8 = v5491;

    // 0x141d0b440: and r8, rcx
    r8 = t134;

    // 0x141d0b443: and rdi, rcx
    rdi = t135;

    // 0x141d0b446: mov r9, r10
    r9 = v5491;

    // 0x141d0b449: shr r9, 0x21
    r9 = t136;

    // 0x141d0b44d: shr r10, 0x20
    r10 = t137;

    // 0x141d0b451: and r10d, 0x3ba87cb7
    r10 = t138;

    // 0x141d0b45b: adc r9d, 0
    r9 = t139;

    // 0x141d0b45f: and rax, rcx
    rax = t140;

    // 0x141d0b465: sbb r9d, r10d
    r9 = t141;

    // 0x141d0b468: add r9d, 0x5dd43e5b
    r9 = t142;

    // 0x141d0b46f: shl r9, 0x21
    r9 = t143;

    // 0x141d0b473: sub rax, r11
    rax = t144;

    // 0x141d0b476: add rax, r9
    rax = t145;

    // 0x141d0b479: sub rax, r12
    rax = t146;

    // 0x141d0b47c: add rsi, r12
    rsi = t147;

    // 0x141d0b47f: add r12, r11
    r12 = t148;

    // 0x141d0b482: mov r11, r15
    r11 = v5027;

    // 0x141d0b48d: add rsi, rax
    rsi = v5663;

    // 0x141d0b490: add r12, rax
    r12 = v5671;

    // 0x141d0b493: neg rsi
    rsi = t149;

    // 0x141d0b496: mov rdi, r14
    rdi = v5206;

    // 0x141d0b4a1: add r12, rsi
    r12 = v5704;

    // 0x141d0b4a8: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4005;

    // 0x141d0b4c0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3104;

    // 0x141d0b4c7: mov r9, qword ptr [rbp - 0x60]
    r9 = v3515;

    // 0x141d0b4cb: sub r9, rax
    r9 = t150;

    // 0x141d0b4d8: mov r8b, byte ptr [rbp - 1]
    r8 = t151;

    // 0x141d0b4ea: mov r14, r11
    r14 = v5679;

    // 0x141d0b4ed: or r14, rdi
    r14 = v5720;

    // 0x141d0b4f0: or r14, rdx
    r14 = v5509;

    // 0x141d0b507: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3494;

    // 0x141d0b51b: or rbx, r14
    rbx = v5824;

    // 0x141d0b51e: mov rax, r9
    rax = v5778;

    // 0x141d0b521: imul rax, rbx
    rax = t152;

    // 0x141d0b525: add rax, rdx
    rax = t153;

    // 0x141d0b52c: imul rdi, rbx
    rdi = t154;

    // 0x141d0b530: add rdi, rdx
    rdi = t155;

    // 0x141d0b53c: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3784;

    // 0x141d0b543: mov r8, r11
    r8 = v5940;

    // 0x141d0b549: mov rsi, r11
    rsi = v5940;

    // 0x141d0b55a: mov r13, r9
    r13 = v5967;

    // 0x141d0b568: add r13, r12
    r13 = v5980;

    // 0x141d0b572: mov rdx, rcx
    rdx = v5992;

    // 0x141d0b579: add rdx, r13
    rdx = v5984;

    // 0x141d0b589: add rax, rax
    rax = v6015;

    // 0x141d0b596: add rdi, rdx
    rdi = v6030;

    // 0x141d0b599: mov r10, rdi
    r10 = v6032;

    // 0x141d0b59c: sub rdi, rax
    rdi = v6032;

    // 0x141d0b5a6: mov r8, r11
    r8 = v5940;

    // 0x141d0b5ee: mov rax, rcx
    rax = v6126;

    // 0x141d0b63e: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4571;

    // 0x141d0b642: sub rcx, rax
    rcx = t156;

    // 0x141d0b645: imul rcx, rbx
    rcx = t157;

    // 0x141d0b649: add rcx, rax
    rcx = t158;

    // 0x141d0b658: mov r8, qword ptr [rbp - 0x18]
    r8 = v4641;

    // 0x141d0b65c: and eax, r8d
    rax = t159;

    // 0x141d0b65f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5206;

    // 0x141d0b663: or eax, edi
    rax = t159;

    // 0x141d0b681: mov r10, qword ptr [rbp - 0x48]
    r10 = v3104;

    // 0x141d0b692: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4584;

    // 0x141d0b699: imul rcx, rsi
    rcx = t160;

    // 0x141d0b6aa: add rcx, rdx
    rcx = t161;

    // 0x141d0b6b5: add rdx, rsi
    rdx = t162;

    // 0x141d0b6b8: mov r9, qword ptr [rbp - 0x98]
    r9 = v5270;

    // 0x141d0b6bf: or r14, r9
    r14 = t163;

    // 0x141d0b6c2: sub rdx, rcx
    rdx = v6403;

    // 0x141d0b6c5: imul rdx, r14
    rdx = t164;

    // 0x141d0b6c9: add rcx, rax
    rcx = v6366;

    // 0x141d0b6d9: add r15, rdx
    r15 = t165;

    // 0x141d0b6dc: add r13, r11
    r13 = v5940;

    // 0x141d0b6f4: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4597;

    // 0x141d0b6fb: sub rax, rsi
    rax = t166;

    // 0x141d0b6fe: imul rax, qword ptr [rbp - 0x58]
    rax = v6478;

    // 0x141d0b703: sub rdx, rsi
    rdx = t166;

    // 0x141d0b706: sub rdx, rax
    rdx = t167;

    // 0x141d0b709: imul rdx, r8
    rdx = t168;

    // 0x141d0b70d: add rdx, rax
    rdx = t169;

    // 0x141d0b710: lea rax, [rdx + rsi]
    rax = t170;

    // 0x141d0b714: imul rsi, rcx
    rsi = t171;

    // 0x141d0b718: sub rsi, rdx
    rsi = t172;

    // 0x141d0b71b: neg rdx
    rdx = t173;

    // 0x141d0b723: add rax, rdx
    rax = v6518;

    // 0x141d0b726: sub rsi, rdx
    rsi = v6524;

    // 0x141d0b729: mov r8, rsi
    r8 = v6552;

    // 0x141d0b72c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5387;

    // 0x141d0b730: shl rdx, 0x2a
    rdx = t174;

    // 0x141d0b734: add rdx, qword ptr [rbp - 0x40]
    rdx = t175;

    // 0x141d0b738: mov rcx, r10
    rcx = v6364;

    // 0x141d0b741: shr rdx, cl
    rdx = t176;

    // 0x141d0b748: add r8, rax
    r8 = v6544;

    // 0x141d0b74b: mov r14, qword ptr [rbp - 0xd0]
    r14 = v4610;

    // 0x141d0b752: sub rdx, r14
    rdx = t177;

    // 0x141d0b755: imul rdx, r9
    rdx = v6617;

    // 0x141d0b762: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4558;

    // 0x141d0b766: mov r10d, esi
    r10 = t178;

    // 0x141d0b769: and r10d, edi
    r10 = t179;

    // 0x141d0b772: mov eax, esi
    rax = t180;

    // 0x141d0b774: and eax, r11d
    rax = t181;

    // 0x141d0b777: add eax, eax
    rax = t182;

    // 0x141d0b779: add r11d, esi
    r11 = t183;

    // 0x141d0b77c: and r11d, edi
    r11 = t184;

    // 0x141d0b77f: neg eax
    rax = t185;

    // 0x141d0b781: lea ecx, [rsi + rax]
    rcx = t186;

    // 0x141d0b784: add ecx, 0x36c63a0
    rcx = t187;

    // 0x141d0b78a: and ecx, edi
    rcx = t188;

    // 0x141d0b78c: mov rax, rsi
    rax = v6642;

    // 0x141d0b78f: shr rax, 0x1b
    rax = t189;

    // 0x141d0b793: mov edx, eax
    rdx = t190;

    // 0x141d0b795: and edx, edi
    rdx = t191;

    // 0x141d0b797: mov r9, rsi
    r9 = v6642;

    // 0x141d0b79a: shr r9, 0x1a
    r9 = t192;

    // 0x141d0b79e: and r9d, 0x59c931a
    r9 = t193;

    // 0x141d0b7aa: seta bl
    rbx = t194;

    // 0x141d0b7b0: adc eax, 0x2ce498d
    rax = t195;

    // 0x141d0b7b5: mov r11d, eax
    r11 = t195;

    // 0x141d0b7b8: sub r11d, r9d
    r11 = t196;

    // 0x141d0b7bb: sub r11d, ebx
    r11 = t197;

    // 0x141d0b7be: mov r10d, r11d
    r10 = t197;

    // 0x141d0b7c1: shl r11, 0x1b
    r11 = t198;

    // 0x141d0b7c5: or rcx, r11
    rcx = t199;

    // 0x141d0b7c8: and r10d, edi
    r10 = t200;

    // 0x141d0b7cb: and eax, edi
    rax = t201;

    // 0x141d0b7cd: mov rdi, rsi
    rdi = v6642;

    // 0x141d0b7d0: shr rdi, 0x36
    rdi = t202;

    // 0x141d0b7d4: shr rsi, 0x35
    rsi = t203;

    // 0x141d0b7d8: and esi, 0x3ce
    rsi = t204;

    // 0x141d0b7de: or r9d, ebx
    r9 = t205;

    // 0x141d0b7e1: neg r9d
    r9 = t206;

    // 0x141d0b7ee: sete r11b
    r11 = t207;

    // 0x141d0b7f2: and r11d, ebx
    r11 = t208;

    // 0x141d0b7fa: seta bl
    rbx = t209;

    // 0x141d0b7fd: or ebx, r11d
    rbx = t210;

    // 0x141d0b800: or ebx, esi
    rbx = t211;

    // 0x141d0b804: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x141d0b80b: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5208;

    // 0x141d0b813: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5737;

    // 0x141d0b81c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5896;

    // 0x141d0b825: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5919;

    // 0x141d0b82e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6305;

    // 0x141d0b84a: adc di, 0
    rdi = t212;

    // 0x141d0b856: sub edi, ebx
    rdi = t213;

    // 0x141d0b862: and rdx, rcx
    rdx = t214;

    // 0x141d0b865: add edi, 0x1e7
    rdi = t215;

    // 0x141d0b86b: shl rdi, 0x36
    rdi = t216;

    // 0x141d0b86f: or rdx, rdi
    rdx = t217;

    // 0x141d0b880: imul rax, r14
    rax = t218;

    // 0x141d0b884: mov r9, qword ptr [rbp - 0x10]
    r9 = v6625;

    // 0x141d0b888: lea rsi, [r9 + r14]
    rsi = t219;

    // 0x141d0b88c: imul rcx, rdx
    rcx = t220;

    // 0x141d0b890: sub rdx, rsi
    rdx = t221;

    // 0x141d0b893: mov r8, qword ptr [rbp - 0x58]
    r8 = v4472;

    // 0x141d0b897: imul rdx, r8
    rdx = v7117;

    // 0x141d0b89b: sub rcx, rsi
    rcx = t222;

    // 0x141d0b89e: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3324;

    // 0x141d0b8a2: sub rdi, rsi
    rdi = t223;

    // 0x141d0b8a5: add rsi, rdx
    rsi = t224;

    // 0x141d0b8a8: sub rcx, rdx
    rcx = t225;

    // 0x141d0b8ab: sub rdi, rdx
    rdi = t226;

    // 0x141d0b8ae: add rdx, r9
    rdx = t227;

    // 0x141d0b8b1: sub rax, rdx
    rax = t228;

    // 0x141d0b8b4: mov r10, qword ptr [rbp - 0x18]
    r10 = v4641;

    // 0x141d0b8b8: imul rcx, r10
    rcx = t229;

    // 0x141d0b8bc: add rsi, rcx
    rsi = t230;

    // 0x141d0b8bf: sub rdi, rcx
    rdi = t231;

    // 0x141d0b8c2: sub rax, rcx
    rax = t232;

    // 0x141d0b8c5: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5027;

    // 0x141d0b8cd: add rsi, rdi
    rsi = v7195;

    // 0x141d0b8d0: sub rax, rdi
    rax = v7211;

    // 0x141d0b8d3: mov r11, qword ptr [rbp - 0x20]
    r11 = v5206;

    // 0x141d0b8db: add rax, rsi
    rax = v7225;

    // 0x141d0b8f0: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4105;

    // 0x141d0b8fa: add rax, qword ptr [rbp - 0xf8]
    rax = t233;

    // 0x141d0b901: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5098;

    // 0x141d0b908: add rdx, rcx
    rdx = t234;

    // 0x141d0b90b: imul rax, r10
    rax = t235;

    // 0x141d0b90f: sub rdx, rax
    rdx = t236;

    // 0x141d0b91c: add rcx, rdx
    rcx = t237;

    // 0x141d0b929: add rdx, rax
    rdx = t238;

    // 0x141d0b930: add rdx, rcx
    rdx = v7320;

    // 0x141d0b95e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3879;

    // 0x141d0b965: imul rax, rcx
    rax = v7372;

    // 0x141d0b97a: imul r9, rcx
    r9 = v7382;

    // 0x141d0b990: sub r9, rcx
    r9 = v7390;

    // 0x141d0b9a0: imul rdx, r8
    rdx = v7418;

    // 0x141d0b9b5: imul rdi, r10
    rdi = t239;

    // 0x141d0b9b9: sub r9, rdi
    r9 = t240;

    // 0x141d0b9c6: add r8, r9
    r8 = t241;

    // 0x141d0b9cd: sub r9, r8
    r9 = v7446;

    // 0x141d0b9d0: add r9, rsi
    r9 = t242;

    // 0x141d0b9de: add rax, rcx
    rax = v7488;

    // 0x141d0b9e4: add rax, rdi
    rax = t243;

    // 0x141d0b9e7: add rax, r8
    rax = v7512;

    // 0x141d0b9ea: add rax, r9
    rax = v7520;

    // 0x141d0b9f7: add rcx, rax
    rcx = t244;

    // 0x141d0b9fa: add rcx, qword ptr [rbp - 0x30]
    rcx = t245;

    // 0x141d0ba05: pop rbp
    rbp = v2057;

    // 0x140470cfe: mov rsp, r12
    rsp = v6952;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6967;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6980;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6993;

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
    r9 = v7006;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6458;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6450;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6607;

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
    rdx = v7247;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401be6e0: mov rax, rcx
    rax = v7580;

    // 0x1401be6e3: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x1401be6ed: mov r9, rdx
    r9 = v7636;

    // 0x1401be6f0: imul r9, r8
    r9 = t246;

    // 0x1401be6f4: mov r10, r9
    r10 = v7696;

    // 0x1401be6f7: shr r10, 0x20
    r10 = t247;

    // 0x1401be6fb: mov rcx, r9
    rcx = v7696;

    // 0x1401be6fe: shr rcx, 0x3c
    rcx = t248;

    // 0x1401be702: shr r10, cl
    r10 = t249;

    // 0x1401be705: xor r10, r9
    r10 = t250;

    // 0x1401be708: imul r10, r8
    r10 = t251;

    // 0x1401be70c: xor r10, rdx
    r10 = t252;

    // 0x1401be70f: mov bl, byte ptr [rax + 8]
    rbx = t253;

    // 0x1401be712: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1401be725: imul rax, r10
    rax = t254;

    // 0x1401be733: xor rcx, rdx
    rcx = t255;

    // 0x1401be736: xor rcx, rax
    rcx = t256;

    // 0x1401be743: imul rax, r10
    rax = t257;

    // 0x1401be74e: sub rdx, rax
    rdx = t258;

    // 0x1401be751: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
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
    *(uint8_t*)0x7fff001fee77 = t266;
    *(uint8_t*)0x7fff001fee76 = t267;
    *(uint8_t*)0x7fff001fee75 = t268;
    *(uint8_t*)0x7fff001fee74 = t269;
    *(uint8_t*)0x7fff001fee73 = t270;
    *(uint8_t*)0x7fff001fee72 = t271;
    *(uint8_t*)0x7fff001fee71 = t272;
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
    *(uint8_t*)0x7fff001fee97 = t273;
    *(uint8_t*)0x7fff001fee96 = t274;
    *(uint8_t*)0x7fff001fee95 = t275;
    *(uint8_t*)0x7fff001fee94 = t276;
    *(uint8_t*)0x7fff001fee93 = t277;
    *(uint8_t*)0x7fff001fee92 = t278;
    *(uint8_t*)0x7fff001fee91 = t279;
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
    *(uint8_t*)0x7fff001feecf = t280;
    *(uint8_t*)0x7fff001feece = t281;
    *(uint8_t*)0x7fff001feecd = t282;
    *(uint8_t*)0x7fff001feecc = t283;
    *(uint8_t*)0x7fff001feecb = t284;
    *(uint8_t*)0x7fff001feeca = t285;
    *(uint8_t*)0x7fff001feec9 = t286;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t301;
    *(uint8_t*)0x7fff001fef3e = t302;
    *(uint8_t*)0x7fff001fef3d = t303;
    *(uint8_t*)0x7fff001fef3c = t304;
    *(uint8_t*)0x7fff001fef3b = t305;
    *(uint8_t*)0x7fff001fef3a = t306;
    *(uint8_t*)0x7fff001fef39 = t307;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t308;
    *(uint8_t*)0x7fff001fef46 = t309;
    *(uint8_t*)0x7fff001fef45 = t310;
    *(uint8_t*)0x7fff001fef44 = t311;
    *(uint8_t*)0x7fff001fef43 = t312;
    *(uint8_t*)0x7fff001fef42 = t313;
    *(uint8_t*)0x7fff001fef41 = t314;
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
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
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
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t329;
    *(uint8_t*)0x7fff001fef9e = t330;
    *(uint8_t*)0x7fff001fef9d = t331;
    *(uint8_t*)0x7fff001fef9c = t332;
    *(uint8_t*)0x7fff001fef9b = t333;
    *(uint8_t*)0x7fff001fef9a = t334;
    *(uint8_t*)0x7fff001fef99 = t335;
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
    *(uint8_t*)0x7fff001fefb7 = t336;
    *(uint8_t*)0x7fff001fefb6 = t337;
    *(uint8_t*)0x7fff001fefb5 = t338;
    *(uint8_t*)0x7fff001fefb4 = t339;
    *(uint8_t*)0x7fff001fefb3 = t340;
    *(uint8_t*)0x7fff001fefb2 = t341;
    *(uint8_t*)0x7fff001fefb1 = t342;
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

    // 0x14049af8c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14136f591: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14136f5a2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d0ab43: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d0ab68: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5c0361d9893d36ad;

    // 0x141d0ab6b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141d0ab7b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5c0361d9893d36ae;

    // 0x141d0ab8f: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x141d0abca: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x3c918983ca89dccc;

    // 0x141d0abf8: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2910;

    // 0x141d0abff: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2964;

    // 0x141d0ac0d: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xcfa6de3458077cc9;

    // 0x141d0ac10: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x141d0ac21: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xcfa6de3458077cca;

    // 0x141d0aca7: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v3132;

    // 0x141d0accd: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3016;

    // 0x141d0acd4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3190;

    // 0x141d0ad8f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v3324;

    // 0x141d0adc6: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3477;

    // 0x141d0add7: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3494;

    // 0x141d0ade3: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t343;
    *(uint8_t*)0x7fff001fedd6 = t344;
    *(uint8_t*)0x7fff001fedd5 = t345;
    *(uint8_t*)0x7fff001fedd4 = t346;
    *(uint8_t*)0x7fff001fedd3 = t347;
    *(uint8_t*)0x7fff001fedd2 = t348;
    *(uint8_t*)0x7fff001fedd1 = t349;
    *(uint64_t*)0x7fff001fedd0 = v3515;

    // 0x141d0ae2b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe98ea73183952a7a;

    // 0x141d0ae67: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3673;

    // 0x141d0aeb1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xf;
    *(uint8_t*)0x7fff001fed86 = 0xde;
    *(uint8_t*)0x7fff001fed85 = 0xa9;
    *(uint8_t*)0x7fff001fed84 = 0x7d;
    *(uint8_t*)0x7fff001fed83 = 0x2e;
    *(uint8_t*)0x7fff001fed82 = 0xc4;
    *(uint8_t*)0x7fff001fed81 = 0xb8;
    *(uint64_t*)0x7fff001fed80 = v3762;

    // 0x141d0aefa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x99;
    *(uint8_t*)0x7fff001fed7e = 0x8c;
    *(uint8_t*)0x7fff001fed7d = 0xf6;
    *(uint8_t*)0x7fff001fed7c = 0x88;
    *(uint8_t*)0x7fff001fed7b = 0x5b;
    *(uint8_t*)0x7fff001fed7a = 0x2d;
    *(uint8_t*)0x7fff001fed79 = 0xff;
    *(uint64_t*)0x7fff001fed78 = v3842;

    // 0x141d0af05: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0xa2;
    *(uint8_t*)0x7fff001fedee = 0xd7;
    *(uint8_t*)0x7fff001feded = 0x19;
    *(uint8_t*)0x7fff001fedec = 0x40;
    *(uint8_t*)0x7fff001fedeb = 0xc6;
    *(uint8_t*)0x7fff001fedea = 0xfd;
    *(uint8_t*)0x7fff001fede9 = 0x94;
    *(uint64_t*)0x7fff001fede8 = v3104;

    // 0x141d0af0e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3879;

    // 0x141d0af39: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3784;

    // 0x141d0af74: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xa0;
    *(uint8_t*)0x7fff001fed96 = 0xce;
    *(uint8_t*)0x7fff001fed95 = 0xb9;
    *(uint8_t*)0x7fff001fed94 = 0x85;
    *(uint8_t*)0x7fff001fed93 = 0x37;
    *(uint8_t*)0x7fff001fed92 = 0xfc;
    *(uint8_t*)0x7fff001fed91 = 0x89;
    *(uint64_t*)0x7fff001fed90 = v4005;

    // 0x141d0afad: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4069;

    // 0x141d0afbf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x41;
    *(uint8_t*)0x7fff001fed36 = 0x10;
    *(uint8_t*)0x7fff001fed35 = 0xaa;
    *(uint8_t*)0x7fff001fed34 = 0xa4;
    *(uint8_t*)0x7fff001fed33 = 0x58;
    *(uint8_t*)0x7fff001fed32 = 0x1c;
    *(uint8_t*)0x7fff001fed31 = 0x59;
    *(uint64_t*)0x7fff001fed30 = v4105;

    // 0x141d0afcc: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x41;
    *(uint8_t*)0x7fff001fedae = 0x10;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0xa4;
    *(uint8_t*)0x7fff001fedab = 0x58;
    *(uint8_t*)0x7fff001fedaa = 0x1c;
    *(uint8_t*)0x7fff001feda9 = 0x59;
    *(uint64_t*)0x7fff001feda8 = v4120;

    // 0x141d0b0d5: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4428;

    // 0x141d0b0f5: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4472;

    // 0x141d0b130: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t350;
    *(uint8_t*)0x7fff001fedfe = t351;
    *(uint8_t*)0x7fff001fedfd = t352;
    *(uint8_t*)0x7fff001fedfc = t353;
    *(uint8_t*)0x7fff001fedfb = t354;
    *(uint8_t*)0x7fff001fedfa = t355;
    *(uint8_t*)0x7fff001fedf9 = t356;
    *(uint64_t*)0x7fff001fedf8 = v4545;

    // 0x141d0b13c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t357;
    *(uint8_t*)0x7fff001fedc6 = t358;
    *(uint8_t*)0x7fff001fedc5 = t359;
    *(uint8_t*)0x7fff001fedc4 = t360;
    *(uint8_t*)0x7fff001fedc3 = t361;
    *(uint8_t*)0x7fff001fedc2 = t362;
    *(uint8_t*)0x7fff001fedc1 = t363;
    *(uint64_t*)0x7fff001fedc0 = v4558;

    // 0x141d0b148: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t364;
    *(uint8_t*)0x7fff001fede6 = t365;
    *(uint8_t*)0x7fff001fede5 = t366;
    *(uint8_t*)0x7fff001fede4 = t367;
    *(uint8_t*)0x7fff001fede3 = t368;
    *(uint8_t*)0x7fff001fede2 = t369;
    *(uint8_t*)0x7fff001fede1 = t370;
    *(uint64_t*)0x7fff001fede0 = v4571;

    // 0x141d0b154: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t371;
    *(uint8_t*)0x7fff001fed8e = t372;
    *(uint8_t*)0x7fff001fed8d = t373;
    *(uint8_t*)0x7fff001fed8c = t374;
    *(uint8_t*)0x7fff001fed8b = t375;
    *(uint8_t*)0x7fff001fed8a = t376;
    *(uint8_t*)0x7fff001fed89 = t377;
    *(uint64_t*)0x7fff001fed88 = v4584;

    // 0x141d0b163: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t378;
    *(uint8_t*)0x7fff001fed6e = t379;
    *(uint8_t*)0x7fff001fed6d = t380;
    *(uint8_t*)0x7fff001fed6c = t381;
    *(uint8_t*)0x7fff001fed6b = t382;
    *(uint8_t*)0x7fff001fed6a = t383;
    *(uint8_t*)0x7fff001fed69 = t384;
    *(uint64_t*)0x7fff001fed68 = v4597;

    // 0x141d0b172: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t385;
    *(uint8_t*)0x7fff001fed66 = t386;
    *(uint8_t*)0x7fff001fed65 = t387;
    *(uint8_t*)0x7fff001fed64 = t388;
    *(uint8_t*)0x7fff001fed63 = t389;
    *(uint8_t*)0x7fff001fed62 = t390;
    *(uint8_t*)0x7fff001fed61 = t391;
    *(uint64_t*)0x7fff001fed60 = v4610;

    // 0x141d0b185: mov qword ptr [r15 + rcx], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xe6;
    *(uint64_t*)0x7fff001ff008 = v4625;

    // 0x141d0b189: and edi, esi
    *(bytes<0>*)<sym> = t392;

    // 0x141d0b18b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t393;
    *(uint8_t*)0x7fff001fee1e = t394;
    *(uint8_t*)0x7fff001fee1d = t395;
    *(uint8_t*)0x7fff001fee1c = t396;
    *(uint8_t*)0x7fff001fee1b = t397;
    *(uint8_t*)0x7fff001fee1a = t398;
    *(uint8_t*)0x7fff001fee19 = t399;
    *(uint64_t*)0x7fff001fee18 = v4641;

    // 0x141d0b199: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t400;
    *(uint8_t*)0x7fff001fed3e = t401;
    *(uint8_t*)0x7fff001fed3d = t402;
    *(uint8_t*)0x7fff001fed3c = t403;
    *(uint8_t*)0x7fff001fed3b = t404;
    *(uint8_t*)0x7fff001fed3a = t405;
    *(uint8_t*)0x7fff001fed39 = t406;
    *(uint64_t*)0x7fff001fed38 = v4670;

    // 0x141d0b1f6: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141d0b307: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t407;
    *(uint8_t*)0x7fff001fed5e = t408;
    *(uint8_t*)0x7fff001fed5d = t409;
    *(uint8_t*)0x7fff001fed5c = t410;
    *(uint8_t*)0x7fff001fed5b = t411;
    *(uint8_t*)0x7fff001fed5a = t412;
    *(uint8_t*)0x7fff001fed59 = t413;
    *(uint64_t*)0x7fff001fed58 = v5098;

    // 0x141d0b352: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t414;
    *(uint8_t*)0x7fff001fee06 = t415;
    *(uint8_t*)0x7fff001fee05 = t416;
    *(uint8_t*)0x7fff001fee04 = t417;
    *(uint8_t*)0x7fff001fee03 = t418;
    *(uint8_t*)0x7fff001fee02 = t419;
    *(uint8_t*)0x7fff001fee01 = t420;
    *(uint64_t*)0x7fff001fee00 = v5208;

    // 0x141d0b38e: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5270;

    // 0x141d0b3b6: and esi, 0x3cbed3
    *(bytes<0>*)<sym> = t421;

    // 0x141d0b3bc: cmp rcx, rax
    *(bytes<0>*)<sym> = t422;

    // 0x141d0b3bf: adc edx, 0
    *(bytes<0>*)<sym> = t423;

    // 0x141d0b3c5: cmp rcx, r9
    *(bytes<0>*)<sym> = t424;

    // 0x141d0b3c8: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t425;
    *(uint8_t*)0x7fff001fedf6 = t426;
    *(uint8_t*)0x7fff001fedf5 = t427;
    *(uint8_t*)0x7fff001fedf4 = t428;
    *(uint8_t*)0x7fff001fedf3 = t429;
    *(uint8_t*)0x7fff001fedf2 = t430;
    *(uint8_t*)0x7fff001fedf1 = t431;
    *(uint64_t*)0x7fff001fedf0 = v5351;

    // 0x141d0b3cc: sbb edx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x141d0b3ce: lea eax, [rdx + 0x1e5f69]
    *(bytes<0>*)<sym> = t433;

    // 0x141d0b3d4: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
    *(uint64_t*)0x7fff001fee20 = v5387;

    // 0x141d0b3d8: or eax, 3
    *(bytes<0>*)<sym> = t441;

    // 0x141d0b3db: neg eax
    *(bytes<0>*)<sym> = t442;

    // 0x141d0b3dd: add eax, edx
    *(bytes<0>*)<sym> = t443;

    // 0x141d0b3df: add eax, 0x1e5f6c
    *(bytes<0>*)<sym> = t444;

    // 0x141d0b3f5: mov ecx, edi
    *(bytes<0>*)<sym> = t445;

    // 0x141d0b3f7: and ecx, 0xca60f3af
    *(bytes<0>*)<sym> = t446;

    // 0x141d0b451: and r10d, 0x3ba87cb7
    *(bytes<0>*)<sym> = t447;

    // 0x141d0b458: cmp rdi, r8
    *(bytes<0>*)<sym> = t448;

    // 0x141d0b45b: adc r9d, 0
    *(bytes<0>*)<sym> = t449;

    // 0x141d0b462: cmp rdi, rax
    *(bytes<0>*)<sym> = t450;

    // 0x141d0b465: sbb r9d, r10d
    *(bytes<0>*)<sym> = t451;

    // 0x141d0b468: add r9d, 0x5dd43e5b
    *(bytes<0>*)<sym> = t452;

    // 0x141d0b485: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5027;

    // 0x141d0b499: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5206;

    // 0x141d0b4a4: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t453;
    *(uint8_t*)0x7fff001fedfe = t454;
    *(uint8_t*)0x7fff001fedfd = t455;
    *(uint8_t*)0x7fff001fedfc = t456;
    *(uint8_t*)0x7fff001fedfb = t457;
    *(uint8_t*)0x7fff001fedfa = t458;
    *(uint8_t*)0x7fff001fedf9 = t459;
    *(uint64_t*)0x7fff001fedf8 = v5737;

    // 0x141d0b528: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t460;
    *(uint8_t*)0x7fff001fedd6 = t461;
    *(uint8_t*)0x7fff001fedd5 = t462;
    *(uint8_t*)0x7fff001fedd4 = t463;
    *(uint8_t*)0x7fff001fedd3 = t464;
    *(uint8_t*)0x7fff001fedd2 = t465;
    *(uint8_t*)0x7fff001fedd1 = t466;
    *(uint64_t*)0x7fff001fedd0 = v5896;

    // 0x141d0b533: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t467;
    *(uint8_t*)0x7fff001fedce = t468;
    *(uint8_t*)0x7fff001fedcd = t469;
    *(uint8_t*)0x7fff001fedcc = t470;
    *(uint8_t*)0x7fff001fedcb = t471;
    *(uint8_t*)0x7fff001fedca = t472;
    *(uint8_t*)0x7fff001fedc9 = t473;
    *(uint64_t*)0x7fff001fedc8 = v5919;

    // 0x141d0b5f7: cmp r12, r13
    *(bytes<0>*)<sym> = v5980;

    // 0x141d0b5fe: cmp rcx, r13
    *(bytes<0>*)<sym> = v6126;

    // 0x141d0b61a: cmp r10, rdx
    *(bytes<0>*)<sym> = v6142;

    // 0x141d0b62d: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0b64c: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t474;
    *(uint8_t*)0x7fff001fede6 = t475;
    *(uint8_t*)0x7fff001fede5 = t476;
    *(uint8_t*)0x7fff001fede4 = t477;
    *(uint8_t*)0x7fff001fede3 = t478;
    *(uint8_t*)0x7fff001fede2 = t479;
    *(uint8_t*)0x7fff001fede1 = t480;
    *(uint64_t*)0x7fff001fede0 = v6305;

    // 0x141d0b65c: and eax, r8d
    *(bytes<0>*)<sym> = t481;

    // 0x141d0b759: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t482;
    *(uint8_t*)0x7fff001fee26 = t483;
    *(uint8_t*)0x7fff001fee25 = t484;
    *(uint8_t*)0x7fff001fee24 = t485;
    *(uint8_t*)0x7fff001fee23 = t486;
    *(uint8_t*)0x7fff001fee22 = t487;
    *(uint8_t*)0x7fff001fee21 = t488;
    *(uint64_t*)0x7fff001fee20 = v6625;

    // 0x141d0b766: mov r10d, esi
    *(bytes<0>*)<sym> = t489;

    // 0x141d0b769: and r10d, edi
    *(bytes<0>*)<sym> = t490;

    // 0x141d0b772: mov eax, esi
    *(bytes<0>*)<sym> = t489;

    // 0x141d0b774: and eax, r11d
    *(bytes<0>*)<sym> = t491;

    // 0x141d0b777: add eax, eax
    *(bytes<0>*)<sym> = t492;

    // 0x141d0b779: add r11d, esi
    *(bytes<0>*)<sym> = t493;

    // 0x141d0b77c: and r11d, edi
    *(bytes<0>*)<sym> = t494;

    // 0x141d0b77f: neg eax
    *(bytes<0>*)<sym> = t495;

    // 0x141d0b781: lea ecx, [rsi + rax]
    *(bytes<0>*)<sym> = t496;

    // 0x141d0b784: add ecx, 0x36c63a0
    *(bytes<0>*)<sym> = t497;

    // 0x141d0b78a: and ecx, edi
    *(bytes<0>*)<sym> = t498;

    // 0x141d0b793: mov edx, eax
    *(bytes<0>*)<sym> = t499;

    // 0x141d0b795: and edx, edi
    *(bytes<0>*)<sym> = t500;

    // 0x141d0b79e: and r9d, 0x59c931a
    *(bytes<0>*)<sym> = t501;

    // 0x141d0b7a7: cmp ecx, r11d
    *(bytes<0>*)<sym> = t502;

    // 0x141d0b7ad: cmp r11d, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x141d0b7b0: adc eax, 0x2ce498d
    *(bytes<0>*)<sym> = t504;

    // 0x141d0b7b8: sub r11d, r9d
    *(bytes<0>*)<sym> = t505;

    // 0x141d0b7bb: sub r11d, ebx
    *(bytes<0>*)<sym> = t506;

    // 0x141d0b7c8: and r10d, edi
    *(bytes<0>*)<sym> = t507;

    // 0x141d0b7cb: and eax, edi
    *(bytes<0>*)<sym> = t508;

    // 0x141d0b7d8: and esi, 0x3ce
    *(bytes<0>*)<sym> = t509;

    // 0x141d0b7de: or r9d, ebx
    *(bytes<0>*)<sym> = t510;

    // 0x141d0b7e1: neg r9d
    *(bytes<0>*)<sym> = t511;

    // 0x141d0b7e7: test r9d, 0x7ffffff
    *(bytes<0>*)<sym> = t512;

    // 0x141d0b7f2: and r11d, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x141d0b7f7: cmp r10d, eax
    *(bytes<0>*)<sym> = t514;

    // 0x141d0b7fd: or ebx, r11d
    *(bytes<0>*)<sym> = t515;

    // 0x141d0b800: or ebx, esi
    *(bytes<0>*)<sym> = t516;

    // 0x141d0b802: cmp eax, edx
    *(bytes<0>*)<sym> = t517;

    // 0x141d0b80f: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t518;
    *(uint8_t*)0x7fff001fee46 = t519;
    *(uint8_t*)0x7fff001fee45 = t520;
    *(uint8_t*)0x7fff001fee44 = t521;
    *(uint8_t*)0x7fff001fee43 = t522;
    *(uint8_t*)0x7fff001fee42 = t523;
    *(uint8_t*)0x7fff001fee41 = t524;
    *(uint64_t*)0x7fff001fee40 = v6954;

    // 0x141d0b817: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v6967;

    // 0x141d0b820: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t532;
    *(uint8_t*)0x7fff001fee76 = t533;
    *(uint8_t*)0x7fff001fee75 = t534;
    *(uint8_t*)0x7fff001fee74 = t535;
    *(uint8_t*)0x7fff001fee73 = t536;
    *(uint8_t*)0x7fff001fee72 = t537;
    *(uint8_t*)0x7fff001fee71 = t538;
    *(uint64_t*)0x7fff001fee70 = v6980;

    // 0x141d0b829: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t539;
    *(uint8_t*)0x7fff001fee8e = t540;
    *(uint8_t*)0x7fff001fee8d = t541;
    *(uint8_t*)0x7fff001fee8c = t542;
    *(uint8_t*)0x7fff001fee8b = t543;
    *(uint8_t*)0x7fff001fee8a = t544;
    *(uint8_t*)0x7fff001fee89 = t545;
    *(uint64_t*)0x7fff001fee88 = v6993;

    // 0x141d0b832: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v7006;

    // 0x141d0b83a: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6458;

    // 0x141d0b842: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = t553;
    *(uint8_t*)0x7fff001fef46 = t554;
    *(uint8_t*)0x7fff001fef45 = t555;
    *(uint8_t*)0x7fff001fef44 = t556;
    *(uint8_t*)0x7fff001fef43 = t557;
    *(uint8_t*)0x7fff001fef42 = t558;
    *(uint8_t*)0x7fff001fef41 = t559;
    *(uint64_t*)0x7fff001fef40 = v6450;

    // 0x141d0b84e: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v6607;

    // 0x141d0b856: sub edi, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x141d0b865: add edi, 0x1e7
    *(bytes<0>*)<sym> = t568;

    // 0x141d0b8de: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v7247;

    // 0x141d0b933: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t576;
    *(uint8_t*)0x7fff001fefde = t577;
    *(uint8_t*)0x7fff001fefdd = t578;
    *(uint8_t*)0x7fff001fefdc = t579;
    *(uint8_t*)0x7fff001fefdb = t580;
    *(uint8_t*)0x7fff001fefda = t581;
    *(uint8_t*)0x7fff001fefd9 = t582;
    *(uint64_t*)0x7fff001fefd8 = v7332;

    // 0x141d0b94c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xd3;
    *(uint8_t*)0x7fff001fefe6 = 0x1d;
    *(uint8_t*)0x7fff001fefe5 = 0x21;
    *(uint8_t*)0x7fff001fefe4 = 0x55;
    *(uint8_t*)0x7fff001fefe3 = 0xd5;
    *(uint8_t*)0x7fff001fefe2 = 0x4a;
    *(uint8_t*)0x7fff001fefe1 = 0xde;
    *(uint64_t*)0x7fff001fefe0 = v7353;

    // 0x140470d01: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xd;
    *(uint64_t*)0x7fff001fee38 = 0x140470d06;

    // 0x140470d0e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xd;
    *(uint64_t*)0x7fff001feff8 = 0x140470d12;

    // 0x1401be6da: push rsi
    *(uint8_t*)0x7fff001feff7 = t583;
    *(uint8_t*)0x7fff001feff6 = t584;
    *(uint8_t*)0x7fff001feff5 = t585;
    *(uint8_t*)0x7fff001feff4 = t586;
    *(uint8_t*)0x7fff001feff3 = t587;
    *(uint8_t*)0x7fff001feff2 = t588;
    *(uint8_t*)0x7fff001feff1 = t589;
    *(uint64_t*)0x7fff001feff0 = v7600;

    // 0x1401be6db: push rbx
    *(uint8_t*)0x7fff001fefef = t590;
    *(uint8_t*)0x7fff001fefee = t591;
    *(uint8_t*)0x7fff001fefed = t592;
    *(uint8_t*)0x7fff001fefec = t593;
    *(uint8_t*)0x7fff001fefeb = t594;
    *(uint8_t*)0x7fff001fefea = t595;
    *(uint8_t*)0x7fff001fefe9 = t596;
    *(uint64_t*)0x7fff001fefe8 = v7630;

    // 0x1401be751: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0xe7;
    *(uint64_t*)0x7fff001fefb8 = 0x1401be753;

    // 0xd59cda004d4722e: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t597;
    *(uint8_t*)0x11b8eb7f98bb8098 = t597;

    // 0xd59cda004d47230: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t598;
    *(uint8_t*)0x11b8eb7f98bb8098 = t598;

    // 0xd59cda004d47232: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t599;
    *(uint8_t*)0x11b8eb7f98bb8098 = t599;

    // 0xd59cda004d47234: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t600;
    *(uint8_t*)0x11b8eb7f98bb8098 = t600;

    // 0xd59cda004d47236: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t601;
    *(uint8_t*)0x11b8eb7f98bb8098 = t601;

    // 0xd59cda004d47238: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t602;
    *(uint8_t*)0x11b8eb7f98bb8098 = t602;

    // 0xd59cda004d4723a: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t603;
    *(uint8_t*)0x11b8eb7f98bb8098 = t603;

    // 0xd59cda004d4723c: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t604;
    *(uint8_t*)0x11b8eb7f98bb8098 = t604;

    // 0xd59cda004d4723e: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t605;
    *(uint8_t*)0x11b8eb7f98bb8098 = t605;

    // 0xd59cda004d47240: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t606;
    *(uint8_t*)0x11b8eb7f98bb8098 = t606;

    // 0xd59cda004d47242: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t607;
    *(uint8_t*)0x11b8eb7f98bb8098 = t607;

    // 0xd59cda004d47244: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t608;
    *(uint8_t*)0x11b8eb7f98bb8098 = t608;

    // 0xd59cda004d47246: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t609;
    *(uint8_t*)0x11b8eb7f98bb8098 = t609;

    // 0xd59cda004d47248: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t610;
    *(uint8_t*)0x11b8eb7f98bb8098 = t610;

    // 0xd59cda004d4724a: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t611;
    *(uint8_t*)0x11b8eb7f98bb8098 = t611;

    // 0xd59cda004d4724c: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t612;
    *(uint8_t*)0x11b8eb7f98bb8098 = t612;

    // 0xd59cda004d4724e: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t613;
    *(uint8_t*)0x11b8eb7f98bb8098 = t613;

    // 0xd59cda004d47250: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t614;
    *(uint8_t*)0x11b8eb7f98bb8098 = t614;

    // 0xd59cda004d47252: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t615;
    *(uint8_t*)0x11b8eb7f98bb8098 = t615;

    // 0xd59cda004d47254: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t616;
    *(uint8_t*)0x11b8eb7f98bb8098 = t616;

    // 0xd59cda004d47256: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t617;
    *(uint8_t*)0x11b8eb7f98bb8098 = t617;

    // 0xd59cda004d47258: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t618;
    *(uint8_t*)0x11b8eb7f98bb8098 = t618;

    // 0xd59cda004d4725a: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t619;
    *(uint8_t*)0x11b8eb7f98bb8098 = t619;

    // 0xd59cda004d4725c: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t620;
    *(uint8_t*)0x11b8eb7f98bb8098 = t620;

    // 0xd59cda004d4725e: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t621;
    *(uint8_t*)0x11b8eb7f98bb8098 = t621;

    // 0xd59cda004d47260: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t622;
    *(uint8_t*)0x11b8eb7f98bb8098 = t622;

    // 0xd59cda004d47262: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t623;
    *(uint8_t*)0x11b8eb7f98bb8098 = t623;

    // 0xd59cda004d47264: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t624;
    *(uint8_t*)0x11b8eb7f98bb8098 = t624;

    // 0xd59cda004d47266: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t625;
    *(uint8_t*)0x11b8eb7f98bb8098 = t625;

    // 0xd59cda004d47268: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t626;
    *(uint8_t*)0x11b8eb7f98bb8098 = t626;

    // 0xd59cda004d4726a: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t627;
    *(uint8_t*)0x11b8eb7f98bb8098 = t627;

    // 0xd59cda004d4726c: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t628;
    *(uint8_t*)0x11b8eb7f98bb8098 = t628;

    // 0xd59cda004d4726e: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t629;
    *(uint8_t*)0x11b8eb7f98bb8098 = t629;

    // 0xd59cda004d47270: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t630;
    *(uint8_t*)0x11b8eb7f98bb8098 = t630;

    // 0xd59cda004d47272: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t631;
    *(uint8_t*)0x11b8eb7f98bb8098 = t631;

    // 0xd59cda004d47274: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t632;
    *(uint8_t*)0x11b8eb7f98bb8098 = t632;

    // 0xd59cda004d47276: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t633;
    *(uint8_t*)0x11b8eb7f98bb8098 = t633;

    // 0xd59cda004d47278: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t634;
    *(uint8_t*)0x11b8eb7f98bb8098 = t634;

    // 0xd59cda004d4727a: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t635;
    *(uint8_t*)0x11b8eb7f98bb8098 = t635;

    // 0xd59cda004d4727c: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t636;
    *(uint8_t*)0x11b8eb7f98bb8098 = t636;

    // 0xd59cda004d4727e: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t637;
    *(uint8_t*)0x11b8eb7f98bb8098 = t637;

    // 0xd59cda004d47280: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t638;
    *(uint8_t*)0x11b8eb7f98bb8098 = t638;

    // 0xd59cda004d47282: add byte ptr [rax], al
    *(uint8_t*)0x11b8eb7f98bb8098 = t639;
    *(uint8_t*)0x11b8eb7f98bb8098 = t639;
```
