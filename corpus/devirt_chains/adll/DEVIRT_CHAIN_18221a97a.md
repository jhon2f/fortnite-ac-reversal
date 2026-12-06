# Devirtualized pseudocode — chain adll_18221a97a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221a97a` |
| seed | `0x60e1666c909d0877` |
| insns_emulated | `997` |
| expected_insns | `906` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 885 |
| raw mem_writes | 1147 |
| stmts after lifting | 2032 |
| constant-only writes before fold | 1047 |
| constant-only writes after fold  | 1047 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 510 |
| CSE duplicate RHS avoided | 19 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x1576ccde5f7d4ce8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2831)
    t2 = (v3444 - v2805)
    t3 = (v3608 + v3022)
    t4 = -(v3615)
    t5 = (v3633 + v3625)
    t6 = (v3654 + v3615)
    t7 = (v2837 - v3810)
    t8 = (v3812 - v3839)
    t9 = (v3854 + v3846)
   t10 = (v3839 + v3810)
   t11 = (v3884 ^ v3880)
   t12 = (v3886 * v3880)
   t13 = (v3897 >> 0x3c)
   t14 = (v3906 >> 0x20)
   t15 = (v3908 >> (zext<64>(extract<7:0>(v3899)) & 0x3f))
   t16 = (v3915 ^ v3893)
   t17 = (v3941 * v3880)
   t18 = (v3956 ^ v3954)
   t19 = (v3958 * v3954)
   t20 = (v3969 >> 0x3c)
   t21 = (v3978 >> 0x20)
   t22 = (v3980 >> (zext<64>(extract<7:0>(v3971)) & 0x3f))
   t23 = (v3987 ^ v3965)
   t24 = (v4003 ^ v4001)
   t25 = (v4005 * v4001)
   t26 = (v4016 >> 0x3c)
   t27 = (v4025 >> 0x20)
   t28 = (v4027 >> (zext<64>(extract<7:0>(v4018)) & 0x3f))
   t29 = (v3994 * v3954)
   t30 = (v4034 ^ v4012)
   t31 = (v4045 * v4001)
   t32 = (v3952 ^ v4041)
   t33 = (v4093 + v4075)
   t34 = (v4052 ^ v4041)
   t35 = concat(0x0, ((v4125 == 1) ? 0x1 : 0x0))
   t36 = (v4131 ^ v4129)
   t37 = (v4133 * v4129)
   t38 = (v4144 >> 0x3c)
   t39 = (v4153 >> 0x20)
   t40 = (v4155 >> (zext<64>(extract<7:0>(v4146)) & 0x3f))
   t41 = (v4162 ^ v4140)
   t42 = (v4186 * v4129)
   t43 = (v4193 ^ v4041)
   t44 = concat(0x0, ((v4219 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v4223)
   t46 = (v4228 ^ v4226)
   t47 = (v4230 * v4226)
   t48 = (v4241 >> 0x3c)
   t49 = (v4250 >> 0x20)
   t50 = (v4252 >> (zext<64>(extract<7:0>(v4243)) & 0x3f))
   t51 = zext<?>(v4266)
   t52 = (v4259 ^ v4237)
   t53 = (v4283 * v4226)
   t54 = (v4290 ^ v4041)
   t55 = concat(0x0, ((v4316 == 1) ? 0x1 : 0x0))
   t56 = (v3882 ^ v4327)
   t57 = (v4331 * v4327)
   t58 = (v4342 >> 0x3c)
   t59 = (v4351 >> 0x20)
   t60 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t61 = (v4369 ^ v4367)
   t62 = (v4373 * v4367)
   t63 = (v4384 >> 0x3c)
   t64 = (v4393 >> 0x20)
   t65 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
   t66 = (v4360 ^ v4338)
   t67 = (v4409 * v4327)
   t68 = (v4402 ^ v4380)
   t69 = (v4420 * v4367)
   t70 = (v4416 ^ v4427)
   t71 = (v4438 ^ v4431)
   t72 = (v4449 ^ v4447)
   t73 = (v4451 * v4447)
   t74 = (v4462 >> 0x3c)
   t75 = (v4471 >> 0x20)
   t76 = (v4473 >> (zext<64>(extract<7:0>(v4464)) & 0x3f))
   t77 = (v4480 ^ v4458)
   t78 = (v4487 * v4447)
   t79 = (v4494 ^ v4427)
   t80 = (v4505 ^ v4498)
   t81 = zext<?>(v4516)
   t82 = (v4095 * v4517)
   t83 = (v4550 - v4535)
   t84 = (v4507 | v4440)
   t85 = concat(extract<63:8>(v4440), ((v4582 == 1) ? 0x1 : 0x0))
   t86 = (v4588 ^ v4586)
   t87 = (v4592 * v4586)
   t88 = (v4603 >> 0x3c)
   t89 = (v4612 >> 0x20)
   t90 = (v4614 >> (zext<64>(extract<7:0>(v4605)) & 0x3f))
   t91 = concat(extract<63:8>(v4440), (((v4582 == 1) ? 0x1 : 0x0) & 0x1))
   t92 = (v4621 ^ v4599)
   t93 = (v4652 * v4586)
   t94 = (v4659 ^ v4427)
   t95 = concat(0x0, ((v4678 == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v4685)
   t97 = zext<?>(v4688)
   t98 = (v4711 ^ v4709)
   t99 = (v4713 * v4709)
  t100 = (v4724 >> 0x3c)
  t101 = (v4733 >> 0x20)
  t102 = (v4735 >> (zext<64>(extract<7:0>(v4726)) & 0x3f))
  t103 = (v4742 ^ v4720)
  t104 = (v4749 * v4709)
  t105 = (v4756 ^ v4427)
  t106 = (v4573 + v4535)
  t107 = (v4786 - v4778)
  t108 = (v4796 + v4788)
  t109 = (v4798 * v4696)
  t110 = (v4806 + v4778)
  t111 = (v5044 - v4852)
  t112 = (v5272 - v4852)
  t113 = (v5332 + v5282)
  t114 = (v5588 - v5580)
  t115 = (v5736 - v4852)
  t116 = (v5770 + v5762)
  t117 = (v5580 + v2792)
  t118 = (v5796 + v5788)
  t119 = (v5846 - v5844)
  t120 = (v5848 - v5837)
  t121 = (v5866 + v5864)
  t122 = (v5947 + v5886)
  t123 = concat(extract<63:8>(v5951), 0x1)
  t124 = concat(extract<63:8>(v5951), 0xa7)
  t125 = zext<?>(v6008)
  t126 = zext<?>(v6036)
  t127 = (v6046 - v6044)
  t128 = (v6056 - v6044)
  t129 = (v6066 * v6048)
  t130 = (v6073 + v6044)
  t131 = (v6058 - v6073)
  t132 = (v6048 - v6073)
  t133 = (v6149 - v5844)
  t134 = (v6153 - v6142)
  t135 = (v6169 + v6161)
  t136 = (v6179 + v6193)
  t137 = (v6222 - v6224)
  t138 = (v6234 * v6226)
  t139 = (v6236 + v6224)
  t140 = -(v6240)
  t141 = (v6236 + v6252)
  t142 = (v6226 - v6256)
  t143 = -(v6256)
  t144 = (v6280 * v6025)
  t145 = (v6286 - v6282)
  t146 = (v6264 - v6282)
  t147 = (v6272 - v6224)
  t148 = (v6316 + v6193)
  t149 = (v6252 + v6240)
  t150 = (v6324 - v6282)
  t151 = (v6332 + v6282)
  t152 = (v6467 * v4517)
  t153 = (v6475 - v6469)
  t154 = (v6491 + v6469)
  t155 = (v6459 - v6495)
  t156 = (v6511 * v4689)
  t157 = (v6495 + v6513)
  t158 = -(v6517)
  t159 = (v6531 + v6535)
  t160 = (v6503 - v6535)
  t161 = (v5886 - v6533)
  t162 = (v6561 - v6513)
  t163 = (v6662 * v6664)
  t164 = (v6670 * v6664)
  t165 = (v6676 - v6678)
  t166 = (v6664 * v6680)
  t167 = (v6688 + v6678)
  t168 = (v5650 - v6692)
  t169 = (v6692 + v6702)
  t170 = (v6702 + v6688)
  t171 = (v6680 - v6714)
  t172 = -(v6714)
  t173 = (v6738 * v4689)
  t174 = (v6744 - v6740)
  t175 = (v6706 + v6760)
  t176 = (v6722 - v6760)
  t177 = (v6730 - v6678)
  t178 = (v6778 + v3048)
  t179 = (v6786 - v6740)
  t180 = (v6891 - v6889)
  t181 = (v6901 + v6893)
  t182 = (v6911 + v6672)
  t183 = (v6903 * v6954)
  t184 = (v6672 - v6921)
  t185 = (v6968 + v6960)
  t186 = (v6970 * v6954)
  t187 = (v6991 * v3635)
  t188 = (v6998 + v3656)
  t189 = (v6956 + v6889)
  t190 = (v7029 - v7021)
  t191 = (v7039 + v7031)
  t192 = (v7053 - v7021)
  t193 = (v7073 + v7071)
  t194 = (v7021 + v2792)
  t195 = (v7099 + v7091)
  t196 = (v6960 - v6978)
  t197 = (v7140 + v7132)
  t198 = (v7162 + v7154)
  t199 = (v7184 + v7176)
  t200 = (v7206 + v7198)
  t201 = (v6666 + v3267)
  t202 = (v7220 + v6921)
  t203 = (v7228 + v6978)
  t204 = (v7276 + v7268)
  t205 = (v7278 + v5812)
  t206 = (v7438 * v7436)
  t207 = (v7444 >> 0x20)
  t208 = (v7453 >> 0x3c)
  t209 = (v7446 >> (zext<64>(extract<7:0>(v7455)) & 0x3f))
  t210 = (v7462 ^ v7440)
  t211 = (v7469 * v7436)
  t212 = (v7476 ^ v7328)
  t213 = (v7487 * v7480)
  t214 = (v7493 ^ v7489)
  t215 = (v7480 * v7510)
  t216 = (v7516 ^ v7512)
  t217 = (v7535 * v7434)
  t218 = extract<127:64>((zext<?>(v7535) * zext<?>(v7434)))
  t219 = extract<63:0>(bvudiv(concat(v7538, v7537), zext<?>(v7338)))
  t220 = extract<63:0>(bvurem(concat(v7538, v7537), zext<?>(v7338)))
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2054)
  t250 = extract<55:48>(v2054)
  t251 = extract<47:40>(v2054)
  t252 = extract<39:32>(v2054)
  t253 = extract<31:24>(v2054)
  t254 = extract<23:16>(v2054)
  t255 = extract<15:8>(v2054)
  t256 = extract<63:56>(v2050)
  t257 = extract<55:48>(v2050)
  t258 = extract<47:40>(v2050)
  t259 = extract<39:32>(v2050)
  t260 = extract<31:24>(v2050)
  t261 = extract<23:16>(v2050)
  t262 = extract<15:8>(v2050)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2058)
  t271 = extract<55:48>(v2058)
  t272 = extract<47:40>(v2058)
  t273 = extract<39:32>(v2058)
  t274 = extract<31:24>(v2058)
  t275 = extract<23:16>(v2058)
  t276 = extract<15:8>(v2058)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2051)
  t292 = extract<55:48>(v2051)
  t293 = extract<47:40>(v2051)
  t294 = extract<39:32>(v2051)
  t295 = extract<31:24>(v2051)
  t296 = extract<23:16>(v2051)
  t297 = extract<15:8>(v2051)
  t298 = extract<63:56>(v2805)
  t299 = extract<55:48>(v2805)
  t300 = extract<47:40>(v2805)
  t301 = extract<39:32>(v2805)
  t302 = extract<31:24>(v2805)
  t303 = extract<23:16>(v2805)
  t304 = extract<15:8>(v2805)
  t305 = extract<63:56>(v2831)
  t306 = extract<55:48>(v2831)
  t307 = extract<47:40>(v2831)
  t308 = extract<39:32>(v2831)
  t309 = extract<31:24>(v2831)
  t310 = extract<23:16>(v2831)
  t311 = extract<15:8>(v2831)
  t312 = extract<63:56>(v2970)
  t313 = extract<55:48>(v2970)
  t314 = extract<47:40>(v2970)
  t315 = extract<39:32>(v2970)
  t316 = extract<31:24>(v2970)
  t317 = extract<23:16>(v2970)
  t318 = extract<15:8>(v2970)
  t319 = extract<63:56>(v2983)
  t320 = extract<55:48>(v2983)
  t321 = extract<47:40>(v2983)
  t322 = extract<39:32>(v2983)
  t323 = extract<31:24>(v2983)
  t324 = extract<23:16>(v2983)
  t325 = extract<15:8>(v2983)
  t326 = extract<63:56>(v2996)
  t327 = extract<55:48>(v2996)
  t328 = extract<47:40>(v2996)
  t329 = extract<39:32>(v2996)
  t330 = extract<31:24>(v2996)
  t331 = extract<23:16>(v2996)
  t332 = extract<15:8>(v2996)
  t333 = extract<63:56>(v3009)
  t334 = extract<55:48>(v3009)
  t335 = extract<47:40>(v3009)
  t336 = extract<39:32>(v3009)
  t337 = extract<31:24>(v3009)
  t338 = extract<23:16>(v3009)
  t339 = extract<15:8>(v3009)
  t340 = extract<63:56>(v3022)
  t341 = extract<55:48>(v3022)
  t342 = extract<47:40>(v3022)
  t343 = extract<39:32>(v3022)
  t344 = extract<31:24>(v3022)
  t345 = extract<23:16>(v3022)
  t346 = extract<15:8>(v3022)
  t347 = extract<63:56>(v3035)
  t348 = extract<55:48>(v3035)
  t349 = extract<47:40>(v3035)
  t350 = extract<39:32>(v3035)
  t351 = extract<31:24>(v3035)
  t352 = extract<23:16>(v3035)
  t353 = extract<15:8>(v3035)
  t354 = extract<63:56>(v3048)
  t355 = extract<55:48>(v3048)
  t356 = extract<47:40>(v3048)
  t357 = extract<39:32>(v3048)
  t358 = extract<31:24>(v3048)
  t359 = extract<23:16>(v3048)
  t360 = extract<15:8>(v3048)
  t361 = extract<63:56>(v3074)
  t362 = extract<55:48>(v3074)
  t363 = extract<47:40>(v3074)
  t364 = extract<39:32>(v3074)
  t365 = extract<31:24>(v3074)
  t366 = extract<23:16>(v3074)
  t367 = extract<15:8>(v3074)
  t368 = extract<63:56>(v3087)
  t369 = extract<55:48>(v3087)
  t370 = extract<47:40>(v3087)
  t371 = extract<39:32>(v3087)
  t372 = extract<31:24>(v3087)
  t373 = extract<23:16>(v3087)
  t374 = extract<15:8>(v3087)
  t375 = extract<63:56>(v3635)
  t376 = extract<55:48>(v3635)
  t377 = extract<47:40>(v3635)
  t378 = extract<39:32>(v3635)
  t379 = extract<31:24>(v3635)
  t380 = extract<23:16>(v3635)
  t381 = extract<15:8>(v3635)
  t382 = extract<63:56>(v3656)
  t383 = extract<55:48>(v3656)
  t384 = extract<47:40>(v3656)
  t385 = extract<39:32>(v3656)
  t386 = extract<31:24>(v3656)
  t387 = extract<23:16>(v3656)
  t388 = extract<15:8>(v3656)
  t389 = extract<63:56>(v3922)
  t390 = extract<55:48>(v3922)
  t391 = extract<47:40>(v3922)
  t392 = extract<39:32>(v3922)
  t393 = extract<31:24>(v3922)
  t394 = extract<23:16>(v3922)
  t395 = extract<15:8>(v3922)
  t396 = extract<63:56>(v4056)
  t397 = extract<55:48>(v4056)
  t398 = extract<47:40>(v4056)
  t399 = extract<39:32>(v4056)
  t400 = extract<31:24>(v4056)
  t401 = extract<23:16>(v4056)
  t402 = extract<15:8>(v4056)
  t403 = extract<63:56>(v4075)
  t404 = extract<55:48>(v4075)
  t405 = extract<47:40>(v4075)
  t406 = extract<39:32>(v4075)
  t407 = extract<31:24>(v4075)
  t408 = extract<23:16>(v4075)
  t409 = extract<15:8>(v4075)
  t410 = (v4103 - v4110)
  t411 = (v4197 - v4204)
  t412 = extract<31:0>(v4221)
  t413 = (v4223 & extract<31:0>(v4127))
  t414 = extract<31:24>(v4266)
  t415 = extract<23:16>(v4266)
  t416 = extract<15:8>(v4266)
  t417 = extract<7:0>(v4266)
  t418 = (v4294 - v4301)
  t419 = ((v4316 == 1) ? 0x1 : 0x0)
  t420 = extract<31:0>(v4318)
  t421 = (v4266 & extract<31:0>(v4318))
  t422 = extract<63:56>(v4517)
  t423 = extract<55:48>(v4517)
  t424 = extract<47:40>(v4517)
  t425 = extract<39:32>(v4517)
  t426 = extract<31:24>(v4516)
  t427 = extract<23:16>(v4516)
  t428 = extract<15:8>(v4516)
  t429 = (v4663 - v4670)
  t430 = (((v4582 == 1) ? 0x1 : 0x0) & 0x1)
  t431 = zext<?>(v4684)
  t432 = (extract<31:0>(v4682) & v4685)
  t433 = extract<63:56>(v4689)
  t434 = extract<55:48>(v4689)
  t435 = extract<47:40>(v4689)
  t436 = extract<39:32>(v4689)
  t437 = extract<31:24>(v4688)
  t438 = extract<23:16>(v4688)
  t439 = extract<15:8>(v4688)
  t440 = extract<63:56>(v4760)
  t441 = extract<55:48>(v4760)
  t442 = extract<47:40>(v4760)
  t443 = extract<39:32>(v4760)
  t444 = extract<31:24>(v4760)
  t445 = extract<23:16>(v4760)
  t446 = extract<15:8>(v4760)
  t447 = extract<63:56>(v5122)
  t448 = extract<55:48>(v5122)
  t449 = extract<47:40>(v5122)
  t450 = extract<39:32>(v5122)
  t451 = extract<31:24>(v5122)
  t452 = extract<23:16>(v5122)
  t453 = extract<15:8>(v5122)
  t454 = extract<63:56>(v5812)
  t455 = extract<55:48>(v5812)
  t456 = extract<47:40>(v5812)
  t457 = extract<39:32>(v5812)
  t458 = extract<31:24>(v5812)
  t459 = extract<23:16>(v5812)
  t460 = extract<15:8>(v5812)
  t461 = extract<63:56>(v5820)
  t462 = extract<55:48>(v5820)
  t463 = extract<47:40>(v5820)
  t464 = extract<39:32>(v5820)
  t465 = extract<31:24>(v5820)
  t466 = extract<23:16>(v5820)
  t467 = extract<15:8>(v5820)
  t468 = extract<63:56>(v5951)
  t469 = extract<55:48>(v5951)
  t470 = extract<47:40>(v5951)
  t471 = extract<39:32>(v5951)
  t472 = extract<31:24>(v5951)
  t473 = extract<23:16>(v5951)
  t474 = extract<15:8>(v5951)
  t475 = (0xa7 & v4688)
  t476 = extract<63:56>(v6121)
  t477 = extract<55:48>(v6121)
  t478 = extract<47:40>(v6121)
  t479 = extract<39:32>(v6121)
  t480 = extract<31:24>(v6121)
  t481 = extract<23:16>(v6121)
  t482 = extract<15:8>(v6121)
  t483 = extract<63:56>(v6201)
  t484 = extract<55:48>(v6201)
  t485 = extract<47:40>(v6201)
  t486 = extract<39:32>(v6201)
  t487 = extract<31:24>(v6201)
  t488 = extract<23:16>(v6201)
  t489 = extract<15:8>(v6201)
  t490 = extract<63:56>(v6434)
  t491 = extract<55:48>(v6434)
  t492 = extract<47:40>(v6434)
  t493 = extract<39:32>(v6434)
  t494 = extract<31:24>(v6434)
  t495 = extract<23:16>(v6434)
  t496 = extract<15:8>(v6434)
  t497 = extract<63:56>(v6641)
  t498 = extract<55:48>(v6641)
  t499 = extract<47:40>(v6641)
  t500 = extract<39:32>(v6641)
  t501 = extract<31:24>(v6641)
  t502 = extract<23:16>(v6641)
  t503 = extract<15:8>(v6641)
  t504 = extract<63:56>(v6868)
  t505 = extract<55:48>(v6868)
  t506 = extract<47:40>(v6868)
  t507 = extract<39:32>(v6868)
  t508 = extract<31:24>(v6868)
  t509 = extract<23:16>(v6868)
  t510 = extract<15:8>(v6868)
  t511 = extract<63:56>(v7002)
  t512 = extract<55:48>(v7002)
  t513 = extract<47:40>(v7002)
  t514 = extract<39:32>(v7002)
  t515 = extract<31:24>(v7002)
  t516 = extract<23:16>(v7002)
  t517 = extract<15:8>(v7002)
  t518 = extract<63:56>(v7113)
  t519 = extract<55:48>(v7113)
  t520 = extract<47:40>(v7113)
  t521 = extract<39:32>(v7113)
  t522 = extract<31:24>(v7113)
  t523 = extract<23:16>(v7113)
  t524 = extract<15:8>(v7113)
  t525 = extract<63:56>(v7364)
  t526 = extract<55:48>(v7364)
  t527 = extract<47:40>(v7364)
  t528 = extract<39:32>(v7364)
  t529 = extract<31:24>(v7364)
  t530 = extract<23:16>(v7364)
  t531 = extract<15:8>(v7364)
  t532 = extract<63:56>(v7354)
  t533 = extract<55:48>(v7354)
  t534 = extract<47:40>(v7354)
  t535 = extract<39:32>(v7354)
  t536 = extract<31:24>(v7354)
  t537 = extract<23:16>(v7354)
  t538 = extract<15:8>(v7354)
  t539 = extract<63:56>(v7320)
  t540 = extract<55:48>(v7320)
  t541 = extract<47:40>(v7320)
  t542 = extract<39:32>(v7320)
  t543 = extract<31:24>(v7320)
  t544 = extract<23:16>(v7320)
  t545 = extract<15:8>(v7320)
  t546 = (v7376 & v7495)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18228eeec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822a4f07: mov rbp, rsp
    rbp = v2770;

    // 0x1822a4f11: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822a4f1c: mov rbx, qword ptr [r12 + 8]
    rbx = v2056;

    // 0x1822a4f2e: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1822a4f33: mov rax, r12
    rax = v2673;

    // 0x1822a4f36: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1822a4f45: mov rdx, rsi
    rdx = v2837;

    // 0x1822a4f48: sub rdx, r8
    rdx = t1;

    // 0x1822a4f76: mov r9, rdi
    r9 = v2891;

    // 0x1822a4fa7: mov rcx, rdi
    rcx = v2931;

    // 0x1822a4faa: or rcx, r9
    rcx = v2893;

    // 0x1822a4fad: mov r13, r9
    r13 = v2893;

    // 0x1822a4fbb: mov rdi, qword ptr [rax + 0x28]
    rdi = v2055;

    // 0x1822a4fc6: mov rdi, qword ptr [rax + 0x30]
    rdi = v2049;

    // 0x1822a4fd1: mov rdi, qword ptr [rax + 0x38]
    rdi = v2053;

    // 0x1822a4fd9: mov rdi, qword ptr [rax + 0x68]
    rdi = v2050;

    // 0x1822a4fe4: mov rdi, qword ptr [rax + 0xd8]
    rdi = v2059;

    // 0x1822a4ff2: mov rdi, qword ptr [rax + 0x118]
    rdi = v2058;

    // 0x1822a5000: mov rdi, qword ptr [rax + 0x130]
    rdi = v2057;

    // 0x1822a500b: mov rdi, qword ptr [rax + 0x148]
    rdi = v2484;

    // 0x1822a5019: mov rdi, qword ptr [rax + 0x160]
    rdi = v2048;

    // 0x1822a5027: mov rdi, qword ptr [rax + 0x168]
    rdi = v2051;

    // 0x1822a5035: mov rdi, qword ptr [rax + 0x188]
    rdi = v2598;

    // 0x1822a5040: mov r10, qword ptr [rax + 0x190]
    r10 = v2652;

    // 0x1822a5055: mov r8, rdx
    r8 = v3115;

    // 0x1822a5070: or rdx, r9
    rdx = v3130;

    // 0x1822a5090: mov rdi, rsi
    rdi = v2837;

    // 0x1822a50c9: mov r8, rsi
    r8 = v2837;

    // 0x1822a50cc: mov rax, r10
    rax = v3113;

    // 0x1822a50d2: mov rdx, r8
    rdx = v3269;

    // 0x1822a50ec: add rdi, r10
    rdi = v3301;

    // 0x1822a513e: imul r14, r15
    r14 = v3386;

    // 0x1822a5166: mov rdx, rsi
    rdx = v2837;

    // 0x1822a5169: sub rdx, rbx
    rdx = t2;

    // 0x1822a5178: mov r11, r13
    r11 = v2953;

    // 0x1822a51b3: sub rbx, r10
    rbx = v3528;

    // 0x1822a51c3: mov rdx, rax
    rdx = v3267;

    // 0x1822a51d0: add r14, r10
    r14 = v3567;

    // 0x1822a51db: add r14, r13
    r14 = v3575;

    // 0x1822a51eb: add r10, qword ptr [rbp - 0x88]
    r10 = t3;

    // 0x1822a51f2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3100;

    // 0x1822a51f6: sub rbx, r10
    rbx = t4;

    // 0x1822a5203: add r9, rbx
    r9 = t5;

    // 0x1822a5217: add rax, r10
    rax = t6;

    // 0x1822a523e: mov r8, r10
    r8 = v3694;

    // 0x1822a5241: imul r8, r15
    r8 = v3702;

    // 0x1822a5272: sub r10, rax
    r10 = v3743;

    // 0x1822a5275: add rbx, rax
    rbx = v3759;

    // 0x1822a527c: add rbx, r10
    rbx = v3779;

    // 0x1822a5283: mov rax, qword ptr [rbp - 0x38]
    rax = v2996;

    // 0x1822a5287: sub rsi, rax
    rsi = t7;

    // 0x1822a528a: mov rdx, rcx
    rdx = v2946;

    // 0x1822a52a2: sub rsi, rdx
    rsi = t8;

    // 0x1822a52af: add r8, rsi
    r8 = t9;

    // 0x1822a52ba: add rdx, rax
    rdx = t10;

    // 0x1822a52c7: mov r11, qword ptr [rbp - 0x80]
    r11 = v3048;

    // 0x1822a52cb: mov r10, r11
    r10 = v3882;

    // 0x1822a52ce: xor r10, rsi
    r10 = t11;

    // 0x1822a52d1: imul r10, rsi
    r10 = t12;

    // 0x1822a52d5: mov rcx, r10
    rcx = v3893;

    // 0x1822a52d8: shr rcx, 0x3c
    rcx = t13;

    // 0x1822a52dc: mov rax, r10
    rax = v3893;

    // 0x1822a52df: shr rax, 0x20
    rax = t14;

    // 0x1822a52e3: shr rax, cl
    rax = t15;

    // 0x1822a52e6: add rdx, r8
    rdx = v3872;

    // 0x1822a52f0: xor rax, r10
    rax = t16;

    // 0x1822a52f3: imul rax, rsi
    rax = t17;

    // 0x1822a52f7: mov rdx, rax
    rdx = v3948;

    // 0x1822a5304: mov rsi, r11
    rsi = v3882;

    // 0x1822a5307: xor rsi, r10
    rsi = t18;

    // 0x1822a530a: imul rsi, r10
    rsi = t19;

    // 0x1822a530e: mov rcx, rsi
    rcx = v3965;

    // 0x1822a5311: shr rcx, 0x3c
    rcx = t20;

    // 0x1822a5315: mov r8, rsi
    r8 = v3965;

    // 0x1822a5318: shr r8, 0x20
    r8 = t21;

    // 0x1822a531c: shr r8, cl
    r8 = t22;

    // 0x1822a531f: xor r8, rsi
    r8 = t23;

    // 0x1822a532c: mov rax, r11
    rax = v3882;

    // 0x1822a532f: xor rax, rsi
    rax = t24;

    // 0x1822a5332: imul rax, rsi
    rax = t25;

    // 0x1822a5336: mov rcx, rax
    rcx = v4012;

    // 0x1822a5339: shr rcx, 0x3c
    rcx = t26;

    // 0x1822a533d: mov r13, rax
    r13 = v4012;

    // 0x1822a5340: shr r13, 0x20
    r13 = t27;

    // 0x1822a5344: shr r13, cl
    r13 = t28;

    // 0x1822a5347: imul r8, r10
    r8 = t29;

    // 0x1822a534b: xor r13, rax
    r13 = t30;

    // 0x1822a534e: imul r13, rsi
    r13 = t31;

    // 0x1822a5352: add r9, qword ptr [rbp - 0x98]
    r9 = v3656;

    // 0x1822a535d: xor rdx, r8
    rdx = t32;

    // 0x1822a5371: add rsi, rdx
    rsi = t33;

    // 0x1822a5374: xor r13, r8
    r13 = t34;

    // 0x1822a5387: sete r10b
    r10 = t35;

    // 0x1822a5395: mov rax, r11
    rax = v3882;

    // 0x1822a5398: xor rax, rdx
    rax = t36;

    // 0x1822a539b: imul rax, rdx
    rax = t37;

    // 0x1822a539f: mov rcx, rax
    rcx = v4140;

    // 0x1822a53a2: shr rcx, 0x3c
    rcx = t38;

    // 0x1822a53a6: mov r13, rax
    r13 = v4140;

    // 0x1822a53a9: shr r13, 0x20
    r13 = t39;

    // 0x1822a53ad: shr r13, cl
    r13 = t40;

    // 0x1822a53b0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1822a53b4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3237;

    // 0x1822a53b8: mov r9, qword ptr [rbp - 0x68]
    r9 = v3454;

    // 0x1822a53c0: xor r13, rax
    r13 = t41;

    // 0x1822a53c3: imul r13, rdx
    r13 = t42;

    // 0x1822a53c7: xor r13, r8
    r13 = t43;

    // 0x1822a53d9: sete cl
    rcx = t44;

    // 0x1822a53dc: mov edi, ecx
    rdi = t45;

    // 0x1822a53e8: mov rdx, r11
    rdx = v3882;

    // 0x1822a53eb: xor rdx, rax
    rdx = t46;

    // 0x1822a53ee: imul rdx, rax
    rdx = t47;

    // 0x1822a53f2: mov rcx, rdx
    rcx = v4237;

    // 0x1822a53f5: shr rcx, 0x3c
    rcx = t48;

    // 0x1822a53f9: mov r9, rdx
    r9 = v4237;

    // 0x1822a53fc: shr r9, 0x20
    r9 = t49;

    // 0x1822a5400: shr r9, cl
    r9 = t50;

    // 0x1822a5403: and edi, r10d
    rdi = t51;

    // 0x1822a5406: mov r15d, edi
    r15 = t51;

    // 0x1822a540c: xor r9, rdx
    r9 = t52;

    // 0x1822a540f: imul r9, rax
    r9 = t53;

    // 0x1822a5413: xor r9, r8
    r9 = t54;

    // 0x1822a5425: sete bl
    rbx = t55;

    // 0x1822a5435: mov r8, r11
    r8 = v3882;

    // 0x1822a5438: xor r11, r9
    r11 = t56;

    // 0x1822a543b: imul r11, r9
    r11 = t57;

    // 0x1822a543f: mov rcx, r11
    rcx = v4338;

    // 0x1822a5442: shr rcx, 0x3c
    rcx = t58;

    // 0x1822a5446: mov r10, r11
    r10 = v4338;

    // 0x1822a5449: shr r10, 0x20
    r10 = t59;

    // 0x1822a544d: shr r10, cl
    r10 = t60;

    // 0x1822a545a: mov rdx, r8
    rdx = v4329;

    // 0x1822a545d: mov rdi, r8
    rdi = v4329;

    // 0x1822a5460: xor rdx, rax
    rdx = t61;

    // 0x1822a5463: imul rdx, rax
    rdx = t62;

    // 0x1822a5467: mov rcx, rdx
    rcx = v4380;

    // 0x1822a546a: shr rcx, 0x3c
    rcx = t63;

    // 0x1822a546e: mov r8, rdx
    r8 = v4380;

    // 0x1822a5471: shr r8, 0x20
    r8 = t64;

    // 0x1822a5475: shr r8, cl
    r8 = t65;

    // 0x1822a5478: xor r10, r11
    r10 = t66;

    // 0x1822a547b: imul r10, r9
    r10 = t67;

    // 0x1822a547f: xor r8, rdx
    r8 = t68;

    // 0x1822a5482: imul r8, rax
    r8 = t69;

    // 0x1822a5486: xor r10, r8
    r10 = t70;

    // 0x1822a5493: xor r9, r10
    r9 = t71;

    // 0x1822a54a0: mov rdx, rdi
    rdx = v4371;

    // 0x1822a54a3: xor rdx, rax
    rdx = t72;

    // 0x1822a54a6: imul rdx, rax
    rdx = t73;

    // 0x1822a54aa: mov rcx, rdx
    rcx = v4458;

    // 0x1822a54ad: shr rcx, 0x3c
    rcx = t74;

    // 0x1822a54b1: mov r10, rdx
    r10 = v4458;

    // 0x1822a54b4: shr r10, 0x20
    r10 = t75;

    // 0x1822a54b8: shr r10, cl
    r10 = t76;

    // 0x1822a54bb: xor r10, rdx
    r10 = t77;

    // 0x1822a54be: imul r10, rax
    r10 = t78;

    // 0x1822a54c2: xor r10, r8
    r10 = t79;

    // 0x1822a54cf: xor rax, r10
    rax = t80;

    // 0x1822a54d2: mov ecx, r15d
    rcx = t51;

    // 0x1822a54d5: and ecx, ebx
    rcx = t81;

    // 0x1822a54db: imul rsi, rcx
    rsi = t82;

    // 0x1822a54df: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2912;

    // 0x1822a54f2: sub r11, rsi
    r11 = t83;

    // 0x1822a54ff: imul r11, rcx
    r11 = v4552;

    // 0x1822a5503: or rax, r9
    rax = t84;

    // 0x1822a5506: sete r9b
    r9 = t85;

    // 0x1822a5514: mov rdx, rdi
    rdx = v4371;

    // 0x1822a5517: mov r13, rdi
    r13 = v4371;

    // 0x1822a551a: xor rdx, rax
    rdx = t86;

    // 0x1822a551d: imul rdx, rax
    rdx = t87;

    // 0x1822a5521: mov rcx, rdx
    rcx = v4599;

    // 0x1822a5524: shr rcx, 0x3c
    rcx = t88;

    // 0x1822a5528: mov r10, rdx
    r10 = v4599;

    // 0x1822a552b: shr r10, 0x20
    r10 = t89;

    // 0x1822a552f: shr r10, cl
    r10 = t90;

    // 0x1822a553c: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3339;

    // 0x1822a5543: mov r15, qword ptr [rbp - 0x18]
    r15 = v3309;

    // 0x1822a554b: and r9b, bl
    r9 = t91;

    // 0x1822a554e: xor r10, rdx
    r10 = t92;

    // 0x1822a5551: imul r10, rax
    r10 = t93;

    // 0x1822a5555: xor r10, r8
    r10 = t94;

    // 0x1822a556a: sete cl
    rcx = t95;

    // 0x1822a556d: movzx eax, r9b
    rax = t96;

    // 0x1822a5571: and ecx, eax
    rcx = t97;

    // 0x1822a5573: mov rdi, rcx
    rdi = v4689;

    // 0x1822a5584: mov rdx, r13
    rdx = v4590;

    // 0x1822a5587: xor rdx, rax
    rdx = t98;

    // 0x1822a558a: imul rdx, rax
    rdx = t99;

    // 0x1822a558e: mov rcx, rdx
    rcx = v4720;

    // 0x1822a5591: shr rcx, 0x3c
    rcx = t100;

    // 0x1822a5595: mov r9, rdx
    r9 = v4720;

    // 0x1822a5598: shr r9, 0x20
    r9 = t101;

    // 0x1822a559c: shr r9, cl
    r9 = t102;

    // 0x1822a559f: xor r9, rdx
    r9 = t103;

    // 0x1822a55a2: imul r9, rax
    r9 = t104;

    // 0x1822a55a6: xor r9, r8
    r9 = t105;

    // 0x1822a55ad: add r11, rsi
    r11 = t106;

    // 0x1822a55b0: mov rax, r9
    rax = v4760;

    // 0x1822a55b3: sub rax, r11
    rax = t107;

    // 0x1822a55c0: add r10, rax
    r10 = t108;

    // 0x1822a55c3: imul r10, rdi
    r10 = t109;

    // 0x1822a55d1: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3100;

    // 0x1822a55d5: mov rdx, rdi
    rdx = v4812;

    // 0x1822a55d8: xor rdx, rax
    rdx = v4810;

    // 0x1822a55df: mov rcx, rdx
    rcx = v4823;

    // 0x1822a55e6: mov rsi, rdx
    rsi = v4823;

    // 0x1822a55f0: add r10, r11
    r10 = t110;

    // 0x1822a5604: mov rdx, rdi
    rdx = v4812;

    // 0x1822a5607: mov r11, rdi
    r11 = v4812;

    // 0x1822a560a: xor rdx, rax
    rdx = v4871;

    // 0x1822a5611: mov rcx, rdx
    rcx = v4884;

    // 0x1822a5618: mov r8, rdx
    r8 = v4884;

    // 0x1822a5643: mov rdx, r11
    rdx = v4875;

    // 0x1822a5646: xor rdx, rax
    rdx = v4940;

    // 0x1822a564d: mov rcx, rdx
    rcx = v4951;

    // 0x1822a5654: mov r8, rdx
    r8 = v4951;

    // 0x1822a5681: mov rbx, r12
    rbx = v2835;

    // 0x1822a568b: mov r15, qword ptr [rbp - 0x30]
    r15 = v2953;

    // 0x1822a569c: sub r12, r10
    r12 = t111;

    // 0x1822a56bb: mov rdx, r11
    rdx = v4875;

    // 0x1822a56be: xor rdx, rax
    rdx = v5080;

    // 0x1822a56c5: mov rcx, rdx
    rcx = v5091;

    // 0x1822a56cc: mov r8, rdx
    r8 = v5091;

    // 0x1822a56e0: mov r9, qword ptr [rbp - 0x60]
    r9 = v4056;

    // 0x1822a5707: mov r8, rcx
    r8 = v5177;

    // 0x1822a5714: mov rdx, r11
    rdx = v4875;

    // 0x1822a5717: xor rdx, rax
    rdx = v5181;

    // 0x1822a571e: mov rcx, rdx
    rcx = v5192;

    // 0x1822a5725: mov r11, rdx
    r11 = v5192;

    // 0x1822a5736: mov r9, r8
    r9 = v5223;

    // 0x1822a574b: mov rax, r11
    rax = v5254;

    // 0x1822a574e: sub rax, r10
    rax = t112;

    // 0x1822a5751: sub rax, r12
    rax = v5274;

    // 0x1822a575e: mov r11, qword ptr [rbp - 0x78]
    r11 = v2818;

    // 0x1822a5762: mov r8, r11
    r8 = v5292;

    // 0x1822a576c: mov rcx, r8
    rcx = v5303;

    // 0x1822a5773: mov rsi, r8
    rsi = v5303;

    // 0x1822a5787: add rdi, rax
    rdi = t113;

    // 0x1822a579b: mov r8, r11
    r8 = v5292;

    // 0x1822a57a5: mov rcx, r8
    rcx = v5364;

    // 0x1822a57ac: mov rax, r8
    rax = v5364;

    // 0x1822a57ca: mov r8, r11
    r8 = v5292;

    // 0x1822a57d4: mov rcx, r8
    rcx = v5422;

    // 0x1822a57db: mov r14, r8
    r14 = v5422;

    // 0x1822a5816: mov rdx, r11
    rdx = v5292;

    // 0x1822a5819: mov r15, r11
    r15 = v5292;

    // 0x1822a5823: mov rcx, rdx
    rcx = v5507;

    // 0x1822a582a: mov r14, rdx
    r14 = v5507;

    // 0x1822a584f: mov r11, qword ptr [rbp - 0x50]
    r11 = v3517;

    // 0x1822a585d: add rax, r10
    rax = v4852;

    // 0x1822a586a: sub rdx, rax
    rdx = t114;

    // 0x1822a5889: mov r8, qword ptr [rbp - 0x48]
    r8 = v3791;

    // 0x1822a5895: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3822;

    // 0x1822a5899: mov r8, qword ptr [rbp - 0x38]
    r8 = v2996;

    // 0x1822a589d: mov r8, qword ptr [rcx + r8]
    r8 = v4171;

    // 0x1822a58af: mov rbx, r15
    rbx = v5498;

    // 0x1822a58b9: mov rcx, rbx
    rcx = v5665;

    // 0x1822a58c0: mov r15, rbx
    r15 = v5665;

    // 0x1822a58d4: mov r13, qword ptr [rbp - 0xb8]
    r13 = v3922;

    // 0x1822a58f0: mov rsi, r15
    rsi = v5718;

    // 0x1822a58f3: sub rsi, r10
    rsi = t115;

    // 0x1822a58f6: sub rsi, r12
    rsi = v5738;

    // 0x1822a58f9: sub rsi, rdi
    rsi = v5746;

    // 0x1822a58fc: sub rsi, rdx
    rsi = v5754;

    // 0x1822a5909: add rdi, rsi
    rdi = t116;

    // 0x1822a590c: add rax, qword ptr [rbp - 0xa0]
    rax = t117;

    // 0x1822a5913: add rax, rdx
    rax = v5780;

    // 0x1822a5920: add rdx, rax
    rdx = t118;

    // 0x1822a5927: mov rbx, r9
    rbx = v5700;

    // 0x1822a592a: add rdx, rdi
    rdx = v5798;

    // 0x1822a592d: mov r11, rdx
    r11 = v5812;

    // 0x1822a593e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2835;

    // 0x1822a5948: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3061;

    // 0x1822a594f: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x1822a5953: sub rdx, r10
    rdx = t119;

    // 0x1822a5956: sub rdx, rax
    rdx = t120;

    // 0x1822a5959: mov rsi, rdx
    rsi = v5856;

    // 0x1822a5966: add rdx, rsi
    rdx = t121;

    // 0x1822a5979: mov r9, qword ptr [rbp - 0xc8]
    r9 = v2833;

    // 0x1822a5993: or rax, rbx
    rax = v5920;

    // 0x1822a5996: mov r12, rbx
    r12 = v5810;

    // 0x1822a599d: imul rdx, rax
    rdx = v5868;

    // 0x1822a59a1: add rdx, rdi
    rdx = t122;

    // 0x1822a59a8: mov r11, r9
    r11 = v5894;

    // 0x1822a59ab: mov dl, byte ptr [rbp - 3]
    rdx = t123;

    // 0x1822a59ae: or dl, sil
    rdx = t124;

    // 0x1822a59b8: or r9, qword ptr [rbp - 0xd0]
    r9 = v2931;

    // 0x1822a59c3: mov esi, dword ptr [rbp - 0x6c]
    rsi = t125;

    // 0x1822a59cc: mov r15, qword ptr [rbp - 0x18]
    r15 = v4689;

    // 0x1822a59d0: or esi, r15d
    rsi = t97;

    // 0x1822a59d6: and edx, esi
    rdx = t126;

    // 0x1822a59d8: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2818;

    // 0x1822a59dc: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v2983;

    // 0x1822a59e3: sub rbx, rsi
    rbx = t127;

    // 0x1822a59e6: mov r14, qword ptr [rbp - 0x88]
    r14 = v3022;

    // 0x1822a59ed: sub r14, rsi
    r14 = t128;

    // 0x1822a59f0: or edx, dword ptr [rbp - 0x10]
    rdx = t126;

    // 0x1822a59f3: imul rdx, rbx
    rdx = t129;

    // 0x1822a59f7: lea r9, [rdx + rsi]
    r9 = t130;

    // 0x1822a59fb: sub r14, rdx
    r14 = t131;

    // 0x1822a59fe: sub rbx, rdx
    rbx = t132;

    // 0x1822a5a01: mov rdx, rbx
    rdx = v6087;

    // 0x1822a5a09: add r9, r14
    r9 = v6077;

    // 0x1822a5a0c: sub rdx, r14
    rdx = v6095;

    // 0x1822a5a13: add rdx, r9
    rdx = v6101;

    // 0x1822a5a27: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2831;

    // 0x1822a5a2e: mov rsi, r10
    rsi = v5844;

    // 0x1822a5a31: sub r9, r10
    r9 = t133;

    // 0x1822a5a34: sub r9, rdx
    r9 = t134;

    // 0x1822a5a41: add r10, r9
    r10 = t135;

    // 0x1822a5a44: imul r10, rax
    r10 = v6171;

    // 0x1822a5a58: add r10, r9
    r10 = t136;

    // 0x1822a5a5f: mov rsi, r11
    rsi = v5970;

    // 0x1822a5a62: mov r12, qword ptr [rbp - 0xf8]
    r12 = v3009;

    // 0x1822a5a69: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3035;

    // 0x1822a5a70: sub r12, r11
    r12 = t137;

    // 0x1822a5a73: mov rax, qword ptr [rbp - 0x28]
    rax = v4517;

    // 0x1822a5a77: imul rax, r12
    rax = t138;

    // 0x1822a5a7b: lea rdx, [rax + r11]
    rdx = t139;

    // 0x1822a5a7f: sub rcx, rdx
    rcx = t140;

    // 0x1822a5a82: mov r13, qword ptr [rbp - 0xb0]
    r13 = v4560;

    // 0x1822a5a89: imul rcx, r13
    rcx = v6242;

    // 0x1822a5a8d: add rax, rcx
    rax = t141;

    // 0x1822a5a90: sub r12, rax
    r12 = t142;

    // 0x1822a5a93: neg rax
    rax = t143;

    // 0x1822a5a96: mov r14, r12
    r14 = v6264;

    // 0x1822a5a99: imul r14, r15
    r14 = t144;

    // 0x1822a5a9d: mov r10, rax
    r10 = v6272;

    // 0x1822a5aa0: sub r10, r14
    r10 = t145;

    // 0x1822a5aa8: sub r12, r14
    r12 = t146;

    // 0x1822a5aab: sub r12, r10
    r12 = v6300;

    // 0x1822a5aae: sub rax, r11
    rax = t147;

    // 0x1822a5ab1: add rax, r9
    rax = t148;

    // 0x1822a5ab4: add rcx, rdx
    rcx = t149;

    // 0x1822a5ab7: sub rax, r14
    rax = t150;

    // 0x1822a5aba: add rcx, r14
    rcx = t151;

    // 0x1822a5abd: mov r9, r12
    r9 = v6308;

    // 0x1822a5ac0: mov rdx, r12
    rdx = v6308;

    // 0x1822a5ac3: mov r14, qword ptr [rbp - 0x10]
    r14 = v5223;

    // 0x1822a5acb: sub rax, rdx
    rax = v6340;

    // 0x1822a5ace: sub rax, r10
    rax = v6366;

    // 0x1822a5ad1: add rcx, r10
    rcx = v6348;

    // 0x1822a5ad4: sub r9, rdx
    r9 = v6356;

    // 0x1822a5ad7: add rcx, rdx
    rcx = v6382;

    // 0x1822a5ada: mov r15, qword ptr [rbp - 0x30]
    r15 = v5598;

    // 0x1822a5ae2: sub r9, rax
    r9 = v6390;

    // 0x1822a5ae5: add rcx, rax
    rcx = v6398;

    // 0x1822a5ae8: mov r12, qword ptr [rbp - 0x50]
    r12 = v5810;

    // 0x1822a5af0: add rcx, r9
    rcx = v6420;

    // 0x1822a5af3: mov r11, rsi
    r11 = v6220;

    // 0x1822a5afa: mov r10, qword ptr [rbp - 0x100]
    r10 = v3074;

    // 0x1822a5b01: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5633;

    // 0x1822a5b05: sub r10, rsi
    r10 = v6455;

    // 0x1822a5b08: mov rax, r10
    rax = v6459;

    // 0x1822a5b0b: imul rax, qword ptr [rbp - 0x28]
    rax = t152;

    // 0x1822a5b10: mov r9, qword ptr [rbp - 0x90]
    r9 = v3339;

    // 0x1822a5b17: sub r9, rsi
    r9 = v6473;

    // 0x1822a5b1a: sub r9, rax
    r9 = t153;

    // 0x1822a5b1d: imul r9, r13
    r9 = v6483;

    // 0x1822a5b21: add r9, rax
    r9 = t154;

    // 0x1822a5b24: sub r10, r9
    r10 = t155;

    // 0x1822a5b27: mov rcx, r10
    rcx = v6503;

    // 0x1822a5b2a: imul rcx, qword ptr [rbp - 0x18]
    rcx = t156;

    // 0x1822a5b2f: lea rdx, [r9 + rcx]
    rdx = t157;

    // 0x1822a5b33: neg rdx
    rdx = t158;

    // 0x1822a5b3b: lea rax, [r9 + rsi]
    rax = v6495;

    // 0x1822a5b3f: mov rbx, r9
    rbx = v6495;

    // 0x1822a5b42: lea r9, [rcx + rdx]
    r9 = v6513;

    // 0x1822a5b46: add rax, r9
    rax = t159;

    // 0x1822a5b49: sub r10, r9
    r10 = t160;

    // 0x1822a5b4c: sub rdi, rbx
    rdi = t161;

    // 0x1822a5b4f: sub rdi, rsi
    rdi = v6553;

    // 0x1822a5b52: sub rdi, rcx
    rdi = t162;

    // 0x1822a5b55: sub rdi, rdx
    rdi = v6569;

    // 0x1822a5b58: mov rcx, r10
    rcx = v6545;

    // 0x1822a5b5f: add rax, rcx
    rax = v6537;

    // 0x1822a5b62: sub rdi, rcx
    rdi = v6577;

    // 0x1822a5b65: sub r10, rcx
    r10 = v6545;

    // 0x1822a5b6c: add rax, rdi
    rax = v6591;

    // 0x1822a5b6f: mov rcx, r10
    rcx = v6607;

    // 0x1822a5b72: sub rcx, rdi
    rcx = v6627;

    // 0x1822a5b79: add rcx, rax
    rcx = v6619;

    // 0x1822a5b83: mov rsi, r11
    rsi = v6442;

    // 0x1822a5b90: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4517;

    // 0x1822a5b94: imul rax, rdx
    rax = t163;

    // 0x1822a5ba2: imul rcx, rdx
    rcx = t164;

    // 0x1822a5ba6: mov rbx, qword ptr [rbp - 0x118]
    rbx = v3087;

    // 0x1822a5bad: mov r14, qword ptr [rbp - 0x120]
    r14 = v2970;

    // 0x1822a5bb4: sub rbx, r14
    rbx = t165;

    // 0x1822a5bb7: imul rdx, rbx
    rdx = t166;

    // 0x1822a5bbb: lea rdi, [rdx + r14]
    rdi = t167;

    // 0x1822a5bbf: sub r8, rdi
    r8 = t168;

    // 0x1822a5bc2: imul r8, r13
    r8 = v6694;

    // 0x1822a5bc6: add rdi, r8
    rdi = t169;

    // 0x1822a5bc9: add r8, rdx
    r8 = t170;

    // 0x1822a5bcc: sub rbx, r8
    rbx = t171;

    // 0x1822a5bcf: neg r8
    r8 = t172;

    // 0x1822a5bd2: mov rdx, rbx
    rdx = v6722;

    // 0x1822a5bd5: imul rdx, qword ptr [rbp - 0x18]
    rdx = t173;

    // 0x1822a5bda: mov r9, r8
    r9 = v6730;

    // 0x1822a5bdd: sub r9, rdx
    r9 = t174;

    // 0x1822a5be0: mov r11, qword ptr [rbp - 0x20]
    r11 = v5054;

    // 0x1822a5be8: lea r10, [rdx + r9]
    r10 = v6740;

    // 0x1822a5bec: add rdi, r10
    rdi = t175;

    // 0x1822a5bef: sub rbx, r10
    rbx = t176;

    // 0x1822a5bf2: sub r8, r14
    r8 = t177;

    // 0x1822a5bf5: add r8, qword ptr [rbp - 0x80]
    r8 = t178;

    // 0x1822a5bf9: sub r8, rdx
    r8 = t179;

    // 0x1822a5bfc: sub r8, r9
    r8 = v6794;

    // 0x1822a5bff: mov rdx, rbx
    rdx = v6770;

    // 0x1822a5c02: mov r14, qword ptr [rbp - 0x10]
    r14 = v5223;

    // 0x1822a5c0a: add rdi, rdx
    rdi = v6762;

    // 0x1822a5c0d: sub r8, rdx
    r8 = v6802;

    // 0x1822a5c10: sub rbx, rdx
    rbx = v6770;

    // 0x1822a5c17: add rdi, r8
    rdi = v6818;

    // 0x1822a5c1a: sub rbx, r8
    rbx = v6834;

    // 0x1822a5c1d: mov r9, r12
    r9 = v6428;

    // 0x1822a5c24: add rbx, rdi
    rbx = v6846;

    // 0x1822a5c27: mov r12, rsi
    r12 = v6660;

    // 0x1822a5c31: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4075;

    // 0x1822a5c38: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4760;

    // 0x1822a5c3c: sub rdx, rsi
    rdx = t180;

    // 0x1822a5c49: add r8, rdx
    r8 = t181;

    // 0x1822a5c56: add rdx, rcx
    rdx = t182;

    // 0x1822a5c59: imul rdx, r13
    rdx = v6913;

    // 0x1822a5c5d: mov rbx, r11
    rbx = v6754;

    // 0x1822a5c60: mov r10, qword ptr [rbp - 0x40]
    r10 = v5990;

    // 0x1822a5c64: or r10, r11
    r10 = v6754;

    // 0x1822a5c67: or r10, r15
    r10 = v6406;

    // 0x1822a5c6a: mov r13, r15
    r13 = v6406;

    // 0x1822a5c6d: or r10, r9
    r10 = v6862;

    // 0x1822a5c70: mov r15, r9
    r15 = v6862;

    // 0x1822a5c73: mov r9, qword ptr [rbp - 0x18]
    r9 = v4689;

    // 0x1822a5c77: imul r8, r9
    r8 = t183;

    // 0x1822a5c7b: sub rcx, rdx
    rcx = t184;

    // 0x1822a5c88: add rdi, rcx
    rdi = t185;

    // 0x1822a5c8b: imul rdi, r9
    rdi = t186;

    // 0x1822a5c8f: mov r11, r14
    r11 = v6812;

    // 0x1822a5c92: or r9, r14
    r9 = v6954;

    // 0x1822a5c95: or r9, r10
    r9 = v6984;

    // 0x1822a5c98: imul r9, qword ptr [rbp - 0x108]
    r9 = t187;

    // 0x1822a5ca0: add r9, qword ptr [rbp - 0x98]
    r9 = t188;

    // 0x1822a5caf: add r8, rsi
    r8 = t189;

    // 0x1822a5cb2: mov r9, qword ptr [rbp - 0x60]
    r9 = v5254;

    // 0x1822a5cb6: sub r9, r8
    r9 = t190;

    // 0x1822a5cc3: add rsi, r9
    rsi = t191;

    // 0x1822a5cca: mov r9, qword ptr [rbp - 0x38]
    r9 = v5718;

    // 0x1822a5cce: sub r9, r8
    r9 = t192;

    // 0x1822a5cd1: sub r9, rsi
    r9 = v7055;

    // 0x1822a5cd4: mov r14, r9
    r14 = v7063;

    // 0x1822a5ce1: add r9, r14
    r9 = t193;

    // 0x1822a5ce4: add r8, qword ptr [rbp - 0xa0]
    r8 = t194;

    // 0x1822a5ceb: add r8, rsi
    r8 = v7083;

    // 0x1822a5cf8: add rsi, r8
    rsi = t195;

    // 0x1822a5cff: add rsi, r9
    rsi = v7101;

    // 0x1822a5d0a: sub rcx, rdi
    rcx = t196;

    // 0x1822a5d17: add rsi, rcx
    rsi = t197;

    // 0x1822a5d1e: sub rcx, rsi
    rcx = v7132;

    // 0x1822a5d2b: add r8, rcx
    r8 = t198;

    // 0x1822a5d32: sub rcx, r8
    rcx = v7154;

    // 0x1822a5d3f: add r9, rcx
    r9 = t199;

    // 0x1822a5d46: sub rcx, r9
    rcx = v7176;

    // 0x1822a5d53: add r10, rcx
    r10 = t200;

    // 0x1822a5d5a: add rax, qword ptr [rbp - 0x110]
    rax = t201;

    // 0x1822a5d61: add rax, rdx
    rax = t202;

    // 0x1822a5d64: add rax, rdi
    rax = t203;

    // 0x1822a5d67: add rax, rsi
    rax = v7236;

    // 0x1822a5d6a: add rax, r8
    rax = v7244;

    // 0x1822a5d6d: add rax, r9
    rax = v7252;

    // 0x1822a5d70: add rax, r10
    rax = v7260;

    // 0x1822a5d7d: add rcx, rax
    rcx = t204;

    // 0x1822a5d80: add rcx, qword ptr [rbp - 0x58]
    rcx = t205;

    // 0x1822a5d8b: pop rbp
    rbp = v2057;

    // 0x1822213bc: mov rsp, r12
    rsp = v6876;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v5951;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6121;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6201;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6434;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6641;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6868;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7002;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7374;

    // 0x18005c632: mov rsi, rdx
    rsi = v7328;

    // 0x18005c635: imul rsi, r11
    rsi = t206;

    // 0x18005c639: mov rax, rsi
    rax = v7440;

    // 0x18005c63c: shr rax, 0x20
    rax = t207;

    // 0x18005c640: mov rcx, rsi
    rcx = v7440;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t208;

    // 0x18005c647: shr rax, cl
    rax = t209;

    // 0x18005c64a: xor rax, rsi
    rax = t210;

    // 0x18005c64d: imul rax, r11
    rax = t211;

    // 0x18005c651: xor rax, rdx
    rax = t212;

    // 0x18005c65e: imul rdx, rax
    rdx = t213;

    // 0x18005c66c: xor rcx, rdx
    rcx = t214;

    // 0x18005c67e: imul rax, rdx
    rax = t215;

    // 0x18005c68c: xor rsi, rax
    rsi = t216;

    // 0x18005c68f: mov r11, rcx
    r11 = v7495;

    // 0x18005c697: mov rax, r11
    rax = v7525;

    // 0x18005c69a: mul r10
    rax = t217;
    rdx = t218;

    // 0x18005c69d: div r8
    rax = t219;
    rdx = t220;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t228;
    *(uint8_t*)0x7fff001fee6e = t229;
    *(uint8_t*)0x7fff001fee6d = t230;
    *(uint8_t*)0x7fff001fee6c = t231;
    *(uint8_t*)0x7fff001fee6b = t232;
    *(uint8_t*)0x7fff001fee6a = t233;
    *(uint8_t*)0x7fff001fee69 = t234;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t242;
    *(uint8_t*)0x7fff001fee7e = t243;
    *(uint8_t*)0x7fff001fee7d = t244;
    *(uint8_t*)0x7fff001fee7c = t245;
    *(uint8_t*)0x7fff001fee7b = t246;
    *(uint8_t*)0x7fff001fee7a = t247;
    *(uint8_t*)0x7fff001fee79 = t248;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t249;
    *(uint8_t*)0x7fff001fee96 = t250;
    *(uint8_t*)0x7fff001fee95 = t251;
    *(uint8_t*)0x7fff001fee94 = t252;
    *(uint8_t*)0x7fff001fee93 = t253;
    *(uint8_t*)0x7fff001fee92 = t254;
    *(uint8_t*)0x7fff001fee91 = t255;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t256;
    *(uint8_t*)0x7fff001feeae = t257;
    *(uint8_t*)0x7fff001feead = t258;
    *(uint8_t*)0x7fff001feeac = t259;
    *(uint8_t*)0x7fff001feeab = t260;
    *(uint8_t*)0x7fff001feeaa = t261;
    *(uint8_t*)0x7fff001feea9 = t262;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t263;
    *(uint8_t*)0x7fff001fef1e = t264;
    *(uint8_t*)0x7fff001fef1d = t265;
    *(uint8_t*)0x7fff001fef1c = t266;
    *(uint8_t*)0x7fff001fef1b = t267;
    *(uint8_t*)0x7fff001fef1a = t268;
    *(uint8_t*)0x7fff001fef19 = t269;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t270;
    *(uint8_t*)0x7fff001fef5e = t271;
    *(uint8_t*)0x7fff001fef5d = t272;
    *(uint8_t*)0x7fff001fef5c = t273;
    *(uint8_t*)0x7fff001fef5b = t274;
    *(uint8_t*)0x7fff001fef5a = t275;
    *(uint8_t*)0x7fff001fef59 = t276;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t277;
    *(uint8_t*)0x7fff001fef76 = t278;
    *(uint8_t*)0x7fff001fef75 = t279;
    *(uint8_t*)0x7fff001fef74 = t280;
    *(uint8_t*)0x7fff001fef73 = t281;
    *(uint8_t*)0x7fff001fef72 = t282;
    *(uint8_t*)0x7fff001fef71 = t283;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t284;
    *(uint8_t*)0x7fff001fefa6 = t285;
    *(uint8_t*)0x7fff001fefa5 = t286;
    *(uint8_t*)0x7fff001fefa4 = t287;
    *(uint8_t*)0x7fff001fefa3 = t288;
    *(uint8_t*)0x7fff001fefa2 = t289;
    *(uint8_t*)0x7fff001fefa1 = t290;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t291;
    *(uint8_t*)0x7fff001fefae = t292;
    *(uint8_t*)0x7fff001fefad = t293;
    *(uint8_t*)0x7fff001fefac = t294;
    *(uint8_t*)0x7fff001fefab = t295;
    *(uint8_t*)0x7fff001fefaa = t296;
    *(uint8_t*)0x7fff001fefa9 = t297;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221a991: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18228eefd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18228ef0e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822a4f06: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822a4f15: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x66;
    *(uint8_t*)0x7fff001fed96 = 0x41;
    *(uint8_t*)0x7fff001fed95 = 0x2;
    *(uint8_t*)0x7fff001fed94 = 0xb0;
    *(uint8_t*)0x7fff001fed93 = 0x9d;
    *(uint8_t*)0x7fff001fed92 = 0xa8;
    *(uint8_t*)0x7fff001fed91 = 0x91;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1822a4f21: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t298;
    *(uint8_t*)0x7fff001fedf6 = t299;
    *(uint8_t*)0x7fff001fedf5 = t300;
    *(uint8_t*)0x7fff001fedf4 = t301;
    *(uint8_t*)0x7fff001fedf3 = t302;
    *(uint8_t*)0x7fff001fedf2 = t303;
    *(uint8_t*)0x7fff001fedf1 = t304;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1822a4f2a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2818;

    // 0x1822a4f4b: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t305;
    *(uint8_t*)0x7fff001fed56 = t306;
    *(uint8_t*)0x7fff001fed55 = t307;
    *(uint8_t*)0x7fff001fed54 = t308;
    *(uint8_t*)0x7fff001fed53 = t309;
    *(uint8_t*)0x7fff001fed52 = t310;
    *(uint8_t*)0x7fff001fed51 = t311;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x1822a4f5c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb12a8abbc006225f;

    // 0x1822a4f5f: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1822a4f6f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xb12a8abbc0062260;

    // 0x1822a4f86: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x43b2a9606ecbd28c;

    // 0x1822a4f99: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x43b2a9606ecbd28b;

    // 0x1822a4fa0: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2931;

    // 0x1822a4fb4: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2833;

    // 0x1822a4fbf: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t312;
    *(uint8_t*)0x7fff001fed16 = t313;
    *(uint8_t*)0x7fff001fed15 = t314;
    *(uint8_t*)0x7fff001fed14 = t315;
    *(uint8_t*)0x7fff001fed13 = t316;
    *(uint8_t*)0x7fff001fed12 = t317;
    *(uint8_t*)0x7fff001fed11 = t318;
    *(uint64_t*)0x7fff001fed10 = v2970;

    // 0x1822a4fca: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t319;
    *(uint8_t*)0x7fff001fed5e = t320;
    *(uint8_t*)0x7fff001fed5d = t321;
    *(uint8_t*)0x7fff001fed5c = t322;
    *(uint8_t*)0x7fff001fed5b = t323;
    *(uint8_t*)0x7fff001fed5a = t324;
    *(uint8_t*)0x7fff001fed59 = t325;
    *(uint64_t*)0x7fff001fed58 = v2983;

    // 0x1822a4fd5: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t326;
    *(uint8_t*)0x7fff001fedfe = t327;
    *(uint8_t*)0x7fff001fedfd = t328;
    *(uint8_t*)0x7fff001fedfc = t329;
    *(uint8_t*)0x7fff001fedfb = t330;
    *(uint8_t*)0x7fff001fedfa = t331;
    *(uint8_t*)0x7fff001fedf9 = t332;
    *(uint64_t*)0x7fff001fedf8 = v2996;

    // 0x1822a4fdd: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t333;
    *(uint8_t*)0x7fff001fed3e = t334;
    *(uint8_t*)0x7fff001fed3d = t335;
    *(uint8_t*)0x7fff001fed3c = t336;
    *(uint8_t*)0x7fff001fed3b = t337;
    *(uint8_t*)0x7fff001fed3a = t338;
    *(uint8_t*)0x7fff001fed39 = t339;
    *(uint64_t*)0x7fff001fed38 = v3009;

    // 0x1822a4feb: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t340;
    *(uint8_t*)0x7fff001fedae = t341;
    *(uint8_t*)0x7fff001fedad = t342;
    *(uint8_t*)0x7fff001fedac = t343;
    *(uint8_t*)0x7fff001fedab = t344;
    *(uint8_t*)0x7fff001fedaa = t345;
    *(uint8_t*)0x7fff001feda9 = t346;
    *(uint64_t*)0x7fff001feda8 = v3022;

    // 0x1822a4ff9: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t347;
    *(uint8_t*)0x7fff001fed46 = t348;
    *(uint8_t*)0x7fff001fed45 = t349;
    *(uint8_t*)0x7fff001fed44 = t350;
    *(uint8_t*)0x7fff001fed43 = t351;
    *(uint8_t*)0x7fff001fed42 = t352;
    *(uint8_t*)0x7fff001fed41 = t353;
    *(uint64_t*)0x7fff001fed40 = v3035;

    // 0x1822a5007: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t354;
    *(uint8_t*)0x7fff001fedb6 = t355;
    *(uint8_t*)0x7fff001fedb5 = t356;
    *(uint8_t*)0x7fff001fedb4 = t357;
    *(uint8_t*)0x7fff001fedb3 = t358;
    *(uint8_t*)0x7fff001fedb2 = t359;
    *(uint8_t*)0x7fff001fedb1 = t360;
    *(uint64_t*)0x7fff001fedb0 = v3048;

    // 0x1822a5012: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v3061;

    // 0x1822a5020: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t361;
    *(uint8_t*)0x7fff001fed36 = t362;
    *(uint8_t*)0x7fff001fed35 = t363;
    *(uint8_t*)0x7fff001fed34 = t364;
    *(uint8_t*)0x7fff001fed33 = t365;
    *(uint8_t*)0x7fff001fed32 = t366;
    *(uint8_t*)0x7fff001fed31 = t367;
    *(uint64_t*)0x7fff001fed30 = v3074;

    // 0x1822a502e: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t368;
    *(uint8_t*)0x7fff001fed1e = t369;
    *(uint8_t*)0x7fff001fed1d = t370;
    *(uint8_t*)0x7fff001fed1c = t371;
    *(uint8_t*)0x7fff001fed1b = t372;
    *(uint8_t*)0x7fff001fed1a = t373;
    *(uint8_t*)0x7fff001fed19 = t374;
    *(uint64_t*)0x7fff001fed18 = v3087;

    // 0x1822a503c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3100;

    // 0x1822a5066: cmp r9, r8
    *(bytes<0>*)<sym> = v3130;

    // 0x1822a509a: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3c;
    *(uint64_t*)0x18 = v3193;

    // 0x1822a50b8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3237;

    // 0x1822a50ef: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3309;

    // 0x1822a510d: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x23;
    *(uint8_t*)0x7fff001feda2 = 0x75;
    *(uint8_t*)0x7fff001feda1 = 0x16;
    *(uint64_t*)0x7fff001feda0 = v3339;

    // 0x1822a5142: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2912;

    // 0x1822a5170: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3454;

    // 0x1822a517b: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2953;

    // 0x1822a5189: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x9d1d46ac88d53611;

    // 0x1822a518c: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1822a519c: cmp r12, rbx
    *(bytes<0>*)<sym> = 0x9d1d46ac88d53612;

    // 0x1822a51c6: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xbd;
    *(uint64_t*)0x7fff001fed20 = v3267;

    // 0x1822a51d7: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3517;

    // 0x1822a5206: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = t375;
    *(uint8_t*)0x7fff001fed2e = t376;
    *(uint8_t*)0x7fff001fed2d = t377;
    *(uint8_t*)0x7fff001fed2c = t378;
    *(uint8_t*)0x7fff001fed2b = t379;
    *(uint8_t*)0x7fff001fed2a = t380;
    *(uint8_t*)0x7fff001fed29 = t381;
    *(uint64_t*)0x7fff001fed28 = v3635;

    // 0x1822a521a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t382;
    *(uint8_t*)0x7fff001fed9e = t383;
    *(uint8_t*)0x7fff001fed9d = t384;
    *(uint8_t*)0x7fff001fed9c = t385;
    *(uint8_t*)0x7fff001fed9b = t386;
    *(uint8_t*)0x7fff001fed9a = t387;
    *(uint8_t*)0x7fff001fed99 = t388;
    *(uint64_t*)0x7fff001fed98 = v3656;

    // 0x1822a527f: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3791;

    // 0x1822a5291: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3822;

    // 0x1822a52e9: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t389;
    *(uint8_t*)0x7fff001fed7e = t390;
    *(uint8_t*)0x7fff001fed7d = t391;
    *(uint8_t*)0x7fff001fed7c = t392;
    *(uint8_t*)0x7fff001fed7b = t393;
    *(uint8_t*)0x7fff001fed7a = t394;
    *(uint8_t*)0x7fff001fed79 = t395;
    *(uint64_t*)0x7fff001fed78 = v3922;

    // 0x1822a5359: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t396;
    *(uint8_t*)0x7fff001fedd6 = t397;
    *(uint8_t*)0x7fff001fedd5 = t398;
    *(uint8_t*)0x7fff001fedd4 = t399;
    *(uint8_t*)0x7fff001fedd3 = t400;
    *(uint8_t*)0x7fff001fedd2 = t401;
    *(uint8_t*)0x7fff001fedd1 = t402;
    *(uint64_t*)0x7fff001fedd0 = v4056;

    // 0x1822a5360: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t403;
    *(uint8_t*)0x7fff001fed4e = t404;
    *(uint8_t*)0x7fff001fed4d = t405;
    *(uint8_t*)0x7fff001fed4c = t406;
    *(uint8_t*)0x7fff001fed4b = t407;
    *(uint8_t*)0x7fff001fed4a = t408;
    *(uint8_t*)0x7fff001fed49 = t409;
    *(uint64_t*)0x7fff001fed48 = v4075;

    // 0x1822a5384: cmp r13, rax
    *(bytes<0>*)<sym> = t410;

    // 0x1822a53bc: mov qword ptr [r9 + rcx], rdi
    *(uint8_t*)0x7 = 0x2f;
    *(uint8_t*)0x6 = 0x83;
    *(uint8_t*)0x5 = 0xf2;
    *(uint8_t*)0x4 = 0x3f;
    *(uint8_t*)0x3 = 0x81;
    *(uint8_t*)0x2 = 0x85;
    *(uint8_t*)0x1 = 0x10;
    *(uint64_t*)0x0 = v4171;

    // 0x1822a53d6: cmp r13, rax
    *(bytes<0>*)<sym> = t411;

    // 0x1822a53dc: mov edi, ecx
    *(bytes<0>*)<sym> = t412;

    // 0x1822a5403: and edi, r10d
    *(bytes<0>*)<sym> = t413;

    // 0x1822a5409: mov dword ptr [rbp - 0x70], edi
    *(uint8_t*)0x7fff001fedc3 = t414;
    *(uint8_t*)0x7fff001fedc2 = t415;
    *(uint8_t*)0x7fff001fedc1 = t416;
    *(uint8_t*)0x7fff001fedc0 = t417;
    *(uint32_t*)0x7fff001fedc0 = v4266;

    // 0x1822a5422: cmp r9, rax
    *(bytes<0>*)<sym> = t418;

    // 0x1822a5428: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = t419;
    *(uint32_t*)0x7fff001fedc4 = t420;

    // 0x1822a54d5: and ecx, ebx
    *(bytes<0>*)<sym> = t421;

    // 0x1822a54d7: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t422;
    *(uint8_t*)0x7fff001fee0e = t423;
    *(uint8_t*)0x7fff001fee0d = t424;
    *(uint8_t*)0x7fff001fee0c = t425;
    *(uint8_t*)0x7fff001fee0b = t426;
    *(uint8_t*)0x7fff001fee0a = t427;
    *(uint8_t*)0x7fff001fee09 = t428;
    *(uint64_t*)0x7fff001fee08 = v4517;

    // 0x1822a54f8: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4560;

    // 0x1822a5547: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x1821d3ca7 = 0x0;
    *(uint8_t*)0x1821d3ca6 = 0x0;
    *(uint8_t*)0x1821d3ca5 = 0x0;
    *(uint8_t*)0x1821d3ca4 = 0x0;
    *(uint8_t*)0x1821d3ca3 = 0x23;
    *(uint8_t*)0x1821d3ca2 = 0x75;
    *(uint8_t*)0x1821d3ca1 = 0x16;
    *(uint64_t*)0x1821d3ca0 = v4630;

    // 0x1822a5562: cmp r10, rax
    *(bytes<0>*)<sym> = t429;

    // 0x1822a556d: movzx eax, r9b
    *(bytes<0>*)<sym> = t430;
    *(bytes<0>*)<sym> = t431;

    // 0x1822a5571: and ecx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x1822a5576: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t433;
    *(uint8_t*)0x7fff001fee1e = t434;
    *(uint8_t*)0x7fff001fee1d = t435;
    *(uint8_t*)0x7fff001fee1c = t436;
    *(uint8_t*)0x7fff001fee1b = t437;
    *(uint8_t*)0x7fff001fee1a = t438;
    *(uint8_t*)0x7fff001fee19 = t439;
    *(uint64_t*)0x7fff001fee18 = v4689;

    // 0x1822a55a9: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t440;
    *(uint8_t*)0x7fff001fedce = t441;
    *(uint8_t*)0x7fff001fedcd = t442;
    *(uint8_t*)0x7fff001fedcc = t443;
    *(uint8_t*)0x7fff001fedcb = t444;
    *(uint8_t*)0x7fff001fedca = t445;
    *(uint8_t*)0x7fff001fedc9 = t446;
    *(uint64_t*)0x7fff001fedc8 = v4760;

    // 0x1822a567b: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0xa6;

    // 0x1822a5684: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x86;
    *(uint8_t*)0x7fff001fed8e = 0x61;
    *(uint8_t*)0x7fff001fed8d = 0x27;
    *(uint8_t*)0x7fff001fed8c = 0x3b;
    *(uint8_t*)0x7fff001fed8b = 0x96;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0x3c;
    *(uint64_t*)0x7fff001fed88 = v2835;

    // 0x1822a56a2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5054;

    // 0x1822a56e4: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x1821d3caf = t447;
    *(uint8_t*)0x1821d3cae = t448;
    *(uint8_t*)0x1821d3cad = t449;
    *(uint8_t*)0x1821d3cac = t450;
    *(uint8_t*)0x1821d3cab = t451;
    *(uint8_t*)0x1821d3caa = t452;
    *(uint8_t*)0x1821d3ca9 = t453;
    *(uint64_t*)0x1821d3ca8 = v5122;

    // 0x1822a5701: cmp r8, rax
    *(bytes<0>*)<sym> = 0x875e8000b6e0a606;

    // 0x1822a5739: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5223;

    // 0x1822a5747: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x5f;
    *(uint8_t*)0x7fff001fedd6 = 0xd1;
    *(uint8_t*)0x7fff001fedd5 = 0x8f;
    *(uint8_t*)0x7fff001fedd4 = 0x5e;
    *(uint8_t*)0x7fff001fedd3 = 0xee;
    *(uint8_t*)0x7fff001fedd2 = 0x8d;
    *(uint8_t*)0x7fff001fedd1 = 0xec;
    *(uint64_t*)0x7fff001fedd0 = v5254;

    // 0x1822a5871: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5598;

    // 0x1822a5891: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5633;

    // 0x1822a58ec: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xfd;
    *(uint8_t*)0x7fff001fedfe = 0xfe;
    *(uint8_t*)0x7fff001fedfd = 0x66;
    *(uint8_t*)0x7fff001fedfc = 0x61;
    *(uint8_t*)0x7fff001fedfb = 0xe8;
    *(uint8_t*)0x7fff001fedfa = 0x65;
    *(uint8_t*)0x7fff001fedf9 = 0xec;
    *(uint64_t*)0x7fff001fedf8 = v5718;

    // 0x1822a5930: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t454;
    *(uint8_t*)0x7fff001fedde = t455;
    *(uint8_t*)0x7fff001feddd = t456;
    *(uint8_t*)0x7fff001feddc = t457;
    *(uint8_t*)0x7fff001feddb = t458;
    *(uint8_t*)0x7fff001fedda = t459;
    *(uint8_t*)0x7fff001fedd9 = t460;
    *(uint64_t*)0x7fff001fedd8 = v5812;

    // 0x1822a5980: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = t461;
    *(uint8_t*)0x7fff001fee46 = t462;
    *(uint8_t*)0x7fff001fee45 = t463;
    *(uint8_t*)0x7fff001fee44 = t464;
    *(uint8_t*)0x7fff001fee43 = t465;
    *(uint8_t*)0x7fff001fee42 = t466;
    *(uint8_t*)0x7fff001fee41 = t467;
    *(uint64_t*)0x7fff001fee40 = v5820;

    // 0x1822a5999: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5810;

    // 0x1822a59a4: mov qword ptr [r9 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t468;
    *(uint8_t*)0x7fff001fee4e = t469;
    *(uint8_t*)0x7fff001fee4d = t470;
    *(uint8_t*)0x7fff001fee4c = t471;
    *(uint8_t*)0x7fff001fee4b = t472;
    *(uint8_t*)0x7fff001fee4a = t473;
    *(uint8_t*)0x7fff001fee49 = t474;
    *(uint64_t*)0x7fff001fee48 = v5951;

    // 0x1822a59bf: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5990;

    // 0x1822a59c3: mov esi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t420;

    // 0x1822a59d6: and edx, esi
    *(bytes<0>*)<sym> = t475;

    // 0x1822a5a16: mov qword ptr [r11 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t476;
    *(uint8_t*)0x7fff001fee76 = t477;
    *(uint8_t*)0x7fff001fee75 = t478;
    *(uint8_t*)0x7fff001fee74 = t479;
    *(uint8_t*)0x7fff001fee73 = t480;
    *(uint8_t*)0x7fff001fee72 = t481;
    *(uint8_t*)0x7fff001fee71 = t482;
    *(uint64_t*)0x7fff001fee70 = v6121;

    // 0x1822a5a5b: mov qword ptr [r11 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t483;
    *(uint8_t*)0x7fff001fee96 = t484;
    *(uint8_t*)0x7fff001fee95 = t485;
    *(uint8_t*)0x7fff001fee94 = t486;
    *(uint8_t*)0x7fff001fee93 = t487;
    *(uint8_t*)0x7fff001fee92 = t488;
    *(uint8_t*)0x7fff001fee91 = t489;
    *(uint64_t*)0x7fff001fee90 = v6201;

    // 0x1822a5af6: mov qword ptr [rsi + 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = t490;
    *(uint8_t*)0x7fff001feeae = t491;
    *(uint8_t*)0x7fff001feead = t492;
    *(uint8_t*)0x7fff001feeac = t493;
    *(uint8_t*)0x7fff001feeab = t494;
    *(uint8_t*)0x7fff001feeaa = t495;
    *(uint8_t*)0x7fff001feea9 = t496;
    *(uint64_t*)0x7fff001feea8 = v6434;

    // 0x1822a5b7c: mov qword ptr [r11 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t497;
    *(uint8_t*)0x7fff001fefa6 = t498;
    *(uint8_t*)0x7fff001fefa5 = t499;
    *(uint8_t*)0x7fff001fefa4 = t500;
    *(uint8_t*)0x7fff001fefa3 = t501;
    *(uint8_t*)0x7fff001fefa2 = t502;
    *(uint8_t*)0x7fff001fefa1 = t503;
    *(uint64_t*)0x7fff001fefa0 = v6641;

    // 0x1822a5c2a: mov qword ptr [rsi + 0x168], rbx
    *(uint8_t*)0x7fff001fefaf = t504;
    *(uint8_t*)0x7fff001fefae = t505;
    *(uint8_t*)0x7fff001fefad = t506;
    *(uint8_t*)0x7fff001fefac = t507;
    *(uint8_t*)0x7fff001fefab = t508;
    *(uint8_t*)0x7fff001fefaa = t509;
    *(uint8_t*)0x7fff001fefa9 = t510;
    *(uint64_t*)0x7fff001fefa8 = v6868;

    // 0x1822a5ca7: mov qword ptr [r12 + 0x188], r9
    *(uint8_t*)0x7fff001fefcf = t511;
    *(uint8_t*)0x7fff001fefce = t512;
    *(uint8_t*)0x7fff001fefcd = t513;
    *(uint8_t*)0x7fff001fefcc = t514;
    *(uint8_t*)0x7fff001fefcb = t515;
    *(uint8_t*)0x7fff001fefca = t516;
    *(uint8_t*)0x7fff001fefc9 = t517;
    *(uint64_t*)0x7fff001fefc8 = v7002;

    // 0x1822a5d02: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t518;
    *(uint8_t*)0x7fff001fefde = t519;
    *(uint8_t*)0x7fff001fefdd = t520;
    *(uint8_t*)0x7fff001fefdc = t521;
    *(uint8_t*)0x7fff001fefdb = t522;
    *(uint8_t*)0x7fff001fefda = t523;
    *(uint8_t*)0x7fff001fefd9 = t524;
    *(uint64_t*)0x7fff001fefd8 = v7113;

    // 0x1822213bf: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x13;
    *(uint64_t*)0x7fff001fee38 = 0x1822213c4;

    // 0x1822213cc: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x13;
    *(uint64_t*)0x7fff001feff8 = 0x1822213d1;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t525;
    *(uint8_t*)0x7fff001feff6 = t526;
    *(uint8_t*)0x7fff001feff5 = t527;
    *(uint8_t*)0x7fff001feff4 = t528;
    *(uint8_t*)0x7fff001feff3 = t529;
    *(uint8_t*)0x7fff001feff2 = t530;
    *(uint8_t*)0x7fff001feff1 = t531;
    *(uint64_t*)0x7fff001feff0 = v7364;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t532;
    *(uint8_t*)0x7fff001fefee = t533;
    *(uint8_t*)0x7fff001fefed = t534;
    *(uint8_t*)0x7fff001fefec = t535;
    *(uint8_t*)0x7fff001fefeb = t536;
    *(uint8_t*)0x7fff001fefea = t537;
    *(uint8_t*)0x7fff001fefe9 = t538;
    *(uint64_t*)0x7fff001fefe8 = v7354;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t539;
    *(uint8_t*)0x7fff001fefe6 = t540;
    *(uint8_t*)0x7fff001fefe5 = t541;
    *(uint8_t*)0x7fff001fefe4 = t542;
    *(uint8_t*)0x7fff001fefe3 = t543;
    *(uint8_t*)0x7fff001fefe2 = t544;
    *(uint8_t*)0x7fff001fefe1 = t545;
    *(uint64_t*)0x7fff001fefe0 = v7320;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7376;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t546;
```
