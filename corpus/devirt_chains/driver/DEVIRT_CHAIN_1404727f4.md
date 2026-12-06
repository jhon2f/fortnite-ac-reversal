# Devirtualized pseudocode — chain driver_1404727f4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404727f4` |
| seed | `0x22d9ee09b59376a3` |
| insns_emulated | `3631` |
| expected_insns | `954` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe19d4d24663fe15c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 904 |
| raw mem_writes | 6344 |
| stmts after lifting | 2102 |
| constant-only writes before fold | 1007 |
| constant-only writes after fold  | 1007 |
| byte-stores coalesced | 101 |
| stmts killed by DCE | 504 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0xe19d4d24663fccee
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe19d4d24663fe15e
```

## CSE common sub-expressions

```
    t1 = (v4064 ^ v4060)
    t2 = (v4066 * v4060)
    t3 = (v4077 >> 0x3c)
    t4 = (v4103 >> 0x1c)
    t5 = zext<?>(v4114)
    t6 = (v4107 >> (zext<64>(extract<7:0>(v4079)) & 0x3f))
    t7 = (v4117 ^ v4073)
    t8 = (v4134 * v4060)
    t9 = (v4147 ^ v4145)
   t10 = (v4149 * v4145)
   t11 = (v4160 >> 0x3c)
   t12 = (v4169 >> 0x1c)
   t13 = zext<?>(v4180)
   t14 = (v4173 >> (zext<64>(extract<7:0>(v4162)) & 0x3f))
   t15 = (v4183 ^ v4156)
   t16 = (v4190 * v4145)
   t17 = (v4197 ^ v4141)
   t18 = (v4208 + v4201)
   t19 = (v4220 ^ v4218)
   t20 = (v4222 * v4218)
   t21 = (v4233 >> 0x3c)
   t22 = (v4242 >> 0x1c)
   t23 = zext<?>(v4253)
   t24 = (v4246 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
   t25 = (v4256 ^ v4229)
   t26 = (v4263 * v4218)
   t27 = (v4270 ^ v4141)
   t28 = (v4281 ^ v4274)
   t29 = (v4292 ^ v4290)
   t30 = (v4294 * v4290)
   t31 = (v4305 >> 0x3c)
   t32 = (v4314 >> 0x1c)
   t33 = zext<?>(v4325)
   t34 = (v4318 >> (zext<64>(extract<7:0>(v4307)) & 0x3f))
   t35 = (v4328 ^ v4301)
   t36 = (v4335 * v4290)
   t37 = (v4342 ^ v4141)
   t38 = (v4353 ^ v4346)
   t39 = (v4355 | v4283)
   t40 = concat(0x0, ((v4386 == 1) ? 0x1 : 0x0))
   t41 = (v4392 ^ v4390)
   t42 = (v4394 * v4390)
   t43 = (v4405 >> 0x3c)
   t44 = (v4414 >> 0x1c)
   t45 = zext<?>(v4425)
   t46 = (v4418 >> (zext<64>(extract<7:0>(v4407)) & 0x3f))
   t47 = (v4428 ^ v4401)
   t48 = (v4435 * v4390)
   t49 = (v4442 ^ v4141)
   t50 = concat(0x0, ((v4468 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v4472)
   t52 = (v4473 * v4210)
   t53 = (v4507 ^ v4503)
   t54 = (v4509 * v4503)
   t55 = (v4520 >> 0x3c)
   t56 = (v4546 >> 0x2e)
   t57 = zext<?>(v4557)
   t58 = (v4550 >> (zext<64>(extract<7:0>(v4522)) & 0x3f))
   t59 = (v4569 ^ v4567)
   t60 = (v4573 * v4567)
   t61 = (v4584 >> 0x3c)
   t62 = (v4593 >> 0x2e)
   t63 = zext<?>(v4604)
   t64 = (v4597 >> (zext<64>(extract<7:0>(v4586)) & 0x3f))
   t65 = (v4560 ^ v4516)
   t66 = (v4614 * v4503)
   t67 = (v4607 ^ v4580)
   t68 = (v4625 * v4567)
   t69 = (v4632 ^ v4621)
   t70 = (v4645 ^ v4643)
   t71 = (v4647 * v4643)
   t72 = (v4658 >> 0x3c)
   t73 = (v4667 >> 0x2e)
   t74 = zext<?>(v4678)
   t75 = (v4671 >> (zext<64>(extract<7:0>(v4660)) & 0x3f))
   t76 = (v4688 ^ v4636)
   t77 = (v4681 ^ v4654)
   t78 = (v4697 * v4643)
   t79 = (v4704 ^ v4621)
   t80 = (v4715 ^ v4708)
   t81 = (v4746 - v4480)
   t82 = (v4748 + 0x7121f)
   t83 = (v4717 | v4690)
   t84 = concat(extract<63:8>(v4768), ((v4773 == 1) ? 0x1 : 0x0))
   t85 = (v4779 ^ v4777)
   t86 = (v4781 * v4777)
   t87 = (v4792 >> 0x3c)
   t88 = (v4801 >> 0x2e)
   t89 = zext<?>(v4812)
   t90 = (v4805 >> (zext<64>(extract<7:0>(v4794)) & 0x3f))
   t91 = (v4815 ^ v4788)
   t92 = (v4837 * v4777)
   t93 = concat(0x0, (0x1 & ((v4773 == 1) ? 0x1 : 0x0)))
   t94 = (v4844 ^ v4621)
   t95 = concat(0x0, ((v4870 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4877)
   t97 = zext<?>(v4880)
   t98 = (v4903 ^ v4901)
   t99 = (v4907 * v4901)
  t100 = (v4918 >> 0x3c)
  t101 = (v4927 >> 0x2e)
  t102 = zext<?>(v4938)
  t103 = (v4931 >> (zext<64>(extract<7:0>(v4920)) & 0x3f))
  t104 = (v4941 ^ v4914)
  t105 = (v4948 * v4901)
  t106 = (v4955 ^ v4621)
  t107 = (v4764 + v4480)
  t108 = (v4985 - v4977)
  t109 = (v4995 + v4987)
  t110 = (v4997 * v4888)
  t111 = (v5005 + v4977)
  t112 = (v5021 ^ v5017)
  t113 = (v5023 * v5017)
  t114 = (v5034 >> 0x3c)
  t115 = (v5060 >> 0x20)
  t116 = zext<?>(v5071)
  t117 = (v5064 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
  t118 = (v5074 ^ v5030)
  t119 = (v5081 * v5017)
  t120 = (v5094 ^ v5092)
  t121 = (v5096 * v5092)
  t122 = (v5107 >> 0x3c)
  t123 = (v5116 >> 0x20)
  t124 = zext<?>(v5127)
  t125 = (v5120 >> (zext<64>(extract<7:0>(v5109)) & 0x3f))
  t126 = (v5130 ^ v5103)
  t127 = (v5137 * v5092)
  t128 = (v5144 ^ v5088)
  t129 = (v5155 ^ v5148)
  t130 = (v5166 ^ v5164)
  t131 = (v5168 * v5164)
  t132 = (v5179 >> 0x3c)
  t133 = (v5188 >> 0x20)
  t134 = zext<?>(v5199)
  t135 = (v5192 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
  t136 = (v5202 ^ v5175)
  t137 = (v5209 * v5164)
  t138 = (v5216 ^ v5088)
  t139 = (v5227 ^ v5220)
  t140 = (v5262 - v5009)
  t141 = (v5229 | v5157)
  t142 = concat(extract<63:8>(v5157), ((v5294 == 1) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v5157), (((v5294 == 1) ? 0x1 : 0x0) & 0x1))
  t144 = (v5318 ^ v5316)
  t145 = (v5320 * v5316)
  t146 = (v5331 >> 0x3c)
  t147 = (v5340 >> 0x20)
  t148 = zext<?>(v5351)
  t149 = (v5344 >> (zext<64>(extract<7:0>(v5333)) & 0x3f))
  t150 = (v5354 ^ v5327)
  t151 = (v5361 * v5316)
  t152 = (v5368 ^ v5088)
  t153 = (v5379 ^ v5372)
  t154 = concat(0x0, ((v5393 == 1) ? 0x1 : 0x0))
  t155 = (v5019 ^ v5410)
  t156 = (v5412 * v5410)
  t157 = (v5423 >> 0x3c)
  t158 = (v5432 >> 0x20)
  t159 = zext<?>(v5443)
  t160 = (v5436 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
  t161 = zext<?>(v5454)
  t162 = zext<?>(v5457)
  t163 = (v5446 ^ v5419)
  t164 = (v5476 * v5410)
  t165 = (v5483 ^ v5088)
  t166 = (v5505 - v5009)
  t167 = (v5507 - v5285)
  t168 = (v4905 ^ v5523)
  t169 = (v5527 * v5523)
  t170 = (v5538 >> 0x3c)
  t171 = (v5547 >> 0x34)
  t172 = zext<?>(v5560)
  t173 = (v5553 >> (zext<64>(extract<7:0>(v5540)) & 0x3f))
  t174 = (v5570 + v5515)
  t175 = (v5582 ^ v5580)
  t176 = (v5584 * v5580)
  t177 = (v5595 >> 0x3c)
  t178 = (v5604 >> 0x34)
  t179 = zext<?>(v5615)
  t180 = (v5608 >> (zext<64>(extract<7:0>(v5597)) & 0x3f))
  t181 = (v5563 ^ v5534)
  t182 = (v5625 * v5523)
  t183 = (v5618 ^ v5591)
  t184 = (v5636 * v5580)
  t185 = (v5643 ^ v5632)
  t186 = (v5656 ^ v5654)
  t187 = (v5658 * v5654)
  t188 = (v5669 >> 0x3c)
  t189 = (v5678 >> 0x34)
  t190 = zext<?>(v5689)
  t191 = (v5682 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
  t192 = (v5699 ^ v5647)
  t193 = (v5692 ^ v5665)
  t194 = (v5708 * v5654)
  t195 = (v5715 ^ v5632)
  t196 = (v5525 ^ v5726)
  t197 = (v5728 * v5726)
  t198 = (v5739 >> 0x3c)
  t199 = (v5748 >> 0x34)
  t200 = zext<?>(v5759)
  t201 = (v5752 >> (zext<64>(extract<7:0>(v5741)) & 0x3f))
  t202 = (v5769 ^ v5719)
  t203 = (v5771 | v5701)
  t204 = (v5762 ^ v5735)
  t205 = (v5785 * v5726)
  t206 = (v5792 ^ v5632)
  t207 = (v5803 ^ v5796)
  t208 = (v5572 * v5812)
  t209 = (v5285 + v5814)
  t210 = (v5829 + v5009)
  t211 = (v5839 - v5831)
  t212 = (v5805 | v5778)
  t213 = concat(0x0, ((v5871 == 1) ? 0x1 : 0x0))
  t214 = zext<?>(v5877)
  t215 = (v5954 - v5009)
  t216 = (v5956 - v5285)
  t217 = (v5964 - v5814)
  t218 = (v5988 + v5980)
  t219 = (v5831 + v2805)
  t220 = (v6014 + v6006)
  t221 = (v6047 * v6049)
  t222 = (v6049 - v6055)
  t223 = concat(extract<63:8>(v6028), 0xa4)
  t224 = concat(extract<63:8>(v5814), 0x0)
  t225 = (v6087 * v6057)
  t226 = (v6129 - v6055)
  t227 = (v6131 - v6094)
  t228 = (v6094 + v6055)
  t229 = (v6051 - v6147)
  t230 = (v6199 * v6201)
  t231 = (v6261 * v6263)
  t232 = (v6292 | v5289)
  t233 = concat(0x0, ((v6299 == 0) ? 0x1 : 0x0))
  t234 = concat(0x0, (0xa4 & ((v6299 == 0) ? 0x1 : 0x0)))
  t235 = zext<?>(v6345)
  t236 = (v6336 * v6346)
  t237 = (v6352 - v6348)
  t238 = (v6372 + v6334)
  t239 = (v6388 - v6111)
  t240 = (v6390 - v6102)
  t241 = (v6406 + v6398)
  t242 = concat(extract<63:8>(v6398), 0xa4)
  t243 = concat(extract<63:8>(v6398), 0xa5)
  t244 = (v6452 + v6121)
  t245 = (v6505 * v6507)
  t246 = (v6507 - v6497)
  t247 = (v6521 | v4881)
  t248 = (v6528 | v5458)
  t249 = (v6535 * v6513)
  t250 = (v6509 - v6497)
  t251 = (v6497 + v6542)
  t252 = (v6546 - v6542)
  t253 = zext<?>(v6584)
  t254 = zext<?>(v6587)
  t255 = zext<?>(v6595)
  t256 = zext<?>(v6606)
  t257 = zext<?>(v6611)
  t258 = zext<?>(v6619)
  t259 = zext<?>(v6628)
  t260 = zext<?>(v6631)
  t261 = zext<?>(v6640)
  t262 = (v6648 >> 0x1d)
  t263 = (v6657 >> 0x1c)
  t264 = zext<?>(v6666)
  t265 = concat(0x0, ((v6683 == 1) ? 0x1 : 0x0))
  t266 = concat(0x0, (((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v6708)
  t268 = zext<?>(v6719)
  t269 = zext<?>(v6724)
  t270 = zext<?>(v6732)
  t271 = zext<?>(v6741)
  t272 = zext<?>(v6750)
  t273 = (v6742 << 0x1d)
  t274 = (v6641 | v6758)
  t275 = (v6582 >> 0x3a)
  t276 = (v6772 >> 0x39)
  t277 = concat(extract<63:8>(v6781), (extract<7:0>(v6781) & 0x37))
  t278 = concat(0x194304, ((v6810 == 1) ? 0x1 : 0x0))
  t279 = concat(extract<63:8>(v6709), ((v6823 == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, (((v6683 == 1) ? 0x1 : 0x0) & ((v6823 == 1) ? 0x1 : 0x0)))
  t281 = concat(0x0, ((((v6683 == 1) ? 0x1 : 0x0) & ((v6823 == 1) ? 0x1 : 0x0)) | ((v6810 == 1) ? 0x1 : 0x0)))
  t282 = concat(extract<63:8>(v6751), (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0))
  t283 = zext<?>(v6949)
  t284 = zext<?>(v6958)
  t285 = concat(extract<63:8>(v6959), ((v6972 == 1) ? 0x1 : 0x0))
  t286 = concat(0x0, ((((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0) & ((v6972 == 1) ? 0x1 : 0x0)))
  t287 = concat(0x0, (((((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0) & ((v6972 == 1) ? 0x1 : 0x0)) | (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0)))
  t288 = concat(0x0, ((((((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0) & ((v6972 == 1) ? 0x1 : 0x0)) | (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0)) + v6803))
  t289 = concat(0x0, (((((v6683 == 1) ? 0x1 : 0x0) & ((v6823 == 1) ? 0x1 : 0x0)) | ((v6810 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6774)))
  t290 = concat(0x0, ((((((v6683 == 1) ? 0x1 : 0x0) & ((v6823 == 1) ? 0x1 : 0x0)) | ((v6810 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6774)) - ((((((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0) & ((v6972 == 1) ? 0x1 : 0x0)) | (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0)) + v6803)))
  t291 = (v7014 & v6765)
  t292 = concat(0x0, (((((((v6683 == 1) ? 0x1 : 0x0) & ((v6823 == 1) ? 0x1 : 0x0)) | ((v6810 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6774)) - ((((((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0) & ((v6972 == 1) ? 0x1 : 0x0)) | (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0)) + v6803)) + 0x1b))
  t293 = zext<?>(v7032)
  t294 = (v7033 << 0x3a)
  t295 = (v7016 - v7042)
  t296 = (v7044 + v7035)
  t297 = (v7066 * v7042)
  t298 = (v7117 + v4959)
  t299 = (v7125 * v7133)
  t300 = (v7139 - v7135)
  t301 = (v7141 * v7149)
  t302 = (v7155 - v7135)
  t303 = (v7163 - v7151)
  t304 = (v7179 + v7171)
  t305 = (v7151 + v7135)
  t306 = (v7197 + v7189)
  t307 = (v7230 + v5487)
  t308 = (v7232 * v7149)
  t309 = (v7242 + v7250)
  t310 = (v7285 * v7133)
  t311 = (v7279 - v7293)
  t312 = (v7305 + v7297)
  t313 = (v7297 - v7315)
  t314 = (v7319 + v7325)
  t315 = (v7333 * v7149)
  t316 = (v7325 - v7341)
  t317 = (v7353 + v7345)
  t318 = (v7377 + v7375)
  t319 = (v7391 + v7293)
  t320 = (v7399 + v7315)
  t321 = (v7407 + v7341)
  t322 = (v7439 + v7431)
  t323 = (v7441 + v6028)
  t324 = extract<63:56>(v2048)
  t325 = extract<55:48>(v2048)
  t326 = extract<47:40>(v2048)
  t327 = extract<39:32>(v2048)
  t328 = extract<31:24>(v2048)
  t329 = extract<23:16>(v2048)
  t330 = extract<15:8>(v2048)
  t331 = extract<63:56>(v2050)
  t332 = extract<55:48>(v2050)
  t333 = extract<47:40>(v2050)
  t334 = extract<39:32>(v2050)
  t335 = extract<31:24>(v2050)
  t336 = extract<23:16>(v2050)
  t337 = extract<15:8>(v2050)
  t338 = extract<63:56>(v2054)
  t339 = extract<55:48>(v2054)
  t340 = extract<47:40>(v2054)
  t341 = extract<39:32>(v2054)
  t342 = extract<31:24>(v2054)
  t343 = extract<23:16>(v2054)
  t344 = extract<15:8>(v2054)
  t345 = extract<63:56>(v2058)
  t346 = extract<55:48>(v2058)
  t347 = extract<47:40>(v2058)
  t348 = extract<39:32>(v2058)
  t349 = extract<31:24>(v2058)
  t350 = extract<23:16>(v2058)
  t351 = extract<15:8>(v2058)
  t352 = extract<63:56>(v2056)
  t353 = extract<55:48>(v2056)
  t354 = extract<47:40>(v2056)
  t355 = extract<39:32>(v2056)
  t356 = extract<31:24>(v2056)
  t357 = extract<23:16>(v2056)
  t358 = extract<15:8>(v2056)
  t359 = extract<63:56>(v2051)
  t360 = extract<55:48>(v2051)
  t361 = extract<47:40>(v2051)
  t362 = extract<39:32>(v2051)
  t363 = extract<31:24>(v2051)
  t364 = extract<23:16>(v2051)
  t365 = extract<15:8>(v2051)
  t366 = extract<63:56>(v2053)
  t367 = extract<55:48>(v2053)
  t368 = extract<47:40>(v2053)
  t369 = extract<39:32>(v2053)
  t370 = extract<31:24>(v2053)
  t371 = extract<23:16>(v2053)
  t372 = extract<15:8>(v2053)
  t373 = extract<63:56>(v2055)
  t374 = extract<55:48>(v2055)
  t375 = extract<47:40>(v2055)
  t376 = extract<39:32>(v2055)
  t377 = extract<31:24>(v2055)
  t378 = extract<23:16>(v2055)
  t379 = extract<15:8>(v2055)
  t380 = extract<63:56>(v2057)
  t381 = extract<55:48>(v2057)
  t382 = extract<47:40>(v2057)
  t383 = extract<39:32>(v2057)
  t384 = extract<31:24>(v2057)
  t385 = extract<23:16>(v2057)
  t386 = extract<15:8>(v2057)
  t387 = extract<63:56>(v2403)
  t388 = extract<55:48>(v2403)
  t389 = extract<47:40>(v2403)
  t390 = extract<39:32>(v2403)
  t391 = extract<31:24>(v2403)
  t392 = extract<23:16>(v2403)
  t393 = extract<15:8>(v2403)
  t394 = extract<63:56>(v2059)
  t395 = extract<55:48>(v2059)
  t396 = extract<47:40>(v2059)
  t397 = extract<39:32>(v2059)
  t398 = extract<31:24>(v2059)
  t399 = extract<23:16>(v2059)
  t400 = extract<15:8>(v2059)
  t401 = extract<63:56>(v2049)
  t402 = extract<55:48>(v2049)
  t403 = extract<47:40>(v2049)
  t404 = extract<39:32>(v2049)
  t405 = extract<31:24>(v2049)
  t406 = extract<23:16>(v2049)
  t407 = extract<15:8>(v2049)
  t408 = extract<63:56>(v2818)
  t409 = extract<55:48>(v2818)
  t410 = extract<47:40>(v2818)
  t411 = extract<39:32>(v2818)
  t412 = extract<31:24>(v2818)
  t413 = extract<23:16>(v2818)
  t414 = extract<15:8>(v2818)
  t415 = extract<63:56>(v2831)
  t416 = extract<55:48>(v2831)
  t417 = extract<47:40>(v2831)
  t418 = extract<39:32>(v2831)
  t419 = extract<31:24>(v2831)
  t420 = extract<23:16>(v2831)
  t421 = extract<15:8>(v2831)
  t422 = extract<63:56>(v2970)
  t423 = extract<55:48>(v2970)
  t424 = extract<47:40>(v2970)
  t425 = extract<39:32>(v2970)
  t426 = extract<31:24>(v2970)
  t427 = extract<23:16>(v2970)
  t428 = extract<15:8>(v2970)
  t429 = extract<63:56>(v2987)
  t430 = extract<55:48>(v2987)
  t431 = extract<47:40>(v2987)
  t432 = extract<39:32>(v2987)
  t433 = extract<31:24>(v2987)
  t434 = extract<23:16>(v2987)
  t435 = extract<15:8>(v2987)
  t436 = extract<63:56>(v3013)
  t437 = extract<55:48>(v3013)
  t438 = extract<47:40>(v3013)
  t439 = extract<39:32>(v3013)
  t440 = extract<31:24>(v3013)
  t441 = extract<23:16>(v3013)
  t442 = extract<15:8>(v3013)
  t443 = extract<63:56>(v3028)
  t444 = extract<55:48>(v3028)
  t445 = extract<47:40>(v3028)
  t446 = extract<39:32>(v3028)
  t447 = extract<31:24>(v3028)
  t448 = extract<23:16>(v3028)
  t449 = extract<15:8>(v3028)
  t450 = extract<63:56>(v3041)
  t451 = extract<55:48>(v3041)
  t452 = extract<47:40>(v3041)
  t453 = extract<39:32>(v3041)
  t454 = extract<31:24>(v3041)
  t455 = extract<23:16>(v3041)
  t456 = extract<15:8>(v3041)
  t457 = extract<63:56>(v3054)
  t458 = extract<55:48>(v3054)
  t459 = extract<47:40>(v3054)
  t460 = extract<39:32>(v3054)
  t461 = extract<31:24>(v3054)
  t462 = extract<23:16>(v3054)
  t463 = extract<15:8>(v3054)
  t464 = extract<63:56>(v3067)
  t465 = extract<55:48>(v3067)
  t466 = extract<47:40>(v3067)
  t467 = extract<39:32>(v3067)
  t468 = extract<31:24>(v3067)
  t469 = extract<23:16>(v3067)
  t470 = extract<15:8>(v3067)
  t471 = extract<31:0>(v4079)
  t472 = extract<31:0>(v4162)
  t473 = extract<31:0>(v4235)
  t474 = extract<31:0>(v4307)
  t475 = extract<31:0>(v4407)
  t476 = (v4446 - v4453)
  t477 = (extract<31:0>(v4470) & extract<31:0>(v4388))
  t478 = extract<31:0>(v4522)
  t479 = extract<31:0>(v4586)
  t480 = extract<31:0>(v4660)
  t481 = extract<31:0>(v4794)
  t482 = (v4855 - v4862)
  t483 = (0x1 & ((v4773 == 1) ? 0x1 : 0x0))
  t484 = zext<?>(v4876)
  t485 = (extract<31:0>(v4874) & v4877)
  t486 = extract<63:56>(v4881)
  t487 = extract<55:48>(v4881)
  t488 = extract<47:40>(v4881)
  t489 = extract<39:32>(v4881)
  t490 = extract<31:24>(v4880)
  t491 = extract<23:16>(v4880)
  t492 = extract<15:8>(v4880)
  t493 = extract<31:0>(v4920)
  t494 = extract<63:56>(v4959)
  t495 = extract<55:48>(v4959)
  t496 = extract<47:40>(v4959)
  t497 = extract<39:32>(v4959)
  t498 = extract<31:24>(v4959)
  t499 = extract<23:16>(v4959)
  t500 = extract<15:8>(v4959)
  t501 = extract<31:0>(v5036)
  t502 = extract<31:0>(v5109)
  t503 = extract<31:0>(v5181)
  t504 = extract<63:56>(v5289)
  t505 = extract<55:48>(v5289)
  t506 = extract<47:40>(v5289)
  t507 = extract<39:32>(v5289)
  t508 = extract<31:24>(v5289)
  t509 = extract<23:16>(v5289)
  t510 = extract<15:8>(v5289)
  t511 = extract<31:0>(v5333)
  t512 = extract<63:56>(v5388)
  t513 = extract<55:48>(v5388)
  t514 = extract<47:40>(v5388)
  t515 = extract<39:32>(v5388)
  t516 = extract<31:24>(v5388)
  t517 = extract<23:16>(v5388)
  t518 = extract<15:8>(v5388)
  t519 = extract<31:0>(v5425)
  t520 = (((v5294 == 1) ? 0x1 : 0x0) & 0x1)
  t521 = zext<?>(v5453)
  t522 = (extract<31:0>(v5408) & v5454)
  t523 = extract<63:56>(v5458)
  t524 = extract<55:48>(v5458)
  t525 = extract<47:40>(v5458)
  t526 = extract<39:32>(v5458)
  t527 = extract<31:24>(v5457)
  t528 = extract<23:16>(v5457)
  t529 = extract<15:8>(v5457)
  t530 = extract<63:56>(v5487)
  t531 = extract<55:48>(v5487)
  t532 = extract<47:40>(v5487)
  t533 = extract<39:32>(v5487)
  t534 = extract<31:24>(v5487)
  t535 = extract<23:16>(v5487)
  t536 = extract<15:8>(v5487)
  t537 = extract<31:0>(v5540)
  t538 = extract<31:0>(v5597)
  t539 = extract<31:0>(v5671)
  t540 = extract<31:0>(v5741)
  t541 = extract<31:0>(v5875)
  t542 = extract<63:56>(v6028)
  t543 = extract<55:48>(v6028)
  t544 = extract<47:40>(v6028)
  t545 = extract<39:32>(v6028)
  t546 = extract<31:24>(v6028)
  t547 = extract<23:16>(v6028)
  t548 = extract<15:8>(v6028)
  t549 = extract<63:56>(v6211)
  t550 = extract<55:48>(v6211)
  t551 = extract<47:40>(v6211)
  t552 = extract<39:32>(v6211)
  t553 = extract<31:24>(v6211)
  t554 = extract<23:16>(v6211)
  t555 = extract<15:8>(v6211)
  t556 = extract<63:56>(v6273)
  t557 = extract<55:48>(v6273)
  t558 = extract<47:40>(v6273)
  t559 = extract<39:32>(v6273)
  t560 = extract<31:24>(v6273)
  t561 = extract<23:16>(v6273)
  t562 = extract<15:8>(v6273)
  t563 = (0xa4 & ((v6299 == 0) ? 0x1 : 0x0))
  t564 = zext<?>(v6344)
  t565 = extract<31:0>(v6582)
  t566 = (v6584 & 0x9eff14d)
  t567 = (v6587 + v6587)
  t568 = extract<31:0>((v6582 + v6604))
  t569 = (v6606 & 0x1fffffff)
  t570 = -(v6595)
  t571 = extract<31:0>((v6582 + v6620))
  t572 = (v6628 + 0x19eff14d)
  t573 = (v6631 & 0x1fffffff)
  t574 = (extract<31:0>(v6659) & 0x1286092d)
  t575 = (v6611 - 0x19eff14d)
  t576 = (v6640 - v6611)
  t577 = (extract<31:0>(v6650) + extract<31:0>(v6689))
  t578 = extract<31:0>((v6709 + v6717))
  t579 = (v6719 & 0x1fffffff)
  t580 = (v6719 - v6666)
  t581 = (v6732 - extract<31:0>(v6706))
  t582 = (0x1fffffff & v6741)
  t583 = extract<63:56>(v6781)
  t584 = extract<55:48>(v6781)
  t585 = extract<47:40>(v6781)
  t586 = extract<39:32>(v6781)
  t587 = extract<31:24>(v6781)
  t588 = extract<23:16>(v6781)
  t589 = extract<15:8>(v6781)
  t590 = (v6724 - 0x19430496)
  t591 = (v6708 & 0x1fffffff)
  t592 = (v6750 - v6724)
  t593 = extract<63:56>(v6851)
  t594 = extract<55:48>(v6851)
  t595 = extract<47:40>(v6851)
  t596 = extract<39:32>(v6851)
  t597 = extract<31:24>(v6851)
  t598 = extract<23:16>(v6851)
  t599 = extract<15:8>(v6851)
  t600 = extract<63:56>(v6191)
  t601 = extract<55:48>(v6191)
  t602 = extract<47:40>(v6191)
  t603 = extract<39:32>(v6191)
  t604 = extract<31:24>(v6191)
  t605 = extract<23:16>(v6191)
  t606 = extract<15:8>(v6191)
  t607 = extract<63:56>(v6875)
  t608 = extract<55:48>(v6875)
  t609 = extract<47:40>(v6875)
  t610 = extract<39:32>(v6875)
  t611 = extract<31:24>(v6875)
  t612 = extract<23:16>(v6875)
  t613 = extract<15:8>(v6875)
  t614 = extract<63:56>(v6901)
  t615 = extract<55:48>(v6901)
  t616 = extract<47:40>(v6901)
  t617 = extract<39:32>(v6901)
  t618 = extract<31:24>(v6901)
  t619 = extract<23:16>(v6901)
  t620 = extract<15:8>(v6901)
  t621 = extract<63:56>(v6380)
  t622 = extract<55:48>(v6380)
  t623 = extract<47:40>(v6380)
  t624 = extract<39:32>(v6380)
  t625 = extract<31:24>(v6380)
  t626 = extract<23:16>(v6380)
  t627 = extract<15:8>(v6380)
  t628 = extract<63:56>(v6456)
  t629 = extract<55:48>(v6456)
  t630 = extract<47:40>(v6456)
  t631 = extract<39:32>(v6456)
  t632 = extract<31:24>(v6456)
  t633 = extract<23:16>(v6456)
  t634 = extract<15:8>(v6456)
  t635 = extract<63:56>(v6574)
  t636 = extract<55:48>(v6574)
  t637 = extract<47:40>(v6574)
  t638 = extract<39:32>(v6574)
  t639 = extract<31:24>(v6574)
  t640 = extract<23:16>(v6574)
  t641 = extract<15:8>(v6574)
  t642 = (v6666 + extract<31:0>(v6706))
  t643 = -(v6949)
  t644 = (v6958 & 0x1fffffff)
  t645 = (((((((v6683 == 1) ? 0x1 : 0x0) & ((v6823 == 1) ? 0x1 : 0x0)) | ((v6810 == 1) ? 0x1 : 0x0)) + extract<7:0>(v6774)) - ((((((~(v6700) & ~(v6704)) == 1) ? 0x1 : 0x0) & ((v6972 == 1) ? 0x1 : 0x0)) | (((~(v6843) & ~(v6847)) == 1) ? 0x1 : 0x0)) + v6803)) + 0x1b)
  t646 = zext<?>(v7031)
  t647 = extract<63:56>(v7094)
  t648 = extract<55:48>(v7094)
  t649 = extract<47:40>(v7094)
  t650 = extract<39:32>(v7094)
  t651 = extract<31:24>(v7094)
  t652 = extract<23:16>(v7094)
  t653 = extract<15:8>(v7094)
  t654 = extract<63:56>(v7211)
  t655 = extract<55:48>(v7211)
  t656 = extract<47:40>(v7211)
  t657 = extract<39:32>(v7211)
  t658 = extract<31:24>(v7211)
  t659 = extract<23:16>(v7211)
  t660 = extract<15:8>(v7211)
  t661 = extract<63:56>(v7254)
  t662 = extract<55:48>(v7254)
  t663 = extract<47:40>(v7254)
  t664 = extract<39:32>(v7254)
  t665 = extract<31:24>(v7254)
  t666 = extract<23:16>(v7254)
  t667 = extract<15:8>(v7254)
  t668 = extract<7:0>(v7517)
  t669 = (0x2 * extract<7:0>(v7517))
  t670 = (0x3 * extract<7:0>(v7517))
  t671 = (0x4 * extract<7:0>(v7517))
  t672 = (0x5 * extract<7:0>(v7517))
  t673 = (0x6 * extract<7:0>(v7517))
  t674 = (0x7 * extract<7:0>(v7517))
  t675 = (0x8 * extract<7:0>(v7517))
  t676 = (0x9 * extract<7:0>(v7517))
  t677 = (0xa * extract<7:0>(v7517))
  t678 = (0xb * extract<7:0>(v7517))
  t679 = (0xc * extract<7:0>(v7517))
  t680 = (0xd * extract<7:0>(v7517))
  t681 = (0xe * extract<7:0>(v7517))
  t682 = (0xf * extract<7:0>(v7517))
  t683 = (0x10 * extract<7:0>(v7517))
  t684 = (0x11 * extract<7:0>(v7517))
  t685 = (0x12 * extract<7:0>(v7517))
  t686 = (0x13 * extract<7:0>(v7517))
  t687 = (0x14 * extract<7:0>(v7517))
  t688 = (0x15 * extract<7:0>(v7517))
  t689 = (0x16 * extract<7:0>(v7517))
  t690 = (0x17 * extract<7:0>(v7517))
  t691 = (0x18 * extract<7:0>(v7517))
  t692 = (0x19 * extract<7:0>(v7517))
  t693 = (0x1a * extract<7:0>(v7517))
  t694 = (0x1b * extract<7:0>(v7517))
  t695 = (0x1c * extract<7:0>(v7517))
  t696 = (0x1d * extract<7:0>(v7517))
  t697 = (0x1e * extract<7:0>(v7517))
  t698 = (0x1f * extract<7:0>(v7517))
  t699 = (0x20 * extract<7:0>(v7517))
  t700 = (0x21 * extract<7:0>(v7517))
  t701 = (0x22 * extract<7:0>(v7517))
  t702 = (0x23 * extract<7:0>(v7517))
  t703 = (0x24 * extract<7:0>(v7517))
  t704 = (0x25 * extract<7:0>(v7517))
  t705 = (0x26 * extract<7:0>(v7517))
  t706 = (0x27 * extract<7:0>(v7517))
  t707 = (0x28 * extract<7:0>(v7517))
  t708 = (0x29 * extract<7:0>(v7517))
  t709 = (0x2a * extract<7:0>(v7517))
  t710 = (0x2b * extract<7:0>(v7517))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142303d31: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409d4d2b: mov rbp, rsp
    rbp = v2783;

    // 0x1409d4d35: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409d4d40: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409d4d49: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1409d4d5b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1409d4d63: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v2744;

    // 0x1409d4d8e: mov rsi, rdx
    rsi = v2892;

    // 0x1409d4d9c: mov r11, rcx
    r11 = v2857;

    // 0x1409d4d9f: mov r8, rcx
    r8 = v2857;

    // 0x1409d4dcd: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1409d4dda: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1409d4de6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1409d4df2: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1409d4e01: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1409d4e09: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1409d4e15: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1409d4e24: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1409d4e33: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1409d4e42: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1409d4e89: mov rax, rdi
    rax = v2859;

    // 0x1409d4ec4: mov r14, r13
    r14 = v3026;

    // 0x1409d4ec7: xor r14, r9
    r14 = v3215;

    // 0x1409d4ece: mov rdx, r14
    rdx = v3226;

    // 0x1409d4edd: mov r10, r14
    r10 = v3226;

    // 0x1409d4f08: mov rdx, r13
    rdx = v3026;

    // 0x1409d4f0b: xor rdx, r15
    rdx = v3286;

    // 0x1409d4f12: mov rax, rdx
    rax = v3308;

    // 0x1409d4f19: mov r12, rdx
    r12 = v3308;

    // 0x1409d4f2d: xor r12, rdx
    r12 = v3308;

    // 0x1409d4f41: mov r14, r13
    r14 = v3026;

    // 0x1409d4f44: xor r14, r9
    r14 = v3370;

    // 0x1409d4f4b: mov rdx, r14
    rdx = v3381;

    // 0x1409d4f52: mov r15, r14
    r15 = v3381;

    // 0x1409d4f8d: imul rsi, qword ptr [rbp - 0x10]
    rsi = v3169;

    // 0x1409d4faa: mov r14, r13
    r14 = v3026;

    // 0x1409d4fad: xor r14, r10
    r14 = v3502;

    // 0x1409d4fb4: mov rdx, r14
    rdx = v3513;

    // 0x1409d4fbb: mov r15, r14
    r15 = v3513;

    // 0x1409d5005: add rcx, r8
    rcx = v3614;

    // 0x1409d5008: mov r11, rcx
    r11 = v3626;

    // 0x1409d5010: mov rdi, r13
    rdi = v3026;

    // 0x1409d5013: mov r14, r13
    r14 = v3026;

    // 0x1409d5019: mov rdx, r13
    rdx = v3026;

    // 0x1409d502e: mov r15, r8
    r15 = v3676;

    // 0x1409d503c: add r15, r9
    r15 = v3689;

    // 0x1409d5046: mov rax, r12
    rax = v3701;

    // 0x1409d504d: add rax, r15
    rax = v3693;

    // 0x1409d506a: mov r13, rax
    r13 = v3714;

    // 0x1409d5070: add r13, r13
    r13 = v3742;

    // 0x1409d5073: add rax, r10
    rax = v3738;

    // 0x1409d5076: mov rsi, rax
    rsi = v3757;

    // 0x1409d5079: sub rax, r13
    rax = v3757;

    // 0x1409d50ca: mov rdi, rcx
    rdi = v3731;

    // 0x1409d5119: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3157;

    // 0x1409d5127: mov r10, rdi
    r10 = v4013;

    // 0x1409d513b: mov rax, qword ptr [rbp - 0x30]
    rax = v2818;

    // 0x1409d513f: mov r15, rax
    r15 = v4062;

    // 0x1409d5142: xor r15, r9
    r15 = t1;

    // 0x1409d5145: imul r15, r9
    r15 = t2;

    // 0x1409d5149: mov rsi, r15
    rsi = v4073;

    // 0x1409d514c: shr rsi, 0x3c
    rsi = t3;

    // 0x1409d5158: mov rdi, r15
    rdi = v4073;

    // 0x1409d515d: shr rdi, cl
    rdi = t4;

    // 0x1409d5160: mov ecx, esi
    rcx = t5;

    // 0x1409d5162: shr rdi, cl
    rdi = t6;

    // 0x1409d5172: xor rdi, r15
    rdi = t7;

    // 0x1409d5175: imul rdi, r9
    rdi = t8;

    // 0x1409d5183: mov r9, rax
    r9 = v4062;

    // 0x1409d5186: xor r9, r8
    r9 = t9;

    // 0x1409d5189: imul r9, r8
    r9 = t10;

    // 0x1409d518d: mov rsi, r9
    rsi = v4156;

    // 0x1409d5190: shr rsi, 0x3c
    rsi = t11;

    // 0x1409d5194: mov r15, r9
    r15 = v4156;

    // 0x1409d5199: shr r15, cl
    r15 = t12;

    // 0x1409d519c: mov ecx, esi
    rcx = t13;

    // 0x1409d519e: shr r15, cl
    r15 = t14;

    // 0x1409d51a1: xor r15, r9
    r15 = t15;

    // 0x1409d51a4: imul r15, r8
    r15 = t16;

    // 0x1409d51a8: xor r15, rdi
    r15 = t17;

    // 0x1409d51b5: add r8, r15
    r8 = t18;

    // 0x1409d51c2: mov r15, rax
    r15 = v4062;

    // 0x1409d51c5: xor r15, r9
    r15 = t19;

    // 0x1409d51c8: imul r15, r9
    r15 = t20;

    // 0x1409d51cc: mov rsi, r15
    rsi = v4229;

    // 0x1409d51cf: shr rsi, 0x3c
    rsi = t21;

    // 0x1409d51d3: mov r12, r15
    r12 = v4229;

    // 0x1409d51d8: shr r12, cl
    r12 = t22;

    // 0x1409d51db: mov ecx, esi
    rcx = t23;

    // 0x1409d51dd: shr r12, cl
    r12 = t24;

    // 0x1409d51e0: xor r12, r15
    r12 = t25;

    // 0x1409d51e3: imul r12, r9
    r12 = t26;

    // 0x1409d51e7: xor r12, rdi
    r12 = t27;

    // 0x1409d51f4: xor r15, r12
    r15 = t28;

    // 0x1409d5201: mov r12, rax
    r12 = v4062;

    // 0x1409d5204: xor r12, r9
    r12 = t29;

    // 0x1409d5207: imul r12, r9
    r12 = t30;

    // 0x1409d520b: mov rsi, r12
    rsi = v4301;

    // 0x1409d520e: shr rsi, 0x3c
    rsi = t31;

    // 0x1409d5212: mov r13, r12
    r13 = v4301;

    // 0x1409d5217: shr r13, cl
    r13 = t32;

    // 0x1409d521a: mov ecx, esi
    rcx = t33;

    // 0x1409d521c: shr r13, cl
    r13 = t34;

    // 0x1409d521f: xor r13, r12
    r13 = t35;

    // 0x1409d5222: imul r13, r9
    r13 = t36;

    // 0x1409d5226: xor r13, rdi
    r13 = t37;

    // 0x1409d5233: xor rcx, r13
    rcx = t38;

    // 0x1409d523b: add r11, r10
    r11 = v4047;

    // 0x1409d5241: or rcx, r15
    rcx = t39;

    // 0x1409d5244: sete r9b
    r9 = t40;

    // 0x1409d5252: mov r12, rax
    r12 = v4062;

    // 0x1409d5255: xor r12, r15
    r12 = t41;

    // 0x1409d5258: imul r12, r15
    r12 = t42;

    // 0x1409d525c: mov rsi, r12
    rsi = v4401;

    // 0x1409d525f: shr rsi, 0x3c
    rsi = t43;

    // 0x1409d5263: mov r13, r12
    r13 = v4401;

    // 0x1409d5268: shr r13, cl
    r13 = t44;

    // 0x1409d526b: mov ecx, esi
    rcx = t45;

    // 0x1409d526d: shr r13, cl
    r13 = t46;

    // 0x1409d5270: xor r13, r12
    r13 = t47;

    // 0x1409d5273: imul r13, r15
    r13 = t48;

    // 0x1409d5277: xor r13, rdi
    r13 = t49;

    // 0x1409d5289: sete dil
    rdi = t50;

    // 0x1409d528d: and edi, r9d
    rdi = t51;

    // 0x1409d5290: imul rdi, r8
    rdi = t52;

    // 0x1409d52b2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3054;

    // 0x1409d52b9: mov r15, r9
    r15 = v4505;

    // 0x1409d52bc: xor r15, r10
    r15 = t53;

    // 0x1409d52bf: imul r15, r10
    r15 = t54;

    // 0x1409d52c3: mov rsi, r15
    rsi = v4516;

    // 0x1409d52c6: shr rsi, 0x3c
    rsi = t55;

    // 0x1409d52d2: mov r8, r15
    r8 = v4516;

    // 0x1409d52d7: shr r8, cl
    r8 = t56;

    // 0x1409d52da: mov ecx, esi
    rcx = t57;

    // 0x1409d52dc: shr r8, cl
    r8 = t58;

    // 0x1409d52e9: mov rsi, r9
    rsi = v4505;

    // 0x1409d52ec: mov r14, r9
    r14 = v4505;

    // 0x1409d52ef: xor rsi, rax
    rsi = t59;

    // 0x1409d52f2: imul rsi, rax
    rsi = t60;

    // 0x1409d52f6: mov r9, rsi
    r9 = v4580;

    // 0x1409d52f9: shr r9, 0x3c
    r9 = t61;

    // 0x1409d52fd: mov r12, rsi
    r12 = v4580;

    // 0x1409d5302: shr r12, cl
    r12 = t62;

    // 0x1409d5305: mov ecx, r9d
    rcx = t63;

    // 0x1409d5308: shr r12, cl
    r12 = t64;

    // 0x1409d530b: xor r8, r15
    r8 = t65;

    // 0x1409d530e: imul r8, r10
    r8 = t66;

    // 0x1409d5312: xor r12, rsi
    r12 = t67;

    // 0x1409d5315: imul r12, rax
    r12 = t68;

    // 0x1409d5319: xor r12, r8
    r12 = t69;

    // 0x1409d5326: mov r9, r14
    r9 = v4571;

    // 0x1409d5329: xor r9, rax
    r9 = t70;

    // 0x1409d532c: imul r9, rax
    r9 = t71;

    // 0x1409d5330: mov rsi, r9
    rsi = v4654;

    // 0x1409d5333: shr rsi, 0x3c
    rsi = t72;

    // 0x1409d5337: mov r10, r9
    r10 = v4654;

    // 0x1409d533c: shr r10, cl
    r10 = t73;

    // 0x1409d533f: mov ecx, esi
    rcx = t74;

    // 0x1409d5341: shr r10, cl
    r10 = t75;

    // 0x1409d534e: xor rcx, r12
    rcx = t76;

    // 0x1409d5351: xor r10, r9
    r10 = t77;

    // 0x1409d5354: imul r10, rax
    r10 = t78;

    // 0x1409d5358: xor r10, r8
    r10 = t79;

    // 0x1409d5365: xor rax, r10
    rax = t80;

    // 0x1409d537f: sub r12, rdi
    r12 = t81;

    // 0x1409d5382: add r12, 0x7121f
    r12 = t82;

    // 0x1409d5389: imul r12, rsi
    r12 = v4756;

    // 0x1409d538d: or rax, rcx
    rax = t83;

    // 0x1409d5390: sete al
    rax = t84;

    // 0x1409d539d: mov r10, r14
    r10 = v4571;

    // 0x1409d53a0: xor r10, r9
    r10 = t85;

    // 0x1409d53a3: imul r10, r9
    r10 = t86;

    // 0x1409d53a7: mov rsi, r10
    rsi = v4788;

    // 0x1409d53aa: shr rsi, 0x3c
    rsi = t87;

    // 0x1409d53ae: mov r15, r10
    r15 = v4788;

    // 0x1409d53b3: shr r15, cl
    r15 = t88;

    // 0x1409d53b6: mov ecx, esi
    rcx = t89;

    // 0x1409d53b8: shr r15, cl
    r15 = t90;

    // 0x1409d53bf: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3791;

    // 0x1409d53c7: xor r15, r10
    r15 = t91;

    // 0x1409d53ca: imul r15, r9
    r15 = t92;

    // 0x1409d53ce: and r13b, al
    r13 = t93;

    // 0x1409d53d1: xor r15, r8
    r15 = t94;

    // 0x1409d53e6: sete cl
    rcx = t95;

    // 0x1409d53e9: movzx eax, r13b
    rax = t96;

    // 0x1409d53ed: and ecx, eax
    rcx = t97;

    // 0x1409d53ef: mov r10, rcx
    r10 = v4881;

    // 0x1409d5400: mov r9, r14
    r9 = v4571;

    // 0x1409d5403: mov r15, r14
    r15 = v4571;

    // 0x1409d5406: xor r9, rax
    r9 = t98;

    // 0x1409d5409: imul r9, rax
    r9 = t99;

    // 0x1409d540d: mov rsi, r9
    rsi = v4914;

    // 0x1409d5410: shr rsi, 0x3c
    rsi = t100;

    // 0x1409d5414: mov r11, r9
    r11 = v4914;

    // 0x1409d5419: shr r11, cl
    r11 = t101;

    // 0x1409d541c: mov ecx, esi
    rcx = t102;

    // 0x1409d541e: shr r11, cl
    r11 = t103;

    // 0x1409d5421: xor r11, r9
    r11 = t104;

    // 0x1409d5424: imul r11, rax
    r11 = t105;

    // 0x1409d5428: xor r11, r8
    r11 = t106;

    // 0x1409d5432: add r12, rdi
    r12 = t107;

    // 0x1409d5435: mov rcx, r11
    rcx = v4959;

    // 0x1409d5438: sub rcx, r12
    rcx = t108;

    // 0x1409d5445: add r14, rcx
    r14 = t109;

    // 0x1409d5448: imul r14, r10
    r14 = t110;

    // 0x1409d544c: add r14, r12
    r14 = t111;

    // 0x1409d5459: mov rax, qword ptr [rbp - 0x28]
    rax = v2970;

    // 0x1409d545d: mov r9, rax
    r9 = v5019;

    // 0x1409d5460: xor r9, rdi
    r9 = t112;

    // 0x1409d5463: imul r9, rdi
    r9 = t113;

    // 0x1409d5467: mov rsi, r9
    rsi = v5030;

    // 0x1409d546a: shr rsi, 0x3c
    rsi = t114;

    // 0x1409d5476: mov r8, r9
    r8 = v5030;

    // 0x1409d547b: shr r8, cl
    r8 = t115;

    // 0x1409d547e: mov ecx, esi
    rcx = t116;

    // 0x1409d5480: shr r8, cl
    r8 = t117;

    // 0x1409d5483: xor r8, r9
    r8 = t118;

    // 0x1409d5486: imul r8, rdi
    r8 = t119;

    // 0x1409d5494: mov r9, rax
    r9 = v5019;

    // 0x1409d5497: xor r9, rdi
    r9 = t120;

    // 0x1409d549a: imul r9, rdi
    r9 = t121;

    // 0x1409d549e: mov rsi, r9
    rsi = v5103;

    // 0x1409d54a1: shr rsi, 0x3c
    rsi = t122;

    // 0x1409d54a5: mov r10, r9
    r10 = v5103;

    // 0x1409d54aa: shr r10, cl
    r10 = t123;

    // 0x1409d54ad: mov ecx, esi
    rcx = t124;

    // 0x1409d54af: shr r10, cl
    r10 = t125;

    // 0x1409d54b2: xor r10, r9
    r10 = t126;

    // 0x1409d54b5: imul r10, rdi
    r10 = t127;

    // 0x1409d54b9: xor r10, r8
    r10 = t128;

    // 0x1409d54c6: xor r9, r10
    r9 = t129;

    // 0x1409d54d3: mov r10, rax
    r10 = v5019;

    // 0x1409d54d6: xor r10, rdi
    r10 = t130;

    // 0x1409d54d9: imul r10, rdi
    r10 = t131;

    // 0x1409d54dd: mov rsi, r10
    rsi = v5175;

    // 0x1409d54e0: shr rsi, 0x3c
    rsi = t132;

    // 0x1409d54e4: mov r11, r10
    r11 = v5175;

    // 0x1409d54e9: shr r11, cl
    r11 = t133;

    // 0x1409d54ec: mov ecx, esi
    rcx = t134;

    // 0x1409d54ee: shr r11, cl
    r11 = t135;

    // 0x1409d54f1: xor r11, r10
    r11 = t136;

    // 0x1409d54f4: imul r11, rdi
    r11 = t137;

    // 0x1409d54f8: xor r11, r8
    r11 = t138;

    // 0x1409d5505: xor r10, r11
    r10 = t139;

    // 0x1409d5508: mov rsi, rbx
    rsi = v4022;

    // 0x1409d5515: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3135;

    // 0x1409d5526: sub rdi, r14
    rdi = t140;

    // 0x1409d5530: imul rdi, rcx
    rdi = v5264;

    // 0x1409d5534: or r10, r9
    r10 = t141;

    // 0x1409d553e: sete r9b
    r9 = t142;

    // 0x1409d5542: and r9b, sil
    r9 = t143;

    // 0x1409d554f: mov r11, rax
    r11 = v5019;

    // 0x1409d5552: xor r11, r10
    r11 = t144;

    // 0x1409d5555: imul r11, r10
    r11 = t145;

    // 0x1409d5559: mov rsi, r11
    rsi = v5327;

    // 0x1409d555c: shr rsi, 0x3c
    rsi = t146;

    // 0x1409d5560: mov rbx, r11
    rbx = v5327;

    // 0x1409d5565: shr rbx, cl
    rbx = t147;

    // 0x1409d5568: mov ecx, esi
    rcx = t148;

    // 0x1409d556a: shr rbx, cl
    rbx = t149;

    // 0x1409d556d: xor rbx, r11
    rbx = t150;

    // 0x1409d5570: imul rbx, r10
    rbx = t151;

    // 0x1409d5574: xor rbx, r8
    rbx = t152;

    // 0x1409d5583: xor rsi, rbx
    rsi = t153;

    // 0x1409d558d: sete cl
    rcx = t154;

    // 0x1409d5590: mov rbx, rcx
    rbx = v5406;

    // 0x1409d559d: xor rax, r10
    rax = t155;

    // 0x1409d55a0: imul rax, r10
    rax = t156;

    // 0x1409d55a4: mov rsi, rax
    rsi = v5419;

    // 0x1409d55a7: shr rsi, 0x3c
    rsi = t157;

    // 0x1409d55ab: mov r11, rax
    r11 = v5419;

    // 0x1409d55b0: shr r11, cl
    r11 = t158;

    // 0x1409d55b3: mov ecx, esi
    rcx = t159;

    // 0x1409d55b5: shr r11, cl
    r11 = t160;

    // 0x1409d55b8: movzx ecx, r9b
    rcx = t161;

    // 0x1409d55bc: and ebx, ecx
    rbx = t162;

    // 0x1409d55c2: xor r11, rax
    r11 = t163;

    // 0x1409d55c5: imul r11, r10
    r11 = t164;

    // 0x1409d55c9: xor r11, r8
    r11 = t165;

    // 0x1409d55d3: mov r9, r11
    r9 = v5487;

    // 0x1409d55d6: sub r9, r14
    r9 = t166;

    // 0x1409d55d9: sub r9, rdi
    r9 = t167;

    // 0x1409d55e6: mov rax, r15
    rax = v4905;

    // 0x1409d55e9: xor r15, r10
    r15 = t168;

    // 0x1409d55ec: imul r15, r10
    r15 = t169;

    // 0x1409d55f0: mov rdx, r15
    rdx = v5534;

    // 0x1409d55f3: shr rdx, 0x3c
    rdx = t170;

    // 0x1409d55f7: mov rsi, r15
    rsi = v5534;

    // 0x1409d5601: shr rsi, cl
    rsi = t171;

    // 0x1409d5604: mov ecx, edx
    rcx = t172;

    // 0x1409d5606: shr rsi, cl
    rsi = t173;

    // 0x1409d5613: add r8, r9
    r8 = t174;

    // 0x1409d5620: mov r11, rax
    r11 = v5525;

    // 0x1409d5623: xor r11, r9
    r11 = t175;

    // 0x1409d5626: imul r11, r9
    r11 = t176;

    // 0x1409d562a: mov rdx, r11
    rdx = v5591;

    // 0x1409d562d: shr rdx, 0x3c
    rdx = t177;

    // 0x1409d5631: mov r12, r11
    r12 = v5591;

    // 0x1409d5637: shr r12, cl
    r12 = t178;

    // 0x1409d563a: mov ecx, edx
    rcx = t179;

    // 0x1409d563c: shr r12, cl
    r12 = t180;

    // 0x1409d563f: xor rsi, r15
    rsi = t181;

    // 0x1409d5642: imul rsi, r10
    rsi = t182;

    // 0x1409d5646: xor r12, r11
    r12 = t183;

    // 0x1409d5649: imul r12, r9
    r12 = t184;

    // 0x1409d564d: xor r12, rsi
    r12 = t185;

    // 0x1409d565a: mov rbx, rax
    rbx = v5525;

    // 0x1409d565d: xor rbx, r11
    rbx = t186;

    // 0x1409d5660: imul rbx, r11
    rbx = t187;

    // 0x1409d5664: mov rdx, rbx
    rdx = v5665;

    // 0x1409d5667: shr rdx, 0x3c
    rdx = t188;

    // 0x1409d566b: mov r9, rbx
    r9 = v5665;

    // 0x1409d5671: shr r9, cl
    r9 = t189;

    // 0x1409d5674: mov ecx, edx
    rcx = t190;

    // 0x1409d5676: shr r9, cl
    r9 = t191;

    // 0x1409d5683: xor r10, r12
    r10 = t192;

    // 0x1409d5686: xor r9, rbx
    r9 = t193;

    // 0x1409d5689: imul r9, r11
    r9 = t194;

    // 0x1409d568d: xor r9, rsi
    r9 = t195;

    // 0x1409d569a: xor rax, r11
    rax = t196;

    // 0x1409d569d: imul rax, r11
    rax = t197;

    // 0x1409d56a1: mov rdx, rax
    rdx = v5735;

    // 0x1409d56a4: shr rdx, 0x3c
    rdx = t198;

    // 0x1409d56a8: mov rbx, rax
    rbx = v5735;

    // 0x1409d56ae: shr rbx, cl
    rbx = t199;

    // 0x1409d56b1: mov ecx, edx
    rcx = t200;

    // 0x1409d56b3: shr rbx, cl
    rbx = t201;

    // 0x1409d56c0: xor rcx, r9
    rcx = t202;

    // 0x1409d56c3: or rcx, r10
    rcx = t203;

    // 0x1409d56c6: xor rbx, rax
    rbx = t204;

    // 0x1409d56c9: imul rbx, r11
    rbx = t205;

    // 0x1409d56cd: xor rbx, rsi
    rbx = t206;

    // 0x1409d56da: xor rdx, rbx
    rdx = t207;

    // 0x1409d56dd: mov r15, qword ptr [rbp - 0x10]
    r15 = v5458;

    // 0x1409d56e1: imul r8, r15
    r8 = t208;

    // 0x1409d56e5: mov r10, qword ptr [rbp - 0x18]
    r10 = v2892;

    // 0x1409d56ef: lea rsi, [rdi + r8]
    rsi = t209;

    // 0x1409d56f3: add rsi, r14
    rsi = t210;

    // 0x1409d5700: sub r9, rsi
    r9 = t211;

    // 0x1409d570e: or rdx, rcx
    rdx = t212;

    // 0x1409d5716: sete bl
    rbx = t213;

    // 0x1409d5719: or ebx, dword ptr [rbp - 0x40]
    rbx = t214;

    // 0x1409d5729: mov r11, qword ptr [rbp - 0x68]
    r11 = v3026;

    // 0x1409d572d: xor r11, r10
    r11 = v5892;

    // 0x1409d5734: mov rdx, r11
    rdx = v5903;

    // 0x1409d573b: mov r12, r11
    r12 = v5903;

    // 0x1409d5757: mov rcx, r12
    rcx = v5947;

    // 0x1409d575a: sub rcx, r14
    rcx = t215;

    // 0x1409d575d: sub rcx, rdi
    rcx = t216;

    // 0x1409d5760: sub rcx, r8
    rcx = t217;

    // 0x1409d5763: sub rcx, r9
    rcx = v5972;

    // 0x1409d5770: add rax, rcx
    rax = t218;

    // 0x1409d5773: add rsi, qword ptr [rbp - 0x88]
    rsi = t219;

    // 0x1409d577a: add rsi, r9
    rsi = v5998;

    // 0x1409d5787: add rcx, rsi
    rcx = t220;

    // 0x1409d578e: add rcx, rax
    rcx = v6016;

    // 0x1409d579f: mov rax, qword ptr [rbp - 0x30]
    rax = v2818;

    // 0x1409d57a3: imul r13, rax
    r13 = t221;

    // 0x1409d57a7: mov r9, qword ptr [rbp - 0x78]
    r9 = v3028;

    // 0x1409d57ab: sub rax, r9
    rax = t222;

    // 0x1409d57ae: mov cl, byte ptr [rbp - 1]
    rcx = t223;

    // 0x1409d57b1: mov r8b, byte ptr [rbp - 3]
    r8 = t224;

    // 0x1409d57b5: or cl, r8b
    rcx = t223;

    // 0x1409d57c0: or rsi, r15
    rsi = v5812;

    // 0x1409d57c3: imul rsi, rax
    rsi = t225;

    // 0x1409d57d1: mov r15, qword ptr [rbp - 0x58]
    r15 = v3157;

    // 0x1409d57e2: mov r14, qword ptr [rbp - 0xc8]
    r14 = v2857;

    // 0x1409d57ef: mov rdi, rax
    rdi = v6121;

    // 0x1409d57f2: sub rdi, r9
    rdi = t226;

    // 0x1409d57f5: sub rdi, rsi
    rdi = t227;

    // 0x1409d57f8: add rsi, r9
    rsi = t228;

    // 0x1409d57fb: mov r10, qword ptr [rbp - 0x28]
    r10 = v5849;

    // 0x1409d5803: sub r13, rsi
    r13 = t229;

    // 0x1409d5806: add rsi, rdi
    rsi = v6147;

    // 0x1409d5809: sub r13, rdi
    r13 = v6161;

    // 0x1409d580c: mov r9, rbx
    r9 = v5885;

    // 0x1409d5813: add r13, rsi
    r13 = v6169;

    // 0x1409d5820: mov rsi, qword ptr [rbp - 0x48]
    rsi = v2831;

    // 0x1409d5824: imul rdi, rsi
    rdi = t230;

    // 0x1409d582c: add rdi, rsi
    rdi = v6201;

    // 0x1409d583d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2844;

    // 0x1409d5849: add rdi, rsi
    rdi = v6232;

    // 0x1409d585a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3013;

    // 0x1409d5861: imul rdi, rsi
    rdi = t231;

    // 0x1409d5869: add rdi, rsi
    rdi = v6263;

    // 0x1409d5870: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5388;

    // 0x1409d5877: or rsi, qword ptr [rbp - 0x98]
    rsi = t232;

    // 0x1409d587e: setne bl
    rbx = t233;

    // 0x1409d5881: or bl, r8b
    rbx = t233;

    // 0x1409d5884: and dl, bl
    rdx = t234;

    // 0x1409d5889: or bl, dl
    rbx = t234;

    // 0x1409d5895: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3026;

    // 0x1409d589d: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4013;

    // 0x1409d58a7: movzx esi, bl
    rsi = t235;

    // 0x1409d58aa: imul rdx, rsi
    rdx = t236;

    // 0x1409d58b1: sub r8, rdx
    r8 = t237;

    // 0x1409d58b8: add r8, rdx
    r8 = v6348;

    // 0x1409d58bb: add r8, rdi
    r8 = t238;

    // 0x1409d58be: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3028;

    // 0x1409d58c2: sub rdx, r14
    rdx = t239;

    // 0x1409d58c5: sub rdx, rcx
    rdx = t240;

    // 0x1409d58d2: add rcx, rdx
    rcx = t241;

    // 0x1409d58d5: mov dl, byte ptr [rbp - 1]
    rdx = t242;

    // 0x1409d58d8: or dl, byte ptr [rbp - 4]
    rdx = t243;

    // 0x1409d58e3: or r14, r9
    r14 = v6427;

    // 0x1409d58ea: imul r14, rcx
    r14 = v6408;

    // 0x1409d58ee: add r14, rax
    r14 = t244;

    // 0x1409d58fe: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3080;

    // 0x1409d5915: imul rax, qword ptr [rbp - 0x70]
    rax = v6485;

    // 0x1409d5927: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3041;

    // 0x1409d592e: imul r11, rcx
    r11 = t245;

    // 0x1409d5932: sub rcx, rax
    rcx = t246;

    // 0x1409d5935: or r10, qword ptr [rbp - 0x38]
    r10 = v5272;

    // 0x1409d5939: or r10, qword ptr [rbp - 0x20]
    r10 = t247;

    // 0x1409d593d: or r10, qword ptr [rbp - 0x10]
    r10 = t248;

    // 0x1409d5941: imul r10, rcx
    r10 = t249;

    // 0x1409d5945: sub r11, rax
    r11 = t250;

    // 0x1409d5948: add rax, r10
    rax = t251;

    // 0x1409d594b: sub r11, r10
    r11 = t252;

    // 0x1409d5952: add r11, rax
    r11 = v6554;

    // 0x1409d5955: mov r10, qword ptr [rbp - 0x60]
    r10 = v2987;

    // 0x1409d5959: mov eax, r10d
    rax = t253;

    // 0x1409d595c: and eax, 0x9eff14d
    rax = t254;

    // 0x1409d5961: add eax, eax
    rax = t255;

    // 0x1409d5968: lea edi, [r10 + rcx]
    rdi = t256;

    // 0x1409d5971: and edi, ebx
    rdi = t257;

    // 0x1409d5973: neg eax
    rax = t258;

    // 0x1409d5975: lea r15d, [r10 + rax]
    r15 = t259;

    // 0x1409d5979: add r15d, 0x19eff14d
    r15 = t260;

    // 0x1409d5980: and r15d, ebx
    r15 = t261;

    // 0x1409d5983: mov rsi, r10
    rsi = v6582;

    // 0x1409d5986: shr rsi, 0x1d
    rsi = t262;

    // 0x1409d598a: mov rdx, r10
    rdx = v6582;

    // 0x1409d598d: shr rdx, 0x1c
    rdx = t263;

    // 0x1409d5991: and edx, 0x1286092d
    rdx = t264;

    // 0x1409d599b: setb al
    rax = t265;

    // 0x1409d59a3: seta cl
    rcx = t266;

    // 0x1409d59a6: add esi, eax
    rsi = t267;

    // 0x1409d59ad: lea r9d, [rsi + rdi]
    r9 = t268;

    // 0x1409d59b1: mov edi, r9d
    rdi = t268;

    // 0x1409d59b4: and edi, ebx
    rdi = t269;

    // 0x1409d59b6: sub r9d, edx
    r9 = t270;

    // 0x1409d59b9: sub r9d, ecx
    r9 = t271;

    // 0x1409d59bc: and ebx, r9d
    rbx = t272;

    // 0x1409d59bf: shl r9, 0x1d
    r9 = t273;

    // 0x1409d59c3: or r15, r9
    r15 = t274;

    // 0x1409d59c6: mov r9, r10
    r9 = v6582;

    // 0x1409d59c9: shr r10, 0x3a
    r10 = t275;

    // 0x1409d59cd: shr r9, 0x39
    r9 = t276;

    // 0x1409d59d1: and r9b, 0x37
    r9 = t277;

    // 0x1409d59e2: setb r9b
    r9 = t278;

    // 0x1409d59ec: sete sil
    rsi = t279;

    // 0x1409d59f0: and al, sil
    rax = t280;

    // 0x1409d59f3: or al, r9b
    rax = t281;

    // 0x1409d59f8: mov r9, qword ptr [rbp - 0xe8]
    r9 = v2673;

    // 0x1409d59ff: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6028;

    // 0x1409d5a0a: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6211;

    // 0x1409d5a12: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6242;

    // 0x1409d5a1a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6273;

    // 0x1409d5a3a: seta bl
    rbx = t282;

    // 0x1409d5a3d: add edx, ecx
    rdx = t283;

    // 0x1409d5a3f: neg edx
    rdx = t284;

    // 0x1409d5a47: sete dl
    rdx = t285;

    // 0x1409d5a4a: and cl, dl
    rcx = t286;

    // 0x1409d5a4c: or cl, bl
    rcx = t287;

    // 0x1409d5a4e: add cl, byte ptr [rbp - 0x60]
    rcx = t288;

    // 0x1409d5a51: add al, r10b
    rax = t289;

    // 0x1409d5a54: sub al, cl
    rax = t290;

    // 0x1409d5a60: and rcx, r15
    rcx = t291;

    // 0x1409d5a63: add al, 0x1b
    rax = t292;

    // 0x1409d5a65: movzx eax, al
    rax = t293;

    // 0x1409d5a68: shl rax, 0x3a
    rax = t294;

    // 0x1409d5a6c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3067;

    // 0x1409d5a73: sub rcx, rdx
    rcx = t295;

    // 0x1409d5a76: add rcx, rax
    rcx = t296;

    // 0x1409d5a79: mov r11, qword ptr [rbp - 0x28]
    r11 = v5849;

    // 0x1409d5a8b: imul rax, rdx
    rax = t297;

    // 0x1409d5a8f: add rdx, rcx
    rdx = v7042;

    // 0x1409d5a92: sub rax, rcx
    rax = v7068;

    // 0x1409d5a95: mov rbx, qword ptr [rbp - 0x40]
    rbx = v6185;

    // 0x1409d5a9d: add rax, rdx
    rax = v7072;

    // 0x1409d5ab1: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x1409d5abb: add rax, qword ptr [rbp - 0xb8]
    rax = t298;

    // 0x1409d5ac2: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4881;

    // 0x1409d5ac6: imul rax, rdi
    rax = t299;

    // 0x1409d5ad4: sub rcx, rax
    rcx = t300;

    // 0x1409d5ad7: mov r10, qword ptr [rbp - 0x10]
    r10 = v5458;

    // 0x1409d5adb: imul rcx, r10
    rcx = t301;

    // 0x1409d5ae2: sub r12, rax
    r12 = t302;

    // 0x1409d5ae5: sub r12, rcx
    r12 = t303;

    // 0x1409d5af2: add rdx, r12
    rdx = t304;

    // 0x1409d5af5: add rcx, rax
    rcx = t305;

    // 0x1409d5b02: add rax, rcx
    rax = t306;

    // 0x1409d5b09: add rax, rdx
    rax = v7199;

    // 0x1409d5b1d: add rax, qword ptr [rbp - 0xa8]
    rax = t307;

    // 0x1409d5b31: imul rax, r10
    rax = t308;

    // 0x1409d5b35: add rcx, rax
    rcx = t309;

    // 0x1409d5b3f: mov r8, qword ptr [rbp - 0x70]
    r8 = v4733;

    // 0x1409d5b43: mov rax, r8
    rax = v7273;

    // 0x1409d5b50: imul r8, rcx
    r8 = v7277;

    // 0x1409d5b61: imul rcx, rdi
    rcx = t310;

    // 0x1409d5b65: sub r8, rcx
    r8 = t311;

    // 0x1409d5b72: add rdx, r8
    rdx = t312;

    // 0x1409d5b75: imul rdx, qword ptr [rbp - 0x38]
    rdx = v7307;

    // 0x1409d5b84: imul rax, rsi
    rax = v7319;

    // 0x1409d5b88: sub r8, rdx
    r8 = t313;

    // 0x1409d5b8b: add rsi, r8
    rsi = t314;

    // 0x1409d5b8e: imul rsi, r10
    rsi = t315;

    // 0x1409d5b92: sub r8, rsi
    r8 = t316;

    // 0x1409d5b9f: add rdi, r8
    rdi = t317;

    // 0x1409d5ba6: sub r8, rdi
    r8 = v7345;

    // 0x1409d5ba9: mov r10, r8
    r10 = v7367;

    // 0x1409d5bb6: add r8, r10
    r8 = t318;

    // 0x1409d5bc1: add rax, rcx
    rax = t319;

    // 0x1409d5bc4: add rax, rdx
    rax = t320;

    // 0x1409d5bc7: add rax, rsi
    rax = t321;

    // 0x1409d5bca: add rax, rdi
    rax = v7415;

    // 0x1409d5bcd: add rax, r8
    rax = v7423;

    // 0x1409d5bda: add rcx, rax
    rcx = t322;

    // 0x1409d5bdd: add rcx, qword ptr [rbp - 0x18]
    rcx = t323;

    // 0x1409d5be1: mov r12, r9
    r12 = v6849;

    // 0x1409d5beb: pop rbp
    rbp = v2057;

    // 0x140452ccd: mov rsp, r12
    rsp = v7457;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6191;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6875;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6888;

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
    r9 = v6901;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6380;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6456;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6574;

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
    rdx = v7094;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140452cdd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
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
    *(uint8_t*)0x7fff001fee77 = t331;
    *(uint8_t*)0x7fff001fee76 = t332;
    *(uint8_t*)0x7fff001fee75 = t333;
    *(uint8_t*)0x7fff001fee74 = t334;
    *(uint8_t*)0x7fff001fee73 = t335;
    *(uint8_t*)0x7fff001fee72 = t336;
    *(uint8_t*)0x7fff001fee71 = t337;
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
    *(uint8_t*)0x7fff001fee97 = t338;
    *(uint8_t*)0x7fff001fee96 = t339;
    *(uint8_t*)0x7fff001fee95 = t340;
    *(uint8_t*)0x7fff001fee94 = t341;
    *(uint8_t*)0x7fff001fee93 = t342;
    *(uint8_t*)0x7fff001fee92 = t343;
    *(uint8_t*)0x7fff001fee91 = t344;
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
    *(uint8_t*)0x7fff001feecf = t345;
    *(uint8_t*)0x7fff001feece = t346;
    *(uint8_t*)0x7fff001feecd = t347;
    *(uint8_t*)0x7fff001feecc = t348;
    *(uint8_t*)0x7fff001feecb = t349;
    *(uint8_t*)0x7fff001feeca = t350;
    *(uint8_t*)0x7fff001feec9 = t351;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t352;
    *(uint8_t*)0x7fff001fee26 = t353;
    *(uint8_t*)0x7fff001fee25 = t354;
    *(uint8_t*)0x7fff001fee24 = t355;
    *(uint8_t*)0x7fff001fee23 = t356;
    *(uint8_t*)0x7fff001fee22 = t357;
    *(uint8_t*)0x7fff001fee21 = t358;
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
    *(uint8_t*)0x7fff001fef2f = t359;
    *(uint8_t*)0x7fff001fef2e = t360;
    *(uint8_t*)0x7fff001fef2d = t361;
    *(uint8_t*)0x7fff001fef2c = t362;
    *(uint8_t*)0x7fff001fef2b = t363;
    *(uint8_t*)0x7fff001fef2a = t364;
    *(uint8_t*)0x7fff001fef29 = t365;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t366;
    *(uint8_t*)0x7fff001fef3e = t367;
    *(uint8_t*)0x7fff001fef3d = t368;
    *(uint8_t*)0x7fff001fef3c = t369;
    *(uint8_t*)0x7fff001fef3b = t370;
    *(uint8_t*)0x7fff001fef3a = t371;
    *(uint8_t*)0x7fff001fef39 = t372;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t373;
    *(uint8_t*)0x7fff001fef46 = t374;
    *(uint8_t*)0x7fff001fef45 = t375;
    *(uint8_t*)0x7fff001fef44 = t376;
    *(uint8_t*)0x7fff001fef43 = t377;
    *(uint8_t*)0x7fff001fef42 = t378;
    *(uint8_t*)0x7fff001fef41 = t379;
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
    *(uint8_t*)0x7fff001fef67 = t380;
    *(uint8_t*)0x7fff001fef66 = t381;
    *(uint8_t*)0x7fff001fef65 = t382;
    *(uint8_t*)0x7fff001fef64 = t383;
    *(uint8_t*)0x7fff001fef63 = t384;
    *(uint8_t*)0x7fff001fef62 = t385;
    *(uint8_t*)0x7fff001fef61 = t386;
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
    *(uint8_t*)0x7fff001fef97 = t387;
    *(uint8_t*)0x7fff001fef96 = t388;
    *(uint8_t*)0x7fff001fef95 = t389;
    *(uint8_t*)0x7fff001fef94 = t390;
    *(uint8_t*)0x7fff001fef93 = t391;
    *(uint8_t*)0x7fff001fef92 = t392;
    *(uint8_t*)0x7fff001fef91 = t393;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t394;
    *(uint8_t*)0x7fff001fef9e = t395;
    *(uint8_t*)0x7fff001fef9d = t396;
    *(uint8_t*)0x7fff001fef9c = t397;
    *(uint8_t*)0x7fff001fef9b = t398;
    *(uint8_t*)0x7fff001fef9a = t399;
    *(uint8_t*)0x7fff001fef99 = t400;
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
    *(uint8_t*)0x7fff001fefb7 = t401;
    *(uint8_t*)0x7fff001fefb6 = t402;
    *(uint8_t*)0x7fff001fefb5 = t403;
    *(uint8_t*)0x7fff001fefb4 = t404;
    *(uint8_t*)0x7fff001fefb3 = t405;
    *(uint8_t*)0x7fff001fefb2 = t406;
    *(uint8_t*)0x7fff001fefb1 = t407;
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

    // 0x14047280b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142303d42: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142303d50: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142303d65: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1409d4d2a: push rbp
    *(uint8_t*)0x7fff001fee37 = t380;
    *(uint8_t*)0x7fff001fee36 = t381;
    *(uint8_t*)0x7fff001fee35 = t382;
    *(uint8_t*)0x7fff001fee34 = t383;
    *(uint8_t*)0x7fff001fee33 = t384;
    *(uint8_t*)0x7fff001fee32 = t385;
    *(uint8_t*)0x7fff001fee31 = t386;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409d4d39: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x79;
    *(uint8_t*)0x7fff001fedae = 0xd1;
    *(uint8_t*)0x7fff001fedad = 0xd1;
    *(uint8_t*)0x7fff001fedac = 0xc9;
    *(uint8_t*)0x7fff001fedab = 0x7d;
    *(uint8_t*)0x7fff001fedaa = 0xe5;
    *(uint8_t*)0x7fff001feda9 = 0xfa;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x1409d4d45: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t408;
    *(uint8_t*)0x7fff001fee06 = t409;
    *(uint8_t*)0x7fff001fee05 = t410;
    *(uint8_t*)0x7fff001fee04 = t411;
    *(uint8_t*)0x7fff001fee03 = t412;
    *(uint8_t*)0x7fff001fee02 = t413;
    *(uint8_t*)0x7fff001fee01 = t414;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1409d4d4e: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t415;
    *(uint8_t*)0x7fff001fedee = t416;
    *(uint8_t*)0x7fff001feded = t417;
    *(uint8_t*)0x7fff001fedec = t418;
    *(uint8_t*)0x7fff001fedeb = t419;
    *(uint8_t*)0x7fff001fedea = t420;
    *(uint8_t*)0x7fff001fede9 = t421;
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x1409d4d57: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2844;

    // 0x1409d4d75: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfee3e5138f3408bb;

    // 0x1409d4d78: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1409d4d88: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xfee3e5138f3408bc;

    // 0x1409d4d91: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2892;

    // 0x1409d4da2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2857;

    // 0x1409d4dac: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v2907;

    // 0x1409d4dd2: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t422;
    *(uint8_t*)0x7fff001fee0e = t423;
    *(uint8_t*)0x7fff001fee0d = t424;
    *(uint8_t*)0x7fff001fee0c = t425;
    *(uint8_t*)0x7fff001fee0b = t426;
    *(uint8_t*)0x7fff001fee0a = t427;
    *(uint8_t*)0x7fff001fee09 = t428;
    *(uint64_t*)0x7fff001fee08 = v2970;

    // 0x1409d4de2: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t429;
    *(uint8_t*)0x7fff001fedd6 = t430;
    *(uint8_t*)0x7fff001fedd5 = t431;
    *(uint8_t*)0x7fff001fedd4 = t432;
    *(uint8_t*)0x7fff001fedd3 = t433;
    *(uint8_t*)0x7fff001fedd2 = t434;
    *(uint8_t*)0x7fff001fedd1 = t435;
    *(uint64_t*)0x7fff001fedd0 = v2987;

    // 0x1409d4dee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3000;

    // 0x1409d4dfa: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t436;
    *(uint8_t*)0x7fff001fed66 = t437;
    *(uint8_t*)0x7fff001fed65 = t438;
    *(uint8_t*)0x7fff001fed64 = t439;
    *(uint8_t*)0x7fff001fed63 = t440;
    *(uint8_t*)0x7fff001fed62 = t441;
    *(uint8_t*)0x7fff001fed61 = t442;
    *(uint64_t*)0x7fff001fed60 = v3013;

    // 0x1409d4e11: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t443;
    *(uint8_t*)0x7fff001fedbe = t444;
    *(uint8_t*)0x7fff001fedbd = t445;
    *(uint8_t*)0x7fff001fedbc = t446;
    *(uint8_t*)0x7fff001fedbb = t447;
    *(uint8_t*)0x7fff001fedba = t448;
    *(uint8_t*)0x7fff001fedb9 = t449;
    *(uint64_t*)0x7fff001fedb8 = v3028;

    // 0x1409d4e1d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t450;
    *(uint8_t*)0x7fff001fed56 = t451;
    *(uint8_t*)0x7fff001fed55 = t452;
    *(uint8_t*)0x7fff001fed54 = t453;
    *(uint8_t*)0x7fff001fed53 = t454;
    *(uint8_t*)0x7fff001fed52 = t455;
    *(uint8_t*)0x7fff001fed51 = t456;
    *(uint64_t*)0x7fff001fed50 = v3041;

    // 0x1409d4e2c: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t457;
    *(uint8_t*)0x7fff001fed96 = t458;
    *(uint8_t*)0x7fff001fed95 = t459;
    *(uint8_t*)0x7fff001fed94 = t460;
    *(uint8_t*)0x7fff001fed93 = t461;
    *(uint8_t*)0x7fff001fed92 = t462;
    *(uint8_t*)0x7fff001fed91 = t463;
    *(uint64_t*)0x7fff001fed90 = v3054;

    // 0x1409d4e3b: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t464;
    *(uint8_t*)0x7fff001fed46 = t465;
    *(uint8_t*)0x7fff001fed45 = t466;
    *(uint8_t*)0x7fff001fed44 = t467;
    *(uint8_t*)0x7fff001fed43 = t468;
    *(uint8_t*)0x7fff001fed42 = t469;
    *(uint8_t*)0x7fff001fed41 = t470;
    *(uint64_t*)0x7fff001fed40 = v3067;

    // 0x1409d4e4a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xea;
    *(uint8_t*)0x7fff001fed5e = 0xad;
    *(uint8_t*)0x7fff001fed5d = 0x24;
    *(uint8_t*)0x7fff001fed5c = 0x1f;
    *(uint8_t*)0x7fff001fed5b = 0x28;
    *(uint8_t*)0x7fff001fed5a = 0xd9;
    *(uint8_t*)0x7fff001fed59 = 0x26;
    *(uint64_t*)0x7fff001fed58 = v3080;

    // 0x1409d4e51: mov qword ptr [rdx + r9], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3026;

    // 0x1409d4e5f: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1df7de2879431973;

    // 0x1409d4e62: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1409d4e72: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x1df7de2879431974;

    // 0x1409d4e78: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3135;

    // 0x1409d4ea9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xaf;
    *(uint8_t*)0x7fff001fedde = 0x17;
    *(uint8_t*)0x7fff001feddd = 0xc5;
    *(uint8_t*)0x7fff001feddc = 0x3e;
    *(uint8_t*)0x7fff001feddb = 0xbe;
    *(uint8_t*)0x7fff001fedda = 0xbe;
    *(uint8_t*)0x7fff001fedd9 = 0x5c;
    *(uint64_t*)0x7fff001fedd8 = v3157;

    // 0x1409d4f01: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1409d4f55: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0xf4;

    // 0x1409d4f79: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x6e;
    *(uint8_t*)0x7fff001fed76 = 0x62;
    *(uint8_t*)0x7fff001fed75 = 0x52;
    *(uint8_t*)0x7fff001fed74 = 0x39;
    *(uint8_t*)0x7fff001fed73 = 0x37;
    *(uint8_t*)0x7fff001fed72 = 0xbe;
    *(uint8_t*)0x7fff001fed71 = 0x48;
    *(uint64_t*)0x7fff001fed70 = v3359;

    // 0x1409d4fdc: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x12e7430842c0d38a;

    // 0x1409d4fea: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3578;

    // 0x1409d501c: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3026;

    // 0x1409d5091: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3791;

    // 0x1409d5098: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d50d4: cmp r9, r15
    *(bytes<0>*)<sym> = v3689;

    // 0x1409d50db: cmp rcx, r15
    *(bytes<0>*)<sym> = v3731;

    // 0x1409d50fb: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409d512a: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xe1;
    *(uint8_t*)0x7fff001fed86 = 0x9d;
    *(uint8_t*)0x7fff001fed85 = 0x4d;
    *(uint8_t*)0x7fff001fed84 = 0x24;
    *(uint8_t*)0x7fff001fed83 = 0x66;
    *(uint8_t*)0x7fff001fed82 = 0x3f;
    *(uint8_t*)0x7fff001fed81 = 0xcc;
    *(uint64_t*)0x7fff001fed80 = v4013;

    // 0x1409d5160: mov ecx, esi
    *(bytes<0>*)<sym> = t471;

    // 0x1409d519c: mov ecx, esi
    *(bytes<0>*)<sym> = t472;

    // 0x1409d51db: mov ecx, esi
    *(bytes<0>*)<sym> = t473;

    // 0x1409d521a: mov ecx, esi
    *(bytes<0>*)<sym> = t474;

    // 0x1409d526b: mov ecx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x1409d5286: cmp r13, rcx
    *(bytes<0>*)<sym> = t476;

    // 0x1409d528d: and edi, r9d
    *(bytes<0>*)<sym> = t477;

    // 0x1409d52a1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4ce6f2a867e5be5a;

    // 0x1409d52da: mov ecx, esi
    *(bytes<0>*)<sym> = t478;

    // 0x1409d5305: mov ecx, r9d
    *(bytes<0>*)<sym> = t479;

    // 0x1409d533f: mov ecx, esi
    *(bytes<0>*)<sym> = t480;

    // 0x1409d5371: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4733;

    // 0x1409d53b6: mov ecx, esi
    *(bytes<0>*)<sym> = t481;

    // 0x1409d53c3: mov qword ptr [rsi + rcx], r11
    *(uint8_t*)0x7fff001ff00f = 0xe1;
    *(uint8_t*)0x7fff001ff00e = 0x9d;
    *(uint8_t*)0x7fff001ff00d = 0x4d;
    *(uint8_t*)0x7fff001ff00c = 0x24;
    *(uint8_t*)0x7fff001ff00b = 0x66;
    *(uint8_t*)0x7fff001ff00a = 0x3f;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v4366;

    // 0x1409d53de: cmp r15, rax
    *(bytes<0>*)<sym> = t482;

    // 0x1409d53e9: movzx eax, r13b
    *(bytes<0>*)<sym> = t483;
    *(bytes<0>*)<sym> = t484;

    // 0x1409d53ed: and ecx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1409d53f2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t486;
    *(uint8_t*)0x7fff001fee16 = t487;
    *(uint8_t*)0x7fff001fee15 = t488;
    *(uint8_t*)0x7fff001fee14 = t489;
    *(uint8_t*)0x7fff001fee13 = t490;
    *(uint8_t*)0x7fff001fee12 = t491;
    *(uint8_t*)0x7fff001fee11 = t492;
    *(uint64_t*)0x7fff001fee10 = v4881;

    // 0x1409d541c: mov ecx, esi
    *(bytes<0>*)<sym> = t493;

    // 0x1409d542b: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t494;
    *(uint8_t*)0x7fff001fed7e = t495;
    *(uint8_t*)0x7fff001fed7d = t496;
    *(uint8_t*)0x7fff001fed7c = t497;
    *(uint8_t*)0x7fff001fed7b = t498;
    *(uint8_t*)0x7fff001fed7a = t499;
    *(uint8_t*)0x7fff001fed79 = t500;
    *(uint64_t*)0x7fff001fed78 = v4959;

    // 0x1409d547e: mov ecx, esi
    *(bytes<0>*)<sym> = t501;

    // 0x1409d54ad: mov ecx, esi
    *(bytes<0>*)<sym> = t502;

    // 0x1409d54ec: mov ecx, esi
    *(bytes<0>*)<sym> = t503;

    // 0x1409d5510: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xa4;

    // 0x1409d552c: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5272;

    // 0x1409d5537: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t504;
    *(uint8_t*)0x7fff001fed9e = t505;
    *(uint8_t*)0x7fff001fed9d = t506;
    *(uint8_t*)0x7fff001fed9c = t507;
    *(uint8_t*)0x7fff001fed9b = t508;
    *(uint8_t*)0x7fff001fed9a = t509;
    *(uint8_t*)0x7fff001fed99 = t510;
    *(uint64_t*)0x7fff001fed98 = v5289;

    // 0x1409d5568: mov ecx, esi
    *(bytes<0>*)<sym> = t511;

    // 0x1409d5586: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t512;
    *(uint8_t*)0x7fff001feda6 = t513;
    *(uint8_t*)0x7fff001feda5 = t514;
    *(uint8_t*)0x7fff001feda4 = t515;
    *(uint8_t*)0x7fff001feda3 = t516;
    *(uint8_t*)0x7fff001feda2 = t517;
    *(uint8_t*)0x7fff001feda1 = t518;
    *(uint64_t*)0x7fff001feda0 = v5388;

    // 0x1409d55b3: mov ecx, esi
    *(bytes<0>*)<sym> = t519;

    // 0x1409d55b8: movzx ecx, r9b
    *(bytes<0>*)<sym> = t520;
    *(bytes<0>*)<sym> = t521;

    // 0x1409d55bc: and ebx, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1409d55be: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t523;
    *(uint8_t*)0x7fff001fee26 = t524;
    *(uint8_t*)0x7fff001fee25 = t525;
    *(uint8_t*)0x7fff001fee24 = t526;
    *(uint8_t*)0x7fff001fee23 = t527;
    *(uint8_t*)0x7fff001fee22 = t528;
    *(uint8_t*)0x7fff001fee21 = t529;
    *(uint64_t*)0x7fff001fee20 = v5458;

    // 0x1409d55cc: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t530;
    *(uint8_t*)0x7fff001fed8e = t531;
    *(uint8_t*)0x7fff001fed8d = t532;
    *(uint8_t*)0x7fff001fed8c = t533;
    *(uint8_t*)0x7fff001fed8b = t534;
    *(uint8_t*)0x7fff001fed8a = t535;
    *(uint8_t*)0x7fff001fed89 = t536;
    *(uint64_t*)0x7fff001fed88 = v5487;

    // 0x1409d5604: mov ecx, edx
    *(bytes<0>*)<sym> = t537;

    // 0x1409d563a: mov ecx, edx
    *(bytes<0>*)<sym> = t538;

    // 0x1409d5674: mov ecx, edx
    *(bytes<0>*)<sym> = t539;

    // 0x1409d56b1: mov ecx, edx
    *(bytes<0>*)<sym> = t540;

    // 0x1409d5706: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5849;

    // 0x1409d5719: or ebx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t541;

    // 0x1409d5791: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t542;
    *(uint8_t*)0x7fff001fee1e = t543;
    *(uint8_t*)0x7fff001fee1d = t544;
    *(uint8_t*)0x7fff001fee1c = t545;
    *(uint8_t*)0x7fff001fee1b = t546;
    *(uint8_t*)0x7fff001fee1a = t547;
    *(uint8_t*)0x7fff001fee19 = t548;
    *(uint64_t*)0x7fff001fee18 = v6028;

    // 0x1409d582f: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t549;
    *(uint8_t*)0x7fff001fee06 = t550;
    *(uint8_t*)0x7fff001fee05 = t551;
    *(uint8_t*)0x7fff001fee04 = t552;
    *(uint8_t*)0x7fff001fee03 = t553;
    *(uint8_t*)0x7fff001fee02 = t554;
    *(uint8_t*)0x7fff001fee01 = t555;
    *(uint64_t*)0x7fff001fee00 = v6211;

    // 0x1409d584c: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x60;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x4;
    *(uint64_t*)0x7fff001fede0 = v6242;

    // 0x1409d586c: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t556;
    *(uint8_t*)0x7fff001fedee = t557;
    *(uint8_t*)0x7fff001feded = t558;
    *(uint8_t*)0x7fff001fedec = t559;
    *(uint8_t*)0x7fff001fedeb = t560;
    *(uint8_t*)0x7fff001fedea = t561;
    *(uint8_t*)0x7fff001fede9 = t562;
    *(uint64_t*)0x7fff001fede8 = v6273;

    // 0x1409d58a7: movzx esi, bl
    *(bytes<0>*)<sym> = t563;
    *(bytes<0>*)<sym> = t564;

    // 0x1409d58e6: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6185;

    // 0x1409d5959: mov eax, r10d
    *(bytes<0>*)<sym> = t565;

    // 0x1409d595c: and eax, 0x9eff14d
    *(bytes<0>*)<sym> = t566;

    // 0x1409d5961: add eax, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1409d5968: lea edi, [r10 + rcx]
    *(bytes<0>*)<sym> = t568;

    // 0x1409d5971: and edi, ebx
    *(bytes<0>*)<sym> = t569;

    // 0x1409d5973: neg eax
    *(bytes<0>*)<sym> = t570;

    // 0x1409d5975: lea r15d, [r10 + rax]
    *(bytes<0>*)<sym> = t571;

    // 0x1409d5979: add r15d, 0x19eff14d
    *(bytes<0>*)<sym> = t572;

    // 0x1409d5980: and r15d, ebx
    *(bytes<0>*)<sym> = t573;

    // 0x1409d5991: and edx, 0x1286092d
    *(bytes<0>*)<sym> = t574;

    // 0x1409d5999: cmp edi, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1409d59a0: cmp r15d, edi
    *(bytes<0>*)<sym> = t576;

    // 0x1409d59a6: add esi, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1409d59ad: lea r9d, [rsi + rdi]
    *(bytes<0>*)<sym> = t578;

    // 0x1409d59b4: and edi, ebx
    *(bytes<0>*)<sym> = t579;

    // 0x1409d59b6: sub r9d, edx
    *(bytes<0>*)<sym> = t580;

    // 0x1409d59b9: sub r9d, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1409d59bc: and ebx, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x1409d59d5: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t583;
    *(uint8_t*)0x7fff001fedd6 = t584;
    *(uint8_t*)0x7fff001fedd5 = t585;
    *(uint8_t*)0x7fff001fedd4 = t586;
    *(uint8_t*)0x7fff001fedd3 = t587;
    *(uint8_t*)0x7fff001fedd2 = t588;
    *(uint8_t*)0x7fff001fedd1 = t589;
    *(uint64_t*)0x7fff001fedd0 = v6788;

    // 0x1409d59df: cmp edi, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x1409d59e6: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = t591;

    // 0x1409d59f6: cmp ebx, edi
    *(bytes<0>*)<sym> = t592;

    // 0x1409d5a03: mov qword ptr [r9], rsi
    *(uint8_t*)0x7fff001fee47 = t593;
    *(uint8_t*)0x7fff001fee46 = t594;
    *(uint8_t*)0x7fff001fee45 = t595;
    *(uint8_t*)0x7fff001fee44 = t596;
    *(uint8_t*)0x7fff001fee43 = t597;
    *(uint8_t*)0x7fff001fee42 = t598;
    *(uint8_t*)0x7fff001fee41 = t599;
    *(uint64_t*)0x7fff001fee40 = v6851;

    // 0x1409d5a06: mov qword ptr [r9 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t600;
    *(uint8_t*)0x7fff001fee4e = t601;
    *(uint8_t*)0x7fff001fee4d = t602;
    *(uint8_t*)0x7fff001fee4c = t603;
    *(uint8_t*)0x7fff001fee4b = t604;
    *(uint8_t*)0x7fff001fee4a = t605;
    *(uint8_t*)0x7fff001fee49 = t606;
    *(uint64_t*)0x7fff001fee48 = v6191;

    // 0x1409d5a0e: mov qword ptr [r9 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t607;
    *(uint8_t*)0x7fff001fee76 = t608;
    *(uint8_t*)0x7fff001fee75 = t609;
    *(uint8_t*)0x7fff001fee74 = t610;
    *(uint8_t*)0x7fff001fee73 = t611;
    *(uint8_t*)0x7fff001fee72 = t612;
    *(uint8_t*)0x7fff001fee71 = t613;
    *(uint64_t*)0x7fff001fee70 = v6875;

    // 0x1409d5a16: mov qword ptr [r9 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6888;

    // 0x1409d5a1e: mov qword ptr [r9 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t614;
    *(uint8_t*)0x7fff001fef2e = t615;
    *(uint8_t*)0x7fff001fef2d = t616;
    *(uint8_t*)0x7fff001fef2c = t617;
    *(uint8_t*)0x7fff001fef2b = t618;
    *(uint8_t*)0x7fff001fef2a = t619;
    *(uint8_t*)0x7fff001fef29 = t620;
    *(uint64_t*)0x7fff001fef28 = v6901;

    // 0x1409d5a25: mov qword ptr [r9 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t621;
    *(uint8_t*)0x7fff001fef36 = t622;
    *(uint8_t*)0x7fff001fef35 = t623;
    *(uint8_t*)0x7fff001fef34 = t624;
    *(uint8_t*)0x7fff001fef33 = t625;
    *(uint8_t*)0x7fff001fef32 = t626;
    *(uint8_t*)0x7fff001fef31 = t627;
    *(uint64_t*)0x7fff001fef30 = v6380;

    // 0x1409d5a2c: mov qword ptr [r9 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t628;
    *(uint8_t*)0x7fff001fef3e = t629;
    *(uint8_t*)0x7fff001fef3d = t630;
    *(uint8_t*)0x7fff001fef3c = t631;
    *(uint8_t*)0x7fff001fef3b = t632;
    *(uint8_t*)0x7fff001fef3a = t633;
    *(uint8_t*)0x7fff001fef39 = t634;
    *(uint64_t*)0x7fff001fef38 = v6456;

    // 0x1409d5a33: mov qword ptr [r9 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = t635;
    *(uint8_t*)0x7fff001fef46 = t636;
    *(uint8_t*)0x7fff001fef45 = t637;
    *(uint8_t*)0x7fff001fef44 = t638;
    *(uint8_t*)0x7fff001fef43 = t639;
    *(uint8_t*)0x7fff001fef42 = t640;
    *(uint8_t*)0x7fff001fef41 = t641;
    *(uint64_t*)0x7fff001fef40 = v6574;

    // 0x1409d5a3d: add edx, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x1409d5a3f: neg edx
    *(bytes<0>*)<sym> = t643;

    // 0x1409d5a41: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t644;

    // 0x1409d5a65: movzx eax, al
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1409d5aa0: mov qword ptr [r9 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t647;
    *(uint8_t*)0x7fff001fefb6 = t648;
    *(uint8_t*)0x7fff001fefb5 = t649;
    *(uint8_t*)0x7fff001fefb4 = t650;
    *(uint8_t*)0x7fff001fefb3 = t651;
    *(uint8_t*)0x7fff001fefb2 = t652;
    *(uint8_t*)0x7fff001fefb1 = t653;
    *(uint64_t*)0x7fff001fefb0 = v7094;

    // 0x1409d5b0c: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t654;
    *(uint8_t*)0x7fff001fefde = t655;
    *(uint8_t*)0x7fff001fefdd = t656;
    *(uint8_t*)0x7fff001fefdc = t657;
    *(uint8_t*)0x7fff001fefdb = t658;
    *(uint8_t*)0x7fff001fefda = t659;
    *(uint8_t*)0x7fff001fefd9 = t660;
    *(uint64_t*)0x7fff001fefd8 = v7211;

    // 0x1409d5b38: mov qword ptr [r9 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t661;
    *(uint8_t*)0x7fff001fefe6 = t662;
    *(uint8_t*)0x7fff001fefe5 = t663;
    *(uint8_t*)0x7fff001fefe4 = t664;
    *(uint8_t*)0x7fff001fefe3 = t665;
    *(uint8_t*)0x7fff001fefe2 = t666;
    *(uint8_t*)0x7fff001fefe1 = t667;
    *(uint64_t*)0x7fff001fefe0 = v7254;

    // 0x140452cd0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x45;
    *(uint8_t*)0x7fff001fee39 = 0x2c;
    *(uint64_t*)0x7fff001fee38 = 0x140452cd5;

    // 0x140452cdd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0x2c;
    *(uint64_t*)0x7fff001feff8 = 0x140452ce1;

    // 0xe19d4d24663fccee: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t668;
    *(uint8_t*)0xe19d4d24663fccee = t668;

    // 0xe19d4d24663fccf0: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t669;
    *(uint8_t*)0xe19d4d24663fccee = t669;

    // 0xe19d4d24663fccf2: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t670;
    *(uint8_t*)0xe19d4d24663fccee = t670;

    // 0xe19d4d24663fccf4: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t671;
    *(uint8_t*)0xe19d4d24663fccee = t671;

    // 0xe19d4d24663fccf6: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t672;
    *(uint8_t*)0xe19d4d24663fccee = t672;

    // 0xe19d4d24663fccf8: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t673;
    *(uint8_t*)0xe19d4d24663fccee = t673;

    // 0xe19d4d24663fccfa: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t674;
    *(uint8_t*)0xe19d4d24663fccee = t674;

    // 0xe19d4d24663fccfc: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t675;
    *(uint8_t*)0xe19d4d24663fccee = t675;

    // 0xe19d4d24663fccfe: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t676;
    *(uint8_t*)0xe19d4d24663fccee = t676;

    // 0xe19d4d24663fcd00: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t677;
    *(uint8_t*)0xe19d4d24663fccee = t677;

    // 0xe19d4d24663fcd02: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t678;
    *(uint8_t*)0xe19d4d24663fccee = t678;

    // 0xe19d4d24663fcd04: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t679;
    *(uint8_t*)0xe19d4d24663fccee = t679;

    // 0xe19d4d24663fcd06: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t680;
    *(uint8_t*)0xe19d4d24663fccee = t680;

    // 0xe19d4d24663fcd08: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t681;
    *(uint8_t*)0xe19d4d24663fccee = t681;

    // 0xe19d4d24663fcd0a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t682;
    *(uint8_t*)0xe19d4d24663fccee = t682;

    // 0xe19d4d24663fcd0c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t683;
    *(uint8_t*)0xe19d4d24663fccee = t683;

    // 0xe19d4d24663fcd0e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t684;
    *(uint8_t*)0xe19d4d24663fccee = t684;

    // 0xe19d4d24663fcd10: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t685;
    *(uint8_t*)0xe19d4d24663fccee = t685;

    // 0xe19d4d24663fcd12: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t686;
    *(uint8_t*)0xe19d4d24663fccee = t686;

    // 0xe19d4d24663fcd14: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t687;
    *(uint8_t*)0xe19d4d24663fccee = t687;

    // 0xe19d4d24663fcd16: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t688;
    *(uint8_t*)0xe19d4d24663fccee = t688;

    // 0xe19d4d24663fcd18: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t689;
    *(uint8_t*)0xe19d4d24663fccee = t689;

    // 0xe19d4d24663fcd1a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t690;
    *(uint8_t*)0xe19d4d24663fccee = t690;

    // 0xe19d4d24663fcd1c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t691;
    *(uint8_t*)0xe19d4d24663fccee = t691;

    // 0xe19d4d24663fcd1e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t692;
    *(uint8_t*)0xe19d4d24663fccee = t692;

    // 0xe19d4d24663fcd20: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t693;
    *(uint8_t*)0xe19d4d24663fccee = t693;

    // 0xe19d4d24663fcd22: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t694;
    *(uint8_t*)0xe19d4d24663fccee = t694;

    // 0xe19d4d24663fcd24: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t695;
    *(uint8_t*)0xe19d4d24663fccee = t695;

    // 0xe19d4d24663fcd26: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t696;
    *(uint8_t*)0xe19d4d24663fccee = t696;

    // 0xe19d4d24663fcd28: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t697;
    *(uint8_t*)0xe19d4d24663fccee = t697;

    // 0xe19d4d24663fcd2a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t698;
    *(uint8_t*)0xe19d4d24663fccee = t698;

    // 0xe19d4d24663fcd2c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t699;
    *(uint8_t*)0xe19d4d24663fccee = t699;

    // 0xe19d4d24663fcd2e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t700;
    *(uint8_t*)0xe19d4d24663fccee = t700;

    // 0xe19d4d24663fcd30: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t701;
    *(uint8_t*)0xe19d4d24663fccee = t701;

    // 0xe19d4d24663fcd32: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t702;
    *(uint8_t*)0xe19d4d24663fccee = t702;

    // 0xe19d4d24663fcd34: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t703;
    *(uint8_t*)0xe19d4d24663fccee = t703;

    // 0xe19d4d24663fcd36: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t704;
    *(uint8_t*)0xe19d4d24663fccee = t704;

    // 0xe19d4d24663fcd38: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t705;
    *(uint8_t*)0xe19d4d24663fccee = t705;

    // 0xe19d4d24663fcd3a: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t706;
    *(uint8_t*)0xe19d4d24663fccee = t706;

    // 0xe19d4d24663fcd3c: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t707;
    *(uint8_t*)0xe19d4d24663fccee = t707;

    // 0xe19d4d24663fcd3e: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t708;
    *(uint8_t*)0xe19d4d24663fccee = t708;

    // 0xe19d4d24663fcd40: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t709;
    *(uint8_t*)0xe19d4d24663fccee = t709;

    // 0xe19d4d24663fcd42: add byte ptr [rax], al
    *(uint8_t*)0xe19d4d24663fccee = t710;
    *(uint8_t*)0xe19d4d24663fccee = t710;
```
