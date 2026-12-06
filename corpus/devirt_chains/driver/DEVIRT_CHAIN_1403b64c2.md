# Devirtualized pseudocode — chain driver_1403b64c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b64c2` |
| seed | `0xd781c8c571e3aa6` |
| insns_emulated | `3367` |
| expected_insns | `825` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f704458a60cee52` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 820 |
| raw mem_writes | 5989 |
| stmts after lifting | 1997 |
| constant-only writes before fold | 1085 |
| constant-only writes after fold  | 1085 |
| byte-stores coalesced | 107 |
| stmts killed by DCE | 524 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.93 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xdc3596107e73cb60
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8f704458a60cee54
```

## CSE common sub-expressions

```
    t1 = (v3994 ^ v3992)
    t2 = (v3996 * v3992)
    t3 = (v4007 >> 0x3c)
    t4 = (v4016 >> 0x20)
    t5 = (v4018 >> (zext<64>(extract<7:0>(v4009)) & 0x3f))
    t6 = (v4025 ^ v4003)
    t7 = (v4041 ^ v4039)
    t8 = (v4043 * v4039)
    t9 = (v4054 >> 0x3c)
   t10 = (v4063 >> 0x20)
   t11 = (v4065 >> (zext<64>(extract<7:0>(v4056)) & 0x3f))
   t12 = (v4032 * v3992)
   t13 = (v4072 ^ v4050)
   t14 = (v4083 * v4039)
   t15 = (v4096 ^ v4094)
   t16 = (v4098 * v4094)
   t17 = (v4109 >> 0x3c)
   t18 = (v4118 >> 0x20)
   t19 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t20 = (v4127 ^ v4105)
   t21 = (v4134 * v4094)
   t22 = (v4141 ^ v4079)
   t23 = (v4152 ^ v4145)
   t24 = (v4163 ^ v4161)
   t25 = (v4165 * v4161)
   t26 = (v4176 >> 0x3c)
   t27 = (v4185 >> 0x20)
   t28 = (v4187 >> (zext<64>(extract<7:0>(v4178)) & 0x3f))
   t29 = (v4194 ^ v4172)
   t30 = (v4201 * v4161)
   t31 = (v4208 ^ v4079)
   t32 = (v4219 ^ v4212)
   t33 = (v4090 ^ v4079)
   t34 = (v4263 + v4245)
   t35 = (v4221 | v4154)
   t36 = concat(0x0, ((v4285 == 1) ? 0x1 : 0x0))
   t37 = (v3990 ^ v4289)
   t38 = (v4291 * v4289)
   t39 = (v4302 >> 0x3c)
   t40 = (v4311 >> 0x20)
   t41 = (v4313 >> (zext<64>(extract<7:0>(v4304)) & 0x3f))
   t42 = (v4320 ^ v4298)
   t43 = (v4327 * v4289)
   t44 = (v4334 ^ v4079)
   t45 = concat(0x0, ((v4353 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4359)
   t47 = (v4265 * v4360)
   t48 = (v4419 ^ v4417)
   t49 = (v4421 * v4417)
   t50 = (v4432 >> 0x3c)
   t51 = (v4441 >> 0x20)
   t52 = (v4443 >> (zext<64>(extract<7:0>(v4434)) & 0x3f))
   t53 = (v4450 ^ v4428)
   t54 = (v4587 * v4417)
   t55 = (v4600 ^ v4598)
   t56 = (v4602 * v4598)
   t57 = (v4613 >> 0x3c)
   t58 = (v4622 >> 0x20)
   t59 = (v4624 >> (zext<64>(extract<7:0>(v4615)) & 0x3f))
   t60 = (v4631 ^ v4609)
   t61 = (v4638 * v4598)
   t62 = (v4645 ^ v4594)
   t63 = (v4656 ^ v4649)
   t64 = (v4667 ^ v4665)
   t65 = (v4669 * v4665)
   t66 = (v4680 >> 0x3c)
   t67 = (v4689 >> 0x20)
   t68 = (v4691 >> (zext<64>(extract<7:0>(v4682)) & 0x3f))
   t69 = (v4698 ^ v4676)
   t70 = (v4705 * v4665)
   t71 = (v4712 ^ v4594)
   t72 = (v4725 ^ v4723)
   t73 = (v4727 * v4723)
   t74 = (v4738 >> 0x3c)
   t75 = (v4747 >> 0x20)
   t76 = (v4749 >> (zext<64>(extract<7:0>(v4740)) & 0x3f))
   t77 = (v4763 ^ v4716)
   t78 = (v4765 | v4658)
   t79 = (v4756 ^ v4734)
   t80 = (v4779 * v4723)
   t81 = (v4786 ^ v4594)
   t82 = (v4797 ^ v4790)
   t83 = (v4848 - v4378)
   t84 = (v4799 | v4772)
   t85 = concat(0x0, ((v4874 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v4882)
   t87 = (v4892 ^ v4890)
   t88 = (v4894 * v4890)
   t89 = (v4905 >> 0x3c)
   t90 = (v4914 >> 0x20)
   t91 = (v4916 >> (zext<64>(extract<7:0>(v4907)) & 0x3f))
   t92 = (v4923 ^ v4901)
   t93 = (v4930 * v4890)
   t94 = (v4937 ^ v4594)
   t95 = (v4858 + v4378)
   t96 = (v4941 - v4948)
   t97 = (v4966 ^ v4964)
   t98 = (v4968 * v4964)
   t99 = (v4979 >> 0x3c)
  t100 = (v4988 >> 0x20)
  t101 = (v4990 >> (zext<64>(extract<7:0>(v4981)) & 0x3f))
  t102 = (v5004 + v4956)
  t103 = (v4997 ^ v4975)
  t104 = (v5014 * v4964)
  t105 = (v5027 ^ v5025)
  t106 = (v5029 * v5025)
  t107 = (v5040 >> 0x3c)
  t108 = (v5049 >> 0x20)
  t109 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
  t110 = (v5058 ^ v5036)
  t111 = (v5065 * v5025)
  t112 = (v5072 ^ v5021)
  t113 = (v5085 ^ v5083)
  t114 = (v5087 * v5083)
  t115 = (v5098 >> 0x3c)
  t116 = (v5107 >> 0x20)
  t117 = (v5109 >> (zext<64>(extract<7:0>(v5100)) & 0x3f))
  t118 = (v5123 ^ v5076)
  t119 = (v5116 ^ v5094)
  t120 = (v5132 * v5083)
  t121 = (v5139 ^ v5021)
  t122 = (v4415 ^ v5150)
  t123 = (v5152 * v5150)
  t124 = (v5163 >> 0x3c)
  t125 = (v5172 >> 0x20)
  t126 = (v5174 >> (zext<64>(extract<7:0>(v5165)) & 0x3f))
  t127 = (v5188 ^ v5143)
  t128 = (v5181 ^ v5159)
  t129 = (v5197 * v5150)
  t130 = (v5204 ^ v5021)
  t131 = (v5215 ^ v5208)
  t132 = (v5006 * v4883)
  t133 = (v5228 | v5125)
  t134 = (v5230 | v5217)
  t135 = concat(0x0, ((v5249 == 0) ? 0x1 : 0x0))
  t136 = (v5224 + v4948)
  t137 = zext<?>(v5305)
  t138 = (v5362 - v5255)
  t139 = (v5364 * v5306)
  t140 = (v5344 - v5255)
  t141 = (v5376 - v5372)
  t142 = (v5434 + v5384)
  t143 = (v5372 + v5475)
  t144 = (v5479 + v5255)
  t145 = (v5489 - v5255)
  t146 = (v5491 - v5372)
  t147 = (v5499 - v5475)
  t148 = (v5526 - v5481)
  t149 = (v5507 - v5536)
  t150 = (v5561 + v5553)
  t151 = (v5481 + v4457)
  t152 = (v5571 + v5536)
  t153 = (v5587 + v5579)
  t154 = (v5217 | v5190)
  t155 = (v5633 - v5631)
  t156 = concat(extract<63:8>(v5190), 0x0)
  t157 = concat(extract<63:8>(v5190), 0x62)
  t158 = (v5624 | v5125)
  t159 = concat(extract<63:8>(v5603), ((v5657 == 1) ? 0x1 : 0x0))
  t160 = concat(0x0, ((v5657 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v5680)
  t162 = zext<?>(v5683)
  t163 = zext<?>(v5695)
  t164 = zext<?>(v5704)
  t165 = (v5707 * v5635)
  t166 = (v5714 + v5631)
  t167 = (v4883 | v4830)
  t168 = (v5928 * v5930)
  t169 = (v5936 + v5932)
  t170 = (v5938 * v5891)
  t171 = (v5891 | v5930)
  t172 = (v5968 | v5970)
  t173 = (v5972 * v5904)
  t174 = (v5906 - v5979)
  t175 = (v5904 - v5979)
  t176 = (v5924 + v5979)
  t177 = (v5991 - v6009)
  t178 = (v5999 + v6009)
  t179 = (v6021 + v6029)
  t180 = concat(extract<63:8>(v6009), 0x0)
  t181 = concat(extract<63:8>(v6033), 0x62)
  t182 = concat(extract<63:8>(v6029), ((v4874 == 0) ? 0x1 : 0x0))
  t183 = concat(extract<63:8>(v6029), (((v4874 == 0) ? 0x1 : 0x0) & 0x62))
  t184 = zext<?>(v6080)
  t185 = (v6081 | v5770)
  t186 = (v6090 | v5970)
  t187 = (v6083 | v6092)
  t188 = (v6110 - v5817)
  t189 = (v6101 * v6112)
  t190 = (v6120 + v5817)
  t191 = (v6198 - v6200)
  t192 = (v6196 + v6226)
  t193 = (v5961 * v6234)
  t194 = (v6257 - v6242)
  t195 = (v6273 + v6265)
  t196 = (v6275 * v6099)
  t197 = (v6292 - v6242)
  t198 = (v6300 + v6242)
  t199 = (v6304 - v6300)
  t200 = (v6234 - v6312)
  t201 = (v6314 - v6334)
  t202 = (v6346 + v6338)
  t203 = (v6366 + v6312)
  t204 = (v6322 - v6334)
  t205 = (v6370 + v6334)
  t206 = (v6378 - v6396)
  t207 = (v6386 + v6396)
  t208 = (v6455 * v6463)
  t209 = (v6469 - v6465)
  t210 = (v6465 + v6443)
  t211 = (v6489 - v6479)
  t212 = (v6471 - v6499)
  t213 = (v6513 + v6511)
  t214 = (v6499 + v6479)
  t215 = (v6531 + v6523)
  t216 = (v6610 - v6608)
  t217 = (v6620 + v6612)
  t218 = (v6608 + v6487)
  t219 = (v6640 + v6638)
  t220 = (v6642 + v6650)
  t221 = (v6673 * v6463)
  t222 = (v5932 - v6679)
  t223 = (v6689 + v6681)
  t224 = (v6691 * v5306)
  t225 = (v6681 - v6699)
  t226 = (v6711 + v6703)
  t227 = (v6703 - v6721)
  t228 = (v6733 + v6725)
  t229 = (v6725 - v6743)
  t230 = (v6755 + v6747)
  t231 = (v6675 + v3501)
  t232 = (v6769 + v6679)
  t233 = (v6777 + v6699)
  t234 = (v6785 + v6721)
  t235 = (v6793 + v6743)
  t236 = (v6817 + v6809)
  t237 = (v6819 + v5603)
  t238 = (v6991 * v6989)
  t239 = (v6997 >> 0x20)
  t240 = (v7006 >> 0x3c)
  t241 = (v6999 >> (zext<64>(extract<7:0>(v7008)) & 0x3f))
  t242 = (v7015 ^ v6993)
  t243 = (v7022 * v6989)
  t244 = (v7029 ^ v6987)
  t245 = (v7040 * v7033)
  t246 = (v7046 ^ v6987)
  t247 = (v7048 ^ v7042)
  t248 = (v7062 * v7033)
  t249 = (v7068 ^ v7064)
  t250 = (v7077 * v7033)
  t251 = (v7083 - v7079)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2054)
  t267 = extract<55:48>(v2054)
  t268 = extract<47:40>(v2054)
  t269 = extract<39:32>(v2054)
  t270 = extract<31:24>(v2054)
  t271 = extract<23:16>(v2054)
  t272 = extract<15:8>(v2054)
  t273 = extract<63:56>(v2058)
  t274 = extract<55:48>(v2058)
  t275 = extract<47:40>(v2058)
  t276 = extract<39:32>(v2058)
  t277 = extract<31:24>(v2058)
  t278 = extract<23:16>(v2058)
  t279 = extract<15:8>(v2058)
  t280 = extract<63:56>(v2056)
  t281 = extract<55:48>(v2056)
  t282 = extract<47:40>(v2056)
  t283 = extract<39:32>(v2056)
  t284 = extract<31:24>(v2056)
  t285 = extract<23:16>(v2056)
  t286 = extract<15:8>(v2056)
  t287 = extract<63:56>(v2051)
  t288 = extract<55:48>(v2051)
  t289 = extract<47:40>(v2051)
  t290 = extract<39:32>(v2051)
  t291 = extract<31:24>(v2051)
  t292 = extract<23:16>(v2051)
  t293 = extract<15:8>(v2051)
  t294 = extract<63:56>(v2053)
  t295 = extract<55:48>(v2053)
  t296 = extract<47:40>(v2053)
  t297 = extract<39:32>(v2053)
  t298 = extract<31:24>(v2053)
  t299 = extract<23:16>(v2053)
  t300 = extract<15:8>(v2053)
  t301 = extract<63:56>(v2055)
  t302 = extract<55:48>(v2055)
  t303 = extract<47:40>(v2055)
  t304 = extract<39:32>(v2055)
  t305 = extract<31:24>(v2055)
  t306 = extract<23:16>(v2055)
  t307 = extract<15:8>(v2055)
  t308 = extract<63:56>(v2057)
  t309 = extract<55:48>(v2057)
  t310 = extract<47:40>(v2057)
  t311 = extract<39:32>(v2057)
  t312 = extract<31:24>(v2057)
  t313 = extract<23:16>(v2057)
  t314 = extract<15:8>(v2057)
  t315 = extract<63:56>(v2403)
  t316 = extract<55:48>(v2403)
  t317 = extract<47:40>(v2403)
  t318 = extract<39:32>(v2403)
  t319 = extract<31:24>(v2403)
  t320 = extract<23:16>(v2403)
  t321 = extract<15:8>(v2403)
  t322 = extract<63:56>(v2059)
  t323 = extract<55:48>(v2059)
  t324 = extract<47:40>(v2059)
  t325 = extract<39:32>(v2059)
  t326 = extract<31:24>(v2059)
  t327 = extract<23:16>(v2059)
  t328 = extract<15:8>(v2059)
  t329 = extract<63:56>(v2049)
  t330 = extract<55:48>(v2049)
  t331 = extract<47:40>(v2049)
  t332 = extract<39:32>(v2049)
  t333 = extract<31:24>(v2049)
  t334 = extract<23:16>(v2049)
  t335 = extract<15:8>(v2049)
  t336 = extract<63:56>(v4245)
  t337 = extract<55:48>(v4245)
  t338 = extract<47:40>(v4245)
  t339 = extract<39:32>(v4245)
  t340 = extract<31:24>(v4245)
  t341 = extract<23:16>(v4245)
  t342 = extract<15:8>(v4245)
  t343 = (v4338 - v4345)
  t344 = (extract<31:0>(v4357) & extract<31:0>(v4287))
  t345 = extract<63:56>(v4360)
  t346 = extract<55:48>(v4360)
  t347 = extract<47:40>(v4360)
  t348 = extract<39:32>(v4360)
  t349 = extract<31:24>(v4359)
  t350 = extract<23:16>(v4359)
  t351 = extract<15:8>(v4359)
  t352 = extract<63:56>(v4470)
  t353 = extract<55:48>(v4470)
  t354 = extract<47:40>(v4470)
  t355 = extract<39:32>(v4470)
  t356 = extract<31:24>(v4470)
  t357 = extract<23:16>(v4470)
  t358 = extract<15:8>(v4470)
  t359 = extract<63:56>(v4483)
  t360 = extract<55:48>(v4483)
  t361 = extract<47:40>(v4483)
  t362 = extract<39:32>(v4483)
  t363 = extract<31:24>(v4483)
  t364 = extract<23:16>(v4483)
  t365 = extract<15:8>(v4483)
  t366 = extract<63:56>(v4496)
  t367 = extract<55:48>(v4496)
  t368 = extract<47:40>(v4496)
  t369 = extract<39:32>(v4496)
  t370 = extract<31:24>(v4496)
  t371 = extract<23:16>(v4496)
  t372 = extract<15:8>(v4496)
  t373 = extract<63:56>(v4522)
  t374 = extract<55:48>(v4522)
  t375 = extract<47:40>(v4522)
  t376 = extract<39:32>(v4522)
  t377 = extract<31:24>(v4522)
  t378 = extract<23:16>(v4522)
  t379 = extract<15:8>(v4522)
  t380 = ((v4874 == 0) ? 0x1 : 0x0)
  t381 = (extract<31:0>(v4876) & 0x1)
  t382 = (extract<31:0>(v5253) & 0x1)
  t383 = extract<63:56>(v5306)
  t384 = extract<55:48>(v5306)
  t385 = extract<47:40>(v5306)
  t386 = extract<39:32>(v5306)
  t387 = extract<31:24>(v5305)
  t388 = extract<23:16>(v5305)
  t389 = extract<15:8>(v5305)
  t390 = extract<63:56>(v5603)
  t391 = extract<55:48>(v5603)
  t392 = extract<47:40>(v5603)
  t393 = extract<39:32>(v5603)
  t394 = extract<31:24>(v5603)
  t395 = extract<23:16>(v5603)
  t396 = extract<15:8>(v5603)
  t397 = ((v5657 == 1) ? 0x1 : 0x0)
  t398 = zext<?>(v5679)
  t399 = (v5680 | 0x1)
  t400 = (v5683 & 0x62)
  t401 = extract<7:0>(v5695)
  t402 = zext<?>(v5703)
  t403 = extract<63:56>(v5611)
  t404 = extract<55:48>(v5611)
  t405 = extract<47:40>(v5611)
  t406 = extract<39:32>(v5611)
  t407 = extract<31:24>(v5611)
  t408 = extract<23:16>(v5611)
  t409 = extract<15:8>(v5611)
  t410 = extract<63:56>(v5718)
  t411 = extract<55:48>(v5718)
  t412 = extract<47:40>(v5718)
  t413 = extract<39:32>(v5718)
  t414 = extract<31:24>(v5718)
  t415 = extract<23:16>(v5718)
  t416 = extract<15:8>(v5718)
  t417 = extract<63:56>(v5946)
  t418 = extract<55:48>(v5946)
  t419 = extract<47:40>(v5946)
  t420 = extract<39:32>(v5946)
  t421 = extract<31:24>(v5946)
  t422 = extract<23:16>(v5946)
  t423 = extract<15:8>(v5946)
  t424 = extract<63:56>(v6033)
  t425 = extract<55:48>(v6033)
  t426 = extract<47:40>(v6033)
  t427 = extract<39:32>(v6033)
  t428 = extract<31:24>(v6033)
  t429 = extract<23:16>(v6033)
  t430 = extract<15:8>(v6033)
  t431 = (((v4874 == 0) ? 0x1 : 0x0) & 0x62)
  t432 = zext<?>(v6079)
  t433 = extract<63:56>(v6124)
  t434 = extract<55:48>(v6124)
  t435 = extract<47:40>(v6124)
  t436 = extract<39:32>(v6124)
  t437 = extract<31:24>(v6124)
  t438 = extract<23:16>(v6124)
  t439 = extract<15:8>(v6124)
  t440 = extract<63:56>(v6422)
  t441 = extract<55:48>(v6422)
  t442 = extract<47:40>(v6422)
  t443 = extract<39:32>(v6422)
  t444 = extract<31:24>(v6422)
  t445 = extract<23:16>(v6422)
  t446 = extract<15:8>(v6422)
  t447 = extract<63:56>(v6545)
  t448 = extract<55:48>(v6545)
  t449 = extract<47:40>(v6545)
  t450 = extract<39:32>(v6545)
  t451 = extract<31:24>(v6545)
  t452 = extract<23:16>(v6545)
  t453 = extract<15:8>(v6545)
  t454 = extract<63:56>(v6654)
  t455 = extract<55:48>(v6654)
  t456 = extract<47:40>(v6654)
  t457 = extract<39:32>(v6654)
  t458 = extract<31:24>(v6654)
  t459 = extract<23:16>(v6654)
  t460 = extract<15:8>(v6654)
  t461 = extract<63:56>(v6883)
  t462 = extract<55:48>(v6883)
  t463 = extract<47:40>(v6883)
  t464 = extract<39:32>(v6883)
  t465 = extract<31:24>(v6883)
  t466 = extract<23:16>(v6883)
  t467 = extract<15:8>(v6883)
  t468 = extract<63:56>(v6915)
  t469 = extract<55:48>(v6915)
  t470 = extract<47:40>(v6915)
  t471 = extract<39:32>(v6915)
  t472 = extract<31:24>(v6915)
  t473 = extract<23:16>(v6915)
  t474 = extract<15:8>(v6915)
  t475 = extract<63:56>(v6913)
  t476 = extract<55:48>(v6913)
  t477 = extract<47:40>(v6913)
  t478 = extract<39:32>(v6913)
  t479 = extract<31:24>(v6913)
  t480 = extract<23:16>(v6913)
  t481 = extract<15:8>(v6913)
  t482 = extract<7:0>(v7079)
  t483 = (0x2 * extract<7:0>(v7079))
  t484 = (0x3 * extract<7:0>(v7079))
  t485 = (0x4 * extract<7:0>(v7079))
  t486 = (0x5 * extract<7:0>(v7079))
  t487 = (0x6 * extract<7:0>(v7079))
  t488 = (0x7 * extract<7:0>(v7079))
  t489 = (0x8 * extract<7:0>(v7079))
  t490 = (0x9 * extract<7:0>(v7079))
  t491 = (0xa * extract<7:0>(v7079))
  t492 = (0xb * extract<7:0>(v7079))
  t493 = (0xc * extract<7:0>(v7079))
  t494 = (0xd * extract<7:0>(v7079))
  t495 = (0xe * extract<7:0>(v7079))
  t496 = (0xf * extract<7:0>(v7079))
  t497 = (0x10 * extract<7:0>(v7079))
  t498 = (0x11 * extract<7:0>(v7079))
  t499 = (0x12 * extract<7:0>(v7079))
  t500 = (0x13 * extract<7:0>(v7079))
  t501 = (0x14 * extract<7:0>(v7079))
  t502 = (0x15 * extract<7:0>(v7079))
  t503 = (0x16 * extract<7:0>(v7079))
  t504 = (0x17 * extract<7:0>(v7079))
  t505 = (0x18 * extract<7:0>(v7079))
  t506 = (0x19 * extract<7:0>(v7079))
  t507 = (0x1a * extract<7:0>(v7079))
  t508 = (0x1b * extract<7:0>(v7079))
  t509 = (0x1c * extract<7:0>(v7079))
  t510 = (0x1d * extract<7:0>(v7079))
  t511 = (0x1e * extract<7:0>(v7079))
  t512 = (0x1f * extract<7:0>(v7079))
  t513 = (0x20 * extract<7:0>(v7079))
  t514 = (0x21 * extract<7:0>(v7079))
  t515 = (0x22 * extract<7:0>(v7079))
  t516 = (0x23 * extract<7:0>(v7079))
  t517 = (0x24 * extract<7:0>(v7079))
  t518 = (0x25 * extract<7:0>(v7079))
  t519 = (0x26 * extract<7:0>(v7079))
  t520 = (0x27 * extract<7:0>(v7079))
  t521 = (0x28 * extract<7:0>(v7079))
  t522 = (0x29 * extract<7:0>(v7079))
  t523 = (0x2a * extract<7:0>(v7079))
  t524 = (0x2b * extract<7:0>(v7079))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141233853: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422a0065: mov rbp, rsp
    rbp = v2809;

    // 0x1422a006f: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1422a0077: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x1422a007f: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x1422a00f5: mov rdi, r13
    rdi = v2953;

    // 0x1422a00f8: xor rdi, rsi
    rdi = v2955;

    // 0x1422a00ff: mov rcx, rdi
    rcx = v2966;

    // 0x1422a0106: mov r8, rdi
    r8 = v2966;

    // 0x1422a0113: mov r15, r8
    r15 = v2995;

    // 0x1422a0120: mov r8, r13
    r8 = v2953;

    // 0x1422a0123: xor r8, rdi
    r8 = v3004;

    // 0x1422a012a: mov rcx, r8
    rcx = v3015;

    // 0x1422a0131: mov r10, r8
    r10 = v3015;

    // 0x1422a0169: mov r8, r13
    r8 = v2953;

    // 0x1422a0170: xor r8, rsi
    r8 = v3095;

    // 0x1422a0177: mov rcx, r8
    rcx = v3117;

    // 0x1422a017e: mov r10, r8
    r10 = v3117;

    // 0x1422a01af: or rcx, rdi
    rcx = v3075;

    // 0x1422a01c0: xor r13, rdi
    r13 = v3220;

    // 0x1422a01c7: mov rcx, r13
    rcx = v3229;

    // 0x1422a01ce: mov r10, r13
    r10 = v3229;

    // 0x1422a0207: mov rdi, rcx
    rdi = v3310;

    // 0x1422a0215: mov rcx, r14
    rcx = v2831;

    // 0x1422a022b: imul rdx, rdi
    rdx = v2945;

    // 0x1422a0232: imul rsi, r11
    rsi = v3364;

    // 0x1422a0260: mov r11, rdx
    r11 = v3426;

    // 0x1422a02ad: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1422a02cc: imul rdx, r11
    rdx = v3493;

    // 0x1422a02dd: mov r8, rbx
    r8 = v2833;

    // 0x1422a02e0: mov rdx, rbx
    rdx = v2833;

    // 0x1422a02e3: xor rdx, rax
    rdx = v3544;

    // 0x1422a02ea: mov rcx, rdx
    rcx = v3557;

    // 0x1422a02f1: mov rdi, rdx
    rdi = v3557;

    // 0x1422a02fe: mov r14, rdi
    r14 = v3586;

    // 0x1422a030b: xor rbx, rdi
    rbx = v3595;

    // 0x1422a0312: mov rcx, rbx
    rcx = v3604;

    // 0x1422a0319: mov rdx, rbx
    rdx = v3604;

    // 0x1422a033b: mov rdi, r8
    rdi = v3546;

    // 0x1422a0345: xor rdi, rax
    rdi = v3655;

    // 0x1422a034c: mov rcx, rdi
    rcx = v3677;

    // 0x1422a0353: mov rbx, rdi
    rbx = v3677;

    // 0x1422a0392: mov rdi, r8
    rdi = v3546;

    // 0x1422a0395: xor rdi, rdx
    rdi = v3760;

    // 0x1422a039c: mov rcx, rdi
    rcx = v3771;

    // 0x1422a03a3: mov rbx, rdi
    rbx = v3771;

    // 0x1422a03cb: imul r10, r11
    r10 = v3457;

    // 0x1422a03d8: mov rax, qword ptr [rbp - 0x58]
    rax = v3191;

    // 0x1422a03df: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2854;

    // 0x1422a03f1: or rax, rdx
    rax = v3885;

    // 0x1422a03fb: or rax, rdi
    rax = v3894;

    // 0x1422a0408: imul rcx, rax
    rcx = v3926;

    // 0x1422a0416: mul rdx
    rax = v3932;

    // 0x1422a0419: or rdx, rcx
    rdx = v3928;

    // 0x1422a0429: mov r13, rax
    r13 = v3948;

    // 0x1422a0447: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1422a0459: mov rbx, rax
    rbx = v3990;

    // 0x1422a045c: xor rbx, rdx
    rbx = t1;

    // 0x1422a045f: imul rbx, rdx
    rbx = t2;

    // 0x1422a0463: mov rcx, rbx
    rcx = v4003;

    // 0x1422a0466: shr rcx, 0x3c
    rcx = t3;

    // 0x1422a046a: mov rdi, rbx
    rdi = v4003;

    // 0x1422a046d: shr rdi, 0x20
    rdi = t4;

    // 0x1422a0471: shr rdi, cl
    rdi = t5;

    // 0x1422a0474: xor rdi, rbx
    rdi = t6;

    // 0x1422a0481: mov r14, rax
    r14 = v3990;

    // 0x1422a0484: xor r14, rbx
    r14 = t7;

    // 0x1422a0487: imul r14, rbx
    r14 = t8;

    // 0x1422a048b: mov rcx, r14
    rcx = v4050;

    // 0x1422a048e: shr rcx, 0x3c
    rcx = t9;

    // 0x1422a0492: mov r8, r14
    r8 = v4050;

    // 0x1422a0495: shr r8, 0x20
    r8 = t10;

    // 0x1422a0499: shr r8, cl
    r8 = t11;

    // 0x1422a049c: imul rdi, rdx
    rdi = t12;

    // 0x1422a04a0: xor r8, r14
    r8 = t13;

    // 0x1422a04a3: imul r8, rbx
    r8 = t14;

    // 0x1422a04b1: mov rbx, rax
    rbx = v3990;

    // 0x1422a04b4: xor rbx, rdx
    rbx = t15;

    // 0x1422a04b7: imul rbx, rdx
    rbx = t16;

    // 0x1422a04bb: mov rcx, rbx
    rcx = v4105;

    // 0x1422a04be: shr rcx, 0x3c
    rcx = t17;

    // 0x1422a04c2: mov r14, rbx
    r14 = v4105;

    // 0x1422a04c5: shr r14, 0x20
    r14 = t18;

    // 0x1422a04c9: shr r14, cl
    r14 = t19;

    // 0x1422a04cc: xor r14, rbx
    r14 = t20;

    // 0x1422a04cf: imul r14, rdx
    r14 = t21;

    // 0x1422a04d3: xor r14, rdi
    r14 = t22;

    // 0x1422a04e0: xor rbx, r14
    rbx = t23;

    // 0x1422a04ed: mov r14, rax
    r14 = v3990;

    // 0x1422a04f0: xor r14, rdx
    r14 = t24;

    // 0x1422a04f3: imul r14, rdx
    r14 = t25;

    // 0x1422a04f7: mov rcx, r14
    rcx = v4172;

    // 0x1422a04fa: shr rcx, 0x3c
    rcx = t26;

    // 0x1422a04fe: mov r15, r14
    r15 = v4172;

    // 0x1422a0501: shr r15, 0x20
    r15 = t27;

    // 0x1422a0505: shr r15, cl
    r15 = t28;

    // 0x1422a0508: xor r15, r14
    r15 = t29;

    // 0x1422a050b: imul r15, rdx
    r15 = t30;

    // 0x1422a050f: xor r15, rdi
    r15 = t31;

    // 0x1422a051c: xor rcx, r15
    rcx = t32;

    // 0x1422a0532: xor r8, rdi
    r8 = t33;

    // 0x1422a0546: add rdx, r8
    rdx = t34;

    // 0x1422a054c: or rcx, rbx
    rcx = t35;

    // 0x1422a054f: sete r14b
    r14 = t36;

    // 0x1422a055d: xor rax, rbx
    rax = t37;

    // 0x1422a0560: imul rax, rbx
    rax = t38;

    // 0x1422a0564: mov rcx, rax
    rcx = v4298;

    // 0x1422a0567: shr rcx, 0x3c
    rcx = t39;

    // 0x1422a056b: mov r15, rax
    r15 = v4298;

    // 0x1422a056e: shr r15, 0x20
    r15 = t40;

    // 0x1422a0572: shr r15, cl
    r15 = t41;

    // 0x1422a0575: xor r15, rax
    r15 = t42;

    // 0x1422a0578: imul r15, rbx
    r15 = t43;

    // 0x1422a057c: xor r15, rdi
    r15 = t44;

    // 0x1422a0591: sete al
    rax = t45;

    // 0x1422a0594: and eax, r14d
    rax = t46;

    // 0x1422a059b: imul rdx, rax
    rdx = t47;

    // 0x1422a05c3: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1422a05d5: mov r13, r8
    r13 = v4415;

    // 0x1422a05d8: xor r13, rbx
    r13 = t48;

    // 0x1422a05db: imul r13, rbx
    r13 = t49;

    // 0x1422a05df: mov rcx, r13
    rcx = v4428;

    // 0x1422a05e2: shr rcx, 0x3c
    rcx = t50;

    // 0x1422a05e6: mov r15, r13
    r15 = v4428;

    // 0x1422a05e9: shr r15, 0x20
    r15 = t51;

    // 0x1422a05ed: shr r15, cl
    r15 = t52;

    // 0x1422a05f0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422a05f8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1422a0601: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1422a060d: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1422a062b: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1422a063a: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x1422a0649: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2742;

    // 0x1422a0658: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x1422a0667: mov rax, qword ptr [rbp - 0x10]
    rax = v3376;

    // 0x1422a066f: xor r15, r13
    r15 = t53;

    // 0x1422a0672: imul r15, rbx
    r15 = t54;

    // 0x1422a0680: mov r10, r8
    r10 = v4415;

    // 0x1422a0683: xor r10, rsi
    r10 = t55;

    // 0x1422a0686: imul r10, rsi
    r10 = t56;

    // 0x1422a068a: mov rcx, r10
    rcx = v4609;

    // 0x1422a068d: shr rcx, 0x3c
    rcx = t57;

    // 0x1422a0691: mov rbx, r10
    rbx = v4609;

    // 0x1422a0694: shr rbx, 0x20
    rbx = t58;

    // 0x1422a0698: shr rbx, cl
    rbx = t59;

    // 0x1422a069b: xor rbx, r10
    rbx = t60;

    // 0x1422a069e: imul rbx, rsi
    rbx = t61;

    // 0x1422a06a2: xor rbx, r15
    rbx = t62;

    // 0x1422a06af: xor rsi, rbx
    rsi = t63;

    // 0x1422a06bc: mov r13, r8
    r13 = v4415;

    // 0x1422a06bf: xor r13, rbx
    r13 = t64;

    // 0x1422a06c2: imul r13, rbx
    r13 = t65;

    // 0x1422a06c6: mov rcx, r13
    rcx = v4676;

    // 0x1422a06c9: shr rcx, 0x3c
    rcx = t66;

    // 0x1422a06cd: mov r10, r13
    r10 = v4676;

    // 0x1422a06d0: shr r10, 0x20
    r10 = t67;

    // 0x1422a06d4: shr r10, cl
    r10 = t68;

    // 0x1422a06d7: xor r10, r13
    r10 = t69;

    // 0x1422a06da: imul r10, rbx
    r10 = t70;

    // 0x1422a06de: xor r10, r15
    r10 = t71;

    // 0x1422a06eb: mov rax, r8
    rax = v4415;

    // 0x1422a06ee: xor rax, rbx
    rax = t72;

    // 0x1422a06f1: imul rax, rbx
    rax = t73;

    // 0x1422a06f5: mov rcx, rax
    rcx = v4734;

    // 0x1422a06f8: shr rcx, 0x3c
    rcx = t74;

    // 0x1422a06fc: mov r13, rax
    r13 = v4734;

    // 0x1422a06ff: shr r13, 0x20
    r13 = t75;

    // 0x1422a0703: shr r13, cl
    r13 = t76;

    // 0x1422a0710: xor rcx, r10
    rcx = t77;

    // 0x1422a0713: or rcx, rsi
    rcx = t78;

    // 0x1422a0716: xor r13, rax
    r13 = t79;

    // 0x1422a0719: imul r13, rbx
    r13 = t80;

    // 0x1422a071d: xor r13, r15
    r13 = t81;

    // 0x1422a072a: xor rax, r13
    rax = t82;

    // 0x1422a074e: sub r10, rdx
    r10 = t83;

    // 0x1422a0751: imul r10, r9
    r10 = v4850;

    // 0x1422a0758: or rax, rcx
    rax = t84;

    // 0x1422a075b: sete r13b
    r13 = t85;

    // 0x1422a0763: and r13d, edi
    r13 = t86;

    // 0x1422a0770: mov rdi, r8
    rdi = v4415;

    // 0x1422a0773: xor rdi, rax
    rdi = t87;

    // 0x1422a0776: imul rdi, rax
    rdi = t88;

    // 0x1422a077a: mov rcx, rdi
    rcx = v4901;

    // 0x1422a077d: shr rcx, 0x3c
    rcx = t89;

    // 0x1422a0781: mov rsi, rdi
    rsi = v4901;

    // 0x1422a0784: shr rsi, 0x20
    rsi = t90;

    // 0x1422a0788: shr rsi, cl
    rsi = t91;

    // 0x1422a078b: xor rsi, rdi
    rsi = t92;

    // 0x1422a078e: imul rsi, rax
    rsi = t93;

    // 0x1422a0792: xor rsi, r15
    rsi = t94;

    // 0x1422a0795: add r10, rdx
    r10 = t95;

    // 0x1422a0798: sub rsi, r10
    rsi = t96;

    // 0x1422a07a5: mov rdi, r8
    rdi = v4415;

    // 0x1422a07a8: xor rdi, rdx
    rdi = t97;

    // 0x1422a07ab: imul rdi, rdx
    rdi = t98;

    // 0x1422a07af: mov rcx, rdi
    rcx = v4975;

    // 0x1422a07b2: shr rcx, 0x3c
    rcx = t99;

    // 0x1422a07b6: mov r15, rdi
    r15 = v4975;

    // 0x1422a07b9: shr r15, 0x20
    r15 = t100;

    // 0x1422a07bd: shr r15, cl
    r15 = t101;

    // 0x1422a07ca: add rax, rsi
    rax = t102;

    // 0x1422a07cd: xor r15, rdi
    r15 = t103;

    // 0x1422a07d0: imul r15, rdx
    r15 = t104;

    // 0x1422a07de: mov rdi, r8
    rdi = v4415;

    // 0x1422a07e1: xor rdi, rdx
    rdi = t105;

    // 0x1422a07e4: imul rdi, rdx
    rdi = t106;

    // 0x1422a07e8: mov rcx, rdi
    rcx = v5036;

    // 0x1422a07eb: shr rcx, 0x3c
    rcx = t107;

    // 0x1422a07ef: mov rsi, rdi
    rsi = v5036;

    // 0x1422a07f2: shr rsi, 0x20
    rsi = t108;

    // 0x1422a07f6: shr rsi, cl
    rsi = t109;

    // 0x1422a07f9: xor rsi, rdi
    rsi = t110;

    // 0x1422a07fc: imul rsi, rdx
    rsi = t111;

    // 0x1422a0800: xor rsi, r15
    rsi = t112;

    // 0x1422a080d: mov rdx, r8
    rdx = v4415;

    // 0x1422a0810: xor rdx, rdi
    rdx = t113;

    // 0x1422a0813: imul rdx, rdi
    rdx = t114;

    // 0x1422a0817: mov rcx, rdx
    rcx = v5094;

    // 0x1422a081a: shr rcx, 0x3c
    rcx = t115;

    // 0x1422a081e: mov rbx, rdx
    rbx = v5094;

    // 0x1422a0821: shr rbx, 0x20
    rbx = t116;

    // 0x1422a0825: shr rbx, cl
    rbx = t117;

    // 0x1422a0832: xor r14, rsi
    r14 = t118;

    // 0x1422a0835: xor rbx, rdx
    rbx = t119;

    // 0x1422a0838: imul rbx, rdi
    rbx = t120;

    // 0x1422a083c: xor rbx, r15
    rbx = t121;

    // 0x1422a0849: xor r8, rdx
    r8 = t122;

    // 0x1422a084c: imul r8, rdx
    r8 = t123;

    // 0x1422a0850: mov rcx, r8
    rcx = v5159;

    // 0x1422a0853: shr rcx, 0x3c
    rcx = t124;

    // 0x1422a0857: mov rdi, r8
    rdi = v5159;

    // 0x1422a085a: shr rdi, 0x20
    rdi = t125;

    // 0x1422a085e: shr rdi, cl
    rdi = t126;

    // 0x1422a086b: xor rsi, rbx
    rsi = t127;

    // 0x1422a086e: xor rdi, r8
    rdi = t128;

    // 0x1422a0871: imul rdi, rdx
    rdi = t129;

    // 0x1422a0875: xor rdi, r15
    rdi = t130;

    // 0x1422a0882: xor rdx, rdi
    rdx = t131;

    // 0x1422a0885: imul rax, r13
    rax = t132;

    // 0x1422a0889: mov rcx, rsi
    rcx = v5190;

    // 0x1422a088c: or rcx, r14
    rcx = t133;

    // 0x1422a0891: or rcx, rdx
    rcx = t134;

    // 0x1422a0894: setne dil
    rdi = t135;

    // 0x1422a0898: mov r15, rdi
    r15 = v5251;

    // 0x1422a089b: add rax, r10
    rax = t136;

    // 0x1422a08a8: mov r8, qword ptr [rbp - 0x18]
    r8 = v2953;

    // 0x1422a08ac: xor r8, rdi
    r8 = v5263;

    // 0x1422a08b3: mov rcx, r8
    rcx = v5274;

    // 0x1422a08ba: mov rbx, r8
    rbx = v5274;

    // 0x1422a08c4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2884;

    // 0x1422a08c8: and r15d, ecx
    r15 = t137;

    // 0x1422a08cf: mov r9, qword ptr [rbp - 0x38]
    r9 = v3310;

    // 0x1422a08ef: sub r11, rax
    r11 = t138;

    // 0x1422a08f2: imul r11, r15
    r11 = t139;

    // 0x1422a08f6: sub rbx, rax
    rbx = t140;

    // 0x1422a08f9: sub rbx, r11
    rbx = t141;

    // 0x1422a0906: mov r10, qword ptr [rbp - 0x98]
    r10 = v3546;

    // 0x1422a090d: mov r8, r10
    r8 = v5394;

    // 0x1422a0910: xor r8, rdi
    r8 = v5392;

    // 0x1422a0917: mov rcx, r8
    rcx = v5405;

    // 0x1422a091e: mov r15, r8
    r15 = v5405;

    // 0x1422a0932: add rcx, rbx
    rcx = t142;

    // 0x1422a0944: mov rbx, r9
    rbx = v5326;

    // 0x1422a0947: imul rcx, r9
    rcx = v5436;

    // 0x1422a094b: lea rdi, [r11 + rcx]
    rdi = t143;

    // 0x1422a094f: add rdi, rax
    rdi = t144;

    // 0x1422a0952: mov r8, r15
    r8 = v5455;

    // 0x1422a0955: sub r8, rax
    r8 = t145;

    // 0x1422a0958: sub r8, r11
    r8 = t146;

    // 0x1422a095b: sub r8, rcx
    r8 = t147;

    // 0x1422a095e: mov rax, qword ptr [rbp - 0x90]
    rax = v3428;

    // 0x1422a0975: sub rax, rdi
    rax = t148;

    // 0x1422a0978: imul rax, rcx
    rax = v5528;

    // 0x1422a097c: mov r11, rcx
    r11 = v5524;

    // 0x1422a0983: sub r8, rax
    r8 = t149;

    // 0x1422a0990: add rcx, r8
    rcx = t150;

    // 0x1422a0993: add rdi, qword ptr [rbp - 0x68]
    rdi = t151;

    // 0x1422a0997: add rdi, rax
    rdi = t152;

    // 0x1422a09a4: add rax, rdi
    rax = t153;

    // 0x1422a09a7: mov r8, qword ptr [rbp - 0x48]
    r8 = v3901;

    // 0x1422a09af: add rax, rcx
    rax = v5589;

    // 0x1422a09b2: mov r9, rax
    r9 = v5603;

    // 0x1422a09b9: or rdx, rsi
    rdx = t154;

    // 0x1422a09bc: mov r15, qword ptr [rbp - 0x78]
    r15 = v4483;

    // 0x1422a09c0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4470;

    // 0x1422a09c4: sub rdi, r15
    rdi = t155;

    // 0x1422a09c7: mov sil, byte ptr [rbp - 2]
    rsi = t156;

    // 0x1422a09cb: or sil, byte ptr [rbp - 0x10]
    rsi = t157;

    // 0x1422a09cf: or rdx, r14
    rdx = t158;

    // 0x1422a09d2: sete al
    rax = t159;

    // 0x1422a09d5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2854;

    // 0x1422a09d9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3293;

    // 0x1422a09e0: or rdx, rcx
    rdx = v5661;

    // 0x1422a09e3: or cl, al
    rcx = t160;

    // 0x1422a09e5: movzx eax, cl
    rax = t161;

    // 0x1422a09e8: or eax, ebx
    rax = t162;

    // 0x1422a09ea: mov r14, rbx
    r14 = v5473;

    // 0x1422a09f1: and eax, ecx
    rax = t163;

    // 0x1422a09f3: movzx eax, al
    rax = t164;

    // 0x1422a09f6: or eax, r8d
    rax = t164;

    // 0x1422a09f9: imul rax, rdi
    rax = t165;

    // 0x1422a09fd: add rax, r15
    rax = t166;

    // 0x1422a0a09: mov r9, r12
    r9 = v2673;

    // 0x1422a0a0c: mov rax, qword ptr [rbp - 0x70]
    rax = v3082;

    // 0x1422a0a10: or rax, rdx
    rax = v5665;

    // 0x1422a0a13: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3191;

    // 0x1422a0a17: or rdx, rax
    rdx = v5752;

    // 0x1422a0a1a: mov rbx, r8
    rbx = v5597;

    // 0x1422a0a1d: or rbx, r11
    rbx = v5540;

    // 0x1422a0a20: or rdx, rbx
    rdx = v5770;

    // 0x1422a0a2d: imul rax, rdx
    rax = v5784;

    // 0x1422a0a3e: imul rcx, qword ptr [rbp - 0xe8]
    rcx = v2831;

    // 0x1422a0a4e: mov r11, r10
    r11 = v5394;

    // 0x1422a0a51: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4535;

    // 0x1422a0a65: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4561;

    // 0x1422a0a6f: mov r8, r14
    r8 = v5691;

    // 0x1422a0a72: imul r12, r14
    r12 = v5831;

    // 0x1422a0a8d: mov rax, rsi
    rax = v5817;

    // 0x1422a0a98: add rcx, rax
    rcx = v5875;

    // 0x1422a0a9b: or r13, qword ptr [rbp - 0xa0]
    r13 = t167;

    // 0x1422a0ab0: lea rdx, [rcx + r10]
    rdx = v5883;

    // 0x1422a0ab4: add rax, rcx
    rax = v5883;

    // 0x1422a0ab7: add r11, rsi
    r11 = v5817;

    // 0x1422a0ad2: mov r14, qword ptr [rbp - 0x60]
    r14 = v4360;

    // 0x1422a0ad6: imul r11, r14
    r11 = t168;

    // 0x1422a0ae4: add r10, r11
    r10 = t169;

    // 0x1422a0ae7: imul r10, r13
    r10 = t170;

    // 0x1422a0aef: or r13, r14
    r13 = t171;

    // 0x1422a0af2: mov r14, r13
    r14 = v5961;

    // 0x1422a0af5: mov r15, qword ptr [rbp - 0x18]
    r15 = v5306;

    // 0x1422a0af9: or r14, r15
    r14 = t172;

    // 0x1422a0afc: imul r14, rdx
    r14 = t173;

    // 0x1422a0b00: sub rax, r14
    rax = t174;

    // 0x1422a0b03: sub rdx, r14
    rdx = t175;

    // 0x1422a0b06: add rcx, r14
    rcx = t176;

    // 0x1422a0b09: mov r14, r8
    r14 = v5839;

    // 0x1422a0b0c: imul rax, r8
    rax = v5983;

    // 0x1422a0b10: sub rdx, rax
    rdx = t177;

    // 0x1422a0b13: add rcx, rax
    rcx = t178;

    // 0x1422a0b16: imul rdx, rbx
    rdx = v6013;

    // 0x1422a0b1a: add rcx, rdx
    rcx = t179;

    // 0x1422a0b24: mov al, byte ptr [rbp - 3]
    rax = t180;

    // 0x1422a0b27: mov cl, byte ptr [rbp - 0x10]
    rcx = t181;

    // 0x1422a0b2a: or cl, al
    rcx = t181;

    // 0x1422a0b2c: mov dl, byte ptr [rbp - 1]
    rdx = t182;

    // 0x1422a0b2f: or dl, al
    rdx = t182;

    // 0x1422a0b31: and dl, cl
    rdx = t183;

    // 0x1422a0b33: movzx eax, dl
    rax = t184;

    // 0x1422a0b36: or rax, rbx
    rax = t185;

    // 0x1422a0b39: mov rcx, r8
    rcx = v5839;

    // 0x1422a0b3c: or rcx, r15
    rcx = t186;

    // 0x1422a0b3f: mov r8, r15
    r8 = v5970;

    // 0x1422a0b42: or rax, rcx
    rax = t187;

    // 0x1422a0b45: mov r10, rsi
    r10 = v5817;

    // 0x1422a0b48: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4496;

    // 0x1422a0b4f: sub rcx, rsi
    rcx = t188;

    // 0x1422a0b52: imul rax, rcx
    rax = t189;

    // 0x1422a0b56: add rax, rsi
    rax = t190;

    // 0x1422a0b60: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3971;

    // 0x1422a0b67: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4509;

    // 0x1422a0b72: mov rax, qword ptr [rbp - 0xd8]
    rax = v3948;

    // 0x1422a0b7c: add rdx, rcx
    rdx = v6147;

    // 0x1422a0b7f: add rdx, qword ptr [rbp - 0xe0]
    rdx = v4230;

    // 0x1422a0b94: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v4522;

    // 0x1422a0b9b: mov rax, rsi
    rax = v6196;

    // 0x1422a0b9e: mov r15, qword ptr [rbp - 0xc8]
    r15 = v4548;

    // 0x1422a0ba5: sub rax, r15
    rax = t191;

    // 0x1422a0bb6: mov rdx, r15
    rdx = v6200;

    // 0x1422a0bc1: add rcx, rdx
    rcx = v6218;

    // 0x1422a0bc4: add rsi, rcx
    rsi = t192;

    // 0x1422a0bc7: imul r13, rsi
    r13 = t193;

    // 0x1422a0bd5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2835;

    // 0x1422a0bdf: sub rdx, r13
    rdx = t194;

    // 0x1422a0bec: add rdi, rdx
    rdi = t195;

    // 0x1422a0bff: imul rdi, r8
    rdi = t196;

    // 0x1422a0c03: sub rdx, r13
    rdx = t197;

    // 0x1422a0c06: lea rcx, [rdi + r13]
    rcx = t198;

    // 0x1422a0c0a: sub rdx, rdi
    rdx = t199;

    // 0x1422a0c0d: sub rsi, rcx
    rsi = t200;

    // 0x1422a0c10: mov rdi, rsi
    rdi = v6322;

    // 0x1422a0c13: mov r8, r14
    r8 = v6007;

    // 0x1422a0c16: imul rdi, r14
    rdi = v6330;

    // 0x1422a0c1a: sub rdx, rdi
    rdx = t201;

    // 0x1422a0c27: add rbx, rdx
    rbx = t202;

    // 0x1422a0c2a: add rax, r15
    rax = v6200;

    // 0x1422a0c3b: add rdx, rcx
    rdx = t203;

    // 0x1422a0c3e: sub rsi, rdi
    rsi = t204;

    // 0x1422a0c41: add rdx, rdi
    rdx = t205;

    // 0x1422a0c44: mov r13, qword ptr [rbp - 0x28]
    r13 = v5524;

    // 0x1422a0c48: imul rbx, r13
    rbx = v6348;

    // 0x1422a0c4c: sub rsi, rbx
    rsi = t206;

    // 0x1422a0c4f: add rdx, rbx
    rdx = t207;

    // 0x1422a0c52: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3901;

    // 0x1422a0c5a: add rdx, rsi
    rdx = v6408;

    // 0x1422a0c64: mov r14, r9
    r14 = v5748;

    // 0x1422a0c67: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4457;

    // 0x1422a0c7b: mov r9, qword ptr [rbp - 0x60]
    r9 = v4360;

    // 0x1422a0c7f: imul rax, r9
    rax = t208;

    // 0x1422a0c83: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5455;

    // 0x1422a0c87: sub rdx, rax
    rdx = t209;

    // 0x1422a0c8a: add rax, rcx
    rax = t210;

    // 0x1422a0c8d: mov r10, rcx
    r10 = v6443;

    // 0x1422a0c9a: sub rcx, rax
    rcx = t211;

    // 0x1422a0c9d: imul rcx, r8
    rcx = v6491;

    // 0x1422a0ca1: sub rdx, rcx
    rdx = t212;

    // 0x1422a0ca4: mov rsi, rdx
    rsi = v6503;

    // 0x1422a0cb1: add rdx, rsi
    rdx = t213;

    // 0x1422a0cb4: add rcx, rax
    rcx = t214;

    // 0x1422a0cc1: add rax, rcx
    rax = t215;

    // 0x1422a0cc8: add rax, rdx
    rax = v6533;

    // 0x1422a0cdf: imul rax, r8
    rax = v6566;

    // 0x1422a0cf4: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4245;

    // 0x1422a0cfb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5344;

    // 0x1422a0cff: sub rsi, rcx
    rsi = t216;

    // 0x1422a0d0c: add rax, rsi
    rax = t217;

    // 0x1422a0d0f: add rcx, r10
    rcx = t218;

    // 0x1422a0d12: mov rsi, rcx
    rsi = v6630;

    // 0x1422a0d1f: add rcx, rsi
    rcx = t219;

    // 0x1422a0d22: imul rax, r8
    rax = v6622;

    // 0x1422a0d26: add rcx, rax
    rcx = t220;

    // 0x1422a0d3a: imul rax, r9
    rax = t221;

    // 0x1422a0d3e: mov r9, qword ptr [rbp - 0x20]
    r9 = v5946;

    // 0x1422a0d42: sub r11, r9
    r11 = t222;

    // 0x1422a0d4f: add rcx, r11
    rcx = t223;

    // 0x1422a0d52: imul rcx, qword ptr [rbp - 0x18]
    rcx = t224;

    // 0x1422a0d57: sub r11, rcx
    r11 = t225;

    // 0x1422a0d64: add rdx, r11
    rdx = t226;

    // 0x1422a0d67: imul rdx, r8
    rdx = v6713;

    // 0x1422a0d6b: sub r11, rdx
    r11 = t227;

    // 0x1422a0d78: add rsi, r11
    rsi = t228;

    // 0x1422a0d7b: imul rsi, r13
    rsi = v6735;

    // 0x1422a0d7f: sub r11, rsi
    r11 = t229;

    // 0x1422a0d8c: add rdi, r11
    rdi = t230;

    // 0x1422a0d93: add rax, qword ptr [rbp - 0x100]
    rax = t231;

    // 0x1422a0d9a: add rax, r9
    rax = t232;

    // 0x1422a0d9d: add rax, rcx
    rax = t233;

    // 0x1422a0da0: add rax, rdx
    rax = t234;

    // 0x1422a0da3: add rax, rsi
    rax = t235;

    // 0x1422a0da6: add rax, rdi
    rax = v6801;

    // 0x1422a0db3: add rcx, rax
    rcx = t236;

    // 0x1422a0db6: add rcx, qword ptr [rbp - 0x30]
    rcx = t237;

    // 0x1422a0dba: mov r12, r14
    r12 = v6441;

    // 0x1422a0dc4: pop rbp
    rbp = v2057;

    // 0x1403cb45b: mov rsp, r12
    rsp = v6835;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5718;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    rax = v6033;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6124;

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
    rdx = v6422;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v6919;

    // 0x1401b0888: mov rdi, rcx
    rdi = v6863;

    // 0x1401b0895: mov rdx, rcx
    rdx = v6863;

    // 0x1401b0898: imul rdx, rax
    rdx = t238;

    // 0x1401b089c: mov rbx, rdx
    rbx = v6993;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t239;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v6993;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t240;

    // 0x1401b08aa: shr rbx, cl
    rbx = t241;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t242;

    // 0x1401b08b0: imul rbx, rax
    rbx = t243;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t244;

    // 0x1401b08c1: imul rax, rbx
    rax = t245;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t246;

    // 0x1401b08d2: xor rcx, rax
    rcx = t247;

    // 0x1401b08df: imul rax, rbx
    rax = t248;

    // 0x1401b08ed: xor r8, rax
    r8 = t249;

    // 0x1401b08fa: imul rax, rbx
    rax = t250;

    // 0x1401b0905: sub r9, rax
    r9 = t251;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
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
    *(uint8_t*)0x7fff001fee77 = t259;
    *(uint8_t*)0x7fff001fee76 = t260;
    *(uint8_t*)0x7fff001fee75 = t261;
    *(uint8_t*)0x7fff001fee74 = t262;
    *(uint8_t*)0x7fff001fee73 = t263;
    *(uint8_t*)0x7fff001fee72 = t264;
    *(uint8_t*)0x7fff001fee71 = t265;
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
    *(uint8_t*)0x7fff001fee97 = t266;
    *(uint8_t*)0x7fff001fee96 = t267;
    *(uint8_t*)0x7fff001fee95 = t268;
    *(uint8_t*)0x7fff001fee94 = t269;
    *(uint8_t*)0x7fff001fee93 = t270;
    *(uint8_t*)0x7fff001fee92 = t271;
    *(uint8_t*)0x7fff001fee91 = t272;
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
    *(uint8_t*)0x7fff001feecf = t273;
    *(uint8_t*)0x7fff001feece = t274;
    *(uint8_t*)0x7fff001feecd = t275;
    *(uint8_t*)0x7fff001feecc = t276;
    *(uint8_t*)0x7fff001feecb = t277;
    *(uint8_t*)0x7fff001feeca = t278;
    *(uint8_t*)0x7fff001feec9 = t279;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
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
    *(uint8_t*)0x7fff001fef2f = t287;
    *(uint8_t*)0x7fff001fef2e = t288;
    *(uint8_t*)0x7fff001fef2d = t289;
    *(uint8_t*)0x7fff001fef2c = t290;
    *(uint8_t*)0x7fff001fef2b = t291;
    *(uint8_t*)0x7fff001fef2a = t292;
    *(uint8_t*)0x7fff001fef29 = t293;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t294;
    *(uint8_t*)0x7fff001fef3e = t295;
    *(uint8_t*)0x7fff001fef3d = t296;
    *(uint8_t*)0x7fff001fef3c = t297;
    *(uint8_t*)0x7fff001fef3b = t298;
    *(uint8_t*)0x7fff001fef3a = t299;
    *(uint8_t*)0x7fff001fef39 = t300;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t301;
    *(uint8_t*)0x7fff001fef46 = t302;
    *(uint8_t*)0x7fff001fef45 = t303;
    *(uint8_t*)0x7fff001fef44 = t304;
    *(uint8_t*)0x7fff001fef43 = t305;
    *(uint8_t*)0x7fff001fef42 = t306;
    *(uint8_t*)0x7fff001fef41 = t307;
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
    *(uint8_t*)0x7fff001fef67 = t308;
    *(uint8_t*)0x7fff001fef66 = t309;
    *(uint8_t*)0x7fff001fef65 = t310;
    *(uint8_t*)0x7fff001fef64 = t311;
    *(uint8_t*)0x7fff001fef63 = t312;
    *(uint8_t*)0x7fff001fef62 = t313;
    *(uint8_t*)0x7fff001fef61 = t314;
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
    *(uint8_t*)0x7fff001fef97 = t315;
    *(uint8_t*)0x7fff001fef96 = t316;
    *(uint8_t*)0x7fff001fef95 = t317;
    *(uint8_t*)0x7fff001fef94 = t318;
    *(uint8_t*)0x7fff001fef93 = t319;
    *(uint8_t*)0x7fff001fef92 = t320;
    *(uint8_t*)0x7fff001fef91 = t321;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t322;
    *(uint8_t*)0x7fff001fef9e = t323;
    *(uint8_t*)0x7fff001fef9d = t324;
    *(uint8_t*)0x7fff001fef9c = t325;
    *(uint8_t*)0x7fff001fef9b = t326;
    *(uint8_t*)0x7fff001fef9a = t327;
    *(uint8_t*)0x7fff001fef99 = t328;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t329;
    *(uint8_t*)0x7fff001fefb6 = t330;
    *(uint8_t*)0x7fff001fefb5 = t331;
    *(uint8_t*)0x7fff001fefb4 = t332;
    *(uint8_t*)0x7fff001fefb3 = t333;
    *(uint8_t*)0x7fff001fefb2 = t334;
    *(uint8_t*)0x7fff001fefb1 = t335;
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

    // 0x1403b64d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141233864: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141233872: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141233884: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141233896: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1412338ab: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1422a0064: push rbp
    *(uint8_t*)0x7fff001fee37 = t308;
    *(uint8_t*)0x7fff001fee36 = t309;
    *(uint8_t*)0x7fff001fee35 = t310;
    *(uint8_t*)0x7fff001fee34 = t311;
    *(uint8_t*)0x7fff001fee33 = t312;
    *(uint8_t*)0x7fff001fee32 = t313;
    *(uint8_t*)0x7fff001fee31 = t314;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422a0093: cmp r9, rax
    *(bytes<0>*)<sym> = 0x68cbaa31aea4059f;

    // 0x1422a0099: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2854;

    // 0x1422a00aa: cmp r9, rax
    *(bytes<0>*)<sym> = 0x68cbaa31aea405a0;

    // 0x1422a00b1: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2884;

    // 0x1422a00c6: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x1422a015b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3082;

    // 0x1422a016c: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2953;

    // 0x1422a0192: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3044;

    // 0x1422a01a9: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3191;

    // 0x1422a01ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a01f6: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3293;

    // 0x1422a020a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3310;

    // 0x1422a0239: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xed;
    *(uint64_t*)0x7fff001fee20 = v3376;

    // 0x1422a0247: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1b31c67e867e5b7b;

    // 0x1422a024a: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1422a025a: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1b31c67e867e5b7c;

    // 0x1422a02b5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v3501;

    // 0x1422a033e: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3546;

    // 0x1422a0374: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3633;

    // 0x1422a03c4: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3428;

    // 0x1422a03f7: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3901;

    // 0x1422a042c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3948;

    // 0x1422a0440: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3971;

    // 0x1422a052b: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4230;

    // 0x1422a0535: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t336;
    *(uint8_t*)0x7fff001fed46 = t337;
    *(uint8_t*)0x7fff001fed45 = t338;
    *(uint8_t*)0x7fff001fed44 = t339;
    *(uint8_t*)0x7fff001fed43 = t340;
    *(uint8_t*)0x7fff001fed42 = t341;
    *(uint8_t*)0x7fff001fed41 = t342;
    *(uint64_t*)0x7fff001fed40 = v4245;

    // 0x1422a0589: cmp r15, rax
    *(bytes<0>*)<sym> = t343;

    // 0x1422a0594: and eax, r14d
    *(bytes<0>*)<sym> = t344;

    // 0x1422a0597: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t345;
    *(uint8_t*)0x7fff001fedd6 = t346;
    *(uint8_t*)0x7fff001fedd5 = t347;
    *(uint8_t*)0x7fff001fedd4 = t348;
    *(uint8_t*)0x7fff001fedd3 = t349;
    *(uint8_t*)0x7fff001fedd2 = t350;
    *(uint8_t*)0x7fff001fedd1 = t351;
    *(uint64_t*)0x7fff001fedd0 = v4360;

    // 0x1422a05a9: cmp r9, rax
    *(bytes<0>*)<sym> = 0x80370f9b6f3c695f;

    // 0x1422a05ac: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1422a05bc: cmp r9, rax
    *(bytes<0>*)<sym> = 0x80370f9b6f3c6960;

    // 0x1422a05f4: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x19;
    *(uint8_t*)0x7fff001fedce = 0x35;
    *(uint8_t*)0x7fff001fedcd = 0x98;
    *(uint8_t*)0x7fff001fedcc = 0xaf;
    *(uint8_t*)0x7fff001fedcb = 0x2;
    *(uint8_t*)0x7fff001fedca = 0xc1;
    *(uint8_t*)0x7fff001fedc9 = 0x94;
    *(uint64_t*)0x7fff001fedc8 = v4457;

    // 0x1422a05fd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t352;
    *(uint8_t*)0x7fff001fedb6 = t353;
    *(uint8_t*)0x7fff001fedb5 = t354;
    *(uint8_t*)0x7fff001fedb4 = t355;
    *(uint8_t*)0x7fff001fedb3 = t356;
    *(uint8_t*)0x7fff001fedb2 = t357;
    *(uint8_t*)0x7fff001fedb1 = t358;
    *(uint64_t*)0x7fff001fedb0 = v4470;

    // 0x1422a0609: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t359;
    *(uint8_t*)0x7fff001fedbe = t360;
    *(uint8_t*)0x7fff001fedbd = t361;
    *(uint8_t*)0x7fff001fedbc = t362;
    *(uint8_t*)0x7fff001fedbb = t363;
    *(uint8_t*)0x7fff001fedba = t364;
    *(uint8_t*)0x7fff001fedb9 = t365;
    *(uint64_t*)0x7fff001fedb8 = v4483;

    // 0x1422a0615: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t366;
    *(uint8_t*)0x7fff001fed7e = t367;
    *(uint8_t*)0x7fff001fed7d = t368;
    *(uint8_t*)0x7fff001fed7c = t369;
    *(uint8_t*)0x7fff001fed7b = t370;
    *(uint8_t*)0x7fff001fed7a = t371;
    *(uint8_t*)0x7fff001fed79 = t372;
    *(uint64_t*)0x7fff001fed78 = v4496;

    // 0x1422a0624: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4509;

    // 0x1422a0633: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t373;
    *(uint8_t*)0x7fff001fed66 = t374;
    *(uint8_t*)0x7fff001fed65 = t375;
    *(uint8_t*)0x7fff001fed64 = t376;
    *(uint8_t*)0x7fff001fed63 = t377;
    *(uint8_t*)0x7fff001fed62 = t378;
    *(uint8_t*)0x7fff001fed61 = t379;
    *(uint64_t*)0x7fff001fed60 = v4522;

    // 0x1422a0642: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x9;
    *(uint8_t*)0x7fff001fedae = 0x1;
    *(uint8_t*)0x7fff001fedad = 0x3a;
    *(uint8_t*)0x7fff001fedac = 0xa;
    *(uint8_t*)0x7fff001fedab = 0x41;
    *(uint8_t*)0x7fff001fedaa = 0xa4;
    *(uint8_t*)0x7fff001feda9 = 0x3;
    *(uint64_t*)0x7fff001feda8 = v4535;

    // 0x1422a0651: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x64;
    *(uint8_t*)0x7fff001fed6e = 0x6d;
    *(uint8_t*)0x7fff001fed6d = 0xf7;
    *(uint8_t*)0x7fff001fed6c = 0xa0;
    *(uint8_t*)0x7fff001fed6b = 0x86;
    *(uint8_t*)0x7fff001fed6a = 0x1d;
    *(uint8_t*)0x7fff001fed69 = 0x59;
    *(uint64_t*)0x7fff001fed68 = v4548;

    // 0x1422a0660: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x9;
    *(uint8_t*)0x7fff001fed86 = 0x85;
    *(uint8_t*)0x7fff001fed85 = 0x4d;
    *(uint8_t*)0x7fff001fed84 = 0x6b;
    *(uint8_t*)0x7fff001fed83 = 0x54;
    *(uint8_t*)0x7fff001fed82 = 0xf7;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint64_t*)0x7fff001fed80 = v4561;

    // 0x1422a066b: mov qword ptr [r10 + rax], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8;
    *(uint64_t*)0x7fff001ff008 = v3536;

    // 0x1422a072d: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0xda;
    *(uint8_t*)0x7fff001fede6 = 0x6e;
    *(uint8_t*)0x7fff001fede5 = 0x99;
    *(uint8_t*)0x7fff001fede4 = 0x49;
    *(uint8_t*)0x7fff001fede3 = 0xcc;
    *(uint8_t*)0x7fff001fede2 = 0xbd;
    *(uint8_t*)0x7fff001fede1 = 0x5a;
    *(uint64_t*)0x7fff001fede0 = v2835;

    // 0x1422a073d: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4830;

    // 0x1422a075f: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t380;
    *(uint8_t*)0x7fff001fee2f = t380;

    // 0x1422a0763: and r13d, edi
    *(bytes<0>*)<sym> = t381;

    // 0x1422a08c8: and r15d, ecx
    *(bytes<0>*)<sym> = t382;

    // 0x1422a08cb: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t383;
    *(uint8_t*)0x7fff001fee1e = t384;
    *(uint8_t*)0x7fff001fee1d = t385;
    *(uint8_t*)0x7fff001fee1c = t386;
    *(uint8_t*)0x7fff001fee1b = t387;
    *(uint8_t*)0x7fff001fee1a = t388;
    *(uint8_t*)0x7fff001fee19 = t389;
    *(uint64_t*)0x7fff001fee18 = v5306;

    // 0x1422a08e1: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x89;
    *(uint8_t*)0x7fff001fedf6 = 0xd3;
    *(uint8_t*)0x7fff001fedf5 = 0xc9;
    *(uint8_t*)0x7fff001fedf4 = 0x62;
    *(uint8_t*)0x7fff001fedf3 = 0x49;
    *(uint8_t*)0x7fff001fedf2 = 0x2e;
    *(uint8_t*)0x7fff001fedf1 = 0xc9;
    *(uint64_t*)0x7fff001fedf0 = v5344;

    // 0x1422a0940: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x4;
    *(uint8_t*)0x7fff001fedfe = 0x4c;
    *(uint8_t*)0x7fff001fedfd = 0x40;
    *(uint8_t*)0x7fff001fedfc = 0xd4;
    *(uint8_t*)0x7fff001fedfb = 0x22;
    *(uint8_t*)0x7fff001fedfa = 0x33;
    *(uint8_t*)0x7fff001fedf9 = 0xd6;
    *(uint64_t*)0x7fff001fedf8 = v5455;

    // 0x1422a097f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5524;

    // 0x1422a09b5: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t390;
    *(uint8_t*)0x7fff001fee06 = t391;
    *(uint8_t*)0x7fff001fee05 = t392;
    *(uint8_t*)0x7fff001fee04 = t393;
    *(uint8_t*)0x7fff001fee03 = t394;
    *(uint8_t*)0x7fff001fee02 = t395;
    *(uint8_t*)0x7fff001fee01 = t396;
    *(uint64_t*)0x7fff001fee00 = v5603;

    // 0x1422a09e5: movzx eax, cl
    *(bytes<0>*)<sym> = t397;
    *(bytes<0>*)<sym> = t398;

    // 0x1422a09e8: or eax, ebx
    *(bytes<0>*)<sym> = t399;

    // 0x1422a09f1: and eax, ecx
    *(bytes<0>*)<sym> = t400;

    // 0x1422a09f3: movzx eax, al
    *(bytes<0>*)<sym> = t401;
    *(bytes<0>*)<sym> = t402;

    // 0x1422a0a00: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t403;
    *(uint8_t*)0x7fff001fee46 = t404;
    *(uint8_t*)0x7fff001fee45 = t405;
    *(uint8_t*)0x7fff001fee44 = t406;
    *(uint8_t*)0x7fff001fee43 = t407;
    *(uint8_t*)0x7fff001fee42 = t408;
    *(uint8_t*)0x7fff001fee41 = t409;
    *(uint64_t*)0x7fff001fee40 = v5611;

    // 0x1422a0a04: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t410;
    *(uint8_t*)0x7fff001fee4e = t411;
    *(uint8_t*)0x7fff001fee4d = t412;
    *(uint8_t*)0x7fff001fee4c = t413;
    *(uint8_t*)0x7fff001fee4b = t414;
    *(uint8_t*)0x7fff001fee4a = t415;
    *(uint8_t*)0x7fff001fee49 = t416;
    *(uint64_t*)0x7fff001fee48 = v5718;

    // 0x1422a0a46: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v5800;

    // 0x1422a0aeb: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t417;
    *(uint8_t*)0x7fff001fee16 = t418;
    *(uint8_t*)0x7fff001fee15 = t419;
    *(uint8_t*)0x7fff001fee14 = t420;
    *(uint8_t*)0x7fff001fee13 = t421;
    *(uint8_t*)0x7fff001fee12 = t422;
    *(uint8_t*)0x7fff001fee11 = t423;
    *(uint64_t*)0x7fff001fee10 = v5946;

    // 0x1422a0b1d: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t424;
    *(uint8_t*)0x7fff001fef36 = t425;
    *(uint8_t*)0x7fff001fef35 = t426;
    *(uint8_t*)0x7fff001fef34 = t427;
    *(uint8_t*)0x7fff001fef33 = t428;
    *(uint8_t*)0x7fff001fef32 = t429;
    *(uint8_t*)0x7fff001fef31 = t430;
    *(uint64_t*)0x7fff001fef30 = v6033;

    // 0x1422a0b33: movzx eax, dl
    *(bytes<0>*)<sym> = t431;
    *(bytes<0>*)<sym> = t432;

    // 0x1422a0b59: mov qword ptr [r9 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t433;
    *(uint8_t*)0x7fff001fef46 = t434;
    *(uint8_t*)0x7fff001fef45 = t435;
    *(uint8_t*)0x7fff001fef44 = t436;
    *(uint8_t*)0x7fff001fef43 = t437;
    *(uint8_t*)0x7fff001fef42 = t438;
    *(uint8_t*)0x7fff001fef41 = t439;
    *(uint64_t*)0x7fff001fef40 = v6124;

    // 0x1422a0b86: mov qword ptr [r9 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v6166;

    // 0x1422a0b8d: mov qword ptr [r9 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v6153;

    // 0x1422a0c5d: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
    *(uint64_t*)0x7fff001fefb0 = v6422;

    // 0x1422a0ccb: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t447;
    *(uint8_t*)0x7fff001fefde = t448;
    *(uint8_t*)0x7fff001fefdd = t449;
    *(uint8_t*)0x7fff001fefdc = t450;
    *(uint8_t*)0x7fff001fefdb = t451;
    *(uint8_t*)0x7fff001fefda = t452;
    *(uint8_t*)0x7fff001fefd9 = t453;
    *(uint64_t*)0x7fff001fefd8 = v6545;

    // 0x1422a0ce6: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6578;

    // 0x1422a0ced: mov qword ptr [r14 + 0x1a8], r12
    *(uint64_t*)0x7fff001fefe8 = v5845;

    // 0x1422a0d29: mov qword ptr [r14 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t454;
    *(uint8_t*)0x7fff001feff6 = t455;
    *(uint8_t*)0x7fff001feff5 = t456;
    *(uint8_t*)0x7fff001feff4 = t457;
    *(uint8_t*)0x7fff001feff3 = t458;
    *(uint8_t*)0x7fff001feff2 = t459;
    *(uint8_t*)0x7fff001feff1 = t460;
    *(uint64_t*)0x7fff001feff0 = v6654;

    // 0x1403cb45e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1403cb463;

    // 0x1403cb46b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1403cb46f;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001feff7 = t461;
    *(uint8_t*)0x7fff001feff6 = t462;
    *(uint8_t*)0x7fff001feff5 = t463;
    *(uint8_t*)0x7fff001feff4 = t464;
    *(uint8_t*)0x7fff001feff3 = t465;
    *(uint8_t*)0x7fff001feff2 = t466;
    *(uint8_t*)0x7fff001feff1 = t467;
    *(uint64_t*)0x7fff001feff0 = v6883;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fefef = t468;
    *(uint8_t*)0x7fff001fefee = t469;
    *(uint8_t*)0x7fff001fefed = t470;
    *(uint8_t*)0x7fff001fefec = t471;
    *(uint8_t*)0x7fff001fefeb = t472;
    *(uint8_t*)0x7fff001fefea = t473;
    *(uint8_t*)0x7fff001fefe9 = t474;
    *(uint64_t*)0x7fff001fefe8 = v6915;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fefe7 = t475;
    *(uint8_t*)0x7fff001fefe6 = t476;
    *(uint8_t*)0x7fff001fefe5 = t477;
    *(uint8_t*)0x7fff001fefe4 = t478;
    *(uint8_t*)0x7fff001fefe3 = t479;
    *(uint8_t*)0x7fff001fefe2 = t480;
    *(uint8_t*)0x7fff001fefe1 = t481;
    *(uint64_t*)0x7fff001fefe0 = v6913;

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
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x8f704458a60cdb34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x8f704458a60cdb36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x8f704458a60cdb38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x8f704458a60cdb3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x8f704458a60cdb3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x8f704458a60cdb3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x8f704458a60cdb40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x8f704458a60cdb42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x8f704458a60cdb44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x8f704458a60cdb46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x8f704458a60cdb48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x8f704458a60cdb4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x8f704458a60cdb4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x8f704458a60cdb4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x8f704458a60cdb50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x8f704458a60cdb52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x8f704458a60cdb54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x8f704458a60cdb56: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x8f704458a60cdb58: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x8f704458a60cdb5a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x8f704458a60cdb5c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x8f704458a60cdb5e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x8f704458a60cdb60: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x8f704458a60cdb62: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x8f704458a60cdb64: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x8f704458a60cdb66: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x8f704458a60cdb68: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x8f704458a60cdb6a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x8f704458a60cdb6c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x8f704458a60cdb6e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x8f704458a60cdb70: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x8f704458a60cdb72: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x8f704458a60cdb74: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x8f704458a60cdb76: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x8f704458a60cdb78: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x8f704458a60cdb7a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x8f704458a60cdb7c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x8f704458a60cdb7e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x8f704458a60cdb80: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x8f704458a60cdb82: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x8f704458a60cdb84: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x8f704458a60cdb86: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;
```
