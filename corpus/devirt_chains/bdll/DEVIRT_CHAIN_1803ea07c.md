# Devirtualized pseudocode — chain bdll_1803ea07c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ea07c` |
| seed | `0x21ea103033eebb66` |
| insns_emulated | `876` |
| expected_insns | `784` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 774 |
| raw mem_writes | 1098 |
| stmts after lifting | 1872 |
| constant-only writes before fold | 1015 |
| constant-only writes after fold  | 1015 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 419 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x8c210f5e46ce0c30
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
    t7 = (v3802 ^ v3798)
    t8 = (v3804 * v3798)
    t9 = (v3815 >> 0x3c)
   t10 = (v3824 >> 0x20)
   t11 = (v3826 >> (zext<64>(extract<7:0>(v3817)) & 0x3f))
   t12 = (v3842 ^ v3840)
   t13 = (v3846 * v3840)
   t14 = (v3857 >> 0x3c)
   t15 = (v3866 >> 0x20)
   t16 = (v3868 >> (zext<64>(extract<7:0>(v3859)) & 0x3f))
   t17 = (v3833 ^ v3811)
   t18 = (v3882 * v3798)
   t19 = (v3875 ^ v3853)
   t20 = (v3893 * v3840)
   t21 = (v3889 ^ v3900)
   t22 = (v3911 + v3904)
   t23 = (v3923 ^ v3921)
   t24 = (v3925 * v3921)
   t25 = (v3936 >> 0x3c)
   t26 = (v3945 >> 0x20)
   t27 = (v3947 >> (zext<64>(extract<7:0>(v3938)) & 0x3f))
   t28 = (v3954 ^ v3932)
   t29 = (v3961 * v3921)
   t30 = (v3968 ^ v3900)
   t31 = (v3979 ^ v3972)
   t32 = (v3990 ^ v3988)
   t33 = (v3992 * v3988)
   t34 = (v4003 >> 0x3c)
   t35 = (v4012 >> 0x20)
   t36 = (v4014 >> (zext<64>(extract<7:0>(v4005)) & 0x3f))
   t37 = (v4021 ^ v3999)
   t38 = (v4028 * v3988)
   t39 = (v4035 ^ v3900)
   t40 = (v4046 ^ v4039)
   t41 = (v4048 | v3981)
   t42 = concat(0x0, ((v4090 == 1) ? 0x1 : 0x0))
   t43 = (v4096 ^ v4094)
   t44 = (v4098 * v4094)
   t45 = (v4109 >> 0x3c)
   t46 = (v4118 >> 0x20)
   t47 = (v4120 >> (zext<64>(extract<7:0>(v4111)) & 0x3f))
   t48 = (v4127 ^ v4105)
   t49 = (v4149 * v4094)
   t50 = (v4156 ^ v3900)
   t51 = concat(0x0, ((v4182 == 1) ? 0x1 : 0x0))
   t52 = (v4192 ^ v4188)
   t53 = (v4194 * v4188)
   t54 = (v4205 >> 0x3c)
   t55 = (v4214 >> 0x20)
   t56 = (v4216 >> (zext<64>(extract<7:0>(v4207)) & 0x3f))
   t57 = zext<?>(v4230)
   t58 = (v4223 ^ v4201)
   t59 = (v4251 * v4188)
   t60 = (v4264 ^ v4262)
   t61 = (v4266 * v4262)
   t62 = (v4277 >> 0x3c)
   t63 = (v4286 >> 0x20)
   t64 = (v4288 >> (zext<64>(extract<7:0>(v4279)) & 0x3f))
   t65 = (v4295 ^ v4273)
   t66 = (v4302 * v4262)
   t67 = (v4258 ^ v4309)
   t68 = (v4320 ^ v4313)
   t69 = (v4331 ^ v4329)
   t70 = (v4333 * v4329)
   t71 = (v4344 >> 0x3c)
   t72 = (v4353 >> 0x20)
   t73 = (v4355 >> (zext<64>(extract<7:0>(v4346)) & 0x3f))
   t74 = (v4362 ^ v4340)
   t75 = (v4369 * v4329)
   t76 = (v4376 ^ v4309)
   t77 = (v4389 ^ v4387)
   t78 = (v4391 * v4387)
   t79 = (v4402 >> 0x3c)
   t80 = (v4411 >> 0x20)
   t81 = (v4413 >> (zext<64>(extract<7:0>(v4404)) & 0x3f))
   t82 = (v4427 ^ v4380)
   t83 = (v4429 | v4322)
   t84 = (v4420 ^ v4398)
   t85 = (v4443 * v4387)
   t86 = (v4450 ^ v4309)
   t87 = (v4461 ^ v4454)
   t88 = (v3913 * v4238)
   t89 = (v4496 - v4470)
   t90 = (v4463 | v4436)
   t91 = concat(0x0, ((v4522 == 1) ? 0x1 : 0x0))
   t92 = (v4190 ^ v4528)
   t93 = (v4530 * v4528)
   t94 = (v4541 >> 0x3c)
   t95 = (v4550 >> 0x20)
   t96 = (v4552 >> (zext<64>(extract<7:0>(v4543)) & 0x3f))
   t97 = zext<?>(v4566)
   t98 = (v4559 ^ v4537)
   t99 = (v4585 * v4528)
  t100 = (v4592 ^ v4309)
  t101 = (v4506 + v4470)
  t102 = (v4596 - v4603)
  t103 = (v4619 + v4611)
  t104 = (v4621 * v4567)
  t105 = (v4669 + v4603)
  t106 = (v4863 - v4673)
  t107 = (v5079 - v4673)
  t108 = (v5086 - v4890)
  t109 = (v5115 + v5094)
  t110 = (v5129 ^ v5125)
  t111 = (v5131 * v5125)
  t112 = (v5142 >> 0x3c)
  t113 = (v5151 >> 0x20)
  t114 = (v5153 >> (zext<64>(extract<7:0>(v5144)) & 0x3f))
  t115 = (v5169 ^ v5167)
  t116 = (v5171 * v5167)
  t117 = (v5182 >> 0x3c)
  t118 = (v5191 >> 0x20)
  t119 = (v5193 >> (zext<64>(extract<7:0>(v5184)) & 0x3f))
  t120 = (v5160 ^ v5138)
  t121 = (v5207 * v5125)
  t122 = (v5200 ^ v5178)
  t123 = (v5218 * v5167)
  t124 = (v5225 ^ v5214)
  t125 = (v5236 ^ v5229)
  t126 = (v5249 ^ v5245)
  t127 = (v5251 * v5245)
  t128 = (v5262 >> 0x3c)
  t129 = (v5271 >> 0x20)
  t130 = (v5273 >> (zext<64>(extract<7:0>(v5264)) & 0x3f))
  t131 = (v5280 ^ v5258)
  t132 = (v5287 * v5245)
  t133 = (v5294 ^ v5214)
  t134 = (v5305 ^ v5298)
  t135 = (v5329 + v4673)
  t136 = (v5339 - v5331)
  t137 = (v5307 | v5238)
  t138 = concat(0x9e29e8, ((v5371 == 1) ? 0x1 : 0x0))
  t139 = (v5377 ^ v5375)
  t140 = (v5381 * v5375)
  t141 = (v5392 >> 0x3c)
  t142 = (v5401 >> 0x20)
  t143 = (v5403 >> (zext<64>(extract<7:0>(v5394)) & 0x3f))
  t144 = (v5410 ^ v5388)
  t145 = (v5439 * v5375)
  t146 = (v5446 ^ v5214)
  t147 = concat(0x0, ((v5472 == 1) ? 0x1 : 0x0))
  t148 = (v5516 ^ v5514)
  t149 = (v5518 * v5514)
  t150 = (v5529 >> 0x3c)
  t151 = (v5538 >> 0x20)
  t152 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
  t153 = (v5547 ^ v5525)
  t154 = (v5554 * v5514)
  t155 = (v5561 ^ v5214)
  t156 = (v5565 - v4673)
  t157 = (v5572 - v4890)
  t158 = (v5604 + v5596)
  t159 = (v5331 + v2792)
  t160 = (v5630 + v5622)
  t161 = (v5663 - v5379)
  t162 = (v5675 | v5677)
  t163 = (v5686 * v5665)
  t164 = -(v5379)
  t165 = (v5701 - v5688)
  t166 = (v5717 + v5688)
  t167 = (v5379 + v5721)
  t168 = (v5737 - v5721)
  t169 = -(v5721)
  t170 = (v5827 - v5829)
  t171 = (v5843 - v5829)
  t172 = (v5845 - v5839)
  t173 = (v5853 * v5673)
  t174 = (v5839 + v5872)
  t175 = (v5829 + v5876)
  t176 = (v5894 * v5679)
  t177 = (v5919 - v5913)
  t178 = (v5955 | v5694)
  t179 = (v5971 - v5969)
  t180 = (v5679 * v5973)
  t181 = (v5969 + v5981)
  t182 = (v5495 - v5985)
  t183 = -(v5876)
  t184 = (v6024 - v5872)
  t185 = (v5884 + v6020)
  t186 = (v6026 - v6020)
  t187 = (v5935 + v5913)
  t188 = (v6078 - v6062)
  t189 = -(v6062)
  t190 = (v6142 - v5985)
  t191 = (v6149 - v6001)
  t192 = (v6165 + v6157)
  t193 = (v5985 + v6001)
  t194 = (v6001 + v5981)
  t195 = (v5973 - v6183)
  t196 = (v6233 + v2820)
  t197 = (v6243 * v5962)
  t198 = (v6235 * v5962)
  t199 = (v6245 + v6130)
  t200 = (v6249 + v6130)
  t201 = concat(extract<63:8>(v5981), 0x0)
  t202 = concat(extract<63:8>(v6231), 0x1)
  t203 = concat(extract<63:8>(v6231), 0x0)
  t204 = (v6502 * v6504)
  t205 = (v6510 * v6504)
  t206 = (v6516 + v6512)
  t207 = (v6512 - v6526)
  t208 = (v6538 + v6530)
  t209 = (v6540 * v4567)
  t210 = (v6530 - v6548)
  t211 = (v6560 + v6552)
  t212 = (v6552 - v6570)
  t213 = (v6582 + v6574)
  t214 = (v6604 + v6596)
  t215 = (v6626 + v6618)
  t216 = (v6506 + v6442)
  t217 = (v6640 + v6526)
  t218 = (v6648 + v6548)
  t219 = (v6656 + v6570)
  t220 = (v6696 + v6688)
  t221 = (v6698 + v5644)
  t222 = (v6862 * v6860)
  t223 = (v6868 >> 0x20)
  t224 = (v6877 >> 0x3c)
  t225 = (v6870 >> (zext<64>(extract<7:0>(v6879)) & 0x3f))
  t226 = (v6886 ^ v6864)
  t227 = (v6893 * v6860)
  t228 = (v6900 ^ v6858)
  t229 = (v6911 * v6904)
  t230 = (v6917 ^ v6913)
  t231 = (v6904 * v6934)
  t232 = (v6940 ^ v6936)
  t233 = (v6959 * v6856)
  t234 = extract<127:64>((zext<?>(v6959) * zext<?>(v6856)))
  t235 = extract<63:0>(bvudiv(concat(v6962, v6961), zext<?>(v6748)))
  t236 = extract<63:0>(bvurem(concat(v6962, v6961), zext<?>(v6748)))
  t237 = extract<63:56>(v2059)
  t238 = extract<55:48>(v2059)
  t239 = extract<47:40>(v2059)
  t240 = extract<39:32>(v2059)
  t241 = extract<31:24>(v2059)
  t242 = extract<23:16>(v2059)
  t243 = extract<15:8>(v2059)
  t244 = extract<63:56>(v2050)
  t245 = extract<55:48>(v2050)
  t246 = extract<47:40>(v2050)
  t247 = extract<39:32>(v2050)
  t248 = extract<31:24>(v2050)
  t249 = extract<23:16>(v2050)
  t250 = extract<15:8>(v2050)
  t251 = extract<63:56>(v2056)
  t252 = extract<55:48>(v2056)
  t253 = extract<47:40>(v2056)
  t254 = extract<39:32>(v2056)
  t255 = extract<31:24>(v2056)
  t256 = extract<23:16>(v2056)
  t257 = extract<15:8>(v2056)
  t258 = extract<63:56>(v2048)
  t259 = extract<55:48>(v2048)
  t260 = extract<47:40>(v2048)
  t261 = extract<39:32>(v2048)
  t262 = extract<31:24>(v2048)
  t263 = extract<23:16>(v2048)
  t264 = extract<15:8>(v2048)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2055)
  t273 = extract<55:48>(v2055)
  t274 = extract<47:40>(v2055)
  t275 = extract<39:32>(v2055)
  t276 = extract<31:24>(v2055)
  t277 = extract<23:16>(v2055)
  t278 = extract<15:8>(v2055)
  t279 = extract<63:56>(v2054)
  t280 = extract<55:48>(v2054)
  t281 = extract<47:40>(v2054)
  t282 = extract<39:32>(v2054)
  t283 = extract<31:24>(v2054)
  t284 = extract<23:16>(v2054)
  t285 = extract<15:8>(v2054)
  t286 = extract<63:56>(v2051)
  t287 = extract<55:48>(v2051)
  t288 = extract<47:40>(v2051)
  t289 = extract<39:32>(v2051)
  t290 = extract<31:24>(v2051)
  t291 = extract<23:16>(v2051)
  t292 = extract<15:8>(v2051)
  t293 = extract<63:56>(v2247)
  t294 = extract<55:48>(v2247)
  t295 = extract<47:40>(v2247)
  t296 = extract<39:32>(v2247)
  t297 = extract<31:24>(v2247)
  t298 = extract<23:16>(v2247)
  t299 = extract<15:8>(v2247)
  t300 = extract<63:56>(v2058)
  t301 = extract<55:48>(v2058)
  t302 = extract<47:40>(v2058)
  t303 = extract<39:32>(v2058)
  t304 = extract<31:24>(v2058)
  t305 = extract<23:16>(v2058)
  t306 = extract<15:8>(v2058)
  t307 = extract<63:56>(v2053)
  t308 = extract<55:48>(v2053)
  t309 = extract<47:40>(v2053)
  t310 = extract<39:32>(v2053)
  t311 = extract<31:24>(v2053)
  t312 = extract<23:16>(v2053)
  t313 = extract<15:8>(v2053)
  t314 = extract<63:56>(v2057)
  t315 = extract<55:48>(v2057)
  t316 = extract<47:40>(v2057)
  t317 = extract<39:32>(v2057)
  t318 = extract<31:24>(v2057)
  t319 = extract<23:16>(v2057)
  t320 = extract<15:8>(v2057)
  t321 = extract<63:56>(v2805)
  t322 = extract<55:48>(v2805)
  t323 = extract<47:40>(v2805)
  t324 = extract<39:32>(v2805)
  t325 = extract<31:24>(v2805)
  t326 = extract<23:16>(v2805)
  t327 = extract<15:8>(v2805)
  t328 = extract<63:56>(v2820)
  t329 = extract<55:48>(v2820)
  t330 = extract<47:40>(v2820)
  t331 = extract<39:32>(v2820)
  t332 = extract<31:24>(v2820)
  t333 = extract<23:16>(v2820)
  t334 = extract<15:8>(v2820)
  t335 = extract<63:56>(v2907)
  t336 = extract<55:48>(v2907)
  t337 = extract<47:40>(v2907)
  t338 = extract<39:32>(v2907)
  t339 = extract<31:24>(v2907)
  t340 = extract<23:16>(v2907)
  t341 = extract<15:8>(v2907)
  t342 = extract<63:56>(v2949)
  t343 = extract<55:48>(v2949)
  t344 = extract<47:40>(v2949)
  t345 = extract<39:32>(v2949)
  t346 = extract<31:24>(v2949)
  t347 = extract<23:16>(v2949)
  t348 = extract<15:8>(v2949)
  t349 = extract<63:56>(v2964)
  t350 = extract<55:48>(v2964)
  t351 = extract<47:40>(v2964)
  t352 = extract<39:32>(v2964)
  t353 = extract<31:24>(v2964)
  t354 = extract<23:16>(v2964)
  t355 = extract<15:8>(v2964)
  t356 = extract<63:56>(v2977)
  t357 = extract<55:48>(v2977)
  t358 = extract<47:40>(v2977)
  t359 = extract<39:32>(v2977)
  t360 = extract<31:24>(v2977)
  t361 = extract<23:16>(v2977)
  t362 = extract<15:8>(v2977)
  t363 = extract<63:56>(v3003)
  t364 = extract<55:48>(v3003)
  t365 = extract<47:40>(v3003)
  t366 = extract<39:32>(v3003)
  t367 = extract<31:24>(v3003)
  t368 = extract<23:16>(v3003)
  t369 = extract<15:8>(v3003)
  t370 = extract<63:56>(v3018)
  t371 = extract<55:48>(v3018)
  t372 = extract<47:40>(v3018)
  t373 = extract<39:32>(v3018)
  t374 = extract<31:24>(v3018)
  t375 = extract<23:16>(v3018)
  t376 = extract<15:8>(v3018)
  t377 = extract<63:56>(v3779)
  t378 = extract<55:48>(v3779)
  t379 = extract<47:40>(v3779)
  t380 = extract<39:32>(v3779)
  t381 = extract<31:24>(v3779)
  t382 = extract<23:16>(v3779)
  t383 = extract<15:8>(v3779)
  t384 = (v4160 - v4167)
  t385 = (extract<31:0>(v4186) & extract<31:0>(v4092))
  t386 = extract<63:56>(v4231)
  t387 = extract<55:48>(v4231)
  t388 = extract<47:40>(v4231)
  t389 = extract<39:32>(v4231)
  t390 = extract<31:24>(v4230)
  t391 = extract<23:16>(v4230)
  t392 = extract<15:8>(v4230)
  t393 = (extract<31:0>(v4526) & 0x1)
  t394 = extract<63:56>(v4567)
  t395 = extract<55:48>(v4567)
  t396 = extract<47:40>(v4567)
  t397 = extract<39:32>(v4567)
  t398 = extract<31:24>(v4566)
  t399 = extract<23:16>(v4566)
  t400 = extract<15:8>(v4566)
  t401 = extract<63:56>(v4890)
  t402 = extract<55:48>(v4890)
  t403 = extract<47:40>(v4890)
  t404 = extract<39:32>(v4890)
  t405 = extract<31:24>(v4890)
  t406 = extract<23:16>(v4890)
  t407 = extract<15:8>(v4890)
  t408 = (v5450 - v5457)
  t409 = extract<63:56>(v5644)
  t410 = extract<55:48>(v5644)
  t411 = extract<47:40>(v5644)
  t412 = extract<39:32>(v5644)
  t413 = extract<31:24>(v5644)
  t414 = extract<23:16>(v5644)
  t415 = extract<15:8>(v5644)
  t416 = extract<63:56>(v5779)
  t417 = extract<55:48>(v5779)
  t418 = extract<47:40>(v5779)
  t419 = extract<39:32>(v5779)
  t420 = extract<31:24>(v5779)
  t421 = extract<23:16>(v5779)
  t422 = extract<15:8>(v5779)
  t423 = extract<63:56>(v5853)
  t424 = extract<55:48>(v5853)
  t425 = extract<47:40>(v5853)
  t426 = extract<39:32>(v5853)
  t427 = extract<31:24>(v5853)
  t428 = extract<23:16>(v5853)
  t429 = extract<15:8>(v5853)
  t430 = extract<63:56>(v5894)
  t431 = extract<55:48>(v5894)
  t432 = extract<47:40>(v5894)
  t433 = extract<39:32>(v5894)
  t434 = extract<31:24>(v5894)
  t435 = extract<23:16>(v5894)
  t436 = extract<15:8>(v5894)
  t437 = extract<63:56>(v6300)
  t438 = extract<55:48>(v6300)
  t439 = extract<47:40>(v6300)
  t440 = extract<39:32>(v6300)
  t441 = extract<31:24>(v6300)
  t442 = extract<23:16>(v6300)
  t443 = extract<15:8>(v6300)
  t444 = extract<63:56>(v6313)
  t445 = extract<55:48>(v6313)
  t446 = extract<47:40>(v6313)
  t447 = extract<39:32>(v6313)
  t448 = extract<31:24>(v6313)
  t449 = extract<23:16>(v6313)
  t450 = extract<15:8>(v6313)
  t451 = extract<63:56>(v6054)
  t452 = extract<55:48>(v6054)
  t453 = extract<47:40>(v6054)
  t454 = extract<39:32>(v6054)
  t455 = extract<31:24>(v6054)
  t456 = extract<23:16>(v6054)
  t457 = extract<15:8>(v6054)
  t458 = extract<63:56>(v6120)
  t459 = extract<55:48>(v6120)
  t460 = extract<47:40>(v6120)
  t461 = extract<39:32>(v6120)
  t462 = extract<31:24>(v6120)
  t463 = extract<23:16>(v6120)
  t464 = extract<15:8>(v6120)
  t465 = extract<63:56>(v6253)
  t466 = extract<55:48>(v6253)
  t467 = extract<47:40>(v6253)
  t468 = extract<39:32>(v6253)
  t469 = extract<31:24>(v6253)
  t470 = extract<23:16>(v6253)
  t471 = extract<15:8>(v6253)
  t472 = extract<63:56>(v6231)
  t473 = extract<55:48>(v6231)
  t474 = extract<47:40>(v6231)
  t475 = extract<39:32>(v6231)
  t476 = extract<31:24>(v6231)
  t477 = extract<23:16>(v6231)
  t478 = extract<15:8>(v6231)
  t479 = extract<63:56>(v6261)
  t480 = extract<55:48>(v6261)
  t481 = extract<47:40>(v6261)
  t482 = extract<39:32>(v6261)
  t483 = extract<31:24>(v6261)
  t484 = extract<23:16>(v6261)
  t485 = extract<15:8>(v6261)
  t486 = extract<63:56>(v6784)
  t487 = extract<55:48>(v6784)
  t488 = extract<47:40>(v6784)
  t489 = extract<39:32>(v6784)
  t490 = extract<31:24>(v6784)
  t491 = extract<23:16>(v6784)
  t492 = extract<15:8>(v6784)
  t493 = extract<63:56>(v6742)
  t494 = extract<55:48>(v6742)
  t495 = extract<47:40>(v6742)
  t496 = extract<39:32>(v6742)
  t497 = extract<31:24>(v6742)
  t498 = extract<23:16>(v6742)
  t499 = extract<15:8>(v6742)
  t500 = extract<63:56>(v6776)
  t501 = extract<55:48>(v6776)
  t502 = extract<47:40>(v6776)
  t503 = extract<39:32>(v6776)
  t504 = extract<31:24>(v6776)
  t505 = extract<23:16>(v6776)
  t506 = extract<15:8>(v6776)
  t507 = (v6770 & v6919)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021bf01: mov rax, qword ptr [r12]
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

    // 0x180b58037: mov rdx, rcx
    rdx = v2824;

    // 0x180b5803a: sub rdx, rax
    rdx = t2;

    // 0x180b58052: mov rax, rcx
    rax = v2824;

    // 0x180b58058: mov rdx, rax
    rdx = v3261;

    // 0x180b58072: add rbx, rdi
    rbx = v3293;

    // 0x180b580cd: mov r8, rax
    r8 = v3261;

    // 0x180b580e0: imul r12, rdx
    r12 = v3409;

    // 0x180b58108: imul r8, r15
    r8 = v3459;

    // 0x180b58139: mov r15, qword ptr [rbp - 0x30]
    r15 = v2864;

    // 0x180b58141: add r12, r9
    r12 = v3525;

    // 0x180b58151: mov r8, rsi
    r8 = v3016;

    // 0x180b58196: imul rdi, rdx
    rdi = v3627;

    // 0x180b581c4: add r9, r8
    r9 = v3682;

    // 0x180b581ce: mov r8, qword ptr [rbp - 0x10]
    r8 = v3018;

    // 0x180b581d2: sub rcx, r8
    rcx = t3;

    // 0x180b581d5: mov rax, r13
    rax = v2943;

    // 0x180b581f0: sub rcx, rdi
    rcx = t4;

    // 0x180b581fd: add rax, rcx
    rax = t5;

    // 0x180b58204: add rdi, r8
    rdi = t6;

    // 0x180b58207: add rdi, rax
    rdi = v3771;

    // 0x180b5821b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2964;

    // 0x180b5821f: mov r9, rdi
    r9 = v3800;

    // 0x180b58222: xor r9, rax
    r9 = t7;

    // 0x180b58225: imul r9, rax
    r9 = t8;

    // 0x180b58229: mov rcx, r9
    rcx = v3811;

    // 0x180b5822c: shr rcx, 0x3c
    rcx = t9;

    // 0x180b58230: mov r8, r9
    r8 = v3811;

    // 0x180b58233: shr r8, 0x20
    r8 = t10;

    // 0x180b58237: shr r8, cl
    r8 = t11;

    // 0x180b58244: mov r15, rdi
    r15 = v3800;

    // 0x180b58247: mov r11, rdi
    r11 = v3800;

    // 0x180b5824a: xor r15, r14
    r15 = t12;

    // 0x180b5824d: imul r15, r14
    r15 = t13;

    // 0x180b58251: mov rcx, r15
    rcx = v3853;

    // 0x180b58254: shr rcx, 0x3c
    rcx = t14;

    // 0x180b58258: mov rdi, r15
    rdi = v3853;

    // 0x180b5825b: shr rdi, 0x20
    rdi = t15;

    // 0x180b5825f: shr rdi, cl
    rdi = t16;

    // 0x180b58262: xor r8, r9
    r8 = t17;

    // 0x180b58265: imul r8, rax
    r8 = t18;

    // 0x180b58269: xor rdi, r15
    rdi = t19;

    // 0x180b5826c: imul rdi, r14
    rdi = t20;

    // 0x180b58270: xor r8, rdi
    r8 = t21;

    // 0x180b5827d: add rdx, r8
    rdx = t22;

    // 0x180b5828a: mov r9, r11
    r9 = v3844;

    // 0x180b5828d: xor r9, r8
    r9 = t23;

    // 0x180b58290: imul r9, r8
    r9 = t24;

    // 0x180b58294: mov rcx, r9
    rcx = v3932;

    // 0x180b58297: shr rcx, 0x3c
    rcx = t25;

    // 0x180b5829b: mov r14, r9
    r14 = v3932;

    // 0x180b5829e: shr r14, 0x20
    r14 = t26;

    // 0x180b582a2: shr r14, cl
    r14 = t27;

    // 0x180b582a5: xor r14, r9
    r14 = t28;

    // 0x180b582a8: imul r14, r8
    r14 = t29;

    // 0x180b582ac: xor r14, rdi
    r14 = t30;

    // 0x180b582b9: xor r9, r14
    r9 = t31;

    // 0x180b582c6: mov r14, r11
    r14 = v3844;

    // 0x180b582c9: xor r14, r8
    r14 = t32;

    // 0x180b582cc: imul r14, r8
    r14 = t33;

    // 0x180b582d0: mov rcx, r14
    rcx = v3999;

    // 0x180b582d3: shr rcx, 0x3c
    rcx = t34;

    // 0x180b582d7: mov r15, r14
    r15 = v3999;

    // 0x180b582da: shr r15, 0x20
    r15 = t35;

    // 0x180b582de: shr r15, cl
    r15 = t36;

    // 0x180b582e1: xor r15, r14
    r15 = t37;

    // 0x180b582e4: imul r15, r8
    r15 = t38;

    // 0x180b582e8: xor r15, rdi
    r15 = t39;

    // 0x180b582f5: xor rcx, r15
    rcx = t40;

    // 0x180b582fd: add r13, qword ptr [rbp - 0x70]
    r13 = v3589;

    // 0x180b5830b: or rcx, r9
    rcx = t41;

    // 0x180b5830e: sete r8b
    r8 = t42;

    // 0x180b5831c: mov r14, r11
    r14 = v3844;

    // 0x180b5831f: xor r14, r9
    r14 = t43;

    // 0x180b58322: imul r14, r9
    r14 = t44;

    // 0x180b58326: mov rcx, r14
    rcx = v4105;

    // 0x180b58329: shr rcx, 0x3c
    rcx = t45;

    // 0x180b5832d: mov r15, r14
    r15 = v4105;

    // 0x180b58330: shr r15, 0x20
    r15 = t46;

    // 0x180b58334: shr r15, cl
    r15 = t47;

    // 0x180b58341: mov r13, qword ptr [rbp - 0x68]
    r13 = v3320;

    // 0x180b58349: xor r15, r14
    r15 = t48;

    // 0x180b5834c: imul r15, r9
    r15 = t49;

    // 0x180b58350: xor r15, rdi
    r15 = t50;

    // 0x180b58362: sete dil
    rdi = t51;

    // 0x180b58366: mov r15, rdi
    r15 = v4184;

    // 0x180b58373: mov rax, qword ptr [rbp - 0x38]
    rax = v2907;

    // 0x180b58377: mov rbx, rax
    rbx = v4190;

    // 0x180b5837a: xor rbx, rdi
    rbx = t52;

    // 0x180b5837d: imul rbx, rdi
    rbx = t53;

    // 0x180b58381: mov rcx, rbx
    rcx = v4201;

    // 0x180b58384: shr rcx, 0x3c
    rcx = t54;

    // 0x180b58388: mov r9, rbx
    r9 = v4201;

    // 0x180b5838b: shr r9, 0x20
    r9 = t55;

    // 0x180b5838f: shr r9, cl
    r9 = t56;

    // 0x180b58392: and r15d, r8d
    r15 = t57;

    // 0x180b58395: mov r13, r15
    r13 = v4231;

    // 0x180b5839f: xor r9, rbx
    r9 = t58;

    // 0x180b583a2: imul r9, rdi
    r9 = t59;

    // 0x180b583b0: mov rbx, rax
    rbx = v4190;

    // 0x180b583b3: xor rbx, r8
    rbx = t60;

    // 0x180b583b6: imul rbx, r8
    rbx = t61;

    // 0x180b583ba: mov rcx, rbx
    rcx = v4273;

    // 0x180b583bd: shr rcx, 0x3c
    rcx = t62;

    // 0x180b583c1: mov rdi, rbx
    rdi = v4273;

    // 0x180b583c4: shr rdi, 0x20
    rdi = t63;

    // 0x180b583c8: shr rdi, cl
    rdi = t64;

    // 0x180b583cb: xor rdi, rbx
    rdi = t65;

    // 0x180b583ce: imul rdi, r8
    rdi = t66;

    // 0x180b583d2: xor r9, rdi
    r9 = t67;

    // 0x180b583df: xor r8, r9
    r8 = t68;

    // 0x180b583ec: mov r14, rax
    r14 = v4190;

    // 0x180b583ef: xor r14, rbx
    r14 = t69;

    // 0x180b583f2: imul r14, rbx
    r14 = t70;

    // 0x180b583f6: mov rcx, r14
    rcx = v4340;

    // 0x180b583f9: shr rcx, 0x3c
    rcx = t71;

    // 0x180b583fd: mov r9, r14
    r9 = v4340;

    // 0x180b58400: shr r9, 0x20
    r9 = t72;

    // 0x180b58404: shr r9, cl
    r9 = t73;

    // 0x180b58407: xor r9, r14
    r9 = t74;

    // 0x180b5840a: imul r9, rbx
    r9 = t75;

    // 0x180b5840e: xor r9, rdi
    r9 = t76;

    // 0x180b5841b: mov r14, rax
    r14 = v4190;

    // 0x180b5841e: xor r14, rbx
    r14 = t77;

    // 0x180b58421: imul r14, rbx
    r14 = t78;

    // 0x180b58425: mov rcx, r14
    rcx = v4398;

    // 0x180b58428: shr rcx, 0x3c
    rcx = t79;

    // 0x180b5842c: mov r15, r14
    r15 = v4398;

    // 0x180b5842f: shr r15, 0x20
    r15 = t80;

    // 0x180b58433: shr r15, cl
    r15 = t81;

    // 0x180b58440: xor rcx, r9
    rcx = t82;

    // 0x180b58443: or rcx, r8
    rcx = t83;

    // 0x180b58446: xor r15, r14
    r15 = t84;

    // 0x180b58449: imul r15, rbx
    r15 = t85;

    // 0x180b5844d: xor r15, rdi
    r15 = t86;

    // 0x180b5845a: xor r9, r15
    r9 = t87;

    // 0x180b5845d: imul rdx, r13
    rdx = t88;

    // 0x180b58464: mov r13, qword ptr [rbp - 0x28]
    r13 = v3395;

    // 0x180b58479: sub r8, rdx
    r8 = t89;

    // 0x180b5847c: imul r8, r11
    r8 = v4498;

    // 0x180b58482: or r9, rcx
    r9 = t90;

    // 0x180b58485: sete bl
    rbx = t91;

    // 0x180b58488: mov r15, rbx
    r15 = v4524;

    // 0x180b58495: xor rax, r9
    rax = t92;

    // 0x180b58498: imul rax, r9
    rax = t93;

    // 0x180b5849c: mov rcx, rax
    rcx = v4537;

    // 0x180b5849f: shr rcx, 0x3c
    rcx = t94;

    // 0x180b584a3: mov r14, rax
    r14 = v4537;

    // 0x180b584a6: shr r14, 0x20
    r14 = t95;

    // 0x180b584aa: shr r14, cl
    r14 = t96;

    // 0x180b584ad: and r15d, r13d
    r15 = t97;

    // 0x180b584b4: xor r14, rax
    r14 = t98;

    // 0x180b584b7: imul r14, r9
    r14 = t99;

    // 0x180b584bb: xor r14, rdi
    r14 = t100;

    // 0x180b584be: add r8, rdx
    r8 = t101;

    // 0x180b584c1: sub r14, r8
    r14 = t102;

    // 0x180b584ce: add r13, r14
    r13 = t103;

    // 0x180b584db: mov rdi, rsi
    rdi = v3016;

    // 0x180b584de: xor rdi, rax
    rdi = v4629;

    // 0x180b584e5: mov rcx, rdi
    rcx = v4640;

    // 0x180b584ec: mov rdx, rdi
    rdx = v4640;

    // 0x180b584f6: imul r13, r15
    r13 = t104;

    // 0x180b584fa: add r13, r8
    r13 = t105;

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
    r8 = t106;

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
    rbx = t107;

    // 0x180b5864b: sub rbx, r10
    rbx = t108;

    // 0x180b5864e: mov r14, r10
    r14 = v4890;

    // 0x180b58662: add r10, rbx
    r10 = t109;

    // 0x180b5866f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2964;

    // 0x180b58673: mov rsi, rdx
    rsi = v5127;

    // 0x180b58676: xor rsi, rax
    rsi = t110;

    // 0x180b58679: imul rsi, rax
    rsi = t111;

    // 0x180b5867d: mov rcx, rsi
    rcx = v5138;

    // 0x180b58680: shr rcx, 0x3c
    rcx = t112;

    // 0x180b58684: mov r8, rsi
    r8 = v5138;

    // 0x180b58687: shr r8, 0x20
    r8 = t113;

    // 0x180b5868b: shr r8, cl
    r8 = t114;

    // 0x180b58698: mov rbx, rdx
    rbx = v5127;

    // 0x180b5869b: xor rbx, rdi
    rbx = t115;

    // 0x180b5869e: imul rbx, rdi
    rbx = t116;

    // 0x180b586a2: mov rcx, rbx
    rcx = v5178;

    // 0x180b586a5: shr rcx, 0x3c
    rcx = t117;

    // 0x180b586a9: mov r15, rbx
    r15 = v5178;

    // 0x180b586ac: shr r15, 0x20
    r15 = t118;

    // 0x180b586b0: shr r15, cl
    r15 = t119;

    // 0x180b586b3: xor r8, rsi
    r8 = t120;

    // 0x180b586b6: imul r8, rax
    r8 = t121;

    // 0x180b586ba: xor r15, rbx
    r15 = t122;

    // 0x180b586bd: imul r15, rdi
    r15 = t123;

    // 0x180b586c1: xor r15, r8
    r15 = t124;

    // 0x180b586ce: xor rax, r15
    rax = t125;

    // 0x180b586db: mov r15, rdx
    r15 = v5127;

    // 0x180b586de: mov rdi, rdx
    rdi = v5127;

    // 0x180b586e1: xor rdi, rsi
    rdi = t126;

    // 0x180b586e4: imul rdi, rsi
    rdi = t127;

    // 0x180b586e8: mov rcx, rdi
    rcx = v5258;

    // 0x180b586eb: shr rcx, 0x3c
    rcx = t128;

    // 0x180b586ef: mov rbx, rdi
    rbx = v5258;

    // 0x180b586f2: shr rbx, 0x20
    rbx = t129;

    // 0x180b586f6: shr rbx, cl
    rbx = t130;

    // 0x180b586f9: xor rbx, rdi
    rbx = t131;

    // 0x180b586fc: imul rbx, rsi
    rbx = t132;

    // 0x180b58700: xor rbx, r8
    rbx = t133;

    // 0x180b5870d: xor rcx, rbx
    rcx = t134;

    // 0x180b58717: mov r9, qword ptr [rbp - 0x30]
    r9 = v2864;

    // 0x180b5871e: lea rsi, [r14 + r10]
    rsi = v5102;

    // 0x180b58722: add rsi, r13
    rsi = t135;

    // 0x180b5872f: sub rdi, rsi
    rdi = t136;

    // 0x180b5873d: or rcx, rax
    rcx = t137;

    // 0x180b58740: sete bl
    rbx = t138;

    // 0x180b5874d: mov rax, r15
    rax = v5247;

    // 0x180b58750: mov r14, r15
    r14 = v5247;

    // 0x180b58753: xor rax, rdx
    rax = t139;

    // 0x180b58756: imul rax, rdx
    rax = t140;

    // 0x180b5875a: mov rcx, rax
    rcx = v5388;

    // 0x180b5875d: shr rcx, 0x3c
    rcx = t141;

    // 0x180b58761: mov r15, rax
    r15 = v5388;

    // 0x180b58764: shr r15, 0x20
    r15 = t142;

    // 0x180b58768: shr r15, cl
    r15 = t143;

    // 0x180b58775: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4059;

    // 0x180b58783: xor r15, rax
    r15 = t144;

    // 0x180b58786: imul r15, rdx
    r15 = t145;

    // 0x180b5878a: xor r15, r8
    r15 = t146;

    // 0x180b587a7: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3694;

    // 0x180b587b5: mov rax, qword ptr [rbp - 0xc0]
    rax = v3725;

    // 0x180b587bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3018;

    // 0x180b587c0: mov r15, qword ptr [rax + rcx]
    r15 = v3217;

    // 0x180b587ce: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3779;

    // 0x180b587d9: sete r12b
    r12 = t147;

    // 0x180b587ed: mov rax, r14
    rax = v5379;

    // 0x180b587f0: xor rax, r9
    rax = t148;

    // 0x180b587f3: imul rax, r9
    rax = t149;

    // 0x180b587f7: mov rcx, rax
    rcx = v5525;

    // 0x180b587fa: shr rcx, 0x3c
    rcx = t150;

    // 0x180b587fe: mov rbx, rax
    rbx = v5525;

    // 0x180b58801: shr rbx, 0x20
    rbx = t151;

    // 0x180b58805: shr rbx, cl
    rbx = t152;

    // 0x180b58808: xor rbx, rax
    rbx = t153;

    // 0x180b5880b: imul rbx, r9
    rbx = t154;

    // 0x180b5880f: xor rbx, r8
    rbx = t155;

    // 0x180b58812: sub rbx, r13
    rbx = t156;

    // 0x180b58815: sub rbx, qword ptr [rbp - 0x88]
    rbx = t157;

    // 0x180b5881c: sub rbx, r10
    rbx = v5580;

    // 0x180b5881f: sub rbx, rdi
    rbx = v5588;

    // 0x180b5882c: add rax, rbx
    rax = t158;

    // 0x180b5882f: add rsi, qword ptr [rbp - 0x80]
    rsi = t159;

    // 0x180b58833: add rsi, rdi
    rsi = v5614;

    // 0x180b58840: add rcx, rsi
    rcx = t160;

    // 0x180b58847: add rcx, rax
    rcx = v5632;

    // 0x180b5884e: mov r13, qword ptr [rbp - 0x40]
    r13 = v2805;

    // 0x180b58852: sub r13, r14
    r13 = t161;

    // 0x180b58855: mov r10, qword ptr [rbp - 0x58]
    r10 = v4567;

    // 0x180b58859: mov rbx, r10
    rbx = v5673;

    // 0x180b5885c: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4478;

    // 0x180b58860: or rbx, rsi
    rbx = t162;

    // 0x180b58863: mov rax, rbx
    rax = v5679;

    // 0x180b58866: imul rax, r13
    rax = t163;

    // 0x180b5886a: mov r9, qword ptr [rbp - 0x20]
    r9 = v5048;

    // 0x180b5886e: or r9, qword ptr [rbp - 0x28]
    r9 = v4873;

    // 0x180b58872: sub rdx, r14
    rdx = t164;

    // 0x180b58875: sub rdx, rax
    rdx = t165;

    // 0x180b58878: imul rdx, r9
    rdx = v5709;

    // 0x180b5887c: add rdx, rax
    rdx = t166;

    // 0x180b5887f: add r14, rdx
    r14 = t167;

    // 0x180b58882: mov rax, r13
    rax = v5665;

    // 0x180b58885: sub rax, rdx
    rax = t168;

    // 0x180b58888: neg rdx
    rdx = t169;

    // 0x180b58890: add r14, rdx
    r14 = v5729;

    // 0x180b58893: sub rax, rdx
    rax = v5739;

    // 0x180b5889a: add rax, r14
    rax = v5759;

    // 0x180b588ac: or rdi, qword ptr [rbp - 0xd8]
    rdi = v3365;

    // 0x180b588b3: mov r14, qword ptr [rbp - 0x48]
    r14 = v2949;

    // 0x180b588b7: mov rax, r14
    rax = v5825;

    // 0x180b588ba: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3003;

    // 0x180b588c1: sub rax, r11
    rax = t170;

    // 0x180b588c4: imul rax, rsi
    rax = v5831;

    // 0x180b588c8: mov r8, qword ptr [rbp - 0x38]
    r8 = v2907;

    // 0x180b588cc: sub r8, r11
    r8 = t171;

    // 0x180b588cf: sub r8, rax
    r8 = t172;

    // 0x180b588d6: imul r8, r10
    r8 = t173;

    // 0x180b588da: add rax, r8
    rax = t174;

    // 0x180b588dd: add r11, rax
    r11 = t175;

    // 0x180b588e0: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5478;

    // 0x180b588e4: sub r14, rdx
    r14 = v5825;

    // 0x180b588eb: imul r14, rbx
    r14 = t176;

    // 0x180b588ef: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3320;

    // 0x180b588f3: sub rsi, rdx
    rsi = v5917;

    // 0x180b588f6: sub rsi, r14
    rsi = t177;

    // 0x180b588f9: imul rsi, r9
    rsi = v5927;

    // 0x180b588fd: mov r13, qword ptr [rbp - 0x50]
    r13 = v5349;

    // 0x180b58901: or rdi, r13
    rdi = v5939;

    // 0x180b58904: or rdi, r12
    rdi = v5507;

    // 0x180b58907: or rdi, r10
    rdi = v5673;

    // 0x180b5890a: or rdi, r9
    rdi = t178;

    // 0x180b5890d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2990;

    // 0x180b58914: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2977;

    // 0x180b5891b: sub r10, rcx
    r10 = t179;

    // 0x180b5891e: imul rbx, r10
    rbx = t180;

    // 0x180b58922: add rcx, rbx
    rcx = t181;

    // 0x180b58925: sub r15, rcx
    r15 = t182;

    // 0x180b58928: imul r15, r9
    r15 = v5993;

    // 0x180b5892c: or r9, r13
    r9 = v5694;

    // 0x180b5892f: neg rax
    rax = t183;

    // 0x180b58932: imul rax, r9
    rax = v6012;

    // 0x180b58936: mov r9, qword ptr [rbp - 0x38]
    r9 = v5853;

    // 0x180b5893a: sub r9, r8
    r9 = t184;

    // 0x180b5893d: add r11, rax
    r11 = t185;

    // 0x180b58940: sub r9, rax
    r9 = t186;

    // 0x180b58947: add r9, r11
    r9 = v6034;

    // 0x180b5894a: add rsi, r14
    rsi = t187;

    // 0x180b5894d: add rdx, rsi
    rdx = v6062;

    // 0x180b58950: mov r14, qword ptr [rbp - 0x48]
    r14 = v5894;

    // 0x180b58954: sub r14, rsi
    r14 = t188;

    // 0x180b58957: neg rsi
    rsi = t189;

    // 0x180b5895e: add rdx, rsi
    rdx = v6070;

    // 0x180b58961: sub r14, rsi
    r14 = v6080;

    // 0x180b58968: add r14, rdx
    r14 = v6100;

    // 0x180b58986: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2822;

    // 0x180b58990: sub rdx, rcx
    rdx = t190;

    // 0x180b58993: sub rdx, r15
    rdx = t191;

    // 0x180b589a0: add r8, rdx
    r8 = t192;

    // 0x180b589a3: add rcx, r15
    rcx = t193;

    // 0x180b589a6: add r15, rbx
    r15 = t194;

    // 0x180b589a9: sub r10, r15
    r10 = t195;

    // 0x180b589b0: add rcx, r8
    rcx = v6175;

    // 0x180b589b3: sub r10, r8
    r10 = v6191;

    // 0x180b589ba: add r10, rcx
    r10 = v6203;

    // 0x180b589bd: mov rdx, r10
    rdx = v6223;

    // 0x180b589c0: mov r11, qword ptr [rbp - 0x108]
    r11 = v3079;

    // 0x180b589c7: add r11, qword ptr [rbp - 0x118]
    r11 = t196;

    // 0x180b589ce: mov r8, qword ptr [rbp - 0x110]
    r8 = v3098;

    // 0x180b589d5: imul r8, rdi
    r8 = t197;

    // 0x180b589d9: imul r11, rdi
    r11 = t198;

    // 0x180b589dd: add r8, rax
    r8 = t199;

    // 0x180b589e0: add r11, rax
    r11 = t200;

    // 0x180b589e3: mov rax, r12
    rax = v5507;

    // 0x180b589e6: or rax, r13
    rax = v5939;

    // 0x180b589e9: mov bl, byte ptr [rbp - 2]
    rbx = t201;

    // 0x180b589ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v5798;

    // 0x180b589f3: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4986;

    // 0x180b58a01: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2673;

    // 0x180b58a08: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5644;

    // 0x180b58a0f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5779;

    // 0x180b58a37: mov r14, rcx
    r14 = v6298;

    // 0x180b58a3a: setne dl
    rdx = t202;

    // 0x180b58a3d: or dl, bl
    rdx = t202;

    // 0x180b58a3f: and dl, r10b
    rdx = t203;

    // 0x180b58a45: or rdx, rax
    rdx = v6271;

    // 0x180b58a4d: add rdx, qword ptr [rbp - 0x70]
    rdx = v3589;

    // 0x180b58a6f: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2818;

    // 0x180b58a83: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2792;

    // 0x180b58aa8: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4231;

    // 0x180b58aaf: imul rax, rcx
    rax = t204;

    // 0x180b58abd: imul rsi, rcx
    rsi = t205;

    // 0x180b58acb: add rdx, rsi
    rdx = t206;

    // 0x180b58ace: imul rdx, qword ptr [rbp - 0x60]
    rdx = v6518;

    // 0x180b58ad3: sub rsi, rdx
    rsi = t207;

    // 0x180b58ae0: add rdi, rsi
    rdi = t208;

    // 0x180b58ae3: imul rdi, qword ptr [rbp - 0x58]
    rdi = t209;

    // 0x180b58ae8: sub rsi, rdi
    rsi = t210;

    // 0x180b58af5: add r8, rsi
    r8 = t211;

    // 0x180b58af8: imul r8, qword ptr [rbp - 0x28]
    r8 = v6562;

    // 0x180b58afd: sub rsi, r8
    rsi = t212;

    // 0x180b58b0a: add r9, rsi
    r9 = t213;

    // 0x180b58b12: sub rsi, r9
    rsi = v6574;

    // 0x180b58b1f: add r10, rsi
    r10 = t214;

    // 0x180b58b26: sub rsi, r10
    rsi = v6596;

    // 0x180b58b33: add r11, rsi
    r11 = t215;

    // 0x180b58b3a: add rax, rbx
    rax = t216;

    // 0x180b58b3d: add rax, rdx
    rax = t217;

    // 0x180b58b40: add rax, rdi
    rax = t218;

    // 0x180b58b43: add rax, r8
    rax = t219;

    // 0x180b58b46: add rax, r9
    rax = v6664;

    // 0x180b58b49: add rax, r10
    rax = v6672;

    // 0x180b58b4c: add rax, r11
    rax = v6680;

    // 0x180b58b59: add rdx, rax
    rdx = t220;

    // 0x180b58b5c: add rdx, qword ptr [rbp - 0x10]
    rdx = t221;

    // 0x180b58b60: mov r12, r14
    r12 = v6381;

    // 0x180b58b6a: pop rbp
    rbp = v2057;

    // 0x1803a1865: mov rsp, r12
    rsp = v6714;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6313;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6054;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6120;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6253;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6231;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6261;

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
    rax = v6412;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v6758;

    // 0x18014a178: mov rax, rcx
    rax = v6756;

    // 0x18014a185: mov rsi, rcx
    rsi = v6756;

    // 0x18014a188: imul rsi, r11
    rsi = t222;

    // 0x18014a18c: mov rdx, rsi
    rdx = v6864;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t223;

    // 0x18014a193: mov rcx, rsi
    rcx = v6864;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t224;

    // 0x18014a19a: shr rdx, cl
    rdx = t225;

    // 0x18014a19d: xor rdx, rsi
    rdx = t226;

    // 0x18014a1a0: imul rdx, r11
    rdx = t227;

    // 0x18014a1a4: xor rdx, rax
    rdx = t228;

    // 0x18014a1b1: imul rax, rdx
    rax = t229;

    // 0x18014a1bf: xor rcx, rax
    rcx = t230;

    // 0x18014a1d1: imul rdx, rax
    rdx = t231;

    // 0x18014a1df: xor rsi, rdx
    rsi = t232;

    // 0x18014a1e2: mov r11, rcx
    r11 = v6919;

    // 0x18014a1ea: mov rax, r11
    rax = v6949;

    // 0x18014a1ed: mul r10
    rax = t233;
    rdx = t234;

    // 0x18014a1f0: div r8
    rax = t235;
    rdx = t236;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t237;
    *(uint8_t*)0x7fff001fee4e = t238;
    *(uint8_t*)0x7fff001fee4d = t239;
    *(uint8_t*)0x7fff001fee4c = t240;
    *(uint8_t*)0x7fff001fee4b = t241;
    *(uint8_t*)0x7fff001fee4a = t242;
    *(uint8_t*)0x7fff001fee49 = t243;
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
    *(uint8_t*)0x7fff001fee7f = t244;
    *(uint8_t*)0x7fff001fee7e = t245;
    *(uint8_t*)0x7fff001fee7d = t246;
    *(uint8_t*)0x7fff001fee7c = t247;
    *(uint8_t*)0x7fff001fee7b = t248;
    *(uint8_t*)0x7fff001fee7a = t249;
    *(uint8_t*)0x7fff001fee79 = t250;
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
    *(uint8_t*)0x7fff001fee27 = t251;
    *(uint8_t*)0x7fff001fee26 = t252;
    *(uint8_t*)0x7fff001fee25 = t253;
    *(uint8_t*)0x7fff001fee24 = t254;
    *(uint8_t*)0x7fff001fee23 = t255;
    *(uint8_t*)0x7fff001fee22 = t256;
    *(uint8_t*)0x7fff001fee21 = t257;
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
    *(uint8_t*)0x7fff001feebf = t258;
    *(uint8_t*)0x7fff001feebe = t259;
    *(uint8_t*)0x7fff001feebd = t260;
    *(uint8_t*)0x7fff001feebc = t261;
    *(uint8_t*)0x7fff001feebb = t262;
    *(uint8_t*)0x7fff001feeba = t263;
    *(uint8_t*)0x7fff001feeb9 = t264;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t265;
    *(uint8_t*)0x7fff001feec6 = t266;
    *(uint8_t*)0x7fff001feec5 = t267;
    *(uint8_t*)0x7fff001feec4 = t268;
    *(uint8_t*)0x7fff001feec3 = t269;
    *(uint8_t*)0x7fff001feec2 = t270;
    *(uint8_t*)0x7fff001feec1 = t271;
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
    *(uint8_t*)0x7fff001feee7 = t272;
    *(uint8_t*)0x7fff001feee6 = t273;
    *(uint8_t*)0x7fff001feee5 = t274;
    *(uint8_t*)0x7fff001feee4 = t275;
    *(uint8_t*)0x7fff001feee3 = t276;
    *(uint8_t*)0x7fff001feee2 = t277;
    *(uint8_t*)0x7fff001feee1 = t278;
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
    *(uint8_t*)0x7fff001feeff = t279;
    *(uint8_t*)0x7fff001feefe = t280;
    *(uint8_t*)0x7fff001feefd = t281;
    *(uint8_t*)0x7fff001feefc = t282;
    *(uint8_t*)0x7fff001feefb = t283;
    *(uint8_t*)0x7fff001feefa = t284;
    *(uint8_t*)0x7fff001feef9 = t285;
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
    *(uint8_t*)0x7fff001fef0f = t286;
    *(uint8_t*)0x7fff001fef0e = t287;
    *(uint8_t*)0x7fff001fef0d = t288;
    *(uint8_t*)0x7fff001fef0c = t289;
    *(uint8_t*)0x7fff001fef0b = t290;
    *(uint8_t*)0x7fff001fef0a = t291;
    *(uint8_t*)0x7fff001fef09 = t292;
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
    *(uint8_t*)0x7fff001fef37 = t293;
    *(uint8_t*)0x7fff001fef36 = t294;
    *(uint8_t*)0x7fff001fef35 = t295;
    *(uint8_t*)0x7fff001fef34 = t296;
    *(uint8_t*)0x7fff001fef33 = t297;
    *(uint8_t*)0x7fff001fef32 = t298;
    *(uint8_t*)0x7fff001fef31 = t299;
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
    *(uint8_t*)0x7fff001fef67 = t300;
    *(uint8_t*)0x7fff001fef66 = t301;
    *(uint8_t*)0x7fff001fef65 = t302;
    *(uint8_t*)0x7fff001fef64 = t303;
    *(uint8_t*)0x7fff001fef63 = t304;
    *(uint8_t*)0x7fff001fef62 = t305;
    *(uint8_t*)0x7fff001fef61 = t306;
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
    *(uint8_t*)0x7fff001fef7f = t307;
    *(uint8_t*)0x7fff001fef7e = t308;
    *(uint8_t*)0x7fff001fef7d = t309;
    *(uint8_t*)0x7fff001fef7c = t310;
    *(uint8_t*)0x7fff001fef7b = t311;
    *(uint8_t*)0x7fff001fef7a = t312;
    *(uint8_t*)0x7fff001fef79 = t313;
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
    *(uint8_t*)0x7fff001fefbf = t314;
    *(uint8_t*)0x7fff001fefbe = t315;
    *(uint8_t*)0x7fff001fefbd = t316;
    *(uint8_t*)0x7fff001fefbc = t317;
    *(uint8_t*)0x7fff001fefbb = t318;
    *(uint8_t*)0x7fff001fefba = t319;
    *(uint8_t*)0x7fff001fefb9 = t320;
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

    // 0x1803ea093: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021bf12: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021bf23: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b57e8e: push rbp
    *(uint8_t*)0x7fff001fee37 = t314;
    *(uint8_t*)0x7fff001fee36 = t315;
    *(uint8_t*)0x7fff001fee35 = t316;
    *(uint8_t*)0x7fff001fee34 = t317;
    *(uint8_t*)0x7fff001fee33 = t318;
    *(uint8_t*)0x7fff001fee32 = t319;
    *(uint8_t*)0x7fff001fee31 = t320;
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
    *(uint8_t*)0x7fff001fedf7 = t321;
    *(uint8_t*)0x7fff001fedf6 = t322;
    *(uint8_t*)0x7fff001fedf5 = t323;
    *(uint8_t*)0x7fff001fedf4 = t324;
    *(uint8_t*)0x7fff001fedf3 = t325;
    *(uint8_t*)0x7fff001fedf2 = t326;
    *(uint8_t*)0x7fff001fedf1 = t327;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x180b57ecc: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t328;
    *(uint8_t*)0x7fff001fed1e = t329;
    *(uint8_t*)0x7fff001fed1d = t330;
    *(uint8_t*)0x7fff001fed1c = t331;
    *(uint8_t*)0x7fff001fed1b = t332;
    *(uint8_t*)0x7fff001fed1a = t333;
    *(uint8_t*)0x7fff001fed19 = t334;
    *(uint64_t*)0x7fff001fed18 = v2820;

    // 0x180b57edf: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf03547ccc83091c8;

    // 0x180b57ee6: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2864;

    // 0x180b57ef7: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe051e16b88177b2;

    // 0x180b57efe: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2894;

    // 0x180b57f07: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t335;
    *(uint8_t*)0x7fff001fedfe = t336;
    *(uint8_t*)0x7fff001fedfd = t337;
    *(uint8_t*)0x7fff001fedfc = t338;
    *(uint8_t*)0x7fff001fedfb = t339;
    *(uint8_t*)0x7fff001fedfa = t340;
    *(uint8_t*)0x7fff001fedf9 = t341;
    *(uint64_t*)0x7fff001fedf8 = v2907;

    // 0x180b57f15: cmp r10, rax
    *(bytes<0>*)<sym> = 0xe051e16b88177b1;

    // 0x180b57f1b: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180b57f31: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t342;
    *(uint8_t*)0x7fff001fedee = t343;
    *(uint8_t*)0x7fff001feded = t344;
    *(uint8_t*)0x7fff001fedec = t345;
    *(uint8_t*)0x7fff001fedeb = t346;
    *(uint8_t*)0x7fff001fedea = t347;
    *(uint8_t*)0x7fff001fede9 = t348;
    *(uint64_t*)0x7fff001fede8 = v2949;

    // 0x180b57f45: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t349;
    *(uint8_t*)0x7fff001fee1e = t350;
    *(uint8_t*)0x7fff001fee1d = t351;
    *(uint8_t*)0x7fff001fee1c = t352;
    *(uint8_t*)0x7fff001fee1b = t353;
    *(uint8_t*)0x7fff001fee1a = t354;
    *(uint8_t*)0x7fff001fee19 = t355;
    *(uint64_t*)0x7fff001fee18 = v2964;

    // 0x180b57f51: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t356;
    *(uint8_t*)0x7fff001fed3e = t357;
    *(uint8_t*)0x7fff001fed3d = t358;
    *(uint8_t*)0x7fff001fed3c = t359;
    *(uint8_t*)0x7fff001fed3b = t360;
    *(uint8_t*)0x7fff001fed3a = t361;
    *(uint8_t*)0x7fff001fed39 = t362;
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
    *(uint8_t*)0x7fff001fed4f = t363;
    *(uint8_t*)0x7fff001fed4e = t364;
    *(uint8_t*)0x7fff001fed4d = t365;
    *(uint8_t*)0x7fff001fed4c = t366;
    *(uint8_t*)0x7fff001fed4b = t367;
    *(uint8_t*)0x7fff001fed4a = t368;
    *(uint8_t*)0x7fff001fed49 = t369;
    *(uint64_t*)0x7fff001fed48 = v3003;

    // 0x180b57f86: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t370;
    *(uint8_t*)0x7fff001fee26 = t371;
    *(uint8_t*)0x7fff001fee25 = t372;
    *(uint8_t*)0x7fff001fee24 = t373;
    *(uint8_t*)0x7fff001fee23 = t374;
    *(uint8_t*)0x7fff001fee22 = t375;
    *(uint8_t*)0x7fff001fee21 = t376;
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
    *(uint8_t*)0x7fff001fed37 = 0x88;
    *(uint8_t*)0x7fff001fed36 = 0xbf;
    *(uint8_t*)0x7fff001fed35 = 0x74;
    *(uint8_t*)0x7fff001fed34 = 0xf9;
    *(uint8_t*)0x7fff001fed33 = 0x61;
    *(uint8_t*)0x7fff001fed32 = 0x57;
    *(uint8_t*)0x7fff001fed31 = 0x5d;
    *(uint64_t*)0x7fff001fed30 = v3059;

    // 0x180b57fcf: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x3f;
    *(uint8_t*)0x7fff001fed2e = 0x8;
    *(uint8_t*)0x7fff001fed2d = 0x11;
    *(uint8_t*)0x7fff001fed2c = 0x64;
    *(uint8_t*)0x7fff001fed2b = 0xce;
    *(uint8_t*)0x7fff001fed2a = 0xc0;
    *(uint8_t*)0x7fff001fed29 = 0xa9;
    *(uint64_t*)0x7fff001fed28 = v3079;

    // 0x180b57fd9: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x3f;
    *(uint8_t*)0x7fff001fed26 = 0x8;
    *(uint8_t*)0x7fff001fed25 = 0x11;
    *(uint8_t*)0x7fff001fed24 = 0x64;
    *(uint8_t*)0x7fff001fed23 = 0xce;
    *(uint8_t*)0x7fff001fed22 = 0xc0;
    *(uint8_t*)0x7fff001fed21 = 0xa9;
    *(uint64_t*)0x7fff001fed20 = v3098;

    // 0x180b57fe4: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b58019: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0xb;
    *(uint64_t*)0x18 = v3173;

    // 0x180b58041: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7 = 0x4c;
    *(uint8_t*)0x6 = 0xb;
    *(uint8_t*)0x5 = 0xf8;
    *(uint8_t*)0x4 = 0x42;
    *(uint8_t*)0x3 = 0x13;
    *(uint8_t*)0x2 = 0x8f;
    *(uint8_t*)0x1 = 0x1d;
    *(uint64_t*)0x0 = v3217;

    // 0x180b5808f: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0xcc;
    *(uint8_t*)0x7fff001fedca = 0x21;
    *(uint8_t*)0x7fff001fedc9 = 0x58;
    *(uint64_t*)0x7fff001fedc8 = v3320;

    // 0x180b580ad: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x449865e129ef1265;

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
    *(bytes<0>*)<sym> = 0x449865e129ef1266;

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
    *(uint8_t*)0x7fff001fedbf = 0xff;
    *(uint8_t*)0x7fff001fedbe = 0xff;
    *(uint8_t*)0x7fff001fedbd = 0xff;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x5e;
    *(uint8_t*)0x7fff001fedba = 0x85;
    *(uint8_t*)0x7fff001fedb9 = 0x61;
    *(uint64_t*)0x7fff001fedb8 = v3568;

    // 0x180b58175: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0xa1;
    *(uint8_t*)0x7fff001fedc2 = 0x7a;
    *(uint8_t*)0x7fff001fedc1 = 0x9e;
    *(uint64_t*)0x7fff001fedc0 = v3589;

    // 0x180b581c7: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x8f;
    *(uint8_t*)0x7fff001fed6e = 0x22;
    *(uint8_t*)0x7fff001fed6d = 0x2a;
    *(uint8_t*)0x7fff001fed6c = 0xa1;
    *(uint8_t*)0x7fff001fed6b = 0x3b;
    *(uint8_t*)0x7fff001fed6a = 0x4a;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v3694;

    // 0x180b581dc: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3725;

    // 0x180b5820a: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t377;
    *(uint8_t*)0x7fff001fed7e = t378;
    *(uint8_t*)0x7fff001fed7d = t379;
    *(uint8_t*)0x7fff001fed7c = t380;
    *(uint8_t*)0x7fff001fed7b = t381;
    *(uint8_t*)0x7fff001fed7a = t382;
    *(uint8_t*)0x7fff001fed79 = t383;
    *(uint64_t*)0x7fff001fed78 = v3779;

    // 0x180b58301: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0xa1;
    *(uint8_t*)0x7fff001fed8a = 0x7a;
    *(uint8_t*)0x7fff001fed89 = 0x9e;
    *(uint64_t*)0x7fff001fed88 = v4059;

    // 0x180b58345: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x180320a7f = 0x0;
    *(uint8_t*)0x180320a7e = 0x0;
    *(uint8_t*)0x180320a7d = 0x0;
    *(uint8_t*)0x180320a7c = 0x0;
    *(uint8_t*)0x180320a7b = 0xcc;
    *(uint8_t*)0x180320a7a = 0x21;
    *(uint8_t*)0x180320a79 = 0x58;
    *(uint64_t*)0x180320a78 = v4136;

    // 0x180b5835f: cmp r15, rcx
    *(bytes<0>*)<sym> = t384;

    // 0x180b58392: and r15d, r8d
    *(bytes<0>*)<sym> = t385;

    // 0x180b58398: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t386;
    *(uint8_t*)0x7fff001fed66 = t387;
    *(uint8_t*)0x7fff001fed65 = t388;
    *(uint8_t*)0x7fff001fed64 = t389;
    *(uint8_t*)0x7fff001fed63 = t390;
    *(uint8_t*)0x7fff001fed62 = t391;
    *(uint8_t*)0x7fff001fed61 = t392;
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
    *(bytes<0>*)<sym> = t393;

    // 0x180b584b0: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t394;
    *(uint8_t*)0x7fff001fedde = t395;
    *(uint8_t*)0x7fff001feddd = t396;
    *(uint8_t*)0x7fff001feddc = t397;
    *(uint8_t*)0x7fff001feddb = t398;
    *(uint8_t*)0x7fff001fedda = t399;
    *(uint8_t*)0x7fff001fedd9 = t400;
    *(uint64_t*)0x7fff001fedd8 = v4567;

    // 0x180b58585: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x46;

    // 0x180b5858b: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xc5;
    *(uint8_t*)0x7fff001feda6 = 0x35;
    *(uint8_t*)0x7fff001feda5 = 0x82;
    *(uint8_t*)0x7fff001feda4 = 0xf8;
    *(uint8_t*)0x7fff001feda3 = 0x9e;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0xe8;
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
    *(uint8_t*)0x7fff001fedaf = t401;
    *(uint8_t*)0x7fff001fedae = t402;
    *(uint8_t*)0x7fff001fedad = t403;
    *(uint8_t*)0x7fff001fedac = t404;
    *(uint8_t*)0x7fff001fedab = t405;
    *(uint8_t*)0x7fff001fedaa = t406;
    *(uint8_t*)0x7fff001feda9 = t407;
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
    *(uint8_t*)0x180320a87 = 0x0;
    *(uint8_t*)0x180320a86 = 0x0;
    *(uint8_t*)0x180320a85 = 0x0;
    *(uint8_t*)0x180320a84 = 0x0;
    *(uint8_t*)0x180320a83 = 0xa1;
    *(uint8_t*)0x180320a82 = 0x7a;
    *(uint8_t*)0x180320a81 = 0x9e;
    *(uint64_t*)0x180320a80 = v5419;

    // 0x180b5879a: cmp r15, rax
    *(bytes<0>*)<sym> = t408;

    // 0x180b587b1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5478;

    // 0x180b5884a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t409;
    *(uint8_t*)0x7fff001fee26 = t410;
    *(uint8_t*)0x7fff001fee25 = t411;
    *(uint8_t*)0x7fff001fee24 = t412;
    *(uint8_t*)0x7fff001fee23 = t413;
    *(uint8_t*)0x7fff001fee22 = t414;
    *(uint8_t*)0x7fff001fee21 = t415;
    *(uint64_t*)0x7fff001fee20 = v5644;

    // 0x180b5889d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t416;
    *(uint8_t*)0x7fff001fedf6 = t417;
    *(uint8_t*)0x7fff001fedf5 = t418;
    *(uint8_t*)0x7fff001fedf4 = t419;
    *(uint8_t*)0x7fff001fedf3 = t420;
    *(uint8_t*)0x7fff001fedf2 = t421;
    *(uint8_t*)0x7fff001fedf1 = t422;
    *(uint64_t*)0x7fff001fedf0 = v5779;

    // 0x180b588a5: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5798;

    // 0x180b588d2: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t423;
    *(uint8_t*)0x7fff001fedfe = t424;
    *(uint8_t*)0x7fff001fedfd = t425;
    *(uint8_t*)0x7fff001fedfc = t426;
    *(uint8_t*)0x7fff001fedfb = t427;
    *(uint8_t*)0x7fff001fedfa = t428;
    *(uint8_t*)0x7fff001fedf9 = t429;
    *(uint64_t*)0x7fff001fedf8 = v5853;

    // 0x180b588e7: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = t430;
    *(uint8_t*)0x7fff001fedee = t431;
    *(uint8_t*)0x7fff001feded = t432;
    *(uint8_t*)0x7fff001fedec = t433;
    *(uint8_t*)0x7fff001fedeb = t434;
    *(uint8_t*)0x7fff001fedea = t435;
    *(uint8_t*)0x7fff001fede9 = t436;
    *(uint64_t*)0x7fff001fede8 = v5894;

    // 0x180b58a0c: mov qword ptr [rcx], rdi
    *(uint8_t*)0x7fff001fee47 = t437;
    *(uint8_t*)0x7fff001fee46 = t438;
    *(uint8_t*)0x7fff001fee45 = t439;
    *(uint8_t*)0x7fff001fee44 = t440;
    *(uint8_t*)0x7fff001fee43 = t441;
    *(uint8_t*)0x7fff001fee42 = t442;
    *(uint8_t*)0x7fff001fee41 = t443;
    *(uint64_t*)0x7fff001fee40 = v6300;

    // 0x180b58a13: mov qword ptr [rcx + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t444;
    *(uint8_t*)0x7fff001fee7e = t445;
    *(uint8_t*)0x7fff001fee7d = t446;
    *(uint8_t*)0x7fff001fee7c = t447;
    *(uint8_t*)0x7fff001fee7b = t448;
    *(uint8_t*)0x7fff001fee7a = t449;
    *(uint8_t*)0x7fff001fee79 = t450;
    *(uint64_t*)0x7fff001fee78 = v6313;

    // 0x180b58a17: mov qword ptr [rcx + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t451;
    *(uint8_t*)0x7fff001feebe = t452;
    *(uint8_t*)0x7fff001feebd = t453;
    *(uint8_t*)0x7fff001feebc = t454;
    *(uint8_t*)0x7fff001feebb = t455;
    *(uint8_t*)0x7fff001feeba = t456;
    *(uint8_t*)0x7fff001feeb9 = t457;
    *(uint64_t*)0x7fff001feeb8 = v6054;

    // 0x180b58a1b: mov qword ptr [rcx + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t458;
    *(uint8_t*)0x7fff001feec6 = t459;
    *(uint8_t*)0x7fff001feec5 = t460;
    *(uint8_t*)0x7fff001feec4 = t461;
    *(uint8_t*)0x7fff001feec3 = t462;
    *(uint8_t*)0x7fff001feec2 = t463;
    *(uint8_t*)0x7fff001feec1 = t464;
    *(uint64_t*)0x7fff001feec0 = v6120;

    // 0x180b58a22: mov qword ptr [rcx + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t465;
    *(uint8_t*)0x7fff001feece = t466;
    *(uint8_t*)0x7fff001feecd = t467;
    *(uint8_t*)0x7fff001feecc = t468;
    *(uint8_t*)0x7fff001feecb = t469;
    *(uint8_t*)0x7fff001feeca = t470;
    *(uint8_t*)0x7fff001feec9 = t471;
    *(uint64_t*)0x7fff001feec8 = v6253;

    // 0x180b58a29: mov qword ptr [rcx + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t472;
    *(uint8_t*)0x7fff001fef0e = t473;
    *(uint8_t*)0x7fff001fef0d = t474;
    *(uint8_t*)0x7fff001fef0c = t475;
    *(uint8_t*)0x7fff001fef0b = t476;
    *(uint8_t*)0x7fff001fef0a = t477;
    *(uint8_t*)0x7fff001fef09 = t478;
    *(uint64_t*)0x7fff001fef08 = v6231;

    // 0x180b58a30: mov qword ptr [rcx + 0xf0], r11
    *(uint8_t*)0x7fff001fef37 = t479;
    *(uint8_t*)0x7fff001fef36 = t480;
    *(uint8_t*)0x7fff001fef35 = t481;
    *(uint8_t*)0x7fff001fef34 = t482;
    *(uint8_t*)0x7fff001fef33 = t483;
    *(uint8_t*)0x7fff001fef32 = t484;
    *(uint8_t*)0x7fff001fef31 = t485;
    *(uint64_t*)0x7fff001fef30 = v6261;

    // 0x180b58a51: mov qword ptr [rcx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xa1;
    *(uint8_t*)0x7fff001fefb2 = 0x7a;
    *(uint8_t*)0x7fff001fefb1 = 0x9e;
    *(uint64_t*)0x7fff001fefb0 = v6412;

    // 0x180b58a7c: mov qword ptr [rcx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x30;
    *(uint8_t*)0x7fff001fefde = 0x88;
    *(uint8_t*)0x7fff001fefdd = 0x4d;
    *(uint8_t*)0x7fff001fefdc = 0x62;
    *(uint8_t*)0x7fff001fefdb = 0x4f;
    *(uint8_t*)0x7fff001fefda = 0x67;
    *(uint8_t*)0x7fff001fefd9 = 0x48;
    *(uint64_t*)0x7fff001fefd8 = v6452;

    // 0x180b58a97: mov qword ptr [rcx + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v6483;

    // 0x1803a1868: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1803a186d;

    // 0x1803a1875: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1803a187a;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t486;
    *(uint8_t*)0x7fff001feff6 = t487;
    *(uint8_t*)0x7fff001feff5 = t488;
    *(uint8_t*)0x7fff001feff4 = t489;
    *(uint8_t*)0x7fff001feff3 = t490;
    *(uint8_t*)0x7fff001feff2 = t491;
    *(uint8_t*)0x7fff001feff1 = t492;
    *(uint64_t*)0x7fff001feff0 = v6784;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t493;
    *(uint8_t*)0x7fff001fefee = t494;
    *(uint8_t*)0x7fff001fefed = t495;
    *(uint8_t*)0x7fff001fefec = t496;
    *(uint8_t*)0x7fff001fefeb = t497;
    *(uint8_t*)0x7fff001fefea = t498;
    *(uint8_t*)0x7fff001fefe9 = t499;
    *(uint64_t*)0x7fff001fefe8 = v6742;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t500;
    *(uint8_t*)0x7fff001fefe6 = t501;
    *(uint8_t*)0x7fff001fefe5 = t502;
    *(uint8_t*)0x7fff001fefe4 = t503;
    *(uint8_t*)0x7fff001fefe3 = t504;
    *(uint8_t*)0x7fff001fefe2 = t505;
    *(uint8_t*)0x7fff001fefe1 = t506;
    *(uint64_t*)0x7fff001fefe0 = v6776;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v6770;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t507;
```
