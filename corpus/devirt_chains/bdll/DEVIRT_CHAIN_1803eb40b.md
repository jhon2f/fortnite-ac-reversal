# Devirtualized pseudocode — chain bdll_1803eb40b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803eb40b` |
| seed | `0x7021613ad7c4fa51` |
| insns_emulated | `876` |
| expected_insns | `784` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 774 |
| raw mem_writes | 1101 |
| stmts after lifting | 1875 |
| constant-only writes before fold | 978 |
| constant-only writes after fold  | 978 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 414 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2820)
    t2 = (v3225 - v2962)
    t3 = (v2824 - v3713)
    t4 = (v3715 - v3742)
    t5 = (v3757 + v3749)
    t6 = (v3742 + v3713)
    t7 = (v3771 + v3767)
    t8 = (v3802 ^ v3798)
    t9 = (v3804 * v3798)
   t10 = (v3815 >> 0x3c)
   t11 = (v3824 >> 0x20)
   t12 = (v3826 >> (zext<64>(extract<7:0>(v3817)) & 0x3f))
   t13 = (v3842 ^ v3840)
   t14 = (v3846 * v3840)
   t15 = (v3857 >> 0x3c)
   t16 = (v3866 >> 0x20)
   t17 = (v3868 >> (zext<64>(extract<7:0>(v3859)) & 0x3f))
   t18 = (v3833 ^ v3811)
   t19 = (v3882 * v3798)
   t20 = (v3875 ^ v3853)
   t21 = (v3893 * v3840)
   t22 = (v3889 ^ v3900)
   t23 = (v3911 + v3904)
   t24 = (v3923 ^ v3921)
   t25 = (v3925 * v3921)
   t26 = (v3936 >> 0x3c)
   t27 = (v3945 >> 0x20)
   t28 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t29 = (v3954 ^ v3932)
   t30 = (v3961 * v3921)
   t31 = (v3968 ^ v3900)
   t32 = (v3979 ^ v3972)
   t33 = (v3990 ^ v3988)
   t34 = (v3992 * v3988)
   t35 = (v4003 >> 0x3c)
   t36 = (v4012 >> 0x20)
   t37 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
   t38 = (v4021 ^ v3999)
   t39 = (v4028 * v3988)
   t40 = (v4035 ^ v3900)
   t41 = (v4046 ^ v4039)
   t42 = (v4048 | v3981)
   t43 = concat(0x0, ((v4090 == 1) ? 0x1 : 0x0))
   t44 = (v4096 ^ v4094)
   t45 = (v4098 * v4094)
   t46 = (v4109 >> 0x3c)
   t47 = (v4118 >> 0x20)
   t48 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t49 = (v4127 ^ v4105)
   t50 = (v4149 * v4094)
   t51 = (v4156 ^ v3900)
   t52 = concat(0x0, ((v4182 == 1) ? 0x1 : 0x0))
   t53 = (v4192 ^ v4188)
   t54 = (v4194 * v4188)
   t55 = (v4205 >> 0x3c)
   t56 = (v4214 >> 0x20)
   t57 = (v4216 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t58 = zext<?>(v4230)
   t59 = (v4223 ^ v4201)
   t60 = (v4251 * v4188)
   t61 = (v4264 ^ v4262)
   t62 = (v4266 * v4262)
   t63 = (v4277 >> 0x3c)
   t64 = (v4286 >> 0x20)
   t65 = (v4288 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t66 = (v4295 ^ v4273)
   t67 = (v4302 * v4262)
   t68 = (v4258 ^ v4309)
   t69 = (v4320 ^ v4313)
   t70 = (v4331 ^ v4329)
   t71 = (v4333 * v4329)
   t72 = (v4344 >> 0x3c)
   t73 = (v4353 >> 0x20)
   t74 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t75 = (v4362 ^ v4340)
   t76 = (v4369 * v4329)
   t77 = (v4376 ^ v4309)
   t78 = (v4389 ^ v4387)
   t79 = (v4391 * v4387)
   t80 = (v4402 >> 0x3c)
   t81 = (v4411 >> 0x20)
   t82 = (v4413 >> (zext<64>(extract<7:0>(v4404)) & 0x3f))
   t83 = (v4427 ^ v4380)
   t84 = (v4429 | v4322)
   t85 = (v4420 ^ v4398)
   t86 = (v4443 * v4387)
   t87 = (v4450 ^ v4309)
   t88 = (v4461 ^ v4454)
   t89 = (v3913 * v4238)
   t90 = (v4496 - v4470)
   t91 = (v4463 | v4436)
   t92 = concat(0x0, ((v4522 == 1) ? 0x1 : 0x0))
   t93 = (v4190 ^ v4528)
   t94 = (v4530 * v4528)
   t95 = (v4541 >> 0x3c)
   t96 = (v4550 >> 0x20)
   t97 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
   t98 = zext<?>(v4566)
   t99 = (v4559 ^ v4537)
  t100 = (v4585 * v4528)
  t101 = (v4592 ^ v4309)
  t102 = (v4506 + v4470)
  t103 = (v4596 - v4603)
  t104 = (v4619 + v4611)
  t105 = (v4621 * v4567)
  t106 = (v4669 + v4603)
  t107 = (v4863 - v4673)
  t108 = (v5079 - v4673)
  t109 = (v5086 - v4890)
  t110 = (v5115 + v5094)
  t111 = (v5129 ^ v5125)
  t112 = (v5131 * v5125)
  t113 = (v5142 >> 0x3c)
  t114 = (v5151 >> 0x20)
  t115 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
  t116 = (v5169 ^ v5167)
  t117 = (v5171 * v5167)
  t118 = (v5182 >> 0x3c)
  t119 = (v5191 >> 0x20)
  t120 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
  t121 = (v5160 ^ v5138)
  t122 = (v5207 * v5125)
  t123 = (v5200 ^ v5178)
  t124 = (v5218 * v5167)
  t125 = (v5225 ^ v5214)
  t126 = (v5236 ^ v5229)
  t127 = (v5249 ^ v5245)
  t128 = (v5251 * v5245)
  t129 = (v5262 >> 0x3c)
  t130 = (v5271 >> 0x20)
  t131 = (v5273 >> (zext<64>(extract<7:0>(v5264)) & 0x3f))
  t132 = (v5280 ^ v5258)
  t133 = (v5287 * v5245)
  t134 = (v5294 ^ v5214)
  t135 = (v5305 ^ v5298)
  t136 = (v5329 + v4673)
  t137 = (v5339 - v5331)
  t138 = (v5307 | v5238)
  t139 = concat(0x514071, ((v5371 == 1) ? 0x1 : 0x0))
  t140 = (v5377 ^ v5375)
  t141 = (v5381 * v5375)
  t142 = (v5392 >> 0x3c)
  t143 = (v5401 >> 0x20)
  t144 = (v5403 >> (zext<64>(extract<7:0>(v5394)) & 0x3f))
  t145 = concat(0x514071, (((v5371 == 1) ? 0x1 : 0x0) & 0x1))
  t146 = (v5410 ^ v5388)
  t147 = (v5439 * v5375)
  t148 = (v5446 ^ v5214)
  t149 = concat(0x0, ((v5472 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v5506)
  t151 = zext<?>(v5509)
  t152 = (v5519 ^ v5517)
  t153 = (v5521 * v5517)
  t154 = (v5532 >> 0x3c)
  t155 = (v5541 >> 0x20)
  t156 = (v5543 >> (zext<64>(extract<7:0>(v5534)) & 0x3f))
  t157 = (v5550 ^ v5528)
  t158 = (v5557 * v5517)
  t159 = (v5564 ^ v5214)
  t160 = (v5568 - v4673)
  t161 = (v5575 - v4890)
  t162 = (v5591 - v5362)
  t163 = (v5607 + v5599)
  t164 = (v5331 + v2792)
  t165 = (v5617 + v5362)
  t166 = (v5633 + v5625)
  t167 = (v5609 * v5510)
  t168 = (v5635 + v5643)
  t169 = (v5666 - v5379)
  t170 = (v5678 | v5680)
  t171 = (v5689 * v5668)
  t172 = (v5501 - v5379)
  t173 = (v5704 - v5691)
  t174 = (v5720 + v5691)
  t175 = (v5379 + v5724)
  t176 = (v5740 - v5724)
  t177 = -(v5724)
  t178 = (v5732 + v5758)
  t179 = (v5742 - v5758)
  t180 = (v5770 * v5510)
  t181 = (v5778 + v5762)
  t182 = (v5830 - v5832)
  t183 = (v5846 - v5832)
  t184 = (v5848 - v5842)
  t185 = (v5856 * v5676)
  t186 = (v5842 + v5875)
  t187 = (v5832 + v5879)
  t188 = (v5897 * v5682)
  t189 = (v5922 - v5916)
  t190 = (v5944 | v5510)
  t191 = (v5951 | v5676)
  t192 = (v5958 | v5697)
  t193 = (v5974 - v5972)
  t194 = (v5682 * v5976)
  t195 = (v5972 + v5984)
  t196 = (v5495 - v5988)
  t197 = -(v5879)
  t198 = (v6027 - v5875)
  t199 = (v5887 + v6023)
  t200 = (v6029 - v6023)
  t201 = (v6045 * v5510)
  t202 = (v6053 + v6037)
  t203 = (v5938 + v5916)
  t204 = (v6081 - v6065)
  t205 = -(v6065)
  t206 = (v6073 + v6099)
  t207 = (v6083 - v6099)
  t208 = (v6111 * v5510)
  t209 = (v6119 + v6103)
  t210 = (v6145 - v5988)
  t211 = (v6152 - v6004)
  t212 = (v6168 + v6160)
  t213 = (v5988 + v6004)
  t214 = (v6004 + v5984)
  t215 = (v5976 - v6186)
  t216 = (v6178 + v6202)
  t217 = (v6194 - v6202)
  t218 = (v6214 * v5510)
  t219 = (v6222 + v6206)
  t220 = (v6236 + v2820)
  t221 = (v6246 * v5965)
  t222 = (v6238 * v5965)
  t223 = (v6248 + v6133)
  t224 = (v6252 + v6133)
  t225 = (v6272 | v5942)
  t226 = concat(extract<63:8>(v5984), 0x0)
  t227 = concat(extract<63:8>(v6234), 0x1)
  t228 = concat(extract<63:8>(v6234), 0x0)
  t229 = (v6404 * v3568)
  t230 = (v6411 + v3589)
  t231 = (v6505 * v6507)
  t232 = (v6513 * v6507)
  t233 = (v6519 + v6515)
  t234 = (v6515 - v6529)
  t235 = (v6541 + v6533)
  t236 = (v6543 * v4567)
  t237 = (v6533 - v6551)
  t238 = (v6563 + v6555)
  t239 = (v6555 - v6573)
  t240 = (v6585 + v6577)
  t241 = (v6607 + v6599)
  t242 = (v6599 - v6617)
  t243 = (v6629 + v6621)
  t244 = (v6631 * v5510)
  t245 = (v6509 + v6445)
  t246 = (v6643 + v6529)
  t247 = (v6651 + v6551)
  t248 = (v6659 + v6573)
  t249 = (v6675 + v6617)
  t250 = (v6683 + v6639)
  t251 = (v6699 + v6691)
  t252 = (v6701 + v5647)
  t253 = (v6865 * v6863)
  t254 = (v6871 >> 0x20)
  t255 = (v6880 >> 0x3c)
  t256 = (v6873 >> (zext<64>(extract<7:0>(v6882)) & 0x3f))
  t257 = (v6889 ^ v6867)
  t258 = (v6896 * v6863)
  t259 = (v6903 ^ v6861)
  t260 = (v6914 * v6907)
  t261 = (v6920 ^ v6916)
  t262 = (v6907 * v6937)
  t263 = (v6943 ^ v6939)
  t264 = (v6962 * v6859)
  t265 = extract<127:64>((zext<?>(v6962) * zext<?>(v6859)))
  t266 = extract<63:0>(bvudiv(concat(v6965, v6964), zext<?>(v6751)))
  t267 = extract<63:0>(bvurem(concat(v6965, v6964), zext<?>(v6751)))
  t268 = extract<63:56>(v2059)
  t269 = extract<55:48>(v2059)
  t270 = extract<47:40>(v2059)
  t271 = extract<39:32>(v2059)
  t272 = extract<31:24>(v2059)
  t273 = extract<23:16>(v2059)
  t274 = extract<15:8>(v2059)
  t275 = extract<63:56>(v2050)
  t276 = extract<55:48>(v2050)
  t277 = extract<47:40>(v2050)
  t278 = extract<39:32>(v2050)
  t279 = extract<31:24>(v2050)
  t280 = extract<23:16>(v2050)
  t281 = extract<15:8>(v2050)
  t282 = extract<63:56>(v2056)
  t283 = extract<55:48>(v2056)
  t284 = extract<47:40>(v2056)
  t285 = extract<39:32>(v2056)
  t286 = extract<31:24>(v2056)
  t287 = extract<23:16>(v2056)
  t288 = extract<15:8>(v2056)
  t289 = extract<63:56>(v2048)
  t290 = extract<55:48>(v2048)
  t291 = extract<47:40>(v2048)
  t292 = extract<39:32>(v2048)
  t293 = extract<31:24>(v2048)
  t294 = extract<23:16>(v2048)
  t295 = extract<15:8>(v2048)
  t296 = extract<63:56>(v2049)
  t297 = extract<55:48>(v2049)
  t298 = extract<47:40>(v2049)
  t299 = extract<39:32>(v2049)
  t300 = extract<31:24>(v2049)
  t301 = extract<23:16>(v2049)
  t302 = extract<15:8>(v2049)
  t303 = extract<63:56>(v2055)
  t304 = extract<55:48>(v2055)
  t305 = extract<47:40>(v2055)
  t306 = extract<39:32>(v2055)
  t307 = extract<31:24>(v2055)
  t308 = extract<23:16>(v2055)
  t309 = extract<15:8>(v2055)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2051)
  t318 = extract<55:48>(v2051)
  t319 = extract<47:40>(v2051)
  t320 = extract<39:32>(v2051)
  t321 = extract<31:24>(v2051)
  t322 = extract<23:16>(v2051)
  t323 = extract<15:8>(v2051)
  t324 = extract<63:56>(v2247)
  t325 = extract<55:48>(v2247)
  t326 = extract<47:40>(v2247)
  t327 = extract<39:32>(v2247)
  t328 = extract<31:24>(v2247)
  t329 = extract<23:16>(v2247)
  t330 = extract<15:8>(v2247)
  t331 = extract<63:56>(v2058)
  t332 = extract<55:48>(v2058)
  t333 = extract<47:40>(v2058)
  t334 = extract<39:32>(v2058)
  t335 = extract<31:24>(v2058)
  t336 = extract<23:16>(v2058)
  t337 = extract<15:8>(v2058)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2057)
  t346 = extract<55:48>(v2057)
  t347 = extract<47:40>(v2057)
  t348 = extract<39:32>(v2057)
  t349 = extract<31:24>(v2057)
  t350 = extract<23:16>(v2057)
  t351 = extract<15:8>(v2057)
  t352 = extract<63:56>(v2805)
  t353 = extract<55:48>(v2805)
  t354 = extract<47:40>(v2805)
  t355 = extract<39:32>(v2805)
  t356 = extract<31:24>(v2805)
  t357 = extract<23:16>(v2805)
  t358 = extract<15:8>(v2805)
  t359 = extract<63:56>(v2820)
  t360 = extract<55:48>(v2820)
  t361 = extract<47:40>(v2820)
  t362 = extract<39:32>(v2820)
  t363 = extract<31:24>(v2820)
  t364 = extract<23:16>(v2820)
  t365 = extract<15:8>(v2820)
  t366 = extract<63:56>(v2907)
  t367 = extract<55:48>(v2907)
  t368 = extract<47:40>(v2907)
  t369 = extract<39:32>(v2907)
  t370 = extract<31:24>(v2907)
  t371 = extract<23:16>(v2907)
  t372 = extract<15:8>(v2907)
  t373 = extract<63:56>(v2949)
  t374 = extract<55:48>(v2949)
  t375 = extract<47:40>(v2949)
  t376 = extract<39:32>(v2949)
  t377 = extract<31:24>(v2949)
  t378 = extract<23:16>(v2949)
  t379 = extract<15:8>(v2949)
  t380 = extract<63:56>(v2964)
  t381 = extract<55:48>(v2964)
  t382 = extract<47:40>(v2964)
  t383 = extract<39:32>(v2964)
  t384 = extract<31:24>(v2964)
  t385 = extract<23:16>(v2964)
  t386 = extract<15:8>(v2964)
  t387 = extract<63:56>(v2977)
  t388 = extract<55:48>(v2977)
  t389 = extract<47:40>(v2977)
  t390 = extract<39:32>(v2977)
  t391 = extract<31:24>(v2977)
  t392 = extract<23:16>(v2977)
  t393 = extract<15:8>(v2977)
  t394 = extract<63:56>(v3003)
  t395 = extract<55:48>(v3003)
  t396 = extract<47:40>(v3003)
  t397 = extract<39:32>(v3003)
  t398 = extract<31:24>(v3003)
  t399 = extract<23:16>(v3003)
  t400 = extract<15:8>(v3003)
  t401 = extract<63:56>(v3018)
  t402 = extract<55:48>(v3018)
  t403 = extract<47:40>(v3018)
  t404 = extract<39:32>(v3018)
  t405 = extract<31:24>(v3018)
  t406 = extract<23:16>(v3018)
  t407 = extract<15:8>(v3018)
  t408 = extract<63:56>(v3725)
  t409 = extract<55:48>(v3725)
  t410 = extract<47:40>(v3725)
  t411 = extract<39:32>(v3725)
  t412 = extract<31:24>(v3725)
  t413 = extract<23:16>(v3725)
  t414 = extract<15:8>(v3725)
  t415 = extract<63:56>(v3779)
  t416 = extract<55:48>(v3779)
  t417 = extract<47:40>(v3779)
  t418 = extract<39:32>(v3779)
  t419 = extract<31:24>(v3779)
  t420 = extract<23:16>(v3779)
  t421 = extract<15:8>(v3779)
  t422 = (v4160 - v4167)
  t423 = (extract<31:0>(v4186) & extract<31:0>(v4092))
  t424 = extract<63:56>(v4231)
  t425 = extract<55:48>(v4231)
  t426 = extract<47:40>(v4231)
  t427 = extract<39:32>(v4231)
  t428 = extract<31:24>(v4230)
  t429 = extract<23:16>(v4230)
  t430 = extract<15:8>(v4230)
  t431 = (extract<31:0>(v4526) & 0x1)
  t432 = extract<63:56>(v4567)
  t433 = extract<55:48>(v4567)
  t434 = extract<47:40>(v4567)
  t435 = extract<39:32>(v4567)
  t436 = extract<31:24>(v4566)
  t437 = extract<23:16>(v4566)
  t438 = extract<15:8>(v4566)
  t439 = extract<63:56>(v4890)
  t440 = extract<55:48>(v4890)
  t441 = extract<47:40>(v4890)
  t442 = extract<39:32>(v4890)
  t443 = extract<31:24>(v4890)
  t444 = extract<23:16>(v4890)
  t445 = extract<15:8>(v4890)
  t446 = (v5450 - v5457)
  t447 = (((v5371 == 1) ? 0x1 : 0x0) & 0x1)
  t448 = zext<?>(v5505)
  t449 = (extract<31:0>(v5503) & v5506)
  t450 = extract<63:56>(v5647)
  t451 = extract<55:48>(v5647)
  t452 = extract<47:40>(v5647)
  t453 = extract<39:32>(v5647)
  t454 = extract<31:24>(v5647)
  t455 = extract<23:16>(v5647)
  t456 = extract<15:8>(v5647)
  t457 = extract<63:56>(v5782)
  t458 = extract<55:48>(v5782)
  t459 = extract<47:40>(v5782)
  t460 = extract<39:32>(v5782)
  t461 = extract<31:24>(v5782)
  t462 = extract<23:16>(v5782)
  t463 = extract<15:8>(v5782)
  t464 = extract<63:56>(v5856)
  t465 = extract<55:48>(v5856)
  t466 = extract<47:40>(v5856)
  t467 = extract<39:32>(v5856)
  t468 = extract<31:24>(v5856)
  t469 = extract<23:16>(v5856)
  t470 = extract<15:8>(v5856)
  t471 = extract<63:56>(v5897)
  t472 = extract<55:48>(v5897)
  t473 = extract<47:40>(v5897)
  t474 = extract<39:32>(v5897)
  t475 = extract<31:24>(v5897)
  t476 = extract<23:16>(v5897)
  t477 = extract<15:8>(v5897)
  t478 = extract<63:56>(v6303)
  t479 = extract<55:48>(v6303)
  t480 = extract<47:40>(v6303)
  t481 = extract<39:32>(v6303)
  t482 = extract<31:24>(v6303)
  t483 = extract<23:16>(v6303)
  t484 = extract<15:8>(v6303)
  t485 = extract<63:56>(v6316)
  t486 = extract<55:48>(v6316)
  t487 = extract<47:40>(v6316)
  t488 = extract<39:32>(v6316)
  t489 = extract<31:24>(v6316)
  t490 = extract<23:16>(v6316)
  t491 = extract<15:8>(v6316)
  t492 = extract<63:56>(v6057)
  t493 = extract<55:48>(v6057)
  t494 = extract<47:40>(v6057)
  t495 = extract<39:32>(v6057)
  t496 = extract<31:24>(v6057)
  t497 = extract<23:16>(v6057)
  t498 = extract<15:8>(v6057)
  t499 = extract<63:56>(v6123)
  t500 = extract<55:48>(v6123)
  t501 = extract<47:40>(v6123)
  t502 = extract<39:32>(v6123)
  t503 = extract<31:24>(v6123)
  t504 = extract<23:16>(v6123)
  t505 = extract<15:8>(v6123)
  t506 = extract<63:56>(v6256)
  t507 = extract<55:48>(v6256)
  t508 = extract<47:40>(v6256)
  t509 = extract<39:32>(v6256)
  t510 = extract<31:24>(v6256)
  t511 = extract<23:16>(v6256)
  t512 = extract<15:8>(v6256)
  t513 = extract<63:56>(v6234)
  t514 = extract<55:48>(v6234)
  t515 = extract<47:40>(v6234)
  t516 = extract<39:32>(v6234)
  t517 = extract<31:24>(v6234)
  t518 = extract<23:16>(v6234)
  t519 = extract<15:8>(v6234)
  t520 = extract<63:56>(v6264)
  t521 = extract<55:48>(v6264)
  t522 = extract<47:40>(v6264)
  t523 = extract<39:32>(v6264)
  t524 = extract<31:24>(v6264)
  t525 = extract<23:16>(v6264)
  t526 = extract<15:8>(v6264)
  t527 = extract<63:56>(v6415)
  t528 = extract<55:48>(v6415)
  t529 = extract<47:40>(v6415)
  t530 = extract<39:32>(v6415)
  t531 = extract<31:24>(v6415)
  t532 = extract<23:16>(v6415)
  t533 = extract<15:8>(v6415)
  t534 = extract<63:56>(v6787)
  t535 = extract<55:48>(v6787)
  t536 = extract<47:40>(v6787)
  t537 = extract<39:32>(v6787)
  t538 = extract<31:24>(v6787)
  t539 = extract<23:16>(v6787)
  t540 = extract<15:8>(v6787)
  t541 = extract<63:56>(v6745)
  t542 = extract<55:48>(v6745)
  t543 = extract<47:40>(v6745)
  t544 = extract<39:32>(v6745)
  t545 = extract<31:24>(v6745)
  t546 = extract<23:16>(v6745)
  t547 = extract<15:8>(v6745)
  t548 = extract<63:56>(v6779)
  t549 = extract<55:48>(v6779)
  t550 = extract<47:40>(v6779)
  t551 = extract<39:32>(v6779)
  t552 = extract<31:24>(v6779)
  t553 = extract<23:16>(v6779)
  t554 = extract<15:8>(v6779)
  t555 = (v6773 & v6922)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1816b431d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b57e8f: mov rbp, rsp
    rbp = v2770;

    // 0x180b57e99: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b57ea1: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b57eaa: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180b57eaf: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x180b57eb7: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180b57ec6: mov rdx, rcx
    rdx = v2824;

    // 0x180b57ec9: sub rdx, rdi
    rdx = t1;

    // 0x180b57f02: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b57f25: imul rdx, r13
    rdx = v2828;

    // 0x180b57f29: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b57f35: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180b57f3d: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x180b57f49: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x180b57f67: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180b57f76: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180b57f7e: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180b57fd6: add r11, rdi
    r11 = v3079;

    // 0x180b57fef: or rdx, r8
    rdx = v3050;

    // 0x180b5800f: mov rdi, rcx
    rdi = v2824;

    // 0x180b58015: imul rdi, r13
    rdi = v3183;

    // 0x180b58037: mov rdx, rcx
    rdx = v2824;

    // 0x180b5803a: sub rdx, rax
    rdx = t2;

    // 0x180b5803d: imul rdx, r13
    rdx = v3227;

    // 0x180b58052: mov rax, rcx
    rax = v2824;

    // 0x180b58058: mov rdx, rax
    rdx = v3261;

    // 0x180b5806b: imul rdi, r13
    rdi = v3281;

    // 0x180b580cd: mov r8, rax
    r8 = v3261;

    // 0x180b580e0: imul r12, rdx
    r12 = v3409;

    // 0x180b58108: imul r8, r15
    r8 = v3459;

    // 0x180b58139: mov r15, qword ptr [rbp - 0x30]
    r15 = v2864;

    // 0x180b5813d: imul r9, r15
    r9 = v3498;

    // 0x180b58151: mov r8, rsi
    r8 = v3016;

    // 0x180b58196: imul rdi, rdx
    rdi = v3627;

    // 0x180b581c0: imul r8, r15
    r8 = v3666;

    // 0x180b581ce: mov r8, qword ptr [rbp - 0x10]
    r8 = v3018;

    // 0x180b581d2: sub rcx, r8
    rcx = t3;

    // 0x180b581d5: mov rax, r13
    rax = v2943;

    // 0x180b581d8: imul rax, rcx
    rax = v3715;

    // 0x180b581f0: sub rcx, rdi
    rcx = t4;

    // 0x180b581fd: add rax, rcx
    rax = t5;

    // 0x180b58200: imul rax, r13
    rax = v3759;

    // 0x180b58204: add rdi, r8
    rdi = t6;

    // 0x180b58207: add rdi, rax
    rdi = t7;

    // 0x180b5821b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2964;

    // 0x180b5821f: mov r9, rdi
    r9 = v3800;

    // 0x180b58222: xor r9, rax
    r9 = t8;

    // 0x180b58225: imul r9, rax
    r9 = t9;

    // 0x180b58229: mov rcx, r9
    rcx = v3811;

    // 0x180b5822c: shr rcx, 0x3c
    rcx = t10;

    // 0x180b58230: mov r8, r9
    r8 = v3811;

    // 0x180b58233: shr r8, 0x20
    r8 = t11;

    // 0x180b58237: shr r8, cl
    r8 = t12;

    // 0x180b58244: mov r15, rdi
    r15 = v3800;

    // 0x180b58247: mov r11, rdi
    r11 = v3800;

    // 0x180b5824a: xor r15, r14
    r15 = t13;

    // 0x180b5824d: imul r15, r14
    r15 = t14;

    // 0x180b58251: mov rcx, r15
    rcx = v3853;

    // 0x180b58254: shr rcx, 0x3c
    rcx = t15;

    // 0x180b58258: mov rdi, r15
    rdi = v3853;

    // 0x180b5825b: shr rdi, 0x20
    rdi = t16;

    // 0x180b5825f: shr rdi, cl
    rdi = t17;

    // 0x180b58262: xor r8, r9
    r8 = t18;

    // 0x180b58265: imul r8, rax
    r8 = t19;

    // 0x180b58269: xor rdi, r15
    rdi = t20;

    // 0x180b5826c: imul rdi, r14
    rdi = t21;

    // 0x180b58270: xor r8, rdi
    r8 = t22;

    // 0x180b5827d: add rdx, r8
    rdx = t23;

    // 0x180b5828a: mov r9, r11
    r9 = v3844;

    // 0x180b5828d: xor r9, r8
    r9 = t24;

    // 0x180b58290: imul r9, r8
    r9 = t25;

    // 0x180b58294: mov rcx, r9
    rcx = v3932;

    // 0x180b58297: shr rcx, 0x3c
    rcx = t26;

    // 0x180b5829b: mov r14, r9
    r14 = v3932;

    // 0x180b5829e: shr r14, 0x20
    r14 = t27;

    // 0x180b582a2: shr r14, cl
    r14 = t28;

    // 0x180b582a5: xor r14, r9
    r14 = t29;

    // 0x180b582a8: imul r14, r8
    r14 = t30;

    // 0x180b582ac: xor r14, rdi
    r14 = t31;

    // 0x180b582b9: xor r9, r14
    r9 = t32;

    // 0x180b582c6: mov r14, r11
    r14 = v3844;

    // 0x180b582c9: xor r14, r8
    r14 = t33;

    // 0x180b582cc: imul r14, r8
    r14 = t34;

    // 0x180b582d0: mov rcx, r14
    rcx = v3999;

    // 0x180b582d3: shr rcx, 0x3c
    rcx = t35;

    // 0x180b582d7: mov r15, r14
    r15 = v3999;

    // 0x180b582da: shr r15, 0x20
    r15 = t36;

    // 0x180b582de: shr r15, cl
    r15 = t37;

    // 0x180b582e1: xor r15, r14
    r15 = t38;

    // 0x180b582e4: imul r15, r8
    r15 = t39;

    // 0x180b582e8: xor r15, rdi
    r15 = t40;

    // 0x180b582f5: xor rcx, r15
    rcx = t41;

    // 0x180b582f8: imul r13, qword ptr [rbp - 0x78]
    r13 = v3568;

    // 0x180b5830b: or rcx, r9
    rcx = t42;

    // 0x180b5830e: sete r8b
    r8 = t43;

    // 0x180b5831c: mov r14, r11
    r14 = v3844;

    // 0x180b5831f: xor r14, r9
    r14 = t44;

    // 0x180b58322: imul r14, r9
    r14 = t45;

    // 0x180b58326: mov rcx, r14
    rcx = v4105;

    // 0x180b58329: shr rcx, 0x3c
    rcx = t46;

    // 0x180b5832d: mov r15, r14
    r15 = v4105;

    // 0x180b58330: shr r15, 0x20
    r15 = t47;

    // 0x180b58334: shr r15, cl
    r15 = t48;

    // 0x180b58341: mov r13, qword ptr [rbp - 0x68]
    r13 = v3320;

    // 0x180b58349: xor r15, r14
    r15 = t49;

    // 0x180b5834c: imul r15, r9
    r15 = t50;

    // 0x180b58350: xor r15, rdi
    r15 = t51;

    // 0x180b58362: sete dil
    rdi = t52;

    // 0x180b58366: mov r15, rdi
    r15 = v4184;

    // 0x180b58373: mov rax, qword ptr [rbp - 0x38]
    rax = v2907;

    // 0x180b58377: mov rbx, rax
    rbx = v4190;

    // 0x180b5837a: xor rbx, rdi
    rbx = t53;

    // 0x180b5837d: imul rbx, rdi
    rbx = t54;

    // 0x180b58381: mov rcx, rbx
    rcx = v4201;

    // 0x180b58384: shr rcx, 0x3c
    rcx = t55;

    // 0x180b58388: mov r9, rbx
    r9 = v4201;

    // 0x180b5838b: shr r9, 0x20
    r9 = t56;

    // 0x180b5838f: shr r9, cl
    r9 = t57;

    // 0x180b58392: and r15d, r8d
    r15 = t58;

    // 0x180b58395: mov r13, r15
    r13 = v4231;

    // 0x180b5839f: xor r9, rbx
    r9 = t59;

    // 0x180b583a2: imul r9, rdi
    r9 = t60;

    // 0x180b583b0: mov rbx, rax
    rbx = v4190;

    // 0x180b583b3: xor rbx, r8
    rbx = t61;

    // 0x180b583b6: imul rbx, r8
    rbx = t62;

    // 0x180b583ba: mov rcx, rbx
    rcx = v4273;

    // 0x180b583bd: shr rcx, 0x3c
    rcx = t63;

    // 0x180b583c1: mov rdi, rbx
    rdi = v4273;

    // 0x180b583c4: shr rdi, 0x20
    rdi = t64;

    // 0x180b583c8: shr rdi, cl
    rdi = t65;

    // 0x180b583cb: xor rdi, rbx
    rdi = t66;

    // 0x180b583ce: imul rdi, r8
    rdi = t67;

    // 0x180b583d2: xor r9, rdi
    r9 = t68;

    // 0x180b583df: xor r8, r9
    r8 = t69;

    // 0x180b583ec: mov r14, rax
    r14 = v4190;

    // 0x180b583ef: xor r14, rbx
    r14 = t70;

    // 0x180b583f2: imul r14, rbx
    r14 = t71;

    // 0x180b583f6: mov rcx, r14
    rcx = v4340;

    // 0x180b583f9: shr rcx, 0x3c
    rcx = t72;

    // 0x180b583fd: mov r9, r14
    r9 = v4340;

    // 0x180b58400: shr r9, 0x20
    r9 = t73;

    // 0x180b58404: shr r9, cl
    r9 = t74;

    // 0x180b58407: xor r9, r14
    r9 = t75;

    // 0x180b5840a: imul r9, rbx
    r9 = t76;

    // 0x180b5840e: xor r9, rdi
    r9 = t77;

    // 0x180b5841b: mov r14, rax
    r14 = v4190;

    // 0x180b5841e: xor r14, rbx
    r14 = t78;

    // 0x180b58421: imul r14, rbx
    r14 = t79;

    // 0x180b58425: mov rcx, r14
    rcx = v4398;

    // 0x180b58428: shr rcx, 0x3c
    rcx = t80;

    // 0x180b5842c: mov r15, r14
    r15 = v4398;

    // 0x180b5842f: shr r15, 0x20
    r15 = t81;

    // 0x180b58433: shr r15, cl
    r15 = t82;

    // 0x180b58440: xor rcx, r9
    rcx = t83;

    // 0x180b58443: or rcx, r8
    rcx = t84;

    // 0x180b58446: xor r15, r14
    r15 = t85;

    // 0x180b58449: imul r15, rbx
    r15 = t86;

    // 0x180b5844d: xor r15, rdi
    r15 = t87;

    // 0x180b5845a: xor r9, r15
    r9 = t88;

    // 0x180b5845d: imul rdx, r13
    rdx = t89;

    // 0x180b58464: mov r13, qword ptr [rbp - 0x28]
    r13 = v3395;

    // 0x180b58479: sub r8, rdx
    r8 = t90;

    // 0x180b5847c: imul r8, r11
    r8 = v4498;

    // 0x180b58482: or r9, rcx
    r9 = t91;

    // 0x180b58485: sete bl
    rbx = t92;

    // 0x180b58488: mov r15, rbx
    r15 = v4524;

    // 0x180b58495: xor rax, r9
    rax = t93;

    // 0x180b58498: imul rax, r9
    rax = t94;

    // 0x180b5849c: mov rcx, rax
    rcx = v4537;

    // 0x180b5849f: shr rcx, 0x3c
    rcx = t95;

    // 0x180b584a3: mov r14, rax
    r14 = v4537;

    // 0x180b584a6: shr r14, 0x20
    r14 = t96;

    // 0x180b584aa: shr r14, cl
    r14 = t97;

    // 0x180b584ad: and r15d, r13d
    r15 = t98;

    // 0x180b584b4: xor r14, rax
    r14 = t99;

    // 0x180b584b7: imul r14, r9
    r14 = t100;

    // 0x180b584bb: xor r14, rdi
    r14 = t101;

    // 0x180b584be: add r8, rdx
    r8 = t102;

    // 0x180b584c1: sub r14, r8
    r14 = t103;

    // 0x180b584ce: add r13, r14
    r13 = t104;

    // 0x180b584db: mov rdi, rsi
    rdi = v3016;

    // 0x180b584de: xor rdi, rax
    rdi = v4629;

    // 0x180b584e5: mov rcx, rdi
    rcx = v4640;

    // 0x180b584ec: mov rdx, rdi
    rdx = v4640;

    // 0x180b584f6: imul r13, r15
    r13 = t105;

    // 0x180b584fa: add r13, r8
    r13 = t106;

    // 0x180b5850e: mov r8, rsi
    r8 = v3016;

    // 0x180b58511: xor r8, rdi
    r8 = v4692;

    // 0x180b58518: mov rcx, r8
    rcx = v4703;

    // 0x180b5851f: mov rax, r8
    rax = v4703;

    // 0x180b5853d: mov r8, rsi
    r8 = v3016;

    // 0x180b58540: xor r8, rdi
    r8 = v4750;

    // 0x180b58547: mov rcx, r8
    rcx = v4761;

    // 0x180b5854e: mov rbx, r8
    rbx = v4761;

    // 0x180b5857c: mov r11, r10
    r11 = v2822;

    // 0x180b58592: mov r9, qword ptr [rbp - 0x20]
    r9 = v2894;

    // 0x180b585a3: sub r8, r13
    r8 = t107;

    // 0x180b585ad: imul r8, rdx
    r8 = v4865;

    // 0x180b585b1: mov r10, r8
    r10 = v4886;

    // 0x180b585cb: mov r8, rsi
    r8 = v3016;

    // 0x180b585ce: xor r8, rdi
    r8 = v4912;

    // 0x180b585d5: mov rcx, r8
    rcx = v4923;

    // 0x180b585dc: mov rbx, r8
    rbx = v4923;

    // 0x180b5860c: mov r8, rcx
    r8 = v5004;

    // 0x180b58619: xor rsi, rdi
    rsi = v5008;

    // 0x180b58620: mov rcx, rsi
    rcx = v5017;

    // 0x180b58627: mov rbx, rsi
    rbx = v5017;

    // 0x180b58637: mov r9, r8
    r9 = v5048;

    // 0x180b58648: sub rbx, r13
    rbx = t108;

    // 0x180b5864b: sub rbx, r10
    rbx = t109;

    // 0x180b5864e: mov r14, r10
    r14 = v4890;

    // 0x180b58662: add r10, rbx
    r10 = t110;

    // 0x180b5866f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2964;

    // 0x180b58673: mov rsi, rdx
    rsi = v5127;

    // 0x180b58676: xor rsi, rax
    rsi = t111;

    // 0x180b58679: imul rsi, rax
    rsi = t112;

    // 0x180b5867d: mov rcx, rsi
    rcx = v5138;

    // 0x180b58680: shr rcx, 0x3c
    rcx = t113;

    // 0x180b58684: mov r8, rsi
    r8 = v5138;

    // 0x180b58687: shr r8, 0x20
    r8 = t114;

    // 0x180b5868b: shr r8, cl
    r8 = t115;

    // 0x180b58698: mov rbx, rdx
    rbx = v5127;

    // 0x180b5869b: xor rbx, rdi
    rbx = t116;

    // 0x180b5869e: imul rbx, rdi
    rbx = t117;

    // 0x180b586a2: mov rcx, rbx
    rcx = v5178;

    // 0x180b586a5: shr rcx, 0x3c
    rcx = t118;

    // 0x180b586a9: mov r15, rbx
    r15 = v5178;

    // 0x180b586ac: shr r15, 0x20
    r15 = t119;

    // 0x180b586b0: shr r15, cl
    r15 = t120;

    // 0x180b586b3: xor r8, rsi
    r8 = t121;

    // 0x180b586b6: imul r8, rax
    r8 = t122;

    // 0x180b586ba: xor r15, rbx
    r15 = t123;

    // 0x180b586bd: imul r15, rdi
    r15 = t124;

    // 0x180b586c1: xor r15, r8
    r15 = t125;

    // 0x180b586ce: xor rax, r15
    rax = t126;

    // 0x180b586db: mov r15, rdx
    r15 = v5127;

    // 0x180b586de: mov rdi, rdx
    rdi = v5127;

    // 0x180b586e1: xor rdi, rsi
    rdi = t127;

    // 0x180b586e4: imul rdi, rsi
    rdi = t128;

    // 0x180b586e8: mov rcx, rdi
    rcx = v5258;

    // 0x180b586eb: shr rcx, 0x3c
    rcx = t129;

    // 0x180b586ef: mov rbx, rdi
    rbx = v5258;

    // 0x180b586f2: shr rbx, 0x20
    rbx = t130;

    // 0x180b586f6: shr rbx, cl
    rbx = t131;

    // 0x180b586f9: xor rbx, rdi
    rbx = t132;

    // 0x180b586fc: imul rbx, rsi
    rbx = t133;

    // 0x180b58700: xor rbx, r8
    rbx = t134;

    // 0x180b5870d: xor rcx, rbx
    rcx = t135;

    // 0x180b58717: mov r9, qword ptr [rbp - 0x30]
    r9 = v2864;

    // 0x180b5871e: lea rsi, [r14 + r10]
    rsi = v5102;

    // 0x180b58722: add rsi, r13
    rsi = t136;

    // 0x180b5872f: sub rdi, rsi
    rdi = t137;

    // 0x180b58739: imul rdi, rdx
    rdi = v5341;

    // 0x180b5873d: or rcx, rax
    rcx = t138;

    // 0x180b58740: sete bl
    rbx = t139;

    // 0x180b5874d: mov rax, r15
    rax = v5247;

    // 0x180b58750: mov r14, r15
    r14 = v5247;

    // 0x180b58753: xor rax, rdx
    rax = t140;

    // 0x180b58756: imul rax, rdx
    rax = t141;

    // 0x180b5875a: mov rcx, rax
    rcx = v5388;

    // 0x180b5875d: shr rcx, 0x3c
    rcx = t142;

    // 0x180b58761: mov r15, rax
    r15 = v5388;

    // 0x180b58764: shr r15, 0x20
    r15 = t143;

    // 0x180b58768: shr r15, cl
    r15 = t144;

    // 0x180b58775: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4059;

    // 0x180b58780: and bl, r9b
    rbx = t145;

    // 0x180b58783: xor r15, rax
    r15 = t146;

    // 0x180b58786: imul r15, rdx
    r15 = t147;

    // 0x180b5878a: xor r15, r8
    r15 = t148;

    // 0x180b587a7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3694;

    // 0x180b587b5: mov rax, qword ptr [rbp - 0xc0]
    rax = v3725;

    // 0x180b587bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3018;

    // 0x180b587c0: mov r15, qword ptr [rax + rcx]
    r15 = v4136;

    // 0x180b587ce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3779;

    // 0x180b587d5: mov rdx, qword ptr [rax + rcx]
    rdx = v4136;

    // 0x180b587d9: sete r12b
    r12 = t149;

    // 0x180b587dd: movzx ecx, bl
    rcx = t150;

    // 0x180b587e0: and r12d, ecx
    r12 = t151;

    // 0x180b587ed: mov rax, r14
    rax = v5379;

    // 0x180b587f0: xor rax, r9
    rax = t152;

    // 0x180b587f3: imul rax, r9
    rax = t153;

    // 0x180b587f7: mov rcx, rax
    rcx = v5528;

    // 0x180b587fa: shr rcx, 0x3c
    rcx = t154;

    // 0x180b587fe: mov rbx, rax
    rbx = v5528;

    // 0x180b58801: shr rbx, 0x20
    rbx = t155;

    // 0x180b58805: shr rbx, cl
    rbx = t156;

    // 0x180b58808: xor rbx, rax
    rbx = t157;

    // 0x180b5880b: imul rbx, r9
    rbx = t158;

    // 0x180b5880f: xor rbx, r8
    rbx = t159;

    // 0x180b58812: sub rbx, r13
    rbx = t160;

    // 0x180b58815: sub rbx, qword ptr [rbp - 0x88]
    rbx = t161;

    // 0x180b5881c: sub rbx, r10
    rbx = v5583;

    // 0x180b5881f: sub rbx, rdi
    rbx = t162;

    // 0x180b5882c: add rax, rbx
    rax = t163;

    // 0x180b5882f: add rsi, qword ptr [rbp - 0x80]
    rsi = t164;

    // 0x180b58833: add rsi, rdi
    rsi = t165;

    // 0x180b58840: add rcx, rsi
    rcx = t166;

    // 0x180b58843: imul rax, r12
    rax = t167;

    // 0x180b58847: add rcx, rax
    rcx = t168;

    // 0x180b5884e: mov r13, qword ptr [rbp - 0x40]
    r13 = v2805;

    // 0x180b58852: sub r13, r14
    r13 = t169;

    // 0x180b58855: mov r10, qword ptr [rbp - 0x58]
    r10 = v4567;

    // 0x180b58859: mov rbx, r10
    rbx = v5676;

    // 0x180b5885c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4478;

    // 0x180b58860: or rbx, rsi
    rbx = t170;

    // 0x180b58863: mov rax, rbx
    rax = v5682;

    // 0x180b58866: imul rax, r13
    rax = t171;

    // 0x180b5886a: mov r9, qword ptr [rbp - 0x20]
    r9 = v5048;

    // 0x180b5886e: or r9, qword ptr [rbp - 0x28]
    r9 = v4873;

    // 0x180b58872: sub rdx, r14
    rdx = t172;

    // 0x180b58875: sub rdx, rax
    rdx = t173;

    // 0x180b58878: imul rdx, r9
    rdx = v5712;

    // 0x180b5887c: add rdx, rax
    rdx = t174;

    // 0x180b5887f: add r14, rdx
    r14 = t175;

    // 0x180b58882: mov rax, r13
    rax = v5668;

    // 0x180b58885: sub rax, rdx
    rax = t176;

    // 0x180b58888: neg rdx
    rdx = t177;

    // 0x180b5888b: imul rdx, qword ptr [rbp - 0x50]
    rdx = v5750;

    // 0x180b58890: add r14, rdx
    r14 = t178;

    // 0x180b58893: sub rax, rdx
    rax = t179;

    // 0x180b58896: imul rax, r12
    rax = t180;

    // 0x180b5889a: add rax, r14
    rax = t181;

    // 0x180b588ac: or rdi, qword ptr [rbp - 0xd8]
    rdi = v3365;

    // 0x180b588b3: mov r14, qword ptr [rbp - 0x48]
    r14 = v2949;

    // 0x180b588b7: mov rax, r14
    rax = v5828;

    // 0x180b588ba: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3003;

    // 0x180b588c1: sub rax, r11
    rax = t182;

    // 0x180b588c4: imul rax, rsi
    rax = v5834;

    // 0x180b588c8: mov r8, qword ptr [rbp - 0x38]
    r8 = v2907;

    // 0x180b588cc: sub r8, r11
    r8 = t183;

    // 0x180b588cf: sub r8, rax
    r8 = t184;

    // 0x180b588d6: imul r8, r10
    r8 = t185;

    // 0x180b588da: add rax, r8
    rax = t186;

    // 0x180b588dd: add r11, rax
    r11 = t187;

    // 0x180b588e0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5478;

    // 0x180b588e4: sub r14, rdx
    r14 = v5828;

    // 0x180b588eb: imul r14, rbx
    r14 = t188;

    // 0x180b588ef: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3320;

    // 0x180b588f3: sub rsi, rdx
    rsi = v5920;

    // 0x180b588f6: sub rsi, r14
    rsi = t189;

    // 0x180b588f9: imul rsi, r9
    rsi = v5930;

    // 0x180b588fd: mov r13, qword ptr [rbp - 0x50]
    r13 = v5349;

    // 0x180b58901: or rdi, r13
    rdi = v5942;

    // 0x180b58904: or rdi, r12
    rdi = t190;

    // 0x180b58907: or rdi, r10
    rdi = t191;

    // 0x180b5890a: or rdi, r9
    rdi = t192;

    // 0x180b5890d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2990;

    // 0x180b58914: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2977;

    // 0x180b5891b: sub r10, rcx
    r10 = t193;

    // 0x180b5891e: imul rbx, r10
    rbx = t194;

    // 0x180b58922: add rcx, rbx
    rcx = t195;

    // 0x180b58925: sub r15, rcx
    r15 = t196;

    // 0x180b58928: imul r15, r9
    r15 = v5996;

    // 0x180b5892c: or r9, r13
    r9 = v5697;

    // 0x180b5892f: neg rax
    rax = t197;

    // 0x180b58932: imul rax, r9
    rax = v6015;

    // 0x180b58936: mov r9, qword ptr [rbp - 0x38]
    r9 = v5856;

    // 0x180b5893a: sub r9, r8
    r9 = t198;

    // 0x180b5893d: add r11, rax
    r11 = t199;

    // 0x180b58940: sub r9, rax
    r9 = t200;

    // 0x180b58943: imul r9, r12
    r9 = t201;

    // 0x180b58947: add r9, r11
    r9 = t202;

    // 0x180b5894a: add rsi, r14
    rsi = t203;

    // 0x180b5894d: add rdx, rsi
    rdx = v6065;

    // 0x180b58950: mov r14, qword ptr [rbp - 0x48]
    r14 = v5897;

    // 0x180b58954: sub r14, rsi
    r14 = t204;

    // 0x180b58957: neg rsi
    rsi = t205;

    // 0x180b5895a: imul rsi, r13
    rsi = v6091;

    // 0x180b5895e: add rdx, rsi
    rdx = t206;

    // 0x180b58961: sub r14, rsi
    r14 = t207;

    // 0x180b58964: imul r14, r12
    r14 = t208;

    // 0x180b58968: add r14, rdx
    r14 = t209;

    // 0x180b58986: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2822;

    // 0x180b58990: sub rdx, rcx
    rdx = t210;

    // 0x180b58993: sub rdx, r15
    rdx = t211;

    // 0x180b589a0: add r8, rdx
    r8 = t212;

    // 0x180b589a3: add rcx, r15
    rcx = t213;

    // 0x180b589a6: add r15, rbx
    r15 = t214;

    // 0x180b589a9: sub r10, r15
    r10 = t215;

    // 0x180b589ac: imul r8, r13
    r8 = v6170;

    // 0x180b589b0: add rcx, r8
    rcx = t216;

    // 0x180b589b3: sub r10, r8
    r10 = t217;

    // 0x180b589b6: imul r10, r12
    r10 = t218;

    // 0x180b589ba: add r10, rcx
    r10 = t219;

    // 0x180b589bd: mov rdx, r10
    rdx = v6226;

    // 0x180b589c0: mov r11, qword ptr [rbp - 0x108]
    r11 = v3079;

    // 0x180b589c7: add r11, qword ptr [rbp - 0x118]
    r11 = t220;

    // 0x180b589ce: mov r8, qword ptr [rbp - 0x110]
    r8 = v3098;

    // 0x180b589d5: imul r8, rdi
    r8 = t221;

    // 0x180b589d9: imul r11, rdi
    r11 = t222;

    // 0x180b589dd: add r8, rax
    r8 = t223;

    // 0x180b589e0: add r11, rax
    r11 = t224;

    // 0x180b589e3: mov rax, r12
    rax = v5510;

    // 0x180b589e6: or rax, r13
    rax = t225;

    // 0x180b589e9: mov bl, byte ptr [rbp - 2]
    rbx = t226;

    // 0x180b589ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v5801;

    // 0x180b589f3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4986;

    // 0x180b58a01: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x180b58a08: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5647;

    // 0x180b58a0f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5782;

    // 0x180b58a37: mov r14, rcx
    r14 = v6301;

    // 0x180b58a3a: setne dl
    rdx = t227;

    // 0x180b58a3d: or dl, bl
    rdx = t227;

    // 0x180b58a3f: and dl, r10b
    rdx = t228;

    // 0x180b58a45: or rdx, rax
    rdx = v6274;

    // 0x180b58a48: imul rdx, qword ptr [rbp - 0x78]
    rdx = t229;

    // 0x180b58a4d: add rdx, qword ptr [rbp - 0x70]
    rdx = t230;

    // 0x180b58a6f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2818;

    // 0x180b58a83: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x180b58aa8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4231;

    // 0x180b58aaf: imul rax, rcx
    rax = t231;

    // 0x180b58abd: imul rsi, rcx
    rsi = t232;

    // 0x180b58acb: add rdx, rsi
    rdx = t233;

    // 0x180b58ace: imul rdx, qword ptr [rbp - 0x60]
    rdx = v6521;

    // 0x180b58ad3: sub rsi, rdx
    rsi = t234;

    // 0x180b58ae0: add rdi, rsi
    rdi = t235;

    // 0x180b58ae3: imul rdi, qword ptr [rbp - 0x58]
    rdi = t236;

    // 0x180b58ae8: sub rsi, rdi
    rsi = t237;

    // 0x180b58af5: add r8, rsi
    r8 = t238;

    // 0x180b58af8: imul r8, qword ptr [rbp - 0x28]
    r8 = v6565;

    // 0x180b58afd: sub rsi, r8
    rsi = t239;

    // 0x180b58b0a: add r9, rsi
    r9 = t240;

    // 0x180b58b12: sub rsi, r9
    rsi = v6577;

    // 0x180b58b1f: add r10, rsi
    r10 = t241;

    // 0x180b58b22: imul r10, r13
    r10 = v6609;

    // 0x180b58b26: sub rsi, r10
    rsi = t242;

    // 0x180b58b33: add r11, rsi
    r11 = t243;

    // 0x180b58b36: imul r11, r12
    r11 = t244;

    // 0x180b58b3a: add rax, rbx
    rax = t245;

    // 0x180b58b3d: add rax, rdx
    rax = t246;

    // 0x180b58b40: add rax, rdi
    rax = t247;

    // 0x180b58b43: add rax, r8
    rax = t248;

    // 0x180b58b46: add rax, r9
    rax = v6667;

    // 0x180b58b49: add rax, r10
    rax = t249;

    // 0x180b58b4c: add rax, r11
    rax = t250;

    // 0x180b58b59: add rdx, rax
    rdx = t251;

    // 0x180b58b5c: add rdx, qword ptr [rbp - 0x10]
    rdx = t252;

    // 0x180b58b60: mov r12, r14
    r12 = v6384;

    // 0x180b58b6a: pop rbp
    rbp = v2057;

    // 0x1803cb261: mov rsp, r12
    rsp = v6717;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6316;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6057;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6123;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6256;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6234;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6264;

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
    rax = v6415;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6761;

    // 0x18014a178: mov rax, rcx
    rax = v6759;

    // 0x18014a185: mov rsi, rcx
    rsi = v6759;

    // 0x18014a188: imul rsi, r11
    rsi = t253;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6867;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t254;

    // 0x18014a193: mov rcx, rsi
    rcx = v6867;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t255;

    // 0x18014a19a: shr rdx, cl
    rdx = t256;

    // 0x18014a19d: xor rdx, rsi
    rdx = t257;

    // 0x18014a1a0: imul rdx, r11
    rdx = t258;

    // 0x18014a1a4: xor rdx, rax
    rdx = t259;

    // 0x18014a1b1: imul rax, rdx
    rax = t260;

    // 0x18014a1bf: xor rcx, rax
    rcx = t261;

    // 0x18014a1d1: imul rdx, rax
    rdx = t262;

    // 0x18014a1df: xor rsi, rdx
    rsi = t263;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6922;

    // 0x18014a1ea: mov rax, r11
    rax = v6952;

    // 0x18014a1ed: mul r10
    rax = t264;
    rdx = t265;

    // 0x18014a1f0: div r8
    rax = t266;
    rdx = t267;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t268;
    *(uint8_t*)0x7fff001fee4e = t269;
    *(uint8_t*)0x7fff001fee4d = t270;
    *(uint8_t*)0x7fff001fee4c = t271;
    *(uint8_t*)0x7fff001fee4b = t272;
    *(uint8_t*)0x7fff001fee4a = t273;
    *(uint8_t*)0x7fff001fee49 = t274;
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
    *(uint8_t*)0x7fff001fee7f = t275;
    *(uint8_t*)0x7fff001fee7e = t276;
    *(uint8_t*)0x7fff001fee7d = t277;
    *(uint8_t*)0x7fff001fee7c = t278;
    *(uint8_t*)0x7fff001fee7b = t279;
    *(uint8_t*)0x7fff001fee7a = t280;
    *(uint8_t*)0x7fff001fee79 = t281;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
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
    *(uint8_t*)0x7fff001feebf = t289;
    *(uint8_t*)0x7fff001feebe = t290;
    *(uint8_t*)0x7fff001feebd = t291;
    *(uint8_t*)0x7fff001feebc = t292;
    *(uint8_t*)0x7fff001feebb = t293;
    *(uint8_t*)0x7fff001feeba = t294;
    *(uint8_t*)0x7fff001feeb9 = t295;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t296;
    *(uint8_t*)0x7fff001feec6 = t297;
    *(uint8_t*)0x7fff001feec5 = t298;
    *(uint8_t*)0x7fff001feec4 = t299;
    *(uint8_t*)0x7fff001feec3 = t300;
    *(uint8_t*)0x7fff001feec2 = t301;
    *(uint8_t*)0x7fff001feec1 = t302;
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
    *(uint8_t*)0x7fff001feee7 = t303;
    *(uint8_t*)0x7fff001feee6 = t304;
    *(uint8_t*)0x7fff001feee5 = t305;
    *(uint8_t*)0x7fff001feee4 = t306;
    *(uint8_t*)0x7fff001feee3 = t307;
    *(uint8_t*)0x7fff001feee2 = t308;
    *(uint8_t*)0x7fff001feee1 = t309;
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
    *(uint8_t*)0x7fff001feeff = t310;
    *(uint8_t*)0x7fff001feefe = t311;
    *(uint8_t*)0x7fff001feefd = t312;
    *(uint8_t*)0x7fff001feefc = t313;
    *(uint8_t*)0x7fff001feefb = t314;
    *(uint8_t*)0x7fff001feefa = t315;
    *(uint8_t*)0x7fff001feef9 = t316;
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
    *(uint8_t*)0x7fff001fef0f = t317;
    *(uint8_t*)0x7fff001fef0e = t318;
    *(uint8_t*)0x7fff001fef0d = t319;
    *(uint8_t*)0x7fff001fef0c = t320;
    *(uint8_t*)0x7fff001fef0b = t321;
    *(uint8_t*)0x7fff001fef0a = t322;
    *(uint8_t*)0x7fff001fef09 = t323;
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
    *(uint8_t*)0x7fff001fef37 = t324;
    *(uint8_t*)0x7fff001fef36 = t325;
    *(uint8_t*)0x7fff001fef35 = t326;
    *(uint8_t*)0x7fff001fef34 = t327;
    *(uint8_t*)0x7fff001fef33 = t328;
    *(uint8_t*)0x7fff001fef32 = t329;
    *(uint8_t*)0x7fff001fef31 = t330;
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
    *(uint8_t*)0x7fff001fef67 = t331;
    *(uint8_t*)0x7fff001fef66 = t332;
    *(uint8_t*)0x7fff001fef65 = t333;
    *(uint8_t*)0x7fff001fef64 = t334;
    *(uint8_t*)0x7fff001fef63 = t335;
    *(uint8_t*)0x7fff001fef62 = t336;
    *(uint8_t*)0x7fff001fef61 = t337;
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
    *(uint8_t*)0x7fff001fef7f = t338;
    *(uint8_t*)0x7fff001fef7e = t339;
    *(uint8_t*)0x7fff001fef7d = t340;
    *(uint8_t*)0x7fff001fef7c = t341;
    *(uint8_t*)0x7fff001fef7b = t342;
    *(uint8_t*)0x7fff001fef7a = t343;
    *(uint8_t*)0x7fff001fef79 = t344;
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
    *(uint8_t*)0x7fff001fefbf = t345;
    *(uint8_t*)0x7fff001fefbe = t346;
    *(uint8_t*)0x7fff001fefbd = t347;
    *(uint8_t*)0x7fff001fefbc = t348;
    *(uint8_t*)0x7fff001fefbb = t349;
    *(uint8_t*)0x7fff001fefba = t350;
    *(uint8_t*)0x7fff001fefb9 = t351;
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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803eb422: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1816b432e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1816b433f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b57e8e: push rbp
    *(uint8_t*)0x7fff001fee37 = t345;
    *(uint8_t*)0x7fff001fee36 = t346;
    *(uint8_t*)0x7fff001fee35 = t347;
    *(uint8_t*)0x7fff001fee34 = t348;
    *(uint8_t*)0x7fff001fee33 = t349;
    *(uint8_t*)0x7fff001fee32 = t350;
    *(uint8_t*)0x7fff001fee31 = t351;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b57e9d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x71;
    *(uint8_t*)0x7fff001fedb6 = 0xbc;
    *(uint8_t*)0x7fff001fedb5 = 0x9a;
    *(uint8_t*)0x7fff001fedb4 = 0xe1;
    *(uint8_t*)0x7fff001fedb3 = 0x1;
    *(uint8_t*)0x7fff001fedb2 = 0x3c;
    *(uint8_t*)0x7fff001fedb1 = 0xd;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x180b57ea6: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t352;
    *(uint8_t*)0x7fff001fedf6 = t353;
    *(uint8_t*)0x7fff001fedf5 = t354;
    *(uint8_t*)0x7fff001fedf4 = t355;
    *(uint8_t*)0x7fff001fedf3 = t356;
    *(uint8_t*)0x7fff001fedf2 = t357;
    *(uint8_t*)0x7fff001fedf1 = t358;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x180b57ecc: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t359;
    *(uint8_t*)0x7fff001fed1e = t360;
    *(uint8_t*)0x7fff001fed1d = t361;
    *(uint8_t*)0x7fff001fed1c = t362;
    *(uint8_t*)0x7fff001fed1b = t363;
    *(uint8_t*)0x7fff001fed1a = t364;
    *(uint8_t*)0x7fff001fed19 = t365;
    *(uint64_t*)0x7fff001fed18 = v2820;

    // 0x180b57edf: cmp r10, rax
    *(bytes<0>*)<sym> = 0x22f857407b471adc;

    // 0x180b57ee6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2864;

    // 0x180b57ef7: cmp r10, rax
    *(bytes<0>*)<sym> = 0x40c82d8a6b9800c6;

    // 0x180b57efe: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2894;

    // 0x180b57f07: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t366;
    *(uint8_t*)0x7fff001fedfe = t367;
    *(uint8_t*)0x7fff001fedfd = t368;
    *(uint8_t*)0x7fff001fedfc = t369;
    *(uint8_t*)0x7fff001fedfb = t370;
    *(uint8_t*)0x7fff001fedfa = t371;
    *(uint8_t*)0x7fff001fedf9 = t372;
    *(uint64_t*)0x7fff001fedf8 = v2907;

    // 0x180b57f15: cmp r10, rax
    *(bytes<0>*)<sym> = 0x40c82d8a6b9800c5;

    // 0x180b57f1b: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180b57f31: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t373;
    *(uint8_t*)0x7fff001fedee = t374;
    *(uint8_t*)0x7fff001feded = t375;
    *(uint8_t*)0x7fff001fedec = t376;
    *(uint8_t*)0x7fff001fedeb = t377;
    *(uint8_t*)0x7fff001fedea = t378;
    *(uint8_t*)0x7fff001fede9 = t379;
    *(uint64_t*)0x7fff001fede8 = v2949;

    // 0x180b57f45: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t380;
    *(uint8_t*)0x7fff001fee1e = t381;
    *(uint8_t*)0x7fff001fee1d = t382;
    *(uint8_t*)0x7fff001fee1c = t383;
    *(uint8_t*)0x7fff001fee1b = t384;
    *(uint8_t*)0x7fff001fee1a = t385;
    *(uint8_t*)0x7fff001fee19 = t386;
    *(uint64_t*)0x7fff001fee18 = v2964;

    // 0x180b57f51: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t387;
    *(uint8_t*)0x7fff001fed3e = t388;
    *(uint8_t*)0x7fff001fed3d = t389;
    *(uint8_t*)0x7fff001fed3c = t390;
    *(uint8_t*)0x7fff001fed3b = t391;
    *(uint8_t*)0x7fff001fed3a = t392;
    *(uint8_t*)0x7fff001fed39 = t393;
    *(uint64_t*)0x7fff001fed38 = v2977;

    // 0x180b57f60: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2990;

    // 0x180b57f6f: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t394;
    *(uint8_t*)0x7fff001fed4e = t395;
    *(uint8_t*)0x7fff001fed4d = t396;
    *(uint8_t*)0x7fff001fed4c = t397;
    *(uint8_t*)0x7fff001fed4b = t398;
    *(uint8_t*)0x7fff001fed4a = t399;
    *(uint8_t*)0x7fff001fed49 = t400;
    *(uint64_t*)0x7fff001fed48 = v3003;

    // 0x180b57f86: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t401;
    *(uint8_t*)0x7fff001fee26 = t402;
    *(uint8_t*)0x7fff001fee25 = t403;
    *(uint8_t*)0x7fff001fee24 = t404;
    *(uint8_t*)0x7fff001fee23 = t405;
    *(uint8_t*)0x7fff001fee22 = t406;
    *(uint8_t*)0x7fff001fee21 = t407;
    *(uint64_t*)0x7fff001fee20 = v3018;

    // 0x180b57f8a: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180b57fbb: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0xba;
    *(uint8_t*)0x7fff001fed36 = 0x72;
    *(uint8_t*)0x7fff001fed35 = 0x64;
    *(uint8_t*)0x7fff001fed34 = 0x6d;
    *(uint8_t*)0x7fff001fed33 = 0xae;
    *(uint8_t*)0x7fff001fed32 = 0x3e;
    *(uint8_t*)0x7fff001fed31 = 0xc4;
    *(uint64_t*)0x7fff001fed30 = v3059;

    // 0x180b57fcf: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0xd;
    *(uint8_t*)0x7fff001fed2e = 0x55;
    *(uint8_t*)0x7fff001fed2d = 0x21;
    *(uint8_t*)0x7fff001fed2c = 0xf0;
    *(uint8_t*)0x7fff001fed2b = 0x81;
    *(uint8_t*)0x7fff001fed2a = 0xd9;
    *(uint8_t*)0x7fff001fed29 = 0x42;
    *(uint64_t*)0x7fff001fed28 = v3079;

    // 0x180b57fd9: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xd;
    *(uint8_t*)0x7fff001fed26 = 0x55;
    *(uint8_t*)0x7fff001fed25 = 0x21;
    *(uint8_t*)0x7fff001fed24 = 0xf0;
    *(uint8_t*)0x7fff001fed23 = 0x81;
    *(uint8_t*)0x7fff001fed22 = 0xd9;
    *(uint8_t*)0x7fff001fed21 = 0x42;
    *(uint64_t*)0x7fff001fed20 = v3098;

    // 0x180b57fe4: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b58019: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fed10 = v3173;

    // 0x180b58041: mov qword ptr [rdx + rax], rdi
    *(uint64_t*)0x7fff001fed10 = v3217;

    // 0x180b5808f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xed;
    *(uint8_t*)0x7fff001fedce = 0x3a;
    *(uint8_t*)0x7fff001fedcd = 0xf0;
    *(uint8_t*)0x7fff001fedcc = 0x74;
    *(uint8_t*)0x7fff001fedcb = 0x97;
    *(uint8_t*)0x7fff001fedca = 0x47;
    *(uint8_t*)0x7fff001fedc9 = 0xe1;
    *(uint64_t*)0x7fff001fedc8 = v3320;

    // 0x180b580ad: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x775b7554dd059b79;

    // 0x180b580b4: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3365;

    // 0x180b580c7: cmp r10, r8
    *(bytes<0>*)<sym> = 0x775b7554dd059b7a;

    // 0x180b580e4: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3395;

    // 0x180b5812c: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x180b58164: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x2e;
    *(uint8_t*)0x7fff001fedbe = 0x4c;
    *(uint8_t*)0x7fff001fedbd = 0xf0;
    *(uint8_t*)0x7fff001fedbc = 0x6c;
    *(uint8_t*)0x7fff001fedbb = 0x17;
    *(uint8_t*)0x7fff001fedba = 0x6e;
    *(uint8_t*)0x7fff001fedb9 = 0xe8;
    *(uint64_t*)0x7fff001fedb8 = v3568;

    // 0x180b58175: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0xd1;
    *(uint8_t*)0x7fff001fedc6 = 0xb3;
    *(uint8_t*)0x7fff001fedc5 = 0xf;
    *(uint8_t*)0x7fff001fedc4 = 0x93;
    *(uint8_t*)0x7fff001fedc3 = 0xe8;
    *(uint8_t*)0x7fff001fedc2 = 0x91;
    *(uint8_t*)0x7fff001fedc1 = 0x17;
    *(uint64_t*)0x7fff001fedc0 = v3589;

    // 0x180b581c7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x8f;
    *(uint8_t*)0x7fff001fed6e = 0x21;
    *(uint8_t*)0x7fff001fed6d = 0xaa;
    *(uint8_t*)0x7fff001fed6c = 0xa3;
    *(uint8_t*)0x7fff001fed6b = 0xbb;
    *(uint8_t*)0x7fff001fed6a = 0x5d;
    *(uint8_t*)0x7fff001fed69 = 0xe;
    *(uint64_t*)0x7fff001fed68 = v3694;

    // 0x180b581dc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t408;
    *(uint8_t*)0x7fff001fed76 = t409;
    *(uint8_t*)0x7fff001fed75 = t410;
    *(uint8_t*)0x7fff001fed74 = t411;
    *(uint8_t*)0x7fff001fed73 = t412;
    *(uint8_t*)0x7fff001fed72 = t413;
    *(uint8_t*)0x7fff001fed71 = t414;
    *(uint64_t*)0x7fff001fed70 = v3725;

    // 0x180b5820a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t415;
    *(uint8_t*)0x7fff001fed7e = t416;
    *(uint8_t*)0x7fff001fed7d = t417;
    *(uint8_t*)0x7fff001fed7c = t418;
    *(uint8_t*)0x7fff001fed7b = t419;
    *(uint8_t*)0x7fff001fed7a = t420;
    *(uint8_t*)0x7fff001fed79 = t421;
    *(uint64_t*)0x7fff001fed78 = v3779;

    // 0x180b58301: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4059;

    // 0x180b58345: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001fed17 = 0xed;
    *(uint8_t*)0x7fff001fed16 = 0x3a;
    *(uint8_t*)0x7fff001fed15 = 0xf0;
    *(uint8_t*)0x7fff001fed14 = 0x74;
    *(uint8_t*)0x7fff001fed13 = 0x97;
    *(uint8_t*)0x7fff001fed12 = 0x47;
    *(uint8_t*)0x7fff001fed11 = 0xe1;
    *(uint64_t*)0x7fff001fed10 = v4136;

    // 0x180b5835f: cmp r15, rcx
    *(bytes<0>*)<sym> = t422;

    // 0x180b58392: and r15d, r8d
    *(bytes<0>*)<sym> = t423;

    // 0x180b58398: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t424;
    *(uint8_t*)0x7fff001fed66 = t425;
    *(uint8_t*)0x7fff001fed65 = t426;
    *(uint8_t*)0x7fff001fed64 = t427;
    *(uint8_t*)0x7fff001fed63 = t428;
    *(uint8_t*)0x7fff001fed62 = t429;
    *(uint8_t*)0x7fff001fed61 = t430;
    *(uint64_t*)0x7fff001fed60 = v4231;

    // 0x180b5846b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4478;

    // 0x180b584ad: and r15d, r13d
    *(bytes<0>*)<sym> = t431;

    // 0x180b584b0: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t432;
    *(uint8_t*)0x7fff001fedde = t433;
    *(uint8_t*)0x7fff001feddd = t434;
    *(uint8_t*)0x7fff001feddc = t435;
    *(uint8_t*)0x7fff001feddb = t436;
    *(uint8_t*)0x7fff001fedda = t437;
    *(uint8_t*)0x7fff001fedd9 = t438;
    *(uint64_t*)0x7fff001fedd8 = v4567;

    // 0x180b58585: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x180b5858b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xf7;
    *(uint8_t*)0x7fff001feda6 = 0xf8;
    *(uint8_t*)0x7fff001feda5 = 0x92;
    *(uint8_t*)0x7fff001feda4 = 0x6c;
    *(uint8_t*)0x7fff001feda3 = 0x51;
    *(uint8_t*)0x7fff001feda2 = 0x40;
    *(uint8_t*)0x7fff001feda1 = 0x71;
    *(uint64_t*)0x7fff001feda0 = v2822;

    // 0x180b585a9: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4873;

    // 0x180b585b7: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0xbe;
    *(uint8_t*)0x7fff001fed86 = 0x7e;
    *(uint8_t*)0x7fff001fed85 = 0xf7;
    *(uint8_t*)0x7fff001fed84 = 0x7f;
    *(uint8_t*)0x7fff001fed83 = 0x5f;
    *(uint8_t*)0x7fff001fed82 = 0xf3;
    *(uint8_t*)0x7fff001fed81 = 0x6e;
    *(uint64_t*)0x7fff001fed80 = v4892;

    // 0x180b58602: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x5f;
    *(uint8_t*)0x7fff001fed9e = 0x80;
    *(uint8_t*)0x7fff001fed9d = 0xbb;
    *(uint8_t*)0x7fff001fed9c = 0xcd;
    *(uint8_t*)0x7fff001fed9b = 0x33;
    *(uint8_t*)0x7fff001fed9a = 0x79;
    *(uint8_t*)0x7fff001fed99 = 0x2d;
    *(uint64_t*)0x7fff001fed98 = v4986;

    // 0x180b5863a: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5048;

    // 0x180b58651: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t439;
    *(uint8_t*)0x7fff001fedae = t440;
    *(uint8_t*)0x7fff001fedad = t441;
    *(uint8_t*)0x7fff001fedac = t442;
    *(uint8_t*)0x7fff001fedab = t443;
    *(uint8_t*)0x7fff001fedaa = t444;
    *(uint8_t*)0x7fff001feda9 = t445;
    *(uint64_t*)0x7fff001feda8 = v4890;

    // 0x180b58735: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5349;

    // 0x180b5877c: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x180320b1f = 0x0;
    *(uint8_t*)0x180320b1e = 0x0;
    *(uint8_t*)0x180320b1d = 0x0;
    *(uint8_t*)0x180320b1c = 0x0;
    *(uint8_t*)0x180320b1b = 0x0;
    *(uint8_t*)0x180320b1a = 0x0;
    *(uint8_t*)0x180320b19 = 0x0;
    *(uint64_t*)0x180320b18 = v5419;

    // 0x180b5879a: cmp r15, rax
    *(bytes<0>*)<sym> = t446;

    // 0x180b587b1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5478;

    // 0x180b587dd: movzx ecx, bl
    *(bytes<0>*)<sym> = t447;
    *(bytes<0>*)<sym> = t448;

    // 0x180b587e0: and r12d, ecx
    *(bytes<0>*)<sym> = t449;

    // 0x180b5884a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
    *(uint64_t*)0x7fff001fee20 = v5647;

    // 0x180b5889d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t457;
    *(uint8_t*)0x7fff001fedf6 = t458;
    *(uint8_t*)0x7fff001fedf5 = t459;
    *(uint8_t*)0x7fff001fedf4 = t460;
    *(uint8_t*)0x7fff001fedf3 = t461;
    *(uint8_t*)0x7fff001fedf2 = t462;
    *(uint8_t*)0x7fff001fedf1 = t463;
    *(uint64_t*)0x7fff001fedf0 = v5782;

    // 0x180b588a5: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5801;

    // 0x180b588d2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t464;
    *(uint8_t*)0x7fff001fedfe = t465;
    *(uint8_t*)0x7fff001fedfd = t466;
    *(uint8_t*)0x7fff001fedfc = t467;
    *(uint8_t*)0x7fff001fedfb = t468;
    *(uint8_t*)0x7fff001fedfa = t469;
    *(uint8_t*)0x7fff001fedf9 = t470;
    *(uint64_t*)0x7fff001fedf8 = v5856;

    // 0x180b588e7: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t471;
    *(uint8_t*)0x7fff001fedee = t472;
    *(uint8_t*)0x7fff001feded = t473;
    *(uint8_t*)0x7fff001fedec = t474;
    *(uint8_t*)0x7fff001fedeb = t475;
    *(uint8_t*)0x7fff001fedea = t476;
    *(uint8_t*)0x7fff001fede9 = t477;
    *(uint64_t*)0x7fff001fede8 = v5897;

    // 0x180b58a0c: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t478;
    *(uint8_t*)0x7fff001fee46 = t479;
    *(uint8_t*)0x7fff001fee45 = t480;
    *(uint8_t*)0x7fff001fee44 = t481;
    *(uint8_t*)0x7fff001fee43 = t482;
    *(uint8_t*)0x7fff001fee42 = t483;
    *(uint8_t*)0x7fff001fee41 = t484;
    *(uint64_t*)0x7fff001fee40 = v6303;

    // 0x180b58a13: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t485;
    *(uint8_t*)0x7fff001fee7e = t486;
    *(uint8_t*)0x7fff001fee7d = t487;
    *(uint8_t*)0x7fff001fee7c = t488;
    *(uint8_t*)0x7fff001fee7b = t489;
    *(uint8_t*)0x7fff001fee7a = t490;
    *(uint8_t*)0x7fff001fee79 = t491;
    *(uint64_t*)0x7fff001fee78 = v6316;

    // 0x180b58a17: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t492;
    *(uint8_t*)0x7fff001feebe = t493;
    *(uint8_t*)0x7fff001feebd = t494;
    *(uint8_t*)0x7fff001feebc = t495;
    *(uint8_t*)0x7fff001feebb = t496;
    *(uint8_t*)0x7fff001feeba = t497;
    *(uint8_t*)0x7fff001feeb9 = t498;
    *(uint64_t*)0x7fff001feeb8 = v6057;

    // 0x180b58a1b: mov qword ptr [rcx + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t499;
    *(uint8_t*)0x7fff001feec6 = t500;
    *(uint8_t*)0x7fff001feec5 = t501;
    *(uint8_t*)0x7fff001feec4 = t502;
    *(uint8_t*)0x7fff001feec3 = t503;
    *(uint8_t*)0x7fff001feec2 = t504;
    *(uint8_t*)0x7fff001feec1 = t505;
    *(uint64_t*)0x7fff001feec0 = v6123;

    // 0x180b58a22: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t506;
    *(uint8_t*)0x7fff001feece = t507;
    *(uint8_t*)0x7fff001feecd = t508;
    *(uint8_t*)0x7fff001feecc = t509;
    *(uint8_t*)0x7fff001feecb = t510;
    *(uint8_t*)0x7fff001feeca = t511;
    *(uint8_t*)0x7fff001feec9 = t512;
    *(uint64_t*)0x7fff001feec8 = v6256;

    // 0x180b58a29: mov qword ptr [rcx + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t513;
    *(uint8_t*)0x7fff001fef0e = t514;
    *(uint8_t*)0x7fff001fef0d = t515;
    *(uint8_t*)0x7fff001fef0c = t516;
    *(uint8_t*)0x7fff001fef0b = t517;
    *(uint8_t*)0x7fff001fef0a = t518;
    *(uint8_t*)0x7fff001fef09 = t519;
    *(uint64_t*)0x7fff001fef08 = v6234;

    // 0x180b58a30: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t520;
    *(uint8_t*)0x7fff001fef36 = t521;
    *(uint8_t*)0x7fff001fef35 = t522;
    *(uint8_t*)0x7fff001fef34 = t523;
    *(uint8_t*)0x7fff001fef33 = t524;
    *(uint8_t*)0x7fff001fef32 = t525;
    *(uint8_t*)0x7fff001fef31 = t526;
    *(uint64_t*)0x7fff001fef30 = v6264;

    // 0x180b58a51: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t527;
    *(uint8_t*)0x7fff001fefb6 = t528;
    *(uint8_t*)0x7fff001fefb5 = t529;
    *(uint8_t*)0x7fff001fefb4 = t530;
    *(uint8_t*)0x7fff001fefb3 = t531;
    *(uint8_t*)0x7fff001fefb2 = t532;
    *(uint8_t*)0x7fff001fefb1 = t533;
    *(uint64_t*)0x7fff001fefb0 = v6415;

    // 0x180b58a7c: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x42;
    *(uint8_t*)0x7fff001fefde = 0x55;
    *(uint8_t*)0x7fff001fefdd = 0x5d;
    *(uint8_t*)0x7fff001fefdc = 0xce;
    *(uint8_t*)0x7fff001fefdb = 0x1e;
    *(uint8_t*)0x7fff001fefda = 0x4d;
    *(uint8_t*)0x7fff001fefd9 = 0xd1;
    *(uint64_t*)0x7fff001fefd8 = v6455;

    // 0x180b58a97: mov qword ptr [rcx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6486;

    // 0x1803cb264: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb2;
    *(uint64_t*)0x7fff001fee38 = 0x1803cb269;

    // 0x1803cb271: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x1803cb276;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t534;
    *(uint8_t*)0x7fff001feff6 = t535;
    *(uint8_t*)0x7fff001feff5 = t536;
    *(uint8_t*)0x7fff001feff4 = t537;
    *(uint8_t*)0x7fff001feff3 = t538;
    *(uint8_t*)0x7fff001feff2 = t539;
    *(uint8_t*)0x7fff001feff1 = t540;
    *(uint64_t*)0x7fff001feff0 = v6787;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t541;
    *(uint8_t*)0x7fff001fefee = t542;
    *(uint8_t*)0x7fff001fefed = t543;
    *(uint8_t*)0x7fff001fefec = t544;
    *(uint8_t*)0x7fff001fefeb = t545;
    *(uint8_t*)0x7fff001fefea = t546;
    *(uint8_t*)0x7fff001fefe9 = t547;
    *(uint64_t*)0x7fff001fefe8 = v6745;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t548;
    *(uint8_t*)0x7fff001fefe6 = t549;
    *(uint8_t*)0x7fff001fefe5 = t550;
    *(uint8_t*)0x7fff001fefe4 = t551;
    *(uint8_t*)0x7fff001fefe3 = t552;
    *(uint8_t*)0x7fff001fefe2 = t553;
    *(uint8_t*)0x7fff001fefe1 = t554;
    *(uint64_t*)0x7fff001fefe0 = v6779;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6773;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t555;
```
