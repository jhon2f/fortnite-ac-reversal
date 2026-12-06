# Devirtualized pseudocode — chain bdll_1803f906b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f906b` |
| seed | `0x827904362a07d1f2` |
| insns_emulated | `4000` |
| expected_insns | `1721` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x558fb31bcbbf7122` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1660 |
| raw mem_writes | 6017 |
| stmts after lifting | 3461 |
| constant-only writes before fold | 1984 |
| constant-only writes after fold  | 1984 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1199 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfc87ae51f4b4cf9a
   rdx = 0xf71fc8afcf260000
   r12 = 0x96047b8fe457e793
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x558fb31bcbbf7124
```

## CSE common sub-expressions

```
    t1 = (v2912 - v2831)
    t2 = (v2945 + v2831)
    t3 = (v2947 + v2839)
    t4 = (v2926 + v2916)
    t5 = (v3226 + v2916)
    t6 = (v3402 + v2831)
    t7 = (v3404 + v3239)
    t8 = (v3444 - v3446)
    t9 = (v3307 - v3460)
   t10 = (v3460 + v3446)
   t11 = (v3493 + v3448)
   t12 = (v3508 + v3500)
   t13 = (v3652 - v3648)
   t14 = (v3648 + v3446)
   t15 = zext<?>(v3687)
   t16 = zext<?>(v3690)
   t17 = zext<?>(v3698)
   t18 = zext<?>(v3701)
   t19 = (v3709 >> 0x17)
   t20 = zext<?>(v3742)
   t21 = zext<?>(v3745)
   t22 = zext<?>(v3761)
   t23 = zext<?>(v3764)
   t24 = (v3765 << 0x17)
   t25 = (v3702 | v3775)
   t26 = zext<?>(v3789)
   t27 = (v3797 >> 0x2e)
   t28 = zext<?>(v3825)
   t29 = (v3826 << 0x2e)
   t30 = (v3782 & v3852)
   t31 = (v3854 - v3861)
   t32 = (v3863 + v3845)
   t33 = (v3943 * v3945)
   t34 = zext<?>(v3951)
   t35 = zext<?>(v3962)
   t36 = (v3970 >> 0x17)
   t37 = concat(0x0, (((~(v4026) & ~(v4030)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4034)
   t39 = (v4058 << 0x17)
   t40 = (v3963 | v4068)
   t41 = zext<?>(v4082)
   t42 = (v4090 >> 0x2e)
   t43 = concat(0x0, ((v4129 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4133)
   t45 = concat(0x0, (((~(v4173) & ~(v4177)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4181)
   t47 = zext<?>(v4236)
   t48 = (v4245 << 0x2e)
   t49 = (v4075 & v3852)
   t50 = (v4260 | v4253)
   t51 = (v4276 ^ v4274)
   t52 = (v4280 * v4274)
   t53 = (v4291 >> 0x3c)
   t54 = (v4319 >> 0xe)
   t55 = zext<?>(v4330)
   t56 = (v4323 >> (zext<64>(extract<7:0>(v4293)) & 0x3f))
   t57 = (v4342 ^ v4340)
   t58 = (v4344 * v4340)
   t59 = (v4355 >> 0x3c)
   t60 = (v4364 >> 0xe)
   t61 = zext<?>(v4375)
   t62 = (v4368 >> (zext<64>(extract<7:0>(v4357)) & 0x3f))
   t63 = (v4333 ^ v4287)
   t64 = (v4385 * v4274)
   t65 = (v4378 ^ v4351)
   t66 = (v4396 * v4340)
   t67 = (v4403 ^ v4392)
   t68 = concat(0x0, ((v4431 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4435)
   t70 = (v4458 ^ v4445)
   t71 = (v4460 * v4445)
   t72 = (v4471 >> 0x3c)
   t73 = (v4480 >> 0xe)
   t74 = zext<?>(v4495)
   t75 = (v4488 >> (zext<64>(extract<7:0>(v4473)) & 0x3f))
   t76 = (v4498 ^ v4467)
   t77 = (v4505 * v4445)
   t78 = (v4512 ^ v4414)
   t79 = concat(0x0, ((v4549 == 1) ? 0x1 : 0x0))
   t80 = (v4278 ^ v4566)
   t81 = (v4568 * v4566)
   t82 = (v4579 >> 0x3c)
   t83 = (v4588 >> 0xe)
   t84 = zext<?>(v4599)
   t85 = (v4592 >> (zext<64>(extract<7:0>(v4581)) & 0x3f))
   t86 = (v4602 ^ v4575)
   t87 = (v4609 * v4566)
   t88 = zext<?>(v4620)
   t89 = concat(extract<63:8>(v4621), (((v4549 == 1) ? 0x1 : 0x0) & ((v4431 == 1) ? 0x1 : 0x0)))
   t90 = (v4616 ^ v4414)
   t91 = concat(0x0, ((v4645 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4659)
   t93 = zext<?>(v4662)
   t94 = (v3910 * v4663)
   t95 = (v4670 + v3307)
   t96 = (v4695 - v4697)
   t97 = (v4707 * v3045)
   t98 = (v4709 + v4713)
   t99 = (v4715 * v4674)
  t100 = (v4723 + v4699)
  t101 = (v4779 * v4727)
  t102 = (v4797 + v4805)
  t103 = zext<?>(v4821)
  t104 = zext<?>(v4826)
  t105 = concat(0x0, ((v4843 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4853)
  t107 = (v4862 << 0x17)
  t108 = (v4827 | v4864)
  t109 = concat(0x0, ((v4890 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v4894)
  t111 = zext<?>(v4902)
  t112 = (v4903 << 0x2e)
  t113 = (v4871 & v4918)
  t114 = (v4920 | v4911)
  t115 = (v4934 - v4927)
  t116 = (v4927 - v4697)
  t117 = (v4936 * v4727)
  t118 = (v4963 + v4944)
  t119 = (v5031 + v2831)
  t120 = (v5002 * v4727)
  t121 = (v5055 - v5047)
  t122 = (v5057 + v5051)
  t123 = (v5047 + v4697)
  t124 = (v5972 - v5974)
  t125 = (v5984 + v5945)
  t126 = (v5964 + v2916)
  t127 = (v6000 - v6010)
  t128 = (v5926 + v5974)
  t129 = (v6022 + v6010)
  t130 = zext<?>(v6155)
  t131 = zext<?>(v6160)
  t132 = concat(0x0, ((v6177 == 1) ? 0x1 : 0x0))
  t133 = zext<?>(v6187)
  t134 = (v6196 << 0x17)
  t135 = (v6161 | v6198)
  t136 = concat(0x0, ((v6224 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6228)
  t138 = zext<?>(v6236)
  t139 = (v6237 << 0x2e)
  t140 = (v6205 & v6252)
  t141 = (v6254 | v6245)
  t142 = (v6268 - v6261)
  t143 = (v6261 - v5874)
  t144 = (v6270 * v6288)
  t145 = (v6290 + v6280)
  t146 = (v6321 - v6030)
  t147 = (v6343 - v6278)
  t148 = (v6345 + v6339)
  t149 = zext<?>(v6367)
  t150 = zext<?>(v6372)
  t151 = concat(0x0, ((v6389 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v6399)
  t153 = (v6408 << 0x17)
  t154 = (v6373 | v6410)
  t155 = concat(0x0, ((v6436 == 1) ? 0x1 : 0x0))
  t156 = zext<?>(v6440)
  t157 = zext<?>(v6448)
  t158 = (v6449 << 0x2e)
  t159 = (v6417 & v6252)
  t160 = (v6464 | v6457)
  t161 = (v6480 - v6353)
  t162 = (v6363 + v6353)
  t163 = (v6492 - v6473)
  t164 = (v6494 * v6288)
  t165 = (v6482 + v6502)
  t166 = (v6506 - v6363)
  t167 = (v6553 + v6339)
  t168 = (v6534 + v6370)
  t169 = (v6473 - v6569)
  t170 = (v6577 + v6514)
  t171 = (v6587 - v6595)
  t172 = (v6607 + v6599)
  t173 = (v6585 + v6595)
  t174 = concat(extract<63:8>(v6514), 0x20)
  t175 = zext<?>(v7413)
  t176 = zext<?>(v7471)
  t177 = zext<?>(v7545)
  t178 = zext<?>(v7668)
  t179 = zext<?>(v7757)
  t180 = zext<?>(v7866)
  t181 = (v7977 ^ v7975)
  t182 = (v7979 * v7975)
  t183 = (v7990 >> 0x3c)
  t184 = (v7999 >> 0xe)
  t185 = zext<?>(v8012)
  t186 = (v8005 >> (zext<64>(extract<7:0>(v7992)) & 0x3f))
  t187 = (v8015 ^ v7986)
  t188 = (v8022 * v7975)
  t189 = (v8029 ^ v4414)
  t190 = (v8033 - v7907)
  t191 = (v8068 - v7953)
  t192 = (v8136 + v8084)
  t193 = (v9051 ^ v9047)
  t194 = (v9053 * v9047)
  t195 = (v9064 >> 0x3c)
  t196 = (v9073 >> 0xe)
  t197 = zext<?>(v9084)
  t198 = (v9077 >> (zext<64>(extract<7:0>(v9066)) & 0x3f))
  t199 = (v9087 ^ v9060)
  t200 = (v9094 * v9047)
  t201 = (v9107 ^ v9105)
  t202 = (v9109 * v9105)
  t203 = (v9120 >> 0x3c)
  t204 = (v9129 >> 0xe)
  t205 = zext<?>(v9142)
  t206 = (v9135 >> (zext<64>(extract<7:0>(v9122)) & 0x3f))
  t207 = (v9145 ^ v9131)
  t208 = (v9152 * v9105)
  t209 = (v9159 ^ v9101)
  t210 = (v9181 ^ v9163)
  t211 = (v9190 + v9183)
  t212 = (v9200 - v9006)
  t213 = zext<?>(v9225)
  t214 = zext<?>(v9228)
  t215 = (v9256 >> 0x17)
  t216 = concat(0x0, (((~(v9274) & ~(v9278)) == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v9282)
  t218 = zext<?>(v9291)
  t219 = (v9292 << 0x17)
  t220 = (v9229 | v9302)
  t221 = (v9192 >> 0x2e)
  t222 = zext<?>(v9330)
  t223 = zext<?>(v9339)
  t224 = concat(0x0, (((~(v9356) & ~(v9360)) == 1) ? 0x1 : 0x0))
  t225 = concat(0x0, ((v9376 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v9380)
  t227 = zext<?>(v9388)
  t228 = zext<?>(v9396)
  t229 = (v9397 << 0x2e)
  t230 = (v9309 & v9412)
  t231 = (v9414 | v9405)
  t232 = (v9421 - v9006)
  t233 = (v9509 - v9511)
  t234 = (v9545 - v9511)
  t235 = (v9511 + v9541)
  t236 = (v9547 - v9541)
  t237 = (v9513 - v9541)
  t238 = (v9555 + v9583)
  t239 = (v9571 - v9583)
  t240 = (v9563 - v9583)
  t241 = (v9699 - v9692)
  t242 = (v9701 + v9709)
  t243 = (v9717 - v9692)
  t244 = (v9719 - v9713)
  t245 = (v9727 + v9709)
  t246 = (v9701 - v9713)
  t247 = (v9749 - v9745)
  t248 = (v9757 + v9709)
  t249 = (v9713 + v9692)
  t250 = (v9735 - v9745)
  t251 = (v9775 + v9745)
  t252 = (v9849 + v9841)
  t253 = (v9911 + v9892)
  t254 = (v9949 + v3947)
  t255 = (v9967 - v9975)
  t256 = (v10023 - v2831)
  t257 = (v10025 + v3084)
  t258 = (v10069 + v2955)
  t259 = zext<?>(v10128)
  t260 = zext<?>(v10140)
  t261 = (v10638 ^ v9163)
  t262 = (v10647 + v10640)
  t263 = zext<?>(v10722)
  t264 = zext<?>(v10725)
  t265 = (v10751 >> 0x17)
  t266 = concat(0x0, (((~(v10769) & ~(v10773)) == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v10777)
  t268 = zext<?>(v10786)
  t269 = zext<?>(v10795)
  t270 = (v10787 << 0x17)
  t271 = (v10726 | v10803)
  t272 = (v10649 >> 0x2e)
  t273 = zext<?>(v10831)
  t274 = concat(0x0, (((~(v10849) & ~(v10853)) == 1) ? 0x1 : 0x0))
  t275 = concat(0x0, ((v10973 == 1) ? 0x1 : 0x0))
  t276 = zext<?>(v10977)
  t277 = zext<?>(v10985)
  t278 = zext<?>(v10993)
  t279 = (v10810 & v11002)
  t280 = (v10994 << 0x2e)
  t281 = (v11004 + v11011)
  t282 = (v11026 + v11018)
  t283 = (v11611 * v11783)
  t284 = (v11789 >> 0x20)
  t285 = (v11798 >> 0x3c)
  t286 = (v11791 >> (zext<64>(extract<7:0>(v11800)) & 0x3f))
  t287 = (v11807 ^ v11785)
  t288 = (v11814 * v11783)
  t289 = (v11821 ^ v11779)
  t290 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
  t291 = concat(v1055, v1053, v1051, v1049, v1047, v1045, v1043, v1041)
  t292 = (v11834 - v11832)
  t293 = zext<?>(v11846)
  t294 = concat(extract<63:8>(v11847), (extract<7:0>(v11846) ^ 0x51))
  t295 = zext<?>(v11858)
  t296 = (v11838 >>a (zext<64>((extract<7:0>(v11846) ^ 0x51)) & 0x3f))
  t297 = -(v11832)
  t298 = (v11876 * v11825)
  t299 = (v11882 ^ v11878)
  t300 = concat(v1071, v1069, v1067, v1065, v1063, v1061, v1059, v1057)
  t301 = (v11891 - v11832)
  t302 = zext<?>(v11901)
  t303 = (v11893 >>a (zext<64>((extract<7:0>(v11846) ^ 0x51)) & 0x3f))
  t304 = zext<?>(v11913)
  t305 = (v11911 >> (zext<64>(extract<7:0>(v11884)) & 0x3f))
  t306 = (v11861 + v11884)
  t307 = (v11931 * v11825)
  t308 = (v11937 ^ v11933)
  t309 = (v11946 - v11916)
  t310 = (v11916 + v11904)
  t311 = (((v11966 | v11970) == 1) ? v11923 : v11956)
  t312 = (((~(v11976) & ~(v11980)) == 1) ? v11939 : v11972)
  t313 = zext<?>(v11988)
  t314 = (v11986 << (zext<64>((extract<7:0>(v11846) ^ 0x51)) & 0x3f))
  t315 = (v11998 * v11825)
  t316 = (v12004 ^ v11779)
  t317 = (v12017 ^ v12000)
  t318 = (v12031 * v11825)
  t319 = (v12037 - v12033)
  t320 = extract<63:56>(v2059)
  t321 = extract<55:48>(v2059)
  t322 = extract<47:40>(v2059)
  t323 = extract<39:32>(v2059)
  t324 = extract<31:24>(v2059)
  t325 = extract<23:16>(v2059)
  t326 = extract<15:8>(v2059)
  t327 = extract<63:56>(v2050)
  t328 = extract<55:48>(v2050)
  t329 = extract<47:40>(v2050)
  t330 = extract<39:32>(v2050)
  t331 = extract<31:24>(v2050)
  t332 = extract<23:16>(v2050)
  t333 = extract<15:8>(v2050)
  t334 = extract<63:56>(v2056)
  t335 = extract<55:48>(v2056)
  t336 = extract<47:40>(v2056)
  t337 = extract<39:32>(v2056)
  t338 = extract<31:24>(v2056)
  t339 = extract<23:16>(v2056)
  t340 = extract<15:8>(v2056)
  t341 = extract<63:56>(v2048)
  t342 = extract<55:48>(v2048)
  t343 = extract<47:40>(v2048)
  t344 = extract<39:32>(v2048)
  t345 = extract<31:24>(v2048)
  t346 = extract<23:16>(v2048)
  t347 = extract<15:8>(v2048)
  t348 = extract<63:56>(v2049)
  t349 = extract<55:48>(v2049)
  t350 = extract<47:40>(v2049)
  t351 = extract<39:32>(v2049)
  t352 = extract<31:24>(v2049)
  t353 = extract<23:16>(v2049)
  t354 = extract<15:8>(v2049)
  t355 = extract<63:56>(v2055)
  t356 = extract<55:48>(v2055)
  t357 = extract<47:40>(v2055)
  t358 = extract<39:32>(v2055)
  t359 = extract<31:24>(v2055)
  t360 = extract<23:16>(v2055)
  t361 = extract<15:8>(v2055)
  t362 = extract<63:56>(v2054)
  t363 = extract<55:48>(v2054)
  t364 = extract<47:40>(v2054)
  t365 = extract<39:32>(v2054)
  t366 = extract<31:24>(v2054)
  t367 = extract<23:16>(v2054)
  t368 = extract<15:8>(v2054)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2247)
  t377 = extract<55:48>(v2247)
  t378 = extract<47:40>(v2247)
  t379 = extract<39:32>(v2247)
  t380 = extract<31:24>(v2247)
  t381 = extract<23:16>(v2247)
  t382 = extract<15:8>(v2247)
  t383 = extract<63:56>(v2058)
  t384 = extract<55:48>(v2058)
  t385 = extract<47:40>(v2058)
  t386 = extract<39:32>(v2058)
  t387 = extract<31:24>(v2058)
  t388 = extract<23:16>(v2058)
  t389 = extract<15:8>(v2058)
  t390 = extract<63:56>(v2053)
  t391 = extract<55:48>(v2053)
  t392 = extract<47:40>(v2053)
  t393 = extract<39:32>(v2053)
  t394 = extract<31:24>(v2053)
  t395 = extract<23:16>(v2053)
  t396 = extract<15:8>(v2053)
  t397 = extract<63:56>(v2057)
  t398 = extract<55:48>(v2057)
  t399 = extract<47:40>(v2057)
  t400 = extract<39:32>(v2057)
  t401 = extract<31:24>(v2057)
  t402 = extract<23:16>(v2057)
  t403 = extract<15:8>(v2057)
  t404 = extract<63:56>(v2805)
  t405 = extract<55:48>(v2805)
  t406 = extract<47:40>(v2805)
  t407 = extract<39:32>(v2805)
  t408 = extract<31:24>(v2805)
  t409 = extract<23:16>(v2805)
  t410 = extract<15:8>(v2805)
  t411 = extract<63:56>(v2955)
  t412 = extract<55:48>(v2955)
  t413 = extract<47:40>(v2955)
  t414 = extract<39:32>(v2955)
  t415 = extract<31:24>(v2955)
  t416 = extract<23:16>(v2955)
  t417 = extract<15:8>(v2955)
  t418 = extract<63:56>(v2916)
  t419 = extract<55:48>(v2916)
  t420 = extract<47:40>(v2916)
  t421 = extract<39:32>(v2916)
  t422 = extract<31:24>(v2916)
  t423 = extract<23:16>(v2916)
  t424 = extract<15:8>(v2916)
  t425 = extract<63:56>(v2993)
  t426 = extract<55:48>(v2993)
  t427 = extract<47:40>(v2993)
  t428 = extract<39:32>(v2993)
  t429 = extract<31:24>(v2993)
  t430 = extract<23:16>(v2993)
  t431 = extract<15:8>(v2993)
  t432 = extract<63:56>(v3006)
  t433 = extract<55:48>(v3006)
  t434 = extract<47:40>(v3006)
  t435 = extract<39:32>(v3006)
  t436 = extract<31:24>(v3006)
  t437 = extract<23:16>(v3006)
  t438 = extract<15:8>(v3006)
  t439 = extract<63:56>(v3019)
  t440 = extract<55:48>(v3019)
  t441 = extract<47:40>(v3019)
  t442 = extract<39:32>(v3019)
  t443 = extract<31:24>(v3019)
  t444 = extract<23:16>(v3019)
  t445 = extract<15:8>(v3019)
  t446 = extract<63:56>(v3045)
  t447 = extract<55:48>(v3045)
  t448 = extract<47:40>(v3045)
  t449 = extract<39:32>(v3045)
  t450 = extract<31:24>(v3045)
  t451 = extract<23:16>(v3045)
  t452 = extract<15:8>(v3045)
  t453 = extract<63:56>(v3071)
  t454 = extract<55:48>(v3071)
  t455 = extract<47:40>(v3071)
  t456 = extract<39:32>(v3071)
  t457 = extract<31:24>(v3071)
  t458 = extract<23:16>(v3071)
  t459 = extract<15:8>(v3071)
  t460 = extract<63:56>(v3084)
  t461 = extract<55:48>(v3084)
  t462 = extract<47:40>(v3084)
  t463 = extract<39:32>(v3084)
  t464 = extract<31:24>(v3084)
  t465 = extract<23:16>(v3084)
  t466 = extract<15:8>(v3084)
  t467 = extract<63:56>(v3412)
  t468 = extract<55:48>(v3412)
  t469 = extract<47:40>(v3412)
  t470 = extract<39:32>(v3412)
  t471 = extract<31:24>(v3412)
  t472 = extract<23:16>(v3412)
  t473 = extract<15:8>(v3412)
  t474 = extract<31:0>(v2831)
  t475 = (v3687 & 0x7fffff)
  t476 = extract<31:0>((0x30 + v2831))
  t477 = (v3698 & 0x7fffff)
  t478 = extract<63:56>(v2831)
  t479 = extract<55:48>(v2831)
  t480 = extract<47:40>(v2831)
  t481 = extract<39:32>(v2831)
  t482 = extract<31:24>(v2831)
  t483 = extract<23:16>(v2831)
  t484 = extract<15:8>(v2831)
  t485 = extract<63:56>(v3724)
  t486 = extract<55:48>(v3724)
  t487 = extract<47:40>(v3724)
  t488 = extract<39:32>(v3724)
  t489 = extract<31:24>(v3724)
  t490 = extract<23:16>(v3724)
  t491 = extract<15:8>(v3724)
  t492 = extract<31:0>(v3724)
  t493 = (v3742 & 0x7fffff)
  t494 = (v3701 - v3690)
  t495 = (v3761 + zext<?>(v3755))
  t496 = (v3764 & 0x7fffff)
  t497 = extract<63:56>(v3799)
  t498 = extract<55:48>(v3799)
  t499 = extract<47:40>(v3799)
  t500 = extract<39:32>(v3799)
  t501 = extract<31:24>(v3799)
  t502 = extract<23:16>(v3799)
  t503 = extract<15:8>(v3799)
  t504 = (v3789 - v3745)
  t505 = (extract<31:0>(v3799) + zext<?>(v3819))
  t506 = extract<31:0>(v3947)
  t507 = (v3951 & 0x7fffff)
  t508 = extract<63:56>(v3972)
  t509 = extract<55:48>(v3972)
  t510 = extract<47:40>(v3972)
  t511 = extract<39:32>(v3972)
  t512 = extract<31:24>(v3972)
  t513 = extract<23:16>(v3972)
  t514 = extract<15:8>(v3972)
  t515 = -(v3962)
  t516 = extract<31:0>((v4032 + v3979))
  t517 = (v4034 & 0x7fffff)
  t518 = extract<63:56>(v4092)
  t519 = extract<55:48>(v4092)
  t520 = extract<47:40>(v4092)
  t521 = extract<39:32>(v4092)
  t522 = extract<31:24>(v4092)
  t523 = extract<23:16>(v4092)
  t524 = extract<15:8>(v4092)
  t525 = (extract<31:0>(v4131) & extract<31:0>(v4032))
  t526 = -(v4082)
  t527 = (extract<31:0>(v4179) | v4133)
  t528 = (v4181 + extract<31:0>(v4092))
  t529 = extract<31:0>(v4293)
  t530 = extract<31:0>(v4357)
  t531 = (v4407 - v4416)
  t532 = extract<31:0>(v4433)
  t533 = ((v4431 == 1) ? 0x1 : 0x0)
  t534 = extract<63:56>(v4278)
  t535 = extract<55:48>(v4278)
  t536 = extract<47:40>(v4278)
  t537 = extract<39:32>(v4278)
  t538 = extract<31:24>(v4278)
  t539 = extract<23:16>(v4278)
  t540 = extract<15:8>(v4278)
  t541 = extract<31:0>(v4473)
  t542 = extract<63:56>(v4414)
  t543 = extract<55:48>(v4414)
  t544 = extract<47:40>(v4414)
  t545 = extract<39:32>(v4414)
  t546 = extract<31:24>(v4414)
  t547 = extract<23:16>(v4414)
  t548 = extract<15:8>(v4414)
  t549 = (v4527 - v4534)
  t550 = extract<31:0>(v4581)
  t551 = extract<31:0>(v4553)
  t552 = (v4630 - v4637)
  t553 = ((v4645 == 1) ? 0x1 : 0x0)
  t554 = extract<31:0>(v4649)
  t555 = (((v4549 == 1) ? 0x1 : 0x0) & ((v4431 == 1) ? 0x1 : 0x0))
  t556 = zext<?>(v4658)
  t557 = (v4659 & extract<31:0>(v4649))
  t558 = extract<63:56>(v3947)
  t559 = extract<55:48>(v3947)
  t560 = extract<47:40>(v3947)
  t561 = extract<39:32>(v3947)
  t562 = extract<31:24>(v3947)
  t563 = extract<23:16>(v3947)
  t564 = extract<15:8>(v3947)
  t565 = extract<31:0>((0x4 + v3947))
  t566 = (v4821 & 0x7fffff)
  t567 = (v4826 - 0x4)
  t568 = (extract<31:0>(v4851) + extract<31:0>(v4849))
  t569 = (v4853 & 0x7fffff)
  t570 = (extract<31:0>(v4892) & extract<31:0>(v4849))
  t571 = (v4894 + extract<31:0>(v4092))
  t572 = extract<63:56>(v4727)
  t573 = extract<55:48>(v4727)
  t574 = extract<47:40>(v4727)
  t575 = extract<39:32>(v4727)
  t576 = extract<31:24>(v4662)
  t577 = extract<23:16>(v4662)
  t578 = extract<15:8>(v4662)
  t579 = extract<31:0>((0x8 + v6153))
  t580 = (v6155 & 0x7fffff)
  t581 = (v6160 - 0x8)
  t582 = (extract<31:0>(v6185) + extract<31:0>(v6183))
  t583 = (v6187 & 0x7fffff)
  t584 = (extract<31:0>(v6226) & extract<31:0>(v6183))
  t585 = (v6228 + extract<31:0>(v4092))
  t586 = extract<31:0>((0x28 + v6329))
  t587 = (v6367 & 0x7fffff)
  t588 = (v6372 - 0x28)
  t589 = (extract<31:0>(v6397) + extract<31:0>(v6395))
  t590 = (v6399 & 0x7fffff)
  t591 = (extract<31:0>(v6438) & extract<31:0>(v6395))
  t592 = (v6440 + extract<31:0>(v3799))
  t593 = extract<63:56>(v6631)
  t594 = extract<55:48>(v6631)
  t595 = extract<47:40>(v6631)
  t596 = extract<39:32>(v6631)
  t597 = extract<31:24>(v6631)
  t598 = extract<23:16>(v6631)
  t599 = extract<15:8>(v6631)
  t600 = extract<31:0>(v7411)
  t601 = extract<31:0>(v7992)
  t602 = extract<31:0>(v9066)
  t603 = extract<31:0>(v9122)
  t604 = extract<63:56>(v9163)
  t605 = extract<55:48>(v9163)
  t606 = extract<47:40>(v9163)
  t607 = extract<39:32>(v9163)
  t608 = extract<31:24>(v9163)
  t609 = extract<23:16>(v9163)
  t610 = extract<15:8>(v9163)
  t611 = extract<31:0>((v9192 + v8804))
  t612 = (v9225 & 0x7fffff)
  t613 = (0x1ff000 - v9228)
  t614 = (extract<31:0>(v9258) + extract<31:0>(v9280))
  t615 = (0xfffe00 + v9282)
  t616 = (extract<31:0>(v9323) + 0x1)
  t617 = (v9291 & 0x7fffff)
  t618 = (0x7ffe00 - v9339)
  t619 = (v9282 & 0x7fffff)
  t620 = (extract<31:0>(v9378) & extract<31:0>(v9280))
  t621 = (v9380 | extract<31:0>(v9362))
  t622 = (v9388 + v9330)
  t623 = extract<63:56>(v9669)
  t624 = extract<55:48>(v9669)
  t625 = extract<47:40>(v9669)
  t626 = extract<39:32>(v9669)
  t627 = extract<31:24>(v9669)
  t628 = extract<23:16>(v9669)
  t629 = extract<15:8>(v9669)
  t630 = extract<63:56>(v9863)
  t631 = extract<55:48>(v9863)
  t632 = extract<47:40>(v9863)
  t633 = extract<39:32>(v9863)
  t634 = extract<31:24>(v9863)
  t635 = extract<23:16>(v9863)
  t636 = extract<15:8>(v9863)
  t637 = extract<63:56>(v10073)
  t638 = extract<55:48>(v10073)
  t639 = extract<47:40>(v10073)
  t640 = extract<39:32>(v10073)
  t641 = extract<31:24>(v10073)
  t642 = extract<23:16>(v10073)
  t643 = extract<15:8>(v10073)
  t644 = (extract<31:0>(v10138) & extract<31:0>(v4649))
  t645 = extract<31:0>((v10649 + v10399))
  t646 = (v10722 & 0x7fffff)
  t647 = (0x7fb669 - v10725)
  t648 = (extract<31:0>(v10753) + extract<31:0>(v10775))
  t649 = (0x2ff + v10777)
  t650 = (0x7fffff & v10786)
  t651 = extract<31:0>(v10824)
  t652 = (0x2ff - v10795)
  t653 = extract<63:56>(v10883)
  t654 = extract<55:48>(v10883)
  t655 = extract<47:40>(v10883)
  t656 = extract<39:32>(v10883)
  t657 = extract<31:24>(v10883)
  t658 = extract<23:16>(v10883)
  t659 = extract<15:8>(v10883)
  t660 = extract<63:56>(v10896)
  t661 = extract<55:48>(v10896)
  t662 = extract<47:40>(v10896)
  t663 = extract<39:32>(v10896)
  t664 = extract<31:24>(v10896)
  t665 = extract<23:16>(v10896)
  t666 = extract<15:8>(v10896)
  t667 = extract<63:56>(v10920)
  t668 = extract<55:48>(v10920)
  t669 = extract<47:40>(v10920)
  t670 = extract<39:32>(v10920)
  t671 = extract<31:24>(v10920)
  t672 = extract<23:16>(v10920)
  t673 = extract<15:8>(v10920)
  t674 = (v10777 & 0x7fffff)
  t675 = (extract<31:0>(v10975) & extract<31:0>(v10775))
  t676 = (v10977 | extract<31:0>(v10959))
  t677 = (v10985 + v10831)
  t678 = extract<63:56>(v11617)
  t679 = extract<55:48>(v11617)
  t680 = extract<47:40>(v11617)
  t681 = extract<39:32>(v11617)
  t682 = extract<31:24>(v11617)
  t683 = extract<23:16>(v11617)
  t684 = extract<15:8>(v11617)
  t685 = extract<63:56>(v11621)
  t686 = extract<55:48>(v11621)
  t687 = extract<47:40>(v11621)
  t688 = extract<39:32>(v11621)
  t689 = extract<31:24>(v11621)
  t690 = extract<23:16>(v11621)
  t691 = extract<15:8>(v11621)
  t692 = extract<63:56>(v11641)
  t693 = extract<55:48>(v11641)
  t694 = extract<47:40>(v11641)
  t695 = extract<39:32>(v11641)
  t696 = extract<31:24>(v11641)
  t697 = extract<23:16>(v11641)
  t698 = extract<15:8>(v11641)
  t699 = extract<63:56>(v11637)
  t700 = extract<55:48>(v11637)
  t701 = extract<47:40>(v11637)
  t702 = extract<39:32>(v11637)
  t703 = extract<31:24>(v11637)
  t704 = extract<23:16>(v11637)
  t705 = extract<15:8>(v11637)
  t706 = extract<63:56>(v11595)
  t707 = extract<55:48>(v11595)
  t708 = extract<47:40>(v11595)
  t709 = extract<39:32>(v11595)
  t710 = extract<31:24>(v11595)
  t711 = extract<23:16>(v11595)
  t712 = extract<15:8>(v11595)
  t713 = extract<63:56>(v11651)
  t714 = extract<55:48>(v11651)
  t715 = extract<47:40>(v11651)
  t716 = extract<39:32>(v11651)
  t717 = extract<31:24>(v11651)
  t718 = extract<23:16>(v11651)
  t719 = extract<15:8>(v11651)
  t720 = extract<63:56>(v11629)
  t721 = extract<55:48>(v11629)
  t722 = extract<47:40>(v11629)
  t723 = extract<39:32>(v11629)
  t724 = extract<31:24>(v11629)
  t725 = extract<23:16>(v11629)
  t726 = extract<15:8>(v11629)
  t727 = (extract<31:0>(v11825) * 0xffffffc9)
  t728 = extract<31:0>(v11851)
  t729 = extract<31:0>(v11884)
  t730 = (v11956 - v11923)
  t731 = (v11904 - v11948)
  t732 = extract<63:56>(v11779)
  t733 = extract<55:48>(v11779)
  t734 = extract<47:40>(v11779)
  t735 = extract<39:32>(v11779)
  t736 = extract<31:24>(v11779)
  t737 = extract<23:16>(v11779)
  t738 = extract<15:8>(v11779)
  t739 = (v3488 + extract<7:0>(v12033))
  t740 = ((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t741 = (((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t742 = ((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t743 = (((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t744 = ((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t745 = (((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t746 = ((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t747 = (((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t748 = ((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t749 = (((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t750 = ((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t751 = (((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t752 = ((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t753 = (((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t754 = ((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t755 = (((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t756 = ((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t757 = (((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t758 = ((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t759 = (((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t760 = ((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t761 = (((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t762 = ((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t763 = (((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t764 = ((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t765 = (((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t766 = ((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t767 = (((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t768 = ((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t769 = (((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t770 = ((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t771 = (((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t772 = ((((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t773 = (((((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t774 = ((((((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t775 = (((((((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t776 = ((((((((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t777 = (((((((((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t778 = ((((((((((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
  t779 = (((((((((((((((((((((((((((((((((((((((((v3488 + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033)) + extract<7:0>(v12033))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181144a1b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180879582: mov rbp, rsp
    rbp = v2770;

    // 0x18087958c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180879597: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808795a3: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1808795af: mov r10, qword ptr [r12 + 0xb8]
    r10 = v2054;

    // 0x1808795c0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1808795e8: mov rbx, rsi
    rbx = v2863;

    // 0x180879605: mov r8, rsi
    r8 = v2895;

    // 0x180879613: mov r15, rsi
    r15 = v2910;

    // 0x180879616: mov r14, rsi
    r14 = v2910;

    // 0x180879619: sub r15, r10
    r15 = t1;

    // 0x18087963a: add rcx, r10
    rcx = t2;

    // 0x18087963d: add rcx, rax
    rcx = t3;

    // 0x180879640: mov rsi, rcx
    rsi = v2955;

    // 0x18087964a: lea rax, [rdi + r15]
    rax = t4;

    // 0x180879655: imul rax, r8
    rax = v2976;

    // 0x180879659: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180879665: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180879674: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180879683: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18087968f: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1808796aa: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1808796b9: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x180879704: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18087974f: mov r11, rcx
    r11 = v3218;

    // 0x180879759: mov rsi, rax
    rsi = v3209;

    // 0x180879772: mov r8, rdx
    r8 = v2835;

    // 0x18087978c: mov r14, rdi
    r14 = v3282;

    // 0x1808797c7: or rbx, rcx
    rbx = v3271;

    // 0x1808797d1: lea rdx, [r11 + r15]
    rdx = t5;

    // 0x1808797e3: add r11, r10
    r11 = t6;

    // 0x1808797e6: add r11, rsi
    r11 = t7;

    // 0x1808797f8: mov rdx, r9
    rdx = v3084;

    // 0x180879802: sub rdx, r9
    rdx = t8;

    // 0x180879805: mov r15, qword ptr [rbp - 0x18]
    r15 = v2895;

    // 0x180879809: mov rsi, r15
    rsi = v3456;

    // 0x18087980c: imul rsi, rdx
    rsi = v3448;

    // 0x180879810: sub rdi, rsi
    rdi = t9;

    // 0x180879813: add rsi, r9
    rsi = t10;

    // 0x18087982a: add rsi, rdx
    rsi = t11;

    // 0x180879837: add rax, rsi
    rax = t12;

    // 0x18087985f: mov rdi, rsi
    rdi = v3559;

    // 0x1808798a4: mov r14, rcx
    r14 = v3271;

    // 0x1808798ab: add rsi, r8
    rsi = v3626;

    // 0x1808798ae: imul rax, r15
    rax = v3510;

    // 0x1808798b2: mov r8, rdi
    r8 = v3567;

    // 0x1808798b5: sub r8, rax
    r8 = t13;

    // 0x1808798b8: add rax, r9
    rax = t14;

    // 0x1808798c8: mov r9d, r10d
    r9 = t15;

    // 0x1808798cb: and r9d, ebx
    r9 = t16;

    // 0x1808798ce: lea edx, [r10 + 0x30]
    rdx = t17;

    // 0x1808798d2: and edx, ebx
    rdx = t18;

    // 0x1808798d4: mov rdi, r10
    rdi = v2831;

    // 0x1808798d7: mov r11, r10
    r11 = v2831;

    // 0x1808798de: shr rdi, 0x17
    rdi = t19;

    // 0x1808798e9: mov r10d, edi
    r10 = t20;

    // 0x1808798ec: and r10d, ebx
    r10 = t21;

    // 0x1808798f2: mov r9d, edi
    r9 = t22;

    // 0x1808798f5: adc r9d, 0
    r9 = t23;

    // 0x1808798f9: mov r15d, r9d
    r15 = t23;

    // 0x1808798fc: shl r9, 0x17
    r9 = t24;

    // 0x180879900: or rdx, r9
    rdx = t25;

    // 0x180879903: and r15d, ebx
    r15 = t26;

    // 0x180879906: mov r9, r11
    r9 = v3711;

    // 0x180879909: shr r9, 0x2e
    r9 = t27;

    // 0x180879917: adc r9d, 0
    r9 = t28;

    // 0x18087991f: shl r9, 0x2e
    r9 = t29;

    // 0x18087992d: and rdx, r8
    rdx = t30;

    // 0x180879937: sub rdx, rcx
    rdx = t31;

    // 0x18087993a: add rdx, r9
    rdx = t32;

    // 0x18087997c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3045;

    // 0x180879980: imul r14, rcx
    r14 = t33;

    // 0x180879984: mov ecx, r14d
    rcx = t34;

    // 0x180879987: sub ecx, edi
    rcx = t34;

    // 0x180879989: and ecx, edx
    rcx = t35;

    // 0x18087998b: mov rdx, r14
    rdx = v3947;

    // 0x18087998e: shr rdx, 0x17
    rdx = t36;

    // 0x180879992: mov rax, rdx
    rax = v3972;

    // 0x180879999: mov rsi, rdi
    rsi = v3922;

    // 0x1808799ae: seta r9b
    r9 = t37;

    // 0x1808799b2: lea r10d, [r9 + rax]
    r10 = t38;

    // 0x1808799bd: mov r12d, r10d
    r12 = t38;

    // 0x1808799c0: sub r12d, esi
    r12 = t38;

    // 0x1808799c3: sub r12d, edx
    r12 = t38;

    // 0x1808799c6: mov eax, r12d
    rax = t38;

    // 0x1808799c9: shl r12, 0x17
    r12 = t39;

    // 0x1808799cd: or rcx, r12
    rcx = t40;

    // 0x1808799d0: and eax, ebx
    rax = t41;

    // 0x1808799d2: mov r11, r14
    r11 = v3947;

    // 0x1808799d5: shr r11, 0x2e
    r11 = t42;

    // 0x1808799eb: sete r12b
    r12 = t43;

    // 0x1808799ef: and r12d, r9d
    r12 = t44;

    // 0x1808799fd: seta r9b
    r9 = t45;

    // 0x180879a01: or r9d, r12d
    r9 = t46;

    // 0x180879a1b: add r9d, r11d
    r9 = t47;

    // 0x180879a1e: sub r9d, r10d
    r9 = t47;

    // 0x180879a21: shl r9, 0x2e
    r9 = t48;

    // 0x180879a25: and rcx, r8
    rcx = t49;

    // 0x180879a28: or rcx, r9
    rcx = t50;

    // 0x180879a35: mov r9, rcx
    r9 = v4267;

    // 0x180879a38: mov r8, rcx
    r8 = v4267;

    // 0x180879a3b: xor r9, r11
    r9 = t51;

    // 0x180879a3e: imul r9, r11
    r9 = t52;

    // 0x180879a42: mov rdx, r9
    rdx = v4287;

    // 0x180879a45: shr rdx, 0x3c
    rdx = t53;

    // 0x180879a49: mov r13, qword ptr [rbp - 0x28]
    r13 = v3269;

    // 0x180879a56: mov rax, r9
    rax = v4287;

    // 0x180879a5b: shr rax, cl
    rax = t54;

    // 0x180879a5e: mov ecx, edx
    rcx = t55;

    // 0x180879a60: shr rax, cl
    rax = t56;

    // 0x180879a6d: mov r10, r8
    r10 = v4278;

    // 0x180879a70: xor r10, rsi
    r10 = t57;

    // 0x180879a73: imul r10, rsi
    r10 = t58;

    // 0x180879a77: mov rdx, r10
    rdx = v4351;

    // 0x180879a7a: shr rdx, 0x3c
    rdx = t59;

    // 0x180879a7e: mov r12, r10
    r12 = v4351;

    // 0x180879a83: shr r12, cl
    r12 = t60;

    // 0x180879a86: mov ecx, edx
    rcx = t61;

    // 0x180879a88: shr r12, cl
    r12 = t62;

    // 0x180879a8b: xor rax, r9
    rax = t63;

    // 0x180879a8e: imul rax, r11
    rax = t64;

    // 0x180879a92: xor r12, r10
    r12 = t65;

    // 0x180879a95: imul r12, rsi
    r12 = t66;

    // 0x180879a99: xor r12, rax
    r12 = t67;

    // 0x180879a9c: mov r11, rax
    r11 = v4392;

    // 0x180879aae: sete cl
    rcx = t68;

    // 0x180879ab1: mov r10d, ecx
    r10 = t69;

    // 0x180879acb: mov rsi, r8
    rsi = v4278;

    // 0x180879ace: xor rsi, rax
    rsi = t70;

    // 0x180879ad1: imul rsi, rax
    rsi = t71;

    // 0x180879ad5: mov rdx, rsi
    rdx = v4467;

    // 0x180879ad8: shr rdx, 0x3c
    rdx = t72;

    // 0x180879adc: mov r9, rsi
    r9 = v4467;

    // 0x180879ae4: shr r9, cl
    r9 = t73;

    // 0x180879ae7: mov ecx, edx
    rcx = t74;

    // 0x180879ae9: shr r9, cl
    r9 = t75;

    // 0x180879aec: xor r9, rsi
    r9 = t76;

    // 0x180879aef: imul r9, rax
    r9 = t77;

    // 0x180879af7: xor r9, r11
    r9 = t78;

    // 0x180879b09: sete cl
    rcx = t79;

    // 0x180879b0c: mov r12, rcx
    r12 = v4551;

    // 0x180879b20: xor r8, rax
    r8 = t80;

    // 0x180879b23: imul r8, rax
    r8 = t81;

    // 0x180879b27: mov rdx, r8
    rdx = v4575;

    // 0x180879b2a: shr rdx, 0x3c
    rdx = t82;

    // 0x180879b2e: mov r9, r8
    r9 = v4575;

    // 0x180879b33: shr r9, cl
    r9 = t83;

    // 0x180879b36: mov ecx, edx
    rcx = t84;

    // 0x180879b38: shr r9, cl
    r9 = t85;

    // 0x180879b3b: xor r9, r8
    r9 = t86;

    // 0x180879b3e: imul r9, rax
    r9 = t87;

    // 0x180879b42: mov eax, r12d
    rax = t88;

    // 0x180879b45: and al, r10b
    rax = t89;

    // 0x180879b48: xor r9, r11
    r9 = t90;

    // 0x180879b5d: sete cl
    rcx = t91;

    // 0x180879b66: movzx eax, al
    rax = t92;

    // 0x180879b69: and eax, ecx
    rax = t93;

    // 0x180879b6b: imul r15, rax
    r15 = t94;

    // 0x180879b6f: mov rdx, rax
    rdx = v4663;

    // 0x180879b72: add r15, qword ptr [rbp - 0x30]
    r15 = t95;

    // 0x180879b7d: mov rax, r14
    rax = v3947;

    // 0x180879b87: sub rax, rbx
    rax = t96;

    // 0x180879b94: imul rcx, qword ptr [rbp - 0x68]
    rcx = t97;

    // 0x180879ba0: add rcx, r10
    rcx = t98;

    // 0x180879ba3: imul rcx, rdx
    rcx = t99;

    // 0x180879ba7: mov rdi, rdx
    rdi = v4674;

    // 0x180879baa: add rcx, rax
    rcx = t100;

    // 0x180879bad: mov r11, qword ptr [rbp - 0x38]
    r11 = v3271;

    // 0x180879bcd: mov r15, qword ptr [rbp - 0x10]
    r15 = v3881;

    // 0x180879bd1: mov rcx, r15
    rcx = v4765;

    // 0x180879bf8: imul rdx, rdi
    rdx = t101;

    // 0x180879bfc: add rcx, rdx
    rcx = t102;

    // 0x180879c03: lea edx, [r14 + 4]
    rdx = t103;

    // 0x180879c0c: and edx, eax
    rdx = t104;

    // 0x180879c13: setb al
    rax = t105;

    // 0x180879c16: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3972;

    // 0x180879c1a: add esi, eax
    rsi = t106;

    // 0x180879c1c: mov r9, rsi
    r9 = v4854;

    // 0x180879c1f: shl r9, 0x17
    r9 = t107;

    // 0x180879c23: or rdx, r9
    rdx = t108;

    // 0x180879c2f: sete r9b
    r9 = t109;

    // 0x180879c33: and r9d, eax
    r9 = t110;

    // 0x180879c36: add r9d, dword ptr [rbp - 0x40]
    r9 = t111;

    // 0x180879c3a: shl r9, 0x2e
    r9 = t112;

    // 0x180879c48: and rdx, rax
    rdx = t113;

    // 0x180879c4b: or rdx, r9
    rdx = t114;

    // 0x180879c4e: mov rax, r10
    rax = v4713;

    // 0x180879c51: sub rax, rdx
    rax = t115;

    // 0x180879c54: sub rdx, rbx
    rdx = t116;

    // 0x180879c5b: imul rax, rdi
    rax = t117;

    // 0x180879c5f: add rax, rdx
    rax = t118;

    // 0x180879c6c: mov rsi, r15
    rsi = v4765;

    // 0x180879c6f: mov rax, r15
    rax = v4765;

    // 0x180879c9d: mov rdx, r15
    rdx = v5021;

    // 0x180879ca3: add rdx, qword ptr [rbp - 0x60]
    rdx = t119;

    // 0x180879ca7: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5039;

    // 0x180879cac: imul rcx, rdi
    rcx = t120;

    // 0x180879cb0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3559;

    // 0x180879cb4: sub rdi, rdx
    rdi = t121;

    // 0x180879cb7: add rdi, rcx
    rdi = t122;

    // 0x180879cba: add rdx, rbx
    rdx = t123;

    // 0x180879cde: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3431;

    // 0x180879cf5: mov r10, rbx
    r10 = v5118;

    // 0x180879d02: mov rcx, r11
    rcx = v5085;

    // 0x180879d35: or r13, r10
    r13 = v5255;

    // 0x180879d42: mov r10, rbx
    r10 = v5118;

    // 0x180879d96: or r13, r9
    r13 = v5412;

    // 0x180879da3: mov rax, r13
    rax = v5428;

    // 0x180879da6: xor rax, rdx
    rax = v5435;

    // 0x180879dad: mov rdi, rax
    rdi = v5446;

    // 0x180879db4: mov r10, qword ptr [rbp - 0x28]
    r10 = v3269;

    // 0x180879dbf: mov rsi, rax
    rsi = v5446;

    // 0x180879dd0: mov r14, rsi
    r14 = v5490;

    // 0x180879ddd: mov rsi, r13
    rsi = v5428;

    // 0x180879de0: xor rsi, rax
    rsi = v5499;

    // 0x180879de7: mov rdi, rsi
    rdi = v5510;

    // 0x180879dee: mov r9, rsi
    r9 = v5510;

    // 0x180879e0a: mov r12, r14
    r12 = v5543;

    // 0x180879e38: mov rdx, r13
    rdx = v5428;

    // 0x180879e3f: xor rdx, rax
    rdx = v5603;

    // 0x180879e46: mov rdi, rdx
    rdi = v5625;

    // 0x180879e4d: mov rsi, rdx
    rsi = v5625;

    // 0x180879e91: mov r11, rcx
    r11 = v5730;

    // 0x180879ea5: mov rdx, r13
    rdx = v5428;

    // 0x180879ea8: xor rdx, rax
    rdx = v5745;

    // 0x180879eaf: mov rdi, rdx
    rdi = v5756;

    // 0x180879eb6: mov rsi, rdx
    rsi = v5756;

    // 0x180879f00: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5097;

    // 0x180879f04: imul rcx, rax
    rcx = v5866;

    // 0x180879f08: mov rdx, rax
    rdx = v5859;

    // 0x180879f15: mov rax, qword ptr [rbp - 0x58]
    rax = v3032;

    // 0x180879f47: mov rax, r14
    rax = v5933;

    // 0x180879f4a: sub rax, rbx
    rax = v5935;

    // 0x180879f4d: imul rax, rdx
    rax = v5937;

    // 0x180879f51: mov r15, rdx
    r15 = v5872;

    // 0x180879f65: mov rsi, rdx
    rsi = v5964;

    // 0x180879f68: mov r8, qword ptr [rbp - 0x60]
    r8 = v2831;

    // 0x180879f6c: sub rsi, r8
    rsi = t124;

    // 0x180879f6f: add rsi, rbx
    rsi = v5976;

    // 0x180879f72: add rsi, rax
    rsi = t125;

    // 0x180879f75: add rdx, qword ptr [rbp - 0xe0]
    rdx = t126;

    // 0x180879f7c: mov r12, qword ptr [rbp - 0x18]
    r12 = v2895;

    // 0x180879f80: imul rsi, r12
    rsi = v5992;

    // 0x180879f84: sub rdx, rsi
    rdx = t127;

    // 0x180879f87: add rcx, r8
    rcx = t128;

    // 0x180879f8a: mov rbx, r8
    rbx = v5974;

    // 0x180879f8d: add rcx, rsi
    rcx = t129;

    // 0x180879f90: mov r13, qword ptr [rbp - 0x38]
    r13 = v3271;

    // 0x180879f98: add rcx, rdx
    rcx = v6032;

    // 0x180879fac: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3123;

    // 0x180879fb3: sub rax, r9
    rax = v6056;

    // 0x180879fc2: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3136;

    // 0x180879fc9: sbb rdx, r8
    rdx = v6079;

    // 0x180879fd4: add rax, r9
    rax = v6069;

    // 0x180879ff7: mov rax, qword ptr [rbp - 0x120]
    rax = v3947;

    // 0x180879ffe: lea ecx, [rax + 8]
    rcx = t130;

    // 0x18087a006: and ecx, edi
    rcx = t131;

    // 0x18087a00d: setb al
    rax = t132;

    // 0x18087a010: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3972;

    // 0x18087a014: add esi, eax
    rsi = t133;

    // 0x18087a016: mov rdx, rsi
    rdx = v6188;

    // 0x18087a019: shl rdx, 0x17
    rdx = t134;

    // 0x18087a01d: or rcx, rdx
    rcx = t135;

    // 0x18087a028: sete dl
    rdx = t136;

    // 0x18087a02b: and edx, eax
    rdx = t137;

    // 0x18087a02d: add edx, dword ptr [rbp - 0x40]
    rdx = t138;

    // 0x18087a030: shl rdx, 0x2e
    rdx = t139;

    // 0x18087a03e: and rcx, rsi
    rcx = t140;

    // 0x18087a041: or rcx, rdx
    rcx = t141;

    // 0x18087a044: mov rax, r14
    rax = v5933;

    // 0x18087a047: sub rax, rcx
    rax = t142;

    // 0x18087a04a: mov rdx, r11
    rdx = v5874;

    // 0x18087a04d: sub rcx, r11
    rcx = t143;

    // 0x18087a050: mov r9, qword ptr [rbp - 0x70]
    r9 = v4727;

    // 0x18087a054: imul rax, r9
    rax = t144;

    // 0x18087a058: add rax, rcx
    rax = t145;

    // 0x18087a05f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5085;

    // 0x18087a06a: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3218;

    // 0x18087a074: mov rax, rbx
    rax = v6030;

    // 0x18087a077: sub r11, rbx
    r11 = t146;

    // 0x18087a07a: imul r11, r15
    r11 = v6331;

    // 0x18087a07e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3412;

    // 0x18087a085: sub rbx, rdx
    rbx = t147;

    // 0x18087a088: mov r15, rdx
    r15 = v6278;

    // 0x18087a08b: add rbx, r11
    rbx = t148;

    // 0x18087a08e: imul rbx, r12
    rbx = v6355;

    // 0x18087a092: lea ecx, [rax + 0x28]
    rcx = t149;

    // 0x18087a095: mov r8, rax
    r8 = v6329;

    // 0x18087a098: and ecx, edi
    rcx = t150;

    // 0x18087a09f: setb al
    rax = t151;

    // 0x18087a0a2: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3724;

    // 0x18087a0a9: add edi, eax
    rdi = t152;

    // 0x18087a0ab: mov rdx, rdi
    rdx = v6400;

    // 0x18087a0ae: shl rdx, 0x17
    rdx = t153;

    // 0x18087a0b2: or rcx, rdx
    rcx = t154;

    // 0x18087a0bd: sete dl
    rdx = t155;

    // 0x18087a0c0: and edx, eax
    rdx = t156;

    // 0x18087a0c2: add edx, dword ptr [rbp - 0xb0]
    rdx = t157;

    // 0x18087a0c8: shl rdx, 0x2e
    rdx = t158;

    // 0x18087a0cc: and rcx, rsi
    rcx = t159;

    // 0x18087a0cf: mov rdi, rsi
    rdi = v6252;

    // 0x18087a0d2: or rcx, rdx
    rcx = t160;

    // 0x18087a0d5: mov rax, rcx
    rax = v6473;

    // 0x18087a0d8: sub rax, r15
    rax = t161;

    // 0x18087a0db: lea rdx, [rbx + r15]
    rdx = t162;

    // 0x18087a0df: mov rsi, r14
    rsi = v5933;

    // 0x18087a0e2: sub rsi, rcx
    rsi = t163;

    // 0x18087a0e5: imul rsi, r9
    rsi = t164;

    // 0x18087a0e9: add rax, rsi
    rax = t165;

    // 0x18087a0ec: mov r14, rsi
    r14 = v6502;

    // 0x18087a0ef: sub rax, rbx
    rax = t166;

    // 0x18087a0f2: mov r9, r13
    r9 = v6040;

    // 0x18087a10a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3209;

    // 0x18087a121: add rax, r11
    rax = t167;

    // 0x18087a124: add rdx, r8
    rdx = t168;

    // 0x18087a127: sub rcx, rdx
    rcx = t169;

    // 0x18087a12a: mov rsi, rdx
    rsi = v6569;

    // 0x18087a12d: add rcx, r14
    rcx = t170;

    // 0x18087a130: imul rax, r12
    rax = v6561;

    // 0x18087a134: sub rcx, rax
    rcx = t171;

    // 0x18087a141: add rdx, rcx
    rdx = t172;

    // 0x18087a144: add rsi, rax
    rsi = t173;

    // 0x18087a14b: mov r11, r9
    r11 = v6524;

    // 0x18087a14e: add rsi, rdx
    rsi = v6617;

    // 0x18087a167: mov rax, r13
    rax = v6530;

    // 0x18087a179: mov rdx, rax
    rdx = v6689;

    // 0x18087a180: or r9, rdx
    r9 = v6656;

    // 0x18087a183: mov rdx, r13
    rdx = v6530;

    // 0x18087a19d: mov rax, r9
    rax = v6706;

    // 0x18087a1ad: or rax, rsi
    rax = v6764;

    // 0x18087a1b7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3058;

    // 0x18087a1c1: imul rax, r12
    rax = v6791;

    // 0x18087a1d7: mov rdx, r13
    rdx = v6530;

    // 0x18087a1ee: or r8, rdx
    r8 = v6814;

    // 0x18087a1f3: mov rdx, r13
    rdx = v6530;

    // 0x18087a209: add r8, rdx
    r8 = v6919;

    // 0x18087a216: add r8, rax
    r8 = v6943;

    // 0x18087a22a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3149;

    // 0x18087a231: mov rax, r11
    rax = v6976;

    // 0x18087a234: xor rax, r9
    rax = v6974;

    // 0x18087a23b: mov r8, rax
    r8 = v6987;

    // 0x18087a24b: mov rdx, rax
    rdx = v6987;

    // 0x18087a266: mov rsi, r11
    rsi = v6976;

    // 0x18087a269: xor rsi, rax
    rsi = v7044;

    // 0x18087a270: mov r8, rsi
    r8 = v7055;

    // 0x18087a277: mov rdi, rsi
    rdi = v7055;

    // 0x18087a293: mov r15, r11
    r15 = v6976;

    // 0x18087a296: xor r15, r10
    r15 = v7092;

    // 0x18087a29d: mov r8, r15
    r8 = v7103;

    // 0x18087a2a4: mov r9, r15
    r9 = v7103;

    // 0x18087a2cd: mov rsi, r11
    rsi = v6976;

    // 0x18087a2d0: xor rsi, rax
    rsi = v7165;

    // 0x18087a2d7: mov r8, rsi
    r8 = v7176;

    // 0x18087a2de: mov r10, rsi
    r10 = v7176;

    // 0x18087a33a: xor r11, r9
    r11 = v7289;

    // 0x18087a341: mov r8, r11
    r8 = v7298;

    // 0x18087a348: mov r15, r11
    r15 = v7298;

    // 0x18087a377: mov rdi, rcx
    rdi = v7363;

    // 0x18087a388: mov r10, qword ptr [rbp - 0x50]
    r10 = v3431;

    // 0x18087a38c: mov r9, r10
    r9 = v7385;

    // 0x18087a38f: xor r9, rsi
    r9 = v7383;

    // 0x18087a396: mov r8, r9
    r8 = v7396;

    // 0x18087a39d: mov rdx, r9
    rdx = v7396;

    // 0x18087a3a0: mov r14b, byte ptr [rbp - 0x80]
    r14 = t174;

    // 0x18087a3a4: mov ecx, r14d
    rcx = t175;

    // 0x18087a3c1: mov r9, r10
    r9 = v7385;

    // 0x18087a3c4: mov r11, r10
    r11 = v7385;

    // 0x18087a3c7: xor r9, rsi
    r9 = v7443;

    // 0x18087a3ce: mov r8, r9
    r8 = v7456;

    // 0x18087a3d5: mov r10, r9
    r10 = v7456;

    // 0x18087a3d8: mov ecx, r14d
    rcx = t176;

    // 0x18087a405: mov r10, r11
    r10 = v7447;

    // 0x18087a408: mov r15, r11
    r15 = v7447;

    // 0x18087a40b: xor r10, r9
    r10 = v7517;

    // 0x18087a412: mov r8, r10
    r8 = v7530;

    // 0x18087a419: mov rbx, r10
    rbx = v7530;

    // 0x18087a41c: mov ecx, r14d
    rcx = t177;

    // 0x18087a443: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3269;

    // 0x18087a447: mov r11, qword ptr [rbp - 0x18]
    r11 = v2895;

    // 0x18087a45c: sub r10, r12
    r10 = v7617;

    // 0x18087a45f: imul r10, rdi
    r10 = v7619;

    // 0x18087a473: mov r9, r15
    r9 = v7521;

    // 0x18087a476: mov rax, r15
    rax = v7521;

    // 0x18087a479: xor r9, rsi
    r9 = v7640;

    // 0x18087a480: mov r8, r9
    r8 = v7653;

    // 0x18087a487: mov r15, r9
    r15 = v7653;

    // 0x18087a48a: mov ecx, r14d
    rcx = t178;

    // 0x18087a4b6: mov rdi, rsi
    rdi = v7729;

    // 0x18087a4c3: xor rax, rsi
    rax = v7733;

    // 0x18087a4ca: mov r8, rax
    r8 = v7742;

    // 0x18087a4d1: mov r15, rax
    r15 = v7742;

    // 0x18087a4d4: mov ecx, r14d
    rcx = t179;

    // 0x18087a4f6: add r10, r12
    r10 = v7627;

    // 0x18087a513: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5428;

    // 0x18087a517: xor rdx, rax
    rdx = v7840;

    // 0x18087a51e: mov r8, rdx
    r8 = v7851;

    // 0x18087a525: mov r9, rdx
    r9 = v7851;

    // 0x18087a528: mov ecx, r14d
    rcx = t180;

    // 0x18087a546: add rsi, r10
    rsi = v7814;

    // 0x18087a559: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5872;

    // 0x18087a564: imul rax, rcx
    rax = v7925;

    // 0x18087a582: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4278;

    // 0x18087a589: xor rbx, r10
    rbx = t181;

    // 0x18087a58c: imul rbx, r10
    rbx = t182;

    // 0x18087a590: mov r8, rbx
    r8 = v7986;

    // 0x18087a593: shr r8, 0x3c
    r8 = t183;

    // 0x18087a597: mov r9, rbx
    r9 = v7986;

    // 0x18087a5a1: shr r9, cl
    r9 = t184;

    // 0x18087a5a4: mov ecx, r8d
    rcx = t185;

    // 0x18087a5a7: shr r9, cl
    r9 = t186;

    // 0x18087a5aa: xor r9, rbx
    r9 = t187;

    // 0x18087a5ad: imul r9, r10
    r9 = t188;

    // 0x18087a5b1: xor r9, qword ptr [rbp - 0x78]
    r9 = t189;

    // 0x18087a5b5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3271;

    // 0x18087a5c9: sub r9, rsi
    r9 = t190;

    // 0x18087a5cc: sub r9, rax
    r9 = t191;

    // 0x18087a5cf: sub r9, rdx
    r9 = v8076;

    // 0x18087a5dc: mov r14, r13
    r14 = v6530;

    // 0x18087a5df: xor r14, r10
    r14 = v8092;

    // 0x18087a5e6: mov r8, r14
    r8 = v8103;

    // 0x18087a5ed: mov rbx, r14
    rbx = v8103;

    // 0x18087a606: add r12, r9
    r12 = t192;

    // 0x18087a61a: mov r14, r13
    r14 = v6530;

    // 0x18087a61d: xor r14, r9
    r14 = v8157;

    // 0x18087a624: mov r8, r14
    r8 = v8168;

    // 0x18087a62b: mov r10, r14
    r10 = v8168;

    // 0x18087a641: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4727;

    // 0x18087a67a: mov rbx, r13
    rbx = v6530;

    // 0x18087a67d: xor rbx, r9
    rbx = v8271;

    // 0x18087a684: mov r8, rbx
    r8 = v8282;

    // 0x18087a68b: mov r14, rbx
    r14 = v8282;

    // 0x18087a6cd: mov r14, r13
    r14 = v6530;

    // 0x18087a6d0: xor r14, rbx
    r14 = v8368;

    // 0x18087a6d7: mov r8, r14
    r8 = v8379;

    // 0x18087a6de: mov r15, r14
    r15 = v8379;

    // 0x18087a71d: mov rdi, rcx
    rdi = v8464;

    // 0x18087a72e: xor r13, r9
    r13 = v8484;

    // 0x18087a735: mov r8, r13
    r8 = v8493;

    // 0x18087a73c: mov rbx, r13
    rbx = v8493;

    // 0x18087a75b: sub rbx, rdx
    rbx = v8552;

    // 0x18087a75e: sub rbx, r12
    rbx = v8560;

    // 0x18087a778: add rsi, rdx
    rsi = v8594;

    // 0x18087a77b: add rsi, r12
    rsi = v8602;

    // 0x18087a78f: add rax, rcx
    rax = v8620;

    // 0x18087a7a3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5428;

    // 0x18087a7a7: mov rsi, rdi
    rsi = v8653;

    // 0x18087a7aa: xor rsi, rdx
    rsi = v8651;

    // 0x18087a7b1: mov r8, rsi
    r8 = v8664;

    // 0x18087a7b8: mov rax, rsi
    rax = v8664;

    // 0x18087a7da: mov rcx, rdi
    rcx = v8653;

    // 0x18087a7dd: xor rcx, rdx
    rcx = v8710;

    // 0x18087a7e4: mov r8, rcx
    r8 = v8721;

    // 0x18087a7eb: mov rdi, rcx
    rdi = v8721;

    // 0x18087a7ee: mov rsi, rcx
    rsi = v8721;

    // 0x18087a824: mov r15, qword ptr [rbp - 0x58]
    r15 = v3032;

    // 0x18087a838: mov r9, r15
    r9 = v8804;

    // 0x18087a84a: mov rsi, rcx
    rsi = v8796;

    // 0x18087a867: mov r9, r15
    r9 = v8804;

    // 0x18087a8a8: or rax, r8
    rax = v8999;

    // 0x18087a8ab: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8051;

    // 0x18087a8af: or rcx, qword ptr [rbp - 0x128]
    rcx = v2863;

    // 0x18087a8b6: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5833;

    // 0x18087a8bd: or rdx, rcx
    rdx = v9015;

    // 0x18087a8c0: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5717;

    // 0x18087a8c7: or rdi, qword ptr [rbp - 0x160]
    rdi = v5584;

    // 0x18087a8ce: or rdi, rdx
    rdi = v9024;

    // 0x18087a8db: mov r10, qword ptr [rbp - 0x90]
    r10 = v4278;

    // 0x18087a8e2: mov r9, r10
    r9 = v9049;

    // 0x18087a8e5: xor r9, r8
    r9 = t193;

    // 0x18087a8e8: imul r9, r8
    r9 = t194;

    // 0x18087a8ec: mov rdx, r9
    rdx = v9060;

    // 0x18087a8ef: shr rdx, 0x3c
    rdx = t195;

    // 0x18087a8f3: mov rsi, r9
    rsi = v9060;

    // 0x18087a8f9: shr rsi, cl
    rsi = t196;

    // 0x18087a8fc: mov ecx, edx
    rcx = t197;

    // 0x18087a8fe: shr rsi, cl
    rsi = t198;

    // 0x18087a901: xor rsi, r9
    rsi = t199;

    // 0x18087a904: imul rsi, r8
    rsi = t200;

    // 0x18087a912: mov rcx, r10
    rcx = v9049;

    // 0x18087a915: xor rcx, r8
    rcx = t201;

    // 0x18087a918: imul rcx, r8
    rcx = t202;

    // 0x18087a91c: mov rdx, rcx
    rdx = v9116;

    // 0x18087a91f: shr rdx, 0x3c
    rdx = t203;

    // 0x18087a923: mov r9, rcx
    r9 = v9116;

    // 0x18087a926: mov r10, rcx
    r10 = v9116;

    // 0x18087a92c: shr r9, cl
    r9 = t204;

    // 0x18087a92f: mov ecx, edx
    rcx = t205;

    // 0x18087a931: shr r9, cl
    r9 = t206;

    // 0x18087a934: xor r9, r10
    r9 = t207;

    // 0x18087a937: imul r9, r8
    r9 = t208;

    // 0x18087a93b: xor r9, rsi
    r9 = t209;

    // 0x18087a94f: xor rcx, r9
    rcx = t210;

    // 0x18087a95c: add rdx, rcx
    rdx = t211;

    // 0x18087a95f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2805;

    // 0x18087a966: sub r14, rax
    r14 = t212;

    // 0x18087a977: lea ecx, [rdx + r15]
    rcx = t213;

    // 0x18087a97b: and ecx, esi
    rcx = t214;

    // 0x18087a97d: mov r11, r15
    r11 = v8804;

    // 0x18087a990: mov r8, rdx
    r8 = v9192;

    // 0x18087a993: shr r8, 0x17
    r8 = t215;

    // 0x18087a99b: seta sil
    rsi = t216;

    // 0x18087a99f: add r8d, esi
    r8 = t217;

    // 0x18087a9a2: add r11d, r8d
    r11 = t218;

    // 0x18087a9a5: mov ebx, r11d
    rbx = t218;

    // 0x18087a9a8: shl r11, 0x17
    r11 = t219;

    // 0x18087a9ac: or rcx, r11
    rcx = t220;

    // 0x18087a9b3: shr rdx, 0x2e
    rdx = t221;

    // 0x18087a9b7: add edx, r15d
    rdx = t222;

    // 0x18087a9ba: and ebx, r12d
    rbx = t223;

    // 0x18087a9c3: seta r11b
    r11 = t224;

    // 0x18087a9d1: sete r10b
    r10 = t225;

    // 0x18087a9d5: and r10d, esi
    r10 = t226;

    // 0x18087a9d8: or r10d, r11d
    r10 = t227;

    // 0x18087a9db: add r10d, edx
    r10 = t228;

    // 0x18087a9de: shl r10, 0x2e
    r10 = t229;

    // 0x18087a9ec: and rcx, rdx
    rcx = t230;

    // 0x18087a9ef: or rcx, r10
    rcx = t231;

    // 0x18087a9f2: sub rcx, rax
    rcx = t232;

    // 0x18087a9f5: add rax, rdi
    rax = v9006;

    // 0x18087a9f8: sub rcx, rdi
    rcx = v9428;

    // 0x18087a9fb: mov rdx, r14
    rdx = v9202;

    // 0x18087a9fe: sub rdx, rdi
    rdx = v9452;

    // 0x18087aa01: mov r12, qword ptr [rbp - 0x70]
    r12 = v8214;

    // 0x18087aa09: add rax, rcx
    rax = v9436;

    // 0x18087aa0c: sub rdx, rcx
    rdx = v9454;

    // 0x18087aa0f: mov r9, qword ptr [rbp - 0x78]
    r9 = v8464;

    // 0x18087aa17: add rdx, rax
    rdx = v9468;

    // 0x18087aa21: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2993;

    // 0x18087aa28: mov rax, qword ptr [rbp - 0x178]
    rax = v3071;

    // 0x18087aa2f: sub rdx, rax
    rdx = t233;

    // 0x18087aa32: mov r13, qword ptr [rbp - 0x48]
    r13 = v7363;

    // 0x18087aa36: or r13, qword ptr [rbp - 0x40]
    r13 = v7599;

    // 0x18087aa3a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7778;

    // 0x18087aa41: or r13, rdi
    r13 = v9523;

    // 0x18087aa44: mov rcx, r13
    rcx = v9532;

    // 0x18087aa47: imul rcx, rdx
    rcx = v9513;

    // 0x18087aa4b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3058;

    // 0x18087aa52: sub rsi, rax
    rsi = t234;

    // 0x18087aa55: add rax, rcx
    rax = t235;

    // 0x18087aa58: sub rsi, rcx
    rsi = t236;

    // 0x18087aa5b: sub rdx, rcx
    rdx = t237;

    // 0x18087aa5e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7935;

    // 0x18087aa62: mov rcx, rbx
    rcx = v9579;

    // 0x18087aa65: imul rcx, rsi
    rcx = v9563;

    // 0x18087aa69: add rax, rcx
    rax = t238;

    // 0x18087aa6c: sub rdx, rcx
    rdx = t239;

    // 0x18087aa6f: sub rsi, rcx
    rsi = t240;

    // 0x18087aa72: mov rcx, rdx
    rcx = v9595;

    // 0x18087aa75: mov r14, qword ptr [rbp - 0x10]
    r14 = v8051;

    // 0x18087aa7d: add rax, rcx
    rax = v9587;

    // 0x18087aa80: sub rsi, rcx
    rsi = v9603;

    // 0x18087aa83: sub rdx, rcx
    rdx = v9595;

    // 0x18087aa8a: add rax, rsi
    rax = v9619;

    // 0x18087aa8d: mov rcx, rdx
    rcx = v9635;

    // 0x18087aa90: sub rcx, rsi
    rcx = v9655;

    // 0x18087aa97: add rcx, rax
    rcx = v9647;

    // 0x18087aaab: mov r11, qword ptr [rbp - 0x28]
    r11 = v3269;

    // 0x18087aab2: mov r8, qword ptr [rbp - 0x180]
    r8 = v3006;

    // 0x18087aab9: sub r8, rcx
    r8 = t241;

    // 0x18087aac6: lea rax, [r8 + rdx]
    rax = t242;

    // 0x18087aaca: imul rax, r13
    rax = v9711;

    // 0x18087aace: mov r10, qword ptr [rbp - 0x188]
    r10 = v3019;

    // 0x18087aad5: sub r10, rcx
    r10 = t243;

    // 0x18087aad8: sub r10, rax
    r10 = t244;

    // 0x18087aadb: add r10, rdx
    r10 = t245;

    // 0x18087aade: mov rsi, rbx
    rsi = v9579;

    // 0x18087aae1: imul rsi, r10
    rsi = v9735;

    // 0x18087aae5: sub r8, rax
    r8 = t246;

    // 0x18087aae8: sub r8, rsi
    r8 = t247;

    // 0x18087aaeb: add r8, rdx
    r8 = t248;

    // 0x18087aaee: mov rdx, r8
    rdx = v9765;

    // 0x18087aaf1: add rax, rcx
    rax = t249;

    // 0x18087aaf4: sub r10, rsi
    r10 = t250;

    // 0x18087aaf7: add rax, rsi
    rax = t251;

    // 0x18087aafa: mov rcx, r8
    rcx = v9765;

    // 0x18087ab01: sub r10, rcx
    r10 = v9783;

    // 0x18087ab04: sub rdx, rcx
    rdx = v9773;

    // 0x18087ab07: add rax, rcx
    rax = v9791;

    // 0x18087ab0e: sub rdx, r10
    rdx = v9813;

    // 0x18087ab11: add rax, r10
    rax = v9821;

    // 0x18087ab1e: add rcx, rax
    rcx = t252;

    // 0x18087ab25: add rcx, rdx
    rcx = v9851;

    // 0x18087ab36: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6771;

    // 0x18087ab52: mov rsi, r11
    rsi = v9690;

    // 0x18087ab57: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2863;

    // 0x18087ab60: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3045;

    // 0x18087ab64: add rcx, r15
    rcx = t253;

    // 0x18087ab6f: or r11, rdi
    r11 = v9530;

    // 0x18087ab76: add rax, rcx
    rax = v9886;

    // 0x18087ab79: sub r15, rcx
    r15 = v9892;

    // 0x18087ab7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3431;

    // 0x18087ab80: add rcx, r15
    rcx = v9949;

    // 0x18087ab83: add r15, qword ptr [rbp - 0x120]
    r15 = t254;

    // 0x18087ab8a: imul rcx, rbx
    rcx = v9959;

    // 0x18087ab91: sub r15, rcx
    r15 = t255;

    // 0x18087ab94: mov rcx, r14
    rcx = v9613;

    // 0x18087ab97: or rcx, r12
    rcx = v9462;

    // 0x18087ab9a: or rcx, r9
    rcx = v9484;

    // 0x18087aba1: add r15, rax
    r15 = v9979;

    // 0x18087aba4: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2926;

    // 0x18087abab: sub rax, qword ptr [rbp - 0x60]
    rax = t256;

    // 0x18087abaf: add rax, qword ptr [rbp - 0x190]
    rax = t257;

    // 0x18087abb6: or r13, r14
    r13 = v9532;

    // 0x18087abb9: or r13, r12
    r13 = v10041;

    // 0x18087abbf: or r13, r9
    r13 = v10055;

    // 0x18087abc2: imul r13, rax
    r13 = v10033;

    // 0x18087abc6: add r13, qword ptr [rbp - 0x198]
    r13 = t258;

    // 0x18087abd1: mov rdi, qword ptr [rbp - 0x148]
    rdi = v8442;

    // 0x18087abde: mov rax, qword ptr [rbp - 0x38]
    rax = v3271;

    // 0x18087abec: mov rcx, rsi
    rcx = v9898;

    // 0x18087abf1: mov edx, dword ptr [rbp - 0x10c]
    rdx = t259;

    // 0x18087abf9: mov rax, qword ptr [rbp - 0x170]
    rax = v4551;

    // 0x18087ac00: and eax, dword ptr [rbp - 0x108]
    rax = t260;

    // 0x18087ac08: mov rdx, rax
    rdx = v10148;

    // 0x18087ac1a: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5730;

    // 0x18087ac23: mov rax, rcx
    rax = v10121;

    // 0x18087ac26: or rax, r11
    rax = v9930;

    // 0x18087ac29: or rax, rdx
    rax = v10155;

    // 0x18087ac2c: or rax, rsi
    rax = v10177;

    // 0x18087ac2f: or rax, rdi
    rax = v10200;

    // 0x18087ac3c: imul rcx, rax
    rcx = v10214;

    // 0x18087ac4e: mul rdx
    rax = v10231;

    // 0x18087ac51: add rdx, rcx
    rdx = v10216;

    // 0x18087ac6e: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3110;

    // 0x18087ac79: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3097;

    // 0x18087ac8b: add rdx, rsi
    rdx = v10274;

    // 0x18087ac8e: add rdx, rcx
    rdx = v10268;

    // 0x18087aca3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3149;

    // 0x18087acbc: mov rdx, r11
    rdx = v10331;

    // 0x18087acc3: add rdx, rcx
    rdx = v10327;

    // 0x18087acf1: add r12, r11
    r12 = v10362;

    // 0x18087acf4: mov r14, qword ptr [rbp - 0x100]
    r14 = v2818;

    // 0x18087ad0c: mov rax, r14
    rax = v10399;

    // 0x18087ad1e: mov rdx, rsi
    rdx = v10377;

    // 0x18087ad38: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6631;

    // 0x18087ad3f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6955;

    // 0x18087ad57: mov rax, r14
    rax = v10399;

    // 0x18087ad8e: add r13, r12
    r13 = v10602;

    // 0x18087ad91: add r13, rcx
    r13 = v10616;

    // 0x18087adb0: xor rax, qword ptr [rbp - 0x90]
    rax = t261;

    // 0x18087adc1: add rsi, rax
    rsi = t262;

    // 0x18087adc4: imul r13, qword ptr [rbp - 0x20]
    r13 = v10624;

    // 0x18087adc9: add rdi, r12
    rdi = v10391;

    // 0x18087add4: lea rax, [rdi + r13]
    rax = v10657;

    // 0x18087adea: lea ecx, [rsi + r14]
    rcx = t263;

    // 0x18087adee: and ecx, ebx
    rcx = t264;

    // 0x18087adf0: mov rax, r14
    rax = v10399;

    // 0x18087adfd: mov r9, rsi
    r9 = v10649;

    // 0x18087ae00: shr r9, 0x17
    r9 = t265;

    // 0x18087ae09: seta r10b
    r10 = t266;

    // 0x18087ae0d: add r9d, r10d
    r9 = t267;

    // 0x18087ae10: add eax, r9d
    rax = t268;

    // 0x18087ae13: and ebx, eax
    rbx = t269;

    // 0x18087ae15: shl rax, 0x17
    rax = t270;

    // 0x18087ae19: or rcx, rax
    rcx = t271;

    // 0x18087ae20: shr rsi, 0x2e
    rsi = t272;

    // 0x18087ae24: add esi, r14d
    rsi = t273;

    // 0x18087ae2c: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v2673;

    // 0x18087ae33: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8632;

    // 0x18087ae3d: mov r8, qword ptr [rbp - 0xf0]
    r8 = v9490;

    // 0x18087ae48: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9669;

    // 0x18087ae53: mov r8, qword ptr [rbp - 0x58]
    r8 = v9863;

    // 0x18087ae65: mov r8, qword ptr [rbp - 0x68]
    r8 = v10073;

    // 0x18087ae70: mov r8, qword ptr [rbp - 0x38]
    r8 = v10278;

    // 0x18087ae7b: mov r8, qword ptr [rbp - 0x60]
    r8 = v10302;

    // 0x18087ae86: seta al
    rax = t274;

    // 0x18087ae92: sete dl
    rdx = t275;

    // 0x18087ae95: and edx, r10d
    rdx = t276;

    // 0x18087ae98: or edx, eax
    rdx = t277;

    // 0x18087ae9a: add edx, esi
    rdx = t278;

    // 0x18087aea6: and rcx, rax
    rcx = t279;

    // 0x18087aea9: shl rdx, 0x2e
    rdx = t280;

    // 0x18087aead: add rcx, rdx
    rcx = t281;

    // 0x18087aeb4: add r12, rcx
    r12 = t282;

    // 0x18087aeb7: mov rax, qword ptr [rbp - 0xe8]
    rax = v3149;

    // 0x18087aecf: add r11, rax
    r11 = v11050;

    // 0x18087aed2: sub r11, rdi
    r11 = v11058;

    // 0x18087aed5: mov r13, qword ptr [rbp - 0x70]
    r13 = v8214;

    // 0x18087aedd: mov rax, qword ptr [rbp - 0x18]
    rax = v10681;

    // 0x18087aee1: add rax, r12
    rax = v11080;

    // 0x18087aee4: sub r11, r12
    r11 = v11066;

    // 0x18087aee7: mov r15, qword ptr [rbp - 0x78]
    r15 = v8464;

    // 0x18087aeef: add r11, rax
    r11 = v11082;

    // 0x18087af03: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6056;

    // 0x18087af18: mov rax, r11
    rax = v11125;

    // 0x18087af1e: mov rcx, rax
    rcx = v11135;

    // 0x18087af21: add rdx, rdi
    rdx = v11127;

    // 0x18087af24: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6079;

    // 0x18087af2f: add rsi, rdx
    rsi = v11142;

    // 0x18087af4a: mov rax, r11
    rax = v11125;

    // 0x18087af50: mov rdi, rax
    rdi = v11174;

    // 0x18087af53: add rdx, r8
    rdx = v11166;

    // 0x18087af56: mov r8, r10
    r8 = v11150;

    // 0x18087af5d: add r8, rdx
    r8 = v11181;

    // 0x18087af60: add rdi, qword ptr [rbp - 0x1c0]
    rdi = v3175;

    // 0x18087af6e: mov rax, qword ptr [rbp - 0x28]
    rax = v10207;

    // 0x18087af79: add rdx, r8
    rdx = v11221;

    // 0x18087af7c: add rax, rcx
    rax = v11140;

    // 0x18087af9a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7245;

    // 0x18087afa4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7599;

    // 0x18087afa8: imul rax, rsi
    rax = v11280;

    // 0x18087afd0: mov r9, qword ptr [rbp - 0x10]
    r9 = v8051;

    // 0x18087afd8: add rdx, rcx
    rdx = v11322;

    // 0x18087afec: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7363;

    // 0x18087b00c: add rcx, rdx
    rcx = v11369;

    // 0x18087b00f: imul rcx, rsi
    rcx = v11371;

    // 0x18087b02b: sub rdx, rsi
    rdx = v11383;

    // 0x18087b03b: imul rdi, qword ptr [rbp - 0x20]
    rdi = v11415;

    // 0x18087b054: sub rdx, r8
    rdx = v11427;

    // 0x18087b068: sub rdx, r9
    rdx = v11449;

    // 0x18087b07c: add rax, qword ptr [rbp - 0x100]
    rax = v2818;

    // 0x18087b086: add rax, rsi
    rax = v11501;

    // 0x18087b08c: add rax, r8
    rax = v11517;

    // 0x18087b08f: add rax, r9
    rax = v11525;

    // 0x18087b092: add rax, r10
    rax = v11533;

    // 0x18087b0a5: mov r12, r14
    r12 = v10855;

    // 0x18087b0af: pop rbp
    rbp = v2057;

    // 0x1803e7009: mov rsp, r12
    rsp = v11567;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10870;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10883;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10896;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10015;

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
    r13 = v10920;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11104;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801ab428: mov rbx, r9
    rbx = v11623;

    // 0x1801ab42b: mov r11, rdx
    r11 = v11611;

    // 0x1801ab42e: mov rsi, rcx
    rsi = v11609;

    // 0x1801ab43b: imul rdx, rax
    rdx = t283;

    // 0x1801ab43f: mov r13, rdx
    r13 = v11785;

    // 0x1801ab442: shr r13, 0x20
    r13 = t284;

    // 0x1801ab446: mov rcx, rdx
    rcx = v11785;

    // 0x1801ab449: shr rcx, 0x3c
    rcx = t285;

    // 0x1801ab44d: shr r13, cl
    r13 = t286;

    // 0x1801ab450: xor r13, rdx
    r13 = t287;

    // 0x1801ab453: imul r13, rax
    r13 = t288;

    // 0x1801ab457: xor r13, r11
    r13 = t289;

    // 0x1801ab45a: mov r9, qword ptr [rsi]
    r9 = t290;

    // 0x1801ab45d: mov r12, qword ptr [rsi + 8]
    r12 = t291;

    // 0x1801ab461: mov r15, rbx
    r15 = v11777;

    // 0x1801ab464: sub r12, r9
    r12 = t292;

    // 0x1801ab467: imul eax, r13d, -0x37
    rax = t293;

    // 0x1801ab46b: xor al, 0x51
    rax = t294;

    // 0x1801ab46d: mov ecx, eax
    rcx = t295;

    // 0x1801ab46f: sar r12, cl
    r12 = t296;

    // 0x1801ab472: sub r15, r9
    r15 = t297;

    // 0x1801ab47f: imul rcx, r13
    rcx = t298;

    // 0x1801ab48d: xor rdx, rcx
    rdx = t299;

    // 0x1801ab490: mov r10, qword ptr [rsi + 0x10]
    r10 = t300;

    // 0x1801ab494: sub r10, r9
    r10 = t301;

    // 0x1801ab497: mov ecx, eax
    rcx = t302;

    // 0x1801ab499: sar r10, cl
    r10 = t303;

    // 0x1801ab49c: mov rbp, r10
    rbp = v11904;

    // 0x1801ab49f: mov ecx, edx
    rcx = t304;

    // 0x1801ab4a1: shr rbp, cl
    rbp = t305;

    // 0x1801ab4a4: add r12, rdx
    r12 = t306;

    // 0x1801ab4b1: imul rcx, r13
    rcx = t307;

    // 0x1801ab4bf: xor rdx, rcx
    rdx = t308;

    // 0x1801ab4c2: mov rcx, rdx
    rcx = v11939;

    // 0x1801ab4c5: sub rcx, rbp
    rcx = t309;

    // 0x1801ab4c8: add rbp, r10
    rbp = t310;

    // 0x1801ab4ce: cmovbe rbp, r12
    rbp = t311;

    // 0x1801ab4d5: cmova rbp, rdx
    rbp = t312;

    // 0x1801ab4d9: mov rdi, r8
    rdi = v11601;

    // 0x1801ab4dc: mov rdx, rbp
    rdx = v11982;

    // 0x1801ab4df: mov ecx, eax
    rcx = t313;

    // 0x1801ab4e1: shl rdx, cl
    rdx = t314;

    // 0x1801ab4ee: imul rax, r13
    rax = t315;

    // 0x1801ab501: xor rcx, r11
    rcx = t316;

    // 0x1801ab504: xor rcx, rax
    rcx = t317;

    // 0x1801ab511: imul rax, r13
    rax = t318;

    // 0x1801ab51c: sub r8, rax
    r8 = t319;

    // 0x1801ab51f: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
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
    *(uint8_t*)0x7fff001fee7f = t327;
    *(uint8_t*)0x7fff001fee7e = t328;
    *(uint8_t*)0x7fff001fee7d = t329;
    *(uint8_t*)0x7fff001fee7c = t330;
    *(uint8_t*)0x7fff001fee7b = t331;
    *(uint8_t*)0x7fff001fee7a = t332;
    *(uint8_t*)0x7fff001fee79 = t333;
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
    *(uint8_t*)0x7fff001fee27 = t334;
    *(uint8_t*)0x7fff001fee26 = t335;
    *(uint8_t*)0x7fff001fee25 = t336;
    *(uint8_t*)0x7fff001fee24 = t337;
    *(uint8_t*)0x7fff001fee23 = t338;
    *(uint8_t*)0x7fff001fee22 = t339;
    *(uint8_t*)0x7fff001fee21 = t340;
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
    *(uint8_t*)0x7fff001feebf = t341;
    *(uint8_t*)0x7fff001feebe = t342;
    *(uint8_t*)0x7fff001feebd = t343;
    *(uint8_t*)0x7fff001feebc = t344;
    *(uint8_t*)0x7fff001feebb = t345;
    *(uint8_t*)0x7fff001feeba = t346;
    *(uint8_t*)0x7fff001feeb9 = t347;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t348;
    *(uint8_t*)0x7fff001feec6 = t349;
    *(uint8_t*)0x7fff001feec5 = t350;
    *(uint8_t*)0x7fff001feec4 = t351;
    *(uint8_t*)0x7fff001feec3 = t352;
    *(uint8_t*)0x7fff001feec2 = t353;
    *(uint8_t*)0x7fff001feec1 = t354;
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
    *(uint8_t*)0x7fff001feee7 = t355;
    *(uint8_t*)0x7fff001feee6 = t356;
    *(uint8_t*)0x7fff001feee5 = t357;
    *(uint8_t*)0x7fff001feee4 = t358;
    *(uint8_t*)0x7fff001feee3 = t359;
    *(uint8_t*)0x7fff001feee2 = t360;
    *(uint8_t*)0x7fff001feee1 = t361;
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
    *(uint8_t*)0x7fff001feeff = t362;
    *(uint8_t*)0x7fff001feefe = t363;
    *(uint8_t*)0x7fff001feefd = t364;
    *(uint8_t*)0x7fff001feefc = t365;
    *(uint8_t*)0x7fff001feefb = t366;
    *(uint8_t*)0x7fff001feefa = t367;
    *(uint8_t*)0x7fff001feef9 = t368;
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
    *(uint8_t*)0x7fff001fef0f = t369;
    *(uint8_t*)0x7fff001fef0e = t370;
    *(uint8_t*)0x7fff001fef0d = t371;
    *(uint8_t*)0x7fff001fef0c = t372;
    *(uint8_t*)0x7fff001fef0b = t373;
    *(uint8_t*)0x7fff001fef0a = t374;
    *(uint8_t*)0x7fff001fef09 = t375;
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
    *(uint8_t*)0x7fff001fef37 = t376;
    *(uint8_t*)0x7fff001fef36 = t377;
    *(uint8_t*)0x7fff001fef35 = t378;
    *(uint8_t*)0x7fff001fef34 = t379;
    *(uint8_t*)0x7fff001fef33 = t380;
    *(uint8_t*)0x7fff001fef32 = t381;
    *(uint8_t*)0x7fff001fef31 = t382;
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
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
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
    *(uint8_t*)0x7fff001fef7f = t390;
    *(uint8_t*)0x7fff001fef7e = t391;
    *(uint8_t*)0x7fff001fef7d = t392;
    *(uint8_t*)0x7fff001fef7c = t393;
    *(uint8_t*)0x7fff001fef7b = t394;
    *(uint8_t*)0x7fff001fef7a = t395;
    *(uint8_t*)0x7fff001fef79 = t396;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t397;
    *(uint8_t*)0x7fff001fefbe = t398;
    *(uint8_t*)0x7fff001fefbd = t399;
    *(uint8_t*)0x7fff001fefbc = t400;
    *(uint8_t*)0x7fff001fefbb = t401;
    *(uint8_t*)0x7fff001fefba = t402;
    *(uint8_t*)0x7fff001fefb9 = t403;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f9082: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181144a2c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181144a3d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180879581: push rbp
    *(uint8_t*)0x7fff001fee37 = t397;
    *(uint8_t*)0x7fff001fee36 = t398;
    *(uint8_t*)0x7fff001fee35 = t399;
    *(uint8_t*)0x7fff001fee34 = t400;
    *(uint8_t*)0x7fff001fee33 = t401;
    *(uint8_t*)0x7fff001fee32 = t402;
    *(uint8_t*)0x7fff001fee31 = t403;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180879590: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x22;
    *(uint8_t*)0x7fff001fed06 = 0x3a;
    *(uint8_t*)0x7fff001fed05 = 0x34;
    *(uint8_t*)0x7fff001fed04 = 0xac;
    *(uint8_t*)0x7fff001fed03 = 0xd2;
    *(uint8_t*)0x7fff001fed02 = 0xe;
    *(uint8_t*)0x7fff001fed01 = 0x66;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x18087959c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t404;
    *(uint8_t*)0x7fff001fed46 = t405;
    *(uint8_t*)0x7fff001fed45 = t406;
    *(uint8_t*)0x7fff001fed44 = t407;
    *(uint8_t*)0x7fff001fed43 = t408;
    *(uint8_t*)0x7fff001fed42 = t409;
    *(uint8_t*)0x7fff001fed41 = t410;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x1808795a8: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x7f;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xb6;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1808795e1: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1db345fb84701ff;

    // 0x1808795eb: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2863;

    // 0x1808795fe: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x1db345fb8470200;

    // 0x180879608: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2895;

    // 0x180879629: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xc7;
    *(uint8_t*)0x7fff001fec96 = 0x42;
    *(uint8_t*)0x7fff001fec95 = 0x4a;
    *(uint8_t*)0x7fff001fec94 = 0x65;
    *(uint8_t*)0x7fff001fec93 = 0xc5;
    *(uint8_t*)0x7fff001fec92 = 0xd1;
    *(uint8_t*)0x7fff001fec91 = 0x3c;
    *(uint64_t*)0x7fff001fec90 = v2926;

    // 0x180879643: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t411;
    *(uint8_t*)0x7fff001fec9e = t412;
    *(uint8_t*)0x7fff001fec9d = t413;
    *(uint8_t*)0x7fff001fec9c = t414;
    *(uint8_t*)0x7fff001fec9b = t415;
    *(uint8_t*)0x7fff001fec9a = t416;
    *(uint8_t*)0x7fff001fec99 = t417;
    *(uint64_t*)0x7fff001fec98 = v2955;

    // 0x18087964e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t418;
    *(uint8_t*)0x7fff001fed56 = t419;
    *(uint8_t*)0x7fff001fed55 = t420;
    *(uint8_t*)0x7fff001fed54 = t421;
    *(uint8_t*)0x7fff001fed53 = t422;
    *(uint8_t*)0x7fff001fed52 = t423;
    *(uint8_t*)0x7fff001fed51 = t424;
    *(uint64_t*)0x7fff001fed50 = v2916;

    // 0x18087965e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t425;
    *(uint8_t*)0x7fff001fed3e = t426;
    *(uint8_t*)0x7fff001fed3d = t427;
    *(uint8_t*)0x7fff001fed3c = t428;
    *(uint8_t*)0x7fff001fed3b = t429;
    *(uint8_t*)0x7fff001fed3a = t430;
    *(uint8_t*)0x7fff001fed39 = t431;
    *(uint64_t*)0x7fff001fed38 = v2993;

    // 0x18087966d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t432;
    *(uint8_t*)0x7fff001fecb6 = t433;
    *(uint8_t*)0x7fff001fecb5 = t434;
    *(uint8_t*)0x7fff001fecb4 = t435;
    *(uint8_t*)0x7fff001fecb3 = t436;
    *(uint8_t*)0x7fff001fecb2 = t437;
    *(uint8_t*)0x7fff001fecb1 = t438;
    *(uint64_t*)0x7fff001fecb0 = v3006;

    // 0x18087967c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t439;
    *(uint8_t*)0x7fff001fecae = t440;
    *(uint8_t*)0x7fff001fecad = t441;
    *(uint8_t*)0x7fff001fecac = t442;
    *(uint8_t*)0x7fff001fecab = t443;
    *(uint8_t*)0x7fff001fecaa = t444;
    *(uint8_t*)0x7fff001feca9 = t445;
    *(uint64_t*)0x7fff001feca8 = v3019;

    // 0x18087968b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3032;

    // 0x180879697: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t446;
    *(uint8_t*)0x7fff001fedce = t447;
    *(uint8_t*)0x7fff001fedcd = t448;
    *(uint8_t*)0x7fff001fedcc = t449;
    *(uint8_t*)0x7fff001fedcb = t450;
    *(uint8_t*)0x7fff001fedca = t451;
    *(uint8_t*)0x7fff001fedc9 = t452;
    *(uint64_t*)0x7fff001fedc8 = v3045;

    // 0x1808796a3: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x60;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x4;
    *(uint64_t*)0x7fff001fed18 = v3058;

    // 0x1808796b2: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t453;
    *(uint8_t*)0x7fff001fecbe = t454;
    *(uint8_t*)0x7fff001fecbd = t455;
    *(uint8_t*)0x7fff001fecbc = t456;
    *(uint8_t*)0x7fff001fecbb = t457;
    *(uint8_t*)0x7fff001fecba = t458;
    *(uint8_t*)0x7fff001fecb9 = t459;
    *(uint64_t*)0x7fff001fecb8 = v3071;

    // 0x1808796c1: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t460;
    *(uint8_t*)0x7fff001feca6 = t461;
    *(uint8_t*)0x7fff001feca5 = t462;
    *(uint8_t*)0x7fff001feca4 = t463;
    *(uint8_t*)0x7fff001feca3 = t464;
    *(uint8_t*)0x7fff001feca2 = t465;
    *(uint8_t*)0x7fff001feca1 = t466;
    *(uint64_t*)0x7fff001feca0 = v3084;

    // 0x1808796d0: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3097;

    // 0x1808796df: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3110;

    // 0x1808796ee: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3123;

    // 0x1808796fd: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3136;

    // 0x18087970c: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3149;

    // 0x18087971b: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3162;

    // 0x18087972a: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3175;

    // 0x180879731: movups xmmword ptr [rax + rsi], xmm0
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint8_t*)0x7fff001fecf8 = 0x0;
    *(uint128_t*)0x7fff001fecf0 = 0x0;

    // 0x180879752: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3218;

    // 0x18087975c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3209;

    // 0x18087976f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xb3b75c04fbf24354;

    // 0x18087978f: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3282;

    // 0x1808797a3: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3307;

    // 0x1808797ca: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v3378;

    // 0x1808797e9: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t467;
    *(uint8_t*)0x7fff001fed76 = t468;
    *(uint8_t*)0x7fff001fed75 = t469;
    *(uint8_t*)0x7fff001fed74 = t470;
    *(uint8_t*)0x7fff001fed73 = t471;
    *(uint8_t*)0x7fff001fed72 = t472;
    *(uint8_t*)0x7fff001fed71 = t473;
    *(uint64_t*)0x7fff001fed70 = v3412;

    // 0x1808797f4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3431;

    // 0x18087981a: mov dword ptr [rdi + rsi], eax
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x1;

    // 0x180879847: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3520;

    // 0x18087984b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3269;

    // 0x180879862: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x61;
    *(uint8_t*)0x7fff001fedb6 = 0x85;
    *(uint8_t*)0x7fff001fedb5 = 0xd6;
    *(uint8_t*)0x7fff001fedb4 = 0xe2;
    *(uint8_t*)0x7fff001fedb3 = 0x5f;
    *(uint8_t*)0x7fff001fedb2 = 0xf8;
    *(uint8_t*)0x7fff001fedb1 = 0xec;
    *(uint64_t*)0x7fff001fedb0 = v3559;

    // 0x1808798bf: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3271;

    // 0x1808798c8: mov r9d, r10d
    *(bytes<0>*)<sym> = t474;

    // 0x1808798cb: and r9d, ebx
    *(bytes<0>*)<sym> = t475;

    // 0x1808798ce: lea edx, [r10 + 0x30]
    *(bytes<0>*)<sym> = t476;

    // 0x1808798d2: and edx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1808798da: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t478;
    *(uint8_t*)0x7fff001fedd6 = t479;
    *(uint8_t*)0x7fff001fedd5 = t480;
    *(uint8_t*)0x7fff001fedd4 = t481;
    *(uint8_t*)0x7fff001fedd3 = t482;
    *(uint8_t*)0x7fff001fedd2 = t483;
    *(uint8_t*)0x7fff001fedd1 = t484;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1808798e2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t485;
    *(uint8_t*)0x7fff001fed8e = t486;
    *(uint8_t*)0x7fff001fed8d = t487;
    *(uint8_t*)0x7fff001fed8c = t488;
    *(uint8_t*)0x7fff001fed8b = t489;
    *(uint8_t*)0x7fff001fed8a = t490;
    *(uint8_t*)0x7fff001fed89 = t491;
    *(uint64_t*)0x7fff001fed88 = v3724;

    // 0x1808798e9: mov r10d, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1808798ec: and r10d, ebx
    *(bytes<0>*)<sym> = t493;

    // 0x1808798ef: cmp edx, r9d
    *(bytes<0>*)<sym> = t494;

    // 0x1808798f2: mov r9d, edi
    *(bytes<0>*)<sym> = t492;

    // 0x1808798f5: adc r9d, 0
    *(bytes<0>*)<sym> = t495;

    // 0x180879903: and r15d, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x18087990d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t497;
    *(uint8_t*)0x7fff001fed86 = t498;
    *(uint8_t*)0x7fff001fed85 = t499;
    *(uint8_t*)0x7fff001fed84 = t500;
    *(uint8_t*)0x7fff001fed83 = t501;
    *(uint8_t*)0x7fff001fed82 = t502;
    *(uint8_t*)0x7fff001fed81 = t503;
    *(uint64_t*)0x7fff001fed80 = v3799;

    // 0x180879914: cmp r15d, r10d
    *(bytes<0>*)<sym> = t504;

    // 0x180879917: adc r9d, 0
    *(bytes<0>*)<sym> = t505;

    // 0x18087991b: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x1;
    *(uint8_t*)0xb = 0x80;
    *(uint8_t*)0xa = 0x22;
    *(uint8_t*)0x9 = 0xa1;
    *(uint64_t*)0x8 = v3640;

    // 0x180879948: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3881;

    // 0x180879984: mov ecx, r14d
    *(bytes<0>*)<sym> = t506;

    // 0x180879989: and ecx, edx
    *(bytes<0>*)<sym> = t507;

    // 0x180879995: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t508;
    *(uint8_t*)0x7fff001fedee = t509;
    *(uint8_t*)0x7fff001feded = t510;
    *(uint8_t*)0x7fff001fedec = t511;
    *(uint8_t*)0x7fff001fedeb = t512;
    *(uint8_t*)0x7fff001fedea = t513;
    *(uint8_t*)0x7fff001fede9 = t514;
    *(uint64_t*)0x7fff001fede8 = v3972;

    // 0x1808799a2: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808799ab: cmp r10d, ecx
    *(bytes<0>*)<sym> = t515;

    // 0x1808799b2: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t516;

    // 0x1808799b6: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v2673;

    // 0x1808799d0: and eax, ebx
    *(bytes<0>*)<sym> = t517;

    // 0x1808799d9: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t518;
    *(uint8_t*)0x7fff001fedf6 = t519;
    *(uint8_t*)0x7fff001fedf5 = t520;
    *(uint8_t*)0x7fff001fedf4 = t521;
    *(uint8_t*)0x7fff001fedf3 = t522;
    *(uint8_t*)0x7fff001fedf2 = t523;
    *(uint8_t*)0x7fff001fedf1 = t524;
    *(uint64_t*)0x7fff001fedf0 = v4092;

    // 0x1808799e4: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t517;

    // 0x1808799ef: and r12d, r9d
    *(bytes<0>*)<sym> = t525;

    // 0x1808799fb: cmp esi, eax
    *(bytes<0>*)<sym> = t526;

    // 0x180879a01: or r9d, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x180879a09: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879a1b: add r9d, r11d
    *(bytes<0>*)<sym> = t528;

    // 0x180879a5e: mov ecx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x180879a86: mov ecx, edx
    *(bytes<0>*)<sym> = t530;

    // 0x180879aab: cmp r12, rax
    *(bytes<0>*)<sym> = t531;

    // 0x180879ab1: mov r10d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x180879ab4: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = t533;
    *(uint32_t*)0x7fff001fed24 = t532;

    // 0x180879ac4: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t534;
    *(uint8_t*)0x7fff001feda6 = t535;
    *(uint8_t*)0x7fff001feda5 = t536;
    *(uint8_t*)0x7fff001feda4 = t537;
    *(uint8_t*)0x7fff001feda3 = t538;
    *(uint8_t*)0x7fff001feda2 = t539;
    *(uint8_t*)0x7fff001feda1 = t540;
    *(uint64_t*)0x7fff001feda0 = v4278;

    // 0x180879ae1: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe;

    // 0x180879ae7: mov ecx, edx
    *(bytes<0>*)<sym> = t541;

    // 0x180879af3: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t542;
    *(uint8_t*)0x7fff001fedbe = t543;
    *(uint8_t*)0x7fff001fedbd = t544;
    *(uint8_t*)0x7fff001fedbc = t545;
    *(uint8_t*)0x7fff001fedbb = t546;
    *(uint8_t*)0x7fff001fedba = t547;
    *(uint8_t*)0x7fff001fedb9 = t548;
    *(uint64_t*)0x7fff001fedb8 = v4414;

    // 0x180879b06: cmp r9, rax
    *(bytes<0>*)<sym> = t549;

    // 0x180879b0f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4551;

    // 0x180879b36: mov ecx, edx
    *(bytes<0>*)<sym> = t550;

    // 0x180879b42: mov eax, r12d
    *(bytes<0>*)<sym> = t551;

    // 0x180879b55: cmp r9, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x180879b60: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = t553;
    *(uint32_t*)0x7fff001fed28 = t554;

    // 0x180879b66: movzx eax, al
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x180879b69: and eax, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x180879b76: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t558;
    *(uint8_t*)0x7fff001fed16 = t559;
    *(uint8_t*)0x7fff001fed15 = t560;
    *(uint8_t*)0x7fff001fed14 = t561;
    *(uint8_t*)0x7fff001fed13 = t562;
    *(uint8_t*)0x7fff001fed12 = t563;
    *(uint8_t*)0x7fff001fed11 = t564;
    *(uint64_t*)0x7fff001fed10 = v3947;

    // 0x180879c03: lea edx, [r14 + 4]
    *(bytes<0>*)<sym> = t565;

    // 0x180879c0c: and edx, eax
    *(bytes<0>*)<sym> = t566;

    // 0x180879c10: cmp edx, 4
    *(bytes<0>*)<sym> = t567;

    // 0x180879c1a: add esi, eax
    *(bytes<0>*)<sym> = t568;

    // 0x180879c29: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t569;

    // 0x180879c33: and r9d, eax
    *(bytes<0>*)<sym> = t570;

    // 0x180879c36: add r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t571;

    // 0x180879c57: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t572;
    *(uint8_t*)0x7fff001fedc6 = t573;
    *(uint8_t*)0x7fff001fedc5 = t574;
    *(uint8_t*)0x7fff001fedc4 = t575;
    *(uint8_t*)0x7fff001fedc3 = t576;
    *(uint8_t*)0x7fff001fedc2 = t577;
    *(uint8_t*)0x7fff001fedc1 = t578;
    *(uint64_t*)0x7fff001fedc0 = v4727;

    // 0x180879c69: mov dword ptr [rax + rbx], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x180879cd5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5097;

    // 0x180879d05: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5085;

    // 0x180879d12: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879d1a: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879d4f: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879d58: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879d6c: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879e19: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879e1f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5584;

    // 0x180879e2a: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180879e3b: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5428;

    // 0x180879e6c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x2b;
    *(uint8_t*)0x7fff001fed96 = 0x5a;
    *(uint8_t*)0x7fff001fed95 = 0x6f;
    *(uint8_t*)0x7fff001fed94 = 0x9a;
    *(uint64_t*)0x7fff001fed90 = v5565;

    // 0x180879e81: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879e87: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5717;

    // 0x180879e94: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5730;

    // 0x180879ee0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180879ee6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5833;

    // 0x180879ef5: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint32_t*)0x7fff001fed2c = 0x1;

    // 0x180879f54: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5872;

    // 0x180879fa5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6056;

    // 0x180879fbb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6079;

    // 0x180879ff2: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint8_t*)0x7fff001fec58 = 0x0;
    *(uint128_t*)0x7fff001fec50 = 0x0;

    // 0x180879ffe: lea ecx, [rax + 8]
    *(bytes<0>*)<sym> = t579;

    // 0x18087a006: and ecx, edi
    *(bytes<0>*)<sym> = t580;

    // 0x18087a00a: cmp ecx, 8
    *(bytes<0>*)<sym> = t581;

    // 0x18087a014: add esi, eax
    *(bytes<0>*)<sym> = t582;

    // 0x18087a022: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t583;

    // 0x18087a02b: and edx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x18087a02d: add edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t585;

    // 0x18087a066: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v6306;

    // 0x18087a092: lea ecx, [rax + 0x28]
    *(bytes<0>*)<sym> = t586;

    // 0x18087a098: and ecx, edi
    *(bytes<0>*)<sym> = t587;

    // 0x18087a09c: cmp ecx, 0x28
    *(bytes<0>*)<sym> = t588;

    // 0x18087a0a9: add edi, eax
    *(bytes<0>*)<sym> = t589;

    // 0x18087a0b7: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t590;

    // 0x18087a0c0: and edx, eax
    *(bytes<0>*)<sym> = t591;

    // 0x18087a0c2: add edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t592;

    // 0x18087a151: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t593;
    *(uint8_t*)0x7fff001fed6e = t594;
    *(uint8_t*)0x7fff001fed6d = t595;
    *(uint8_t*)0x7fff001fed6c = t596;
    *(uint8_t*)0x7fff001fed6b = t597;
    *(uint8_t*)0x7fff001fed6a = t598;
    *(uint8_t*)0x7fff001fed69 = t599;
    *(uint64_t*)0x7fff001fed68 = v6631;

    // 0x18087a170: cmp r9d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a18c: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a1b0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6771;

    // 0x18087a1e2: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x18087a1fa: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a219: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6955;

    // 0x18087a313: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0xe6;
    *(uint8_t*)0x7fff001fed66 = 0xdf;
    *(uint8_t*)0x7fff001fed65 = 0x9e;
    *(uint8_t*)0x7fff001fed64 = 0x73;
    *(uint8_t*)0x7fff001fed63 = 0x82;
    *(uint8_t*)0x7fff001fed62 = 0x2b;
    *(uint8_t*)0x7fff001fed61 = 0xa8;
    *(uint64_t*)0x7fff001fed60 = v7245;

    // 0x18087a36a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x60571d3814fa2139;

    // 0x18087a37a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7363;

    // 0x18087a3a4: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x18087a3d8: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x18087a41c: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x18087a44e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7599;

    // 0x18087a48a: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x18087a4af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1b6f985779585443;

    // 0x18087a4d4: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x18087a4e5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7778;

    // 0x18087a528: mov ecx, r14d
    *(bytes<0>*)<sym> = t600;

    // 0x18087a560: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7935;

    // 0x18087a5a4: mov ecx, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x18087a5c1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8051;

    // 0x18087a647: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8214;

    // 0x18087a65f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdc841ad0541a5a4b;

    // 0x18087a669: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18087a6b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x23fe6cf10f2e0eeb;

    // 0x18087a6bd: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18087a701: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2ab25a1509a2b3cc;

    // 0x18087a70e: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8442;

    // 0x18087a720: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8464;

    // 0x18087a792: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xec;
    *(uint8_t*)0x7fff001fed86 = 0xbf;
    *(uint8_t*)0x7fff001fed85 = 0x6e;
    *(uint8_t*)0x7fff001fed84 = 0x71;
    *(uint8_t*)0x7fff001fed83 = 0x16;
    *(uint8_t*)0x7fff001fed82 = 0x31;
    *(uint8_t*)0x7fff001fed81 = 0x17;
    *(uint64_t*)0x7fff001fed80 = v8632;

    // 0x18087a806: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0xaf;
    *(uint8_t*)0x7fff001fee06 = 0x3d;
    *(uint8_t*)0x7fff001fee05 = 0x1a;
    *(uint8_t*)0x7fff001fee04 = 0xb6;
    *(uint8_t*)0x7fff001fee03 = 0x6f;
    *(uint8_t*)0x7fff001fee02 = 0xf5;
    *(uint8_t*)0x7fff001fee01 = 0x61;
    *(uint64_t*)0x7fff001fee00 = v8767;

    // 0x18087a853: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xffffffd0;

    // 0x18087a87a: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a884: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a8fc: mov ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x18087a92f: mov ecx, edx
    *(bytes<0>*)<sym> = t603;

    // 0x18087a93e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t604;
    *(uint8_t*)0x7fff001feda6 = t605;
    *(uint8_t*)0x7fff001feda5 = t606;
    *(uint8_t*)0x7fff001feda4 = t607;
    *(uint8_t*)0x7fff001feda3 = t608;
    *(uint8_t*)0x7fff001feda2 = t609;
    *(uint8_t*)0x7fff001feda1 = t610;
    *(uint64_t*)0x7fff001feda0 = v9163;

    // 0x18087a977: lea ecx, [rdx + r15]
    *(bytes<0>*)<sym> = t611;

    // 0x18087a97b: and ecx, esi
    *(bytes<0>*)<sym> = t612;

    // 0x18087a999: cmp ebx, ecx
    *(bytes<0>*)<sym> = t613;

    // 0x18087a99f: add r8d, esi
    *(bytes<0>*)<sym> = t614;

    // 0x18087a9a2: add r11d, r8d
    *(bytes<0>*)<sym> = t615;

    // 0x18087a9b7: add edx, r15d
    *(bytes<0>*)<sym> = t616;

    // 0x18087a9ba: and ebx, r12d
    *(bytes<0>*)<sym> = t617;

    // 0x18087a9c0: cmp r10d, ebx
    *(bytes<0>*)<sym> = t618;

    // 0x18087a9ca: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t619;

    // 0x18087a9d5: and r10d, esi
    *(bytes<0>*)<sym> = t620;

    // 0x18087a9d8: or r10d, r11d
    *(bytes<0>*)<sym> = t621;

    // 0x18087a9db: add r10d, edx
    *(bytes<0>*)<sym> = t622;

    // 0x18087aa1a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v9490;

    // 0x18087aa9a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t623;
    *(uint8_t*)0x7fff001fed3e = t624;
    *(uint8_t*)0x7fff001fed3d = t625;
    *(uint8_t*)0x7fff001fed3c = t626;
    *(uint8_t*)0x7fff001fed3b = t627;
    *(uint8_t*)0x7fff001fed3a = t628;
    *(uint8_t*)0x7fff001fed39 = t629;
    *(uint64_t*)0x7fff001fed38 = v9669;

    // 0x18087ab28: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t630;
    *(uint8_t*)0x7fff001fedde = t631;
    *(uint8_t*)0x7fff001feddd = t632;
    *(uint8_t*)0x7fff001feddc = t633;
    *(uint8_t*)0x7fff001feddb = t634;
    *(uint8_t*)0x7fff001fedda = t635;
    *(uint8_t*)0x7fff001fedd9 = t636;
    *(uint64_t*)0x7fff001fedd8 = v9863;

    // 0x18087abcd: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t637;
    *(uint8_t*)0x7fff001fedce = t638;
    *(uint8_t*)0x7fff001fedcd = t639;
    *(uint8_t*)0x7fff001fedcc = t640;
    *(uint8_t*)0x7fff001fedcb = t641;
    *(uint8_t*)0x7fff001fedca = t642;
    *(uint8_t*)0x7fff001fedc9 = t643;
    *(uint64_t*)0x7fff001fedc8 = v10073;

    // 0x18087abf1: mov edx, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = t532;

    // 0x18087ac00: and eax, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t644;

    // 0x18087ac40: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10207;

    // 0x18087ac87: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10278;

    // 0x18087ac91: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10302;

    // 0x18087acc6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10343;

    // 0x18087ad27: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x1dd14ab;

    // 0x18087ad46: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v10471;

    // 0x18087ad66: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18087ad6e: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x18087add8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint8_t*)0x7fff001fede3 = 0x80;
    *(uint8_t*)0x7fff001fede2 = 0x22;
    *(uint8_t*)0x7fff001fede1 = 0xa1;
    *(uint64_t*)0x7fff001fede0 = v10681;

    // 0x18087addc: add qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x80;
    *(uint8_t*)0x7fff001fee1a = 0x22;
    *(uint8_t*)0x7fff001fee19 = 0xa1;
    *(uint64_t*)0x7fff001fee18 = v10681;

    // 0x18087adea: lea ecx, [rsi + r14]
    *(bytes<0>*)<sym> = t645;

    // 0x18087adee: and ecx, ebx
    *(bytes<0>*)<sym> = t646;

    // 0x18087ae07: cmp edx, ecx
    *(bytes<0>*)<sym> = t647;

    // 0x18087ae0d: add r9d, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x18087ae10: add eax, r9d
    *(bytes<0>*)<sym> = t649;

    // 0x18087ae13: and ebx, eax
    *(bytes<0>*)<sym> = t650;

    // 0x18087ae24: add esi, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x18087ae29: cmp r8d, ebx
    *(bytes<0>*)<sym> = t652;

    // 0x18087ae3a: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = 0xec;
    *(uint8_t*)0x7fff001fee46 = 0xbf;
    *(uint8_t*)0x7fff001fee45 = 0x6e;
    *(uint8_t*)0x7fff001fee44 = 0x71;
    *(uint8_t*)0x7fff001fee43 = 0x16;
    *(uint8_t*)0x7fff001fee42 = 0x31;
    *(uint8_t*)0x7fff001fee41 = 0x17;
    *(uint64_t*)0x7fff001fee40 = v10857;

    // 0x18087ae44: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v10870;

    // 0x18087ae4f: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t653;
    *(uint8_t*)0x7fff001feebe = t654;
    *(uint8_t*)0x7fff001feebd = t655;
    *(uint8_t*)0x7fff001feebc = t656;
    *(uint8_t*)0x7fff001feebb = t657;
    *(uint8_t*)0x7fff001feeba = t658;
    *(uint8_t*)0x7fff001feeb9 = t659;
    *(uint64_t*)0x7fff001feeb8 = v10883;

    // 0x18087ae57: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = t660;
    *(uint8_t*)0x7fff001feec6 = t661;
    *(uint8_t*)0x7fff001feec5 = t662;
    *(uint8_t*)0x7fff001feec4 = t663;
    *(uint8_t*)0x7fff001feec3 = t664;
    *(uint8_t*)0x7fff001feec2 = t665;
    *(uint8_t*)0x7fff001feec1 = t666;
    *(uint64_t*)0x7fff001feec0 = v10896;

    // 0x18087ae5e: mov qword ptr [r14 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v10015;

    // 0x18087ae69: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t667;
    *(uint8_t*)0x7fff001fef7e = t668;
    *(uint8_t*)0x7fff001fef7d = t669;
    *(uint8_t*)0x7fff001fef7c = t670;
    *(uint8_t*)0x7fff001fef7b = t671;
    *(uint8_t*)0x7fff001fef7a = t672;
    *(uint8_t*)0x7fff001fef79 = t673;
    *(uint64_t*)0x7fff001fef78 = v10920;

    // 0x18087ae74: mov qword ptr [r14 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10933;

    // 0x18087ae7f: mov qword ptr [r14 + 0x148], r8
    *(uint64_t*)0x7fff001fef88 = v10946;

    // 0x18087ae8b: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t674;

    // 0x18087ae95: and edx, r10d
    *(bytes<0>*)<sym> = t675;

    // 0x18087ae98: or edx, eax
    *(bytes<0>*)<sym> = t676;

    // 0x18087ae9a: add edx, esi
    *(bytes<0>*)<sym> = t677;

    // 0x18087aef2: mov qword ptr [r14 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v11104;

    // 0x18087af82: mov qword ptr [r14 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v11246;

    // 0x18087af89: mov qword ptr [r14 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v11238;

    // 0x18087afdb: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11336;

    // 0x1803e700c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x70;
    *(uint64_t*)0x7fff001fee38 = 0x1803e7011;

    // 0x1803e7019: call 0x1801ab418
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x70;
    *(uint64_t*)0x7fff001feff8 = 0x1803e701e;

    // 0x1801ab418: push r15
    *(uint8_t*)0x7fff001feff7 = t678;
    *(uint8_t*)0x7fff001feff6 = t679;
    *(uint8_t*)0x7fff001feff5 = t680;
    *(uint8_t*)0x7fff001feff4 = t681;
    *(uint8_t*)0x7fff001feff3 = t682;
    *(uint8_t*)0x7fff001feff2 = t683;
    *(uint8_t*)0x7fff001feff1 = t684;
    *(uint64_t*)0x7fff001feff0 = v11617;

    // 0x1801ab41a: push r14
    *(uint8_t*)0x7fff001fefef = t685;
    *(uint8_t*)0x7fff001fefee = t686;
    *(uint8_t*)0x7fff001fefed = t687;
    *(uint8_t*)0x7fff001fefec = t688;
    *(uint8_t*)0x7fff001fefeb = t689;
    *(uint8_t*)0x7fff001fefea = t690;
    *(uint8_t*)0x7fff001fefe9 = t691;
    *(uint64_t*)0x7fff001fefe8 = v11621;

    // 0x1801ab41c: push r13
    *(uint8_t*)0x7fff001fefe7 = t692;
    *(uint8_t*)0x7fff001fefe6 = t693;
    *(uint8_t*)0x7fff001fefe5 = t694;
    *(uint8_t*)0x7fff001fefe4 = t695;
    *(uint8_t*)0x7fff001fefe3 = t696;
    *(uint8_t*)0x7fff001fefe2 = t697;
    *(uint8_t*)0x7fff001fefe1 = t698;
    *(uint64_t*)0x7fff001fefe0 = v11641;

    // 0x1801ab41e: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v11631;

    // 0x1801ab420: push rsi
    *(uint8_t*)0x7fff001fefd7 = t699;
    *(uint8_t*)0x7fff001fefd6 = t700;
    *(uint8_t*)0x7fff001fefd5 = t701;
    *(uint8_t*)0x7fff001fefd4 = t702;
    *(uint8_t*)0x7fff001fefd3 = t703;
    *(uint8_t*)0x7fff001fefd2 = t704;
    *(uint8_t*)0x7fff001fefd1 = t705;
    *(uint64_t*)0x7fff001fefd0 = v11637;

    // 0x1801ab421: push rdi
    *(uint8_t*)0x7fff001fefcf = t706;
    *(uint8_t*)0x7fff001fefce = t707;
    *(uint8_t*)0x7fff001fefcd = t708;
    *(uint8_t*)0x7fff001fefcc = t709;
    *(uint8_t*)0x7fff001fefcb = t710;
    *(uint8_t*)0x7fff001fefca = t711;
    *(uint8_t*)0x7fff001fefc9 = t712;
    *(uint64_t*)0x7fff001fefc8 = v11595;

    // 0x1801ab422: push rbp
    *(uint8_t*)0x7fff001fefc7 = t713;
    *(uint8_t*)0x7fff001fefc6 = t714;
    *(uint8_t*)0x7fff001fefc5 = t715;
    *(uint8_t*)0x7fff001fefc4 = t716;
    *(uint8_t*)0x7fff001fefc3 = t717;
    *(uint8_t*)0x7fff001fefc2 = t718;
    *(uint8_t*)0x7fff001fefc1 = t719;
    *(uint64_t*)0x7fff001fefc0 = v11651;

    // 0x1801ab423: push rbx
    *(uint8_t*)0x7fff001fefbf = t720;
    *(uint8_t*)0x7fff001fefbe = t721;
    *(uint8_t*)0x7fff001fefbd = t722;
    *(uint8_t*)0x7fff001fefbc = t723;
    *(uint8_t*)0x7fff001fefbb = t724;
    *(uint8_t*)0x7fff001fefba = t725;
    *(uint8_t*)0x7fff001fefb9 = t726;
    *(uint64_t*)0x7fff001fefb8 = v11629;

    // 0x1801ab467: imul eax, r13d, -0x37
    *(bytes<0>*)<sym> = t727;

    // 0x1801ab46d: mov ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x1801ab497: mov ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x1801ab49f: mov ecx, edx
    *(bytes<0>*)<sym> = t729;

    // 0x1801ab4cb: cmp rbp, r12
    *(bytes<0>*)<sym> = t730;

    // 0x1801ab4d2: cmp r10, rcx
    *(bytes<0>*)<sym> = t731;

    // 0x1801ab4df: mov ecx, eax
    *(bytes<0>*)<sym> = t728;

    // 0x1801ab4fc: mov qword ptr [rsp + 0x20], r11
    *(uint8_t*)0x7fff001fefb7 = t732;
    *(uint8_t*)0x7fff001fefb6 = t733;
    *(uint8_t*)0x7fff001fefb5 = t734;
    *(uint8_t*)0x7fff001fefb4 = t735;
    *(uint8_t*)0x7fff001fefb3 = t736;
    *(uint8_t*)0x7fff001fefb2 = t737;
    *(uint8_t*)0x7fff001fefb1 = t738;
    *(uint64_t*)0x7fff001fefb0 = v11779;

    // 0x1801ab51f: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0x1a;
    *(uint8_t*)0x7fff001fef89 = 0xb5;
    *(uint64_t*)0x7fff001fef88 = 0x1801ab522;

    // 0x558fb31bcbbf605a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x558fb31bcbbf605c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x558fb31bcbbf605e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x558fb31bcbbf6060: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x558fb31bcbbf6062: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x558fb31bcbbf6064: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x558fb31bcbbf6066: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x558fb31bcbbf6068: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x558fb31bcbbf606a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x558fb31bcbbf606c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x558fb31bcbbf606e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x558fb31bcbbf6070: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x558fb31bcbbf6072: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x558fb31bcbbf6074: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x558fb31bcbbf6076: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x558fb31bcbbf6078: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x558fb31bcbbf607a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x558fb31bcbbf607c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x558fb31bcbbf607e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x558fb31bcbbf6080: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x558fb31bcbbf6082: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x558fb31bcbbf6084: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x558fb31bcbbf6086: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x558fb31bcbbf6088: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x558fb31bcbbf608a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x558fb31bcbbf608c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x558fb31bcbbf608e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x558fb31bcbbf6090: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x558fb31bcbbf6092: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x558fb31bcbbf6094: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x558fb31bcbbf6096: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x558fb31bcbbf6098: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x558fb31bcbbf609a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x558fb31bcbbf609c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x558fb31bcbbf609e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x558fb31bcbbf60a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x558fb31bcbbf60a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x558fb31bcbbf60a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x558fb31bcbbf60a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x558fb31bcbbf60a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x558fb31bcbbf60aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;
```
