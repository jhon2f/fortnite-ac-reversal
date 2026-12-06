# Devirtualized pseudocode — chain bdll_1803f3f96

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f3f96` |
| seed | `0x9502519fbd3ce02c` |
| insns_emulated | `918` |
| expected_insns | `3968` |
| halt_reason | `cpu_fault=3 (disasm='cvttss2si rax, xmm0' va=0x1803ad205)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803ad205` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 782 |
| raw mem_writes | 1334 |
| stmts after lifting | 2116 |
| constant-only writes before fold | 1090 |
| constant-only writes after fold  | 1090 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 498 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x1803f49d5
   rcx = 0x1803ad1f4
   rdx = 0xd40c6efec7b7ee50
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x1803ad205
```

## CSE common sub-expressions

```
    t1 = (v3006 * v2055)
    t2 = (v3052 + v3037)
    t3 = concat(0x0, 0x0, 0x0, 0x0, v3312, v3313, v3314, v3315)
    t4 = (v3499 - v2826)
    t5 = (v3501 + v3481)
    t6 = (v3517 + v3509)
    t7 = (v3531 >> 0x26)
    t8 = (0x8 + v3205)
    t9 = (v3540 & v3542)
   t10 = zext<?>(v3559)
   t11 = (v3560 << 0x26)
   t12 = (v3544 - v2826)
   t13 = (v3575 + v3568)
   t14 = (v3583 - v3527)
   t15 = (v3599 + v3527)
   t16 = (v3710 - v3220)
   t17 = (v3720 + v3220)
   t18 = (v3747 ^ v3743)
   t19 = (v3749 * v3743)
   t20 = (v3760 >> 0x3c)
   t21 = (v3769 >> 0x20)
   t22 = (v3771 >> (zext<64>(extract<7:0>(v3762)) & 0x3f))
   t23 = (v3787 ^ v3785)
   t24 = (v3791 * v3785)
   t25 = (v3802 >> 0x3c)
   t26 = (v3811 >> 0x20)
   t27 = (v3813 >> (zext<64>(extract<7:0>(v3804)) & 0x3f))
   t28 = (v3778 ^ v3756)
   t29 = (v3827 * v3743)
   t30 = (v3820 ^ v3798)
   t31 = (v3838 * v3785)
   t32 = (v3851 ^ v3849)
   t33 = (v3853 * v3849)
   t34 = (v3864 >> 0x3c)
   t35 = (v3873 >> 0x20)
   t36 = (v3875 >> (zext<64>(extract<7:0>(v3866)) & 0x3f))
   t37 = (v3882 ^ v3860)
   t38 = (v3889 * v3849)
   t39 = (v3603 + v2803)
   t40 = (v3900 + 0xffffffffffffff08)
   t41 = -(v3603)
   t42 = (v3834 ^ v3845)
   t43 = (v4008 + v3990)
   t44 = (v3896 ^ v3845)
   t45 = concat(extract<63:8>(v3929), ((v4033 == 1) ? 0x1 : 0x0))
   t46 = (v4047 ^ v4045)
   t47 = (v4049 * v4045)
   t48 = (v4060 >> 0x3c)
   t49 = (v4069 >> 0x20)
   t50 = (v4071 >> (zext<64>(extract<7:0>(v4062)) & 0x3f))
   t51 = (v4078 ^ v4056)
   t52 = (v4085 * v4045)
   t53 = (v4092 ^ v3845)
   t54 = concat(0x0, ((v4118 == 1) ? 0x1 : 0x0))
   t55 = (v4141 ^ v4139)
   t56 = (v4143 * v4139)
   t57 = (v4154 >> 0x3c)
   t58 = (v4163 >> 0x20)
   t59 = (v4165 >> (zext<64>(extract<7:0>(v4156)) & 0x3f))
   t60 = (v4172 ^ v4150)
   t61 = (v4179 * v4139)
   t62 = (v4186 ^ v3845)
   t63 = zext<?>(v4197)
   t64 = concat(extract<63:8>(v4198), (((v4118 == 1) ? 0x1 : 0x0) & ((v4033 == 1) ? 0x1 : 0x0)))
   t65 = concat(0x0, ((v4222 == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4226)
   t67 = zext<?>(v4428)
   t68 = zext<?>(v4431)
   t69 = (v4010 * v4432)
   t70 = (v4474 - v4450)
   t71 = (v4497 + v4450)
   t72 = (v4645 - v4652)
   t73 = (v4668 + v4660)
   t74 = (v4708 ^ v4704)
   t75 = (v4710 * v4704)
   t76 = (v4721 >> 0x3c)
   t77 = (v4730 >> 0x20)
   t78 = (v4732 >> (zext<64>(extract<7:0>(v4723)) & 0x3f))
   t79 = (v4739 ^ v4717)
   t80 = (v4756 * v4704)
   t81 = (v4769 ^ v4767)
   t82 = (v4773 * v4767)
   t83 = (v4784 >> 0x3c)
   t84 = (v4793 >> 0x20)
   t85 = (v4795 >> (zext<64>(extract<7:0>(v4786)) & 0x3f))
   t86 = (v4802 ^ v4780)
   t87 = (v4809 * v4767)
   t88 = (v4763 ^ v4816)
   t89 = (v4827 ^ v4820)
   t90 = (v4838 ^ v4836)
   t91 = (v4840 * v4836)
   t92 = (v4851 >> 0x3c)
   t93 = (v4860 >> 0x20)
   t94 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t95 = (v4869 ^ v4847)
   t96 = (v4876 * v4836)
   t97 = (v4883 ^ v4816)
   t98 = (v4894 ^ v4887)
   t99 = (v4940 - v4754)
  t100 = (v4896 | v4829)
  t101 = concat(extract<63:8>(v4829), ((v4976 == 1) ? 0x1 : 0x0))
  t102 = (v4984 ^ v4980)
  t103 = (v4986 * v4980)
  t104 = (v4997 >> 0x3c)
  t105 = (v5006 >> 0x20)
  t106 = (v5008 >> (zext<64>(extract<7:0>(v4999)) & 0x3f))
  t107 = (v5015 ^ v4993)
  t108 = (v5022 * v4980)
  t109 = concat(extract<63:8>(v4829), (((v4976 == 1) ? 0x1 : 0x0) & 0x1))
  t110 = (v5029 ^ v4816)
  t111 = concat(0x0, ((v5062 == 1) ? 0x1 : 0x0))
  t112 = (v5070 ^ v5068)
  t113 = (v5072 * v5068)
  t114 = (v5083 >> 0x3c)
  t115 = (v5092 >> 0x20)
  t116 = (v5094 >> (zext<64>(extract<7:0>(v5085)) & 0x3f))
  t117 = zext<?>(v5109)
  t118 = zext<?>(v5112)
  t119 = (v5101 ^ v5079)
  t120 = (v5131 * v5068)
  t121 = (v5138 ^ v4816)
  t122 = (v5142 - v4942)
  t123 = (v5149 - v4969)
  t124 = (v5191 + v5183)
  t125 = (v5193 * v5113)
  t126 = (v5170 + v5386)
  t127 = (v5412 + v5157)
  t128 = (v5424 - v5414)
  t129 = concat(extract<63:8>(v5157), 0x0)
  t130 = (v5644 - v4942)
  t131 = (v5646 - v4969)
  t132 = (v5654 - v5386)
  t133 = (v5662 - v5447)
  t134 = (v5678 + v5670)
  t135 = (v5414 + v5697)
  t136 = (v5699 + v5447)
  t137 = (v5715 + v5707)
  t138 = zext<?>(v5864)
  t139 = concat(extract<63:8>(v5865), (((v4222 == 1) ? 0x1 : 0x0) & ((v4033 == 1) ? 0x1 : 0x0)))
  t140 = zext<?>(v5875)
  t141 = zext<?>(v5880)
  t142 = zext<?>(v5888)
  t143 = zext<?>(v5912)
  t144 = (v5808 * v5913)
  t145 = (v5913 * v5796)
  t146 = extract<127:64>((zext<?>(v5913) * 0xffffffff02bd89c0))
  t147 = (v5927 + v5920)
  t148 = (v5926 + v5789)
  t149 = (v5931 + zext<?>(v5941))
  t150 = -(v6075)
  t151 = (v6077 & v6085)
  t152 = (v6113 - v6115)
  t153 = (v5548 >> 0x26)
  t154 = (v6196 >> 0x26)
  t155 = zext<?>(v6213)
  t156 = zext<?>(v6230)
  t157 = zext<?>(v6239)
  t158 = (v6240 << 0x26)
  t159 = -(v6115)
  t160 = (v6255 + v6248)
  t161 = (v6289 + v6299)
  t162 = (v6281 - v6299)
  t163 = concat(0x0, (0x1 | ((v4033 == 0) ? 0x1 : 0x0)))
  t164 = concat(0xd278c7007cb3f8, ((v4222 == 0) ? 0x1 : 0x0))
  t165 = concat(0xd278c7007cb3f8, (((v4222 == 0) ? 0x1 : 0x0) | ((v4118 == 0) ? 0x1 : 0x0)))
  t166 = concat(0xd278c7007cb3f8, ((((v4222 == 0) ? 0x1 : 0x0) | ((v4118 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4033 == 0) ? 0x1 : 0x0))))
  t167 = zext<?>(v6409)
  t168 = (v6400 * v6410)
  t169 = (v6363 - v6423)
  t170 = (v6446 + v6438)
  t171 = (v6479 + v3990)
  t172 = (v6495 * v6503)
  t173 = (v6509 + v6505)
  t174 = (v6487 * v6503)
  t175 = (v6503 * v6538)
  t176 = (v6505 - v6519)
  t177 = (v6544 + v6552)
  t178 = (v6579 + v6571)
  t179 = (v6571 - v6589)
  t180 = (v6552 + v6604)
  t181 = (v6612 * v6620)
  t182 = (v6604 - v6622)
  t183 = (v6538 + v6626)
  t184 = (v6626 - v6644)
  t185 = (v6656 + v6648)
  t186 = (v6694 | v6620)
  t187 = (v6703 * v6696)
  t188 = (v6705 + v6303)
  t189 = (v6730 - v6732)
  t190 = (v6769 * v6734)
  t191 = (v6776 + v6732)
  t192 = (v6799 - v2859)
  t193 = (v6801 + v6809)
  t194 = (v6819 + v3205)
  t195 = (v6821 - v2813)
  t196 = (v6851 - v6867)
  t197 = (v6859 + v6867)
  t198 = (v6871 * v6696)
  t199 = (v6879 + v6887)
  t200 = (v6912 - v6910)
  t201 = (v6926 - v6910)
  t202 = (v6936 + v6956)
  t203 = (v6948 - v6956)
  t204 = (v6968 * v6696)
  t205 = (v6976 + v6960)
  t206 = (v7022 | v7029)
  t207 = (v7031 * v3037)
  t208 = (v7042 - v7038)
  t209 = (v7063 | v7029)
  t210 = -(v7079)
  t211 = (v7070 * v7081)
  t212 = (v7089 + v7079)
  t213 = (v7114 + v7112)
  t214 = (v7147 * v7145)
  t215 = (v7145 - v7149)
  t216 = (v7172 + v6534)
  t217 = (v7182 - v6534)
  t218 = (v7184 + v7192)
  t219 = (v7194 + 0x85b0)
  t220 = (v7204 + v7174)
  t221 = (v6540 + v3166)
  t222 = (v7259 + v6519)
  t223 = (v7275 + v6589)
  t224 = (v7283 + v6622)
  t225 = (v7291 + v6644)
  t226 = (v7315 + v7307)
  t227 = (v7317 + v5742)
  t228 = zext<?>(v7349)
  t229 = extract<63:56>(v2059)
  t230 = extract<55:48>(v2059)
  t231 = extract<47:40>(v2059)
  t232 = extract<39:32>(v2059)
  t233 = extract<31:24>(v2059)
  t234 = extract<23:16>(v2059)
  t235 = extract<15:8>(v2059)
  t236 = extract<63:56>(v2050)
  t237 = extract<55:48>(v2050)
  t238 = extract<47:40>(v2050)
  t239 = extract<39:32>(v2050)
  t240 = extract<31:24>(v2050)
  t241 = extract<23:16>(v2050)
  t242 = extract<15:8>(v2050)
  t243 = extract<63:56>(v2056)
  t244 = extract<55:48>(v2056)
  t245 = extract<47:40>(v2056)
  t246 = extract<39:32>(v2056)
  t247 = extract<31:24>(v2056)
  t248 = extract<23:16>(v2056)
  t249 = extract<15:8>(v2056)
  t250 = extract<63:56>(v2048)
  t251 = extract<55:48>(v2048)
  t252 = extract<47:40>(v2048)
  t253 = extract<39:32>(v2048)
  t254 = extract<31:24>(v2048)
  t255 = extract<23:16>(v2048)
  t256 = extract<15:8>(v2048)
  t257 = extract<63:56>(v2049)
  t258 = extract<55:48>(v2049)
  t259 = extract<47:40>(v2049)
  t260 = extract<39:32>(v2049)
  t261 = extract<31:24>(v2049)
  t262 = extract<23:16>(v2049)
  t263 = extract<15:8>(v2049)
  t264 = extract<63:56>(v2055)
  t265 = extract<55:48>(v2055)
  t266 = extract<47:40>(v2055)
  t267 = extract<39:32>(v2055)
  t268 = extract<31:24>(v2055)
  t269 = extract<23:16>(v2055)
  t270 = extract<15:8>(v2055)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2051)
  t279 = extract<55:48>(v2051)
  t280 = extract<47:40>(v2051)
  t281 = extract<39:32>(v2051)
  t282 = extract<31:24>(v2051)
  t283 = extract<23:16>(v2051)
  t284 = extract<15:8>(v2051)
  t285 = extract<63:56>(v2247)
  t286 = extract<55:48>(v2247)
  t287 = extract<47:40>(v2247)
  t288 = extract<39:32>(v2247)
  t289 = extract<31:24>(v2247)
  t290 = extract<23:16>(v2247)
  t291 = extract<15:8>(v2247)
  t292 = extract<63:56>(v2058)
  t293 = extract<55:48>(v2058)
  t294 = extract<47:40>(v2058)
  t295 = extract<39:32>(v2058)
  t296 = extract<31:24>(v2058)
  t297 = extract<23:16>(v2058)
  t298 = extract<15:8>(v2058)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2057)
  t307 = extract<55:48>(v2057)
  t308 = extract<47:40>(v2057)
  t309 = extract<39:32>(v2057)
  t310 = extract<31:24>(v2057)
  t311 = extract<23:16>(v2057)
  t312 = extract<15:8>(v2057)
  t313 = extract<63:56>(v3037)
  t314 = extract<55:48>(v3037)
  t315 = extract<47:40>(v3037)
  t316 = extract<39:32>(v3037)
  t317 = extract<31:24>(v3037)
  t318 = extract<23:16>(v3037)
  t319 = extract<15:8>(v3037)
  t320 = extract<63:56>(v3054)
  t321 = extract<55:48>(v3054)
  t322 = extract<47:40>(v3054)
  t323 = extract<39:32>(v3054)
  t324 = extract<31:24>(v3054)
  t325 = extract<23:16>(v3054)
  t326 = extract<15:8>(v3054)
  t327 = extract<63:56>(v3088)
  t328 = extract<55:48>(v3088)
  t329 = extract<47:40>(v3088)
  t330 = extract<39:32>(v3088)
  t331 = extract<31:24>(v3088)
  t332 = extract<23:16>(v3088)
  t333 = extract<15:8>(v3088)
  t334 = extract<63:56>(v3153)
  t335 = extract<55:48>(v3153)
  t336 = extract<47:40>(v3153)
  t337 = extract<39:32>(v3153)
  t338 = extract<31:24>(v3153)
  t339 = extract<23:16>(v3153)
  t340 = extract<15:8>(v3153)
  t341 = extract<63:56>(v3179)
  t342 = extract<55:48>(v3179)
  t343 = extract<47:40>(v3179)
  t344 = extract<39:32>(v3179)
  t345 = extract<31:24>(v3179)
  t346 = extract<23:16>(v3179)
  t347 = extract<15:8>(v3179)
  t348 = extract<63:56>(v3192)
  t349 = extract<55:48>(v3192)
  t350 = extract<47:40>(v3192)
  t351 = extract<39:32>(v3192)
  t352 = extract<31:24>(v3192)
  t353 = extract<23:16>(v3192)
  t354 = extract<15:8>(v3192)
  t355 = extract<63:56>(v3207)
  t356 = extract<55:48>(v3207)
  t357 = extract<47:40>(v3207)
  t358 = extract<39:32>(v3207)
  t359 = extract<31:24>(v3207)
  t360 = extract<23:16>(v3207)
  t361 = extract<15:8>(v3207)
  t362 = extract<63:56>(v3222)
  t363 = extract<55:48>(v3222)
  t364 = extract<47:40>(v3222)
  t365 = extract<39:32>(v3222)
  t366 = extract<31:24>(v3222)
  t367 = extract<23:16>(v3222)
  t368 = extract<15:8>(v3222)
  t369 = extract<31:24>(v3062)
  t370 = extract<23:16>(v3062)
  t371 = extract<15:8>(v3062)
  t372 = extract<31:0>(v3062)
  t373 = extract<63:56>(v3205)
  t374 = extract<55:48>(v3205)
  t375 = extract<47:40>(v3205)
  t376 = extract<39:32>(v3205)
  t377 = extract<31:24>(v3205)
  t378 = extract<23:16>(v3205)
  t379 = extract<15:8>(v3205)
  t380 = (v3544 - 0x8)
  t381 = (extract<31:0>(v3533) + zext<?>(v3553))
  t382 = extract<63:56>(v3724)
  t383 = extract<55:48>(v3724)
  t384 = extract<47:40>(v3724)
  t385 = extract<39:32>(v3724)
  t386 = extract<31:24>(v3724)
  t387 = extract<23:16>(v3724)
  t388 = extract<15:8>(v3724)
  t389 = extract<63:56>(v3902)
  t390 = extract<55:48>(v3902)
  t391 = extract<47:40>(v3902)
  t392 = extract<39:32>(v3902)
  t393 = extract<31:24>(v3902)
  t394 = extract<23:16>(v3902)
  t395 = extract<15:8>(v3902)
  t396 = extract<63:56>(v3929)
  t397 = extract<55:48>(v3929)
  t398 = extract<47:40>(v3929)
  t399 = extract<39:32>(v3929)
  t400 = extract<31:24>(v3929)
  t401 = extract<23:16>(v3929)
  t402 = extract<15:8>(v3929)
  t403 = extract<63:56>(v3990)
  t404 = extract<55:48>(v3990)
  t405 = extract<47:40>(v3990)
  t406 = extract<39:32>(v3990)
  t407 = extract<31:24>(v3990)
  t408 = extract<23:16>(v3990)
  t409 = extract<15:8>(v3990)
  t410 = (v4018 - v4025)
  t411 = ((v4033 == 1) ? 0x1 : 0x0)
  t412 = (v4096 - v4103)
  t413 = extract<31:0>(v4122)
  t414 = (v4190 - v4207)
  t415 = extract<31:0>(v4224)
  t416 = ((v4222 == 1) ? 0x1 : 0x0)
  t417 = (((v4118 == 1) ? 0x1 : 0x0) & ((v4033 == 1) ? 0x1 : 0x0))
  t418 = zext<?>(v4427)
  t419 = (v4428 & v4226)
  t420 = extract<63:56>(v4432)
  t421 = extract<55:48>(v4432)
  t422 = extract<47:40>(v4432)
  t423 = extract<39:32>(v4432)
  t424 = extract<31:24>(v4431)
  t425 = extract<23:16>(v4431)
  t426 = extract<15:8>(v4431)
  t427 = (v5040 - v5047)
  t428 = (((v4976 == 1) ? 0x1 : 0x0) & 0x1)
  t429 = zext<?>(v5108)
  t430 = (extract<31:0>(v5066) & v5109)
  t431 = extract<63:56>(v5113)
  t432 = extract<55:48>(v5113)
  t433 = extract<47:40>(v5113)
  t434 = extract<39:32>(v5113)
  t435 = extract<31:24>(v5112)
  t436 = extract<23:16>(v5112)
  t437 = extract<15:8>(v5112)
  t438 = extract<63:56>(v4942)
  t439 = extract<55:48>(v4942)
  t440 = extract<47:40>(v4942)
  t441 = extract<39:32>(v4942)
  t442 = extract<31:24>(v4942)
  t443 = extract<23:16>(v4942)
  t444 = extract<15:8>(v4942)
  t445 = extract<63:56>(v4969)
  t446 = extract<55:48>(v4969)
  t447 = extract<47:40>(v4969)
  t448 = extract<39:32>(v4969)
  t449 = extract<31:24>(v4969)
  t450 = extract<23:16>(v4969)
  t451 = extract<15:8>(v4969)
  t452 = extract<63:56>(v5609)
  t453 = extract<55:48>(v5609)
  t454 = extract<47:40>(v5609)
  t455 = extract<39:32>(v5609)
  t456 = extract<31:24>(v5609)
  t457 = extract<23:16>(v5609)
  t458 = extract<15:8>(v5609)
  t459 = extract<63:56>(v5742)
  t460 = extract<55:48>(v5742)
  t461 = extract<47:40>(v5742)
  t462 = extract<39:32>(v5742)
  t463 = extract<31:24>(v5742)
  t464 = extract<23:16>(v5742)
  t465 = extract<15:8>(v5742)
  t466 = (((v4222 == 1) ? 0x1 : 0x0) & ((v4033 == 1) ? 0x1 : 0x0))
  t467 = zext<?>(v5874)
  t468 = (extract<31:0>(v5878) & v5875)
  t469 = (v5880 | 0x1)
  t470 = (v5888 | v5112)
  t471 = extract<63:56>(v5750)
  t472 = extract<55:48>(v5750)
  t473 = extract<47:40>(v5750)
  t474 = extract<39:32>(v5750)
  t475 = extract<31:24>(v5750)
  t476 = extract<23:16>(v5750)
  t477 = extract<15:8>(v5750)
  t478 = extract<63:56>(v5939)
  t479 = extract<55:48>(v5939)
  t480 = extract<47:40>(v5939)
  t481 = extract<39:32>(v5939)
  t482 = extract<31:24>(v5939)
  t483 = extract<23:16>(v5939)
  t484 = extract<15:8>(v5939)
  t485 = extract<63:56>(v5947)
  t486 = extract<55:48>(v5947)
  t487 = extract<47:40>(v5947)
  t488 = extract<39:32>(v5947)
  t489 = extract<31:24>(v5947)
  t490 = extract<23:16>(v5947)
  t491 = extract<15:8>(v5947)
  t492 = -(v6087)
  t493 = (extract<31:0>(v6189) + zext<?>(v6207))
  t494 = (v6087 - 0x1)
  t495 = ((v6213 + 0xffffffff) + zext<?>(v6224))
  t496 = (v6230 - extract<31:0>(v6198))
  t497 = extract<63:56>(v6303)
  t498 = extract<55:48>(v6303)
  t499 = extract<47:40>(v6303)
  t500 = extract<39:32>(v6303)
  t501 = extract<31:24>(v6303)
  t502 = extract<23:16>(v6303)
  t503 = extract<15:8>(v6303)
  t504 = ((((v4222 == 0) ? 0x1 : 0x0) | ((v4118 == 0) ? 0x1 : 0x0)) | (0x1 | ((v4033 == 0) ? 0x1 : 0x0)))
  t505 = zext<?>(v6408)
  t506 = extract<63:56>(v6410)
  t507 = extract<55:48>(v6410)
  t508 = extract<47:40>(v6410)
  t509 = extract<39:32>(v6410)
  t510 = extract<31:24>(v6409)
  t511 = extract<23:16>(v6409)
  t512 = extract<15:8>(v6409)
  t513 = extract<63:56>(v6423)
  t514 = extract<55:48>(v6423)
  t515 = extract<47:40>(v6423)
  t516 = extract<39:32>(v6423)
  t517 = extract<31:24>(v6423)
  t518 = extract<23:16>(v6423)
  t519 = extract<15:8>(v6423)
  t520 = extract<63:56>(v6519)
  t521 = extract<55:48>(v6519)
  t522 = extract<47:40>(v6519)
  t523 = extract<39:32>(v6519)
  t524 = extract<31:24>(v6519)
  t525 = extract<23:16>(v6519)
  t526 = extract<15:8>(v6519)
  t527 = extract<63:56>(v6589)
  t528 = extract<55:48>(v6589)
  t529 = extract<47:40>(v6589)
  t530 = extract<39:32>(v6589)
  t531 = extract<31:24>(v6589)
  t532 = extract<23:16>(v6589)
  t533 = extract<15:8>(v6589)
  t534 = extract<63:56>(v6709)
  t535 = extract<55:48>(v6709)
  t536 = extract<47:40>(v6709)
  t537 = extract<39:32>(v6709)
  t538 = extract<31:24>(v6709)
  t539 = extract<23:16>(v6709)
  t540 = extract<15:8>(v6709)
  t541 = extract<63:56>(v6780)
  t542 = extract<55:48>(v6780)
  t543 = extract<47:40>(v6780)
  t544 = extract<39:32>(v6780)
  t545 = extract<31:24>(v6780)
  t546 = extract<23:16>(v6780)
  t547 = extract<15:8>(v6780)
  t548 = extract<63:56>(v6891)
  t549 = extract<55:48>(v6891)
  t550 = extract<47:40>(v6891)
  t551 = extract<39:32>(v6891)
  t552 = extract<31:24>(v6891)
  t553 = extract<23:16>(v6891)
  t554 = extract<15:8>(v6891)
  t555 = extract<63:56>(v6980)
  t556 = extract<55:48>(v6980)
  t557 = extract<47:40>(v6980)
  t558 = extract<39:32>(v6980)
  t559 = extract<31:24>(v6980)
  t560 = extract<23:16>(v6980)
  t561 = extract<15:8>(v6980)
  t562 = extract<63:56>(v7044)
  t563 = extract<55:48>(v7044)
  t564 = extract<47:40>(v7044)
  t565 = extract<39:32>(v7044)
  t566 = extract<31:24>(v7044)
  t567 = extract<23:16>(v7044)
  t568 = extract<15:8>(v7044)
  t569 = extract<63:56>(v7093)
  t570 = extract<55:48>(v7093)
  t571 = extract<47:40>(v7093)
  t572 = extract<39:32>(v7093)
  t573 = extract<31:24>(v7093)
  t574 = extract<23:16>(v7093)
  t575 = extract<15:8>(v7093)
  t576 = extract<63:56>(v7126)
  t577 = extract<55:48>(v7126)
  t578 = extract<47:40>(v7126)
  t579 = extract<39:32>(v7126)
  t580 = extract<31:24>(v7126)
  t581 = extract<23:16>(v7126)
  t582 = extract<15:8>(v7126)
  t583 = extract<63:56>(v7153)
  t584 = extract<55:48>(v7153)
  t585 = extract<47:40>(v7153)
  t586 = extract<39:32>(v7153)
  t587 = extract<31:24>(v7153)
  t588 = extract<23:16>(v7153)
  t589 = extract<15:8>(v7153)
  t590 = extract<63:56>(v7208)
  t591 = extract<55:48>(v7208)
  t592 = extract<47:40>(v7208)
  t593 = extract<39:32>(v7208)
  t594 = extract<31:24>(v7208)
  t595 = extract<23:16>(v7208)
  t596 = extract<15:8>(v7208)
  t597 = concat(v7162, v7163, v7164, v7165, v7166, v7167, v7168, v7169, v7135, v7136, v7137, v7138, v7139, v7140, v7141, v7142)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180bd1540: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180536fb1: mov rbp, rsp
    rbp = v2791;

    // 0x180536fbb: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x180536fc3: mov r15, qword ptr [r12 + 0x1a8]
    r15 = v2752;

    // 0x180536fdf: mov rdx, rax
    rdx = v2826;

    // 0x180536ffc: mov rdi, rsi
    rdi = v2859;

    // 0x180537019: mov r9, rsi
    r9 = v2897;

    // 0x180537048: mov r13, rsi
    r13 = v2948;

    // 0x180537065: or rsi, rbx
    rsi = v2929;

    // 0x18053706c: imul rsi, rcx
    rsi = v2989;

    // 0x180537097: mov r11, rcx
    r11 = v3016;

    // 0x1805370a1: imul r8, qword ptr [r12 + 0xa0]
    r8 = t1;

    // 0x1805370b9: add rcx, r8
    rcx = t2;

    // 0x1805370bc: mov rdi, rcx
    rdi = v3054;

    // 0x1805370c6: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1805370d1: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x180537104: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x180537110: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18053711c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180537128: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180537137: mov r14, qword ptr [r12 + 0xb8]
    r14 = v2054;

    // 0x18053713f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x18053714e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180537156: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180537165: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x1805371c2: mov rdi, rdx
    rdi = v2830;

    // 0x1805371e9: mov rdi, r9
    rdi = v2899;

    // 0x1805371ec: or rdi, r12
    rdi = v3364;

    // 0x1805371ef: imul r8, rdi
    r8 = v3339;

    // 0x180537203: mov r9, qword ptr [r8 + rsi]
    r9 = t3;

    // 0x18053722b: imul r8, rdi
    r8 = v3429;

    // 0x180537254: mov rdi, r14
    rdi = v3205;

    // 0x180537257: sub rdi, rax
    rdi = t4;

    // 0x18053725a: add rdi, rdx
    rdi = t5;

    // 0x180537267: add rdx, rdi
    rdx = t6;

    // 0x18053726a: imul rdx, r13
    rdx = v3519;

    // 0x18053726e: mov rdi, r14
    rdi = v3205;

    // 0x180537271: shr rdi, 0x26
    rdi = t7;

    // 0x180537275: lea rsi, [r14 + 8]
    rsi = t8;

    // 0x180537283: and rsi, r8
    rsi = t9;

    // 0x18053728a: adc edi, 0
    rdi = t10;

    // 0x18053728d: shl rdi, 0x26
    rdi = t11;

    // 0x180537291: sub rsi, rax
    rsi = t12;

    // 0x180537294: add rsi, rdi
    rsi = t13;

    // 0x180537297: sub rsi, rdx
    rsi = t14;

    // 0x18053729a: imul rsi, rbx
    rsi = v3591;

    // 0x18053729e: add rsi, rdx
    rsi = t15;

    // 0x1805372a1: mov rdx, r10
    rdx = v2813;

    // 0x1805372d4: imul rdi, r13
    rdi = v3640;

    // 0x1805372ec: imul r14, rbx
    r14 = v3679;

    // 0x1805372f3: mov rax, r9
    rax = v3397;

    // 0x1805372f6: sub rax, rcx
    rax = t16;

    // 0x1805372f9: imul rax, rbx
    rax = v3712;

    // 0x1805372fd: add rax, rcx
    rax = t17;

    // 0x18053730e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3222;

    // 0x180537315: mov rdi, rdx
    rdi = v3745;

    // 0x180537318: xor rdi, rax
    rdi = t18;

    // 0x18053731b: imul rdi, rax
    rdi = t19;

    // 0x18053731f: mov rcx, rdi
    rcx = v3756;

    // 0x180537322: shr rcx, 0x3c
    rcx = t20;

    // 0x180537326: mov r11, rdi
    r11 = v3756;

    // 0x180537329: shr r11, 0x20
    r11 = t21;

    // 0x18053732d: shr r11, cl
    r11 = t22;

    // 0x18053733a: mov r9, rdx
    r9 = v3745;

    // 0x18053733d: mov r10, rdx
    r10 = v3745;

    // 0x180537340: xor r9, r8
    r9 = t23;

    // 0x180537343: imul r9, r8
    r9 = t24;

    // 0x180537347: mov rcx, r9
    rcx = v3798;

    // 0x18053734a: shr rcx, 0x3c
    rcx = t25;

    // 0x18053734e: mov rdx, r9
    rdx = v3798;

    // 0x180537351: shr rdx, 0x20
    rdx = t26;

    // 0x180537355: shr rdx, cl
    rdx = t27;

    // 0x180537358: xor r11, rdi
    r11 = t28;

    // 0x18053735b: imul r11, rax
    r11 = t29;

    // 0x18053735f: xor rdx, r9
    rdx = t30;

    // 0x180537362: imul rdx, r8
    rdx = t31;

    // 0x180537370: mov rdi, r10
    rdi = v3789;

    // 0x180537373: xor rdi, rax
    rdi = t32;

    // 0x180537376: imul rdi, rax
    rdi = t33;

    // 0x18053737a: mov rcx, rdi
    rcx = v3860;

    // 0x18053737d: shr rcx, 0x3c
    rcx = t34;

    // 0x180537381: mov r8, rdi
    r8 = v3860;

    // 0x180537384: shr r8, 0x20
    r8 = t35;

    // 0x180537388: shr r8, cl
    r8 = t36;

    // 0x18053738b: xor r8, rdi
    r8 = t37;

    // 0x18053738e: imul r8, rax
    r8 = t38;

    // 0x180537392: lea rax, [rsi + rbp]
    rax = t39;

    // 0x180537396: add rax, -0xf8
    rax = t40;

    // 0x1805373a0: neg rsi
    rsi = t41;

    // 0x1805373a3: imul rsi, r12
    rsi = v3921;

    // 0x1805373c0: imul r14, r12
    r14 = v3965;

    // 0x1805373cb: mov r14, r12
    r14 = v3364;

    // 0x1805373ce: xor r11, rdx
    r11 = t42;

    // 0x1805373df: add rax, r11
    rax = t43;

    // 0x1805373e2: xor r8, rdx
    r8 = t44;

    // 0x1805373f6: sete sil
    rsi = t45;

    // 0x180537408: mov r8, r10
    r8 = v3789;

    // 0x18053740b: xor r8, rdi
    r8 = t46;

    // 0x18053740e: imul r8, rdi
    r8 = t47;

    // 0x180537412: mov rcx, r8
    rcx = v4056;

    // 0x180537415: shr rcx, 0x3c
    rcx = t48;

    // 0x180537419: mov r9, r8
    r9 = v4056;

    // 0x18053741c: shr r9, 0x20
    r9 = t49;

    // 0x180537420: shr r9, cl
    r9 = t50;

    // 0x180537423: xor r9, r8
    r9 = t51;

    // 0x180537426: imul r9, rdi
    r9 = t52;

    // 0x18053742a: xor r9, rdx
    r9 = t53;

    // 0x18053743c: sete dil
    rdi = t54;

    // 0x180537440: mov r11, rdi
    r11 = v4120;

    // 0x180537458: mov r8, r10
    r8 = v3789;

    // 0x18053745b: xor r8, rdi
    r8 = t55;

    // 0x18053745e: imul r8, rdi
    r8 = t56;

    // 0x180537462: mov rcx, r8
    rcx = v4150;

    // 0x180537465: shr rcx, 0x3c
    rcx = t57;

    // 0x180537469: mov r9, r8
    r9 = v4150;

    // 0x18053746c: shr r9, 0x20
    r9 = t58;

    // 0x180537470: shr r9, cl
    r9 = t59;

    // 0x180537473: xor r9, r8
    r9 = t60;

    // 0x180537476: imul r9, rdi
    r9 = t61;

    // 0x18053747a: xor r9, rdx
    r9 = t62;

    // 0x18053747d: mov ebx, r11d
    rbx = t63;

    // 0x180537480: and bl, sil
    rbx = t64;

    // 0x180537492: sete dl
    rdx = t65;

    // 0x180537495: mov r11d, edx
    r11 = t66;

    // 0x1805374ac: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3235;

    // 0x1805374b3: mov r8, r12
    r8 = v4242;

    // 0x1805374b6: xor r8, rdi
    r8 = v4240;

    // 0x1805374bd: mov rcx, r8
    rcx = v4253;

    // 0x1805374c4: mov rdx, r8
    rdx = v4253;

    // 0x1805374cb: shr rdx, cl
    rdx = v4268;

    // 0x1805374df: mov r8, r12
    r8 = v4242;

    // 0x1805374e2: xor r8, rdi
    r8 = v4293;

    // 0x1805374e9: mov rcx, r8
    rcx = v4304;

    // 0x1805374f0: mov r9, r8
    r9 = v4304;

    // 0x18053751b: mov r9, r12
    r9 = v4242;

    // 0x18053751e: xor r9, rdi
    r9 = v4360;

    // 0x180537525: mov rcx, r9
    rcx = v4371;

    // 0x18053752c: mov r10, r9
    r10 = v4371;

    // 0x18053754d: movzx edi, bl
    rdi = t67;

    // 0x180537550: and edi, r11d
    rdi = t68;

    // 0x18053755a: imul rax, rdi
    rax = t69;

    // 0x180537575: sub rdi, rax
    rdi = t70;

    // 0x180537583: imul rdi, r9
    rdi = v4476;

    // 0x180537597: mov r9, r12
    r9 = v4242;

    // 0x18053759a: xor r9, r8
    r9 = v4510;

    // 0x1805375a1: mov rcx, r9
    rcx = v4521;

    // 0x1805375a8: mov r10, r9
    r10 = v4521;

    // 0x1805375dd: mov r9, r12
    r9 = v4242;

    // 0x1805375e0: xor r9, r8
    r9 = v4594;

    // 0x1805375e7: mov rcx, r9
    rcx = v4605;

    // 0x1805375ee: mov r10, r9
    r10 = v4605;

    // 0x180537602: add rdi, rax
    rdi = t71;

    // 0x180537605: sub r10, rdi
    r10 = t72;

    // 0x180537612: add rcx, r10
    rcx = t73;

    // 0x180537626: mov r10, rcx
    r10 = v4698;

    // 0x180537633: mov r9, qword ptr [rbp - 0x90]
    r9 = v3397;

    // 0x18053763a: mov rdx, r9
    rdx = v4706;

    // 0x18053763d: xor rdx, rax
    rdx = t74;

    // 0x180537640: imul rdx, rax
    rdx = t75;

    // 0x180537644: mov rcx, rdx
    rcx = v4717;

    // 0x180537647: shr rcx, 0x3c
    rcx = t76;

    // 0x18053764b: mov r8, rdx
    r8 = v4717;

    // 0x18053764e: shr r8, 0x20
    r8 = t77;

    // 0x180537652: shr r8, cl
    r8 = t78;

    // 0x180537655: add r10, rdi
    r10 = v4652;

    // 0x180537658: mov r11, r10
    r11 = v4746;

    // 0x18053765b: xor r8, rdx
    r8 = t79;

    // 0x18053765e: imul r8, rax
    r8 = t80;

    // 0x18053766c: mov rdi, r9
    rdi = v4706;

    // 0x18053766f: mov r10, r9
    r10 = v4706;

    // 0x180537672: xor rdi, rdx
    rdi = t81;

    // 0x180537675: imul rdi, rdx
    rdi = t82;

    // 0x180537679: mov rcx, rdi
    rcx = v4780;

    // 0x18053767c: shr rcx, 0x3c
    rcx = t83;

    // 0x180537680: mov rax, rdi
    rax = v4780;

    // 0x180537683: shr rax, 0x20
    rax = t84;

    // 0x180537687: shr rax, cl
    rax = t85;

    // 0x18053768a: xor rax, rdi
    rax = t86;

    // 0x18053768d: imul rax, rdx
    rax = t87;

    // 0x180537691: xor r8, rax
    r8 = t88;

    // 0x18053769e: xor rdx, r8
    rdx = t89;

    // 0x1805376ab: mov r8, r9
    r8 = v4706;

    // 0x1805376ae: xor r8, rdi
    r8 = t90;

    // 0x1805376b1: imul r8, rdi
    r8 = t91;

    // 0x1805376b5: mov rcx, r8
    rcx = v4847;

    // 0x1805376b8: shr rcx, 0x3c
    rcx = t92;

    // 0x1805376bc: mov r9, r8
    r9 = v4847;

    // 0x1805376bf: shr r9, 0x20
    r9 = t93;

    // 0x1805376c3: shr r9, cl
    r9 = t94;

    // 0x1805376c6: xor r9, r8
    r9 = t95;

    // 0x1805376c9: imul r9, rdi
    r9 = t96;

    // 0x1805376cd: xor r9, rax
    r9 = t97;

    // 0x1805376da: xor rcx, r9
    rcx = t98;

    // 0x1805376e9: mov r13, r15
    r13 = v2815;

    // 0x1805376f3: mov r8, qword ptr [rbp - 0x10]
    r8 = v2929;

    // 0x180537704: mov r15, r11
    r15 = v4754;

    // 0x180537707: sub r9, r11
    r9 = t99;

    // 0x180537714: imul r9, rdi
    r9 = v4944;

    // 0x180537718: mov rbx, r9
    rbx = v4965;

    // 0x18053771b: or rcx, rdx
    rcx = t100;

    // 0x18053771e: sete dl
    rdx = t101;

    // 0x18053772b: mov r11, r10
    r11 = v4771;

    // 0x18053772e: mov r9, r10
    r9 = v4771;

    // 0x180537731: xor r9, rdi
    r9 = t102;

    // 0x180537734: imul r9, rdi
    r9 = t103;

    // 0x180537738: mov rcx, r9
    rcx = v4993;

    // 0x18053773b: shr rcx, 0x3c
    rcx = t104;

    // 0x18053773f: mov r10, r9
    r10 = v4993;

    // 0x180537742: shr r10, 0x20
    r10 = t105;

    // 0x180537746: shr r10, cl
    r10 = t106;

    // 0x180537749: xor r10, r9
    r10 = t107;

    // 0x18053774c: imul r10, rdi
    r10 = t108;

    // 0x180537750: and dl, r8b
    rdx = t109;

    // 0x180537753: xor r10, rax
    r10 = t110;

    // 0x180537765: sete dil
    rdi = t111;

    // 0x180537769: mov r8, rdi
    r8 = v5064;

    // 0x180537776: mov r9, r11
    r9 = v4982;

    // 0x180537779: xor r9, rdi
    r9 = t112;

    // 0x18053777c: imul r9, rdi
    r9 = t113;

    // 0x180537780: mov rcx, r9
    rcx = v5079;

    // 0x180537783: shr rcx, 0x3c
    rcx = t114;

    // 0x180537787: mov r10, r9
    r10 = v5079;

    // 0x18053778a: shr r10, 0x20
    r10 = t115;

    // 0x18053778e: shr r10, cl
    r10 = t116;

    // 0x180537791: movzx ecx, dl
    rcx = t117;

    // 0x180537794: and r8d, ecx
    r8 = t118;

    // 0x18053779b: xor r10, r9
    r10 = t119;

    // 0x18053779e: imul r10, rdi
    r10 = t120;

    // 0x1805377a2: xor r10, rax
    r10 = t121;

    // 0x1805377a5: sub r10, r15
    r10 = t122;

    // 0x1805377a8: mov r8, r15
    r8 = v4942;

    // 0x1805377b2: mov rdi, rbx
    rdi = v4969;

    // 0x1805377bc: sub r10, rbx
    r10 = t123;

    // 0x1805377c9: add r11, r10
    r11 = t124;

    // 0x1805377d6: mov r9, r12
    r9 = v4242;

    // 0x1805377d9: xor r9, rax
    r9 = v5201;

    // 0x1805377e0: mov rcx, r9
    rcx = v5212;

    // 0x1805377e7: mov rdx, r9
    rdx = v5212;

    // 0x1805377fb: mov rbx, r12
    rbx = v4242;

    // 0x1805377fe: xor rbx, r10
    rbx = v5241;

    // 0x180537805: mov rcx, rbx
    rcx = v5252;

    // 0x18053780c: mov r15, rbx
    r15 = v5252;

    // 0x18053783e: mov r10, r12
    r10 = v4242;

    // 0x180537841: xor r10, r9
    r10 = v5319;

    // 0x180537848: mov rcx, r10
    rcx = v5330;

    // 0x18053784f: mov rbx, r10
    rbx = v5330;

    // 0x180537870: imul r11, qword ptr [rbp - 0x20]
    r11 = t125;

    // 0x180537878: mov rsi, r14
    rsi = v3988;

    // 0x180537885: lea r15, [rdi + r11]
    r15 = t126;

    // 0x180537889: add r15, r8
    r15 = t127;

    // 0x180537896: mov r9, r10
    r9 = v5422;

    // 0x180537899: sub r9, r15
    r9 = t128;

    // 0x1805378a6: imul r9, rdi
    r9 = v5426;

    // 0x1805378ad: sete r8b
    r8 = t129;

    // 0x1805378bb: mov r14, r12
    r14 = v4242;

    // 0x1805378be: mov rax, r12
    rax = v4242;

    // 0x1805378c1: xor rax, rbx
    rax = v5460;

    // 0x1805378c8: mov rcx, rax
    rcx = v5473;

    // 0x1805378cf: mov r12, rax
    r12 = v5473;

    // 0x1805378e0: and r8b, sil
    r8 = t129;

    // 0x1805378ff: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3460;

    // 0x180537903: mov rsi, qword ptr [rax + rcx]
    rsi = t3;

    // 0x180537915: mov r12, r14
    r12 = v5462;

    // 0x180537918: xor r12, rax
    r12 = v5552;

    // 0x18053791f: mov rcx, r12
    rcx = v5563;

    // 0x180537926: mov rbx, r12
    rbx = v5563;

    // 0x180537930: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3902;

    // 0x180537934: mov r13, qword ptr [rbp - 0x138]
    r13 = v3929;

    // 0x18053793b: mov rcx, qword ptr [r13 + rcx]
    rcx = t3;

    // 0x180537944: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3724;

    // 0x180537948: mov r13, qword ptr [rbp - 0x28]
    r13 = v3946;

    // 0x18053794c: mov r14, qword ptr [rbp - 0x130]
    r14 = v3973;

    // 0x180537961: mov rax, rbx
    rax = v5637;

    // 0x180537964: sub rax, qword ptr [rbp - 0x100]
    rax = t130;

    // 0x18053796b: sub rax, qword ptr [rbp - 0x108]
    rax = t131;

    // 0x180537972: sub rax, r11
    rax = t132;

    // 0x180537975: sub rax, r9
    rax = t133;

    // 0x180537982: add rcx, rax
    rcx = t134;

    // 0x18053798b: mov r8, qword ptr [rbp - 0x98]
    r8 = v3075;

    // 0x180537992: add r15, r8
    r15 = t135;

    // 0x180537995: add r15, r9
    r15 = t136;

    // 0x1805379a2: add rax, r15
    rax = t137;

    // 0x1805379a9: mov r12, rdi
    r12 = v5690;

    // 0x1805379b0: add rax, rcx
    rax = v5717;

    // 0x1805379b3: mov r13, rax
    r13 = v5742;

    // 0x1805379c4: mov r14, qword ptr [rbp - 0x158]
    r14 = v3114;

    // 0x1805379ce: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3285;

    // 0x1805379dc: or rcx, rax
    rcx = v5776;

    // 0x1805379e2: mov r9, qword ptr [rbp - 0x48]
    r9 = v3101;

    // 0x1805379e6: mov rdi, r9
    rdi = v5804;

    // 0x1805379ec: mov rax, qword ptr [rbp - 0x118]
    rax = v2815;

    // 0x180537a00: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2950;

    // 0x180537a13: mov eax, dword ptr [rbp - 0x9c]
    rax = t138;

    // 0x180537a19: and al, byte ptr [rbp - 2]
    rax = t139;

    // 0x180537a1c: movzx edx, al
    rdx = t140;

    // 0x180537a1f: mov rax, qword ptr [rbp - 0x140]
    rax = v4120;

    // 0x180537a26: and eax, edx
    rax = t141;

    // 0x180537a28: or eax, r15d
    rax = t142;

    // 0x180537a2b: or eax, r12d
    rax = t142;

    // 0x180537a2e: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4680;

    // 0x180537a35: or eax, r12d
    rax = t142;

    // 0x180537a38: or eax, dword ptr [rbp - 0x20]
    rax = t143;

    // 0x180537a3b: imul rdi, rax
    rdi = t144;

    // 0x180537a3f: mov r15, rax
    r15 = v5913;

    // 0x180537a42: mul r14
    rax = t145;
    rdx = t146;

    // 0x180537a45: add rdx, rdi
    rdx = t147;

    // 0x180537a48: add rax, rcx
    rax = t148;

    // 0x180537a4b: adc rdx, r9
    rdx = t149;

    // 0x180537a4e: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x180537a60: mov r9, qword ptr [rbp - 0x58]
    r9 = v3298;

    // 0x180537a64: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3140;

    // 0x180537a68: sub rdx, r9
    rdx = v5992;

    // 0x180537a6b: mov rax, qword ptr [rbp - 0x78]
    rax = v3127;

    // 0x180537a6f: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3259;

    // 0x180537a73: sbb rax, rdi
    rax = v6002;

    // 0x180537a7a: mov rcx, rax
    rcx = v6014;

    // 0x180537a7d: mov rax, r15
    rax = v5924;

    // 0x180537a83: add rdx, rcx
    rdx = v6018;

    // 0x180537a86: add rax, r9
    rax = v5990;

    // 0x180537a94: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3397;

    // 0x180537a9b: mov rdx, rcx
    rdx = v6073;

    // 0x180537a9e: neg rdx
    rdx = t150;

    // 0x180537aab: and rdx, rdi
    rdx = t151;

    // 0x180537aae: mov rax, rsi
    rax = v5548;

    // 0x180537ab4: mov r13, rcx
    r13 = v6073;

    // 0x180537aba: mov r14, qword ptr [rbp - 0x88]
    r14 = v3153;

    // 0x180537ac1: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3205;

    // 0x180537ac8: sub r14, r15
    r14 = t152;

    // 0x180537add: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2969;

    // 0x180537ae4: or rdi, rcx
    rdi = v6138;

    // 0x180537ae7: or rdi, r12
    rdi = v5903;

    // 0x180537aee: mov rcx, rdi
    rcx = v6165;

    // 0x180537af5: shr rsi, 0x26
    rsi = t153;

    // 0x180537af9: mov rdi, r13
    rdi = v6104;

    // 0x180537afc: shr rdi, 0x26
    rdi = t154;

    // 0x180537b03: adc esi, 0
    rsi = t155;

    // 0x180537b0a: adc esi, -1
    rsi = t156;

    // 0x180537b0d: sub esi, edi
    rsi = t157;

    // 0x180537b0f: shl rsi, 0x26
    rsi = t158;

    // 0x180537b13: sub rax, r15
    rax = t159;

    // 0x180537b16: add rax, rsi
    rax = t160;

    // 0x180537b19: sub rax, rcx
    rax = v6263;

    // 0x180537b1c: mov rdi, r14
    rdi = v6117;

    // 0x180537b1f: sub rdi, rcx
    rdi = v6279;

    // 0x180537b22: add rcx, r15
    rcx = v6115;

    // 0x180537b25: mov r14, qword ptr [rbp - 0x128]
    r14 = v4952;

    // 0x180537b2c: imul rax, r14
    rax = v6271;

    // 0x180537b30: add rcx, rax
    rcx = t161;

    // 0x180537b37: sub rdi, rax
    rdi = t162;

    // 0x180537b3a: mov rcx, r8
    rcx = v5697;

    // 0x180537b44: mov rax, rcx
    rax = v6332;

    // 0x180537b47: mov r8, rcx
    r8 = v6332;

    // 0x180537b57: mov r13, qword ptr [rbp - 0xb0]
    r13 = v5434;

    // 0x180537b61: or cl, byte ptr [rbp - 0x70]
    rcx = t163;

    // 0x180537b64: mov bl, byte ptr [rbp - 0x40]
    rbx = t164;

    // 0x180537b67: or bl, byte ptr [rbp - 0x50]
    rbx = t165;

    // 0x180537b6a: or bl, cl
    rbx = t166;

    // 0x180537b72: movzx ecx, bl
    rcx = t167;

    // 0x180537b79: imul r9, rcx
    r9 = t168;

    // 0x180537b81: sub rax, r9
    rax = t169;

    // 0x180537b8e: add rcx, rax
    rcx = t170;

    // 0x180537b91: mov r9, rcx
    r9 = v6448;

    // 0x180537ba9: add rbx, qword ptr [rbp - 0x80]
    rbx = t171;

    // 0x180537bb4: mov r8, qword ptr [rbp - 0x150]
    r8 = v4432;

    // 0x180537bbb: imul r10, r8
    r10 = t172;

    // 0x180537bc9: add rax, r10
    rax = t173;

    // 0x180537bcc: imul rax, qword ptr [rbp - 0x148]
    rax = v6511;

    // 0x180537bd8: imul rbx, r8
    rbx = t174;

    // 0x180537be6: imul r8, r15
    r8 = t175;

    // 0x180537bea: sub r10, rax
    r10 = t176;

    // 0x180537bf7: lea rax, [r10 + r11]
    rax = t177;

    // 0x180537c03: sub r10, rax
    r10 = v6544;

    // 0x180537c10: add rax, r10
    rax = t178;

    // 0x180537c13: imul rax, r14
    rax = v6581;

    // 0x180537c1b: sub r10, rax
    r10 = t179;

    // 0x180537c1e: add r11, r10
    r11 = t180;

    // 0x180537c21: mov rax, qword ptr [rbp - 0x20]
    rax = v5113;

    // 0x180537c25: imul r11, rax
    r11 = t181;

    // 0x180537c29: sub r10, r11
    r10 = t182;

    // 0x180537c2c: add r15, r10
    r15 = t183;

    // 0x180537c2f: mov rcx, r13
    rcx = v6371;

    // 0x180537c32: imul r15, r13
    r15 = v6634;

    // 0x180537c36: sub r10, r15
    r10 = t184;

    // 0x180537c43: add r13, r10
    r13 = t185;

    // 0x180537c46: mov r10, qword ptr [rbp - 0x28]
    r10 = v5690;

    // 0x180537c52: imul r13, r10
    r13 = 0x0;

    // 0x180537c56: or r10, rcx
    r10 = v6642;

    // 0x180537c59: mov rsi, r10
    rsi = v6687;

    // 0x180537c5c: or rsi, rax
    rsi = t186;

    // 0x180537c5f: mov rax, rdi
    rax = v6322;

    // 0x180537c62: imul rax, rsi
    rax = t187;

    // 0x180537c66: add rax, qword ptr [rbp - 0x68]
    rax = t188;

    // 0x180537c6a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v2673;

    // 0x180537c75: mov rax, qword ptr [rbp - 0x168]
    rax = v3179;

    // 0x180537c7c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5596;

    // 0x180537c80: sub rax, rcx
    rax = t189;

    // 0x180537c83: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6125;

    // 0x180537c94: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6165;

    // 0x180537c9f: or r12, rsi
    r12 = v6696;

    // 0x180537ca2: imul r12, rax
    r12 = t190;

    // 0x180537ca6: add r12, rcx
    r12 = t191;

    // 0x180537cad: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3192;

    // 0x180537cb4: sub rcx, qword ptr [rbp - 0x188]
    rcx = t192;

    // 0x180537cc5: add rcx, rax
    rcx = t193;

    // 0x180537cc8: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2840;

    // 0x180537ccf: add rax, qword ptr [rbp - 0xd0]
    rax = t194;

    // 0x180537cd6: sub rax, qword ptr [rbp - 0x160]
    rax = t195;

    // 0x180537cdd: mov r12, rdx
    r12 = v6753;

    // 0x180537ce4: sub rax, r12
    rax = v6829;

    // 0x180537ce7: sub rcx, r12
    rcx = v6811;

    // 0x180537cea: add r12, qword ptr [rbp - 0x170]
    r12 = v3016;

    // 0x180537cf1: imul rax, r14
    rax = v6843;

    // 0x180537cf5: sub rcx, rax
    rcx = t196;

    // 0x180537cf8: add r12, rax
    r12 = t197;

    // 0x180537cfb: imul rcx, rsi
    rcx = t198;

    // 0x180537cff: add r12, rcx
    r12 = t199;

    // 0x180537d09: mov rax, qword ptr [rbp - 0x198]
    rax = v3088;

    // 0x180537d10: mov rdi, qword ptr [rbp - 0x180]
    rdi = v3207;

    // 0x180537d17: sub rdi, rax
    rdi = t200;

    // 0x180537d1e: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3222;

    // 0x180537d25: sub rcx, rax
    rcx = t201;

    // 0x180537d28: lea r12, [rdx + rax]
    r12 = v6910;

    // 0x180537d2c: sub rcx, rdx
    rcx = v6928;

    // 0x180537d2f: mov rax, rdi
    rax = v6914;

    // 0x180537d32: sub rax, rdx
    rax = v6946;

    // 0x180537d35: imul rcx, r14
    rcx = v6938;

    // 0x180537d39: add r12, rcx
    r12 = t202;

    // 0x180537d3c: sub rax, rcx
    rax = t203;

    // 0x180537d3f: imul rax, rsi
    rax = t204;

    // 0x180537d43: add rax, r12
    rax = t205;

    // 0x180537d4d: or r10, qword ptr [rbp - 0x10]
    r10 = v6687;

    // 0x180537d51: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2969;

    // 0x180537d58: or rcx, r14
    rcx = v6297;

    // 0x180537d5b: or rcx, qword ptr [rbp - 0xa8]
    rcx = v7008;

    // 0x180537d65: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5113;

    // 0x180537d69: or rcx, rsi
    rcx = t206;

    // 0x180537d6c: imul rcx, qword ptr [rbp - 0x1b0]
    rcx = t207;

    // 0x180537d74: mov rax, qword ptr [rbp - 0x190]
    rax = v3054;

    // 0x180537d7b: sub rax, rcx
    rax = t208;

    // 0x180537d85: or r10, qword ptr [rbp - 0xe0]
    r10 = v6999;

    // 0x180537d8c: or r10, rsi
    r10 = t209;

    // 0x180537d8f: mov rax, qword ptr [rbp - 0xb8]
    rax = v3235;

    // 0x180537d96: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3397;

    // 0x180537d9d: sub rax, rcx
    rax = t210;

    // 0x180537da0: imul r10, rax
    r10 = t211;

    // 0x180537da4: add r10, rcx
    r10 = t212;

    // 0x180537dae: mov rax, qword ptr [rbp - 0xc8]
    rax = v3285;

    // 0x180537db5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6423;

    // 0x180537db9: add rcx, rax
    rcx = t213;

    // 0x180537dbc: mov rax, qword ptr [rbp - 0x40]
    rax = v6668;

    // 0x180537dc0: add rax, rcx
    rax = v7116;

    // 0x180537dca: mov rax, qword ptr [rbp - 0x1a8]
    rax = v3272;

    // 0x180537dd1: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6410;

    // 0x180537dd5: imul rcx, rax
    rcx = t214;

    // 0x180537dd9: sub rax, rcx
    rax = t215;

    // 0x180537de3: mov rax, qword ptr [rbp - 0x18]
    rax = v5776;

    // 0x180537de7: add rax, rbx
    rax = t216;

    // 0x180537dea: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6458;

    // 0x180537dee: sub rdx, rbx
    rdx = t217;

    // 0x180537dfb: lea rsi, [rdx + rcx]
    rsi = t218;

    // 0x180537dff: add rsi, 0x85b0
    rsi = t219;

    // 0x180537e06: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v7196;

    // 0x180537e0e: add rsi, rax
    rsi = t220;

    // 0x180537e18: mov rax, qword ptr [rbp - 0x98]
    rax = v6332;

    // 0x180537e1f: add rax, rcx
    rax = 0x1803f49d5;

    // 0x180537e34: add r8, qword ptr [rbp - 0xf0]
    r8 = t221;

    // 0x180537e3b: add r8, qword ptr [rbp - 0x80]
    r8 = t222;

    // 0x180537e3f: add r8, qword ptr [rbp - 0x50]
    r8 = v7267;

    // 0x180537e43: add r8, qword ptr [rbp - 0x48]
    r8 = t223;

    // 0x180537e47: add r8, r11
    r8 = t224;

    // 0x180537e4a: add r8, r15
    r8 = t225;

    // 0x180537e4d: add r8, r13
    r8 = v7299;

    // 0x180537e5a: add rcx, r8
    rcx = t226;

    // 0x180537e5d: add rcx, qword ptr [rbp - 0x38]
    rcx = t227;

    // 0x180537e61: mov r12, r9
    r12 = v6717;

    // 0x180537e6b: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1803ad1f4: mov rbp, qword ptr [r12 + 0x1a8]
    rbp = v7208;

    // 0x1803ad1fc: movups xmm0, xmmword ptr [r12 + 0x198]
    zmm0 = t228;

    // 0x1803f3f9e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x3f;
    *(uint64_t*)0x7fff001fee38 = 0x1803f3fa3;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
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
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t236;
    *(uint8_t*)0x7fff001fee7e = t237;
    *(uint8_t*)0x7fff001fee7d = t238;
    *(uint8_t*)0x7fff001fee7c = t239;
    *(uint8_t*)0x7fff001fee7b = t240;
    *(uint8_t*)0x7fff001fee7a = t241;
    *(uint8_t*)0x7fff001fee79 = t242;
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
    *(uint8_t*)0x7fff001fee27 = t243;
    *(uint8_t*)0x7fff001fee26 = t244;
    *(uint8_t*)0x7fff001fee25 = t245;
    *(uint8_t*)0x7fff001fee24 = t246;
    *(uint8_t*)0x7fff001fee23 = t247;
    *(uint8_t*)0x7fff001fee22 = t248;
    *(uint8_t*)0x7fff001fee21 = t249;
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
    *(uint8_t*)0x7fff001feebf = t250;
    *(uint8_t*)0x7fff001feebe = t251;
    *(uint8_t*)0x7fff001feebd = t252;
    *(uint8_t*)0x7fff001feebc = t253;
    *(uint8_t*)0x7fff001feebb = t254;
    *(uint8_t*)0x7fff001feeba = t255;
    *(uint8_t*)0x7fff001feeb9 = t256;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t257;
    *(uint8_t*)0x7fff001feec6 = t258;
    *(uint8_t*)0x7fff001feec5 = t259;
    *(uint8_t*)0x7fff001feec4 = t260;
    *(uint8_t*)0x7fff001feec3 = t261;
    *(uint8_t*)0x7fff001feec2 = t262;
    *(uint8_t*)0x7fff001feec1 = t263;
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
    *(uint8_t*)0x7fff001feee7 = t264;
    *(uint8_t*)0x7fff001feee6 = t265;
    *(uint8_t*)0x7fff001feee5 = t266;
    *(uint8_t*)0x7fff001feee4 = t267;
    *(uint8_t*)0x7fff001feee3 = t268;
    *(uint8_t*)0x7fff001feee2 = t269;
    *(uint8_t*)0x7fff001feee1 = t270;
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
    *(uint8_t*)0x7fff001feeff = t271;
    *(uint8_t*)0x7fff001feefe = t272;
    *(uint8_t*)0x7fff001feefd = t273;
    *(uint8_t*)0x7fff001feefc = t274;
    *(uint8_t*)0x7fff001feefb = t275;
    *(uint8_t*)0x7fff001feefa = t276;
    *(uint8_t*)0x7fff001feef9 = t277;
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
    *(uint8_t*)0x7fff001fef0f = t278;
    *(uint8_t*)0x7fff001fef0e = t279;
    *(uint8_t*)0x7fff001fef0d = t280;
    *(uint8_t*)0x7fff001fef0c = t281;
    *(uint8_t*)0x7fff001fef0b = t282;
    *(uint8_t*)0x7fff001fef0a = t283;
    *(uint8_t*)0x7fff001fef09 = t284;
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
    *(uint8_t*)0x7fff001fef37 = t285;
    *(uint8_t*)0x7fff001fef36 = t286;
    *(uint8_t*)0x7fff001fef35 = t287;
    *(uint8_t*)0x7fff001fef34 = t288;
    *(uint8_t*)0x7fff001fef33 = t289;
    *(uint8_t*)0x7fff001fef32 = t290;
    *(uint8_t*)0x7fff001fef31 = t291;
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
    *(uint8_t*)0x7fff001fef67 = t292;
    *(uint8_t*)0x7fff001fef66 = t293;
    *(uint8_t*)0x7fff001fef65 = t294;
    *(uint8_t*)0x7fff001fef64 = t295;
    *(uint8_t*)0x7fff001fef63 = t296;
    *(uint8_t*)0x7fff001fef62 = t297;
    *(uint8_t*)0x7fff001fef61 = t298;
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
    *(uint8_t*)0x7fff001fef7f = t299;
    *(uint8_t*)0x7fff001fef7e = t300;
    *(uint8_t*)0x7fff001fef7d = t301;
    *(uint8_t*)0x7fff001fef7c = t302;
    *(uint8_t*)0x7fff001fef7b = t303;
    *(uint8_t*)0x7fff001fef7a = t304;
    *(uint8_t*)0x7fff001fef79 = t305;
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
    *(uint8_t*)0x7fff001fefbf = t306;
    *(uint8_t*)0x7fff001fefbe = t307;
    *(uint8_t*)0x7fff001fefbd = t308;
    *(uint8_t*)0x7fff001fefbc = t309;
    *(uint8_t*)0x7fff001fefbb = t310;
    *(uint8_t*)0x7fff001fefba = t311;
    *(uint8_t*)0x7fff001fefb9 = t312;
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

    // 0x1803f3fad: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180bd1551: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180bd155c: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x8422f44d3d40374e8ffaf72cfd427640;

    // 0x180bd1572: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x180536fb0: push rbp
    *(uint8_t*)0x7fff001fee37 = t306;
    *(uint8_t*)0x7fff001fee36 = t307;
    *(uint8_t*)0x7fff001fee35 = t308;
    *(uint8_t*)0x7fff001fee34 = t309;
    *(uint8_t*)0x7fff001fee33 = t310;
    *(uint8_t*)0x7fff001fee32 = t311;
    *(uint8_t*)0x7fff001fee31 = t312;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180536ff2: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x58;
    *(uint8_t*)0x7fff001fec96 = 0x2b;
    *(uint8_t*)0x7fff001fec95 = 0xee;
    *(uint8_t*)0x7fff001fec94 = 0x71;
    *(uint8_t*)0x7fff001fec93 = 0x5c;
    *(uint8_t*)0x7fff001fec92 = 0xa1;
    *(uint8_t*)0x7fff001fec91 = 0xe;
    *(uint64_t*)0x7fff001fec90 = v2840;

    // 0x180536fff: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0xfd;
    *(uint8_t*)0x7fff001fecae = 0xcf;
    *(uint8_t*)0x7fff001fecad = 0x9a;
    *(uint8_t*)0x7fff001fecac = 0xdd;
    *(uint8_t*)0x7fff001fecab = 0x56;
    *(uint8_t*)0x7fff001fecaa = 0x20;
    *(uint8_t*)0x7fff001feca9 = 0xe;
    *(uint64_t*)0x7fff001feca8 = v2859;

    // 0x180537012: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7911aeac76536563;

    // 0x18053701c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2897;

    // 0x18053702f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7911aeac76536564;

    // 0x180537041: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xebd3c1e97dab6d3e;

    // 0x180537057: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xebd3c1e97dab6d3d;

    // 0x18053705e: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2969;

    // 0x18053709a: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0xa7;
    *(uint8_t*)0x7fff001fecc6 = 0xd4;
    *(uint8_t*)0x7fff001fecc5 = 0x91;
    *(uint8_t*)0x7fff001fecc4 = 0x8d;
    *(uint8_t*)0x7fff001fecc3 = 0xa3;
    *(uint8_t*)0x7fff001fecc2 = 0x7e;
    *(uint8_t*)0x7fff001fecc1 = 0xe1;
    *(uint64_t*)0x7fff001fecc0 = v3016;

    // 0x1805370aa: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t313;
    *(uint8_t*)0x7fff001fec86 = t314;
    *(uint8_t*)0x7fff001fec85 = t315;
    *(uint8_t*)0x7fff001fec84 = t316;
    *(uint8_t*)0x7fff001fec83 = t317;
    *(uint8_t*)0x7fff001fec82 = t318;
    *(uint8_t*)0x7fff001fec81 = t319;
    *(uint64_t*)0x7fff001fec80 = v3037;

    // 0x1805370bf: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t320;
    *(uint8_t*)0x7fff001feca6 = t321;
    *(uint8_t*)0x7fff001feca5 = t322;
    *(uint8_t*)0x7fff001feca4 = t323;
    *(uint8_t*)0x7fff001feca3 = t324;
    *(uint8_t*)0x7fff001feca2 = t325;
    *(uint8_t*)0x7fff001feca1 = t326;
    *(uint64_t*)0x7fff001feca0 = v3054;

    // 0x1805370ca: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3075;

    // 0x1805370d6: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t327;
    *(uint8_t*)0x7fff001fec9e = t328;
    *(uint8_t*)0x7fff001fec9d = t329;
    *(uint8_t*)0x7fff001fec9c = t330;
    *(uint8_t*)0x7fff001fec9b = t331;
    *(uint8_t*)0x7fff001fec9a = t332;
    *(uint8_t*)0x7fff001fec99 = t333;
    *(uint64_t*)0x7fff001fec98 = v3088;

    // 0x1805370e2: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3101;

    // 0x1805370eb: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3114;

    // 0x1805370f7: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3127;

    // 0x180537100: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3140;

    // 0x180537109: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t334;
    *(uint8_t*)0x7fff001fedae = t335;
    *(uint8_t*)0x7fff001fedad = t336;
    *(uint8_t*)0x7fff001fedac = t337;
    *(uint8_t*)0x7fff001fedab = t338;
    *(uint8_t*)0x7fff001fedaa = t339;
    *(uint8_t*)0x7fff001feda9 = t340;
    *(uint64_t*)0x7fff001feda8 = v3153;

    // 0x180537115: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3166;

    // 0x180537121: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t341;
    *(uint8_t*)0x7fff001fecce = t342;
    *(uint8_t*)0x7fff001feccd = t343;
    *(uint8_t*)0x7fff001feccc = t344;
    *(uint8_t*)0x7fff001feccb = t345;
    *(uint8_t*)0x7fff001fecca = t346;
    *(uint8_t*)0x7fff001fecc9 = t347;
    *(uint64_t*)0x7fff001fecc8 = v3179;

    // 0x180537130: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t348;
    *(uint8_t*)0x7fff001fecbe = t349;
    *(uint8_t*)0x7fff001fecbd = t350;
    *(uint8_t*)0x7fff001fecbc = t351;
    *(uint8_t*)0x7fff001fecbb = t352;
    *(uint8_t*)0x7fff001fecba = t353;
    *(uint8_t*)0x7fff001fecb9 = t354;
    *(uint64_t*)0x7fff001fecb8 = v3192;

    // 0x180537147: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t355;
    *(uint8_t*)0x7fff001fecb6 = t356;
    *(uint8_t*)0x7fff001fecb5 = t357;
    *(uint8_t*)0x7fff001fecb4 = t358;
    *(uint8_t*)0x7fff001fecb3 = t359;
    *(uint8_t*)0x7fff001fecb2 = t360;
    *(uint8_t*)0x7fff001fecb1 = t361;
    *(uint64_t*)0x7fff001fecb0 = v3207;

    // 0x18053715e: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t362;
    *(uint8_t*)0x7fff001fed5e = t363;
    *(uint8_t*)0x7fff001fed5d = t364;
    *(uint8_t*)0x7fff001fed5c = t365;
    *(uint8_t*)0x7fff001fed5b = t366;
    *(uint8_t*)0x7fff001fed5a = t367;
    *(uint8_t*)0x7fff001fed59 = t368;
    *(uint64_t*)0x7fff001fed58 = v3222;

    // 0x18053716d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3235;

    // 0x180537174: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180537183: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3259;

    // 0x18053718f: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x84;
    *(uint8_t*)0x7fff001fec8e = 0x22;
    *(uint8_t*)0x7fff001fec8d = 0xf4;
    *(uint8_t*)0x7fff001fec8c = 0x4d;
    *(uint8_t*)0x7fff001fec8b = 0x3d;
    *(uint8_t*)0x7fff001fec8a = 0x40;
    *(uint8_t*)0x7fff001fec89 = 0x37;
    *(uint64_t*)0x7fff001fec88 = v3272;

    // 0x18053719e: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x8f;
    *(uint8_t*)0x7fff001fed6e = 0xfa;
    *(uint8_t*)0x7fff001fed6d = 0xf7;
    *(uint8_t*)0x7fff001fed6c = 0x2c;
    *(uint8_t*)0x7fff001fed6b = 0xfd;
    *(uint8_t*)0x7fff001fed6a = 0x42;
    *(uint8_t*)0x7fff001fed69 = 0x76;
    *(uint64_t*)0x7fff001fed68 = v3285;

    // 0x1805371ad: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3298;

    // 0x1805371b1: mov dword ptr [rsi + r11], edi
    *(uint8_t*)0x7fff001fed3b = t369;
    *(uint8_t*)0x7fff001fed3a = t370;
    *(uint8_t*)0x7fff001fed39 = t371;
    *(uint32_t*)0x7fff001fed38 = t372;

    // 0x1805371e2: cmp r15, rdi
    *(bytes<0>*)<sym> = 0xd4f12b7d97c8500;

    // 0x180537207: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = v3312;
    *(uint8_t*)0x7fff001feda2 = v3313;
    *(uint8_t*)0x7fff001feda1 = v3314;
    *(uint64_t*)0x7fff001feda0 = v3397;

    // 0x180537232: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xf0;
    *(uint64_t*)0x7fff001fecd0 = v2813;

    // 0x18053723c: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3460;

    // 0x18053724d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = t373;
    *(uint8_t*)0x7fff001fed66 = t374;
    *(uint8_t*)0x7fff001fed65 = t375;
    *(uint8_t*)0x7fff001fed64 = t376;
    *(uint8_t*)0x7fff001fed63 = t377;
    *(uint8_t*)0x7fff001fed62 = t378;
    *(uint8_t*)0x7fff001fed61 = t379;
    *(uint64_t*)0x7fff001fed60 = v3205;

    // 0x180537286: cmp rsi, 8
    *(bytes<0>*)<sym> = t380;

    // 0x18053728a: adc edi, 0
    *(bytes<0>*)<sym> = t381;

    // 0x1805372e8: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2929;

    // 0x180537300: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t382;
    *(uint8_t*)0x7fff001fedfe = t383;
    *(uint8_t*)0x7fff001fedfd = t384;
    *(uint8_t*)0x7fff001fedfc = t385;
    *(uint8_t*)0x7fff001fedfb = t386;
    *(uint8_t*)0x7fff001fedfa = t387;
    *(uint8_t*)0x7fff001fedf9 = t388;
    *(uint64_t*)0x7fff001fedf8 = v3724;

    // 0x18053739c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t389;
    *(uint8_t*)0x7fff001fee06 = t390;
    *(uint8_t*)0x7fff001fee05 = t391;
    *(uint8_t*)0x7fff001fee04 = t392;
    *(uint8_t*)0x7fff001fee03 = t393;
    *(uint8_t*)0x7fff001fee02 = t394;
    *(uint8_t*)0x7fff001fee01 = t395;
    *(uint64_t*)0x7fff001fee00 = v3902;

    // 0x1805373a7: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t396;
    *(uint8_t*)0x7fff001fecfe = t397;
    *(uint8_t*)0x7fff001fecfd = t398;
    *(uint8_t*)0x7fff001fecfc = t399;
    *(uint8_t*)0x7fff001fecfb = t400;
    *(uint8_t*)0x7fff001fecfa = t401;
    *(uint8_t*)0x7fff001fecf9 = t402;
    *(uint64_t*)0x7fff001fecf8 = v3929;

    // 0x1805373b9: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3946;

    // 0x1805373c4: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x15;
    *(uint8_t*)0x7fff001fed06 = 0xc0;
    *(uint8_t*)0x7fff001fed05 = 0x6d;
    *(uint8_t*)0x7fff001fed04 = 0xdd;
    *(uint8_t*)0x7fff001fed03 = 0xf;
    *(uint8_t*)0x7fff001fed02 = 0x41;
    *(uint8_t*)0x7fff001fed01 = 0x18;
    *(uint64_t*)0x7fff001fed00 = v3973;

    // 0x1805373d1: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t403;
    *(uint8_t*)0x7fff001fedb6 = t404;
    *(uint8_t*)0x7fff001fedb5 = t405;
    *(uint8_t*)0x7fff001fedb4 = t406;
    *(uint8_t*)0x7fff001fedb3 = t407;
    *(uint8_t*)0x7fff001fedb2 = t408;
    *(uint8_t*)0x7fff001fedb1 = t409;
    *(uint64_t*)0x7fff001fedb0 = v3990;

    // 0x1805373ef: cmp r8, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x1805373fa: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = t411;
    *(uint8_t*)0x7fff001fee2e = t411;

    // 0x180537439: cmp r9, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x180537443: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4120;

    // 0x18053747d: mov ebx, r11d
    *(bytes<0>*)<sym> = t413;

    // 0x18053748f: cmp r9, rcx
    *(bytes<0>*)<sym> = t414;

    // 0x180537495: mov r11d, edx
    *(bytes<0>*)<sym> = t415;

    // 0x180537498: mov dword ptr [rbp - 0x9c], edx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t416;
    *(uint32_t*)0x7fff001fed94 = t415;

    // 0x18053754d: movzx edi, bl
    *(bytes<0>*)<sym> = t417;
    *(bytes<0>*)<sym> = t418;

    // 0x180537550: and edi, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x180537553: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t420;
    *(uint8_t*)0x7fff001fece6 = t421;
    *(uint8_t*)0x7fff001fece5 = t422;
    *(uint8_t*)0x7fff001fece4 = t423;
    *(uint8_t*)0x7fff001fece3 = t424;
    *(uint8_t*)0x7fff001fece2 = t425;
    *(uint8_t*)0x7fff001fece1 = t426;
    *(uint64_t*)0x7fff001fece0 = v4432;

    // 0x18053755e: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2950;

    // 0x18053757c: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4484;

    // 0x1805375cc: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x745ca693aefc5a25;

    // 0x18053761b: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4680;

    // 0x1805376e3: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x14;

    // 0x1805376ec: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0xfa;
    *(uint8_t*)0x7fff001fed1e = 0xd0;
    *(uint8_t*)0x7fff001fed1d = 0x7;
    *(uint8_t*)0x7fff001fed1c = 0xaa;
    *(uint8_t*)0x7fff001fed1b = 0x9;
    *(uint8_t*)0x7fff001fed1a = 0x41;
    *(uint8_t*)0x7fff001fed19 = 0x1;
    *(uint64_t*)0x7fff001fed18 = v2815;

    // 0x18053770d: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4952;

    // 0x180537762: cmp r10, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x180537791: movzx ecx, dl
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x180537794: and r8d, ecx
    *(bytes<0>*)<sym> = t430;

    // 0x180537797: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t431;
    *(uint8_t*)0x7fff001fee16 = t432;
    *(uint8_t*)0x7fff001fee15 = t433;
    *(uint8_t*)0x7fff001fee14 = t434;
    *(uint8_t*)0x7fff001fee13 = t435;
    *(uint8_t*)0x7fff001fee12 = t436;
    *(uint8_t*)0x7fff001fee11 = t437;
    *(uint64_t*)0x7fff001fee10 = v5113;

    // 0x1805377ab: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = t438;
    *(uint8_t*)0x7fff001fed36 = t439;
    *(uint8_t*)0x7fff001fed35 = t440;
    *(uint8_t*)0x7fff001fed34 = t441;
    *(uint8_t*)0x7fff001fed33 = t442;
    *(uint8_t*)0x7fff001fed32 = t443;
    *(uint8_t*)0x7fff001fed31 = t444;
    *(uint64_t*)0x7fff001fed30 = v4942;

    // 0x1805377b5: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t445;
    *(uint8_t*)0x7fff001fed2e = t446;
    *(uint8_t*)0x7fff001fed2d = t447;
    *(uint8_t*)0x7fff001fed2c = t448;
    *(uint8_t*)0x7fff001fed2b = t449;
    *(uint8_t*)0x7fff001fed2a = t450;
    *(uint8_t*)0x7fff001fed29 = t451;
    *(uint64_t*)0x7fff001fed28 = v4969;

    // 0x18053787b: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3988;

    // 0x18053789f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5434;

    // 0x1805378f2: cmp r12, rax
    *(bytes<0>*)<sym> = 0x5de1085d980bc5fc;

    // 0x180537940: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = v3312;
    *(uint8_t*)0x7fff001fee02 = v3313;
    *(uint8_t*)0x7fff001fee01 = v3314;
    *(uint64_t*)0x7fff001fee00 = v5596;

    // 0x180537953: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001fed3f = t452;
    *(uint8_t*)0x7fff001fed3e = t453;
    *(uint8_t*)0x7fff001fed3d = t454;
    *(uint8_t*)0x7fff001fed3c = t455;
    *(uint8_t*)0x7fff001fed3b = t456;
    *(uint8_t*)0x7fff001fed3a = t457;
    *(uint8_t*)0x7fff001fed39 = t458;
    *(uint64_t*)0x7fff001fed38 = v5609;

    // 0x1805379ac: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5690;

    // 0x1805379b6: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t459;
    *(uint8_t*)0x7fff001fedfe = t460;
    *(uint8_t*)0x7fff001fedfd = t461;
    *(uint8_t*)0x7fff001fedfc = t462;
    *(uint8_t*)0x7fff001fedfb = t463;
    *(uint8_t*)0x7fff001fedfa = t464;
    *(uint8_t*)0x7fff001fedf9 = t465;
    *(uint64_t*)0x7fff001fedf8 = v5742;

    // 0x1805379d8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0xfd;
    *(uint8_t*)0x7fff001fee1a = 0x42;
    *(uint8_t*)0x7fff001fee19 = 0x76;
    *(uint64_t*)0x7fff001fee18 = v5776;

    // 0x180537a13: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t415;

    // 0x180537a1c: movzx edx, al
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x180537a26: and eax, edx
    *(bytes<0>*)<sym> = t468;

    // 0x180537a28: or eax, r15d
    *(bytes<0>*)<sym> = t469;

    // 0x180537a38: or eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t470;

    // 0x180537a55: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = t471;
    *(uint8_t*)0x7fff001fee46 = t472;
    *(uint8_t*)0x7fff001fee45 = t473;
    *(uint8_t*)0x7fff001fee44 = t474;
    *(uint8_t*)0x7fff001fee43 = t475;
    *(uint8_t*)0x7fff001fee42 = t476;
    *(uint8_t*)0x7fff001fee41 = t477;
    *(uint64_t*)0x7fff001fee40 = v5750;

    // 0x180537a58: mov qword ptr [r14 + 0x18], rax
    *(uint8_t*)0x7fff001fee5f = t478;
    *(uint8_t*)0x7fff001fee5e = t479;
    *(uint8_t*)0x7fff001fee5d = t480;
    *(uint8_t*)0x7fff001fee5c = t481;
    *(uint8_t*)0x7fff001fee5b = t482;
    *(uint8_t*)0x7fff001fee5a = t483;
    *(uint8_t*)0x7fff001fee59 = t484;
    *(uint64_t*)0x7fff001fee58 = v5939;

    // 0x180537a5c: mov qword ptr [r14 + 0x20], rdx
    *(uint8_t*)0x7fff001fee67 = t485;
    *(uint8_t*)0x7fff001fee66 = t486;
    *(uint8_t*)0x7fff001fee65 = t487;
    *(uint8_t*)0x7fff001fee64 = t488;
    *(uint8_t*)0x7fff001fee63 = t489;
    *(uint8_t*)0x7fff001fee62 = t490;
    *(uint8_t*)0x7fff001fee61 = t491;
    *(uint64_t*)0x7fff001fee60 = v5947;

    // 0x180537a8c: mov qword ptr [r14 + 0x28], rax
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v6035;

    // 0x180537a90: mov qword ptr [r14 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6043;

    // 0x180537acf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6125;

    // 0x180537ad9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6138;

    // 0x180537aea: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6165;

    // 0x180537b00: cmp rax, rdx
    *(bytes<0>*)<sym> = t492;

    // 0x180537b03: adc esi, 0
    *(bytes<0>*)<sym> = t493;

    // 0x180537b06: cmp rdx, 1
    *(bytes<0>*)<sym> = t494;

    // 0x180537b0a: adc esi, -1
    *(bytes<0>*)<sym> = t495;

    // 0x180537b0d: sub esi, edi
    *(bytes<0>*)<sym> = t496;

    // 0x180537b33: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t497;
    *(uint8_t*)0x7fff001fedce = t498;
    *(uint8_t*)0x7fff001fedcd = t499;
    *(uint8_t*)0x7fff001fedcc = t500;
    *(uint8_t*)0x7fff001fedcb = t501;
    *(uint8_t*)0x7fff001fedca = t502;
    *(uint8_t*)0x7fff001fedc9 = t503;
    *(uint64_t*)0x7fff001fedc8 = v6303;

    // 0x180537b4a: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xd4;
    *(uint8_t*)0x7fff001fed9e = 0xc;
    *(uint8_t*)0x7fff001fed9d = 0x6e;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0xc4;
    *(uint8_t*)0x7fff001fed9a = 0xfa;
    *(uint8_t*)0x7fff001fed99 = 0x64;
    *(uint64_t*)0x7fff001fed98 = v6332;

    // 0x180537b72: movzx ecx, bl
    *(bytes<0>*)<sym> = t504;
    *(bytes<0>*)<sym> = t505;

    // 0x180537b75: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t506;
    *(uint8_t*)0x7fff001fedc6 = t507;
    *(uint8_t*)0x7fff001fedc5 = t508;
    *(uint8_t*)0x7fff001fedc4 = t509;
    *(uint8_t*)0x7fff001fedc3 = t510;
    *(uint8_t*)0x7fff001fedc2 = t511;
    *(uint8_t*)0x7fff001fedc1 = t512;
    *(uint64_t*)0x7fff001fedc0 = v6410;

    // 0x180537b7d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t513;
    *(uint8_t*)0x7fff001fedd6 = t514;
    *(uint8_t*)0x7fff001fedd5 = t515;
    *(uint8_t*)0x7fff001fedd4 = t516;
    *(uint8_t*)0x7fff001fedd3 = t517;
    *(uint8_t*)0x7fff001fedd2 = t518;
    *(uint8_t*)0x7fff001fedd1 = t519;
    *(uint64_t*)0x7fff001fedd0 = v6423;

    // 0x180537b98: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0xd4;
    *(uint8_t*)0x7fff001fedde = 0xc;
    *(uint8_t*)0x7fff001feddd = 0x6e;
    *(uint8_t*)0x7fff001feddc = 0xfe;
    *(uint8_t*)0x7fff001feddb = 0xc7;
    *(uint8_t*)0x7fff001fedda = 0xb7;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v6458;

    // 0x180537bd4: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t520;
    *(uint8_t*)0x7fff001fedb6 = t521;
    *(uint8_t*)0x7fff001fedb5 = t522;
    *(uint8_t*)0x7fff001fedb4 = t523;
    *(uint8_t*)0x7fff001fedb3 = t524;
    *(uint8_t*)0x7fff001fedb2 = t525;
    *(uint8_t*)0x7fff001fedb1 = t526;
    *(uint64_t*)0x7fff001fedb0 = v6519;

    // 0x180537bff: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6556;

    // 0x180537c17: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t527;
    *(uint8_t*)0x7fff001fedee = t528;
    *(uint8_t*)0x7fff001feded = t529;
    *(uint8_t*)0x7fff001fedec = t530;
    *(uint8_t*)0x7fff001fedeb = t531;
    *(uint8_t*)0x7fff001fedea = t532;
    *(uint8_t*)0x7fff001fede9 = t533;
    *(uint64_t*)0x7fff001fede8 = v6589;

    // 0x180537c4e: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6668;

    // 0x180537c71: mov qword ptr [r9 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t534;
    *(uint8_t*)0x7fff001fee7e = t535;
    *(uint8_t*)0x7fff001fee7d = t536;
    *(uint8_t*)0x7fff001fee7c = t537;
    *(uint8_t*)0x7fff001fee7b = t538;
    *(uint8_t*)0x7fff001fee7a = t539;
    *(uint8_t*)0x7fff001fee79 = t540;
    *(uint64_t*)0x7fff001fee78 = v6709;

    // 0x180537ca9: mov qword ptr [r9 + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t541;
    *(uint8_t*)0x7fff001feebe = t542;
    *(uint8_t*)0x7fff001feebd = t543;
    *(uint8_t*)0x7fff001feebc = t544;
    *(uint8_t*)0x7fff001feebb = t545;
    *(uint8_t*)0x7fff001feeba = t546;
    *(uint8_t*)0x7fff001feeb9 = t547;
    *(uint64_t*)0x7fff001feeb8 = v6780;

    // 0x180537d02: mov qword ptr [r9 + 0x80], r12
    *(uint8_t*)0x7fff001feec7 = t548;
    *(uint8_t*)0x7fff001feec6 = t549;
    *(uint8_t*)0x7fff001feec5 = t550;
    *(uint8_t*)0x7fff001feec4 = t551;
    *(uint8_t*)0x7fff001feec3 = t552;
    *(uint8_t*)0x7fff001feec2 = t553;
    *(uint8_t*)0x7fff001feec1 = t554;
    *(uint64_t*)0x7fff001feec0 = v6891;

    // 0x180537d46: mov qword ptr [r9 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t555;
    *(uint8_t*)0x7fff001fef0e = t556;
    *(uint8_t*)0x7fff001fef0d = t557;
    *(uint8_t*)0x7fff001fef0c = t558;
    *(uint8_t*)0x7fff001fef0b = t559;
    *(uint8_t*)0x7fff001fef0a = t560;
    *(uint8_t*)0x7fff001fef09 = t561;
    *(uint64_t*)0x7fff001fef08 = v6980;

    // 0x180537d7e: mov qword ptr [r9 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t562;
    *(uint8_t*)0x7fff001fef3e = t563;
    *(uint8_t*)0x7fff001fef3d = t564;
    *(uint8_t*)0x7fff001fef3c = t565;
    *(uint8_t*)0x7fff001fef3b = t566;
    *(uint8_t*)0x7fff001fef3a = t567;
    *(uint8_t*)0x7fff001fef39 = t568;
    *(uint64_t*)0x7fff001fef38 = v7044;

    // 0x180537da7: mov qword ptr [r9 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t569;
    *(uint8_t*)0x7fff001fefb6 = t570;
    *(uint8_t*)0x7fff001fefb5 = t571;
    *(uint8_t*)0x7fff001fefb4 = t572;
    *(uint8_t*)0x7fff001fefb3 = t573;
    *(uint8_t*)0x7fff001fefb2 = t574;
    *(uint8_t*)0x7fff001fefb1 = t575;
    *(uint64_t*)0x7fff001fefb0 = v7093;

    // 0x180537dc3: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t576;
    *(uint8_t*)0x7fff001fefde = t577;
    *(uint8_t*)0x7fff001fefdd = t578;
    *(uint8_t*)0x7fff001fefdc = t579;
    *(uint8_t*)0x7fff001fefdb = t580;
    *(uint8_t*)0x7fff001fefda = t581;
    *(uint8_t*)0x7fff001fefd9 = t582;
    *(uint64_t*)0x7fff001fefd8 = v7126;

    // 0x180537ddc: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t583;
    *(uint8_t*)0x7fff001fefe6 = t584;
    *(uint8_t*)0x7fff001fefe5 = t585;
    *(uint8_t*)0x7fff001fefe4 = t586;
    *(uint8_t*)0x7fff001fefe3 = t587;
    *(uint8_t*)0x7fff001fefe2 = t588;
    *(uint8_t*)0x7fff001fefe1 = t589;
    *(uint64_t*)0x7fff001fefe0 = v7153;

    // 0x180537e11: mov qword ptr [r9 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = t590;
    *(uint8_t*)0x7fff001fefee = t591;
    *(uint8_t*)0x7fff001fefed = t592;
    *(uint8_t*)0x7fff001fefec = t593;
    *(uint8_t*)0x7fff001fefeb = t594;
    *(uint8_t*)0x7fff001fefea = t595;
    *(uint8_t*)0x7fff001fefe9 = t596;
    *(uint64_t*)0x7fff001fefe8 = v7208;

    // 0x180537e22: mov qword ptr [r9 + 0x1b0], 0
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = 0x0;

    // 0x180537e2d: mov qword ptr [r9 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x49;
    *(uint64_t*)0x7fff001feff8 = v7229;

    // 0x1803ad1fc: movups xmm0, xmmword ptr [r12 + 0x198]
    *(bytes<0>*)<sym> = t597;
```
