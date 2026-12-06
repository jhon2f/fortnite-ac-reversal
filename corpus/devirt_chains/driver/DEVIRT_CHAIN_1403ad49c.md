# Devirtualized pseudocode — chain driver_1403ad49c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ad49c` |
| seed | `0x6b2cff2d0c87a6a0` |
| insns_emulated | `1100` |
| expected_insns | `7536` |
| halt_reason | `cpu_fault=3 (disasm='wrmsr' va=0x1403b28b4)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1403b28b4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 972 |
| raw mem_writes | 1177 |
| stmts after lifting | 2149 |
| constant-only writes before fold | 1267 |
| constant-only writes after fold  | 1267 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 671 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x570
   rdx = 0x0
   r12 = 0x7fff001fee40
   r13 = 0x7fff001fee40
   rsp = 0x7fff001fee38
   rip = 0x1403b28b4
```

## CSE common sub-expressions

```
    t1 = (v2866 - v2805)
    t2 = (v2868 - v2859)
    t3 = (v2897 + v2889)
    t4 = (v2907 + v2859)
    t5 = (v2986 - v2993)
    t6 = (v3009 + v3001)
    t7 = (v3060 - v2993)
    t8 = (v3083 + v3075)
    t9 = (v2993 + v2876)
   t10 = (v4245 ^ v4243)
   t11 = (v4247 * v4243)
   t12 = (v4258 >> 0x3c)
   t13 = (v4267 >> 0x20)
   t14 = (v4269 >> (zext<64>(extract<7:0>(v4260)) & 0x3f))
   t15 = (v4285 ^ v4283)
   t16 = (v4289 * v4283)
   t17 = (v4300 >> 0x3c)
   t18 = (v4309 >> 0x20)
   t19 = (v4311 >> (zext<64>(extract<7:0>(v4302)) & 0x3f))
   t20 = (v4276 ^ v4254)
   t21 = (v4325 * v4243)
   t22 = (v4318 ^ v4296)
   t23 = (v4336 * v4283)
   t24 = (v4332 ^ v4343)
   t25 = concat(0x0, ((v4407 == 1) ? 0x1 : 0x0))
   t26 = (v4413 ^ v4411)
   t27 = (v4415 * v4411)
   t28 = (v4426 >> 0x3c)
   t29 = (v4435 >> 0x20)
   t30 = (v4437 >> (zext<64>(extract<7:0>(v4428)) & 0x3f))
   t31 = (v4444 ^ v4422)
   t32 = (v4451 * v4411)
   t33 = (v4458 ^ v4343)
   t34 = concat(0x0, ((v4491 == 1) ? 0x1 : 0x0))
   t35 = (v4670 ^ v4657)
   t36 = (v4672 * v4657)
   t37 = (v4683 >> 0x3c)
   t38 = (v4692 >> 0x20)
   t39 = (v4694 >> (zext<64>(extract<7:0>(v4685)) & 0x3f))
   t40 = (v4701 ^ v4679)
   t41 = (v4723 * v4657)
   t42 = (v4730 ^ v4343)
   t43 = concat(0x0, ((v4749 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v4755)
   t45 = (v4287 ^ v4783)
   t46 = (v4785 * v4783)
   t47 = (v4796 >> 0x3c)
   t48 = (v4805 >> 0x20)
   t49 = (v4807 >> (zext<64>(extract<7:0>(v4798)) & 0x3f))
   t50 = (v4814 ^ v4792)
   t51 = (v4821 * v4783)
   t52 = (v4828 ^ v4343)
   t53 = (v4832 - v4233)
   t54 = (v4868 * v4543)
   t55 = (v4881 ^ v4879)
   t56 = (v4883 * v4879)
   t57 = (v4894 >> 0x3c)
   t58 = (v4903 >> 0x20)
   t59 = (v4905 >> (zext<64>(extract<7:0>(v4896)) & 0x3f))
   t60 = (v4919 + v4858)
   t61 = (v4912 ^ v4890)
   t62 = (v4929 * v4879)
   t63 = (v4942 ^ v4940)
   t64 = (v4944 * v4940)
   t65 = (v4955 >> 0x3c)
   t66 = (v4964 >> 0x20)
   t67 = (v4966 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
   t68 = (v4973 ^ v4951)
   t69 = (v4980 * v4940)
   t70 = (v4936 ^ v4987)
   t71 = (v5000 ^ v4998)
   t72 = (v5002 * v4998)
   t73 = (v5013 >> 0x3c)
   t74 = (v5022 >> 0x20)
   t75 = (v5024 >> (zext<64>(extract<7:0>(v5015)) & 0x3f))
   t76 = (v5038 ^ v4991)
   t77 = (v5031 ^ v5009)
   t78 = (v5047 * v4998)
   t79 = (v5054 ^ v4987)
   t80 = (v5065 ^ v5058)
   t81 = (v5067 | v5040)
   t82 = (v5083 ^ v5081)
   t83 = (v5085 * v5081)
   t84 = (v5096 >> 0x3c)
   t85 = (v5105 >> 0x20)
   t86 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t87 = (v5114 ^ v5092)
   t88 = (v5121 * v5081)
   t89 = (v5128 ^ v4987)
   t90 = (v5139 ^ v5132)
   t91 = (v5141 | v5074)
   t92 = concat(0x0, ((v5207 == 1) ? 0x1 : 0x0))
   t93 = (v4875 ^ v5220)
   t94 = (v5222 * v5220)
   t95 = (v5233 >> 0x3c)
   t96 = (v5242 >> 0x20)
   t97 = (v5244 >> (zext<64>(extract<7:0>(v5235)) & 0x3f))
   t98 = (v5251 ^ v5229)
   t99 = (v5258 * v5220)
  t100 = (v5265 ^ v4987)
  t101 = (v5269 - v4233)
  t102 = (v5319 + v5311)
  t103 = (v5378 * v5380)
  t104 = (v5386 * v5380)
  t105 = (v5382 - v5428)
  t106 = (v5392 - v5450)
  t107 = (v5388 - v5428)
  t108 = (v5486 + v5493)
  t109 = (v5497 - v5428)
  t110 = (v5529 + v5553)
  t111 = (v5610 * v5612)
  t112 = (v5626 * v5624)
  t113 = (v5628 + v5614)
  t114 = (v5620 * v5608)
  t115 = (v5644 * v5612)
  t116 = (v5646 + v5640)
  t117 = (v5678 * v5612)
  t118 = (v5680 + v5493)
  t119 = (v5693 + v5686)
  t120 = (v5709 * v5612)
  t121 = (v5711 + v5670)
  t122 = (v5701 + v5670)
  t123 = (v5745 + v5737)
  t124 = (v5755 * v5624)
  t125 = (v5757 + v5670)
  t126 = (v5915 * v5917)
  t127 = (v5946 - v5493)
  t128 = (v5948 - v5486)
  t129 = (v5966 + v5964)
  t130 = (v5495 + v6003)
  t131 = (v6005 + v5999)
  t132 = (v6032 * v6034)
  t133 = (v6062 * v6034)
  t134 = (v6138 + v6054)
  t135 = -(v6322)
  t136 = (v6400 * v6402)
  t137 = (v6412 * v6408)
  t138 = (v6414 + v6404)
  t139 = (v6426 * v6402)
  t140 = (v6408 * v6398)
  t141 = (v6432 + v6428)
  t142 = (v6560 * v6540)
  t143 = (v6747 * v6749)
  t144 = (v6749 - v6731)
  t145 = (v6731 + v6763)
  t146 = (v6751 - v6778)
  t147 = (v7291 - v6778)
  t148 = (v7313 + v7306)
  t149 = (v6755 - v7339)
  t150 = (v7476 + v4832)
  t151 = (v7494 + v5269)
  t152 = zext<?>(v7564)
  t153 = zext<?>(v7575)
  t154 = (v7484 >> 0x20)
  t155 = zext<?>(v7724)
  t156 = (v7502 >> 0x20)
  t157 = zext<?>(v7740)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<63:56>(v2805)
  t243 = extract<55:48>(v2805)
  t244 = extract<47:40>(v2805)
  t245 = extract<39:32>(v2805)
  t246 = extract<31:24>(v2805)
  t247 = extract<23:16>(v2805)
  t248 = extract<15:8>(v2805)
  t249 = (v4385 - v4392)
  t250 = (v4469 - v4476)
  t251 = extract<63:56>(v4517)
  t252 = extract<55:48>(v4517)
  t253 = extract<47:40>(v4517)
  t254 = extract<39:32>(v4517)
  t255 = extract<31:24>(v4517)
  t256 = extract<23:16>(v4517)
  t257 = extract<15:8>(v4517)
  t258 = extract<63:56>(v4530)
  t259 = extract<55:48>(v4530)
  t260 = extract<47:40>(v4530)
  t261 = extract<39:32>(v4530)
  t262 = extract<31:24>(v4530)
  t263 = extract<23:16>(v4530)
  t264 = extract<15:8>(v4530)
  t265 = extract<63:56>(v4543)
  t266 = extract<55:48>(v4543)
  t267 = extract<47:40>(v4543)
  t268 = extract<39:32>(v4543)
  t269 = extract<31:24>(v4543)
  t270 = extract<23:16>(v4543)
  t271 = extract<15:8>(v4543)
  t272 = extract<63:56>(v4556)
  t273 = extract<55:48>(v4556)
  t274 = extract<47:40>(v4556)
  t275 = extract<39:32>(v4556)
  t276 = extract<31:24>(v4556)
  t277 = extract<23:16>(v4556)
  t278 = extract<15:8>(v4556)
  t279 = extract<63:56>(v4569)
  t280 = extract<55:48>(v4569)
  t281 = extract<47:40>(v4569)
  t282 = extract<39:32>(v4569)
  t283 = extract<31:24>(v4569)
  t284 = extract<23:16>(v4569)
  t285 = extract<15:8>(v4569)
  t286 = extract<63:56>(v4582)
  t287 = extract<55:48>(v4582)
  t288 = extract<47:40>(v4582)
  t289 = extract<39:32>(v4582)
  t290 = extract<31:24>(v4582)
  t291 = extract<23:16>(v4582)
  t292 = extract<15:8>(v4582)
  t293 = extract<63:56>(v4608)
  t294 = extract<55:48>(v4608)
  t295 = extract<47:40>(v4608)
  t296 = extract<39:32>(v4608)
  t297 = extract<31:24>(v4608)
  t298 = extract<23:16>(v4608)
  t299 = extract<15:8>(v4608)
  t300 = extract<63:56>(v4621)
  t301 = extract<55:48>(v4621)
  t302 = extract<47:40>(v4621)
  t303 = extract<39:32>(v4621)
  t304 = extract<31:24>(v4621)
  t305 = extract<23:16>(v4621)
  t306 = extract<15:8>(v4621)
  t307 = extract<63:56>(v4287)
  t308 = extract<55:48>(v4287)
  t309 = extract<47:40>(v4287)
  t310 = extract<39:32>(v4287)
  t311 = extract<31:24>(v4287)
  t312 = extract<23:16>(v4287)
  t313 = extract<15:8>(v4287)
  t314 = (v4734 - v4741)
  t315 = (extract<31:0>(v4753) & extract<31:0>(v4655))
  t316 = extract<63:56>(v4832)
  t317 = extract<55:48>(v4832)
  t318 = extract<47:40>(v4832)
  t319 = extract<39:32>(v4832)
  t320 = extract<31:24>(v4832)
  t321 = extract<23:16>(v4832)
  t322 = extract<15:8>(v4832)
  t323 = extract<63:56>(v5269)
  t324 = extract<55:48>(v5269)
  t325 = extract<47:40>(v5269)
  t326 = extract<39:32>(v5269)
  t327 = extract<31:24>(v5269)
  t328 = extract<23:16>(v5269)
  t329 = extract<15:8>(v5269)
  t330 = extract<63:56>(v5589)
  t331 = extract<55:48>(v5589)
  t332 = extract<47:40>(v5589)
  t333 = extract<39:32>(v5589)
  t334 = extract<31:24>(v5589)
  t335 = extract<23:16>(v5589)
  t336 = extract<15:8>(v5589)
  t337 = extract<63:56>(v5811)
  t338 = extract<55:48>(v5811)
  t339 = extract<47:40>(v5811)
  t340 = extract<39:32>(v5811)
  t341 = extract<31:24>(v5811)
  t342 = extract<23:16>(v5811)
  t343 = extract<15:8>(v5811)
  t344 = extract<63:56>(v5927)
  t345 = extract<55:48>(v5927)
  t346 = extract<47:40>(v5927)
  t347 = extract<39:32>(v5927)
  t348 = extract<31:24>(v5927)
  t349 = extract<23:16>(v5927)
  t350 = extract<15:8>(v5927)
  t351 = extract<63:56>(v6013)
  t352 = extract<55:48>(v6013)
  t353 = extract<47:40>(v6013)
  t354 = extract<39:32>(v6013)
  t355 = extract<31:24>(v6013)
  t356 = extract<23:16>(v6013)
  t357 = extract<15:8>(v6013)
  t358 = extract<63:56>(v6142)
  t359 = extract<55:48>(v6142)
  t360 = extract<47:40>(v6142)
  t361 = extract<39:32>(v6142)
  t362 = extract<31:24>(v6142)
  t363 = extract<23:16>(v6142)
  t364 = extract<15:8>(v6142)
  t365 = extract<63:56>(v6448)
  t366 = extract<55:48>(v6448)
  t367 = extract<47:40>(v6448)
  t368 = extract<39:32>(v6448)
  t369 = extract<31:24>(v6448)
  t370 = extract<23:16>(v6448)
  t371 = extract<15:8>(v6448)
  t372 = extract<63:56>(v6763)
  t373 = extract<55:48>(v6763)
  t374 = extract<47:40>(v6763)
  t375 = extract<39:32>(v6763)
  t376 = extract<31:24>(v6763)
  t377 = extract<23:16>(v6763)
  t378 = extract<15:8>(v6763)
  t379 = extract<63:56>(v7093)
  t380 = extract<55:48>(v7093)
  t381 = extract<47:40>(v7093)
  t382 = extract<39:32>(v7093)
  t383 = extract<31:24>(v7093)
  t384 = extract<23:16>(v7093)
  t385 = extract<15:8>(v7093)
  t386 = extract<63:56>(v7106)
  t387 = extract<55:48>(v7106)
  t388 = extract<47:40>(v7106)
  t389 = extract<39:32>(v7106)
  t390 = extract<31:24>(v7106)
  t391 = extract<23:16>(v7106)
  t392 = extract<15:8>(v7106)
  t393 = extract<63:56>(v7132)
  t394 = extract<55:48>(v7132)
  t395 = extract<47:40>(v7132)
  t396 = extract<39:32>(v7132)
  t397 = extract<31:24>(v7132)
  t398 = extract<23:16>(v7132)
  t399 = extract<15:8>(v7132)
  t400 = extract<63:56>(v7145)
  t401 = extract<55:48>(v7145)
  t402 = extract<47:40>(v7145)
  t403 = extract<39:32>(v7145)
  t404 = extract<31:24>(v7145)
  t405 = extract<23:16>(v7145)
  t406 = extract<15:8>(v7145)
  t407 = extract<63:56>(v7158)
  t408 = extract<55:48>(v7158)
  t409 = extract<47:40>(v7158)
  t410 = extract<39:32>(v7158)
  t411 = extract<31:24>(v7158)
  t412 = extract<23:16>(v7158)
  t413 = extract<15:8>(v7158)
  t414 = extract<63:56>(v6390)
  t415 = extract<55:48>(v6390)
  t416 = extract<47:40>(v6390)
  t417 = extract<39:32>(v6390)
  t418 = extract<31:24>(v6390)
  t419 = extract<23:16>(v6390)
  t420 = extract<15:8>(v6390)
  t421 = extract<63:56>(v7195)
  t422 = extract<55:48>(v7195)
  t423 = extract<47:40>(v7195)
  t424 = extract<39:32>(v7195)
  t425 = extract<31:24>(v7195)
  t426 = extract<23:16>(v7195)
  t427 = extract<15:8>(v7195)
  t428 = extract<63:56>(v6604)
  t429 = extract<55:48>(v6604)
  t430 = extract<47:40>(v6604)
  t431 = extract<39:32>(v6604)
  t432 = extract<31:24>(v6604)
  t433 = extract<23:16>(v6604)
  t434 = extract<15:8>(v6604)
  t435 = extract<63:56>(v7381)
  t436 = extract<55:48>(v7381)
  t437 = extract<47:40>(v7381)
  t438 = extract<39:32>(v7381)
  t439 = extract<31:24>(v7381)
  t440 = extract<23:16>(v7381)
  t441 = extract<15:8>(v7381)
  t442 = extract<31:0>(v7484)
  t443 = extract<31:0>(v7502)
  t444 = (extract<31:0>(v7717) - 0x570)
  t445 = (extract<31:0>(v7733) - 0x570)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420faf5f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14222d995: mov rbp, rsp
    rbp = v2770;

    // 0x14222d9a8: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x14222d9b0: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14222d9bf: mov rsi, rax
    rsi = v2809;

    // 0x14222d9d7: imul rsi, rdx
    rsi = v2813;

    // 0x14222d9df: mov rdi, rdx
    rdi = v2838;

    // 0x14222d9ef: mov rdx, rax
    rdx = v2809;

    // 0x14222d9f2: sub rdx, r8
    rdx = t1;

    // 0x14222d9f5: mov rsi, r8
    rsi = v2805;

    // 0x14222d9fc: sub rdx, rcx
    rdx = t2;

    // 0x14222da09: add r8, rdx
    r8 = t3;

    // 0x14222da0c: imul r8, rdi
    r8 = v2899;

    // 0x14222da10: mov r10, rdi
    r10 = v2855;

    // 0x14222da58: add r8, rcx
    r8 = t4;

    // 0x14222da5b: sub rdx, r8
    rdx = t5;

    // 0x14222da68: add rcx, rdx
    rcx = t6;

    // 0x14222da93: mov r9, rdi
    r9 = v3054;

    // 0x14222daa3: sub rdx, r8
    rdx = t7;

    // 0x14222daa6: sub rdx, rcx
    rdx = v3067;

    // 0x14222dab3: add rdi, rdx
    rdi = t8;

    // 0x14222dab6: add r8, rsi
    r8 = t9;

    // 0x14222dab9: add r8, rcx
    r8 = v3093;

    // 0x14222dac0: mov rsi, r9
    rsi = v3056;

    // 0x14222dac3: add r8, rdi
    r8 = v3101;

    // 0x14222dad3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14222daee: imul rdx, r10
    rdx = v3152;

    // 0x14222db20: add r9, rdi
    r9 = v3207;

    // 0x14222db4d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14222db70: add rcx, rdx
    rcx = v3297;

    // 0x14222db77: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x14222db97: mov r10, rsi
    r10 = v3332;

    // 0x14222db9a: xor r10, rax
    r10 = v3336;

    // 0x14222dba1: mov rcx, r10
    rcx = v3347;

    // 0x14222dba8: mov rdx, r10
    rdx = v3347;

    // 0x14222dbbf: mov r11, rsi
    r11 = v3332;

    // 0x14222dbc2: xor r11, r10
    r11 = v3383;

    // 0x14222dbc9: mov rcx, r11
    rcx = v3394;

    // 0x14222dbd0: mov rbx, r11
    rbx = v3394;

    // 0x14222dbe5: mov r14, rbx
    r14 = v3434;

    // 0x14222dbf2: mov r10, rsi
    r10 = v3332;

    // 0x14222dbf5: xor r10, rax
    r10 = v3440;

    // 0x14222dbfc: mov rcx, r10
    rcx = v3451;

    // 0x14222dc03: mov r11, r10
    r11 = v3451;

    // 0x14222dc2e: mov r11, rsi
    r11 = v3332;

    // 0x14222dc35: xor r11, rax
    r11 = v3507;

    // 0x14222dc3c: mov rcx, r11
    rcx = v3529;

    // 0x14222dc43: mov rbx, r11
    rbx = v3529;

    // 0x14222dc8d: xor rsi, r10
    rsi = v3629;

    // 0x14222dc94: mov rcx, rsi
    rcx = v3638;

    // 0x14222dc9b: mov r14, rsi
    r14 = v3638;

    // 0x14222dcc6: mov rsi, rcx
    rsi = v3699;

    // 0x14222dcda: mov rax, r13
    rax = v3328;

    // 0x14222dcdd: mov r10, r13
    r10 = v3328;

    // 0x14222dce0: xor r10, rdx
    r10 = v3719;

    // 0x14222dce7: mov rcx, r10
    rcx = v3732;

    // 0x14222dcee: mov r11, r10
    r11 = v3732;

    // 0x14222dd05: mov r14, r13
    r14 = v3328;

    // 0x14222dd08: xor r14, rbx
    r14 = v3768;

    // 0x14222dd0f: mov rcx, r14
    rcx = v3779;

    // 0x14222dd16: mov r10, r14
    r10 = v3779;

    // 0x14222dd42: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2855;

    // 0x14222dd5a: sub rdx, rdi
    rdx = v3873;

    // 0x14222dd5d: imul rdx, rcx
    rdx = v3875;

    // 0x14222dd89: mov rbx, rax
    rbx = v3721;

    // 0x14222dd8c: xor rbx, r11
    rbx = v3922;

    // 0x14222dd93: mov rcx, rbx
    rcx = v3933;

    // 0x14222dd9a: mov r14, rbx
    r14 = v3933;

    // 0x14222dddc: mov r14, rax
    r14 = v3721;

    // 0x14222dde3: xor r14, r11
    r14 = v4017;

    // 0x14222ddea: mov rcx, r14
    rcx = v4039;

    // 0x14222ddf1: mov r15, r14
    r15 = v4039;

    // 0x14222de2f: xor rax, r11
    rax = v4116;

    // 0x14222de36: mov rcx, rax
    rcx = v4125;

    // 0x14222de3d: mov r15, rax
    r15 = v4125;

    // 0x14222de5e: add rdx, rdi
    rdx = v3883;

    // 0x14222de61: mov rcx, r15
    rcx = v4183;

    // 0x14222de78: add r13, rdx
    r13 = v4201;

    // 0x14222de7b: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14222de8d: mov rbx, rax
    rbx = v4241;

    // 0x14222de90: xor rbx, rdx
    rbx = t10;

    // 0x14222de93: imul rbx, rdx
    rbx = t11;

    // 0x14222de97: mov rcx, rbx
    rcx = v4254;

    // 0x14222de9a: shr rcx, 0x3c
    rcx = t12;

    // 0x14222de9e: mov r11, rbx
    r11 = v4254;

    // 0x14222dea1: shr r11, 0x20
    r11 = t13;

    // 0x14222dea5: shr r11, cl
    r11 = t14;

    // 0x14222deb2: mov r15, rax
    r15 = v4241;

    // 0x14222deb5: mov rdi, rax
    rdi = v4241;

    // 0x14222deb8: xor r15, r14
    r15 = t15;

    // 0x14222debb: imul r15, r14
    r15 = t16;

    // 0x14222debf: mov rcx, r15
    rcx = v4296;

    // 0x14222dec2: shr rcx, 0x3c
    rcx = t17;

    // 0x14222dec6: mov r10, r15
    r10 = v4296;

    // 0x14222dec9: shr r10, 0x20
    r10 = t18;

    // 0x14222decd: shr r10, cl
    r10 = t19;

    // 0x14222ded0: xor r11, rbx
    r11 = t20;

    // 0x14222ded3: imul r11, rdx
    r11 = t21;

    // 0x14222ded7: xor r10, r15
    r10 = t22;

    // 0x14222deda: imul r10, r14
    r10 = t23;

    // 0x14222dede: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2971;

    // 0x14222df05: xor r11, r10
    r11 = t24;

    // 0x14222df17: sete bl
    rbx = t25;

    // 0x14222df24: mov r14, rdi
    r14 = v4287;

    // 0x14222df27: xor r14, r11
    r14 = t26;

    // 0x14222df2a: imul r14, r11
    r14 = t27;

    // 0x14222df2e: mov rcx, r14
    rcx = v4422;

    // 0x14222df31: shr rcx, 0x3c
    rcx = t28;

    // 0x14222df35: mov r15, r14
    r15 = v4422;

    // 0x14222df38: shr r15, 0x20
    r15 = t29;

    // 0x14222df3c: shr r15, cl
    r15 = t30;

    // 0x14222df3f: xor r15, r14
    r15 = t31;

    // 0x14222df42: imul r15, r11
    r15 = t32;

    // 0x14222df48: xor r15, r10
    r15 = t33;

    // 0x14222df62: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x14222df6d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14222df76: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14222df7f: mov r11, qword ptr [r12 + 0x50]
    r11 = v2054;

    // 0x14222df8b: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14222df9a: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14222dfa9: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14222dfc7: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14222dfd6: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14222dfe2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x14222dfe6: mov rax, qword ptr [rbp - 0x18]
    rax = v2840;

    // 0x14222e003: sete r14b
    r14 = t34;

    // 0x14222e018: mov r8, rdi
    r8 = v4287;

    // 0x14222e01b: xor r8, rsi
    r8 = t35;

    // 0x14222e01e: imul r8, rsi
    r8 = t36;

    // 0x14222e022: mov rcx, r8
    rcx = v4679;

    // 0x14222e025: shr rcx, 0x3c
    rcx = t37;

    // 0x14222e029: mov r15, r8
    r15 = v4679;

    // 0x14222e02c: shr r15, 0x20
    r15 = t38;

    // 0x14222e030: shr r15, cl
    r15 = t39;

    // 0x14222e03d: mov rax, qword ptr [rbp - 0x20]
    rax = v3309;

    // 0x14222e045: xor r15, r8
    r15 = t40;

    // 0x14222e048: imul r15, rsi
    r15 = t41;

    // 0x14222e04c: xor r15, r10
    r15 = t42;

    // 0x14222e061: sete cl
    rcx = t43;

    // 0x14222e064: and ecx, r14d
    rcx = t44;

    // 0x14222e069: mov r15, rcx
    r15 = v4763;

    // 0x14222e07a: xor rdi, rsi
    rdi = t45;

    // 0x14222e07d: imul rdi, rsi
    rdi = t46;

    // 0x14222e081: mov rcx, rdi
    rcx = v4792;

    // 0x14222e084: shr rcx, 0x3c
    rcx = t47;

    // 0x14222e088: mov r8, rdi
    r8 = v4792;

    // 0x14222e08b: shr r8, 0x20
    r8 = t48;

    // 0x14222e08f: shr r8, cl
    r8 = t49;

    // 0x14222e092: xor r8, rdi
    r8 = t50;

    // 0x14222e095: imul r8, rsi
    r8 = t51;

    // 0x14222e099: xor r8, r10
    r8 = t52;

    // 0x14222e0a3: sub r8, r13
    r8 = t53;

    // 0x14222e0a6: sub r8, rdx
    r8 = v4850;

    // 0x14222e0b6: imul rax, r11
    rax = t54;

    // 0x14222e0c4: mov rbx, rax
    rbx = v4875;

    // 0x14222e0c7: xor rbx, r10
    rbx = t55;

    // 0x14222e0ca: imul rbx, r10
    rbx = t56;

    // 0x14222e0ce: mov rcx, rbx
    rcx = v4890;

    // 0x14222e0d1: shr rcx, 0x3c
    rcx = t57;

    // 0x14222e0d5: mov r9, rbx
    r9 = v4890;

    // 0x14222e0d8: shr r9, 0x20
    r9 = t58;

    // 0x14222e0dc: shr r9, cl
    r9 = t59;

    // 0x14222e0e9: add rdi, r8
    rdi = t60;

    // 0x14222e0ec: xor r9, rbx
    r9 = t61;

    // 0x14222e0ef: imul r9, r10
    r9 = t62;

    // 0x14222e0fd: mov rbx, rax
    rbx = v4875;

    // 0x14222e100: xor rbx, r10
    rbx = t63;

    // 0x14222e103: imul rbx, r10
    rbx = t64;

    // 0x14222e107: mov rcx, rbx
    rcx = v4951;

    // 0x14222e10a: shr rcx, 0x3c
    rcx = t65;

    // 0x14222e10e: mov r8, rbx
    r8 = v4951;

    // 0x14222e111: shr r8, 0x20
    r8 = t66;

    // 0x14222e115: shr r8, cl
    r8 = t67;

    // 0x14222e118: xor r8, rbx
    r8 = t68;

    // 0x14222e11b: imul r8, r10
    r8 = t69;

    // 0x14222e11f: xor r9, r8
    r9 = t70;

    // 0x14222e12c: mov rbx, rax
    rbx = v4875;

    // 0x14222e12f: xor rbx, r10
    rbx = t71;

    // 0x14222e132: imul rbx, r10
    rbx = t72;

    // 0x14222e136: mov rcx, rbx
    rcx = v5009;

    // 0x14222e139: shr rcx, 0x3c
    rcx = t73;

    // 0x14222e13d: mov r14, rbx
    r14 = v5009;

    // 0x14222e140: shr r14, 0x20
    r14 = t74;

    // 0x14222e144: shr r14, cl
    r14 = t75;

    // 0x14222e151: xor rcx, r9
    rcx = t76;

    // 0x14222e154: xor r14, rbx
    r14 = t77;

    // 0x14222e157: imul r14, r10
    r14 = t78;

    // 0x14222e15b: xor r14, r8
    r14 = t79;

    // 0x14222e168: xor rbx, r14
    rbx = t80;

    // 0x14222e16b: or rbx, rcx
    rbx = t81;

    // 0x14222e178: mov r10, rax
    r10 = v4875;

    // 0x14222e17b: xor r10, r9
    r10 = t82;

    // 0x14222e17e: imul r10, r9
    r10 = t83;

    // 0x14222e182: mov rcx, r10
    rcx = v5092;

    // 0x14222e185: shr rcx, 0x3c
    rcx = t84;

    // 0x14222e189: mov r14, r10
    r14 = v5092;

    // 0x14222e18c: shr r14, 0x20
    r14 = t85;

    // 0x14222e190: shr r14, cl
    r14 = t86;

    // 0x14222e193: xor r14, r10
    r14 = t87;

    // 0x14222e196: imul r14, r9
    r14 = t88;

    // 0x14222e19a: xor r14, r8
    r14 = t89;

    // 0x14222e1a7: xor rcx, r14
    rcx = t90;

    // 0x14222e1ae: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3113;

    // 0x14222e1b5: mov r15, qword ptr [rbp - 0x88]
    r15 = v2807;

    // 0x14222e1c3: add r9, r13
    r9 = v4233;

    // 0x14222e1df: or rcx, rbx
    rcx = t91;

    // 0x14222e1e8: sete r14b
    r14 = t92;

    // 0x14222e1f9: xor rax, rbx
    rax = t93;

    // 0x14222e1fc: imul rax, rbx
    rax = t94;

    // 0x14222e200: mov rcx, rax
    rcx = v5229;

    // 0x14222e203: shr rcx, 0x3c
    rcx = t95;

    // 0x14222e207: mov rsi, rax
    rsi = v5229;

    // 0x14222e20a: shr rsi, 0x20
    rsi = t96;

    // 0x14222e20e: shr rsi, cl
    rsi = t97;

    // 0x14222e211: xor rsi, rax
    rsi = t98;

    // 0x14222e214: imul rsi, rbx
    rsi = t99;

    // 0x14222e218: xor rsi, r8
    rsi = t100;

    // 0x14222e222: sub rsi, r13
    rsi = t101;

    // 0x14222e225: sub rsi, rdx
    rsi = v5287;

    // 0x14222e228: sub rsi, rdi
    rsi = v5295;

    // 0x14222e22b: sub rsi, r10
    rsi = v5303;

    // 0x14222e238: add rax, rsi
    rax = t102;

    // 0x14222e242: add r9, r10
    r9 = v5329;

    // 0x14222e256: add rcx, rax
    rcx = v5347;

    // 0x14222e267: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4517;

    // 0x14222e26b: imul r8, rdx
    r8 = t103;

    // 0x14222e279: imul rcx, rdx
    rcx = t104;

    // 0x14222e27d: sub rdx, r12
    rdx = v5380;

    // 0x14222e280: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4154;

    // 0x14222e284: or rsi, qword ptr [rbp - 0x10]
    rsi = v3855;

    // 0x14222e288: mov rax, rsi
    rax = v5402;

    // 0x14222e28b: mov rdi, rsi
    rdi = v5402;

    // 0x14222e292: imul rax, rdx
    rax = v5392;

    // 0x14222e296: add r12, rax
    r12 = v5424;

    // 0x14222e299: sub r8, r12
    r8 = t105;

    // 0x14222e29c: mov r13, qword ptr [rbp - 0x80]
    r13 = v4368;

    // 0x14222e2a4: add rax, r8
    rax = v5424;

    // 0x14222e2a7: sub rdx, rax
    rdx = t106;

    // 0x14222e2aa: sub rcx, r12
    rcx = t107;

    // 0x14222e2ad: sub rcx, r8
    rcx = v5466;

    // 0x14222e2ba: mov rax, r15
    rax = v5156;

    // 0x14222e2c0: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2805;

    // 0x14222e2c4: lea r15, [r11 + rbx]
    r15 = t108;

    // 0x14222e2c8: mov rsi, r15
    rsi = v5495;

    // 0x14222e2cb: sub rsi, r12
    rsi = t109;

    // 0x14222e2ce: sub rsi, r8
    rsi = v5499;

    // 0x14222e2d1: add r8, r12
    r8 = v5428;

    // 0x14222e2d4: mov r10, qword ptr [rbp - 0x20]
    r10 = v4763;

    // 0x14222e2dc: sub rsi, rcx
    rsi = v5507;

    // 0x14222e2df: sub rdx, rcx
    rdx = v5458;

    // 0x14222e2e2: add r8, rcx
    r8 = v5515;

    // 0x14222e2ef: add rsi, rcx
    rsi = t110;

    // 0x14222e2f2: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5185;

    // 0x14222e2fa: sub rdx, rsi
    rdx = v5537;

    // 0x14222e2fd: add r8, rsi
    r8 = v5545;

    // 0x14222e304: add r8, rdx
    r8 = v5577;

    // 0x14222e31c: mov r12, qword ptr [rbp - 0x78]
    r12 = v4530;

    // 0x14222e320: imul r9, r12
    r9 = t111;

    // 0x14222e324: mov rsi, rdi
    rsi = v5411;

    // 0x14222e327: imul rsi, r12
    rsi = v5612;

    // 0x14222e335: mov rdx, rsi
    rdx = v5620;

    // 0x14222e338: imul rdx, rdi
    rdx = t112;

    // 0x14222e33c: add rdx, r9
    rdx = t113;

    // 0x14222e33f: imul rsi, r8
    rsi = t114;

    // 0x14222e34d: imul r8, r12
    r8 = t115;

    // 0x14222e351: add r8, rsi
    r8 = t116;

    // 0x14222e358: add rdx, r8
    rdx = v5632;

    // 0x14222e35b: sub rsi, r8
    rsi = v5640;

    // 0x14222e362: imul r8, r12
    r8 = t117;

    // 0x14222e373: add r8, rbx
    r8 = t118;

    // 0x14222e376: add r8, r9
    r8 = t119;

    // 0x14222e383: imul r9, r12
    r9 = t120;

    // 0x14222e387: add r9, rsi
    r9 = t121;

    // 0x14222e38a: mov rax, r10
    rax = v5523;

    // 0x14222e391: add r8, rsi
    r8 = t122;

    // 0x14222e394: sub r8, r9
    r8 = v5729;

    // 0x14222e3a1: add r10, r8
    r10 = t123;

    // 0x14222e3a4: mov r8, r12
    r8 = v5612;

    // 0x14222e3a7: imul r8, rdi
    r8 = t124;

    // 0x14222e3ab: add r8, rsi
    r8 = t125;

    // 0x14222e3ae: add rdx, r9
    rdx = v5662;

    // 0x14222e3b1: sub r8, r9
    r8 = v5761;

    // 0x14222e3b8: add rdx, r10
    rdx = v5769;

    // 0x14222e3bb: sub r8, r10
    r8 = v5777;

    // 0x14222e3be: mov r12, r14
    r12 = v5213;

    // 0x14222e3c5: add r8, rdx
    r8 = v5789;

    // 0x14222e3d7: or r13, rcx
    r13 = v5563;

    // 0x14222e3da: or r13, qword ptr [rbp - 0x68]
    r13 = v2941;

    // 0x14222e3de: or r13, rax
    r13 = v5848;

    // 0x14222e3e1: mov r10, rax
    r10 = v5723;

    // 0x14222e3e4: mov rsi, r14
    rsi = v5213;

    // 0x14222e3e7: or rsi, r13
    rsi = v5855;

    // 0x14222e3f4: imul rdi, rsi
    rdi = v5873;

    // 0x14222e405: imul rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x14222e40e: mov r9, r14
    r9 = v5213;

    // 0x14222e411: or r9, rcx
    r9 = v5563;

    // 0x14222e414: mov r14, rcx
    r14 = v5563;

    // 0x14222e421: mov rax, qword ptr [rbp - 0xd0]
    rax = v4543;

    // 0x14222e428: imul rsi, rax
    rsi = t126;

    // 0x14222e430: add rsi, rax
    rsi = v5917;

    // 0x14222e437: mov rax, qword ptr [rbp - 0xd8]
    rax = v4556;

    // 0x14222e43e: sub rax, rbx
    rax = t127;

    // 0x14222e441: sub rax, r11
    rax = t128;

    // 0x14222e444: mov rsi, rax
    rsi = v5956;

    // 0x14222e451: add rax, rsi
    rax = t129;

    // 0x14222e45d: or rdx, r12
    rdx = v5985;

    // 0x14222e460: imul rdx, rax
    rdx = v5968;

    // 0x14222e46e: add r15, rax
    r15 = t130;

    // 0x14222e471: add r15, rdx
    r15 = t131;

    // 0x14222e482: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4569;

    // 0x14222e489: imul rax, rsi
    rax = t132;

    // 0x14222e48d: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3699;

    // 0x14222e494: mov rcx, rdi
    rcx = v6040;

    // 0x14222e4a9: add rdx, rax
    rdx = v6036;

    // 0x14222e4b6: imul rax, rsi
    rax = t133;

    // 0x14222e4c8: add rsi, rax
    rsi = v6064;

    // 0x14222e4cb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3855;

    // 0x14222e4cf: mov r11, qword ptr [rbp - 0x80]
    r11 = v4368;

    // 0x14222e4d3: or rcx, r11
    rcx = v6082;

    // 0x14222e4d6: mov rax, rcx
    rax = v6086;

    // 0x14222e4d9: mov r15, rcx
    r15 = v6086;

    // 0x14222e4dc: or rax, r14
    rax = v6093;

    // 0x14222e4df: mov r8, qword ptr [rbp - 0x28]
    r8 = v4154;

    // 0x14222e4e3: or rax, r8
    rax = v6097;

    // 0x14222e4e6: or rax, r10
    rax = v6106;

    // 0x14222e4e9: or rax, r12
    rax = v6113;

    // 0x14222e4f3: imul rsi, rax
    rsi = v6074;

    // 0x14222e4f7: add rsi, rdx
    rsi = t134;

    // 0x14222e4fe: mov rsi, rdi
    rsi = v6040;

    // 0x14222e501: mov rbx, rdi
    rbx = v6040;

    // 0x14222e504: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3721;

    // 0x14222e51a: add rcx, qword ptr [rbp - 0x60]
    rcx = v3332;

    // 0x14222e51e: or r15, r8
    r15 = v6095;

    // 0x14222e541: add rsi, rdx
    rsi = v6205;

    // 0x14222e548: add rcx, rsi
    rcx = v6223;

    // 0x14222e54b: sub rdx, rsi
    rdx = v6205;

    // 0x14222e56a: add rsi, rdx
    rsi = v6235;

    // 0x14222e56d: add r8, rdx
    r8 = v6235;

    // 0x14222e574: add rcx, rsi
    rcx = v6271;

    // 0x14222e577: sub r8, rsi
    r8 = v6263;

    // 0x14222e57e: add r8, rcx
    r8 = v6275;

    // 0x14222e58f: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4642;

    // 0x14222e59a: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4287;

    // 0x14222e5a1: sub rcx, rdx
    rcx = t135;

    // 0x14222e5a4: mov rdi, r11
    rdi = v6084;

    // 0x14222e5ab: mov r11, r8
    r11 = v6316;

    // 0x14222e5ae: sub r11, rdx
    r11 = t135;

    // 0x14222e5b1: sub r11, rcx
    r11 = v6340;

    // 0x14222e5b8: mov r14, r10
    r14 = v5862;

    // 0x14222e5bb: add r11, rcx
    r11 = v6334;

    // 0x14222e5be: add rdx, r11
    rdx = v6322;

    // 0x14222e5c8: add r11, rdx
    r11 = v6370;

    // 0x14222e5d9: mov r10, qword ptr [rbp - 0x100]
    r10 = v4582;

    // 0x14222e5e0: imul rdx, r10
    rdx = t136;

    // 0x14222e5e4: imul r13, r10
    r13 = v6402;

    // 0x14222e5f2: imul rsi, r13
    rsi = t137;

    // 0x14222e5f6: add rsi, rdx
    rsi = t138;

    // 0x14222e603: imul rdx, r10
    rdx = t139;

    // 0x14222e607: imul r13, rcx
    r13 = t140;

    // 0x14222e60b: add r13, rdx
    r13 = t141;

    // 0x14222e612: add r13, rsi
    r13 = v6418;

    // 0x14222e623: mov r10, qword ptr [rbp - 0x108]
    r10 = v4595;

    // 0x14222e62e: mov rdx, rbx
    rdx = v6163;

    // 0x14222e643: add rsi, rcx
    rsi = v6471;

    // 0x14222e662: add r10, rcx
    r10 = v6497;

    // 0x14222e669: add r10, rsi
    r10 = v6487;

    // 0x14222e670: mov rax, rdi
    rax = v6332;

    // 0x14222e673: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4608;

    // 0x14222e68c: add rcx, rsi
    rcx = v6540;

    // 0x14222e699: imul rdx, rsi
    rdx = t142;

    // 0x14222e6ab: add rdx, r15
    rdx = v6562;

    // 0x14222e6b2: add rcx, rdx
    rcx = v6552;

    // 0x14222e6b5: sub r15, rdx
    r15 = v6568;

    // 0x14222e6bc: add r15, rcx
    r15 = v6584;

    // 0x14222e6cc: add rcx, rcx
    rcx = v6614;

    // 0x14222e6d9: lea rax, [r8 + rdx]
    rax = v6629;

    // 0x14222e6dd: mov rsi, rax
    rsi = v6631;

    // 0x14222e6e0: sub rax, rcx
    rax = v6631;

    // 0x14222e6f0: mov r9, r8
    r9 = v6316;

    // 0x14222e6f7: mov rdi, r8
    rdi = v6316;

    // 0x14222e722: mov rax, qword ptr [rbp - 0x10]
    rax = v6185;

    // 0x14222e726: or rax, rbx
    rax = v6738;

    // 0x14222e733: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4621;

    // 0x14222e737: imul r10, rsi
    r10 = t143;

    // 0x14222e73b: sub rsi, r9
    rsi = t144;

    // 0x14222e73e: imul rax, rsi
    rax = v6755;

    // 0x14222e746: add r9, rax
    r9 = t145;

    // 0x14222e749: sub r10, r9
    r10 = t146;

    // 0x14222e777: mov rdx, rax
    rdx = v6852;

    // 0x14222e77a: mov rax, r8
    rax = v6316;

    // 0x14222e781: mov r13, r8
    r13 = v6316;

    // 0x14222e79d: mov rcx, rdx
    rcx = v6859;

    // 0x14222e7c8: mov r12, r8
    r12 = v6316;

    // 0x14222e7f8: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5359;

    // 0x14222e7fc: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2673;

    // 0x14222e806: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v5589;

    // 0x14222e811: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5811;

    // 0x14222e819: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5889;

    // 0x14222e821: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5927;

    // 0x14222e829: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6013;

    // 0x14222e834: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6142;

    // 0x14222e83f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6295;

    // 0x14222e851: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6448;

    // 0x14222e85c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6519;

    // 0x14222e89d: sub rcx, r9
    rcx = t147;

    // 0x14222e8a0: add rcx, rax
    rcx = t148;

    // 0x14222e8a3: lea rax, [r9 + r10]
    rax = v6778;

    // 0x14222e8a7: sub rcx, r10
    rcx = v7321;

    // 0x14222e8aa: add r10, qword ptr [rbp - 0x10]
    r10 = v6763;

    // 0x14222e8ae: sub rsi, r10
    rsi = t149;

    // 0x14222e8b6: add rax, rcx
    rax = v7329;

    // 0x14222e8b9: sub rsi, rcx
    rsi = v7347;

    // 0x14222e8bc: mov r13, qword ptr [rbp - 0xc8]
    r13 = v5805;

    // 0x14222e8c7: add rsi, rax
    rsi = v7359;

    // 0x14222e8db: mov r15, qword ptr [rbp - 0xb0]
    r15 = v4504;

    // 0x14222e8ec: mov r8, qword ptr [rbp - 0x88]
    r8 = v2807;

    // 0x14222e8f9: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2971;

    // 0x14222e903: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2855;

    // 0x14222e922: and r11d, esi
    r11 = 0x0;

    // 0x14222e932: add rcx, qword ptr [rbp - 0x120]
    rcx = t150;

    // 0x14222e946: add rdi, qword ptr [rbp - 0x118]
    rdi = t151;

    // 0x14222e953: mov r14, r8
    r14 = v7420;

    // 0x14222e97a: mov ebx, ecx
    rbx = t152;

    // 0x14222e97c: sub ebx, r8d
    rbx = t152;

    // 0x14222e97f: mov r10d, edi
    r10 = t153;

    // 0x14222e982: sub r10d, r8d
    r10 = t153;

    // 0x14222e988: sub ebx, r9d
    rbx = t152;

    // 0x14222e98b: sub r10d, r9d
    r10 = t153;

    // 0x14222e98e: mov r9, qword ptr [rbp - 0x20]
    r9 = v4763;

    // 0x14222e999: sub r10d, ebx
    r10 = t153;

    // 0x14222e99c: mov rbx, r13
    rbx = v7375;

    // 0x14222e9a6: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2673;

    // 0x14222e9b8: mov r8, r14
    r8 = v7519;

    // 0x14222e9db: mov rdx, r8
    rdx = v7691;

    // 0x14222e9de: mov r8, r12
    r8 = v7433;

    // 0x14222e9e5: shr rcx, 0x20
    rcx = t154;

    // 0x14222e9e9: sub ecx, edx
    rcx = t155;

    // 0x14222e9eb: shr rdi, 0x20
    rdi = t156;

    // 0x14222e9ef: sub edi, edx
    rdi = t157;

    // 0x14222e9f3: sub ecx, eax
    rcx = t155;

    // 0x14222e9f5: sub edi, eax
    rdi = t157;

    // 0x14222e9fd: sub edi, ecx
    rdi = t157;

    // 0x14222ea04: mov r12, r13
    r12 = v7646;

    // 0x14222ea18: mov rdx, r15
    rdx = v7402;

    // 0x14222ea3b: mov r10, qword ptr [rbp - 0x138]
    r10 = v3274;

    // 0x14222ea52: mov rsi, rdx
    rsi = v7873;

    // 0x14222eaa9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3699;

    // 0x14222eacc: add rcx, rdx
    rcx = v8030;

    // 0x14222eacf: imul rcx, qword ptr [rbp - 0x50]
    rcx = v8032;

    // 0x14222eae4: imul rsi, qword ptr [rbp - 0x80]
    rsi = 0x0;

    // 0x14222eae9: sub rdx, rsi
    rdx = v8044;

    // 0x14222eaf9: imul rdi, r9
    rdi = 0x0;

    // 0x14222eafd: sub rdx, rdi
    rdx = v8066;

    // 0x14222eb0d: imul r8, qword ptr [rbp - 0x18]
    r8 = 0x0;

    // 0x14222eb12: sub rdx, r8
    rdx = v8088;

    // 0x14222eb22: imul r9, rbx
    r9 = 0x0;

    // 0x14222eb26: add rax, r10
    rax = v7871;

    // 0x14222eb2c: add rax, rsi
    rax = v8140;

    // 0x14222eb2f: add rax, rdi
    rax = v8148;

    // 0x14222eb32: add rax, r8
    rax = v8156;

    // 0x14222eb35: add rax, r9
    rax = v8164;

    // 0x14222eb50: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x1403b2894: mov rbp, qword ptr [r12 + 0x1a4]
    rbp = 0x140491585;

    // 0x1403b289c: mov eax, dword ptr [r12 + 0x198]
    rax = 0x0;

    // 0x1403b28a4: mov ecx, dword ptr [r12 + 0x19c]
    rcx = 0x570;

    // 0x1403b28ac: mov edx, dword ptr [r12 + 0x1a0]
    rdx = 0x0;

    // 0x1403ad4a4: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd4;
    *(uint64_t*)0x7fff001fee38 = 0x1403ad4a9;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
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
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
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

    // 0x1403ad4b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420faf70: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420faf81: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14222d994: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14222d9a4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x14222d9d1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x3899f23bd614f06;

    // 0x14222d9db: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2840;

    // 0x14222d9f8: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t242;
    *(uint8_t*)0x7fff001fedde = t243;
    *(uint8_t*)0x7fff001feddd = t244;
    *(uint8_t*)0x7fff001feddc = t245;
    *(uint8_t*)0x7fff001feddb = t246;
    *(uint8_t*)0x7fff001fedda = t247;
    *(uint8_t*)0x7fff001fedd9 = t248;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x14222da13: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2855;

    // 0x14222da26: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xee72b50db6c19109;

    // 0x14222da2d: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v2941;

    // 0x14222da3d: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xee72b50db6c1910a;

    // 0x14222da44: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2971;

    // 0x14222da79: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x99e4e24bf82ba577;

    // 0x14222da8c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x99e4e24bf82ba578;

    // 0x14222db1c: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3113;

    // 0x14222db55: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v3274;

    // 0x14222db73: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3309;

    // 0x14222dc31: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3332;

    // 0x14222dc67: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0xf4;
    *(uint8_t*)0x7fff001fed06 = 0xda;
    *(uint8_t*)0x7fff001fed05 = 0x18;
    *(uint8_t*)0x7fff001fed04 = 0xf1;
    *(uint8_t*)0x7fff001fed03 = 0xc;
    *(uint8_t*)0x7fff001fed02 = 0xef;
    *(uint8_t*)0x7fff001fed01 = 0x60;
    *(uint64_t*)0x7fff001fed00 = v3585;

    // 0x14222dcb9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb3bb27e180e3c750;

    // 0x14222dcc9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3699;

    // 0x14222dd2f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x68;
    *(uint8_t*)0x7fff001fedae = 0x89;
    *(uint8_t*)0x7fff001fedad = 0x81;
    *(uint8_t*)0x7fff001fedac = 0x93;
    *(uint8_t*)0x7fff001fedab = 0x85;
    *(uint8_t*)0x7fff001fedaa = 0x20;
    *(uint8_t*)0x7fff001feda9 = 0x24;
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x14222dd3c: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x28;

    // 0x14222dd4c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3855;

    // 0x14222dd70: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6ce05fd4805e6994;

    // 0x14222dd79: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x14222ddc1: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb33a82cae4658688;

    // 0x14222ddcb: mov dword ptr [rbp - 0x8c], r11d
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x14222dddf: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3721;

    // 0x14222de0f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xbc15f92c5ac03610;

    // 0x14222de1a: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x14222de49: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4154;

    // 0x14222de57: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0xb6;
    *(uint8_t*)0x7fff001fed0e = 0xd6;
    *(uint8_t*)0x7fff001fed0d = 0x6d;
    *(uint8_t*)0x7fff001fed0c = 0x7f;
    *(uint8_t*)0x7fff001fed0b = 0x4c;
    *(uint8_t*)0x7fff001fed0a = 0x65;
    *(uint8_t*)0x7fff001fed09 = 0x87;
    *(uint64_t*)0x7fff001fed08 = v4183;

    // 0x14222defd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4368;

    // 0x14222df14: cmp r11, rcx
    *(bytes<0>*)<sym> = t249;

    // 0x14222df58: cmp r15, rcx
    *(bytes<0>*)<sym> = t250;

    // 0x14222df5b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14222df66: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x12;
    *(uint8_t*)0x7fff001fed86 = 0x1d;
    *(uint8_t*)0x7fff001fed85 = 0x71;
    *(uint8_t*)0x7fff001fed84 = 0x8f;
    *(uint8_t*)0x7fff001fed83 = 0x44;
    *(uint8_t*)0x7fff001fed82 = 0x6f;
    *(uint8_t*)0x7fff001fed81 = 0x85;
    *(uint64_t*)0x7fff001fed80 = v4504;

    // 0x14222df72: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t251;
    *(uint8_t*)0x7fff001fede6 = t252;
    *(uint8_t*)0x7fff001fede5 = t253;
    *(uint8_t*)0x7fff001fede4 = t254;
    *(uint8_t*)0x7fff001fede3 = t255;
    *(uint8_t*)0x7fff001fede2 = t256;
    *(uint8_t*)0x7fff001fede1 = t257;
    *(uint64_t*)0x7fff001fede0 = v4517;

    // 0x14222df7b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t258;
    *(uint8_t*)0x7fff001fedbe = t259;
    *(uint8_t*)0x7fff001fedbd = t260;
    *(uint8_t*)0x7fff001fedbc = t261;
    *(uint8_t*)0x7fff001fedbb = t262;
    *(uint8_t*)0x7fff001fedba = t263;
    *(uint8_t*)0x7fff001fedb9 = t264;
    *(uint64_t*)0x7fff001fedb8 = v4530;

    // 0x14222df84: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t265;
    *(uint8_t*)0x7fff001fed66 = t266;
    *(uint8_t*)0x7fff001fed65 = t267;
    *(uint8_t*)0x7fff001fed64 = t268;
    *(uint8_t*)0x7fff001fed63 = t269;
    *(uint8_t*)0x7fff001fed62 = t270;
    *(uint8_t*)0x7fff001fed61 = t271;
    *(uint64_t*)0x7fff001fed60 = v4543;

    // 0x14222df93: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t272;
    *(uint8_t*)0x7fff001fed5e = t273;
    *(uint8_t*)0x7fff001fed5d = t274;
    *(uint8_t*)0x7fff001fed5c = t275;
    *(uint8_t*)0x7fff001fed5b = t276;
    *(uint8_t*)0x7fff001fed5a = t277;
    *(uint8_t*)0x7fff001fed59 = t278;
    *(uint64_t*)0x7fff001fed58 = v4556;

    // 0x14222dfa2: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t279;
    *(uint8_t*)0x7fff001fed4e = t280;
    *(uint8_t*)0x7fff001fed4d = t281;
    *(uint8_t*)0x7fff001fed4c = t282;
    *(uint8_t*)0x7fff001fed4b = t283;
    *(uint8_t*)0x7fff001fed4a = t284;
    *(uint8_t*)0x7fff001fed49 = t285;
    *(uint64_t*)0x7fff001fed48 = v4569;

    // 0x14222dfb1: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t286;
    *(uint8_t*)0x7fff001fed36 = t287;
    *(uint8_t*)0x7fff001fed35 = t288;
    *(uint8_t*)0x7fff001fed34 = t289;
    *(uint8_t*)0x7fff001fed33 = t290;
    *(uint8_t*)0x7fff001fed32 = t291;
    *(uint8_t*)0x7fff001fed31 = t292;
    *(uint64_t*)0x7fff001fed30 = v4582;

    // 0x14222dfc0: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4595;

    // 0x14222dfcf: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t293;
    *(uint8_t*)0x7fff001fed26 = t294;
    *(uint8_t*)0x7fff001fed25 = t295;
    *(uint8_t*)0x7fff001fed24 = t296;
    *(uint8_t*)0x7fff001fed23 = t297;
    *(uint8_t*)0x7fff001fed22 = t298;
    *(uint8_t*)0x7fff001fed21 = t299;
    *(uint64_t*)0x7fff001fed20 = v4608;

    // 0x14222dfde: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t300;
    *(uint8_t*)0x7fff001fedee = t301;
    *(uint8_t*)0x7fff001feded = t302;
    *(uint8_t*)0x7fff001fedec = t303;
    *(uint8_t*)0x7fff001fedeb = t304;
    *(uint8_t*)0x7fff001fedea = t305;
    *(uint8_t*)0x7fff001fede9 = t306;
    *(uint64_t*)0x7fff001fede8 = v4621;

    // 0x14222dffc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4642;

    // 0x14222e011: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t307;
    *(uint8_t*)0x7fff001fed46 = t308;
    *(uint8_t*)0x7fff001fed45 = t309;
    *(uint8_t*)0x7fff001fed44 = t310;
    *(uint8_t*)0x7fff001fed43 = t311;
    *(uint8_t*)0x7fff001fed42 = t312;
    *(uint8_t*)0x7fff001fed41 = t313;
    *(uint64_t*)0x7fff001fed40 = v4287;

    // 0x14222e041: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001fecf7 = 0xd4;
    *(uint8_t*)0x7fff001fecf6 = 0xbb;
    *(uint8_t*)0x7fff001fecf5 = 0x1c;
    *(uint8_t*)0x7fff001fecf4 = 0x9c;
    *(uint8_t*)0x7fff001fecf3 = 0x87;
    *(uint8_t*)0x7fff001fecf2 = 0xa1;
    *(uint8_t*)0x7fff001fecf1 = 0x65;
    *(uint64_t*)0x7fff001fecf0 = v4710;

    // 0x14222e059: cmp r15, rcx
    *(bytes<0>*)<sym> = t314;

    // 0x14222e064: and ecx, r14d
    *(bytes<0>*)<sym> = t315;

    // 0x14222e06c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4763;

    // 0x14222e09c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t316;
    *(uint8_t*)0x7fff001fed16 = t317;
    *(uint8_t*)0x7fff001fed15 = t318;
    *(uint8_t*)0x7fff001fed14 = t319;
    *(uint8_t*)0x7fff001fed13 = t320;
    *(uint8_t*)0x7fff001fed12 = t321;
    *(uint8_t*)0x7fff001fed11 = t322;
    *(uint64_t*)0x7fff001fed10 = v4832;

    // 0x14222e1d7: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5185;

    // 0x14222e21b: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t323;
    *(uint8_t*)0x7fff001fed1e = t324;
    *(uint8_t*)0x7fff001fed1d = t325;
    *(uint8_t*)0x7fff001fed1c = t326;
    *(uint8_t*)0x7fff001fed1b = t327;
    *(uint8_t*)0x7fff001fed1a = t328;
    *(uint8_t*)0x7fff001fed19 = t329;
    *(uint64_t*)0x7fff001fed18 = v5269;

    // 0x14222e259: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x53;
    *(uint8_t*)0x7fff001fedfe = 0x91;
    *(uint8_t*)0x7fff001fedfd = 0xf1;
    *(uint8_t*)0x7fff001fedfc = 0xaf;
    *(uint8_t*)0x7fff001fedfb = 0xfc;
    *(uint8_t*)0x7fff001fedfa = 0x1d;
    *(uint8_t*)0x7fff001fedf9 = 0x68;
    *(uint64_t*)0x7fff001fedf8 = v5359;

    // 0x14222e28e: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5402;

    // 0x14222e307: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t330;
    *(uint8_t*)0x7fff001fed56 = t331;
    *(uint8_t*)0x7fff001fed55 = t332;
    *(uint8_t*)0x7fff001fed54 = t333;
    *(uint8_t*)0x7fff001fed53 = t334;
    *(uint8_t*)0x7fff001fed52 = t335;
    *(uint8_t*)0x7fff001fed51 = t336;
    *(uint64_t*)0x7fff001fed50 = v5589;

    // 0x14222e3c8: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t337;
    *(uint8_t*)0x7fff001fedbe = t338;
    *(uint8_t*)0x7fff001fedbd = t339;
    *(uint8_t*)0x7fff001fedbc = t340;
    *(uint8_t*)0x7fff001fedbb = t341;
    *(uint8_t*)0x7fff001fedba = t342;
    *(uint8_t*)0x7fff001fedb9 = t343;
    *(uint64_t*)0x7fff001fedb8 = v5811;

    // 0x14222e40a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v5889;

    // 0x14222e433: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t344;
    *(uint8_t*)0x7fff001fedce = t345;
    *(uint8_t*)0x7fff001fedcd = t346;
    *(uint8_t*)0x7fff001fedcc = t347;
    *(uint8_t*)0x7fff001fedcb = t348;
    *(uint8_t*)0x7fff001fedca = t349;
    *(uint8_t*)0x7fff001fedc9 = t350;
    *(uint64_t*)0x7fff001fedc8 = v5927;

    // 0x14222e474: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t351;
    *(uint8_t*)0x7fff001fedc6 = t352;
    *(uint8_t*)0x7fff001fedc5 = t353;
    *(uint8_t*)0x7fff001fedc4 = t354;
    *(uint8_t*)0x7fff001fedc3 = t355;
    *(uint8_t*)0x7fff001fedc2 = t356;
    *(uint8_t*)0x7fff001fedc1 = t357;
    *(uint64_t*)0x7fff001fedc0 = v6013;

    // 0x14222e4ec: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5805;

    // 0x14222e4fa: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t358;
    *(uint8_t*)0x7fff001fedde = t359;
    *(uint8_t*)0x7fff001feddd = t360;
    *(uint8_t*)0x7fff001feddc = t361;
    *(uint8_t*)0x7fff001feddb = t362;
    *(uint8_t*)0x7fff001fedda = t363;
    *(uint8_t*)0x7fff001fedd9 = t364;
    *(uint64_t*)0x7fff001fedd8 = v6142;

    // 0x14222e521: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v6185;

    // 0x14222e581: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6295;

    // 0x14222e615: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t365;
    *(uint8_t*)0x7fff001fedd6 = t366;
    *(uint8_t*)0x7fff001fedd5 = t367;
    *(uint8_t*)0x7fff001fedd4 = t368;
    *(uint8_t*)0x7fff001fedd3 = t369;
    *(uint8_t*)0x7fff001fedd2 = t370;
    *(uint8_t*)0x7fff001fedd1 = t371;
    *(uint64_t*)0x7fff001fedd0 = v6448;

    // 0x14222e66c: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6519;

    // 0x14222e704: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222e70e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222e742: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t372;
    *(uint8_t*)0x7fff001fee26 = t373;
    *(uint8_t*)0x7fff001fee25 = t374;
    *(uint8_t*)0x7fff001fee24 = t375;
    *(uint8_t*)0x7fff001fee23 = t376;
    *(uint8_t*)0x7fff001fee22 = t377;
    *(uint8_t*)0x7fff001fee21 = t378;
    *(uint64_t*)0x7fff001fee20 = v6763;

    // 0x14222e791: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222e79a: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222e7c4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x9;
    *(uint8_t*)0x7fff001fedec = 0x3b;
    *(uint8_t*)0x7fff001fedeb = 0x58;
    *(uint8_t*)0x7fff001fedea = 0x2c;
    *(uint8_t*)0x7fff001fede9 = 0xe3;
    *(uint64_t*)0x7fff001fede8 = v6973;

    // 0x14222e7dc: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222e7ed: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222e7f6: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14222e803: mov qword ptr [rdi], rdx
    *(uint8_t*)0x7fff001fee47 = 0x53;
    *(uint8_t*)0x7fff001fee46 = 0x91;
    *(uint8_t*)0x7fff001fee45 = 0xf1;
    *(uint8_t*)0x7fff001fee44 = 0xaf;
    *(uint8_t*)0x7fff001fee43 = 0xfc;
    *(uint8_t*)0x7fff001fee42 = 0x1d;
    *(uint8_t*)0x7fff001fee41 = 0x68;
    *(uint64_t*)0x7fff001fee40 = v7078;

    // 0x14222e80d: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t379;
    *(uint8_t*)0x7fff001fee4e = t380;
    *(uint8_t*)0x7fff001fee4d = t381;
    *(uint8_t*)0x7fff001fee4c = t382;
    *(uint8_t*)0x7fff001fee4b = t383;
    *(uint8_t*)0x7fff001fee4a = t384;
    *(uint8_t*)0x7fff001fee49 = t385;
    *(uint64_t*)0x7fff001fee48 = v7093;

    // 0x14222e815: mov qword ptr [rdi + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t386;
    *(uint8_t*)0x7fff001fee76 = t387;
    *(uint8_t*)0x7fff001fee75 = t388;
    *(uint8_t*)0x7fff001fee74 = t389;
    *(uint8_t*)0x7fff001fee73 = t390;
    *(uint8_t*)0x7fff001fee72 = t391;
    *(uint8_t*)0x7fff001fee71 = t392;
    *(uint64_t*)0x7fff001fee70 = v7106;

    // 0x14222e81d: mov qword ptr [rdi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v7119;

    // 0x14222e825: mov qword ptr [rdi + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t393;
    *(uint8_t*)0x7fff001fee96 = t394;
    *(uint8_t*)0x7fff001fee95 = t395;
    *(uint8_t*)0x7fff001fee94 = t396;
    *(uint8_t*)0x7fff001fee93 = t397;
    *(uint8_t*)0x7fff001fee92 = t398;
    *(uint8_t*)0x7fff001fee91 = t399;
    *(uint64_t*)0x7fff001fee90 = v7132;

    // 0x14222e82d: mov qword ptr [rdi + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t400;
    *(uint8_t*)0x7fff001feece = t401;
    *(uint8_t*)0x7fff001feecd = t402;
    *(uint8_t*)0x7fff001feecc = t403;
    *(uint8_t*)0x7fff001feecb = t404;
    *(uint8_t*)0x7fff001feeca = t405;
    *(uint8_t*)0x7fff001feec9 = t406;
    *(uint64_t*)0x7fff001feec8 = v7145;

    // 0x14222e838: mov qword ptr [rdi + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t407;
    *(uint8_t*)0x7fff001fef2e = t408;
    *(uint8_t*)0x7fff001fef2d = t409;
    *(uint8_t*)0x7fff001fef2c = t410;
    *(uint8_t*)0x7fff001fef2b = t411;
    *(uint8_t*)0x7fff001fef2a = t412;
    *(uint8_t*)0x7fff001fef29 = t413;
    *(uint64_t*)0x7fff001fef28 = v7158;

    // 0x14222e843: mov qword ptr [rdi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7171;

    // 0x14222e84a: mov qword ptr [rdi + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t414;
    *(uint8_t*)0x7fff001fef3e = t415;
    *(uint8_t*)0x7fff001fef3d = t416;
    *(uint8_t*)0x7fff001fef3c = t417;
    *(uint8_t*)0x7fff001fef3b = t418;
    *(uint8_t*)0x7fff001fef3a = t419;
    *(uint8_t*)0x7fff001fef39 = t420;
    *(uint64_t*)0x7fff001fef38 = v6390;

    // 0x14222e855: mov qword ptr [rdi + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t421;
    *(uint8_t*)0x7fff001fef46 = t422;
    *(uint8_t*)0x7fff001fef45 = t423;
    *(uint8_t*)0x7fff001fef44 = t424;
    *(uint8_t*)0x7fff001fef43 = t425;
    *(uint8_t*)0x7fff001fef42 = t426;
    *(uint8_t*)0x7fff001fef41 = t427;
    *(uint64_t*)0x7fff001fef40 = v7195;

    // 0x14222e860: mov qword ptr [rdi + 0x128], rdx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7208;

    // 0x14222e867: mov qword ptr [rdi + 0x158], r15
    *(uint8_t*)0x7fff001fef9f = t428;
    *(uint8_t*)0x7fff001fef9e = t429;
    *(uint8_t*)0x7fff001fef9d = t430;
    *(uint8_t*)0x7fff001fef9c = t431;
    *(uint8_t*)0x7fff001fef9b = t432;
    *(uint8_t*)0x7fff001fef9a = t433;
    *(uint8_t*)0x7fff001fef99 = t434;
    *(uint64_t*)0x7fff001fef98 = v6604;

    // 0x14222e8ca: mov qword ptr [rdi + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t435;
    *(uint8_t*)0x7fff001fefb6 = t436;
    *(uint8_t*)0x7fff001fefb5 = t437;
    *(uint8_t*)0x7fff001fefb4 = t438;
    *(uint8_t*)0x7fff001fefb3 = t439;
    *(uint8_t*)0x7fff001fefb2 = t440;
    *(uint8_t*)0x7fff001fefb1 = t441;
    *(uint64_t*)0x7fff001fefb0 = v7381;

    // 0x14222e97a: mov ebx, ecx
    *(bytes<0>*)<sym> = t442;

    // 0x14222e97f: mov r10d, edi
    *(bytes<0>*)<sym> = t443;

    // 0x14222e9ad: mov dword ptr [r13 + 0x198], r10d
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint32_t*)0x7fff001fefd8 = 0x0;

    // 0x14222e9e9: sub ecx, edx
    *(bytes<0>*)<sym> = t444;

    // 0x14222e9ef: sub edi, edx
    *(bytes<0>*)<sym> = t445;

    // 0x14222ea07: mov dword ptr [r13 + 0x19c], edi
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x5;
    *(uint8_t*)0x7fff001fefdc = 0x70;
    *(uint32_t*)0x7fff001fefdc = 0x570;

    // 0x14222ea34: mov dword ptr [r13 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefe0 = 0x0;
    *(uint32_t*)0x7fff001fefe0 = 0x0;

    // 0x14222ea81: mov dword ptr [r13 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x49;
    *(uint8_t*)0x7fff001fefe5 = 0x15;
    *(uint8_t*)0x7fff001fefe4 = 0x85;
    *(uint32_t*)0x7fff001fefe4 = 0x40491585;

    // 0x14222ea98: mov dword ptr [r13 + 0x1a8], edx
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint32_t*)0x7fff001fefe8 = 0x1;
```
