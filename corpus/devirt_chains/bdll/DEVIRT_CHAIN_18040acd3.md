# Devirtualized pseudocode — chain bdll_18040acd3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040acd3` |
| seed | `0x778a89539e2a1b93` |
| insns_emulated | `4000` |
| expected_insns | `1721` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd3c8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1644 |
| raw mem_writes | 6025 |
| stmts after lifting | 3415 |
| constant-only writes before fold | 1993 |
| constant-only writes after fold  | 1993 |
| byte-stores coalesced | 163 |
| stmts killed by DCE | 1189 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.97 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x2e8
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd3ca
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
    t9 = (v3493 + v3448)
   t10 = (v3508 + v3500)
   t11 = zext<?>(v3687)
   t12 = zext<?>(v3690)
   t13 = zext<?>(v3698)
   t14 = zext<?>(v3701)
   t15 = (v3709 >> 0x17)
   t16 = zext<?>(v3742)
   t17 = zext<?>(v3745)
   t18 = zext<?>(v3761)
   t19 = zext<?>(v3764)
   t20 = (v3765 << 0x17)
   t21 = (v3702 | v3775)
   t22 = zext<?>(v3789)
   t23 = (v3797 >> 0x2e)
   t24 = zext<?>(v3825)
   t25 = (v3826 << 0x2e)
   t26 = (v3782 & v3852)
   t27 = (v3854 - v3861)
   t28 = (v3863 + v3845)
   t29 = (v3943 * v3945)
   t30 = zext<?>(v3951)
   t31 = zext<?>(v3954)
   t32 = zext<?>(v3963)
   t33 = (v3971 >> 0x17)
   t34 = concat(0x0, (((~(v4027) & ~(v4031)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v4035)
   t36 = zext<?>(v4051)
   t37 = zext<?>(v4060)
   t38 = (v4061 << 0x17)
   t39 = (v3964 | v4071)
   t40 = zext<?>(v4085)
   t41 = (v4093 >> 0x2e)
   t42 = concat(0x0, ((v4132 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4136)
   t44 = concat(0x0, (((~(v4176) & ~(v4180)) == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4184)
   t46 = zext<?>(v4239)
   t47 = zext<?>(v4248)
   t48 = (v4249 << 0x2e)
   t49 = (v4078 & v3852)
   t50 = (v4264 | v4257)
   t51 = (v4280 ^ v4278)
   t52 = (v4284 * v4278)
   t53 = (v4295 >> 0x3c)
   t54 = (v4323 >> 0x36)
   t55 = zext<?>(v4334)
   t56 = (v4327 >> (zext<64>(extract<7:0>(v4297)) & 0x3f))
   t57 = (v4346 ^ v4344)
   t58 = (v4348 * v4344)
   t59 = (v4359 >> 0x3c)
   t60 = (v4368 >> 0x36)
   t61 = zext<?>(v4379)
   t62 = (v4372 >> (zext<64>(extract<7:0>(v4361)) & 0x3f))
   t63 = (v4337 ^ v4291)
   t64 = (v4389 * v4278)
   t65 = (v4382 ^ v4355)
   t66 = (v4400 * v4344)
   t67 = (v4407 ^ v4396)
   t68 = concat(0x0, ((v4435 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4439)
   t70 = (v4462 ^ v4449)
   t71 = (v4464 * v4449)
   t72 = (v4475 >> 0x3c)
   t73 = (v4484 >> 0x36)
   t74 = zext<?>(v4499)
   t75 = (v4492 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t76 = (v4502 ^ v4471)
   t77 = (v4509 * v4449)
   t78 = (v4516 ^ v4418)
   t79 = concat(0x0, ((v4553 == 1) ? 0x1 : 0x0))
   t80 = (v4282 ^ v4570)
   t81 = (v4572 * v4570)
   t82 = (v4583 >> 0x3c)
   t83 = (v4592 >> 0x36)
   t84 = zext<?>(v4603)
   t85 = (v4596 >> (zext<64>(extract<7:0>(v4585)) & 0x3f))
   t86 = (v4606 ^ v4579)
   t87 = (v4613 * v4570)
   t88 = zext<?>(v4624)
   t89 = concat(extract<63:8>(v4625), (((v4553 == 1) ? 0x1 : 0x0) & ((v4435 == 1) ? 0x1 : 0x0)))
   t90 = (v4620 ^ v4418)
   t91 = concat(0x0, ((v4649 == 1) ? 0x1 : 0x0))
   t92 = zext<?>(v4663)
   t93 = zext<?>(v4666)
   t94 = (v3910 * v4667)
   t95 = (v4674 + v3307)
   t96 = (v4699 - v4701)
   t97 = (v4711 * v3045)
   t98 = (v4713 + v4717)
   t99 = (v4719 * v4678)
  t100 = (v4727 + v4703)
  t101 = (v4783 * v4731)
  t102 = (v4801 + v4809)
  t103 = zext<?>(v4825)
  t104 = zext<?>(v4830)
  t105 = concat(0x0, ((v4847 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v4857)
  t107 = (v4866 << 0x17)
  t108 = (v4831 | v4868)
  t109 = concat(0x0, ((v4894 == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v4898)
  t111 = zext<?>(v4906)
  t112 = (v4907 << 0x2e)
  t113 = (v4875 & v4922)
  t114 = (v4924 | v4915)
  t115 = (v4938 - v4931)
  t116 = (v4931 - v4701)
  t117 = (v4940 * v4731)
  t118 = (v4967 + v4948)
  t119 = (v5035 + v2831)
  t120 = (v5006 * v4731)
  t121 = (v5061 + v5055)
  t122 = (v5976 - v5978)
  t123 = (v5968 + v2916)
  t124 = (v5930 + v5978)
  t125 = zext<?>(v6159)
  t126 = zext<?>(v6164)
  t127 = concat(0x0, ((v6181 == 1) ? 0x1 : 0x0))
  t128 = zext<?>(v6191)
  t129 = (v6200 << 0x17)
  t130 = (v6165 | v6202)
  t131 = concat(0x0, ((v6228 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v6232)
  t133 = zext<?>(v6240)
  t134 = (v6241 << 0x2e)
  t135 = (v6209 & v6256)
  t136 = (v6258 | v6249)
  t137 = (v6272 - v6265)
  t138 = (v6265 - v5878)
  t139 = (v6274 * v6292)
  t140 = (v6294 + v6284)
  t141 = (v6325 - v6034)
  t142 = (v6347 - v6282)
  t143 = zext<?>(v6371)
  t144 = zext<?>(v6376)
  t145 = concat(0x0, ((v6393 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6403)
  t147 = (v6412 << 0x17)
  t148 = (v6377 | v6414)
  t149 = concat(0x0, ((v6440 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6444)
  t151 = zext<?>(v6452)
  t152 = (v6453 << 0x2e)
  t153 = (v6421 & v6256)
  t154 = (v6468 | v6461)
  t155 = (v6484 - v6357)
  t156 = (v6496 - v6477)
  t157 = (v6498 * v6292)
  t158 = (v6486 + v6506)
  t159 = (v6538 + v6374)
  t160 = (v6477 - v6573)
  t161 = (v6581 + v6518)
  t162 = (v6611 + v6603)
  t163 = concat(extract<63:8>(v6518), 0xd8)
  t164 = zext<?>(v7417)
  t165 = zext<?>(v7475)
  t166 = zext<?>(v7549)
  t167 = zext<?>(v7672)
  t168 = zext<?>(v7761)
  t169 = zext<?>(v7870)
  t170 = (v7981 ^ v7979)
  t171 = (v7983 * v7979)
  t172 = (v7994 >> 0x3c)
  t173 = (v8003 >> 0x36)
  t174 = zext<?>(v8016)
  t175 = (v8009 >> (zext<64>(extract<7:0>(v7996)) & 0x3f))
  t176 = (v8019 ^ v7990)
  t177 = (v8026 * v7979)
  t178 = (v8033 ^ v4418)
  t179 = (v8140 + v8088)
  t180 = (v9055 ^ v9051)
  t181 = (v9057 * v9051)
  t182 = (v9068 >> 0x3c)
  t183 = (v9077 >> 0x36)
  t184 = zext<?>(v9088)
  t185 = (v9081 >> (zext<64>(extract<7:0>(v9070)) & 0x3f))
  t186 = (v9091 ^ v9064)
  t187 = (v9098 * v9051)
  t188 = (v9111 ^ v9109)
  t189 = (v9113 * v9109)
  t190 = (v9124 >> 0x3c)
  t191 = (v9133 >> 0x36)
  t192 = zext<?>(v9146)
  t193 = (v9139 >> (zext<64>(extract<7:0>(v9126)) & 0x3f))
  t194 = (v9149 ^ v9135)
  t195 = (v9156 * v9109)
  t196 = (v9163 ^ v9105)
  t197 = (v9185 ^ v9167)
  t198 = (v9194 + v9187)
  t199 = (v9204 - v9010)
  t200 = zext<?>(v9229)
  t201 = zext<?>(v9232)
  t202 = (v9260 >> 0x17)
  t203 = concat(0x0, (((~(v9278) & ~(v9282)) == 1) ? 0x1 : 0x0))
  t204 = zext<?>(v9286)
  t205 = zext<?>(v9295)
  t206 = (v9296 << 0x17)
  t207 = (v9233 | v9306)
  t208 = (v9196 >> 0x2e)
  t209 = zext<?>(v9334)
  t210 = zext<?>(v9343)
  t211 = concat(0x0, (((~(v9360) & ~(v9364)) == 1) ? 0x1 : 0x0))
  t212 = concat(0x0, ((v9380 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v9384)
  t214 = zext<?>(v9392)
  t215 = zext<?>(v9400)
  t216 = (v9401 << 0x2e)
  t217 = (v9313 & v9416)
  t218 = (v9418 | v9409)
  t219 = (v9425 - v9010)
  t220 = (v9010 + v9214)
  t221 = (v9432 - v9214)
  t222 = (v9513 - v9515)
  t223 = (v9549 - v9515)
  t224 = (v9703 - v9696)
  t225 = (v9705 + v9713)
  t226 = (v9721 - v9696)
  t227 = (v9731 + v9713)
  t228 = (v9761 + v9713)
  t229 = (v9915 + v9896)
  t230 = (v9890 + v9941)
  t231 = (v9896 - v9941)
  t232 = (v9953 + v3947)
  t233 = (v10027 - v2831)
  t234 = (v10029 + v3084)
  t235 = zext<?>(v10132)
  t236 = zext<?>(v10144)
  t237 = (v10642 ^ v9167)
  t238 = (v10651 + v10644)
  t239 = zext<?>(v10726)
  t240 = zext<?>(v10729)
  t241 = (v10755 >> 0x17)
  t242 = concat(0x0, (((~(v10773) & ~(v10777)) == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v10781)
  t244 = zext<?>(v10790)
  t245 = zext<?>(v10799)
  t246 = (v10791 << 0x17)
  t247 = (v10730 | v10807)
  t248 = (v10653 >> 0x2e)
  t249 = zext<?>(v10835)
  t250 = concat(0x0, (((~(v10853) & ~(v10857)) == 1) ? 0x1 : 0x0))
  t251 = concat(0x0, ((v10977 == 1) ? 0x1 : 0x0))
  t252 = zext<?>(v10981)
  t253 = zext<?>(v10989)
  t254 = zext<?>(v10997)
  t255 = (v10814 & v11006)
  t256 = (v10998 << 0x2e)
  t257 = (v11008 + v11015)
  t258 = (v11763 * v11761)
  t259 = (v11769 >> 0x20)
  t260 = (v11778 >> 0x3c)
  t261 = (v11771 >> (zext<64>(extract<7:0>(v11780)) & 0x3f))
  t262 = (v11787 ^ v11765)
  t263 = (v11794 * v11761)
  t264 = (v11801 ^ v11759)
  t265 = (v11812 * v11805)
  t266 = -(v11814)
  t267 = (v11830 * v11805)
  t268 = -(v11832)
  t269 = (v11848 * v11805)
  t270 = -(v11850)
  t271 = (v11866 * v11805)
  t272 = -(v11868)
  t273 = (v11884 * v11805)
  t274 = (v11890 ^ v11759)
  t275 = (v11892 ^ v11886)
  t276 = (v11906 * v11805)
  t277 = (v11912 - v11908)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2050)
  t286 = extract<55:48>(v2050)
  t287 = extract<47:40>(v2050)
  t288 = extract<39:32>(v2050)
  t289 = extract<31:24>(v2050)
  t290 = extract<23:16>(v2050)
  t291 = extract<15:8>(v2050)
  t292 = extract<63:56>(v2056)
  t293 = extract<55:48>(v2056)
  t294 = extract<47:40>(v2056)
  t295 = extract<39:32>(v2056)
  t296 = extract<31:24>(v2056)
  t297 = extract<23:16>(v2056)
  t298 = extract<15:8>(v2056)
  t299 = extract<63:56>(v2048)
  t300 = extract<55:48>(v2048)
  t301 = extract<47:40>(v2048)
  t302 = extract<39:32>(v2048)
  t303 = extract<31:24>(v2048)
  t304 = extract<23:16>(v2048)
  t305 = extract<15:8>(v2048)
  t306 = extract<63:56>(v2049)
  t307 = extract<55:48>(v2049)
  t308 = extract<47:40>(v2049)
  t309 = extract<39:32>(v2049)
  t310 = extract<31:24>(v2049)
  t311 = extract<23:16>(v2049)
  t312 = extract<15:8>(v2049)
  t313 = extract<63:56>(v2055)
  t314 = extract<55:48>(v2055)
  t315 = extract<47:40>(v2055)
  t316 = extract<39:32>(v2055)
  t317 = extract<31:24>(v2055)
  t318 = extract<23:16>(v2055)
  t319 = extract<15:8>(v2055)
  t320 = extract<63:56>(v2054)
  t321 = extract<55:48>(v2054)
  t322 = extract<47:40>(v2054)
  t323 = extract<39:32>(v2054)
  t324 = extract<31:24>(v2054)
  t325 = extract<23:16>(v2054)
  t326 = extract<15:8>(v2054)
  t327 = extract<63:56>(v2051)
  t328 = extract<55:48>(v2051)
  t329 = extract<47:40>(v2051)
  t330 = extract<39:32>(v2051)
  t331 = extract<31:24>(v2051)
  t332 = extract<23:16>(v2051)
  t333 = extract<15:8>(v2051)
  t334 = extract<63:56>(v2247)
  t335 = extract<55:48>(v2247)
  t336 = extract<47:40>(v2247)
  t337 = extract<39:32>(v2247)
  t338 = extract<31:24>(v2247)
  t339 = extract<23:16>(v2247)
  t340 = extract<15:8>(v2247)
  t341 = extract<63:56>(v2058)
  t342 = extract<55:48>(v2058)
  t343 = extract<47:40>(v2058)
  t344 = extract<39:32>(v2058)
  t345 = extract<31:24>(v2058)
  t346 = extract<23:16>(v2058)
  t347 = extract<15:8>(v2058)
  t348 = extract<63:56>(v2053)
  t349 = extract<55:48>(v2053)
  t350 = extract<47:40>(v2053)
  t351 = extract<39:32>(v2053)
  t352 = extract<31:24>(v2053)
  t353 = extract<23:16>(v2053)
  t354 = extract<15:8>(v2053)
  t355 = extract<63:56>(v2057)
  t356 = extract<55:48>(v2057)
  t357 = extract<47:40>(v2057)
  t358 = extract<39:32>(v2057)
  t359 = extract<31:24>(v2057)
  t360 = extract<23:16>(v2057)
  t361 = extract<15:8>(v2057)
  t362 = extract<63:56>(v2805)
  t363 = extract<55:48>(v2805)
  t364 = extract<47:40>(v2805)
  t365 = extract<39:32>(v2805)
  t366 = extract<31:24>(v2805)
  t367 = extract<23:16>(v2805)
  t368 = extract<15:8>(v2805)
  t369 = extract<63:56>(v2955)
  t370 = extract<55:48>(v2955)
  t371 = extract<47:40>(v2955)
  t372 = extract<39:32>(v2955)
  t373 = extract<31:24>(v2955)
  t374 = extract<23:16>(v2955)
  t375 = extract<15:8>(v2955)
  t376 = extract<63:56>(v2916)
  t377 = extract<55:48>(v2916)
  t378 = extract<47:40>(v2916)
  t379 = extract<39:32>(v2916)
  t380 = extract<31:24>(v2916)
  t381 = extract<23:16>(v2916)
  t382 = extract<15:8>(v2916)
  t383 = extract<63:56>(v2993)
  t384 = extract<55:48>(v2993)
  t385 = extract<47:40>(v2993)
  t386 = extract<39:32>(v2993)
  t387 = extract<31:24>(v2993)
  t388 = extract<23:16>(v2993)
  t389 = extract<15:8>(v2993)
  t390 = extract<63:56>(v3006)
  t391 = extract<55:48>(v3006)
  t392 = extract<47:40>(v3006)
  t393 = extract<39:32>(v3006)
  t394 = extract<31:24>(v3006)
  t395 = extract<23:16>(v3006)
  t396 = extract<15:8>(v3006)
  t397 = extract<63:56>(v3019)
  t398 = extract<55:48>(v3019)
  t399 = extract<47:40>(v3019)
  t400 = extract<39:32>(v3019)
  t401 = extract<31:24>(v3019)
  t402 = extract<23:16>(v3019)
  t403 = extract<15:8>(v3019)
  t404 = extract<63:56>(v3045)
  t405 = extract<55:48>(v3045)
  t406 = extract<47:40>(v3045)
  t407 = extract<39:32>(v3045)
  t408 = extract<31:24>(v3045)
  t409 = extract<23:16>(v3045)
  t410 = extract<15:8>(v3045)
  t411 = extract<63:56>(v3071)
  t412 = extract<55:48>(v3071)
  t413 = extract<47:40>(v3071)
  t414 = extract<39:32>(v3071)
  t415 = extract<31:24>(v3071)
  t416 = extract<23:16>(v3071)
  t417 = extract<15:8>(v3071)
  t418 = extract<63:56>(v3084)
  t419 = extract<55:48>(v3084)
  t420 = extract<47:40>(v3084)
  t421 = extract<39:32>(v3084)
  t422 = extract<31:24>(v3084)
  t423 = extract<23:16>(v3084)
  t424 = extract<15:8>(v3084)
  t425 = extract<63:56>(v3412)
  t426 = extract<55:48>(v3412)
  t427 = extract<47:40>(v3412)
  t428 = extract<39:32>(v3412)
  t429 = extract<31:24>(v3412)
  t430 = extract<23:16>(v3412)
  t431 = extract<15:8>(v3412)
  t432 = extract<31:0>(v2831)
  t433 = (v3687 & 0x7fffff)
  t434 = extract<31:0>((0x30 + v2831))
  t435 = (v3698 & 0x7fffff)
  t436 = extract<63:56>(v2831)
  t437 = extract<55:48>(v2831)
  t438 = extract<47:40>(v2831)
  t439 = extract<39:32>(v2831)
  t440 = extract<31:24>(v2831)
  t441 = extract<23:16>(v2831)
  t442 = extract<15:8>(v2831)
  t443 = extract<63:56>(v3724)
  t444 = extract<55:48>(v3724)
  t445 = extract<47:40>(v3724)
  t446 = extract<39:32>(v3724)
  t447 = extract<31:24>(v3724)
  t448 = extract<23:16>(v3724)
  t449 = extract<15:8>(v3724)
  t450 = extract<31:0>(v3724)
  t451 = (v3742 & 0x7fffff)
  t452 = (v3701 - v3690)
  t453 = (v3761 + zext<?>(v3755))
  t454 = (v3764 & 0x7fffff)
  t455 = extract<63:56>(v3799)
  t456 = extract<55:48>(v3799)
  t457 = extract<47:40>(v3799)
  t458 = extract<39:32>(v3799)
  t459 = extract<31:24>(v3799)
  t460 = extract<23:16>(v3799)
  t461 = extract<15:8>(v3799)
  t462 = (v3789 - v3745)
  t463 = (extract<31:0>(v3799) + zext<?>(v3819))
  t464 = extract<31:0>(v3947)
  t465 = (v3951 - 0x3dd16026)
  t466 = (v3954 & 0x7fffff)
  t467 = extract<63:56>(v3973)
  t468 = extract<55:48>(v3973)
  t469 = extract<47:40>(v3973)
  t470 = extract<39:32>(v3973)
  t471 = extract<31:24>(v3973)
  t472 = extract<23:16>(v3973)
  t473 = extract<15:8>(v3973)
  t474 = (0x2e9fda - v3963)
  t475 = extract<31:0>((v4033 + v3980))
  t476 = (v4035 - 0x8cb77e7b)
  t477 = (v4051 - 0x1)
  t478 = (v4060 & 0x7fffff)
  t479 = extract<63:56>(v4095)
  t480 = extract<55:48>(v4095)
  t481 = extract<47:40>(v4095)
  t482 = extract<39:32>(v4095)
  t483 = extract<31:24>(v4095)
  t484 = extract<23:16>(v4095)
  t485 = extract<15:8>(v4095)
  t486 = (v4035 & 0x7fffff)
  t487 = (extract<31:0>(v4134) & extract<31:0>(v4033))
  t488 = (0x488184 - v4085)
  t489 = (extract<31:0>(v4182) | v4136)
  t490 = (v4184 + extract<31:0>(v4095))
  t491 = (v4239 - 0xe51a)
  t492 = extract<31:0>(v4297)
  t493 = extract<31:0>(v4361)
  t494 = (v4411 - v4420)
  t495 = extract<31:0>(v4437)
  t496 = ((v4435 == 1) ? 0x1 : 0x0)
  t497 = extract<63:56>(v4282)
  t498 = extract<55:48>(v4282)
  t499 = extract<47:40>(v4282)
  t500 = extract<39:32>(v4282)
  t501 = extract<31:24>(v4282)
  t502 = extract<23:16>(v4282)
  t503 = extract<15:8>(v4282)
  t504 = extract<31:0>(v4477)
  t505 = extract<63:56>(v4418)
  t506 = extract<55:48>(v4418)
  t507 = extract<47:40>(v4418)
  t508 = extract<39:32>(v4418)
  t509 = extract<31:24>(v4418)
  t510 = extract<23:16>(v4418)
  t511 = extract<15:8>(v4418)
  t512 = (v4531 - v4538)
  t513 = extract<31:0>(v4585)
  t514 = extract<31:0>(v4557)
  t515 = (v4634 - v4641)
  t516 = ((v4649 == 1) ? 0x1 : 0x0)
  t517 = extract<31:0>(v4653)
  t518 = (((v4553 == 1) ? 0x1 : 0x0) & ((v4435 == 1) ? 0x1 : 0x0))
  t519 = zext<?>(v4662)
  t520 = (v4663 & extract<31:0>(v4653))
  t521 = extract<63:56>(v3947)
  t522 = extract<55:48>(v3947)
  t523 = extract<47:40>(v3947)
  t524 = extract<39:32>(v3947)
  t525 = extract<31:24>(v3947)
  t526 = extract<23:16>(v3947)
  t527 = extract<15:8>(v3947)
  t528 = extract<31:0>((0x4 + v3947))
  t529 = (v4825 & 0x7fffff)
  t530 = (v4830 - 0x4)
  t531 = (extract<31:0>(v4855) + extract<31:0>(v4853))
  t532 = (v4857 & 0x7fffff)
  t533 = (extract<31:0>(v4896) & extract<31:0>(v4853))
  t534 = (v4898 + extract<31:0>(v4095))
  t535 = extract<63:56>(v4731)
  t536 = extract<55:48>(v4731)
  t537 = extract<47:40>(v4731)
  t538 = extract<39:32>(v4731)
  t539 = extract<31:24>(v4666)
  t540 = extract<23:16>(v4666)
  t541 = extract<15:8>(v4666)
  t542 = extract<31:0>((0x8 + v6157))
  t543 = (v6159 & 0x7fffff)
  t544 = (v6164 - 0x8)
  t545 = (extract<31:0>(v6189) + extract<31:0>(v6187))
  t546 = (v6191 & 0x7fffff)
  t547 = (extract<31:0>(v6230) & extract<31:0>(v6187))
  t548 = (v6232 + extract<31:0>(v4095))
  t549 = extract<31:0>((0x28 + v6333))
  t550 = (v6371 & 0x7fffff)
  t551 = (v6376 - 0x28)
  t552 = (extract<31:0>(v6401) + extract<31:0>(v6399))
  t553 = (v6403 & 0x7fffff)
  t554 = (extract<31:0>(v6442) & extract<31:0>(v6399))
  t555 = (v6444 + extract<31:0>(v3799))
  t556 = extract<63:56>(v6635)
  t557 = extract<55:48>(v6635)
  t558 = extract<47:40>(v6635)
  t559 = extract<39:32>(v6635)
  t560 = extract<31:24>(v6635)
  t561 = extract<23:16>(v6635)
  t562 = extract<15:8>(v6635)
  t563 = extract<31:0>(v7415)
  t564 = extract<31:0>(v7996)
  t565 = extract<31:0>(v9070)
  t566 = extract<31:0>(v9126)
  t567 = extract<63:56>(v9167)
  t568 = extract<55:48>(v9167)
  t569 = extract<47:40>(v9167)
  t570 = extract<39:32>(v9167)
  t571 = extract<31:24>(v9167)
  t572 = extract<23:16>(v9167)
  t573 = extract<15:8>(v9167)
  t574 = extract<31:0>((v9196 + v8808))
  t575 = (v9229 & 0x7fffff)
  t576 = (0x1ff000 - v9232)
  t577 = (extract<31:0>(v9262) + extract<31:0>(v9284))
  t578 = (0xfffe00 + v9286)
  t579 = (extract<31:0>(v9327) + 0x1)
  t580 = (v9295 & 0x7fffff)
  t581 = (0x7ffe00 - v9343)
  t582 = (v9286 & 0x7fffff)
  t583 = (extract<31:0>(v9382) & extract<31:0>(v9284))
  t584 = (v9384 | extract<31:0>(v9366))
  t585 = (v9392 + v9334)
  t586 = extract<63:56>(v9494)
  t587 = extract<55:48>(v9494)
  t588 = extract<47:40>(v9494)
  t589 = extract<39:32>(v9494)
  t590 = extract<31:24>(v9494)
  t591 = extract<23:16>(v9494)
  t592 = extract<15:8>(v9494)
  t593 = extract<63:56>(v9673)
  t594 = extract<55:48>(v9673)
  t595 = extract<47:40>(v9673)
  t596 = extract<39:32>(v9673)
  t597 = extract<31:24>(v9673)
  t598 = extract<23:16>(v9673)
  t599 = extract<15:8>(v9673)
  t600 = extract<63:56>(v10077)
  t601 = extract<55:48>(v10077)
  t602 = extract<47:40>(v10077)
  t603 = extract<39:32>(v10077)
  t604 = extract<31:24>(v10077)
  t605 = extract<23:16>(v10077)
  t606 = extract<15:8>(v10077)
  t607 = (extract<31:0>(v10142) & extract<31:0>(v4653))
  t608 = extract<31:0>((v10653 + v10403))
  t609 = (v10726 & 0x7fffff)
  t610 = (0x7fb669 - v10729)
  t611 = (extract<31:0>(v10757) + extract<31:0>(v10779))
  t612 = (0x2ff + v10781)
  t613 = (0x7fffff & v10790)
  t614 = extract<31:0>(v10828)
  t615 = (0x2ff - v10799)
  t616 = extract<63:56>(v10874)
  t617 = extract<55:48>(v10874)
  t618 = extract<47:40>(v10874)
  t619 = extract<39:32>(v10874)
  t620 = extract<31:24>(v10874)
  t621 = extract<23:16>(v10874)
  t622 = extract<15:8>(v10874)
  t623 = extract<63:56>(v10887)
  t624 = extract<55:48>(v10887)
  t625 = extract<47:40>(v10887)
  t626 = extract<39:32>(v10887)
  t627 = extract<31:24>(v10887)
  t628 = extract<23:16>(v10887)
  t629 = extract<15:8>(v10887)
  t630 = extract<63:56>(v10019)
  t631 = extract<55:48>(v10019)
  t632 = extract<47:40>(v10019)
  t633 = extract<39:32>(v10019)
  t634 = extract<31:24>(v10019)
  t635 = extract<23:16>(v10019)
  t636 = extract<15:8>(v10019)
  t637 = extract<63:56>(v10924)
  t638 = extract<55:48>(v10924)
  t639 = extract<47:40>(v10924)
  t640 = extract<39:32>(v10924)
  t641 = extract<31:24>(v10924)
  t642 = extract<23:16>(v10924)
  t643 = extract<15:8>(v10924)
  t644 = (v10781 & 0x7fffff)
  t645 = (extract<31:0>(v10979) & extract<31:0>(v10779))
  t646 = (v10981 | extract<31:0>(v10963))
  t647 = (v10989 + v10835)
  t648 = extract<63:56>(v11621)
  t649 = extract<55:48>(v11621)
  t650 = extract<47:40>(v11621)
  t651 = extract<39:32>(v11621)
  t652 = extract<31:24>(v11621)
  t653 = extract<23:16>(v11621)
  t654 = extract<15:8>(v11621)
  t655 = extract<63:56>(v11625)
  t656 = extract<55:48>(v11625)
  t657 = extract<47:40>(v11625)
  t658 = extract<39:32>(v11625)
  t659 = extract<31:24>(v11625)
  t660 = extract<23:16>(v11625)
  t661 = extract<15:8>(v11625)
  t662 = extract<63:56>(v11641)
  t663 = extract<55:48>(v11641)
  t664 = extract<47:40>(v11641)
  t665 = extract<39:32>(v11641)
  t666 = extract<31:24>(v11641)
  t667 = extract<23:16>(v11641)
  t668 = extract<15:8>(v11641)
  t669 = extract<63:56>(v11599)
  t670 = extract<55:48>(v11599)
  t671 = extract<47:40>(v11599)
  t672 = extract<39:32>(v11599)
  t673 = extract<31:24>(v11599)
  t674 = extract<23:16>(v11599)
  t675 = extract<15:8>(v11599)
  t676 = extract<63:56>(v11633)
  t677 = extract<55:48>(v11633)
  t678 = extract<47:40>(v11633)
  t679 = extract<39:32>(v11633)
  t680 = extract<31:24>(v11633)
  t681 = extract<23:16>(v11633)
  t682 = extract<15:8>(v11633)
  t683 = extract<7:0>(v11908)
  t684 = (0x2 * extract<7:0>(v11908))
  t685 = (0x3 * extract<7:0>(v11908))
  t686 = (0x4 * extract<7:0>(v11908))
  t687 = (0x5 * extract<7:0>(v11908))
  t688 = (0x6 * extract<7:0>(v11908))
  t689 = (0x7 * extract<7:0>(v11908))
  t690 = (0x8 * extract<7:0>(v11908))
  t691 = (0x9 * extract<7:0>(v11908))
  t692 = (0xa * extract<7:0>(v11908))
  t693 = (0xb * extract<7:0>(v11908))
  t694 = (0xc * extract<7:0>(v11908))
  t695 = (0xd * extract<7:0>(v11908))
  t696 = (0xe * extract<7:0>(v11908))
  t697 = (0xf * extract<7:0>(v11908))
  t698 = (0x10 * extract<7:0>(v11908))
  t699 = (0x11 * extract<7:0>(v11908))
  t700 = (0x12 * extract<7:0>(v11908))
  t701 = (0x13 * extract<7:0>(v11908))
  t702 = (0x14 * extract<7:0>(v11908))
  t703 = (0x15 * extract<7:0>(v11908))
  t704 = (0x16 * extract<7:0>(v11908))
  t705 = (0x17 * extract<7:0>(v11908))
  t706 = (0x18 * extract<7:0>(v11908))
  t707 = (0x19 * extract<7:0>(v11908))
  t708 = (0x1a * extract<7:0>(v11908))
  t709 = (0x1b * extract<7:0>(v11908))
  t710 = (0x1c * extract<7:0>(v11908))
  t711 = (0x1d * extract<7:0>(v11908))
  t712 = (0x1e * extract<7:0>(v11908))
  t713 = (0x1f * extract<7:0>(v11908))
  t714 = (0x20 * extract<7:0>(v11908))
  t715 = (0x21 * extract<7:0>(v11908))
  t716 = (0x22 * extract<7:0>(v11908))
  t717 = (0x23 * extract<7:0>(v11908))
  t718 = (0x24 * extract<7:0>(v11908))
  t719 = (0x25 * extract<7:0>(v11908))
  t720 = (0x26 * extract<7:0>(v11908))
  t721 = (0x27 * extract<7:0>(v11908))
  t722 = (0x28 * extract<7:0>(v11908))
  t723 = (0x29 * extract<7:0>(v11908))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181056e8e: mov rax, qword ptr [r12]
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
    rbx = v2865;

    // 0x1808797d1: lea rdx, [r11 + r15]
    rdx = t5;

    // 0x1808797d5: imul rdx, rbx
    rdx = v3396;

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

    // 0x180879810: sub rdi, rsi
    rdi = v3307;

    // 0x180879813: add rsi, r9
    rsi = v3446;

    // 0x18087982a: add rsi, rdx
    rsi = t9;

    // 0x180879837: add rax, rsi
    rax = t10;

    // 0x18087985f: mov rdi, rsi
    rdi = v3559;

    // 0x1808798a4: mov r14, rcx
    r14 = v3271;

    // 0x1808798ab: add rsi, r8
    rsi = v3626;

    // 0x1808798b2: mov r8, rdi
    r8 = v3567;

    // 0x1808798b5: sub r8, rax
    r8 = v3652;

    // 0x1808798b8: add rax, r9
    rax = v3446;

    // 0x1808798c8: mov r9d, r10d
    r9 = t11;

    // 0x1808798cb: and r9d, ebx
    r9 = t12;

    // 0x1808798ce: lea edx, [r10 + 0x30]
    rdx = t13;

    // 0x1808798d2: and edx, ebx
    rdx = t14;

    // 0x1808798d4: mov rdi, r10
    rdi = v2831;

    // 0x1808798d7: mov r11, r10
    r11 = v2831;

    // 0x1808798de: shr rdi, 0x17
    rdi = t15;

    // 0x1808798e9: mov r10d, edi
    r10 = t16;

    // 0x1808798ec: and r10d, ebx
    r10 = t17;

    // 0x1808798f2: mov r9d, edi
    r9 = t18;

    // 0x1808798f5: adc r9d, 0
    r9 = t19;

    // 0x1808798f9: mov r15d, r9d
    r15 = t19;

    // 0x1808798fc: shl r9, 0x17
    r9 = t20;

    // 0x180879900: or rdx, r9
    rdx = t21;

    // 0x180879903: and r15d, ebx
    r15 = t22;

    // 0x180879906: mov r9, r11
    r9 = v3711;

    // 0x180879909: shr r9, 0x2e
    r9 = t23;

    // 0x180879917: adc r9d, 0
    r9 = t24;

    // 0x18087991f: shl r9, 0x2e
    r9 = t25;

    // 0x18087992d: and rdx, r8
    rdx = t26;

    // 0x180879937: sub rdx, rcx
    rdx = t27;

    // 0x18087993a: add rdx, r9
    rdx = t28;

    // 0x180879960: mov rdi, qword ptr [rdx + rcx]
    rdi = v3640;

    // 0x18087997c: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3045;

    // 0x180879980: imul r14, rcx
    r14 = t29;

    // 0x180879984: mov ecx, r14d
    rcx = t30;

    // 0x180879987: sub ecx, edi
    rcx = t31;

    // 0x180879989: and ecx, edx
    rcx = t32;

    // 0x18087998b: mov rdx, r14
    rdx = v3947;

    // 0x18087998e: shr rdx, 0x17
    rdx = t33;

    // 0x180879992: mov rax, rdx
    rax = v3973;

    // 0x180879999: mov rsi, rdi
    rsi = v3922;

    // 0x1808799ae: seta r9b
    r9 = t34;

    // 0x1808799b2: lea r10d, [r9 + rax]
    r10 = t35;

    // 0x1808799bd: mov r12d, r10d
    r12 = t35;

    // 0x1808799c0: sub r12d, esi
    r12 = t36;

    // 0x1808799c3: sub r12d, edx
    r12 = t37;

    // 0x1808799c6: mov eax, r12d
    rax = t37;

    // 0x1808799c9: shl r12, 0x17
    r12 = t38;

    // 0x1808799cd: or rcx, r12
    rcx = t39;

    // 0x1808799d0: and eax, ebx
    rax = t40;

    // 0x1808799d2: mov r11, r14
    r11 = v3947;

    // 0x1808799d5: shr r11, 0x2e
    r11 = t41;

    // 0x1808799eb: sete r12b
    r12 = t42;

    // 0x1808799ef: and r12d, r9d
    r12 = t43;

    // 0x1808799fd: seta r9b
    r9 = t44;

    // 0x180879a01: or r9d, r12d
    r9 = t45;

    // 0x180879a1b: add r9d, r11d
    r9 = t46;

    // 0x180879a1e: sub r9d, r10d
    r9 = t47;

    // 0x180879a21: shl r9, 0x2e
    r9 = t48;

    // 0x180879a25: and rcx, r8
    rcx = t49;

    // 0x180879a28: or rcx, r9
    rcx = t50;

    // 0x180879a35: mov r9, rcx
    r9 = v4271;

    // 0x180879a38: mov r8, rcx
    r8 = v4271;

    // 0x180879a3b: xor r9, r11
    r9 = t51;

    // 0x180879a3e: imul r9, r11
    r9 = t52;

    // 0x180879a42: mov rdx, r9
    rdx = v4291;

    // 0x180879a45: shr rdx, 0x3c
    rdx = t53;

    // 0x180879a49: mov r13, qword ptr [rbp - 0x28]
    r13 = v3269;

    // 0x180879a56: mov rax, r9
    rax = v4291;

    // 0x180879a5b: shr rax, cl
    rax = t54;

    // 0x180879a5e: mov ecx, edx
    rcx = t55;

    // 0x180879a60: shr rax, cl
    rax = t56;

    // 0x180879a6d: mov r10, r8
    r10 = v4282;

    // 0x180879a70: xor r10, rsi
    r10 = t57;

    // 0x180879a73: imul r10, rsi
    r10 = t58;

    // 0x180879a77: mov rdx, r10
    rdx = v4355;

    // 0x180879a7a: shr rdx, 0x3c
    rdx = t59;

    // 0x180879a7e: mov r12, r10
    r12 = v4355;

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
    r11 = v4396;

    // 0x180879aae: sete cl
    rcx = t68;

    // 0x180879ab1: mov r10d, ecx
    r10 = t69;

    // 0x180879acb: mov rsi, r8
    rsi = v4282;

    // 0x180879ace: xor rsi, rax
    rsi = t70;

    // 0x180879ad1: imul rsi, rax
    rsi = t71;

    // 0x180879ad5: mov rdx, rsi
    rdx = v4471;

    // 0x180879ad8: shr rdx, 0x3c
    rdx = t72;

    // 0x180879adc: mov r9, rsi
    r9 = v4471;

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
    r12 = v4555;

    // 0x180879b20: xor r8, rax
    r8 = t80;

    // 0x180879b23: imul r8, rax
    r8 = t81;

    // 0x180879b27: mov rdx, r8
    rdx = v4579;

    // 0x180879b2a: shr rdx, 0x3c
    rdx = t82;

    // 0x180879b2e: mov r9, r8
    r9 = v4579;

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
    rdx = v4667;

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
    rdi = v4678;

    // 0x180879baa: add rcx, rax
    rcx = t100;

    // 0x180879bad: mov r11, qword ptr [rbp - 0x38]
    r11 = v3271;

    // 0x180879bcd: mov r15, qword ptr [rbp - 0x10]
    r15 = v3881;

    // 0x180879bd1: mov rcx, r15
    rcx = v4769;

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
    rsi = v3973;

    // 0x180879c1a: add esi, eax
    rsi = t106;

    // 0x180879c1c: mov r9, rsi
    r9 = v4858;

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
    rax = v4717;

    // 0x180879c51: sub rax, rdx
    rax = t115;

    // 0x180879c54: sub rdx, rbx
    rdx = t116;

    // 0x180879c5b: imul rax, rdi
    rax = t117;

    // 0x180879c5f: add rax, rdx
    rax = t118;

    // 0x180879c6c: mov rsi, r15
    rsi = v4769;

    // 0x180879c6f: mov rax, r15
    rax = v4769;

    // 0x180879c9d: mov rdx, r15
    rdx = v5025;

    // 0x180879ca3: add rdx, qword ptr [rbp - 0x60]
    rdx = t119;

    // 0x180879cac: imul rcx, rdi
    rcx = t120;

    // 0x180879cb0: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3559;

    // 0x180879cb4: sub rdi, rdx
    rdi = v5059;

    // 0x180879cb7: add rdi, rcx
    rdi = t121;

    // 0x180879cba: add rdx, rbx
    rdx = v4701;

    // 0x180879cde: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3431;

    // 0x180879cf5: mov r10, rbx
    r10 = v5122;

    // 0x180879d02: mov rcx, r11
    rcx = v5089;

    // 0x180879d42: mov r10, rbx
    r10 = v5122;

    // 0x180879da3: mov rax, r13
    rax = v5432;

    // 0x180879dad: mov rdi, rax
    rdi = v5450;

    // 0x180879db4: mov r10, qword ptr [rbp - 0x28]
    r10 = v3269;

    // 0x180879dbf: mov rsi, rax
    rsi = v5450;

    // 0x180879dca: shr rsi, cl
    rsi = v5478;

    // 0x180879dd0: mov r14, rsi
    r14 = v5494;

    // 0x180879ddd: mov rsi, r13
    rsi = v5432;

    // 0x180879de7: mov rdi, rsi
    rdi = v5514;

    // 0x180879dee: mov r9, rsi
    r9 = v5514;

    // 0x180879e0a: mov r12, r14
    r12 = v5547;

    // 0x180879e38: mov rdx, r13
    rdx = v5432;

    // 0x180879e46: mov rdi, rdx
    rdi = v5629;

    // 0x180879e4d: mov rsi, rdx
    rsi = v5629;

    // 0x180879e91: mov r11, rcx
    r11 = v5734;

    // 0x180879ea5: mov rdx, r13
    rdx = v5432;

    // 0x180879eaf: mov rdi, rdx
    rdi = v5760;

    // 0x180879eb6: mov rsi, rdx
    rsi = v5760;

    // 0x180879f00: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5101;

    // 0x180879f08: mov rdx, rax
    rdx = v5863;

    // 0x180879f15: mov rax, qword ptr [rbp - 0x58]
    rax = v3032;

    // 0x180879f1c: sub r8, rcx
    r8 = v5890;

    // 0x180879f1f: imul r8, qword ptr [rbp - 0xd8]
    r8 = v5898;

    // 0x180879f2a: add r15, rcx
    r15 = v5910;

    // 0x180879f47: mov rax, r14
    rax = v5937;

    // 0x180879f4a: sub rax, rbx
    rax = v5939;

    // 0x180879f51: mov r15, rdx
    r15 = v5876;

    // 0x180879f65: mov rsi, rdx
    rsi = v5968;

    // 0x180879f68: mov r8, qword ptr [rbp - 0x60]
    r8 = v2831;

    // 0x180879f6c: sub rsi, r8
    rsi = t122;

    // 0x180879f6f: add rsi, rbx
    rsi = v5980;

    // 0x180879f72: add rsi, rax
    rsi = v5988;

    // 0x180879f75: add rdx, qword ptr [rbp - 0xe0]
    rdx = t123;

    // 0x180879f7c: mov r12, qword ptr [rbp - 0x18]
    r12 = v2895;

    // 0x180879f84: sub rdx, rsi
    rdx = v6004;

    // 0x180879f87: add rcx, r8
    rcx = t124;

    // 0x180879f8a: mov rbx, r8
    rbx = v5978;

    // 0x180879f8d: add rcx, rsi
    rcx = v6026;

    // 0x180879f90: mov r13, qword ptr [rbp - 0x38]
    r13 = v3271;

    // 0x180879f98: add rcx, rdx
    rcx = v6036;

    // 0x180879fac: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3123;

    // 0x180879fb3: sub rax, r9
    rax = v6060;

    // 0x180879fc2: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3136;

    // 0x180879fc9: sbb rdx, r8
    rdx = v6083;

    // 0x180879fd4: add rax, r9
    rax = v6073;

    // 0x180879ff7: mov rax, qword ptr [rbp - 0x120]
    rax = v3947;

    // 0x180879ffe: lea ecx, [rax + 8]
    rcx = t125;

    // 0x18087a006: and ecx, edi
    rcx = t126;

    // 0x18087a00d: setb al
    rax = t127;

    // 0x18087a010: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3973;

    // 0x18087a014: add esi, eax
    rsi = t128;

    // 0x18087a016: mov rdx, rsi
    rdx = v6192;

    // 0x18087a019: shl rdx, 0x17
    rdx = t129;

    // 0x18087a01d: or rcx, rdx
    rcx = t130;

    // 0x18087a028: sete dl
    rdx = t131;

    // 0x18087a02b: and edx, eax
    rdx = t132;

    // 0x18087a02d: add edx, dword ptr [rbp - 0x40]
    rdx = t133;

    // 0x18087a030: shl rdx, 0x2e
    rdx = t134;

    // 0x18087a03e: and rcx, rsi
    rcx = t135;

    // 0x18087a041: or rcx, rdx
    rcx = t136;

    // 0x18087a044: mov rax, r14
    rax = v5937;

    // 0x18087a047: sub rax, rcx
    rax = t137;

    // 0x18087a04a: mov rdx, r11
    rdx = v5878;

    // 0x18087a04d: sub rcx, r11
    rcx = t138;

    // 0x18087a050: mov r9, qword ptr [rbp - 0x70]
    r9 = v4731;

    // 0x18087a054: imul rax, r9
    rax = t139;

    // 0x18087a058: add rax, rcx
    rax = t140;

    // 0x18087a05f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5089;

    // 0x18087a06a: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3218;

    // 0x18087a074: mov rax, rbx
    rax = v6034;

    // 0x18087a077: sub r11, rbx
    r11 = t141;

    // 0x18087a07e: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3412;

    // 0x18087a085: sub rbx, rdx
    rbx = t142;

    // 0x18087a088: mov r15, rdx
    r15 = v6282;

    // 0x18087a08b: add rbx, r11
    rbx = v6349;

    // 0x18087a092: lea ecx, [rax + 0x28]
    rcx = t143;

    // 0x18087a095: mov r8, rax
    r8 = v6333;

    // 0x18087a098: and ecx, edi
    rcx = t144;

    // 0x18087a09f: setb al
    rax = t145;

    // 0x18087a0a2: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3724;

    // 0x18087a0a9: add edi, eax
    rdi = t146;

    // 0x18087a0ab: mov rdx, rdi
    rdx = v6404;

    // 0x18087a0ae: shl rdx, 0x17
    rdx = t147;

    // 0x18087a0b2: or rcx, rdx
    rcx = t148;

    // 0x18087a0bd: sete dl
    rdx = t149;

    // 0x18087a0c0: and edx, eax
    rdx = t150;

    // 0x18087a0c2: add edx, dword ptr [rbp - 0xb0]
    rdx = t151;

    // 0x18087a0c8: shl rdx, 0x2e
    rdx = t152;

    // 0x18087a0cc: and rcx, rsi
    rcx = t153;

    // 0x18087a0cf: mov rdi, rsi
    rdi = v6256;

    // 0x18087a0d2: or rcx, rdx
    rcx = t154;

    // 0x18087a0d5: mov rax, rcx
    rax = v6477;

    // 0x18087a0d8: sub rax, r15
    rax = t155;

    // 0x18087a0db: lea rdx, [rbx + r15]
    rdx = v6357;

    // 0x18087a0df: mov rsi, r14
    rsi = v5937;

    // 0x18087a0e2: sub rsi, rcx
    rsi = t156;

    // 0x18087a0e5: imul rsi, r9
    rsi = t157;

    // 0x18087a0e9: add rax, rsi
    rax = t158;

    // 0x18087a0ec: mov r14, rsi
    r14 = v6506;

    // 0x18087a0ef: sub rax, rbx
    rax = v6510;

    // 0x18087a0f2: mov r9, r13
    r9 = v6044;

    // 0x18087a0f9: mov r13, qword ptr [rax + rdx]
    r13 = v6310;

    // 0x18087a10a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3209;

    // 0x18087a121: add rax, r11
    rax = v6557;

    // 0x18087a124: add rdx, r8
    rdx = t159;

    // 0x18087a127: sub rcx, rdx
    rcx = t160;

    // 0x18087a12a: mov rsi, rdx
    rsi = v6573;

    // 0x18087a12d: add rcx, r14
    rcx = t161;

    // 0x18087a134: sub rcx, rax
    rcx = v6591;

    // 0x18087a141: add rdx, rcx
    rdx = t162;

    // 0x18087a144: add rsi, rax
    rsi = v6589;

    // 0x18087a14b: mov r11, r9
    r11 = v6528;

    // 0x18087a14e: add rsi, rdx
    rsi = v6621;

    // 0x18087a167: mov rax, r13
    rax = v6534;

    // 0x18087a179: mov rdx, rax
    rdx = v6693;

    // 0x18087a183: mov rdx, r13
    rdx = v6534;

    // 0x18087a19d: mov rax, r9
    rax = v6710;

    // 0x18087a1b7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3058;

    // 0x18087a1d7: mov rdx, r13
    rdx = v6534;

    // 0x18087a1f3: mov rdx, r13
    rdx = v6534;

    // 0x18087a20c: sub r8, rax
    r8 = v6931;

    // 0x18087a20f: add rax, r9
    rax = v6793;

    // 0x18087a216: add r8, rax
    r8 = v6947;

    // 0x18087a22a: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3149;

    // 0x18087a231: mov rax, r11
    rax = v6980;

    // 0x18087a234: xor rax, r9
    rax = v6978;

    // 0x18087a23b: mov r8, rax
    r8 = v6991;

    // 0x18087a24b: mov rdx, rax
    rdx = v6991;

    // 0x18087a266: mov rsi, r11
    rsi = v6980;

    // 0x18087a269: xor rsi, rax
    rsi = v7048;

    // 0x18087a270: mov r8, rsi
    r8 = v7059;

    // 0x18087a277: mov rdi, rsi
    rdi = v7059;

    // 0x18087a293: mov r15, r11
    r15 = v6980;

    // 0x18087a296: xor r15, r10
    r15 = v7096;

    // 0x18087a29d: mov r8, r15
    r8 = v7107;

    // 0x18087a2a4: mov r9, r15
    r9 = v7107;

    // 0x18087a2cd: mov rsi, r11
    rsi = v6980;

    // 0x18087a2d0: xor rsi, rax
    rsi = v7169;

    // 0x18087a2d7: mov r8, rsi
    r8 = v7180;

    // 0x18087a2de: mov r10, rsi
    r10 = v7180;

    // 0x18087a33a: xor r11, r9
    r11 = v7293;

    // 0x18087a341: mov r8, r11
    r8 = v7302;

    // 0x18087a348: mov r15, r11
    r15 = v7302;

    // 0x18087a377: mov rdi, rcx
    rdi = v7367;

    // 0x18087a388: mov r10, qword ptr [rbp - 0x50]
    r10 = v3431;

    // 0x18087a38c: mov r9, r10
    r9 = v7389;

    // 0x18087a38f: xor r9, rsi
    r9 = v7387;

    // 0x18087a396: mov r8, r9
    r8 = v7400;

    // 0x18087a39d: mov rdx, r9
    rdx = v7400;

    // 0x18087a3a0: mov r14b, byte ptr [rbp - 0x80]
    r14 = t163;

    // 0x18087a3a4: mov ecx, r14d
    rcx = t164;

    // 0x18087a3c1: mov r9, r10
    r9 = v7389;

    // 0x18087a3c4: mov r11, r10
    r11 = v7389;

    // 0x18087a3c7: xor r9, rsi
    r9 = v7447;

    // 0x18087a3ce: mov r8, r9
    r8 = v7460;

    // 0x18087a3d5: mov r10, r9
    r10 = v7460;

    // 0x18087a3d8: mov ecx, r14d
    rcx = t165;

    // 0x18087a405: mov r10, r11
    r10 = v7451;

    // 0x18087a408: mov r15, r11
    r15 = v7451;

    // 0x18087a40b: xor r10, r9
    r10 = v7521;

    // 0x18087a412: mov r8, r10
    r8 = v7534;

    // 0x18087a419: mov rbx, r10
    rbx = v7534;

    // 0x18087a41c: mov ecx, r14d
    rcx = t166;

    // 0x18087a443: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3269;

    // 0x18087a447: mov r11, qword ptr [rbp - 0x18]
    r11 = v2895;

    // 0x18087a45c: sub r10, r12
    r10 = v7621;

    // 0x18087a473: mov r9, r15
    r9 = v7525;

    // 0x18087a476: mov rax, r15
    rax = v7525;

    // 0x18087a479: xor r9, rsi
    r9 = v7644;

    // 0x18087a480: mov r8, r9
    r8 = v7657;

    // 0x18087a487: mov r15, r9
    r15 = v7657;

    // 0x18087a48a: mov ecx, r14d
    rcx = t167;

    // 0x18087a4b6: mov rdi, rsi
    rdi = v7733;

    // 0x18087a4c3: xor rax, rsi
    rax = v7737;

    // 0x18087a4ca: mov r8, rax
    r8 = v7746;

    // 0x18087a4d1: mov r15, rax
    r15 = v7746;

    // 0x18087a4d4: mov ecx, r14d
    rcx = t168;

    // 0x18087a4f6: add r10, r12
    r10 = v7595;

    // 0x18087a4f9: sub r15, r10
    r15 = v7811;

    // 0x18087a513: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5432;

    // 0x18087a51e: mov r8, rdx
    r8 = v7855;

    // 0x18087a525: mov r9, rdx
    r9 = v7855;

    // 0x18087a528: mov ecx, r14d
    rcx = t169;

    // 0x18087a546: add rsi, r10
    rsi = v7818;

    // 0x18087a549: sub r9, rsi
    r9 = v7900;

    // 0x18087a559: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5876;

    // 0x18087a572: sub rdx, rsi
    rdx = v7961;

    // 0x18087a575: sub rdx, rax
    rdx = v7963;

    // 0x18087a582: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4282;

    // 0x18087a589: xor rbx, r10
    rbx = t170;

    // 0x18087a58c: imul rbx, r10
    rbx = t171;

    // 0x18087a590: mov r8, rbx
    r8 = v7990;

    // 0x18087a593: shr r8, 0x3c
    r8 = t172;

    // 0x18087a597: mov r9, rbx
    r9 = v7990;

    // 0x18087a5a1: shr r9, cl
    r9 = t173;

    // 0x18087a5a4: mov ecx, r8d
    rcx = t174;

    // 0x18087a5a7: shr r9, cl
    r9 = t175;

    // 0x18087a5aa: xor r9, rbx
    r9 = t176;

    // 0x18087a5ad: imul r9, r10
    r9 = t177;

    // 0x18087a5b1: xor r9, qword ptr [rbp - 0x78]
    r9 = t178;

    // 0x18087a5b5: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3271;

    // 0x18087a5c9: sub r9, rsi
    r9 = v8037;

    // 0x18087a5cc: sub r9, rax
    r9 = v8072;

    // 0x18087a5cf: sub r9, rdx
    r9 = v8080;

    // 0x18087a5dc: mov r14, r13
    r14 = v6534;

    // 0x18087a5e6: mov r8, r14
    r8 = v8107;

    // 0x18087a5ed: mov rbx, r14
    rbx = v8107;

    // 0x18087a606: add r12, r9
    r12 = t179;

    // 0x18087a609: xor rbx, r14
    rbx = v8107;

    // 0x18087a61a: mov r14, r13
    r14 = v6534;

    // 0x18087a624: mov r8, r14
    r8 = v8172;

    // 0x18087a62b: mov r10, r14
    r10 = v8172;

    // 0x18087a641: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4731;

    // 0x18087a67a: mov rbx, r13
    rbx = v6534;

    // 0x18087a684: mov r8, rbx
    r8 = v8286;

    // 0x18087a68b: mov r14, rbx
    r14 = v8286;

    // 0x18087a697: shr r14, cl
    r14 = v8303;

    // 0x18087a6cd: mov r14, r13
    r14 = v6534;

    // 0x18087a6d7: mov r8, r14
    r8 = v8383;

    // 0x18087a6de: mov r15, r14
    r15 = v8383;

    // 0x18087a71d: mov rdi, rcx
    rdi = v8468;

    // 0x18087a735: mov r8, r13
    r8 = v8497;

    // 0x18087a73c: mov rbx, r13
    rbx = v8497;

    // 0x18087a74b: xor rbx, r13
    rbx = v8497;

    // 0x18087a755: sub rbx, rsi
    rbx = v8541;

    // 0x18087a758: sub rbx, rax
    rbx = v8548;

    // 0x18087a75b: sub rbx, rdx
    rbx = v8556;

    // 0x18087a75e: sub rbx, r12
    rbx = v8564;

    // 0x18087a76e: add rsi, qword ptr [rbp - 0x130]
    rsi = v2792;

    // 0x18087a775: add rsi, rax
    rsi = v8590;

    // 0x18087a778: add rsi, rdx
    rsi = v8598;

    // 0x18087a77b: add rsi, r12
    rsi = v8606;

    // 0x18087a78f: add rax, rcx
    rax = v8624;

    // 0x18087a7a3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5432;

    // 0x18087a7a7: mov rsi, rdi
    rsi = v8657;

    // 0x18087a7b1: mov r8, rsi
    r8 = v8668;

    // 0x18087a7b8: mov rax, rsi
    rax = v8668;

    // 0x18087a7da: mov rcx, rdi
    rcx = v8657;

    // 0x18087a7e4: mov r8, rcx
    r8 = v8725;

    // 0x18087a7eb: mov rdi, rcx
    rdi = v8725;

    // 0x18087a7ee: mov rsi, rcx
    rsi = v8725;

    // 0x18087a824: mov r15, qword ptr [rbp - 0x58]
    r15 = v3032;

    // 0x18087a838: mov r9, r15
    r9 = v8808;

    // 0x18087a84a: mov rsi, rcx
    rsi = v8800;

    // 0x18087a867: mov r9, r15
    r9 = v8808;

    // 0x18087a8ab: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8055;

    // 0x18087a8af: or rcx, qword ptr [rbp - 0x128]
    rcx = v2863;

    // 0x18087a8b6: mov rdx, qword ptr [rbp - 0x150]
    rdx = v5837;

    // 0x18087a8bd: or rdx, rcx
    rdx = v9026;

    // 0x18087a8c0: mov rdi, qword ptr [rbp - 0x158]
    rdi = v5721;

    // 0x18087a8db: mov r10, qword ptr [rbp - 0x90]
    r10 = v4282;

    // 0x18087a8e2: mov r9, r10
    r9 = v9053;

    // 0x18087a8e5: xor r9, r8
    r9 = t180;

    // 0x18087a8e8: imul r9, r8
    r9 = t181;

    // 0x18087a8ec: mov rdx, r9
    rdx = v9064;

    // 0x18087a8ef: shr rdx, 0x3c
    rdx = t182;

    // 0x18087a8f3: mov rsi, r9
    rsi = v9064;

    // 0x18087a8f9: shr rsi, cl
    rsi = t183;

    // 0x18087a8fc: mov ecx, edx
    rcx = t184;

    // 0x18087a8fe: shr rsi, cl
    rsi = t185;

    // 0x18087a901: xor rsi, r9
    rsi = t186;

    // 0x18087a904: imul rsi, r8
    rsi = t187;

    // 0x18087a912: mov rcx, r10
    rcx = v9053;

    // 0x18087a915: xor rcx, r8
    rcx = t188;

    // 0x18087a918: imul rcx, r8
    rcx = t189;

    // 0x18087a91c: mov rdx, rcx
    rdx = v9120;

    // 0x18087a91f: shr rdx, 0x3c
    rdx = t190;

    // 0x18087a923: mov r9, rcx
    r9 = v9120;

    // 0x18087a926: mov r10, rcx
    r10 = v9120;

    // 0x18087a92c: shr r9, cl
    r9 = t191;

    // 0x18087a92f: mov ecx, edx
    rcx = t192;

    // 0x18087a931: shr r9, cl
    r9 = t193;

    // 0x18087a934: xor r9, r10
    r9 = t194;

    // 0x18087a937: imul r9, r8
    r9 = t195;

    // 0x18087a93b: xor r9, rsi
    r9 = t196;

    // 0x18087a94f: xor rcx, r9
    rcx = t197;

    // 0x18087a95c: add rdx, rcx
    rdx = t198;

    // 0x18087a95f: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2805;

    // 0x18087a966: sub r14, rax
    r14 = t199;

    // 0x18087a969: imul rdi, r14
    rdi = v9206;

    // 0x18087a977: lea ecx, [rdx + r15]
    rcx = t200;

    // 0x18087a97b: and ecx, esi
    rcx = t201;

    // 0x18087a97d: mov r11, r15
    r11 = v8808;

    // 0x18087a990: mov r8, rdx
    r8 = v9196;

    // 0x18087a993: shr r8, 0x17
    r8 = t202;

    // 0x18087a99b: seta sil
    rsi = t203;

    // 0x18087a99f: add r8d, esi
    r8 = t204;

    // 0x18087a9a2: add r11d, r8d
    r11 = t205;

    // 0x18087a9a5: mov ebx, r11d
    rbx = t205;

    // 0x18087a9a8: shl r11, 0x17
    r11 = t206;

    // 0x18087a9ac: or rcx, r11
    rcx = t207;

    // 0x18087a9b3: shr rdx, 0x2e
    rdx = t208;

    // 0x18087a9b7: add edx, r15d
    rdx = t209;

    // 0x18087a9ba: and ebx, r12d
    rbx = t210;

    // 0x18087a9c3: seta r11b
    r11 = t211;

    // 0x18087a9d1: sete r10b
    r10 = t212;

    // 0x18087a9d5: and r10d, esi
    r10 = t213;

    // 0x18087a9d8: or r10d, r11d
    r10 = t214;

    // 0x18087a9db: add r10d, edx
    r10 = t215;

    // 0x18087a9de: shl r10, 0x2e
    r10 = t216;

    // 0x18087a9ec: and rcx, rdx
    rcx = t217;

    // 0x18087a9ef: or rcx, r10
    rcx = t218;

    // 0x18087a9f2: sub rcx, rax
    rcx = t219;

    // 0x18087a9f5: add rax, rdi
    rax = t220;

    // 0x18087a9f8: sub rcx, rdi
    rcx = t221;

    // 0x18087a9fb: mov rdx, r14
    rdx = v9206;

    // 0x18087aa01: mov r12, qword ptr [rbp - 0x70]
    r12 = v8218;

    // 0x18087aa09: add rax, rcx
    rax = v9440;

    // 0x18087aa0c: sub rdx, rcx
    rdx = v9458;

    // 0x18087aa0f: mov r9, qword ptr [rbp - 0x78]
    r9 = v8468;

    // 0x18087aa17: add rdx, rax
    rdx = v9472;

    // 0x18087aa21: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v2993;

    // 0x18087aa28: mov rax, qword ptr [rbp - 0x178]
    rax = v3071;

    // 0x18087aa2f: sub rdx, rax
    rdx = t222;

    // 0x18087aa32: mov r13, qword ptr [rbp - 0x48]
    r13 = v7367;

    // 0x18087aa36: or r13, qword ptr [rbp - 0x40]
    r13 = v7603;

    // 0x18087aa3a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7782;

    // 0x18087aa41: or r13, rdi
    r13 = v9534;

    // 0x18087aa44: mov rcx, r13
    rcx = v9536;

    // 0x18087aa4b: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3058;

    // 0x18087aa52: sub rsi, rax
    rsi = t223;

    // 0x18087aa55: add rax, rcx
    rax = v9515;

    // 0x18087aa58: sub rsi, rcx
    rsi = v9551;

    // 0x18087aa5b: sub rdx, rcx
    rdx = v9517;

    // 0x18087aa5e: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7939;

    // 0x18087aa62: mov rcx, rbx
    rcx = v9583;

    // 0x18087aa69: add rax, rcx
    rax = v9559;

    // 0x18087aa6c: sub rdx, rcx
    rdx = v9575;

    // 0x18087aa6f: sub rsi, rcx
    rsi = v9567;

    // 0x18087aa72: mov rcx, rdx
    rcx = v9599;

    // 0x18087aa75: mov r14, qword ptr [rbp - 0x10]
    r14 = v8055;

    // 0x18087aa7d: add rax, rcx
    rax = v9591;

    // 0x18087aa80: sub rsi, rcx
    rsi = v9607;

    // 0x18087aa83: sub rdx, rcx
    rdx = v9599;

    // 0x18087aa8a: add rax, rsi
    rax = v9623;

    // 0x18087aa8d: mov rcx, rdx
    rcx = v9639;

    // 0x18087aa90: sub rcx, rsi
    rcx = v9659;

    // 0x18087aa97: add rcx, rax
    rcx = v9651;

    // 0x18087aaab: mov r11, qword ptr [rbp - 0x28]
    r11 = v3269;

    // 0x18087aab2: mov r8, qword ptr [rbp - 0x180]
    r8 = v3006;

    // 0x18087aab9: sub r8, rcx
    r8 = t224;

    // 0x18087aac6: lea rax, [r8 + rdx]
    rax = t225;

    // 0x18087aace: mov r10, qword ptr [rbp - 0x188]
    r10 = v3019;

    // 0x18087aad5: sub r10, rcx
    r10 = t226;

    // 0x18087aad8: sub r10, rax
    r10 = v9723;

    // 0x18087aadb: add r10, rdx
    r10 = t227;

    // 0x18087aade: mov rsi, rbx
    rsi = v9583;

    // 0x18087aae5: sub r8, rax
    r8 = v9705;

    // 0x18087aae8: sub r8, rsi
    r8 = v9753;

    // 0x18087aaeb: add r8, rdx
    r8 = t228;

    // 0x18087aaee: mov rdx, r8
    rdx = v9769;

    // 0x18087aaf1: add rax, rcx
    rax = v9696;

    // 0x18087aaf4: sub r10, rsi
    r10 = v9739;

    // 0x18087aaf7: add rax, rsi
    rax = v9779;

    // 0x18087aafa: mov rcx, r8
    rcx = v9769;

    // 0x18087ab01: sub r10, rcx
    r10 = v9787;

    // 0x18087ab04: sub rdx, rcx
    rdx = v9777;

    // 0x18087ab07: add rax, rcx
    rax = v9795;

    // 0x18087ab0e: sub rdx, r10
    rdx = v9817;

    // 0x18087ab11: add rax, r10
    rax = v9825;

    // 0x18087ab25: add rcx, rdx
    rcx = v9855;

    // 0x18087ab36: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v6775;

    // 0x18087ab52: mov rsi, r11
    rsi = v9694;

    // 0x18087ab57: mov rdx, qword ptr [rbp - 0x128]
    rdx = v2863;

    // 0x18087ab60: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3045;

    // 0x18087ab64: add rcx, r15
    rcx = t229;

    // 0x18087ab6f: or r11, rdi
    r11 = v9927;

    // 0x18087ab72: imul rcx, r11
    rcx = v9917;

    // 0x18087ab76: add rax, rcx
    rax = t230;

    // 0x18087ab79: sub r15, rcx
    r15 = t231;

    // 0x18087ab7c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3431;

    // 0x18087ab80: add rcx, r15
    rcx = v9953;

    // 0x18087ab83: add r15, qword ptr [rbp - 0x120]
    r15 = t232;

    // 0x18087ab8e: add rax, rcx
    rax = v9945;

    // 0x18087ab91: sub r15, rcx
    r15 = v9971;

    // 0x18087ab94: mov rcx, r14
    rcx = v9617;

    // 0x18087ab97: or rcx, r12
    rcx = v9466;

    // 0x18087ab9a: or rcx, r9
    rcx = v9488;

    // 0x18087aba1: add r15, rax
    r15 = v9983;

    // 0x18087aba4: mov rax, qword ptr [rbp - 0x1a0]
    rax = v2926;

    // 0x18087abab: sub rax, qword ptr [rbp - 0x60]
    rax = t233;

    // 0x18087abaf: add rax, qword ptr [rbp - 0x190]
    rax = t234;

    // 0x18087abb6: or r13, r14
    r13 = v9617;

    // 0x18087abb9: or r13, r12
    r13 = v9466;

    // 0x18087abbc: or r13, rbx
    r13 = v9583;

    // 0x18087abbf: or r13, r9
    r13 = v9488;

    // 0x18087abc6: add r13, qword ptr [rbp - 0x198]
    r13 = v2955;

    // 0x18087abd1: mov rdi, qword ptr [rbp - 0x148]
    rdi = v8446;

    // 0x18087abde: mov rax, qword ptr [rbp - 0x38]
    rax = v3271;

    // 0x18087abec: mov rcx, rsi
    rcx = v9902;

    // 0x18087abf1: mov edx, dword ptr [rbp - 0x10c]
    rdx = t235;

    // 0x18087abf9: mov rax, qword ptr [rbp - 0x170]
    rax = v4555;

    // 0x18087ac00: and eax, dword ptr [rbp - 0x108]
    rax = t236;

    // 0x18087ac08: mov rdx, rax
    rdx = v10152;

    // 0x18087ac1a: mov rsi, qword ptr [rbp - 0x168]
    rsi = v5734;

    // 0x18087ac23: mov rax, rcx
    rax = v10125;

    // 0x18087ac26: or rax, r11
    rax = v9934;

    // 0x18087ac29: or rax, rdx
    rax = v10190;

    // 0x18087ac2c: or rax, rsi
    rax = v10197;

    // 0x18087ac2f: or rax, rdi
    rax = v10204;

    // 0x18087ac3c: imul rcx, rax
    rcx = v10218;

    // 0x18087ac4e: mul rdx
    rax = v10235;

    // 0x18087ac51: add rdx, rcx
    rdx = v10220;

    // 0x18087ac6e: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3110;

    // 0x18087ac79: mov rsi, qword ptr [rbp - 0x1b8]
    rsi = v3097;

    // 0x18087ac8b: add rdx, rsi
    rdx = v10278;

    // 0x18087ac8e: add rdx, rcx
    rdx = v10272;

    // 0x18087aca3: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3149;

    // 0x18087acbc: mov rdx, r11
    rdx = v10335;

    // 0x18087acc3: add rdx, rcx
    rdx = v10331;

    // 0x18087acf1: add r12, r11
    r12 = v10366;

    // 0x18087acf4: mov r14, qword ptr [rbp - 0x100]
    r14 = v2818;

    // 0x18087ad0c: mov rax, r14
    rax = v10403;

    // 0x18087ad1e: mov rdx, rsi
    rdx = v10381;

    // 0x18087ad38: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6635;

    // 0x18087ad3f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6959;

    // 0x18087ad57: mov rax, r14
    rax = v10403;

    // 0x18087ad8e: add r13, r12
    r13 = v10606;

    // 0x18087adb0: xor rax, qword ptr [rbp - 0x90]
    rax = t237;

    // 0x18087adc1: add rsi, rax
    rsi = t238;

    // 0x18087adc9: add rdi, r12
    rdi = v10638;

    // 0x18087adcc: sub rdi, r13
    rdi = v10665;

    // 0x18087adea: lea ecx, [rsi + r14]
    rcx = t239;

    // 0x18087adee: and ecx, ebx
    rcx = t240;

    // 0x18087adf0: mov rax, r14
    rax = v10403;

    // 0x18087adfd: mov r9, rsi
    r9 = v10653;

    // 0x18087ae00: shr r9, 0x17
    r9 = t241;

    // 0x18087ae09: seta r10b
    r10 = t242;

    // 0x18087ae0d: add r9d, r10d
    r9 = t243;

    // 0x18087ae10: add eax, r9d
    rax = t244;

    // 0x18087ae13: and ebx, eax
    rbx = t245;

    // 0x18087ae15: shl rax, 0x17
    rax = t246;

    // 0x18087ae19: or rcx, rax
    rcx = t247;

    // 0x18087ae20: shr rsi, 0x2e
    rsi = t248;

    // 0x18087ae24: add esi, r14d
    rsi = t249;

    // 0x18087ae2c: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v2673;

    // 0x18087ae33: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v8636;

    // 0x18087ae3d: mov r8, qword ptr [rbp - 0xf0]
    r8 = v9494;

    // 0x18087ae48: mov r8, qword ptr [rbp - 0xf8]
    r8 = v9673;

    // 0x18087ae53: mov r8, qword ptr [rbp - 0x58]
    r8 = v9867;

    // 0x18087ae65: mov r8, qword ptr [rbp - 0x68]
    r8 = v10077;

    // 0x18087ae70: mov r8, qword ptr [rbp - 0x38]
    r8 = v10282;

    // 0x18087ae7b: mov r8, qword ptr [rbp - 0x60]
    r8 = v10306;

    // 0x18087ae86: seta al
    rax = t250;

    // 0x18087ae92: sete dl
    rdx = t251;

    // 0x18087ae95: and edx, r10d
    rdx = t252;

    // 0x18087ae98: or edx, eax
    rdx = t253;

    // 0x18087ae9a: add edx, esi
    rdx = t254;

    // 0x18087aea6: and rcx, rax
    rcx = t255;

    // 0x18087aea9: shl rdx, 0x2e
    rdx = t256;

    // 0x18087aead: add rcx, rdx
    rcx = t257;

    // 0x18087aeb0: sub r12, qword ptr [rbp - 0x50]
    r12 = v10395;

    // 0x18087aeb4: add r12, rcx
    r12 = v11022;

    // 0x18087aeb7: mov rax, qword ptr [rbp - 0xe8]
    rax = v3149;

    // 0x18087aecc: sub r11, r13
    r11 = v10366;

    // 0x18087aecf: add r11, rax
    r11 = v11050;

    // 0x18087aed2: sub r11, rdi
    r11 = v11062;

    // 0x18087aed5: mov r13, qword ptr [rbp - 0x70]
    r13 = v8218;

    // 0x18087aedd: mov rax, qword ptr [rbp - 0x18]
    rax = v10685;

    // 0x18087aee1: add rax, r12
    rax = v11080;

    // 0x18087aee4: sub r11, r12
    r11 = v11070;

    // 0x18087aee7: mov r15, qword ptr [rbp - 0x78]
    r15 = v8468;

    // 0x18087aeef: add r11, rax
    r11 = v11086;

    // 0x18087af03: mov r11, qword ptr [rbp - 0xd8]
    r11 = v6060;

    // 0x18087af18: mov rax, r11
    rax = v11129;

    // 0x18087af1e: mov rcx, rax
    rcx = v11139;

    // 0x18087af24: mov r10, qword ptr [rbp - 0xe0]
    r10 = v6083;

    // 0x18087af2f: add rsi, rdx
    rsi = v11146;

    // 0x18087af4a: mov rax, r11
    rax = v11129;

    // 0x18087af50: mov rdi, rax
    rdi = v11178;

    // 0x18087af56: mov r8, r10
    r8 = v11154;

    // 0x18087af5d: add r8, rdx
    r8 = v11185;

    // 0x18087af60: add rdi, qword ptr [rbp - 0x1c0]
    rdi = v11183;

    // 0x18087af67: adc r8, qword ptr [rbp - 0x1c8]
    r8 = v11199;

    // 0x18087af6e: mov rax, qword ptr [rbp - 0x28]
    rax = v10211;

    // 0x18087af72: imul r8, rax
    r8 = v11215;

    // 0x18087af76: mul rdi
    rax = v11207;

    // 0x18087af79: add rdx, r8
    rdx = v11225;

    // 0x18087af9a: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7249;

    // 0x18087afa4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7603;

    // 0x18087afac: add rax, rcx
    rax = v11282;

    // 0x18087afd0: mov r9, qword ptr [rbp - 0x10]
    r9 = v8055;

    // 0x18087afd8: add rdx, rcx
    rdx = v11326;

    // 0x18087afec: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7367;

    // 0x18087b00c: add rcx, rdx
    rcx = v11373;

    // 0x18087b013: sub rdx, rcx
    rdx = v11369;

    // 0x18087b020: add rsi, rdx
    rsi = v11395;

    // 0x18087b02b: sub rdx, rsi
    rdx = v11387;

    // 0x18087b038: add rdi, rdx
    rdi = v11417;

    // 0x18087b040: sub rdx, rdi
    rdx = v11409;

    // 0x18087b04d: add r8, rdx
    r8 = v11439;

    // 0x18087b054: sub rdx, r8
    rdx = v11431;

    // 0x18087b061: add r9, rdx
    r9 = v11461;

    // 0x18087b068: sub rdx, r9
    rdx = v11453;

    // 0x18087b075: add r10, rdx
    r10 = v11483;

    // 0x18087b07c: add rax, qword ptr [rbp - 0x100]
    rax = v2818;

    // 0x18087b083: add rax, rcx
    rax = v11497;

    // 0x18087b086: add rax, rsi
    rax = v11505;

    // 0x18087b089: add rax, rdi
    rax = v11513;

    // 0x18087b08c: add rax, r8
    rax = v11521;

    // 0x18087b08f: add rax, r9
    rax = v11529;

    // 0x18087b092: add rax, r10
    rax = v11537;

    // 0x18087b0a5: mov r12, r14
    r12 = v10859;

    // 0x18087b0af: pop rbp
    rbp = v2057;

    // 0x1803ae680: mov rsp, r12
    rsp = v11571;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v10874;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10887;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10900;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10019;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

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
    r13 = v10924;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11108;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v11615;

    // 0x180185aa0: mov rbx, rcx
    rbx = v11613;

    // 0x180185aad: mov rdx, rcx
    rdx = v11613;

    // 0x180185ab0: imul rdx, rax
    rdx = t258;

    // 0x180185ab4: mov r15, rdx
    r15 = v11765;

    // 0x180185ab7: shr r15, 0x20
    r15 = t259;

    // 0x180185abb: mov rcx, rdx
    rcx = v11765;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t260;

    // 0x180185ac2: shr r15, cl
    r15 = t261;

    // 0x180185ac5: xor r15, rdx
    r15 = t262;

    // 0x180185ac8: imul r15, rax
    r15 = t263;

    // 0x180185acc: xor r15, rbx
    r15 = t264;

    // 0x180185ad9: imul rax, r15
    rax = t265;

    // 0x180185ae4: neg rax
    rax = t266;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t267;

    // 0x180185b00: neg rax
    rax = t268;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t269;

    // 0x180185b1c: neg rax
    rax = t270;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t271;

    // 0x180185b38: neg rax
    rax = t272;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t273;

    // 0x180185b57: xor r8, rbx
    r8 = t274;

    // 0x180185b5a: xor r8, rax
    r8 = t275;

    // 0x180185b67: imul rax, r15
    rax = t276;

    // 0x180185b72: sub r9, rax
    r9 = t277;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t278;
    *(uint8_t*)0x7fff001fee4e = t279;
    *(uint8_t*)0x7fff001fee4d = t280;
    *(uint8_t*)0x7fff001fee4c = t281;
    *(uint8_t*)0x7fff001fee4b = t282;
    *(uint8_t*)0x7fff001fee4a = t283;
    *(uint8_t*)0x7fff001fee49 = t284;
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
    *(uint8_t*)0x7fff001fee7f = t285;
    *(uint8_t*)0x7fff001fee7e = t286;
    *(uint8_t*)0x7fff001fee7d = t287;
    *(uint8_t*)0x7fff001fee7c = t288;
    *(uint8_t*)0x7fff001fee7b = t289;
    *(uint8_t*)0x7fff001fee7a = t290;
    *(uint8_t*)0x7fff001fee79 = t291;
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
    *(uint8_t*)0x7fff001fee27 = t292;
    *(uint8_t*)0x7fff001fee26 = t293;
    *(uint8_t*)0x7fff001fee25 = t294;
    *(uint8_t*)0x7fff001fee24 = t295;
    *(uint8_t*)0x7fff001fee23 = t296;
    *(uint8_t*)0x7fff001fee22 = t297;
    *(uint8_t*)0x7fff001fee21 = t298;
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
    *(uint8_t*)0x7fff001feebf = t299;
    *(uint8_t*)0x7fff001feebe = t300;
    *(uint8_t*)0x7fff001feebd = t301;
    *(uint8_t*)0x7fff001feebc = t302;
    *(uint8_t*)0x7fff001feebb = t303;
    *(uint8_t*)0x7fff001feeba = t304;
    *(uint8_t*)0x7fff001feeb9 = t305;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t306;
    *(uint8_t*)0x7fff001feec6 = t307;
    *(uint8_t*)0x7fff001feec5 = t308;
    *(uint8_t*)0x7fff001feec4 = t309;
    *(uint8_t*)0x7fff001feec3 = t310;
    *(uint8_t*)0x7fff001feec2 = t311;
    *(uint8_t*)0x7fff001feec1 = t312;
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
    *(uint8_t*)0x7fff001feee7 = t313;
    *(uint8_t*)0x7fff001feee6 = t314;
    *(uint8_t*)0x7fff001feee5 = t315;
    *(uint8_t*)0x7fff001feee4 = t316;
    *(uint8_t*)0x7fff001feee3 = t317;
    *(uint8_t*)0x7fff001feee2 = t318;
    *(uint8_t*)0x7fff001feee1 = t319;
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
    *(uint8_t*)0x7fff001feeff = t320;
    *(uint8_t*)0x7fff001feefe = t321;
    *(uint8_t*)0x7fff001feefd = t322;
    *(uint8_t*)0x7fff001feefc = t323;
    *(uint8_t*)0x7fff001feefb = t324;
    *(uint8_t*)0x7fff001feefa = t325;
    *(uint8_t*)0x7fff001feef9 = t326;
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
    *(uint8_t*)0x7fff001fef0f = t327;
    *(uint8_t*)0x7fff001fef0e = t328;
    *(uint8_t*)0x7fff001fef0d = t329;
    *(uint8_t*)0x7fff001fef0c = t330;
    *(uint8_t*)0x7fff001fef0b = t331;
    *(uint8_t*)0x7fff001fef0a = t332;
    *(uint8_t*)0x7fff001fef09 = t333;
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
    *(uint8_t*)0x7fff001fef37 = t334;
    *(uint8_t*)0x7fff001fef36 = t335;
    *(uint8_t*)0x7fff001fef35 = t336;
    *(uint8_t*)0x7fff001fef34 = t337;
    *(uint8_t*)0x7fff001fef33 = t338;
    *(uint8_t*)0x7fff001fef32 = t339;
    *(uint8_t*)0x7fff001fef31 = t340;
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
    *(uint8_t*)0x7fff001fef67 = t341;
    *(uint8_t*)0x7fff001fef66 = t342;
    *(uint8_t*)0x7fff001fef65 = t343;
    *(uint8_t*)0x7fff001fef64 = t344;
    *(uint8_t*)0x7fff001fef63 = t345;
    *(uint8_t*)0x7fff001fef62 = t346;
    *(uint8_t*)0x7fff001fef61 = t347;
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
    *(uint8_t*)0x7fff001fef7f = t348;
    *(uint8_t*)0x7fff001fef7e = t349;
    *(uint8_t*)0x7fff001fef7d = t350;
    *(uint8_t*)0x7fff001fef7c = t351;
    *(uint8_t*)0x7fff001fef7b = t352;
    *(uint8_t*)0x7fff001fef7a = t353;
    *(uint8_t*)0x7fff001fef79 = t354;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t355;
    *(uint8_t*)0x7fff001fefbe = t356;
    *(uint8_t*)0x7fff001fefbd = t357;
    *(uint8_t*)0x7fff001fefbc = t358;
    *(uint8_t*)0x7fff001fefbb = t359;
    *(uint8_t*)0x7fff001fefba = t360;
    *(uint8_t*)0x7fff001fefb9 = t361;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18040acea: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181056e9f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181056eb0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180879581: push rbp
    *(uint8_t*)0x7fff001fee37 = t355;
    *(uint8_t*)0x7fff001fee36 = t356;
    *(uint8_t*)0x7fff001fee35 = t357;
    *(uint8_t*)0x7fff001fee34 = t358;
    *(uint8_t*)0x7fff001fee33 = t359;
    *(uint8_t*)0x7fff001fee32 = t360;
    *(uint8_t*)0x7fff001fee31 = t361;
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
    *(uint8_t*)0x7fff001fed47 = t362;
    *(uint8_t*)0x7fff001fed46 = t363;
    *(uint8_t*)0x7fff001fed45 = t364;
    *(uint8_t*)0x7fff001fed44 = t365;
    *(uint8_t*)0x7fff001fed43 = t366;
    *(uint8_t*)0x7fff001fed42 = t367;
    *(uint8_t*)0x7fff001fed41 = t368;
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
    *(bytes<0>*)<sym> = 0xb8955dbb7c9a4157;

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
    *(bytes<0>*)<sym> = 0xb8955dbb7c9a4158;

    // 0x180879608: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2895;

    // 0x180879629: mov qword ptr [rbp - 0x1a0], rdi
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0xff;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xff;
    *(uint8_t*)0x7fff001fec91 = 0xfd;
    *(uint64_t*)0x7fff001fec90 = v2926;

    // 0x180879643: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t369;
    *(uint8_t*)0x7fff001fec9e = t370;
    *(uint8_t*)0x7fff001fec9d = t371;
    *(uint8_t*)0x7fff001fec9c = t372;
    *(uint8_t*)0x7fff001fec9b = t373;
    *(uint8_t*)0x7fff001fec9a = t374;
    *(uint8_t*)0x7fff001fec99 = t375;
    *(uint64_t*)0x7fff001fec98 = v2955;

    // 0x18087964e: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = t376;
    *(uint8_t*)0x7fff001fed56 = t377;
    *(uint8_t*)0x7fff001fed55 = t378;
    *(uint8_t*)0x7fff001fed54 = t379;
    *(uint8_t*)0x7fff001fed53 = t380;
    *(uint8_t*)0x7fff001fed52 = t381;
    *(uint8_t*)0x7fff001fed51 = t382;
    *(uint64_t*)0x7fff001fed50 = v2916;

    // 0x18087965e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t383;
    *(uint8_t*)0x7fff001fed3e = t384;
    *(uint8_t*)0x7fff001fed3d = t385;
    *(uint8_t*)0x7fff001fed3c = t386;
    *(uint8_t*)0x7fff001fed3b = t387;
    *(uint8_t*)0x7fff001fed3a = t388;
    *(uint8_t*)0x7fff001fed39 = t389;
    *(uint64_t*)0x7fff001fed38 = v2993;

    // 0x18087966d: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t390;
    *(uint8_t*)0x7fff001fecb6 = t391;
    *(uint8_t*)0x7fff001fecb5 = t392;
    *(uint8_t*)0x7fff001fecb4 = t393;
    *(uint8_t*)0x7fff001fecb3 = t394;
    *(uint8_t*)0x7fff001fecb2 = t395;
    *(uint8_t*)0x7fff001fecb1 = t396;
    *(uint64_t*)0x7fff001fecb0 = v3006;

    // 0x18087967c: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t397;
    *(uint8_t*)0x7fff001fecae = t398;
    *(uint8_t*)0x7fff001fecad = t399;
    *(uint8_t*)0x7fff001fecac = t400;
    *(uint8_t*)0x7fff001fecab = t401;
    *(uint8_t*)0x7fff001fecaa = t402;
    *(uint8_t*)0x7fff001feca9 = t403;
    *(uint64_t*)0x7fff001feca8 = v3019;

    // 0x18087968b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3032;

    // 0x180879697: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t404;
    *(uint8_t*)0x7fff001fedce = t405;
    *(uint8_t*)0x7fff001fedcd = t406;
    *(uint8_t*)0x7fff001fedcc = t407;
    *(uint8_t*)0x7fff001fedcb = t408;
    *(uint8_t*)0x7fff001fedca = t409;
    *(uint8_t*)0x7fff001fedc9 = t410;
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
    *(uint8_t*)0x7fff001fecbf = t411;
    *(uint8_t*)0x7fff001fecbe = t412;
    *(uint8_t*)0x7fff001fecbd = t413;
    *(uint8_t*)0x7fff001fecbc = t414;
    *(uint8_t*)0x7fff001fecbb = t415;
    *(uint8_t*)0x7fff001fecba = t416;
    *(uint8_t*)0x7fff001fecb9 = t417;
    *(uint64_t*)0x7fff001fecb8 = v3071;

    // 0x1808796c1: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t418;
    *(uint8_t*)0x7fff001feca6 = t419;
    *(uint8_t*)0x7fff001feca5 = t420;
    *(uint8_t*)0x7fff001feca4 = t421;
    *(uint8_t*)0x7fff001feca3 = t422;
    *(uint8_t*)0x7fff001feca2 = t423;
    *(uint8_t*)0x7fff001feca1 = t424;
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
    *(uint8_t*)0x2f7 = 0x0;
    *(uint8_t*)0x2f6 = 0x0;
    *(uint8_t*)0x2f5 = 0x0;
    *(uint8_t*)0x2f4 = 0x0;
    *(uint8_t*)0x2f3 = 0x0;
    *(uint8_t*)0x2f2 = 0x0;
    *(uint8_t*)0x2f1 = 0x0;
    *(uint8_t*)0x2f0 = 0x0;
    *(uint8_t*)0x2ef = 0x0;
    *(uint8_t*)0x2ee = 0x0;
    *(uint8_t*)0x2ed = 0x0;
    *(uint8_t*)0x2ec = 0x0;
    *(uint8_t*)0x2eb = 0x0;
    *(uint8_t*)0x2ea = 0x0;
    *(uint8_t*)0x2e9 = 0x0;
    *(uint128_t*)0x2e8 = 0x0;

    // 0x180879752: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3218;

    // 0x18087975c: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3209;

    // 0x18087976f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6a718560c04582ac;

    // 0x18087978f: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v3282;

    // 0x1808797a3: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3307;

    // 0x1808797ca: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v3378;

    // 0x1808797e9: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t425;
    *(uint8_t*)0x7fff001fed76 = t426;
    *(uint8_t*)0x7fff001fed75 = t427;
    *(uint8_t*)0x7fff001fed74 = t428;
    *(uint8_t*)0x7fff001fed73 = t429;
    *(uint8_t*)0x7fff001fed72 = t430;
    *(uint8_t*)0x7fff001fed71 = t431;
    *(uint64_t*)0x7fff001fed70 = v3412;

    // 0x1808797f4: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3431;

    // 0x180879847: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3520;

    // 0x18087984b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3269;

    // 0x180879862: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x99;
    *(uint8_t*)0x7fff001fedb6 = 0x3f;
    *(uint8_t*)0x7fff001fedb5 = 0xae;
    *(uint8_t*)0x7fff001fedb4 = 0x4f;
    *(uint8_t*)0x7fff001fedb3 = 0x1a;
    *(uint8_t*)0x7fff001fedb2 = 0x24;
    *(uint8_t*)0x7fff001fedb1 = 0x2c;
    *(uint64_t*)0x7fff001fedb0 = v3559;

    // 0x1808798bf: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3271;

    // 0x1808798c8: mov r9d, r10d
    *(bytes<0>*)<sym> = t432;

    // 0x1808798cb: and r9d, ebx
    *(bytes<0>*)<sym> = t433;

    // 0x1808798ce: lea edx, [r10 + 0x30]
    *(bytes<0>*)<sym> = t434;

    // 0x1808798d2: and edx, ebx
    *(bytes<0>*)<sym> = t435;

    // 0x1808798da: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t436;
    *(uint8_t*)0x7fff001fedd6 = t437;
    *(uint8_t*)0x7fff001fedd5 = t438;
    *(uint8_t*)0x7fff001fedd4 = t439;
    *(uint8_t*)0x7fff001fedd3 = t440;
    *(uint8_t*)0x7fff001fedd2 = t441;
    *(uint8_t*)0x7fff001fedd1 = t442;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1808798e2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t443;
    *(uint8_t*)0x7fff001fed8e = t444;
    *(uint8_t*)0x7fff001fed8d = t445;
    *(uint8_t*)0x7fff001fed8c = t446;
    *(uint8_t*)0x7fff001fed8b = t447;
    *(uint8_t*)0x7fff001fed8a = t448;
    *(uint8_t*)0x7fff001fed89 = t449;
    *(uint64_t*)0x7fff001fed88 = v3724;

    // 0x1808798e9: mov r10d, edi
    *(bytes<0>*)<sym> = t450;

    // 0x1808798ec: and r10d, ebx
    *(bytes<0>*)<sym> = t451;

    // 0x1808798ef: cmp edx, r9d
    *(bytes<0>*)<sym> = t452;

    // 0x1808798f2: mov r9d, edi
    *(bytes<0>*)<sym> = t450;

    // 0x1808798f5: adc r9d, 0
    *(bytes<0>*)<sym> = t453;

    // 0x180879903: and r15d, ebx
    *(bytes<0>*)<sym> = t454;

    // 0x18087990d: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t455;
    *(uint8_t*)0x7fff001fed86 = t456;
    *(uint8_t*)0x7fff001fed85 = t457;
    *(uint8_t*)0x7fff001fed84 = t458;
    *(uint8_t*)0x7fff001fed83 = t459;
    *(uint8_t*)0x7fff001fed82 = t460;
    *(uint8_t*)0x7fff001fed81 = t461;
    *(uint64_t*)0x7fff001fed80 = v3799;

    // 0x180879914: cmp r15d, r10d
    *(bytes<0>*)<sym> = t462;

    // 0x180879917: adc r9d, 0
    *(bytes<0>*)<sym> = t463;

    // 0x18087991b: mov qword ptr [r8 + rax], rsi
    *(uint64_t*)0x7fff001fecf0 = v3640;

    // 0x180879948: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3881;

    // 0x180879984: mov ecx, r14d
    *(bytes<0>*)<sym> = t464;

    // 0x180879987: sub ecx, edi
    *(bytes<0>*)<sym> = t465;

    // 0x180879989: and ecx, edx
    *(bytes<0>*)<sym> = t466;

    // 0x180879995: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t467;
    *(uint8_t*)0x7fff001fedee = t468;
    *(uint8_t*)0x7fff001feded = t469;
    *(uint8_t*)0x7fff001fedec = t470;
    *(uint8_t*)0x7fff001fedeb = t471;
    *(uint8_t*)0x7fff001fedea = t472;
    *(uint8_t*)0x7fff001fede9 = t473;
    *(uint64_t*)0x7fff001fede8 = v3973;

    // 0x1808799a2: test r10d, r10d
    *(bytes<0>*)<sym> = 0x2e9fda;

    // 0x1808799ab: cmp r10d, ecx
    *(bytes<0>*)<sym> = t474;

    // 0x1808799b2: lea r10d, [r9 + rax]
    *(bytes<0>*)<sym> = t475;

    // 0x1808799b6: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v2673;

    // 0x1808799c0: sub r12d, esi
    *(bytes<0>*)<sym> = t476;

    // 0x1808799c3: sub r12d, edx
    *(bytes<0>*)<sym> = t477;

    // 0x1808799d0: and eax, ebx
    *(bytes<0>*)<sym> = t478;

    // 0x1808799d9: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t479;
    *(uint8_t*)0x7fff001fedf6 = t480;
    *(uint8_t*)0x7fff001fedf5 = t481;
    *(uint8_t*)0x7fff001fedf4 = t482;
    *(uint8_t*)0x7fff001fedf3 = t483;
    *(uint8_t*)0x7fff001fedf2 = t484;
    *(uint8_t*)0x7fff001fedf1 = t485;
    *(uint64_t*)0x7fff001fedf0 = v4095;

    // 0x1808799e4: test r10d, 0x7fffff
    *(bytes<0>*)<sym> = t486;

    // 0x1808799ef: and r12d, r9d
    *(bytes<0>*)<sym> = t487;

    // 0x1808799fb: cmp esi, eax
    *(bytes<0>*)<sym> = t488;

    // 0x180879a01: or r9d, r12d
    *(bytes<0>*)<sym> = t489;

    // 0x180879a09: test esi, esi
    *(bytes<0>*)<sym> = 0x488184;

    // 0x180879a1b: add r9d, r11d
    *(bytes<0>*)<sym> = t490;

    // 0x180879a1e: sub r9d, r10d
    *(bytes<0>*)<sym> = t491;

    // 0x180879a5e: mov ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x180879a86: mov ecx, edx
    *(bytes<0>*)<sym> = t493;

    // 0x180879aab: cmp r12, rax
    *(bytes<0>*)<sym> = t494;

    // 0x180879ab1: mov r10d, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x180879ab4: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = t496;
    *(uint32_t*)0x7fff001fed24 = t495;

    // 0x180879ac4: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t497;
    *(uint8_t*)0x7fff001feda6 = t498;
    *(uint8_t*)0x7fff001feda5 = t499;
    *(uint8_t*)0x7fff001feda4 = t500;
    *(uint8_t*)0x7fff001feda3 = t501;
    *(uint8_t*)0x7fff001feda2 = t502;
    *(uint8_t*)0x7fff001feda1 = t503;
    *(uint64_t*)0x7fff001feda0 = v4282;

    // 0x180879ae1: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x76;

    // 0x180879ae7: mov ecx, edx
    *(bytes<0>*)<sym> = t504;

    // 0x180879af3: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint64_t*)0x7fff001fedb8 = v4418;

    // 0x180879b06: cmp r9, rax
    *(bytes<0>*)<sym> = t512;

    // 0x180879b0f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4555;

    // 0x180879b36: mov ecx, edx
    *(bytes<0>*)<sym> = t513;

    // 0x180879b42: mov eax, r12d
    *(bytes<0>*)<sym> = t514;

    // 0x180879b55: cmp r9, rcx
    *(bytes<0>*)<sym> = t515;

    // 0x180879b60: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint8_t*)0x7fff001fed28 = t516;
    *(uint32_t*)0x7fff001fed28 = t517;

    // 0x180879b66: movzx eax, al
    *(bytes<0>*)<sym> = t518;
    *(bytes<0>*)<sym> = t519;

    // 0x180879b69: and eax, ecx
    *(bytes<0>*)<sym> = t520;

    // 0x180879b76: mov qword ptr [rbp - 0x120], r14
    *(uint8_t*)0x7fff001fed17 = t521;
    *(uint8_t*)0x7fff001fed16 = t522;
    *(uint8_t*)0x7fff001fed15 = t523;
    *(uint8_t*)0x7fff001fed14 = t524;
    *(uint8_t*)0x7fff001fed13 = t525;
    *(uint8_t*)0x7fff001fed12 = t526;
    *(uint8_t*)0x7fff001fed11 = t527;
    *(uint64_t*)0x7fff001fed10 = v3947;

    // 0x180879c03: lea edx, [r14 + 4]
    *(bytes<0>*)<sym> = t528;

    // 0x180879c0c: and edx, eax
    *(bytes<0>*)<sym> = t529;

    // 0x180879c10: cmp edx, 4
    *(bytes<0>*)<sym> = t530;

    // 0x180879c1a: add esi, eax
    *(bytes<0>*)<sym> = t531;

    // 0x180879c29: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t532;

    // 0x180879c33: and r9d, eax
    *(bytes<0>*)<sym> = t533;

    // 0x180879c36: add r9d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t534;

    // 0x180879c57: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t535;
    *(uint8_t*)0x7fff001fedc6 = t536;
    *(uint8_t*)0x7fff001fedc5 = t537;
    *(uint8_t*)0x7fff001fedc4 = t538;
    *(uint8_t*)0x7fff001fedc3 = t539;
    *(uint8_t*)0x7fff001fedc2 = t540;
    *(uint8_t*)0x7fff001fedc1 = t541;
    *(uint64_t*)0x7fff001fedc0 = v4731;

    // 0x180879c69: mov dword ptr [rax + rbx], ecx
    *(uint32_t*)0x7fff001fecf0 = 0x3dd16026;

    // 0x180879cd5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5101;

    // 0x180879d05: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x39;
    *(uint8_t*)0x7fff001fed9e = 0x46;
    *(uint8_t*)0x7fff001fed9d = 0x5b;
    *(uint8_t*)0x7fff001fed9c = 0xbf;
    *(uint8_t*)0x7fff001fed9b = 0x3d;
    *(uint8_t*)0x7fff001fed9a = 0xd1;
    *(uint8_t*)0x7fff001fed99 = 0x60;
    *(uint64_t*)0x7fff001fed98 = v5089;

    // 0x180879d12: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xffd16026;

    // 0x180879d1a: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x2e9fda;

    // 0x180879d4f: cmp r9d, r12d
    *(bytes<0>*)<sym> = 0xff2ddf9f;

    // 0x180879d58: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0xd22061;

    // 0x180879d6c: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0xd22061;

    // 0x180879e19: cmp r9, rax
    *(bytes<0>*)<sym> = 0x56a2752365afa9d0;

    // 0x180879e1f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5588;

    // 0x180879e2a: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x180879e3b: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v5432;

    // 0x180879e6c: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xc5;
    *(uint8_t*)0x7fff001fed96 = 0x9a;
    *(uint8_t*)0x7fff001fed95 = 0x27;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5569;

    // 0x180879e81: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x15dab9ccac9e8863;

    // 0x180879e87: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v5721;

    // 0x180879e94: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5734;

    // 0x180879ee0: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x37ec546aad48260;

    // 0x180879ee6: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5837;

    // 0x180879ef5: mov dword ptr [rbp - 0x104], ecx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x180879f54: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5876;

    // 0x180879fa5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x39;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0x5b;
    *(uint8_t*)0x7fff001fed5c = 0xbf;
    *(uint8_t*)0x7fff001fed5b = 0x3d;
    *(uint8_t*)0x7fff001fed5a = 0xd1;
    *(uint8_t*)0x7fff001fed59 = 0x60;
    *(uint64_t*)0x7fff001fed58 = v6060;

    // 0x180879fbb: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6083;

    // 0x180879ff2: movdqu xmmword ptr [rax + rcx], xmm1
    *(uint8_t*)0x307 = 0x0;
    *(uint8_t*)0x306 = 0x0;
    *(uint8_t*)0x305 = 0x0;
    *(uint8_t*)0x304 = 0x0;
    *(uint8_t*)0x303 = 0x0;
    *(uint8_t*)0x302 = 0x0;
    *(uint8_t*)0x301 = 0x0;
    *(uint8_t*)0x300 = 0x0;
    *(uint8_t*)0x2ff = 0x0;
    *(uint8_t*)0x2fe = 0x0;
    *(uint8_t*)0x2fd = 0x0;
    *(uint8_t*)0x2fc = 0x0;
    *(uint8_t*)0x2fb = 0x0;
    *(uint8_t*)0x2fa = 0x0;
    *(uint8_t*)0x2f9 = 0x0;
    *(uint128_t*)0x2f8 = 0x0;

    // 0x180879ffe: lea ecx, [rax + 8]
    *(bytes<0>*)<sym> = t542;

    // 0x18087a006: and ecx, edi
    *(bytes<0>*)<sym> = t543;

    // 0x18087a00a: cmp ecx, 8
    *(bytes<0>*)<sym> = t544;

    // 0x18087a014: add esi, eax
    *(bytes<0>*)<sym> = t545;

    // 0x18087a022: test esi, 0x7fffff
    *(bytes<0>*)<sym> = t546;

    // 0x18087a02b: and edx, eax
    *(bytes<0>*)<sym> = t547;

    // 0x18087a02d: add edx, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t548;

    // 0x18087a066: mov qword ptr [rax + r11], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x39;
    *(uint8_t*)0x7fff001fecf6 = 0x46;
    *(uint8_t*)0x7fff001fecf5 = 0x5b;
    *(uint8_t*)0x7fff001fecf4 = 0xbf;
    *(uint8_t*)0x7fff001fecf3 = 0x3d;
    *(uint8_t*)0x7fff001fecf2 = 0xd1;
    *(uint8_t*)0x7fff001fecf1 = 0x60;
    *(uint64_t*)0x7fff001fecf0 = v6310;

    // 0x18087a092: lea ecx, [rax + 0x28]
    *(bytes<0>*)<sym> = t549;

    // 0x18087a098: and ecx, edi
    *(bytes<0>*)<sym> = t550;

    // 0x18087a09c: cmp ecx, 0x28
    *(bytes<0>*)<sym> = t551;

    // 0x18087a0a9: add edi, eax
    *(bytes<0>*)<sym> = t552;

    // 0x18087a0b7: test edi, 0x7fffff
    *(bytes<0>*)<sym> = t553;

    // 0x18087a0c0: and edx, eax
    *(bytes<0>*)<sym> = t554;

    // 0x18087a0c2: add edx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t555;

    // 0x18087a151: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t556;
    *(uint8_t*)0x7fff001fed6e = t557;
    *(uint8_t*)0x7fff001fed6d = t558;
    *(uint8_t*)0x7fff001fed6c = t559;
    *(uint8_t*)0x7fff001fed6b = t560;
    *(uint8_t*)0x7fff001fed6a = t561;
    *(uint8_t*)0x7fff001fed69 = t562;
    *(uint64_t*)0x7fff001fed68 = v6635;

    // 0x18087a170: cmp r9d, 0x10
    *(bytes<0>*)<sym> = 0x1d16026;

    // 0x18087a18c: test eax, 0x1ffffff
    *(bytes<0>*)<sym> = 0x12ddf9e;

    // 0x18087a1b0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x39;
    *(uint8_t*)0x7fff001fed7e = 0x46;
    *(uint8_t*)0x7fff001fed7d = 0x5b;
    *(uint8_t*)0x7fff001fed7c = 0xbf;
    *(uint8_t*)0x7fff001fed7b = 0x3d;
    *(uint8_t*)0x7fff001fed7a = 0xd1;
    *(uint8_t*)0x7fff001fed79 = 0x60;
    *(uint64_t*)0x7fff001fed78 = v6775;

    // 0x18087a1e2: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x10;

    // 0x18087a1fa: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18087a219: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x60;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x4;
    *(uint64_t*)0x7fff001fed70 = v6959;

    // 0x18087a313: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x6a;
    *(uint8_t*)0x7fff001fed66 = 0xa7;
    *(uint8_t*)0x7fff001fed65 = 0x1b;
    *(uint8_t*)0x7fff001fed64 = 0xf5;
    *(uint8_t*)0x7fff001fed63 = 0xb9;
    *(uint8_t*)0x7fff001fed62 = 0xde;
    *(uint8_t*)0x7fff001fed61 = 0x80;
    *(uint64_t*)0x7fff001fed60 = v7249;

    // 0x18087a36a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x76a9b09ceb7e3f0b;

    // 0x18087a37a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7367;

    // 0x18087a3a4: mov ecx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x18087a3d8: mov ecx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x18087a41c: mov ecx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x18087a44e: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7603;

    // 0x18087a48a: mov ecx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x18087a4af: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x2e6c75555820aaf5;

    // 0x18087a4d4: mov ecx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x18087a4e5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7782;

    // 0x18087a528: mov ecx, r14d
    *(bytes<0>*)<sym> = t563;

    // 0x18087a560: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7939;

    // 0x18087a5a4: mov ecx, r8d
    *(bytes<0>*)<sym> = t564;

    // 0x18087a5c1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8055;

    // 0x18087a647: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8218;

    // 0x18087a65f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd27f92a7558005df;

    // 0x18087a669: mov dword ptr [rbp - 0xa8], r8d
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x18087a6b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd72ee992f079ccaf;

    // 0x18087a6bd: mov dword ptr [rbp - 0xa0], edi
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x18087a701: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x934faf9f220845b;

    // 0x18087a70e: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8446;

    // 0x18087a720: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8468;

    // 0x18087a792: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x2e;
    *(uint8_t*)0x7fff001fed86 = 0x53;
    *(uint8_t*)0x7fff001fed85 = 0x29;
    *(uint8_t*)0x7fff001fed84 = 0x21;
    *(uint8_t*)0x7fff001fed83 = 0xc5;
    *(uint8_t*)0x7fff001fed82 = 0x93;
    *(uint8_t*)0x7fff001fed81 = 0xac;
    *(uint64_t*)0x7fff001fed80 = v8636;

    // 0x18087a806: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x38;
    *(uint8_t*)0x7fff001fee06 = 0x29;
    *(uint8_t*)0x7fff001fee05 = 0x38;
    *(uint8_t*)0x7fff001fee04 = 0x5a;
    *(uint8_t*)0x7fff001fee03 = 0x6;
    *(uint8_t*)0x7fff001fee02 = 0x73;
    *(uint8_t*)0x7fff001fee01 = 0x42;
    *(uint64_t*)0x7fff001fee00 = v8771;

    // 0x18087a853: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xff79dc89;

    // 0x18087a87a: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0xe89f5;

    // 0x18087a884: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1f1760b;

    // 0x18087a8fc: mov ecx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x18087a92f: mov ecx, edx
    *(bytes<0>*)<sym> = t566;

    // 0x18087a93e: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t567;
    *(uint8_t*)0x7fff001feda6 = t568;
    *(uint8_t*)0x7fff001feda5 = t569;
    *(uint8_t*)0x7fff001feda4 = t570;
    *(uint8_t*)0x7fff001feda3 = t571;
    *(uint8_t*)0x7fff001feda2 = t572;
    *(uint8_t*)0x7fff001feda1 = t573;
    *(uint64_t*)0x7fff001feda0 = v9167;

    // 0x18087a977: lea ecx, [rdx + r15]
    *(bytes<0>*)<sym> = t574;

    // 0x18087a97b: and ecx, esi
    *(bytes<0>*)<sym> = t575;

    // 0x18087a999: cmp ebx, ecx
    *(bytes<0>*)<sym> = t576;

    // 0x18087a99f: add r8d, esi
    *(bytes<0>*)<sym> = t577;

    // 0x18087a9a2: add r11d, r8d
    *(bytes<0>*)<sym> = t578;

    // 0x18087a9b7: add edx, r15d
    *(bytes<0>*)<sym> = t579;

    // 0x18087a9ba: and ebx, r12d
    *(bytes<0>*)<sym> = t580;

    // 0x18087a9c0: cmp r10d, ebx
    *(bytes<0>*)<sym> = t581;

    // 0x18087a9ca: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = t582;

    // 0x18087a9d5: and r10d, esi
    *(bytes<0>*)<sym> = t583;

    // 0x18087a9d8: or r10d, r11d
    *(bytes<0>*)<sym> = t584;

    // 0x18087a9db: add r10d, edx
    *(bytes<0>*)<sym> = t585;

    // 0x18087aa1a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t586;
    *(uint8_t*)0x7fff001fed46 = t587;
    *(uint8_t*)0x7fff001fed45 = t588;
    *(uint8_t*)0x7fff001fed44 = t589;
    *(uint8_t*)0x7fff001fed43 = t590;
    *(uint8_t*)0x7fff001fed42 = t591;
    *(uint8_t*)0x7fff001fed41 = t592;
    *(uint64_t*)0x7fff001fed40 = v9494;

    // 0x18087aa9a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t593;
    *(uint8_t*)0x7fff001fed3e = t594;
    *(uint8_t*)0x7fff001fed3d = t595;
    *(uint8_t*)0x7fff001fed3c = t596;
    *(uint8_t*)0x7fff001fed3b = t597;
    *(uint8_t*)0x7fff001fed3a = t598;
    *(uint8_t*)0x7fff001fed39 = t599;
    *(uint64_t*)0x7fff001fed38 = v9673;

    // 0x18087ab28: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9867;

    // 0x18087abcd: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t600;
    *(uint8_t*)0x7fff001fedce = t601;
    *(uint8_t*)0x7fff001fedcd = t602;
    *(uint8_t*)0x7fff001fedcc = t603;
    *(uint8_t*)0x7fff001fedcb = t604;
    *(uint8_t*)0x7fff001fedca = t605;
    *(uint8_t*)0x7fff001fedc9 = t606;
    *(uint64_t*)0x7fff001fedc8 = v10077;

    // 0x18087abf1: mov edx, dword ptr [rbp - 0x10c]
    *(bytes<0>*)<sym> = t495;

    // 0x18087ac00: and eax, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t607;

    // 0x18087ac40: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10211;

    // 0x18087ac87: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10282;

    // 0x18087ac91: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10306;

    // 0x18087acc6: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v10347;

    // 0x18087ad27: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x162f3f4;

    // 0x18087ad46: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x30f = 0x0;
    *(uint8_t*)0x30e = 0x0;
    *(uint8_t*)0x30d = 0x60;
    *(uint8_t*)0x30c = 0x0;
    *(uint8_t*)0x30b = 0x0;
    *(uint8_t*)0x30a = 0x0;
    *(uint8_t*)0x309 = 0x4;
    *(uint64_t*)0x308 = v10475;

    // 0x18087ad66: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0xfe1089ec;

    // 0x18087ad6e: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x1ef7614;

    // 0x18087add8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10685;

    // 0x18087addc: add qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10685;

    // 0x18087adea: lea ecx, [rsi + r14]
    *(bytes<0>*)<sym> = t608;

    // 0x18087adee: and ecx, ebx
    *(bytes<0>*)<sym> = t609;

    // 0x18087ae07: cmp edx, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x18087ae0d: add r9d, r10d
    *(bytes<0>*)<sym> = t611;

    // 0x18087ae10: add eax, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x18087ae13: and ebx, eax
    *(bytes<0>*)<sym> = t613;

    // 0x18087ae24: add esi, r14d
    *(bytes<0>*)<sym> = t614;

    // 0x18087ae29: cmp r8d, ebx
    *(bytes<0>*)<sym> = t615;

    // 0x18087ae3a: mov qword ptr [r14], rbx
    *(uint8_t*)0x7fff001fee47 = 0x2e;
    *(uint8_t*)0x7fff001fee46 = 0x53;
    *(uint8_t*)0x7fff001fee45 = 0x29;
    *(uint8_t*)0x7fff001fee44 = 0x21;
    *(uint8_t*)0x7fff001fee43 = 0xc5;
    *(uint8_t*)0x7fff001fee42 = 0x93;
    *(uint8_t*)0x7fff001fee41 = 0xac;
    *(uint64_t*)0x7fff001fee40 = v10861;

    // 0x18087ae44: mov qword ptr [r14 + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t616;
    *(uint8_t*)0x7fff001fee7e = t617;
    *(uint8_t*)0x7fff001fee7d = t618;
    *(uint8_t*)0x7fff001fee7c = t619;
    *(uint8_t*)0x7fff001fee7b = t620;
    *(uint8_t*)0x7fff001fee7a = t621;
    *(uint8_t*)0x7fff001fee79 = t622;
    *(uint64_t*)0x7fff001fee78 = v10874;

    // 0x18087ae4f: mov qword ptr [r14 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t623;
    *(uint8_t*)0x7fff001feebe = t624;
    *(uint8_t*)0x7fff001feebd = t625;
    *(uint8_t*)0x7fff001feebc = t626;
    *(uint8_t*)0x7fff001feebb = t627;
    *(uint8_t*)0x7fff001feeba = t628;
    *(uint8_t*)0x7fff001feeb9 = t629;
    *(uint64_t*)0x7fff001feeb8 = v10887;

    // 0x18087ae57: mov qword ptr [r14 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v10900;

    // 0x18087ae5e: mov qword ptr [r14 + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t630;
    *(uint8_t*)0x7fff001fef0e = t631;
    *(uint8_t*)0x7fff001fef0d = t632;
    *(uint8_t*)0x7fff001fef0c = t633;
    *(uint8_t*)0x7fff001fef0b = t634;
    *(uint8_t*)0x7fff001fef0a = t635;
    *(uint8_t*)0x7fff001fef09 = t636;
    *(uint64_t*)0x7fff001fef08 = v10019;

    // 0x18087ae69: mov qword ptr [r14 + 0x138], r8
    *(uint8_t*)0x7fff001fef7f = t637;
    *(uint8_t*)0x7fff001fef7e = t638;
    *(uint8_t*)0x7fff001fef7d = t639;
    *(uint8_t*)0x7fff001fef7c = t640;
    *(uint8_t*)0x7fff001fef7b = t641;
    *(uint8_t*)0x7fff001fef7a = t642;
    *(uint8_t*)0x7fff001fef79 = t643;
    *(uint64_t*)0x7fff001fef78 = v10924;

    // 0x18087ae74: mov qword ptr [r14 + 0x140], r8
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint64_t*)0x7fff001fef80 = v10937;

    // 0x18087ae7f: mov qword ptr [r14 + 0x148], r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint64_t*)0x7fff001fef88 = v10950;

    // 0x18087ae8b: test r9d, 0x7fffff
    *(bytes<0>*)<sym> = t644;

    // 0x18087ae95: and edx, r10d
    *(bytes<0>*)<sym> = t645;

    // 0x18087ae98: or edx, eax
    *(bytes<0>*)<sym> = t646;

    // 0x18087ae9a: add edx, esi
    *(bytes<0>*)<sym> = t647;

    // 0x18087aef2: mov qword ptr [r14 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v11108;

    // 0x18087af82: mov qword ptr [r14 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v11250;

    // 0x18087af89: mov qword ptr [r14 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11242;

    // 0x18087afdb: mov qword ptr [r14 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11340;

    // 0x1803ae683: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = 0x1803ae688;

    // 0x1803ae690: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xe6;
    *(uint64_t*)0x7fff001feff8 = 0x1803ae695;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t648;
    *(uint8_t*)0x7fff001feff6 = t649;
    *(uint8_t*)0x7fff001feff5 = t650;
    *(uint8_t*)0x7fff001feff4 = t651;
    *(uint8_t*)0x7fff001feff3 = t652;
    *(uint8_t*)0x7fff001feff2 = t653;
    *(uint8_t*)0x7fff001feff1 = t654;
    *(uint64_t*)0x7fff001feff0 = v11621;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v11625;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v11635;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t662;
    *(uint8_t*)0x7fff001fefde = t663;
    *(uint8_t*)0x7fff001fefdd = t664;
    *(uint8_t*)0x7fff001fefdc = t665;
    *(uint8_t*)0x7fff001fefdb = t666;
    *(uint8_t*)0x7fff001fefda = t667;
    *(uint8_t*)0x7fff001fefd9 = t668;
    *(uint64_t*)0x7fff001fefd8 = v11641;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t669;
    *(uint8_t*)0x7fff001fefd6 = t670;
    *(uint8_t*)0x7fff001fefd5 = t671;
    *(uint8_t*)0x7fff001fefd4 = t672;
    *(uint8_t*)0x7fff001fefd3 = t673;
    *(uint8_t*)0x7fff001fefd2 = t674;
    *(uint8_t*)0x7fff001fefd1 = t675;
    *(uint64_t*)0x7fff001fefd0 = v11599;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t676;
    *(uint8_t*)0x7fff001fefce = t677;
    *(uint8_t*)0x7fff001fefcd = t678;
    *(uint8_t*)0x7fff001fefcc = t679;
    *(uint8_t*)0x7fff001fefcb = t680;
    *(uint8_t*)0x7fff001fefca = t681;
    *(uint8_t*)0x7fff001fefc9 = t682;
    *(uint64_t*)0x7fff001fefc8 = v11633;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;
```
