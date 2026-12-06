# Devirtualized pseudocode — chain bdll_1803f19ef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f19ef` |
| seed | `0x4c1bf17b033b9201` |
| insns_emulated | `943` |
| expected_insns | `723` |
| halt_reason | `cpu_fault=1 (disasm='div r11' va=0x18000fc0a)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18000fc0a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 843 |
| raw mem_writes | 1207 |
| stmts after lifting | 2050 |
| constant-only writes before fold | 1211 |
| constant-only writes after fold  | 1211 |
| byte-stores coalesced | 125 |
| stmts killed by DCE | 668 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0xc13f2c034f15f6b5
   r13 = 0x0
   rsp = 0x7fff001feed0
   rip = 0x18000fc0a
```

## CSE common sub-expressions

```
    t1 = (v2837 + v2794)
    t2 = (v2839 + v2830)
    t3 = (v2847 - v2866)
    t4 = (v4038 ^ v4036)
    t5 = (v4042 * v4036)
    t6 = (v4053 >> 0x3c)
    t7 = (v4062 >> 0x20)
    t8 = (v4064 >> (zext<64>(extract<7:0>(v4055)) & 0x3f))
    t9 = (v4071 ^ v4049)
   t10 = (v4098 * v4036)
   t11 = (v4111 ^ v4109)
   t12 = (v4115 * v4109)
   t13 = (v4126 >> 0x3c)
   t14 = (v4135 >> 0x20)
   t15 = (v4137 >> (zext<64>(extract<7:0>(v4128)) & 0x3f))
   t16 = (v4144 ^ v4122)
   t17 = (v4151 * v4109)
   t18 = (v4105 ^ v4158)
   t19 = concat(extract<63:8>(v4040), ((v4188 == 1) ? 0x1 : 0x0))
   t20 = (v4198 ^ v4196)
   t21 = (v4211 * v4196)
   t22 = (v4222 >> 0x3c)
   t23 = (v4231 >> 0x20)
   t24 = (v4233 >> (zext<64>(extract<7:0>(v4224)) & 0x3f))
   t25 = (v4240 ^ v4218)
   t26 = (v4247 * v4196)
   t27 = (v4254 ^ v4158)
   t28 = concat(0x0, ((v4273 == 1) ? 0x1 : 0x0))
   t29 = (v4113 ^ v4281)
   t30 = (v4283 * v4281)
   t31 = (v4294 >> 0x3c)
   t32 = (v4303 >> 0x20)
   t33 = (v4305 >> (zext<64>(extract<7:0>(v4296)) & 0x3f))
   t34 = (v4312 ^ v4290)
   t35 = (v4319 * v4281)
   t36 = (v4326 ^ v4158)
   t37 = concat(0x0, ((v4345 == 1) ? 0x1 : 0x0))
   t38 = concat(0x0, (((v4273 == 1) ? 0x1 : 0x0) & ((v4188 == 1) ? 0x1 : 0x0)))
   t39 = concat(0x0, ((((v4273 == 1) ? 0x1 : 0x0) & ((v4188 == 1) ? 0x1 : 0x0)) & ((v4345 == 1) ? 0x1 : 0x0)))
   t40 = zext<?>(v4420)
   t41 = zext<?>(v4423)
   t42 = (v4424 | v4455)
   t43 = (v4488 | v4468)
   t44 = (v4509 * v4502)
   t45 = (v4515 + v4511)
   t46 = (v4700 - v4666)
   t47 = (v4702 + v4693)
   t48 = (v4760 + v4710)
   t49 = (v5065 ^ v5063)
   t50 = (v5067 * v5063)
   t51 = (v5078 >> 0x3c)
   t52 = (v5087 >> 0x20)
   t53 = (v5089 >> (zext<64>(extract<7:0>(v5080)) & 0x3f))
   t54 = (v5096 ^ v5074)
   t55 = (v5113 * v5063)
   t56 = (v5120 ^ v4158)
   t57 = (v5124 - v5005)
   t58 = (v5147 - v5043)
   t59 = (v5163 - v5181)
   t60 = (v5193 + v5185)
   t61 = (v5195 * v4424)
   t62 = (v5221 + v5229)
   t63 = (v5241 - v5243)
   t64 = (v5245 * v5253)
   t65 = (v5255 + v5243)
   t66 = (v5280 - v5273)
   t67 = (v5290 + v5282)
   t68 = concat(extract<63:8>(v5267), 0x1)
   t69 = concat(extract<63:8>(v5267), 0x0)
   t70 = (v5391 - v5387)
   t71 = (v5407 + v5399)
   t72 = (v5387 + v5273)
   t73 = (v5425 + v5417)
   t74 = (v5409 * v5253)
   t75 = (v5427 + v5437)
   t76 = (v5462 + v2794)
   t77 = (v5477 - v5469)
   t78 = (v5487 + v5479)
   t79 = (v5503 - v5469)
   t80 = (v5510 - v5497)
   t81 = (v5526 + v5518)
   t82 = (v5497 + v5469)
   t83 = (v5544 + v5536)
   t84 = (v5528 * v5253)
   t85 = (v5546 + v5554)
   t86 = (v5577 * v5579)
   t87 = (v5615 * v5579)
   t88 = (v5579 * v5613)
   t89 = (v5657 + v5651)
   t90 = (v5599 + v5647)
   t91 = (v5672 - v5647)
   t92 = (v5696 + v5688)
   t93 = (v5698 * v5435)
   t94 = (v5706 + v5680)
   t95 = concat(extract<63:8>(v5710), ((v4188 == 1) ? 0x1 : 0x0))
   t96 = concat(extract<63:8>(v5710), (((v4188 == 1) ? 0x1 : 0x0) & ((v4345 == 1) ? 0x1 : 0x0)))
   t97 = concat(extract<63:8>(v5710), ((((v4188 == 1) ? 0x1 : 0x0) & ((v4345 == 1) ? 0x1 : 0x0)) & ((v4273 == 1) ? 0x1 : 0x0)))
   t98 = zext<?>(v5770)
   t99 = zext<?>(v5773)
  t100 = zext<?>(v5781)
  t101 = (v6233 * v4424)
  t102 = (v6277 + v6241)
  t103 = (v6293 + v6285)
  t104 = (v6295 + v5233)
  t105 = (v6505 * v6503)
  t106 = (v6511 >> 0x20)
  t107 = (v6520 >> 0x3c)
  t108 = (v6513 >> (zext<64>(extract<7:0>(v6522)) & 0x3f))
  t109 = (v6529 ^ v6507)
  t110 = (v6536 * v6503)
  t111 = (v6543 ^ v6365)
  t112 = (v6501 << 0x2b)
  t113 = (v6499 | v6554)
  t114 = (v6578 * v6547)
  t115 = (v6584 ^ v6365)
  t116 = (v6586 ^ v6580)
  t117 = (v6600 * v6547)
  t118 = (v6606 - v6602)
  t119 = (v6666 * v6664)
  t120 = (v6672 >> 0x20)
  t121 = (v6681 >> 0x3c)
  t122 = (v6674 >> (zext<64>(extract<7:0>(v6683)) & 0x3f))
  t123 = (v6668 ^ v6690)
  t124 = (v6705 * v6664)
  t125 = (v6712 ^ v6662)
  t126 = (v6729 * v6716)
  t127 = (v6735 ^ v6731)
  t128 = (v6753 * v6716)
  t129 = (v6759 ^ v6755)
  t130 = (v6616 + v6761)
  t131 = (v6725 * v6716)
  t132 = (v6662 ^ v6723)
  t133 = (v6780 ^ v6776)
  t134 = (v6727 * v6716)
  t135 = (v6798 - v6794)
  t136 = (v6908 * v6906)
  t137 = (v6914 >> 0x20)
  t138 = (v6923 >> 0x3c)
  t139 = (v6916 >> (zext<64>(extract<7:0>(v6925)) & 0x3f))
  t140 = (v6932 ^ v6910)
  t141 = (v6939 * v6906)
  t142 = (v6946 ^ v6904)
  t143 = (v6957 * v6950)
  t144 = -(v6959)
  t145 = (v6975 * v6950)
  t146 = -(v6977)
  t147 = (v6993 * v6950)
  t148 = -(v6995)
  t149 = (v7011 * v6950)
  t150 = -(v7013)
  t151 = (v7029 * v6950)
  t152 = (v7035 ^ v6904)
  t153 = (v7037 ^ v7031)
  t154 = (v7051 * v6950)
  t155 = (v7057 - v7053)
  t156 = (v7121 * v7119)
  t157 = (v7127 >> 0x20)
  t158 = (v7136 >> 0x3c)
  t159 = (v7129 >> (zext<64>(extract<7:0>(v7138)) & 0x3f))
  t160 = (v7145 ^ v7123)
  t161 = (v7152 * v7119)
  t162 = (v7159 ^ v7044)
  t163 = (v7170 * v7163)
  t164 = (v7176 ^ v7172)
  t165 = (v7185 * v7163)
  t166 = (v7191 ^ v7187)
  t167 = (v7200 * v7163)
  t168 = (v7206 ^ v7202)
  t169 = extract<63:56>(v2059)
  t170 = extract<55:48>(v2059)
  t171 = extract<47:40>(v2059)
  t172 = extract<39:32>(v2059)
  t173 = extract<31:24>(v2059)
  t174 = extract<23:16>(v2059)
  t175 = extract<15:8>(v2059)
  t176 = extract<63:56>(v2050)
  t177 = extract<55:48>(v2050)
  t178 = extract<47:40>(v2050)
  t179 = extract<39:32>(v2050)
  t180 = extract<31:24>(v2050)
  t181 = extract<23:16>(v2050)
  t182 = extract<15:8>(v2050)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2048)
  t191 = extract<55:48>(v2048)
  t192 = extract<47:40>(v2048)
  t193 = extract<39:32>(v2048)
  t194 = extract<31:24>(v2048)
  t195 = extract<23:16>(v2048)
  t196 = extract<15:8>(v2048)
  t197 = extract<63:56>(v2049)
  t198 = extract<55:48>(v2049)
  t199 = extract<47:40>(v2049)
  t200 = extract<39:32>(v2049)
  t201 = extract<31:24>(v2049)
  t202 = extract<23:16>(v2049)
  t203 = extract<15:8>(v2049)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2051)
  t219 = extract<55:48>(v2051)
  t220 = extract<47:40>(v2051)
  t221 = extract<39:32>(v2051)
  t222 = extract<31:24>(v2051)
  t223 = extract<23:16>(v2051)
  t224 = extract<15:8>(v2051)
  t225 = extract<63:56>(v2247)
  t226 = extract<55:48>(v2247)
  t227 = extract<47:40>(v2247)
  t228 = extract<39:32>(v2247)
  t229 = extract<31:24>(v2247)
  t230 = extract<23:16>(v2247)
  t231 = extract<15:8>(v2247)
  t232 = extract<63:56>(v2058)
  t233 = extract<55:48>(v2058)
  t234 = extract<47:40>(v2058)
  t235 = extract<39:32>(v2058)
  t236 = extract<31:24>(v2058)
  t237 = extract<23:16>(v2058)
  t238 = extract<15:8>(v2058)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2057)
  t247 = extract<55:48>(v2057)
  t248 = extract<47:40>(v2057)
  t249 = extract<39:32>(v2057)
  t250 = extract<31:24>(v2057)
  t251 = extract<23:16>(v2057)
  t252 = extract<15:8>(v2057)
  t253 = extract<63:56>(v2794)
  t254 = extract<55:48>(v2794)
  t255 = extract<47:40>(v2794)
  t256 = extract<39:32>(v2794)
  t257 = extract<31:24>(v2794)
  t258 = extract<23:16>(v2794)
  t259 = extract<15:8>(v2794)
  t260 = extract<63:56>(v2847)
  t261 = extract<55:48>(v2847)
  t262 = extract<47:40>(v2847)
  t263 = extract<39:32>(v2847)
  t264 = extract<31:24>(v2847)
  t265 = extract<23:16>(v2847)
  t266 = extract<15:8>(v2847)
  t267 = extract<63:56>(v2876)
  t268 = extract<55:48>(v2876)
  t269 = extract<47:40>(v2876)
  t270 = extract<39:32>(v2876)
  t271 = extract<31:24>(v2876)
  t272 = extract<23:16>(v2876)
  t273 = extract<15:8>(v2876)
  t274 = (v4173 - v4180)
  t275 = ((v4188 == 1) ? 0x1 : 0x0)
  t276 = extract<63:56>(v4113)
  t277 = extract<55:48>(v4113)
  t278 = extract<47:40>(v4113)
  t279 = extract<39:32>(v4113)
  t280 = extract<31:24>(v4113)
  t281 = extract<23:16>(v4113)
  t282 = extract<15:8>(v4113)
  t283 = (v4258 - v4265)
  t284 = ((v4273 == 1) ? 0x1 : 0x0)
  t285 = (v4330 - v4337)
  t286 = ((v4345 == 1) ? 0x1 : 0x0)
  t287 = ((((v4273 == 1) ? 0x1 : 0x0) & ((v4188 == 1) ? 0x1 : 0x0)) & ((v4345 == 1) ? 0x1 : 0x0))
  t288 = zext<?>(v4419)
  t289 = (v4420 & 0x1)
  t290 = extract<63:56>(v4424)
  t291 = extract<55:48>(v4424)
  t292 = extract<47:40>(v4424)
  t293 = extract<39:32>(v4424)
  t294 = extract<31:24>(v4423)
  t295 = extract<23:16>(v4423)
  t296 = extract<15:8>(v4423)
  t297 = extract<63:56>(v4468)
  t298 = extract<55:48>(v4468)
  t299 = extract<47:40>(v4468)
  t300 = extract<39:32>(v4468)
  t301 = extract<31:24>(v4468)
  t302 = extract<23:16>(v4468)
  t303 = extract<15:8>(v4468)
  t304 = extract<63:56>(v4588)
  t305 = extract<55:48>(v4588)
  t306 = extract<47:40>(v4588)
  t307 = extract<39:32>(v4588)
  t308 = extract<31:24>(v4588)
  t309 = extract<23:16>(v4588)
  t310 = extract<15:8>(v4588)
  t311 = extract<63:56>(v4601)
  t312 = extract<55:48>(v4601)
  t313 = extract<47:40>(v4601)
  t314 = extract<39:32>(v4601)
  t315 = extract<31:24>(v4601)
  t316 = extract<23:16>(v4601)
  t317 = extract<15:8>(v4601)
  t318 = extract<63:56>(v4614)
  t319 = extract<55:48>(v4614)
  t320 = extract<47:40>(v4614)
  t321 = extract<39:32>(v4614)
  t322 = extract<31:24>(v4614)
  t323 = extract<23:16>(v4614)
  t324 = extract<15:8>(v4614)
  t325 = extract<63:56>(v4627)
  t326 = extract<55:48>(v4627)
  t327 = extract<47:40>(v4627)
  t328 = extract<39:32>(v4627)
  t329 = extract<31:24>(v4627)
  t330 = extract<23:16>(v4627)
  t331 = extract<15:8>(v4627)
  t332 = extract<63:56>(v5233)
  t333 = extract<55:48>(v5233)
  t334 = extract<47:40>(v5233)
  t335 = extract<39:32>(v5233)
  t336 = extract<31:24>(v5233)
  t337 = extract<23:16>(v5233)
  t338 = extract<15:8>(v5233)
  t339 = extract<63:56>(v5267)
  t340 = extract<55:48>(v5267)
  t341 = extract<47:40>(v5267)
  t342 = extract<39:32>(v5267)
  t343 = extract<31:24>(v5267)
  t344 = extract<23:16>(v5267)
  t345 = extract<15:8>(v5267)
  t346 = extract<63:56>(v5441)
  t347 = extract<55:48>(v5441)
  t348 = extract<47:40>(v5441)
  t349 = extract<39:32>(v5441)
  t350 = extract<31:24>(v5441)
  t351 = extract<23:16>(v5441)
  t352 = extract<15:8>(v5441)
  t353 = extract<63:56>(v5558)
  t354 = extract<55:48>(v5558)
  t355 = extract<47:40>(v5558)
  t356 = extract<39:32>(v5558)
  t357 = extract<31:24>(v5558)
  t358 = extract<23:16>(v5558)
  t359 = extract<15:8>(v5558)
  t360 = extract<63:56>(v5710)
  t361 = extract<55:48>(v5710)
  t362 = extract<47:40>(v5710)
  t363 = extract<39:32>(v5710)
  t364 = extract<31:24>(v5710)
  t365 = extract<23:16>(v5710)
  t366 = extract<15:8>(v5710)
  t367 = ((((v4188 == 1) ? 0x1 : 0x0) & ((v4345 == 1) ? 0x1 : 0x0)) & ((v4273 == 1) ? 0x1 : 0x0))
  t368 = zext<?>(v5769)
  t369 = (v5770 | 0xd0369637)
  t370 = (v5773 & 0x1)
  t371 = extract<63:56>(v6359)
  t372 = extract<55:48>(v6359)
  t373 = extract<47:40>(v6359)
  t374 = extract<39:32>(v6359)
  t375 = extract<31:24>(v6359)
  t376 = extract<23:16>(v6359)
  t377 = extract<15:8>(v6359)
  t378 = extract<63:56>(v6363)
  t379 = extract<55:48>(v6363)
  t380 = extract<47:40>(v6363)
  t381 = extract<39:32>(v6363)
  t382 = extract<31:24>(v6363)
  t383 = extract<23:16>(v6363)
  t384 = extract<15:8>(v6363)
  t385 = extract<63:56>(v6379)
  t386 = extract<55:48>(v6379)
  t387 = extract<47:40>(v6379)
  t388 = extract<39:32>(v6379)
  t389 = extract<31:24>(v6379)
  t390 = extract<23:16>(v6379)
  t391 = extract<15:8>(v6379)
  t392 = extract<63:56>(v6337)
  t393 = extract<55:48>(v6337)
  t394 = extract<47:40>(v6337)
  t395 = extract<39:32>(v6337)
  t396 = extract<31:24>(v6337)
  t397 = extract<23:16>(v6337)
  t398 = extract<15:8>(v6337)
  t399 = extract<63:56>(v6371)
  t400 = extract<55:48>(v6371)
  t401 = extract<47:40>(v6371)
  t402 = extract<39:32>(v6371)
  t403 = extract<31:24>(v6371)
  t404 = extract<23:16>(v6371)
  t405 = extract<15:8>(v6371)
  t406 = extract<63:56>(v6497)
  t407 = extract<55:48>(v6497)
  t408 = extract<47:40>(v6497)
  t409 = extract<39:32>(v6497)
  t410 = extract<31:24>(v6497)
  t411 = extract<23:16>(v6497)
  t412 = extract<15:8>(v6497)
  t413 = extract<63:56>(v6561)
  t414 = extract<55:48>(v6561)
  t415 = extract<47:40>(v6561)
  t416 = extract<39:32>(v6561)
  t417 = extract<31:24>(v6561)
  t418 = extract<23:16>(v6561)
  t419 = extract<15:8>(v6561)
  t420 = (v6616 - v6737)
  t421 = extract<63:56>(v6547)
  t422 = extract<55:48>(v6547)
  t423 = extract<47:40>(v6547)
  t424 = extract<39:32>(v6547)
  t425 = extract<31:24>(v6547)
  t426 = extract<23:16>(v6547)
  t427 = extract<15:8>(v6547)
  t428 = extract<63:56>(v6716)
  t429 = extract<55:48>(v6716)
  t430 = extract<47:40>(v6716)
  t431 = extract<39:32>(v6716)
  t432 = extract<31:24>(v6716)
  t433 = extract<23:16>(v6716)
  t434 = extract<15:8>(v6716)
  t435 = extract<63:56>(v6761)
  t436 = extract<55:48>(v6761)
  t437 = extract<47:40>(v6761)
  t438 = extract<39:32>(v6761)
  t439 = extract<31:24>(v6761)
  t440 = extract<23:16>(v6761)
  t441 = extract<15:8>(v6761)
  t442 = extract<63:56>(v6495)
  t443 = extract<55:48>(v6495)
  t444 = extract<47:40>(v6495)
  t445 = extract<39:32>(v6495)
  t446 = extract<31:24>(v6495)
  t447 = extract<23:16>(v6495)
  t448 = extract<15:8>(v6495)
  t449 = extract<63:56>(v6902)
  t450 = extract<55:48>(v6902)
  t451 = extract<47:40>(v6902)
  t452 = extract<39:32>(v6902)
  t453 = extract<31:24>(v6902)
  t454 = extract<23:16>(v6902)
  t455 = extract<15:8>(v6902)
  t456 = extract<63:56>(v6904)
  t457 = extract<55:48>(v6904)
  t458 = extract<47:40>(v6904)
  t459 = extract<39:32>(v6904)
  t460 = extract<31:24>(v6904)
  t461 = extract<23:16>(v6904)
  t462 = extract<15:8>(v6904)
  t463 = (v7193 & v7178)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18013082a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180ec6ba2: mov rbp, rsp
    rbp = v2770;

    // 0x180ec6bac: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180ec6bb4: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180ec6bc0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x180ec6bf1: add rdi, rsi
    rdi = t1;

    // 0x180ec6bf4: add rdi, rax
    rdi = t2;

    // 0x180ec6c05: sub rdi, rax
    rdi = t3;

    // 0x180ec6c08: imul rdi, rdx
    rdi = v2868;

    // 0x180ec6c10: mov rbx, rdx
    rbx = v2826;

    // 0x180ec6c45: mov rdi, r8
    rdi = v2792;

    // 0x180ec6c48: mov rdx, r8
    rdx = v2792;

    // 0x180ec6c4b: xor rdx, rax
    rdx = v2949;

    // 0x180ec6c52: mov rcx, rdx
    rcx = v2962;

    // 0x180ec6c59: mov rsi, rdx
    rsi = v2962;

    // 0x180ec6c66: mov r8, rsi
    r8 = v2991;

    // 0x180ec6c73: mov rsi, rdi
    rsi = v2951;

    // 0x180ec6c76: mov r9, rdi
    r9 = v2951;

    // 0x180ec6c79: xor rsi, rdx
    rsi = v3000;

    // 0x180ec6c80: mov rcx, rsi
    rcx = v3013;

    // 0x180ec6c87: mov rdi, rsi
    rdi = v3013;

    // 0x180ec6cbd: mov rdi, r9
    rdi = v3004;

    // 0x180ec6cc0: mov r10, r9
    r10 = v3004;

    // 0x180ec6cc3: xor rdi, rdx
    rdi = v3082;

    // 0x180ec6cca: mov rcx, rdi
    rcx = v3095;

    // 0x180ec6cd1: mov r9, rdi
    r9 = v3095;

    // 0x180ec6d11: mov rdi, r10
    rdi = v3086;

    // 0x180ec6d14: xor rdi, rax
    rdi = v3198;

    // 0x180ec6d1b: mov rcx, rdi
    rcx = v3209;

    // 0x180ec6d22: mov r9, rdi
    r9 = v3209;

    // 0x180ec6d76: mov rax, r10
    rax = v3086;

    // 0x180ec6d79: mov r9, r10
    r9 = v3086;

    // 0x180ec6d7c: xor r9, rdi
    r9 = v3327;

    // 0x180ec6d83: mov rcx, r9
    rcx = v3340;

    // 0x180ec6d8a: mov rsi, r9
    rsi = v3340;

    // 0x180ec6da1: mov r14, rax
    r14 = v3329;

    // 0x180ec6da4: xor r14, r10
    r14 = v3376;

    // 0x180ec6dab: mov rcx, r14
    rcx = v3387;

    // 0x180ec6db2: mov r9, r14
    r9 = v3387;

    // 0x180ec6dd4: mov r10, rax
    r10 = v3329;

    // 0x180ec6dd7: mov r8, rax
    r8 = v3329;

    // 0x180ec6dda: xor r10, rdi
    r10 = v3438;

    // 0x180ec6de1: mov rcx, r10
    rcx = v3451;

    // 0x180ec6de8: mov r14, r10
    r14 = v3451;

    // 0x180ec6dff: mov r9, rax
    r9 = v3482;

    // 0x180ec6e37: mov rcx, r9
    rcx = v3489;

    // 0x180ec6e4b: mov r10, r8
    r10 = v3442;

    // 0x180ec6e4e: xor r10, r9
    r10 = v3582;

    // 0x180ec6e55: mov rcx, r10
    rcx = v3593;

    // 0x180ec6e5c: mov r14, r10
    r14 = v3593;

    // 0x180ec6ea8: mov r13, r15
    r13 = v2807;

    // 0x180ec6eb8: mov r9, r8
    r9 = v3442;

    // 0x180ec6ebb: xor r9, r10
    r9 = v3712;

    // 0x180ec6ec2: mov rcx, r9
    rcx = v3723;

    // 0x180ec6ec9: mov rdi, r9
    rdi = v3723;

    // 0x180ec6ee0: mov r15, r8
    r15 = v3442;

    // 0x180ec6ee3: xor r15, r14
    r15 = v3759;

    // 0x180ec6eea: mov rcx, r15
    rcx = v3770;

    // 0x180ec6ef1: mov r9, r15
    r9 = v3770;

    // 0x180ec6f13: mov r14, r8
    r14 = v3442;

    // 0x180ec6f1d: xor r14, r10
    r14 = v3821;

    // 0x180ec6f24: mov rcx, r14
    rcx = v3843;

    // 0x180ec6f2b: mov r15, r14
    r15 = v3843;

    // 0x180ec6f74: mov r15, r8
    r15 = v3442;

    // 0x180ec6f77: xor r15, r14
    r15 = v3937;

    // 0x180ec6f7e: mov rcx, r15
    rcx = v3948;

    // 0x180ec6f85: mov rsi, r12
    rsi = v2673;

    // 0x180ec6f8c: mov r12, r15
    r12 = v3948;

    // 0x180ec6fb6: mov rcx, qword ptr [rsi + 8]
    rcx = v2059;

    // 0x180ec6fc4: mov r12, rcx
    r12 = v4034;

    // 0x180ec6fc7: mov r8, rcx
    r8 = v4034;

    // 0x180ec6fca: xor r12, r15
    r12 = t4;

    // 0x180ec6fcd: imul r12, r15
    r12 = t5;

    // 0x180ec6fd1: mov rcx, r12
    rcx = v4049;

    // 0x180ec6fd4: shr rcx, 0x3c
    rcx = t6;

    // 0x180ec6fd8: mov r14, r12
    r14 = v4049;

    // 0x180ec6fdb: shr r14, 0x20
    r14 = t7;

    // 0x180ec6fdf: shr r14, cl
    r14 = t8;

    // 0x180ec6feb: xor r14, r12
    r14 = t9;

    // 0x180ec6fee: imul r14, r15
    r14 = t10;

    // 0x180ec6ffc: mov r12, r8
    r12 = v4040;

    // 0x180ec6fff: mov rdx, r8
    rdx = v4040;

    // 0x180ec7002: xor r12, r15
    r12 = t11;

    // 0x180ec7005: imul r12, r15
    r12 = t12;

    // 0x180ec7009: mov rcx, r12
    rcx = v4122;

    // 0x180ec700c: shr rcx, 0x3c
    rcx = t13;

    // 0x180ec7010: mov rdi, r12
    rdi = v4122;

    // 0x180ec7013: shr rdi, 0x20
    rdi = t14;

    // 0x180ec7017: shr rdi, cl
    rdi = t15;

    // 0x180ec701a: xor rdi, r12
    rdi = t16;

    // 0x180ec701d: imul rdi, r15
    rdi = t17;

    // 0x180ec7021: mov rsi, rbx
    rsi = v2891;

    // 0x180ec702a: xor r14, rdi
    r14 = t18;

    // 0x180ec703a: sete r8b
    r8 = t19;

    // 0x180ec704c: mov r12, rdx
    r12 = v4113;

    // 0x180ec7056: xor r12, r14
    r12 = t20;

    // 0x180ec7059: imul r12, r14
    r12 = t21;

    // 0x180ec705d: mov rcx, r12
    rcx = v4218;

    // 0x180ec7060: shr rcx, 0x3c
    rcx = t22;

    // 0x180ec7064: mov r13, r12
    r13 = v4218;

    // 0x180ec7067: shr r13, 0x20
    r13 = t23;

    // 0x180ec706b: shr r13, cl
    r13 = t24;

    // 0x180ec706e: xor r13, r12
    r13 = t25;

    // 0x180ec7071: imul r13, r14
    r13 = t26;

    // 0x180ec7075: xor r13, rdi
    r13 = t27;

    // 0x180ec7085: sete bl
    rbx = t28;

    // 0x180ec7095: xor rdx, r14
    rdx = t29;

    // 0x180ec7098: imul rdx, r14
    rdx = t30;

    // 0x180ec709c: mov rcx, rdx
    rcx = v4290;

    // 0x180ec709f: shr rcx, 0x3c
    rcx = t31;

    // 0x180ec70a3: mov r13, rdx
    r13 = v4290;

    // 0x180ec70a6: shr r13, 0x20
    r13 = t32;

    // 0x180ec70aa: shr r13, cl
    r13 = t33;

    // 0x180ec70ad: xor r13, rdx
    r13 = t34;

    // 0x180ec70b0: imul r13, r14
    r13 = t35;

    // 0x180ec70b4: xor r13, rdi
    r13 = t36;

    // 0x180ec70cc: sete r10b
    r10 = t37;

    // 0x180ec70d4: or rax, rcx
    rax = v3553;

    // 0x180ec70e1: or r11, qword ptr [rbp - 0x10]
    r11 = v4384;

    // 0x180ec70e9: and bl, r8b
    rbx = t38;

    // 0x180ec70ec: and bl, r10b
    rbx = t39;

    // 0x180ec70ef: movzx eax, bl
    rax = t40;

    // 0x180ec70f2: and eax, esi
    rax = t41;

    // 0x180ec70f8: mov r8, rsi
    r8 = v4162;

    // 0x180ec710a: or rax, rcx
    rax = t42;

    // 0x180ec7114: mov r12, qword ptr [rbp - 0x80]
    r12 = v4080;

    // 0x180ec7118: or r11, r12
    r11 = v4398;

    // 0x180ec711b: or r11, rax
    r11 = t43;

    // 0x180ec711e: or r11, qword ptr [rbp - 0x30]
    r11 = v4495;

    // 0x180ec712c: imul rax, r11
    rax = t44;

    // 0x180ec713a: add rcx, rax
    rcx = t45;

    // 0x180ec714a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2673;

    // 0x180ec7167: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3290;

    // 0x180ec716f: add rax, qword ptr [rsi + 0x50]
    rax = v2234;

    // 0x180ec717a: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x180ec7181: mov rax, qword ptr [rsi + 0x38]
    rax = v2050;

    // 0x180ec718c: mov rax, qword ptr [rsi + 0x78]
    rax = v2048;

    // 0x180ec7197: mov rax, qword ptr [rsi + 0x80]
    rax = v2049;

    // 0x180ec71a5: mov rax, qword ptr [rsi + 0xc8]
    rax = v2051;

    // 0x180ec71d6: mov rax, qword ptr [rbp - 0x28]
    rax = v2876;

    // 0x180ec71e9: mov r10, qword ptr [rbp - 0x38]
    r10 = v3708;

    // 0x180ec71f0: mov rax, qword ptr [rbp - 0x68]
    rax = v2794;

    // 0x180ec71f4: sub rax, r11
    rax = t46;

    // 0x180ec71f7: add rax, rcx
    rax = t47;

    // 0x180ec7204: mov r15, qword ptr [rbp - 0x98]
    r15 = v3442;

    // 0x180ec720b: mov r13, r15
    r13 = v4720;

    // 0x180ec720e: xor r13, rbx
    r13 = v4718;

    // 0x180ec7215: mov rcx, r13
    rcx = v4731;

    // 0x180ec721c: mov rsi, r13
    rsi = v4731;

    // 0x180ec7230: add r14, rax
    r14 = t48;

    // 0x180ec7242: imul r14, r8
    r14 = v4762;

    // 0x180ec728c: mov r8, r15
    r8 = v4720;

    // 0x180ec728f: xor r8, rdx
    r8 = v4850;

    // 0x180ec7296: mov rcx, r8
    rcx = v4861;

    // 0x180ec729d: mov r10, r8
    r10 = v4861;

    // 0x180ec72c3: sub r13, rax
    r13 = v4919;

    // 0x180ec72c6: imul r13, qword ptr [rbp - 0x60]
    r13 = v4921;

    // 0x180ec72cb: add r13, rax
    r13 = v4929;

    // 0x180ec72ce: mov rax, r10
    rax = v4912;

    // 0x180ec72f0: mov rdx, r15
    rdx = v4720;

    // 0x180ec72f3: xor rdx, rax
    rdx = v4965;

    // 0x180ec72fa: mov rcx, rdx
    rcx = v4976;

    // 0x180ec7301: mov r14, rdx
    r14 = v4976;

    // 0x180ec730b: add r11, r13
    r11 = v4933;

    // 0x180ec7325: mov r15, qword ptr [rbp - 0x40]
    r15 = v4347;

    // 0x180ec7329: imul r9, r15
    r9 = v5033;

    // 0x180ec733d: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v4113;

    // 0x180ec7344: xor rsi, rdx
    rsi = t49;

    // 0x180ec7347: imul rsi, rdx
    rsi = t50;

    // 0x180ec734b: mov rcx, rsi
    rcx = v5074;

    // 0x180ec734e: shr rcx, 0x3c
    rcx = t51;

    // 0x180ec7352: mov rax, rsi
    rax = v5074;

    // 0x180ec7355: shr rax, 0x20
    rax = t52;

    // 0x180ec7359: shr rax, cl
    rax = t53;

    // 0x180ec7369: xor rax, rsi
    rax = t54;

    // 0x180ec736c: imul rax, rdx
    rax = t55;

    // 0x180ec7370: xor rax, rdi
    rax = t56;

    // 0x180ec7373: mov r14, r12
    r14 = v4486;

    // 0x180ec737a: lea rdx, [r9 + rcx]
    rdx = v5043;

    // 0x180ec7381: sub rax, r11
    rax = t57;

    // 0x180ec7384: sub rax, r9
    rax = t58;

    // 0x180ec7387: sub rax, rcx
    rax = v5155;

    // 0x180ec7397: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5173;

    // 0x180ec739c: sub rax, rcx
    rax = t59;

    // 0x180ec73a9: add rdi, rax
    rdi = t60;

    // 0x180ec73c0: imul rdi, qword ptr [rbp - 0x18]
    rdi = t61;

    // 0x180ec73c5: add r13, rdi
    r13 = t62;

    // 0x180ec73c8: mov rax, qword ptr [rbp - 0x110]
    rax = v2847;

    // 0x180ec73cf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4588;

    // 0x180ec73d6: sub rax, rcx
    rax = t63;

    // 0x180ec73d9: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4468;

    // 0x180ec73e0: imul rax, rsi
    rax = t64;

    // 0x180ec73e4: add rax, rcx
    rax = t65;

    // 0x180ec73e7: mov r9, rax
    r9 = v5259;

    // 0x180ec73f4: mov r11, qword ptr [rbp - 0x38]
    r11 = v3708;

    // 0x180ec73fb: mov rax, qword ptr [rbp - 0x90]
    rax = v4601;

    // 0x180ec7402: sub rax, rdx
    rax = t66;

    // 0x180ec740f: add rdi, rax
    rdi = t67;

    // 0x180ec7412: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3649;

    // 0x180ec7425: mov r8, r12
    r8 = v4486;

    // 0x180ec7428: or r8, r15
    r8 = v5041;

    // 0x180ec7439: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x180ec7446: setne r9b
    r9 = t68;

    // 0x180ec744a: or r9b, r15b
    r9 = t68;

    // 0x180ec744d: and r9b, al
    r9 = t69;

    // 0x180ec7454: or rax, r8
    rax = v5315;

    // 0x180ec7457: imul rdi, rax
    rdi = v5292;

    // 0x180ec745e: sub rbx, rdi
    rbx = t70;

    // 0x180ec746b: add r8, rbx
    r8 = t71;

    // 0x180ec746e: add rdi, rdx
    rdi = t72;

    // 0x180ec747b: add rdx, rdi
    rdx = t73;

    // 0x180ec747e: mov rbx, rsi
    rbx = v5253;

    // 0x180ec7481: imul r8, rsi
    r8 = t74;

    // 0x180ec7485: add rdx, r8
    rdx = t75;

    // 0x180ec749a: add rdx, qword ptr [rbp - 0x68]
    rdx = t76;

    // 0x180ec749e: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4614;

    // 0x180ec74a5: sub rcx, rdx
    rcx = t77;

    // 0x180ec74b2: add rdi, rcx
    rdi = t78;

    // 0x180ec74b5: imul rdi, rax
    rdi = v5489;

    // 0x180ec74c6: sub rax, rdx
    rax = t79;

    // 0x180ec74c9: sub rax, rdi
    rax = t80;

    // 0x180ec74d6: add r8, rax
    r8 = t81;

    // 0x180ec74d9: add rdi, rdx
    rdi = t82;

    // 0x180ec74e6: add rax, rdi
    rax = t83;

    // 0x180ec74e9: imul r8, rsi
    r8 = t84;

    // 0x180ec74ed: add rax, r8
    rax = t85;

    // 0x180ec7502: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4627;

    // 0x180ec7509: imul rax, rsi
    rax = t86;

    // 0x180ec750d: mov r15, qword ptr [rbp - 0x58]
    r15 = v3290;

    // 0x180ec7511: mov rdi, r15
    rdi = v5585;

    // 0x180ec7526: add rdx, rax
    rdx = v5581;

    // 0x180ec7545: imul r8, rsi
    r8 = t87;

    // 0x180ec7549: add r8, rax
    r8 = v5617;

    // 0x180ec754c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4366;

    // 0x180ec7553: or rcx, r14
    rcx = v5629;

    // 0x180ec7556: mov r9, qword ptr [rbp - 0x30]
    r9 = v3673;

    // 0x180ec755a: or rcx, r9
    rcx = v5631;

    // 0x180ec755d: imul rcx, r8
    rcx = v5621;

    // 0x180ec7561: imul rsi, rdi
    rsi = t88;

    // 0x180ec7572: add rdi, rsi
    rdi = t89;

    // 0x180ec7575: add rdi, rax
    rdi = v5664;

    // 0x180ec7578: add rdx, rcx
    rdx = t90;

    // 0x180ec757b: sub rdi, rcx
    rdi = t91;

    // 0x180ec7588: add rax, rdi
    rax = t92;

    // 0x180ec758b: imul rax, rbx
    rax = t93;

    // 0x180ec758f: add rax, rdx
    rax = t94;

    // 0x180ec759a: mov rdx, qword ptr [rbp - 0x78]
    rdx = v2911;

    // 0x180ec759e: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4653;

    // 0x180ec75a5: sub rdx, r8
    rdx = v5729;

    // 0x180ec75a8: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2930;

    // 0x180ec75ac: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4640;

    // 0x180ec75b3: sbb rdi, rcx
    rdi = v5741;

    // 0x180ec75b6: mov al, byte ptr [rbp - 2]
    rax = t95;

    // 0x180ec75b9: and al, byte ptr [rbp - 1]
    rax = t96;

    // 0x180ec75bc: and al, byte ptr [rbp - 3]
    rax = t97;

    // 0x180ec75bf: movzx eax, al
    rax = t98;

    // 0x180ec75c2: or eax, r11d
    rax = t99;

    // 0x180ec75c5: and eax, dword ptr [rbp - 0xc8]
    rax = t100;

    // 0x180ec75d3: add rdx, r8
    rdx = v5731;

    // 0x180ec75e9: mov rax, qword ptr [rbp - 0xe8]
    rax = v4533;

    // 0x180ec75f8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4575;

    // 0x180ec75fc: mov rdx, rcx
    rdx = v5848;

    // 0x180ec760f: mov rbx, rcx
    rbx = v5848;

    // 0x180ec7616: mov rdi, rdx
    rdi = v5852;

    // 0x180ec7619: sub rdi, rax
    rdi = v5876;

    // 0x180ec762d: mov r11, r9
    r11 = v5638;

    // 0x180ec7630: sub rdi, r8
    rdi = v5878;

    // 0x180ec7640: add rax, rcx
    rax = v5848;

    // 0x180ec7643: add rax, r8
    rax = v5920;

    // 0x180ec7653: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4347;

    // 0x180ec7657: imul r9, rcx
    r9 = v5912;

    // 0x180ec7666: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4781;

    // 0x180ec767e: sub rdx, rax
    rdx = v5973;

    // 0x180ec768e: mov rdx, rsi
    rdx = v5971;

    // 0x180ec7694: add rdx, rax
    rdx = v6015;

    // 0x180ec76a4: imul rdi, rcx
    rdi = v6005;

    // 0x180ec76d0: imul rax, rcx
    rax = v6066;

    // 0x180ec76f7: add rax, rdx
    rax = v6121;

    // 0x180ec76fa: imul rax, qword ptr [rbp - 0x60]
    rax = v6123;

    // 0x180ec7713: sub rdx, rsi
    rdx = v6135;

    // 0x180ec7723: imul rdi, rcx
    rdi = v6167;

    // 0x180ec773b: sub rdx, r8
    rdx = v6179;

    // 0x180ec774b: imul r9, qword ptr [rbp - 0x10]
    r9 = v6211;

    // 0x180ec7760: imul r10, qword ptr [rbp - 0x18]
    r10 = t101;

    // 0x180ec776c: add rax, rsi
    rax = v6245;

    // 0x180ec7772: add rax, r8
    rax = v6261;

    // 0x180ec7778: add rax, r10
    rax = t102;

    // 0x180ec7785: add rdx, rax
    rdx = t103;

    // 0x180ec7788: add rdx, r13
    rdx = t104;

    // 0x180ec7792: pop rbp
    rbp = v2057;

    // 0x1803bcafd: mov rsp, r12
    rsp = v5338;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5267;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5441;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5558;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v5710;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v5835;

    // 0x180076e87: mov rbx, r9
    rbx = v6365;

    // 0x180076e8a: mov rsi, r8
    rsi = v6343;

    // 0x180076e8d: mov rdi, rdx
    rdi = v6353;

    // 0x180076e90: mov rax, rcx
    rax = v6351;

    // 0x180076e9d: mov r8, r9
    r8 = v6365;

    // 0x180076ea0: imul r8, rdx
    r8 = t105;

    // 0x180076ea4: mov r12, r8
    r12 = v6507;

    // 0x180076ea7: shr r12, 0x20
    r12 = t106;

    // 0x180076eab: mov rcx, r8
    rcx = v6507;

    // 0x180076eae: shr rcx, 0x3c
    rcx = t107;

    // 0x180076eb2: shr r12, cl
    r12 = t108;

    // 0x180076eb5: xor r12, r8
    r12 = t109;

    // 0x180076eb8: imul r12, rdx
    r12 = t110;

    // 0x180076ebc: xor r12, r9
    r12 = t111;

    // 0x180076ebf: shl rax, 0x2b
    rax = t112;

    // 0x180076ec3: or rdi, rax
    rdi = t113;

    // 0x180076eca: sub r14, qword ptr [rsi]
    r14 = v6568;

    // 0x180076ed7: imul rax, r12
    rax = t114;

    // 0x180076ee5: xor rcx, r9
    rcx = t115;

    // 0x180076ee8: xor rcx, rax
    rcx = t116;

    // 0x180076ef5: imul rax, r12
    rax = t117;

    // 0x180076f00: sub r8, rax
    r8 = t118;

    // 0x180076f03: mov rdx, rdi
    rdx = v6561;

    // 0x180005711: mov rax, rcx
    rax = v6593;

    // 0x18000571e: mov rsi, rcx
    rsi = v6593;

    // 0x180005721: imul rsi, r8
    rsi = t119;

    // 0x180005725: mov r9, rsi
    r9 = v6668;

    // 0x180005728: shr r9, 0x20
    r9 = t120;

    // 0x18000572c: mov rcx, rsi
    rcx = v6668;

    // 0x18000572f: shr rcx, 0x3c
    rcx = t121;

    // 0x180005733: shr r9, cl
    r9 = t122;

    // 0x18000573f: xor rsi, r9
    rsi = t123;

    // 0x180005742: imul rsi, r8
    rsi = t124;

    // 0x180005746: xor rsi, rax
    rsi = t125;

    // 0x180005771: imul r10, rsi
    r10 = t126;

    // 0x18000577f: xor r11, r10
    r11 = t127;

    // 0x180005791: imul r10, rsi
    r10 = t128;

    // 0x18000579f: xor rdi, r10
    rdi = t129;

    // 0x1800057a2: add rdx, rdi
    rdx = t130;

    // 0x1800057a5: imul r8, rsi
    r8 = t131;

    // 0x1800057a9: xor rax, r9
    rax = t132;

    // 0x1800057ac: xor rax, r8
    rax = t133;

    // 0x1800057af: imul rcx, rsi
    rcx = t134;

    // 0x1800057ba: sub r8, rcx
    r8 = t135;

    // 0x1800057bd: mov rcx, rax
    rcx = v6787;

    // 0x180185a9d: mov rsi, rdx
    rsi = v6768;

    // 0x180185aa0: mov rbx, rcx
    rbx = v6808;

    // 0x180185aad: mov rdx, rcx
    rdx = v6808;

    // 0x180185ab0: imul rdx, rax
    rdx = t136;

    // 0x180185ab4: mov r15, rdx
    r15 = v6910;

    // 0x180185ab7: shr r15, 0x20
    r15 = t137;

    // 0x180185abb: mov rcx, rdx
    rcx = v6910;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t138;

    // 0x180185ac2: shr r15, cl
    r15 = t139;

    // 0x180185ac5: xor r15, rdx
    r15 = t140;

    // 0x180185ac8: imul r15, rax
    r15 = t141;

    // 0x180185acc: xor r15, rbx
    r15 = t142;

    // 0x180185ad9: imul rax, r15
    rax = t143;

    // 0x180185ae4: neg rax
    rax = t144;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t145;

    // 0x180185b00: neg rax
    rax = t146;

    // 0x180185b11: imul rax, r15
    rax = t147;

    // 0x180185b1c: neg rax
    rax = t148;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t149;

    // 0x180185b38: neg rax
    rax = t150;

    // 0x180185b49: imul rax, r15
    rax = t151;

    // 0x180185b57: xor r8, rbx
    r8 = t152;

    // 0x180185b5a: xor r8, rax
    r8 = t153;

    // 0x180185b67: imul rax, r15
    rax = t154;

    // 0x180185b72: sub r9, rax
    r9 = t155;

    // 0x18000fb78: push rbx
    rsp = 0x7fff001feed0;

    // 0x18000fb79: mov r11, rdx
    r11 = v7027;

    // 0x18000fb7c: mov r9, rcx
    r9 = v6991;

    // 0x18000fb89: mov rdx, r8
    rdx = v7044;

    // 0x18000fb8c: imul rdx, rax
    rdx = t156;

    // 0x18000fb90: mov r10, rdx
    r10 = v7123;

    // 0x18000fb93: shr r10, 0x20
    r10 = t157;

    // 0x18000fb97: mov rcx, rdx
    rcx = v7123;

    // 0x18000fb9a: shr rcx, 0x3c
    rcx = t158;

    // 0x18000fb9e: shr r10, cl
    r10 = t159;

    // 0x18000fba1: xor r10, rdx
    r10 = t160;

    // 0x18000fba4: imul r10, rax
    r10 = t161;

    // 0x18000fba8: xor r10, r8
    r10 = t162;

    // 0x18000fbb5: imul rax, r10
    rax = t163;

    // 0x18000fbc3: xor rcx, rax
    rcx = t164;

    // 0x18000fbd0: imul rax, r10
    rax = t165;

    // 0x18000fbde: xor r8, rax
    r8 = t166;

    // 0x18000fbeb: imul rax, r10
    rax = t167;

    // 0x18000fbf9: xor rsi, rax
    rsi = t168;

    // 0x18000fbfc: mov r10, rcx
    r10 = v7178;

    // 0x18000fc04: mov rax, r10
    rax = v7215;

    // 0x18000fc0a: div r11
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t169;
    *(uint8_t*)0x7fff001fee4e = t170;
    *(uint8_t*)0x7fff001fee4d = t171;
    *(uint8_t*)0x7fff001fee4c = t172;
    *(uint8_t*)0x7fff001fee4b = t173;
    *(uint8_t*)0x7fff001fee4a = t174;
    *(uint8_t*)0x7fff001fee49 = t175;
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
    *(uint8_t*)0x7fff001fee7f = t176;
    *(uint8_t*)0x7fff001fee7e = t177;
    *(uint8_t*)0x7fff001fee7d = t178;
    *(uint8_t*)0x7fff001fee7c = t179;
    *(uint8_t*)0x7fff001fee7b = t180;
    *(uint8_t*)0x7fff001fee7a = t181;
    *(uint8_t*)0x7fff001fee79 = t182;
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
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001feebf = t190;
    *(uint8_t*)0x7fff001feebe = t191;
    *(uint8_t*)0x7fff001feebd = t192;
    *(uint8_t*)0x7fff001feebc = t193;
    *(uint8_t*)0x7fff001feebb = t194;
    *(uint8_t*)0x7fff001feeba = t195;
    *(uint8_t*)0x7fff001feeb9 = t196;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t197;
    *(uint8_t*)0x7fff001feec6 = t198;
    *(uint8_t*)0x7fff001feec5 = t199;
    *(uint8_t*)0x7fff001feec4 = t200;
    *(uint8_t*)0x7fff001feec3 = t201;
    *(uint8_t*)0x7fff001feec2 = t202;
    *(uint8_t*)0x7fff001feec1 = t203;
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
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t204;
    *(uint8_t*)0x7fff001feee6 = t205;
    *(uint8_t*)0x7fff001feee5 = t206;
    *(uint8_t*)0x7fff001feee4 = t207;
    *(uint8_t*)0x7fff001feee3 = t208;
    *(uint8_t*)0x7fff001feee2 = t209;
    *(uint8_t*)0x7fff001feee1 = t210;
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
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t211;
    *(uint8_t*)0x7fff001feefe = t212;
    *(uint8_t*)0x7fff001feefd = t213;
    *(uint8_t*)0x7fff001feefc = t214;
    *(uint8_t*)0x7fff001feefb = t215;
    *(uint8_t*)0x7fff001feefa = t216;
    *(uint8_t*)0x7fff001feef9 = t217;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t218;
    *(uint8_t*)0x7fff001fef0e = t219;
    *(uint8_t*)0x7fff001fef0d = t220;
    *(uint8_t*)0x7fff001fef0c = t221;
    *(uint8_t*)0x7fff001fef0b = t222;
    *(uint8_t*)0x7fff001fef0a = t223;
    *(uint8_t*)0x7fff001fef09 = t224;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t225;
    *(uint8_t*)0x7fff001fef36 = t226;
    *(uint8_t*)0x7fff001fef35 = t227;
    *(uint8_t*)0x7fff001fef34 = t228;
    *(uint8_t*)0x7fff001fef33 = t229;
    *(uint8_t*)0x7fff001fef32 = t230;
    *(uint8_t*)0x7fff001fef31 = t231;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t232;
    *(uint8_t*)0x7fff001fef66 = t233;
    *(uint8_t*)0x7fff001fef65 = t234;
    *(uint8_t*)0x7fff001fef64 = t235;
    *(uint8_t*)0x7fff001fef63 = t236;
    *(uint8_t*)0x7fff001fef62 = t237;
    *(uint8_t*)0x7fff001fef61 = t238;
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
    *(uint8_t*)0x7fff001fef7f = t239;
    *(uint8_t*)0x7fff001fef7e = t240;
    *(uint8_t*)0x7fff001fef7d = t241;
    *(uint8_t*)0x7fff001fef7c = t242;
    *(uint8_t*)0x7fff001fef7b = t243;
    *(uint8_t*)0x7fff001fef7a = t244;
    *(uint8_t*)0x7fff001fef79 = t245;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t246;
    *(uint8_t*)0x7fff001fefbe = t247;
    *(uint8_t*)0x7fff001fefbd = t248;
    *(uint8_t*)0x7fff001fefbc = t249;
    *(uint8_t*)0x7fff001fefbb = t250;
    *(uint8_t*)0x7fff001fefba = t251;
    *(uint8_t*)0x7fff001fefb9 = t252;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f1a06: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18013083b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18013084c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180ec6ba1: push rbp
    *(uint8_t*)0x7fff001fee37 = t246;
    *(uint8_t*)0x7fff001fee36 = t247;
    *(uint8_t*)0x7fff001fee35 = t248;
    *(uint8_t*)0x7fff001fee34 = t249;
    *(uint8_t*)0x7fff001fee33 = t250;
    *(uint8_t*)0x7fff001fee32 = t251;
    *(uint8_t*)0x7fff001fee31 = t252;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180ec6bbc: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t253;
    *(uint8_t*)0x7fff001fedce = t254;
    *(uint8_t*)0x7fff001fedcd = t255;
    *(uint8_t*)0x7fff001fedcc = t256;
    *(uint8_t*)0x7fff001fedcb = t257;
    *(uint8_t*)0x7fff001fedca = t258;
    *(uint8_t*)0x7fff001fedc9 = t259;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x180ec6bd4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1e18381c6c8f6d0e;

    // 0x180ec6bf7: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t260;
    *(uint8_t*)0x7fff001fed26 = t261;
    *(uint8_t*)0x7fff001fed25 = t262;
    *(uint8_t*)0x7fff001fed24 = t263;
    *(uint8_t*)0x7fff001fed23 = t264;
    *(uint8_t*)0x7fff001fed22 = t265;
    *(uint8_t*)0x7fff001fed21 = t266;
    *(uint64_t*)0x7fff001fed20 = v2847;

    // 0x180ec6c0c: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t267;
    *(uint8_t*)0x7fff001fee0e = t268;
    *(uint8_t*)0x7fff001fee0d = t269;
    *(uint8_t*)0x7fff001fee0c = t270;
    *(uint8_t*)0x7fff001fee0b = t271;
    *(uint8_t*)0x7fff001fee0a = t272;
    *(uint8_t*)0x7fff001fee09 = t273;
    *(uint64_t*)0x7fff001fee08 = v2876;

    // 0x180ec6c2f: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2911;

    // 0x180ec6c37: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2930;

    // 0x180ec6ce5: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x41;
    *(uint8_t*)0x7fff001fee16 = 0xbc;
    *(uint8_t*)0x7fff001fee15 = 0xd4;
    *(uint8_t*)0x7fff001fee14 = 0xa6;
    *(uint8_t*)0x7fff001fee13 = 0x5b;
    *(uint8_t*)0x7fff001fee12 = 0xa0;
    *(uint8_t*)0x7fff001fee11 = 0xa6;
    *(uint64_t*)0x7fff001fee10 = v3042;

    // 0x180ec6cfb: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3169;

    // 0x180ec6d42: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x97406d6eafc52a55;

    // 0x180ec6d48: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3273;

    // 0x180ec6d56: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3290;

    // 0x180ec6d66: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x80de226e3a8cb652;

    // 0x180ec6e02: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x1;
    *(uint8_t*)0x7fff001fed36 = 0x80;
    *(uint8_t*)0x7fff001fed35 = 0x46;
    *(uint8_t*)0x7fff001fed34 = 0xe;
    *(uint8_t*)0x7fff001fed33 = 0x1e;
    *(uint8_t*)0x7fff001fed32 = 0x4a;
    *(uint8_t*)0x7fff001fed31 = 0xec;
    *(uint64_t*)0x7fff001fed30 = v3482;

    // 0x180ec6e13: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x1c;
    *(uint8_t*)0x7fff001fed86 = 0xff;
    *(uint8_t*)0x7fff001fed85 = 0x5a;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0xf7;
    *(uint8_t*)0x7fff001fed82 = 0x8b;
    *(uint8_t*)0x7fff001fed81 = 0x68;
    *(uint64_t*)0x7fff001fed80 = v3416;

    // 0x180ec6e27: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x44;
    *(uint8_t*)0x7fff001fed2e = 0xd9;
    *(uint8_t*)0x7fff001fed2d = 0x86;
    *(uint8_t*)0x7fff001fed2c = 0x38;
    *(uint8_t*)0x7fff001fed2b = 0x12;
    *(uint8_t*)0x7fff001fed2a = 0xfe;
    *(uint8_t*)0x7fff001fed29 = 0xc0;
    *(uint64_t*)0x7fff001fed28 = v3533;

    // 0x180ec6e33: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3553;

    // 0x180ec6e80: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc3;
    *(uint8_t*)0x7fff001fed3e = 0xa;
    *(uint8_t*)0x7fff001fed3d = 0x47;
    *(uint8_t*)0x7fff001fed3c = 0xae;
    *(uint8_t*)0x7fff001fed3b = 0x1;
    *(uint8_t*)0x7fff001fed3a = 0xd4;
    *(uint8_t*)0x7fff001fed39 = 0xfc;
    *(uint64_t*)0x7fff001fed38 = v3649;

    // 0x180ec6e95: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3673;

    // 0x180ec6ea5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3a9e259e25232986;

    // 0x180ec6f16: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3442;

    // 0x180ec6f5c: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xf5;
    *(uint8_t*)0x7fff001fedfe = 0x1d;
    *(uint8_t*)0x7fff001fedfd = 0x67;
    *(uint8_t*)0x7fff001fedfc = 0x6;
    *(uint8_t*)0x7fff001fedfb = 0xd0;
    *(uint8_t*)0x7fff001fedfa = 0x36;
    *(uint8_t*)0x7fff001fedf9 = 0x96;
    *(uint64_t*)0x7fff001fedf8 = v3708;

    // 0x180ec6f88: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x180ec6faf: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x772e5868d40a9b1a;

    // 0x180ec6fe7: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4080;

    // 0x180ec7037: cmp r14, rcx
    *(bytes<0>*)<sym> = t274;

    // 0x180ec703e: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t275;
    *(uint8_t*)0x7fff001fee2e = t275;

    // 0x180ec704f: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t276;
    *(uint8_t*)0x7fff001fed8e = t277;
    *(uint8_t*)0x7fff001fed8d = t278;
    *(uint8_t*)0x7fff001fed8c = t279;
    *(uint8_t*)0x7fff001fed8b = t280;
    *(uint8_t*)0x7fff001fed8a = t281;
    *(uint8_t*)0x7fff001fed89 = t282;
    *(uint64_t*)0x7fff001fed88 = v4113;

    // 0x180ec7082: cmp r13, rcx
    *(bytes<0>*)<sym> = t283;

    // 0x180ec7088: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t284;
    *(uint8_t*)0x7fff001fee2d = t284;

    // 0x180ec70c1: cmp r13, rcx
    *(bytes<0>*)<sym> = t285;

    // 0x180ec70c8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4347;

    // 0x180ec70d0: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t286;
    *(uint8_t*)0x7fff001fee2f = t286;

    // 0x180ec70d7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4366;

    // 0x180ec70ef: movzx eax, bl
    *(bytes<0>*)<sym> = t287;
    *(bytes<0>*)<sym> = t288;

    // 0x180ec70f2: and eax, esi
    *(bytes<0>*)<sym> = t289;

    // 0x180ec70f4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t290;
    *(uint8_t*)0x7fff001fee1e = t291;
    *(uint8_t*)0x7fff001fee1d = t292;
    *(uint8_t*)0x7fff001fee1c = t293;
    *(uint8_t*)0x7fff001fee1b = t294;
    *(uint8_t*)0x7fff001fee1a = t295;
    *(uint8_t*)0x7fff001fee19 = t296;
    *(uint64_t*)0x7fff001fee18 = v4424;

    // 0x180ec70fb: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4162;

    // 0x180ec7106: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4455;

    // 0x180ec710d: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t297;
    *(uint8_t*)0x7fff001fed96 = t298;
    *(uint8_t*)0x7fff001fed95 = t299;
    *(uint8_t*)0x7fff001fed94 = t300;
    *(uint8_t*)0x7fff001fed93 = t301;
    *(uint8_t*)0x7fff001fed92 = t302;
    *(uint8_t*)0x7fff001fed91 = t303;
    *(uint64_t*)0x7fff001fed90 = v4468;

    // 0x180ec7156: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4533;

    // 0x180ec7173: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v4556;

    // 0x180ec717d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x5b;
    *(uint8_t*)0x7fff001fede6 = 0xb;
    *(uint8_t*)0x7fff001fede5 = 0xfa;
    *(uint8_t*)0x7fff001fede4 = 0xcc;
    *(uint8_t*)0x7fff001fede3 = 0x49;
    *(uint8_t*)0x7fff001fede2 = 0x8f;
    *(uint8_t*)0x7fff001fede1 = 0xc4;
    *(uint64_t*)0x7fff001fede0 = v4575;

    // 0x180ec7185: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t304;
    *(uint8_t*)0x7fff001fedae = t305;
    *(uint8_t*)0x7fff001fedad = t306;
    *(uint8_t*)0x7fff001fedac = t307;
    *(uint8_t*)0x7fff001fedab = t308;
    *(uint8_t*)0x7fff001fedaa = t309;
    *(uint8_t*)0x7fff001feda9 = t310;
    *(uint64_t*)0x7fff001feda8 = v4588;

    // 0x180ec7190: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t311;
    *(uint8_t*)0x7fff001feda6 = t312;
    *(uint8_t*)0x7fff001feda5 = t313;
    *(uint8_t*)0x7fff001feda4 = t314;
    *(uint8_t*)0x7fff001feda3 = t315;
    *(uint8_t*)0x7fff001feda2 = t316;
    *(uint8_t*)0x7fff001feda1 = t317;
    *(uint64_t*)0x7fff001feda0 = v4601;

    // 0x180ec719e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t318;
    *(uint8_t*)0x7fff001fed7e = t319;
    *(uint8_t*)0x7fff001fed7d = t320;
    *(uint8_t*)0x7fff001fed7c = t321;
    *(uint8_t*)0x7fff001fed7b = t322;
    *(uint8_t*)0x7fff001fed7a = t323;
    *(uint8_t*)0x7fff001fed79 = t324;
    *(uint64_t*)0x7fff001fed78 = v4614;

    // 0x180ec71ac: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t325;
    *(uint8_t*)0x7fff001fed76 = t326;
    *(uint8_t*)0x7fff001fed75 = t327;
    *(uint8_t*)0x7fff001fed74 = t328;
    *(uint8_t*)0x7fff001fed73 = t329;
    *(uint8_t*)0x7fff001fed72 = t330;
    *(uint8_t*)0x7fff001fed71 = t331;
    *(uint64_t*)0x7fff001fed70 = v4627;

    // 0x180ec71ba: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4640;

    // 0x180ec71c8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4653;

    // 0x180ec71da: movups xmmword ptr [rax + r11], xmm0
    *(uint8_t*)0x10f = 0x0;
    *(uint8_t*)0x10e = 0x0;
    *(uint8_t*)0x10d = 0x0;
    *(uint8_t*)0x10c = 0x0;
    *(uint8_t*)0x10b = 0x0;
    *(uint8_t*)0x10a = 0x0;
    *(uint8_t*)0x109 = 0x0;
    *(uint8_t*)0x108 = 0x0;
    *(uint8_t*)0x107 = 0x0;
    *(uint8_t*)0x106 = 0x0;
    *(uint8_t*)0x105 = 0x0;
    *(uint8_t*)0x104 = 0x0;
    *(uint8_t*)0x103 = 0x0;
    *(uint8_t*)0x102 = 0x0;
    *(uint8_t*)0x101 = 0x0;
    *(uint128_t*)0x100 = 0x0;

    // 0x180ec723e: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0xd2;
    *(uint8_t*)0x7fff001fee0e = 0xd6;
    *(uint8_t*)0x7fff001fee0d = 0xb;
    *(uint8_t*)0x7fff001fee0c = 0x4f;
    *(uint8_t*)0x7fff001fee0b = 0x6b;
    *(uint8_t*)0x7fff001fee0a = 0x38;
    *(uint8_t*)0x7fff001fee09 = 0xe3;
    *(uint64_t*)0x7fff001fee08 = v4781;

    // 0x180ec727b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x80de226e3a8cb651;

    // 0x180ec72a7: mov qword ptr [r14 + r11], r13
    *(uint8_t*)0x117 = 0x0;
    *(uint8_t*)0x116 = 0x0;
    *(uint8_t*)0x115 = 0x0;
    *(uint8_t*)0x114 = 0x0;
    *(uint8_t*)0x113 = 0x0;
    *(uint8_t*)0x112 = 0x0;
    *(uint8_t*)0x111 = 0x0;
    *(uint64_t*)0x110 = v4814;

    // 0x180ec743d: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t332;
    *(uint8_t*)0x7fff001fee46 = t333;
    *(uint8_t*)0x7fff001fee45 = t334;
    *(uint8_t*)0x7fff001fee44 = t335;
    *(uint8_t*)0x7fff001fee43 = t336;
    *(uint8_t*)0x7fff001fee42 = t337;
    *(uint8_t*)0x7fff001fee41 = t338;
    *(uint64_t*)0x7fff001fee40 = v5233;

    // 0x180ec7441: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t339;
    *(uint8_t*)0x7fff001fee7e = t340;
    *(uint8_t*)0x7fff001fee7d = t341;
    *(uint8_t*)0x7fff001fee7c = t342;
    *(uint8_t*)0x7fff001fee7b = t343;
    *(uint8_t*)0x7fff001fee7a = t344;
    *(uint8_t*)0x7fff001fee79 = t345;
    *(uint64_t*)0x7fff001fee78 = v5267;

    // 0x180ec7488: mov qword ptr [r12 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t346;
    *(uint8_t*)0x7fff001feebe = t347;
    *(uint8_t*)0x7fff001feebd = t348;
    *(uint8_t*)0x7fff001feebc = t349;
    *(uint8_t*)0x7fff001feebb = t350;
    *(uint8_t*)0x7fff001feeba = t351;
    *(uint8_t*)0x7fff001feeb9 = t352;
    *(uint64_t*)0x7fff001feeb8 = v5441;

    // 0x180ec74f0: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t353;
    *(uint8_t*)0x7fff001feec6 = t354;
    *(uint8_t*)0x7fff001feec5 = t355;
    *(uint8_t*)0x7fff001feec4 = t356;
    *(uint8_t*)0x7fff001feec3 = t357;
    *(uint8_t*)0x7fff001feec2 = t358;
    *(uint8_t*)0x7fff001feec1 = t359;
    *(uint64_t*)0x7fff001feec0 = v5558;

    // 0x180ec7592: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t360;
    *(uint8_t*)0x7fff001fef0e = t361;
    *(uint8_t*)0x7fff001fef0d = t362;
    *(uint8_t*)0x7fff001fef0c = t363;
    *(uint8_t*)0x7fff001fef0b = t364;
    *(uint8_t*)0x7fff001fef0a = t365;
    *(uint8_t*)0x7fff001fef09 = t366;
    *(uint64_t*)0x7fff001fef08 = v5710;

    // 0x180ec75bf: movzx eax, al
    *(bytes<0>*)<sym> = t367;
    *(bytes<0>*)<sym> = t368;

    // 0x180ec75c2: or eax, r11d
    *(bytes<0>*)<sym> = t369;

    // 0x180ec75c5: and eax, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t370;

    // 0x180ec75d9: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v5805;

    // 0x180ec75e1: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v5797;

    // 0x180ec75f0: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v5835;

    // 0x180ec765e: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v5952;

    // 0x180ec76ab: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6045;

    // 0x180ec76d7: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v6096;

    // 0x1803bcb00: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcb;
    *(uint64_t*)0x7fff001fee38 = 0x1803bcb05;

    // 0x1803bcb0d: call 0x180076e7a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcb;
    *(uint64_t*)0x7fff001feff8 = 0x1803bcb12;

    // 0x180076e7a: push r15
    *(uint8_t*)0x7fff001feff7 = t371;
    *(uint8_t*)0x7fff001feff6 = t372;
    *(uint8_t*)0x7fff001feff5 = t373;
    *(uint8_t*)0x7fff001feff4 = t374;
    *(uint8_t*)0x7fff001feff3 = t375;
    *(uint8_t*)0x7fff001feff2 = t376;
    *(uint8_t*)0x7fff001feff1 = t377;
    *(uint64_t*)0x7fff001feff0 = v6359;

    // 0x180076e7c: push r14
    *(uint8_t*)0x7fff001fefef = t378;
    *(uint8_t*)0x7fff001fefee = t379;
    *(uint8_t*)0x7fff001fefed = t380;
    *(uint8_t*)0x7fff001fefec = t381;
    *(uint8_t*)0x7fff001fefeb = t382;
    *(uint8_t*)0x7fff001fefea = t383;
    *(uint8_t*)0x7fff001fefe9 = t384;
    *(uint64_t*)0x7fff001fefe8 = v6363;

    // 0x180076e7e: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v6373;

    // 0x180076e80: push rsi
    *(uint8_t*)0x7fff001fefdf = t385;
    *(uint8_t*)0x7fff001fefde = t386;
    *(uint8_t*)0x7fff001fefdd = t387;
    *(uint8_t*)0x7fff001fefdc = t388;
    *(uint8_t*)0x7fff001fefdb = t389;
    *(uint8_t*)0x7fff001fefda = t390;
    *(uint8_t*)0x7fff001fefd9 = t391;
    *(uint64_t*)0x7fff001fefd8 = v6379;

    // 0x180076e81: push rdi
    *(uint8_t*)0x7fff001fefd7 = t392;
    *(uint8_t*)0x7fff001fefd6 = t393;
    *(uint8_t*)0x7fff001fefd5 = t394;
    *(uint8_t*)0x7fff001fefd4 = t395;
    *(uint8_t*)0x7fff001fefd3 = t396;
    *(uint8_t*)0x7fff001fefd2 = t397;
    *(uint8_t*)0x7fff001fefd1 = t398;
    *(uint64_t*)0x7fff001fefd0 = v6337;

    // 0x180076e82: push rbx
    *(uint8_t*)0x7fff001fefcf = t399;
    *(uint8_t*)0x7fff001fefce = t400;
    *(uint8_t*)0x7fff001fefcd = t401;
    *(uint8_t*)0x7fff001fefcc = t402;
    *(uint8_t*)0x7fff001fefcb = t403;
    *(uint8_t*)0x7fff001fefca = t404;
    *(uint8_t*)0x7fff001fefc9 = t405;
    *(uint64_t*)0x7fff001fefc8 = v6371;

    // 0x180076f06: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x7;
    *(uint8_t*)0x7fff001fef89 = 0x6f;
    *(uint64_t*)0x7fff001fef88 = 0x180076f09;

    // 0x18000570b: push rsi
    *(uint8_t*)0x7fff001fef87 = t406;
    *(uint8_t*)0x7fff001fef86 = t407;
    *(uint8_t*)0x7fff001fef85 = t408;
    *(uint8_t*)0x7fff001fef84 = t409;
    *(uint8_t*)0x7fff001fef83 = t410;
    *(uint8_t*)0x7fff001fef82 = t411;
    *(uint8_t*)0x7fff001fef81 = t412;
    *(uint64_t*)0x7fff001fef80 = v6497;

    // 0x18000570c: push rdi
    *(uint8_t*)0x7fff001fef7f = t413;
    *(uint8_t*)0x7fff001fef7e = t414;
    *(uint8_t*)0x7fff001fef7d = t415;
    *(uint8_t*)0x7fff001fef7c = t416;
    *(uint8_t*)0x7fff001fef7b = t417;
    *(uint8_t*)0x7fff001fef7a = t418;
    *(uint8_t*)0x7fff001fef79 = t419;
    *(uint64_t*)0x7fff001fef78 = v6561;

    // 0x180005736: test rdx, rdx
    *(bytes<0>*)<sym> = v6616;

    // 0x180005782: cmp rdx, r11
    *(bytes<0>*)<sym> = t420;

    // 0x1800057c0: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x57;
    *(uint64_t*)0x7fff001fef48 = 0x1800057c3;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001fef47 = t371;
    *(uint8_t*)0x7fff001fef46 = t372;
    *(uint8_t*)0x7fff001fef45 = t373;
    *(uint8_t*)0x7fff001fef44 = t374;
    *(uint8_t*)0x7fff001fef43 = t375;
    *(uint8_t*)0x7fff001fef42 = t376;
    *(uint8_t*)0x7fff001fef41 = t377;
    *(uint64_t*)0x7fff001fef40 = v6359;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v6570;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fef37 = t421;
    *(uint8_t*)0x7fff001fef36 = t422;
    *(uint8_t*)0x7fff001fef35 = t423;
    *(uint8_t*)0x7fff001fef34 = t424;
    *(uint8_t*)0x7fff001fef33 = t425;
    *(uint8_t*)0x7fff001fef32 = t426;
    *(uint8_t*)0x7fff001fef31 = t427;
    *(uint64_t*)0x7fff001fef30 = v6547;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fef2f = t428;
    *(uint8_t*)0x7fff001fef2e = t429;
    *(uint8_t*)0x7fff001fef2d = t430;
    *(uint8_t*)0x7fff001fef2c = t431;
    *(uint8_t*)0x7fff001fef2b = t432;
    *(uint8_t*)0x7fff001fef2a = t433;
    *(uint8_t*)0x7fff001fef29 = t434;
    *(uint64_t*)0x7fff001fef28 = v6716;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fef27 = t435;
    *(uint8_t*)0x7fff001fef26 = t436;
    *(uint8_t*)0x7fff001fef25 = t437;
    *(uint8_t*)0x7fff001fef24 = t438;
    *(uint8_t*)0x7fff001fef23 = t439;
    *(uint8_t*)0x7fff001fef22 = t440;
    *(uint8_t*)0x7fff001fef21 = t441;
    *(uint64_t*)0x7fff001fef20 = v6761;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fef1f = t442;
    *(uint8_t*)0x7fff001fef1e = t443;
    *(uint8_t*)0x7fff001fef1d = t444;
    *(uint8_t*)0x7fff001fef1c = t445;
    *(uint8_t*)0x7fff001fef1b = t446;
    *(uint8_t*)0x7fff001fef1a = t447;
    *(uint8_t*)0x7fff001fef19 = t448;
    *(uint64_t*)0x7fff001fef18 = v6495;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x80;
    *(uint8_t*)0x7fff001feeea = 0x18;
    *(uint8_t*)0x7fff001feee9 = 0x5b;
    *(uint64_t*)0x7fff001feee8 = 0x180185b78;

    // 0x18000fb76: push rsi
    *(uint8_t*)0x7fff001feee7 = t449;
    *(uint8_t*)0x7fff001feee6 = t450;
    *(uint8_t*)0x7fff001feee5 = t451;
    *(uint8_t*)0x7fff001feee4 = t452;
    *(uint8_t*)0x7fff001feee3 = t453;
    *(uint8_t*)0x7fff001feee2 = t454;
    *(uint8_t*)0x7fff001feee1 = t455;
    *(uint64_t*)0x7fff001feee0 = v6902;

    // 0x18000fb77: push rdi
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = v6973;

    // 0x18000fb78: push rbx
    *(uint8_t*)0x7fff001feed7 = t456;
    *(uint8_t*)0x7fff001feed6 = t457;
    *(uint8_t*)0x7fff001feed5 = t458;
    *(uint8_t*)0x7fff001feed4 = t459;
    *(uint8_t*)0x7fff001feed3 = t460;
    *(uint8_t*)0x7fff001feed2 = t461;
    *(uint8_t*)0x7fff001feed1 = t462;
    *(uint64_t*)0x7fff001feed0 = v6904;

    // 0x18000fbff: test r8, rcx
    *(bytes<0>*)<sym> = t463;
```
