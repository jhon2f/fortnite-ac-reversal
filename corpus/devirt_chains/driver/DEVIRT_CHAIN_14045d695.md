# Devirtualized pseudocode — chain driver_14045d695

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045d695` |
| seed | `0x81d25a3c4fc4571f` |
| insns_emulated | `3752` |
| expected_insns | `1092` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x144c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1038 |
| raw mem_writes | 6382 |
| stmts after lifting | 2308 |
| constant-only writes before fold | 1057 |
| constant-only writes after fold  | 1057 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 520 |
| CSE duplicate RHS avoided | 73 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x144e
```

## CSE common sub-expressions

```
    t1 = (v3039 * v3037)
    t2 = (v3058 ^ v3056)
    t3 = (v3073 * v3056)
    t4 = (v3084 >> 0x3c)
    t5 = (v3093 >> 0x20)
    t6 = (v3095 >> (zext<64>(extract<7:0>(v3086)) & 0x3f))
    t7 = (v3060 ^ v3109)
    t8 = (v3111 * v3109)
    t9 = (v3122 >> 0x3c)
   t10 = (v3131 >> 0x20)
   t11 = (v3133 >> (zext<64>(extract<7:0>(v3124)) & 0x3f))
   t12 = zext<?>(v3147)
   t13 = zext<?>(v3155)
   t14 = zext<?>(v3160)
   t15 = zext<?>(v3168)
   t16 = zext<?>(v3173)
   t17 = (v3194 * v3181)
   t18 = zext<?>(v3202)
   t19 = zext<?>(v3210)
   t20 = zext<?>(v3218)
   t21 = zext<?>(v3227)
   t22 = zext<?>(v3232)
   t23 = zext<?>(v3241)
   t24 = (v3408 * v3242)
   t25 = (v3391 + v3410)
   t26 = (v3455 * v3037)
   t27 = (v3461 & v3444)
   t28 = (v3477 >> 0x25)
   t29 = zext<?>(v3494)
   t30 = (v3495 << 0x25)
   t31 = (v3503 | v3463)
   t32 = (v3517 - v3510)
   t33 = (v3674 & v3444)
   t34 = zext<?>(v3704)
   t35 = (v3705 << 0x25)
   t36 = (v3713 | v3682)
   t37 = zext<?>(v3751)
   t38 = (v3785 - v3720)
   t39 = zext<?>(v3801)
   t40 = zext<?>(v3809)
   t41 = zext<?>(v3817)
   t42 = zext<?>(v3832)
   t43 = zext<?>(v3846)
   t44 = zext<?>(v3856)
   t45 = concat(0x0, (((~(v3882) & ~(v3886)) == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3907)
   t47 = zext<?>(v3918)
   t48 = zext<?>(v3942)
   t49 = zext<?>(v3950)
   t50 = zext<?>(v3958)
   t51 = zext<?>(v3975)
   t52 = zext<?>(v3978)
   t53 = concat(extract<63:8>(v3857), (((~(v3995) & ~(v3999)) == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v4003)
   t55 = concat(extract<63:8>(v4004), ((v4017 == 1) ? 0x1 : 0x0))
   t56 = concat(0x0, ((((~(v3882) & ~(v3886)) == 1) ? 0x1 : 0x0) & ((v4017 == 1) ? 0x1 : 0x0)))
   t57 = concat(0x0, (((((~(v3882) & ~(v3886)) == 1) ? 0x1 : 0x0) & ((v4017 == 1) ? 0x1 : 0x0)) | (((~(v3995) & ~(v3999)) == 1) ? 0x1 : 0x0)))
   t58 = concat(extract<63:8>(v3857), 0x0)
   t59 = concat(extract<63:8>(v3919), 0x1)
   t60 = concat(extract<63:8>(v3979), extract<7:0>(v3978))
   t61 = concat(extract<63:8>(v3979), (extract<7:0>(v3978) + (((((~(v3882) & ~(v3886)) == 1) ? 0x1 : 0x0) & ((v4017 == 1) ? 0x1 : 0x0)) | (((~(v3995) & ~(v3999)) == 1) ? 0x1 : 0x0))))
   t62 = zext<?>(v4117)
   t63 = zext<?>(v4120)
   t64 = zext<?>(v4128)
   t65 = zext<?>(v4136)
   t66 = (v4166 ^ v4162)
   t67 = (v4168 * v4162)
   t68 = (v4179 >> 0x3c)
   t69 = (v4188 >> 0x20)
   t70 = (v4190 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t71 = (v4197 ^ v4175)
   t72 = (v4214 * v4162)
   t73 = (v4227 ^ v4225)
   t74 = (v4231 * v4225)
   t75 = (v4242 >> 0x3c)
   t76 = (v4251 >> 0x20)
   t77 = (v4253 >> (zext<64>(extract<7:0>(v4244)) & 0x3f))
   t78 = (v4260 ^ v4238)
   t79 = (v4267 * v4225)
   t80 = (v4274 ^ v4221)
   t81 = (v4285 ^ v4278)
   t82 = (v4296 ^ v4294)
   t83 = (v4298 * v4294)
   t84 = (v4309 >> 0x3c)
   t85 = (v4318 >> 0x20)
   t86 = (v4320 >> (zext<64>(extract<7:0>(v4311)) & 0x3f))
   t87 = (v4327 ^ v4305)
   t88 = (v4334 * v4294)
   t89 = (v4341 ^ v4221)
   t90 = (v4352 ^ v4345)
   t91 = (v4354 | v4287)
   t92 = concat(0x0, ((v4393 == 1) ? 0x1 : 0x0))
   t93 = (v4229 ^ v4408)
   t94 = (v4410 * v4408)
   t95 = (v4421 >> 0x3c)
   t96 = (v4430 >> 0x20)
   t97 = (v4432 >> (zext<64>(extract<7:0>(v4423)) & 0x3f))
   t98 = (v4439 ^ v4417)
   t99 = (v4446 * v4408)
  t100 = (v4453 ^ v4221)
  t101 = (v4464 ^ v4457)
  t102 = concat(0x0, ((v4471 == 1) ? 0x1 : 0x0))
  t103 = zext<?>(v4488)
  t104 = (v4373 * v4496)
  t105 = (v4550 - v4536)
  t106 = (v4536 + v4361)
  t107 = (v4528 * v4496)
  t108 = (v4591 - v4578)
  t109 = (v4607 + v4599)
  t110 = (v4676 - v4578)
  t111 = (v4578 + v4631)
  t112 = (v4684 - v4631)
  t113 = (v4702 - v4692)
  t114 = (v4692 + v2782)
  t115 = (v4712 + 0xfffffffffffffec0)
  t116 = (v4742 + v4734)
  t117 = (v4752 & v4763)
  t118 = (v4763 >> 0x26)
  t119 = (v4810 * v4812)
  t120 = (v4812 * v4831)
  t121 = (v4887 >> 0x20)
  t122 = (v4906 & v4964)
  t123 = (v4939 >> 0x21)
  t124 = zext<?>(v4995)
  t125 = (v4908 & v4964)
  t126 = (v5019 << 0x21)
  t127 = (v5027 | v5004)
  t128 = (v5061 + v4833)
  t129 = (v5034 + v4833)
  t130 = (v5069 - v5081)
  t131 = (v5093 + v5085)
  t132 = (v5081 + v4818)
  t133 = (v5125 ^ v5123)
  t134 = (v5127 * v5123)
  t135 = (v5138 >> 0x3c)
  t136 = (v5147 >> 0x20)
  t137 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
  t138 = (v5156 ^ v5134)
  t139 = (v5174 * v5123)
  t140 = (v5181 ^ v4221)
  t141 = (v5392 + v5192)
  t142 = (v5524 ^ v5520)
  t143 = (v5526 * v5520)
  t144 = (v5537 >> 0x3c)
  t145 = (v5546 >> 0x20)
  t146 = (v5548 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
  t147 = (v5555 ^ v5533)
  t148 = (v5580 * v5520)
  t149 = (v5593 ^ v5591)
  t150 = (v5595 * v5591)
  t151 = (v5606 >> 0x3c)
  t152 = (v5615 >> 0x20)
  t153 = (v5617 >> (zext<64>(extract<7:0>(v5608)) & 0x3f))
  t154 = (v5624 ^ v5602)
  t155 = (v5631 * v5591)
  t156 = (v5587 ^ v5638)
  t157 = (v5649 ^ v5642)
  t158 = (v5660 ^ v5658)
  t159 = (v5662 * v5658)
  t160 = (v5673 >> 0x3c)
  t161 = (v5682 >> 0x20)
  t162 = (v5684 >> (zext<64>(extract<7:0>(v5675)) & 0x3f))
  t163 = (v5691 ^ v5669)
  t164 = (v5698 * v5658)
  t165 = (v5705 ^ v5638)
  t166 = (v5718 ^ v5716)
  t167 = (v5720 * v5716)
  t168 = (v5731 >> 0x3c)
  t169 = (v5740 >> 0x20)
  t170 = (v5742 >> (zext<64>(extract<7:0>(v5733)) & 0x3f))
  t171 = (v5756 ^ v5709)
  t172 = (v5758 | v5651)
  t173 = (v5749 ^ v5727)
  t174 = (v5772 * v5716)
  t175 = (v5779 ^ v5638)
  t176 = (v5790 ^ v5783)
  t177 = (v5394 * v5562)
  t178 = (v5825 - v5799)
  t179 = (v5792 | v5765)
  t180 = concat(0x0, ((v5851 == 1) ? 0x1 : 0x0))
  t181 = (v5857 ^ v5855)
  t182 = (v5859 * v5855)
  t183 = (v5870 >> 0x3c)
  t184 = (v5879 >> 0x20)
  t185 = (v5881 >> (zext<64>(extract<7:0>(v5872)) & 0x3f))
  t186 = zext<?>(v5895)
  t187 = (v5888 ^ v5866)
  t188 = (v5914 * v5855)
  t189 = (v5921 ^ v5638)
  t190 = (v5835 + v5799)
  t191 = (v5951 - v5943)
  t192 = (v5961 + v5953)
  t193 = (v5963 * v5896)
  t194 = (v5971 + v5943)
  t195 = (v6259 - v5975)
  t196 = (v6386 - v5975)
  t197 = (v6404 + v6396)
  t198 = (v6418 ^ v6414)
  t199 = (v6420 * v6414)
  t200 = (v6431 >> 0x3c)
  t201 = (v6440 >> 0x20)
  t202 = (v6442 >> (zext<64>(extract<7:0>(v6433)) & 0x3f))
  t203 = (v6449 ^ v6427)
  t204 = (v6465 ^ v6463)
  t205 = (v6469 * v6463)
  t206 = (v6480 >> 0x3c)
  t207 = (v6489 >> 0x20)
  t208 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
  t209 = (v6456 * v6414)
  t210 = (v6498 ^ v6476)
  t211 = (v6509 * v6463)
  t212 = (v6505 ^ v6516)
  t213 = (v6529 ^ v6527)
  t214 = (v6531 * v6527)
  t215 = (v6542 >> 0x3c)
  t216 = (v6551 >> 0x20)
  t217 = (v6553 >> (zext<64>(extract<7:0>(v6544)) & 0x3f))
  t218 = (v6567 ^ v6520)
  t219 = (v6560 ^ v6538)
  t220 = (v6576 * v6527)
  t221 = (v6583 ^ v6516)
  t222 = (v6594 ^ v6587)
  t223 = (v6596 | v6569)
  t224 = (v6612 ^ v6610)
  t225 = (v6614 * v6610)
  t226 = (v6625 >> 0x3c)
  t227 = (v6634 >> 0x20)
  t228 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
  t229 = (v6643 ^ v6621)
  t230 = (v6650 * v6610)
  t231 = (v6657 ^ v6516)
  t232 = (v6668 ^ v6661)
  t233 = (v6704 - v6683)
  t234 = (v6683 + v3261)
  t235 = (v6670 | v6603)
  t236 = concat(0x0, ((v6752 == 1) ? 0x1 : 0x0))
  t237 = (v6778 - v6467)
  t238 = (v6467 ^ v6788)
  t239 = (v6792 * v6788)
  t240 = (v6803 >> 0x3c)
  t241 = (v6812 >> 0x20)
  t242 = (v6814 >> (zext<64>(extract<7:0>(v6805)) & 0x3f))
  t243 = (v6859 + v6790)
  t244 = (v6821 ^ v6799)
  t245 = (v6871 * v6788)
  t246 = (v6878 ^ v6516)
  t247 = (v6882 - v5975)
  t248 = (v6921 + v6913)
  t249 = (v6960 - v6967)
  t250 = (v6977 + v6969)
  t251 = (v6989 - v6967)
  t252 = (v7025 + v6991)
  t253 = (v6979 * v5562)
  t254 = (v7027 - v7043)
  t255 = (v7035 - v7043)
  t256 = (v7043 + v7057)
  t257 = (v7061 - v7057)
  t258 = (v6987 - v7069)
  t259 = (v7069 + v6967)
  t260 = (v7123 * v7079)
  t261 = (v7071 - v7130)
  t262 = (v7079 - v7130)
  t263 = (v7087 + v7130)
  t264 = (v7180 + v7172)
  t265 = (v7224 * v7204)
  t266 = (v7321 | v4388)
  t267 = concat(0x0, ((v7328 == 0) ? 0x1 : 0x0))
  t268 = zext<?>(v7378)
  t269 = (v7408 | v7055)
  t270 = (v7426 | v7379)
  t271 = (v7395 * v7433)
  t272 = (v7440 + v2809)
  t273 = (v7463 * v3242)
  t274 = (v7379 | v7469)
  t275 = (v7501 * v7508)
  t276 = (v7465 + v7510)
  t277 = (v7524 & v7522)
  t278 = (v7491 & v7522)
  t279 = (v7480 >> 0x22)
  t280 = zext<?>(v7556)
  t281 = zext<?>(v7572)
  t282 = zext<?>(v7596)
  t283 = (v7597 << 0x22)
  t284 = (v7619 + v7612)
  t285 = (v7621 - v7510)
  t286 = (v7637 - v7510)
  t287 = (v7700 * v7708)
  t288 = (v7716 - v7710)
  t289 = (v7734 + v7710)
  t290 = -(v7738)
  t291 = (v7761 * v7746)
  t292 = (v7769 + v7753)
  t293 = (v7794 * v3352)
  t294 = (v7801 * v7433)
  t295 = (v7805 + v4814)
  t296 = (v7828 - v7612)
  t297 = (v7838 + v7612)
  t298 = zext<?>(v7889)
  t299 = zext<?>(v7894)
  t300 = zext<?>(v7897)
  t301 = (v7906 * v7898)
  t302 = (v7912 * v7898)
  t303 = (v7887 + v7914)
  t304 = (v7918 * v7708)
  t305 = (v7914 - v7926)
  t306 = (v7938 + v7930)
  t307 = (v7469 * v7940)
  t308 = (v7948 - v7956)
  t309 = (v7940 - v7956)
  t310 = (v7926 + v7908)
  t311 = (v7992 + v7956)
  t312 = (v8035 + v5185)
  t313 = (v8037 * v7708)
  t314 = (v8049 - v8045)
  t315 = (v8059 + v8051)
  t316 = (v8061 * v8069)
  t317 = (v8045 + v8075)
  t318 = (v8077 + v8071)
  t319 = (v8093 - v8085)
  t320 = (v8103 + v8085)
  t321 = (v8181 * v7708)
  t322 = (v8187 * v7708)
  t323 = (v8193 + v8189)
  t324 = (v8189 - v8203)
  t325 = (v8215 * v8207)
  t326 = (v8207 - v8217)
  t327 = (v8231 + v8221)
  t328 = (v8253 + v8245)
  t329 = (v8183 + v2945)
  t330 = (v8267 + v8203)
  t331 = (v8275 + v8229)
  t332 = (v8307 + v8299)
  t333 = (v8309 + v6937)
  t334 = extract<63:56>(v2048)
  t335 = extract<55:48>(v2048)
  t336 = extract<47:40>(v2048)
  t337 = extract<39:32>(v2048)
  t338 = extract<31:24>(v2048)
  t339 = extract<23:16>(v2048)
  t340 = extract<15:8>(v2048)
  t341 = extract<63:56>(v2050)
  t342 = extract<55:48>(v2050)
  t343 = extract<47:40>(v2050)
  t344 = extract<39:32>(v2050)
  t345 = extract<31:24>(v2050)
  t346 = extract<23:16>(v2050)
  t347 = extract<15:8>(v2050)
  t348 = extract<63:56>(v2054)
  t349 = extract<55:48>(v2054)
  t350 = extract<47:40>(v2054)
  t351 = extract<39:32>(v2054)
  t352 = extract<31:24>(v2054)
  t353 = extract<23:16>(v2054)
  t354 = extract<15:8>(v2054)
  t355 = extract<63:56>(v2058)
  t356 = extract<55:48>(v2058)
  t357 = extract<47:40>(v2058)
  t358 = extract<39:32>(v2058)
  t359 = extract<31:24>(v2058)
  t360 = extract<23:16>(v2058)
  t361 = extract<15:8>(v2058)
  t362 = extract<63:56>(v2056)
  t363 = extract<55:48>(v2056)
  t364 = extract<47:40>(v2056)
  t365 = extract<39:32>(v2056)
  t366 = extract<31:24>(v2056)
  t367 = extract<23:16>(v2056)
  t368 = extract<15:8>(v2056)
  t369 = extract<63:56>(v2051)
  t370 = extract<55:48>(v2051)
  t371 = extract<47:40>(v2051)
  t372 = extract<39:32>(v2051)
  t373 = extract<31:24>(v2051)
  t374 = extract<23:16>(v2051)
  t375 = extract<15:8>(v2051)
  t376 = extract<63:56>(v2053)
  t377 = extract<55:48>(v2053)
  t378 = extract<47:40>(v2053)
  t379 = extract<39:32>(v2053)
  t380 = extract<31:24>(v2053)
  t381 = extract<23:16>(v2053)
  t382 = extract<15:8>(v2053)
  t383 = extract<63:56>(v2055)
  t384 = extract<55:48>(v2055)
  t385 = extract<47:40>(v2055)
  t386 = extract<39:32>(v2055)
  t387 = extract<31:24>(v2055)
  t388 = extract<23:16>(v2055)
  t389 = extract<15:8>(v2055)
  t390 = extract<63:56>(v2057)
  t391 = extract<55:48>(v2057)
  t392 = extract<47:40>(v2057)
  t393 = extract<39:32>(v2057)
  t394 = extract<31:24>(v2057)
  t395 = extract<23:16>(v2057)
  t396 = extract<15:8>(v2057)
  t397 = extract<63:56>(v2403)
  t398 = extract<55:48>(v2403)
  t399 = extract<47:40>(v2403)
  t400 = extract<39:32>(v2403)
  t401 = extract<31:24>(v2403)
  t402 = extract<23:16>(v2403)
  t403 = extract<15:8>(v2403)
  t404 = extract<63:56>(v2059)
  t405 = extract<55:48>(v2059)
  t406 = extract<47:40>(v2059)
  t407 = extract<39:32>(v2059)
  t408 = extract<31:24>(v2059)
  t409 = extract<23:16>(v2059)
  t410 = extract<15:8>(v2059)
  t411 = extract<63:56>(v2049)
  t412 = extract<55:48>(v2049)
  t413 = extract<47:40>(v2049)
  t414 = extract<39:32>(v2049)
  t415 = extract<31:24>(v2049)
  t416 = extract<23:16>(v2049)
  t417 = extract<15:8>(v2049)
  t418 = extract<63:56>(v3037)
  t419 = extract<55:48>(v3037)
  t420 = extract<47:40>(v3037)
  t421 = extract<39:32>(v3037)
  t422 = extract<31:24>(v3037)
  t423 = extract<23:16>(v3037)
  t424 = extract<15:8>(v3037)
  t425 = extract<63:56>(v3041)
  t426 = extract<55:48>(v3041)
  t427 = extract<47:40>(v3041)
  t428 = extract<39:32>(v3041)
  t429 = extract<31:24>(v3041)
  t430 = extract<23:16>(v3041)
  t431 = extract<15:8>(v3041)
  t432 = (extract<31:0>(v3080) ^ extract<31:0>(v3102))
  t433 = (0x975a7447 * v3147)
  t434 = (extract<31:0>(v3118) ^ extract<31:0>(v3140))
  t435 = (0xa8b5124f * v3160)
  t436 = (v3168 ^ v3155)
  t437 = extract<63:56>(v3181)
  t438 = extract<55:48>(v3181)
  t439 = extract<47:40>(v3181)
  t440 = extract<39:32>(v3181)
  t441 = extract<31:24>(v3181)
  t442 = extract<23:16>(v3181)
  t443 = extract<15:8>(v3181)
  t444 = (v3173 ^ 0x729d5947)
  t445 = (v3173 ^ 0x71812195)
  t446 = (v3210 + 0xc5515de5)
  t447 = (v3218 * extract<31:0>(v3196))
  t448 = (v3227 + v3202)
  t449 = (v3232 + 0x40ba44a)
  t450 = extract<63:56>(v3242)
  t451 = extract<55:48>(v3242)
  t452 = extract<47:40>(v3242)
  t453 = extract<39:32>(v3242)
  t454 = extract<31:24>(v3241)
  t455 = extract<23:16>(v3241)
  t456 = extract<15:8>(v3241)
  t457 = extract<63:56>(v3274)
  t458 = extract<55:48>(v3274)
  t459 = extract<47:40>(v3274)
  t460 = extract<39:32>(v3274)
  t461 = extract<31:24>(v3274)
  t462 = extract<23:16>(v3274)
  t463 = extract<15:8>(v3274)
  t464 = extract<63:56>(v3300)
  t465 = extract<55:48>(v3300)
  t466 = extract<47:40>(v3300)
  t467 = extract<39:32>(v3300)
  t468 = extract<31:24>(v3300)
  t469 = extract<23:16>(v3300)
  t470 = extract<15:8>(v3300)
  t471 = extract<63:56>(v3313)
  t472 = extract<55:48>(v3313)
  t473 = extract<47:40>(v3313)
  t474 = extract<39:32>(v3313)
  t475 = extract<31:24>(v3313)
  t476 = extract<23:16>(v3313)
  t477 = extract<15:8>(v3313)
  t478 = extract<63:56>(v3339)
  t479 = extract<55:48>(v3339)
  t480 = extract<47:40>(v3339)
  t481 = extract<39:32>(v3339)
  t482 = extract<31:24>(v3339)
  t483 = extract<23:16>(v3339)
  t484 = extract<15:8>(v3339)
  t485 = extract<63:56>(v3352)
  t486 = extract<55:48>(v3352)
  t487 = extract<47:40>(v3352)
  t488 = extract<39:32>(v3352)
  t489 = extract<31:24>(v3352)
  t490 = extract<23:16>(v3352)
  t491 = extract<15:8>(v3352)
  t492 = extract<63:56>(v3365)
  t493 = extract<55:48>(v3365)
  t494 = extract<47:40>(v3365)
  t495 = extract<39:32>(v3365)
  t496 = extract<31:24>(v3365)
  t497 = extract<23:16>(v3365)
  t498 = extract<15:8>(v3365)
  t499 = extract<63:56>(v3378)
  t500 = extract<55:48>(v3378)
  t501 = extract<47:40>(v3378)
  t502 = extract<39:32>(v3378)
  t503 = extract<31:24>(v3378)
  t504 = extract<23:16>(v3378)
  t505 = extract<15:8>(v3378)
  t506 = extract<63:56>(v3410)
  t507 = extract<55:48>(v3410)
  t508 = extract<47:40>(v3410)
  t509 = extract<39:32>(v3410)
  t510 = extract<31:24>(v3410)
  t511 = extract<23:16>(v3410)
  t512 = extract<15:8>(v3410)
  t513 = extract<63:56>(v3425)
  t514 = extract<55:48>(v3425)
  t515 = extract<47:40>(v3425)
  t516 = extract<39:32>(v3425)
  t517 = extract<31:24>(v3425)
  t518 = extract<23:16>(v3425)
  t519 = extract<15:8>(v3425)
  t520 = (extract<31:0>(v3479) + zext<?>(v3488))
  t521 = (extract<31:0>(v3479) + zext<?>(v3698))
  t522 = extract<31:0>(v3196)
  t523 = (extract<31:0>(v3196) & 0xfff)
  t524 = (v3751 & 0xfff)
  t525 = extract<31:0>(v3731)
  t526 = extract<63:56>(v3731)
  t527 = extract<55:48>(v3731)
  t528 = extract<47:40>(v3731)
  t529 = extract<39:32>(v3731)
  t530 = extract<31:24>(v3731)
  t531 = extract<23:16>(v3731)
  t532 = extract<15:8>(v3731)
  t533 = (v3832 >> 0xc)
  t534 = (v3846 & 0xfff)
  t535 = (extract<15:0>(v3801) - extract<15:0>(v3809))
  t536 = (v3846 + extract<31:0>(v3888))
  t537 = (v3907 & 0xfff)
  t538 = (0xfff & v3907)
  t539 = (v3907 << 0xc)
  t540 = (v3950 | v3817)
  t541 = (v3975 >> 0x18)
  t542 = (extract<15:0>(v3856) - extract<15:0>(v3918))
  t543 = extract<31:0>(v3888)
  t544 = (v4003 & 0xfff)
  t545 = (extract<7:0>(v3978) + (((((~(v3882) & ~(v3886)) == 1) ? 0x1 : 0x0) & ((v4017 == 1) ? 0x1 : 0x0)) | (((~(v3995) & ~(v3999)) == 1) ? 0x1 : 0x0)))
  t546 = zext<?>(v4116)
  t547 = (v4117 << 0x18)
  t548 = (v3958 & 0xffffff)
  t549 = (v4128 | v4120)
  t550 = extract<31:24>(v4136)
  t551 = extract<23:16>(v4136)
  t552 = extract<15:8>(v4136)
  t553 = extract<63:56>(v4388)
  t554 = extract<55:48>(v4388)
  t555 = extract<47:40>(v4388)
  t556 = extract<39:32>(v4388)
  t557 = extract<31:24>(v4388)
  t558 = extract<23:16>(v4388)
  t559 = extract<15:8>(v4388)
  t560 = extract<63:56>(v4466)
  t561 = extract<55:48>(v4466)
  t562 = extract<47:40>(v4466)
  t563 = extract<39:32>(v4466)
  t564 = extract<31:24>(v4466)
  t565 = extract<23:16>(v4466)
  t566 = extract<15:8>(v4466)
  t567 = (extract<31:0>(v4486) & extract<31:0>(v4406))
  t568 = extract<63:56>(v4489)
  t569 = extract<55:48>(v4489)
  t570 = extract<47:40>(v4489)
  t571 = extract<39:32>(v4489)
  t572 = extract<31:24>(v4488)
  t573 = extract<23:16>(v4488)
  t574 = extract<15:8>(v4488)
  t575 = extract<63:56>(v4814)
  t576 = extract<55:48>(v4814)
  t577 = extract<47:40>(v4814)
  t578 = extract<39:32>(v4814)
  t579 = extract<31:24>(v4814)
  t580 = extract<23:16>(v4814)
  t581 = extract<15:8>(v4814)
  t582 = (extract<31:0>(v4980) + zext<?>(v4989))
  t583 = extract<63:56>(v5034)
  t584 = extract<55:48>(v5034)
  t585 = extract<47:40>(v5034)
  t586 = extract<39:32>(v5034)
  t587 = extract<31:24>(v5034)
  t588 = extract<23:16>(v5034)
  t589 = extract<15:8>(v5034)
  t590 = extract<63:56>(v5115)
  t591 = extract<55:48>(v5115)
  t592 = extract<47:40>(v5115)
  t593 = extract<39:32>(v5115)
  t594 = extract<31:24>(v5115)
  t595 = extract<23:16>(v5115)
  t596 = extract<15:8>(v5115)
  t597 = extract<63:56>(v5185)
  t598 = extract<55:48>(v5185)
  t599 = extract<47:40>(v5185)
  t600 = extract<39:32>(v5185)
  t601 = extract<31:24>(v5185)
  t602 = extract<23:16>(v5185)
  t603 = extract<15:8>(v5185)
  t604 = extract<63:56>(v5562)
  t605 = extract<55:48>(v5562)
  t606 = extract<47:40>(v5562)
  t607 = extract<39:32>(v5562)
  t608 = (extract<31:0>(v5853) & 0x1)
  t609 = extract<63:56>(v5896)
  t610 = extract<55:48>(v5896)
  t611 = extract<47:40>(v5896)
  t612 = extract<39:32>(v5896)
  t613 = extract<31:24>(v5895)
  t614 = extract<23:16>(v5895)
  t615 = extract<15:8>(v5895)
  t616 = extract<63:56>(v5925)
  t617 = extract<55:48>(v5925)
  t618 = extract<47:40>(v5925)
  t619 = extract<39:32>(v5925)
  t620 = extract<31:24>(v5925)
  t621 = extract<23:16>(v5925)
  t622 = extract<15:8>(v5925)
  t623 = extract<63:56>(v6937)
  t624 = extract<55:48>(v6937)
  t625 = extract<47:40>(v6937)
  t626 = extract<39:32>(v6937)
  t627 = extract<31:24>(v6937)
  t628 = extract<23:16>(v6937)
  t629 = extract<15:8>(v6937)
  t630 = extract<63:56>(v7194)
  t631 = extract<55:48>(v7194)
  t632 = extract<47:40>(v7194)
  t633 = extract<39:32>(v7194)
  t634 = extract<31:24>(v7194)
  t635 = extract<23:16>(v7194)
  t636 = extract<15:8>(v7194)
  t637 = extract<63:56>(v6863)
  t638 = extract<55:48>(v6863)
  t639 = extract<47:40>(v6863)
  t640 = extract<39:32>(v6863)
  t641 = extract<31:24>(v6863)
  t642 = extract<23:16>(v6863)
  t643 = extract<15:8>(v6863)
  t644 = extract<63:56>(v7279)
  t645 = extract<55:48>(v7279)
  t646 = extract<47:40>(v7279)
  t647 = extract<39:32>(v7279)
  t648 = extract<31:24>(v7279)
  t649 = extract<23:16>(v7279)
  t650 = extract<15:8>(v7279)
  t651 = (extract<31:0>(v7376) & 0x1)
  t652 = extract<63:56>(v7444)
  t653 = extract<55:48>(v7444)
  t654 = extract<47:40>(v7444)
  t655 = extract<39:32>(v7444)
  t656 = extract<31:24>(v7444)
  t657 = extract<23:16>(v7444)
  t658 = extract<15:8>(v7444)
  t659 = extract<31:0>(v7547)
  t660 = (v7533 - v7526)
  t661 = (extract<31:0>(v7547) + zext<?>(v7566))
  t662 = (v7572 - (v7556 + zext<?>(v7590)))
  t663 = extract<63:56>(v7675)
  t664 = extract<55:48>(v7675)
  t665 = extract<47:40>(v7675)
  t666 = extract<39:32>(v7675)
  t667 = extract<31:24>(v7675)
  t668 = extract<23:16>(v7675)
  t669 = extract<15:8>(v7675)
  t670 = extract<63:56>(v7773)
  t671 = extract<55:48>(v7773)
  t672 = extract<47:40>(v7773)
  t673 = extract<39:32>(v7773)
  t674 = extract<31:24>(v7773)
  t675 = extract<23:16>(v7773)
  t676 = extract<15:8>(v7773)
  t677 = extract<63:56>(v7809)
  t678 = extract<55:48>(v7809)
  t679 = extract<47:40>(v7809)
  t680 = extract<39:32>(v7809)
  t681 = extract<31:24>(v7809)
  t682 = extract<23:16>(v7809)
  t683 = extract<15:8>(v7809)
  t684 = extract<63:56>(v7842)
  t685 = extract<55:48>(v7842)
  t686 = extract<47:40>(v7842)
  t687 = extract<39:32>(v7842)
  t688 = extract<31:24>(v7842)
  t689 = extract<23:16>(v7842)
  t690 = extract<15:8>(v7842)
  t691 = (0xfe60f97d * extract<31:0>(v7887))
  t692 = extract<31:0>((v7865 + v7890))
  t693 = (v7894 + 0x50b4a2c3)
  t694 = extract<63:56>(v8016)
  t695 = extract<55:48>(v8016)
  t696 = extract<47:40>(v8016)
  t697 = extract<39:32>(v8016)
  t698 = extract<31:24>(v8016)
  t699 = extract<23:16>(v8016)
  t700 = extract<15:8>(v8016)
  t701 = extract<63:56>(v8119)
  t702 = extract<55:48>(v8119)
  t703 = extract<47:40>(v8119)
  t704 = extract<39:32>(v8119)
  t705 = extract<31:24>(v8119)
  t706 = extract<23:16>(v8119)
  t707 = extract<15:8>(v8119)
  t708 = extract<7:0>(v8383)
  t709 = (0x2 * extract<7:0>(v8383))
  t710 = (0x3 * extract<7:0>(v8383))
  t711 = (0x4 * extract<7:0>(v8383))
  t712 = (0x5 * extract<7:0>(v8383))
  t713 = (0x6 * extract<7:0>(v8383))
  t714 = (0x7 * extract<7:0>(v8383))
  t715 = (0x8 * extract<7:0>(v8383))
  t716 = (0x9 * extract<7:0>(v8383))
  t717 = (0xa * extract<7:0>(v8383))
  t718 = (0xb * extract<7:0>(v8383))
  t719 = (0xc * extract<7:0>(v8383))
  t720 = (0xd * extract<7:0>(v8383))
  t721 = (0xe * extract<7:0>(v8383))
  t722 = (0xf * extract<7:0>(v8383))
  t723 = (0x10 * extract<7:0>(v8383))
  t724 = (0x11 * extract<7:0>(v8383))
  t725 = (0x12 * extract<7:0>(v8383))
  t726 = (0x13 * extract<7:0>(v8383))
  t727 = (0x14 * extract<7:0>(v8383))
  t728 = (0x15 * extract<7:0>(v8383))
  t729 = (0x16 * extract<7:0>(v8383))
  t730 = (0x17 * extract<7:0>(v8383))
  t731 = (0x18 * extract<7:0>(v8383))
  t732 = (0x19 * extract<7:0>(v8383))
  t733 = (0x1a * extract<7:0>(v8383))
  t734 = (0x1b * extract<7:0>(v8383))
  t735 = (0x1c * extract<7:0>(v8383))
  t736 = (0x1d * extract<7:0>(v8383))
  t737 = (0x1e * extract<7:0>(v8383))
  t738 = (0x1f * extract<7:0>(v8383))
  t739 = (0x20 * extract<7:0>(v8383))
  t740 = (0x21 * extract<7:0>(v8383))
  t741 = (0x22 * extract<7:0>(v8383))
  t742 = (0x23 * extract<7:0>(v8383))
  t743 = (0x24 * extract<7:0>(v8383))
  t744 = (0x25 * extract<7:0>(v8383))
  t745 = (0x26 * extract<7:0>(v8383))
  t746 = (0x27 * extract<7:0>(v8383))
  t747 = (0x28 * extract<7:0>(v8383))
  t748 = (0x29 * extract<7:0>(v8383))
  t749 = (0x2a * extract<7:0>(v8383))
  t750 = (0x2b * extract<7:0>(v8383))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141348edb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141916204: mov rbp, rsp
    rbp = v2770;

    // 0x14191620e: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14191621d: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141916233: mov r8, rax
    r8 = v2809;

    // 0x141916277: mov rcx, r9
    rcx = v2873;

    // 0x14191628a: imul rax, rsi
    rax = v2887;

    // 0x1419162b2: mov r10, rsi
    r10 = v2930;

    // 0x1419162b9: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1419162f8: add rdi, rsi
    rdi = v3017;

    // 0x1419162fb: mov r13, qword ptr [r12 + 8]
    r13 = v2048;

    // 0x14191630a: imul rcx, r13
    rcx = t1;

    // 0x14191631f: mov r8, rcx
    r8 = v3041;

    // 0x141916322: mov r11, rcx
    r11 = v3041;

    // 0x141916329: xor r8, rax
    r8 = t2;

    // 0x14191632c: imul r8, rax
    r8 = t3;

    // 0x141916330: mov rcx, r8
    rcx = v3080;

    // 0x141916333: shr rcx, 0x3c
    rcx = t4;

    // 0x141916337: mov r10, r8
    r10 = v3080;

    // 0x14191633a: shr r10, 0x20
    r10 = t5;

    // 0x14191633e: shr r10, cl
    r10 = t6;

    // 0x14191634b: xor r11, rsi
    r11 = t7;

    // 0x14191634e: imul r11, rsi
    r11 = t8;

    // 0x141916352: mov rcx, r11
    rcx = v3118;

    // 0x141916355: shr rcx, 0x3c
    rcx = t9;

    // 0x141916359: mov rbx, r11
    rbx = v3118;

    // 0x14191635c: shr rbx, 0x20
    rbx = t10;

    // 0x141916360: shr rbx, cl
    rbx = t11;

    // 0x141916363: xor r8d, r10d
    r8 = t12;

    // 0x141916366: imul eax, r8d
    rax = t13;

    // 0x14191636a: xor r11d, ebx
    r11 = t14;

    // 0x14191636d: imul esi, r11d
    rsi = t15;

    // 0x141916371: xor esi, eax
    rsi = t16;

    // 0x141916373: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14191638c: imul rbx, rax
    rbx = t17;

    // 0x141916390: mov eax, esi
    rax = t16;

    // 0x141916392: xor eax, 0x729d5947
    rax = t18;

    // 0x141916397: xor esi, 0x71812195
    rsi = t19;

    // 0x14191639d: add esi, 0xc5515de5
    rsi = t20;

    // 0x1419163a3: imul esi, ebx
    rsi = t21;

    // 0x1419163a6: add esi, eax
    rsi = t22;

    // 0x1419163a8: add esi, 0x40ba44a
    rsi = t23;

    // 0x1419163b5: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419163c0: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1419163d2: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1419163de: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1419163ea: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1419163f6: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141916402: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14191640e: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14191641a: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141916429: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141916450: imul rax, rsi
    rax = t24;

    // 0x14191645b: add rcx, rax
    rcx = t25;

    // 0x14191646f: mov rax, r11
    rax = v3395;

    // 0x14191647f: imul rsi, r13
    rsi = t26;

    // 0x141916483: lea r8, [r11 + rsi]
    r8 = v3457;

    // 0x141916487: and r8, rcx
    r8 = t27;

    // 0x14191648e: mov rdi, rsi
    rdi = v3457;

    // 0x141916491: shr rdi, 0x25
    rdi = t28;

    // 0x141916498: adc r11d, edi
    r11 = t29;

    // 0x14191649b: shl r11, 0x25
    r11 = t30;

    // 0x14191649f: or r11, r8
    r11 = t31;

    // 0x1419164a2: mov rax, r14
    rax = v2871;

    // 0x1419164a5: sub rax, r11
    rax = t32;

    // 0x1419164a8: mov r13, qword ptr [rbp - 8]
    r13 = v2852;

    // 0x1419164ac: imul rax, r13
    rax = v3519;

    // 0x1419164e5: imul r8, r13
    r8 = v3565;

    // 0x1419164e9: mov r11, r13
    r11 = v3527;

    // 0x14191650b: add rax, rdx
    rax = v3630;

    // 0x141916523: mov rax, rdx
    rax = v3652;

    // 0x141916529: add rsi, rdx
    rsi = v3457;

    // 0x14191652c: and rsi, rcx
    rsi = t33;

    // 0x141916536: adc edx, edi
    rdx = t34;

    // 0x141916538: shl rdx, 0x25
    rdx = t35;

    // 0x14191653c: or rdx, rsi
    rdx = t36;

    // 0x14191653f: mov rax, r10
    rax = v3533;

    // 0x141916544: mov r10, rbx
    r10 = v3196;

    // 0x141916551: lea r12d, [rax + rbx]
    r12 = t37;

    // 0x141916555: mov r13, rax
    r13 = v3727;

    // 0x14191655c: mov ecx, r12d
    rcx = t37;

    // 0x14191655f: sub r12d, edi
    r12 = t37;

    // 0x141916562: sub r12d, edi
    r12 = t37;

    // 0x141916565: mov r8, r14
    r8 = v2871;

    // 0x141916568: sub r8, rdx
    r8 = t38;

    // 0x14191656b: imul r8, r11
    r8 = v3787;

    // 0x141916575: and ebx, r9d
    rbx = t39;

    // 0x141916578: and ecx, r9d
    rcx = t40;

    // 0x14191657b: and r12d, r9d
    r12 = t41;

    // 0x141916582: mov eax, r10d
    rax = t42;

    // 0x14191658c: shr eax, 0xc
    rax = t43;

    // 0x14191658f: lea esi, [rax + r13]
    rsi = t43;

    // 0x141916593: and eax, r9d
    rax = t44;

    // 0x1419165a3: seta r11b
    r11 = t45;

    // 0x1419165b2: add esi, r11d
    rsi = t46;

    // 0x1419165b5: mov ecx, esi
    rcx = t46;

    // 0x1419165b7: and ecx, r9d
    rcx = t47;

    // 0x1419165ba: sub esi, r15d
    rsi = t46;

    // 0x1419165bd: sub esi, r14d
    rsi = t46;

    // 0x1419165c0: and r9d, esi
    r9 = t48;

    // 0x1419165c3: shl esi, 0xc
    rsi = t49;

    // 0x1419165c6: or esi, r12d
    rsi = t50;

    // 0x1419165c9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3727;

    // 0x1419165d0: mov r12d, r10d
    r12 = t51;

    // 0x1419165d3: shr r12d, 0x18
    r12 = t52;

    // 0x1419165dd: seta al
    rax = t53;

    // 0x1419165e0: add r13d, r11d
    r13 = t54;

    // 0x1419165ea: sete r13b
    r13 = t55;

    // 0x1419165ee: and r11b, r13b
    r11 = t56;

    // 0x1419165f1: or r11b, al
    r11 = t57;

    // 0x1419165f8: seta al
    rax = t58;

    // 0x141916608: sete cl
    rcx = t59;

    // 0x141916614: add r12b, bl
    r12 = t60;

    // 0x141916617: add r12b, r11b
    r12 = t61;

    // 0x14191661a: sub r12b, r14b
    r12 = t61;

    // 0x14191661d: movzx eax, r12b
    rax = t62;

    // 0x141916621: shl eax, 0x18
    rax = t63;

    // 0x141916624: and esi, 0xffffff
    rsi = t64;

    // 0x14191662a: or esi, eax
    rsi = t65;

    // 0x14191663a: mov r10, qword ptr [rbp - 0x28]
    r10 = v2805;

    // 0x14191664b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3041;

    // 0x14191664f: mov rsi, rdi
    rsi = v4164;

    // 0x141916652: xor rsi, rdx
    rsi = t66;

    // 0x141916655: imul rsi, rdx
    rsi = t67;

    // 0x141916659: mov rcx, rsi
    rcx = v4175;

    // 0x14191665c: shr rcx, 0x3c
    rcx = t68;

    // 0x141916660: mov r14, rsi
    r14 = v4175;

    // 0x141916663: shr r14, 0x20
    r14 = t69;

    // 0x141916667: shr r14, cl
    r14 = t70;

    // 0x141916677: xor r14, rsi
    r14 = t71;

    // 0x14191667a: imul r14, rdx
    r14 = t72;

    // 0x141916688: mov rdx, rdi
    rdx = v4164;

    // 0x14191668b: mov r8, rdi
    r8 = v4164;

    // 0x14191668e: xor rdx, rax
    rdx = t73;

    // 0x141916691: imul rdx, rax
    rdx = t74;

    // 0x141916695: mov rcx, rdx
    rcx = v4238;

    // 0x141916698: shr rcx, 0x3c
    rcx = t75;

    // 0x14191669c: mov rsi, rdx
    rsi = v4238;

    // 0x14191669f: shr rsi, 0x20
    rsi = t76;

    // 0x1419166a3: shr rsi, cl
    rsi = t77;

    // 0x1419166a6: xor rsi, rdx
    rsi = t78;

    // 0x1419166a9: imul rsi, rax
    rsi = t79;

    // 0x1419166ad: xor rsi, r14
    rsi = t80;

    // 0x1419166ba: xor rdi, rsi
    rdi = t81;

    // 0x1419166c7: mov rdx, r8
    rdx = v4229;

    // 0x1419166ca: xor rdx, rax
    rdx = t82;

    // 0x1419166cd: imul rdx, rax
    rdx = t83;

    // 0x1419166d1: mov rcx, rdx
    rcx = v4305;

    // 0x1419166d4: shr rcx, 0x3c
    rcx = t84;

    // 0x1419166d8: mov rsi, rdx
    rsi = v4305;

    // 0x1419166db: shr rsi, 0x20
    rsi = t85;

    // 0x1419166df: shr rsi, cl
    rsi = t86;

    // 0x1419166e2: xor rsi, rdx
    rsi = t87;

    // 0x1419166e5: imul rsi, rax
    rsi = t88;

    // 0x1419166e9: xor rsi, r14
    rsi = t89;

    // 0x1419166f6: xor rcx, rsi
    rcx = t90;

    // 0x141916700: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2809;

    // 0x14191670c: or rcx, rdi
    rcx = t91;

    // 0x141916716: sete al
    rax = t92;

    // 0x141916723: xor r8, rdi
    r8 = t93;

    // 0x141916726: imul r8, rdi
    r8 = t94;

    // 0x14191672a: mov rcx, r8
    rcx = v4417;

    // 0x14191672d: shr rcx, 0x3c
    rcx = t95;

    // 0x141916731: mov rbx, r8
    rbx = v4417;

    // 0x141916734: shr rbx, 0x20
    rbx = t96;

    // 0x141916738: shr rbx, cl
    rbx = t97;

    // 0x14191673b: xor rbx, r8
    rbx = t98;

    // 0x14191673e: imul rbx, rdi
    rbx = t99;

    // 0x141916742: xor rbx, r14
    rbx = t100;

    // 0x14191674f: xor rcx, rbx
    rcx = t101;

    // 0x14191675e: sete cl
    rcx = t102;

    // 0x141916761: and ecx, eax
    rcx = t103;

    // 0x141916763: mov rdi, rcx
    rdi = v4489;

    // 0x141916787: imul r9, rdi
    r9 = t104;

    // 0x141916795: mov rsi, r12
    rsi = v4542;

    // 0x141916798: sub rsi, r9
    rsi = t105;

    // 0x14191679b: add r9, rdx
    r9 = t106;

    // 0x14191679e: mov rax, qword ptr [rbp - 0xa0]
    rax = v2792;

    // 0x1419167a8: imul rcx, rdi
    rcx = t107;

    // 0x1419167bc: sub rdi, rcx
    rdi = t108;

    // 0x1419167c9: add rdx, rdi
    rdx = t109;

    // 0x1419167cc: mov r8, qword ptr [rbp - 8]
    r8 = v2852;

    // 0x1419167d0: imul rsi, r8
    rsi = v4552;

    // 0x1419167de: mov r13, qword ptr [rbp - 0x78]
    r13 = v3326;

    // 0x1419167e6: imul rdx, r8
    rdx = v4609;

    // 0x1419167fc: mov r11, rbx
    r11 = v4652;

    // 0x141916813: sub r8, rcx
    r8 = t110;

    // 0x141916816: lea rax, [rcx + rdx]
    rax = t111;

    // 0x14191681a: sub r8, rdx
    r8 = t112;

    // 0x14191681d: mov rcx, r12
    rcx = v4542;

    // 0x141916820: sub rcx, rax
    rcx = t113;

    // 0x141916823: lea rbx, [rax + rbp]
    rbx = t114;

    // 0x141916827: add rbx, -0x140
    rbx = t115;

    // 0x141916832: add rbx, rcx
    rbx = v4714;

    // 0x141916835: sub r8, rcx
    r8 = v4694;

    // 0x141916842: add r15, r8
    r15 = t116;

    // 0x14191684f: mov rdx, r13
    rdx = v4625;

    // 0x141916855: mov r12, qword ptr [rbp - 0x50]
    r12 = v3365;

    // 0x141916859: and rax, r12
    rax = t117;

    // 0x14191685c: mov rcx, r13
    rcx = v4625;

    // 0x141916867: shr r12, 0x26
    r12 = t118;

    // 0x14191686f: add r12, rcx
    r12 = v4781;

    // 0x141916872: mov r11, qword ptr [rbp - 0x20]
    r11 = v2930;

    // 0x141916884: mov r10, qword ptr [rbp - 0x80]
    r10 = v3352;

    // 0x141916888: imul rcx, r10
    rcx = t119;

    // 0x14191688c: mov r13, rcx
    r13 = v4814;

    // 0x14191689d: imul r10, rcx
    r10 = t120;

    // 0x1419168a4: mov r8, r12
    r8 = v4796;

    // 0x1419168af: add r12, rax
    r12 = v4837;

    // 0x1419168bc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3339;

    // 0x1419168c2: add rsi, rsi
    rsi = v4889;

    // 0x1419168c5: lea rax, [r12 + rcx]
    rax = v4887;

    // 0x1419168c9: mov rdx, rax
    rdx = v4904;

    // 0x1419168cc: sub rax, rsi
    rax = v4904;

    // 0x1419168d3: mov rdi, r12
    rdi = v4858;

    // 0x1419168dd: mov rsi, rcx
    rsi = v4887;

    // 0x1419168e0: shr rcx, 0x20
    rcx = t121;

    // 0x1419168e4: mov r8, r12
    r8 = v4858;

    // 0x1419168fb: and rdx, r9
    rdx = t122;

    // 0x1419168fe: shr rsi, 0x21
    rsi = t123;

    // 0x141916905: adc edi, esi
    rdi = t124;

    // 0x141916907: and rax, r9
    rax = t125;

    // 0x14191690d: sbb edi, r12d
    rdi = t124;

    // 0x141916910: shl rdi, 0x21
    rdi = t126;

    // 0x141916914: or rdi, rax
    rdi = t127;

    // 0x141916933: add rax, r10
    rax = t128;

    // 0x141916936: lea rcx, [rdi + r10]
    rcx = t129;

    // 0x14191693a: mov r12, qword ptr [rbp - 8]
    r12 = v2852;

    // 0x14191693e: imul rcx, r12
    rcx = v5077;

    // 0x141916942: sub rax, rcx
    rax = t130;

    // 0x14191694f: add rdx, rax
    rdx = t131;

    // 0x141916952: add rcx, r13
    rcx = t132;

    // 0x141916959: add rdx, rcx
    rdx = v5103;

    // 0x141916966: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3041;

    // 0x14191696a: xor rdi, rax
    rdi = t133;

    // 0x14191696d: imul rdi, rax
    rdi = t134;

    // 0x141916971: mov rcx, rdi
    rcx = v5134;

    // 0x141916974: shr rcx, 0x3c
    rcx = t135;

    // 0x141916978: mov rsi, rdi
    rsi = v5134;

    // 0x14191697b: shr rsi, 0x20
    rsi = t136;

    // 0x14191697f: shr rsi, cl
    rsi = t137;

    // 0x141916986: xor rsi, rdi
    rsi = t138;

    // 0x141916989: imul rsi, rax
    rsi = t139;

    // 0x14191698d: xor rsi, r14
    rsi = t140;

    // 0x141916990: mov rdi, rsi
    rdi = v5185;

    // 0x1419169a4: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3727;

    // 0x1419169a8: mov rsi, rbx
    rsi = v5207;

    // 0x1419169ab: xor rsi, rax
    rsi = v5205;

    // 0x1419169b2: mov rcx, rsi
    rcx = v5218;

    // 0x1419169b9: mov rdx, rsi
    rdx = v5218;

    // 0x1419169cd: mov r9, rbx
    r9 = v5207;

    // 0x1419169d0: xor r9, r8
    r9 = v5247;

    // 0x1419169d7: mov rcx, r9
    rcx = v5258;

    // 0x1419169de: mov r10, r9
    r10 = v5258;

    // 0x141916a10: mov rsi, rbx
    rsi = v5207;

    // 0x141916a13: xor rsi, rax
    rsi = v5325;

    // 0x141916a1a: mov rcx, rsi
    rcx = v5336;

    // 0x141916a21: mov r9, rsi
    r9 = v5336;

    // 0x141916a4c: add rax, rdi
    rax = t141;

    // 0x141916a69: mov rdi, rbx
    rdi = v5207;

    // 0x141916a6c: xor rdi, r8
    rdi = v5429;

    // 0x141916a73: mov rcx, rdi
    rcx = v5440;

    // 0x141916a7a: mov r9, rdi
    r9 = v5440;

    // 0x141916aac: mov rdi, rcx
    rdi = v5511;

    // 0x141916ab9: mov r13, qword ptr [rbp - 0x70]
    r13 = v3313;

    // 0x141916abd: mov rsi, r13
    rsi = v5522;

    // 0x141916ac0: xor rsi, rdx
    rsi = t142;

    // 0x141916ac3: imul rsi, rdx
    rsi = t143;

    // 0x141916ac7: mov rcx, rsi
    rcx = v5533;

    // 0x141916aca: shr rcx, 0x3c
    rcx = t144;

    // 0x141916ace: mov r8, rsi
    r8 = v5533;

    // 0x141916ad1: shr r8, 0x20
    r8 = t145;

    // 0x141916ad5: shr r8, cl
    r8 = t146;

    // 0x141916ad8: or edi, dword ptr [rbp - 0x48]
    rdi = t103;

    // 0x141916adf: xor r8, rsi
    r8 = t147;

    // 0x141916ae2: imul r8, rdx
    r8 = t148;

    // 0x141916af0: mov r9, r13
    r9 = v5522;

    // 0x141916af3: xor r9, rsi
    r9 = t149;

    // 0x141916af6: imul r9, rsi
    r9 = t150;

    // 0x141916afa: mov rcx, r9
    rcx = v5602;

    // 0x141916afd: shr rcx, 0x3c
    rcx = t151;

    // 0x141916b01: mov rdx, r9
    rdx = v5602;

    // 0x141916b04: shr rdx, 0x20
    rdx = t152;

    // 0x141916b08: shr rdx, cl
    rdx = t153;

    // 0x141916b0b: xor rdx, r9
    rdx = t154;

    // 0x141916b0e: imul rdx, rsi
    rdx = t155;

    // 0x141916b12: xor r8, rdx
    r8 = t156;

    // 0x141916b1f: xor rsi, r8
    rsi = t157;

    // 0x141916b2c: mov r10, r13
    r10 = v5522;

    // 0x141916b2f: xor r10, r9
    r10 = t158;

    // 0x141916b32: imul r10, r9
    r10 = t159;

    // 0x141916b36: mov rcx, r10
    rcx = v5669;

    // 0x141916b39: shr rcx, 0x3c
    rcx = t160;

    // 0x141916b3d: mov r8, r10
    r8 = v5669;

    // 0x141916b40: shr r8, 0x20
    r8 = t161;

    // 0x141916b44: shr r8, cl
    r8 = t162;

    // 0x141916b47: xor r8, r10
    r8 = t163;

    // 0x141916b4a: imul r8, r9
    r8 = t164;

    // 0x141916b4e: xor r8, rdx
    r8 = t165;

    // 0x141916b5b: mov r10, r13
    r10 = v5522;

    // 0x141916b5e: xor r10, r9
    r10 = t166;

    // 0x141916b61: imul r10, r9
    r10 = t167;

    // 0x141916b65: mov rcx, r10
    rcx = v5727;

    // 0x141916b68: shr rcx, 0x3c
    rcx = t168;

    // 0x141916b6c: mov r11, r10
    r11 = v5727;

    // 0x141916b6f: shr r11, 0x20
    r11 = t169;

    // 0x141916b73: shr r11, cl
    r11 = t170;

    // 0x141916b80: xor rcx, r8
    rcx = t171;

    // 0x141916b83: or rcx, rsi
    rcx = t172;

    // 0x141916b86: xor r11, r10
    r11 = t173;

    // 0x141916b89: imul r11, r9
    r11 = t174;

    // 0x141916b8d: xor r11, rdx
    r11 = t175;

    // 0x141916b9a: xor r8, r11
    r8 = t176;

    // 0x141916b9d: imul rax, rdi
    rax = t177;

    // 0x141916ba1: mov r11, qword ptr [rbp - 0x28]
    r11 = v2805;

    // 0x141916bb9: sub rsi, rax
    rsi = t178;

    // 0x141916bbc: imul rsi, rdi
    rsi = v5827;

    // 0x141916bc2: or r8, rcx
    r8 = t179;

    // 0x141916bc5: sete dil
    rdi = t180;

    // 0x141916bd3: mov r9, r13
    r9 = v5522;

    // 0x141916bd6: xor r9, r8
    r9 = t181;

    // 0x141916bd9: imul r9, r8
    r9 = t182;

    // 0x141916bdd: mov rcx, r9
    rcx = v5866;

    // 0x141916be0: shr rcx, 0x3c
    rcx = t183;

    // 0x141916be4: mov r10, r9
    r10 = v5866;

    // 0x141916be7: shr r10, 0x20
    r10 = t184;

    // 0x141916beb: shr r10, cl
    r10 = t185;

    // 0x141916bee: and edi, r12d
    rdi = t186;

    // 0x141916bf5: xor r10, r9
    r10 = t187;

    // 0x141916bf8: imul r10, r8
    r10 = t188;

    // 0x141916bfc: xor r10, rdx
    r10 = t189;

    // 0x141916c03: add rsi, rax
    rsi = t190;

    // 0x141916c06: mov rax, r10
    rax = v5925;

    // 0x141916c09: sub rax, rsi
    rax = t191;

    // 0x141916c16: add r9, rax
    r9 = t192;

    // 0x141916c19: imul r9, rdi
    r9 = t193;

    // 0x141916c1d: add r9, rsi
    r9 = t194;

    // 0x141916c2a: mov r13, qword ptr [rbp - 0x40]
    r13 = v3287;

    // 0x141916c2e: mov rax, r13
    rax = v5985;

    // 0x141916c38: mov rcx, rax
    rcx = v5996;

    // 0x141916c3f: mov rdx, rax
    rdx = v5996;

    // 0x141916c56: mov r10, r13
    r10 = v5985;

    // 0x141916c60: mov rcx, r10
    rcx = v6043;

    // 0x141916c67: mov rax, r10
    rax = v6043;

    // 0x141916c89: mov r8, r13
    r8 = v5985;

    // 0x141916c93: mov rcx, r8
    rcx = v6105;

    // 0x141916c9a: mov r10, r8
    r10 = v6105;

    // 0x141916cd5: mov r8, r13
    r8 = v5985;

    // 0x141916cd8: mov r14, r13
    r14 = v5985;

    // 0x141916ce2: mov rcx, r8
    rcx = v6190;

    // 0x141916ce9: mov r10, r8
    r10 = v6190;

    // 0x141916d0a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4652;

    // 0x141916d13: mov r13, r11
    r13 = v5803;

    // 0x141916d20: sub r11, r9
    r11 = t195;

    // 0x141916d3e: mov r15, rcx
    r15 = v6297;

    // 0x141916d4f: mov rsi, r14
    rsi = v6181;

    // 0x141916d59: mov rcx, rsi
    rcx = v6328;

    // 0x141916d60: mov rdi, rsi
    rdi = v6328;

    // 0x141916d7b: mov rax, rdi
    rax = v6368;

    // 0x141916d7e: sub rax, r9
    rax = t196;

    // 0x141916d81: sub rax, r11
    rax = v6388;

    // 0x141916d8e: add rbx, rax
    rbx = t197;

    // 0x141916d9b: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3300;

    // 0x141916da2: mov rax, rdi
    rax = v6416;

    // 0x141916da5: xor rax, rsi
    rax = t198;

    // 0x141916da8: imul rax, rsi
    rax = t199;

    // 0x141916dac: mov rcx, rax
    rcx = v6427;

    // 0x141916daf: shr rcx, 0x3c
    rcx = t200;

    // 0x141916db3: mov rdx, rax
    rdx = v6427;

    // 0x141916db6: shr rdx, 0x20
    rdx = t201;

    // 0x141916dba: shr rdx, cl
    rdx = t202;

    // 0x141916dbd: xor rdx, rax
    rdx = t203;

    // 0x141916dca: mov r10, rdi
    r10 = v6416;

    // 0x141916dcd: mov rax, rdi
    rax = v6416;

    // 0x141916dd0: xor r10, r8
    r10 = t204;

    // 0x141916dd3: imul r10, r8
    r10 = t205;

    // 0x141916dd7: mov rcx, r10
    rcx = v6476;

    // 0x141916dda: shr rcx, 0x3c
    rcx = t206;

    // 0x141916dde: mov rdi, r10
    rdi = v6476;

    // 0x141916de1: shr rdi, 0x20
    rdi = t207;

    // 0x141916de5: shr rdi, cl
    rdi = t208;

    // 0x141916de8: imul rdx, rsi
    rdx = t209;

    // 0x141916dec: xor rdi, r10
    rdi = t210;

    // 0x141916def: imul rdi, r8
    rdi = t211;

    // 0x141916df3: xor rdx, rdi
    rdx = t212;

    // 0x141916e00: mov r8, rax
    r8 = v6467;

    // 0x141916e03: xor r8, rsi
    r8 = t213;

    // 0x141916e06: imul r8, rsi
    r8 = t214;

    // 0x141916e0a: mov rcx, r8
    rcx = v6538;

    // 0x141916e0d: shr rcx, 0x3c
    rcx = t215;

    // 0x141916e11: mov r14, r8
    r14 = v6538;

    // 0x141916e14: shr r14, 0x20
    r14 = t216;

    // 0x141916e18: shr r14, cl
    r14 = t217;

    // 0x141916e25: xor rcx, rdx
    rcx = t218;

    // 0x141916e28: xor r14, r8
    r14 = t219;

    // 0x141916e2b: imul r14, rsi
    r14 = t220;

    // 0x141916e2f: xor r14, rdi
    r14 = t221;

    // 0x141916e3c: xor r10, r14
    r10 = t222;

    // 0x141916e3f: or r10, rcx
    r10 = t223;

    // 0x141916e4c: mov rsi, rax
    rsi = v6467;

    // 0x141916e4f: xor rsi, rdx
    rsi = t224;

    // 0x141916e52: imul rsi, rdx
    rsi = t225;

    // 0x141916e56: mov rcx, rsi
    rcx = v6621;

    // 0x141916e59: shr rcx, 0x3c
    rcx = t226;

    // 0x141916e5d: mov r8, rsi
    r8 = v6621;

    // 0x141916e60: shr r8, 0x20
    r8 = t227;

    // 0x141916e64: shr r8, cl
    r8 = t228;

    // 0x141916e67: xor r8, rsi
    r8 = t229;

    // 0x141916e6a: imul r8, rdx
    r8 = t230;

    // 0x141916e6e: xor r8, rdi
    r8 = t231;

    // 0x141916e7b: xor rcx, r8
    rcx = t232;

    // 0x141916e86: add rdx, r9
    rdx = v5975;

    // 0x141916e89: mov r14, qword ptr [rbp - 0x20]
    r14 = v2930;

    // 0x141916e90: mov r15, r13
    r15 = v6257;

    // 0x141916ea0: sub rsi, rdx
    rsi = t233;

    // 0x141916ea3: add rdx, qword ptr [rbp - 0xa8]
    rdx = t234;

    // 0x141916eb6: add rdx, rsi
    rdx = v6714;

    // 0x141916eb9: or rcx, r10
    rcx = t235;

    // 0x141916ec1: sete cl
    rcx = t236;

    // 0x141916ec7: mov r13, rcx
    r13 = v6758;

    // 0x141916ed4: mov r15, qword ptr [rbp - 0x58]
    r15 = v3274;

    // 0x141916ed8: sub r15, rax
    r15 = t237;

    // 0x141916ee5: mov r8, rax
    r8 = v6467;

    // 0x141916ee8: xor rax, r14
    rax = t238;

    // 0x141916eeb: imul rax, r14
    rax = t239;

    // 0x141916eef: mov rcx, rax
    rcx = v6799;

    // 0x141916ef2: shr rcx, 0x3c
    rcx = t240;

    // 0x141916ef6: mov r12, rax
    r12 = v6799;

    // 0x141916ef9: shr r12, 0x20
    r12 = t241;

    // 0x141916efd: shr r12, cl
    r12 = t242;

    // 0x141916f08: mov rcx, r13
    rcx = v6765;

    // 0x141916f0b: or r10, r13
    r10 = v6830;

    // 0x141916f12: mov r13, r15
    r13 = v6780;

    // 0x141916f15: imul r13, r10
    r13 = v6857;

    // 0x141916f19: add r13, r8
    r13 = t243;

    // 0x141916f1c: xor r12, rax
    r12 = t244;

    // 0x141916f1f: imul r12, r14
    r12 = t245;

    // 0x141916f23: xor r12, rdi
    r12 = t246;

    // 0x141916f26: sub r12, r9
    r12 = t247;

    // 0x141916f29: sub r12, r11
    r12 = v6889;

    // 0x141916f2c: sub r12, rbx
    r12 = v6897;

    // 0x141916f2f: sub r12, rsi
    r12 = v6905;

    // 0x141916f3c: add r15, r12
    r15 = t248;

    // 0x141916f43: mov r8, rcx
    r8 = v6837;

    // 0x141916f46: add r15, rdx
    r15 = v6739;

    // 0x141916f57: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2805;

    // 0x141916f5e: mov r9, qword ptr [rbp - 0x108]
    r9 = v3037;

    // 0x141916f65: sub rax, r9
    rax = t249;

    // 0x141916f72: add rsi, rax
    rsi = t250;

    // 0x141916f7f: mov rax, rdx
    rax = v6987;

    // 0x141916f82: sub rax, r9
    rax = t251;

    // 0x141916f8d: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3395;

    // 0x141916f97: mov r10, qword ptr [rbp - 0x40]
    r10 = v3287;

    // 0x141916f9b: add r10, rax
    r10 = t252;

    // 0x141916f9e: add rdi, rax
    rdi = v6991;

    // 0x141916fa1: imul rsi, qword ptr [rbp - 0x18]
    rsi = t253;

    // 0x141916fa6: sub r10, rsi
    r10 = t254;

    // 0x141916fa9: mov r11, qword ptr [rbp - 0x10]
    r11 = v5807;

    // 0x141916fad: imul r10, r11
    r10 = v7047;

    // 0x141916fb1: sub rdi, rsi
    rdi = t255;

    // 0x141916fb4: lea rcx, [rsi + r10]
    rcx = t256;

    // 0x141916fb8: sub rdi, r10
    rdi = t257;

    // 0x141916fbb: sub rdx, rcx
    rdx = t258;

    // 0x141916fbe: add rcx, r9
    rcx = t259;

    // 0x141916fc1: mov r14, qword ptr [rbp - 0x38]
    r14 = v6297;

    // 0x141916fc5: mov rsi, r14
    rsi = v7095;

    // 0x141916fc8: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v6269;

    // 0x141916fcf: or rsi, rbx
    rsi = v7099;

    // 0x141916fd2: mov rax, rsi
    rax = v7101;

    // 0x141916fd9: mov r9, qword ptr [rbp - 8]
    r9 = v5896;

    // 0x141916fdd: or rax, r9
    rax = v7121;

    // 0x141916fe0: imul rax, rdx
    rax = t260;

    // 0x141916fe4: sub rdi, rax
    rdi = t261;

    // 0x141916fe7: sub rdx, rax
    rdx = t262;

    // 0x141916fea: add rcx, rax
    rcx = t263;

    // 0x141916fed: mov r10, qword ptr [rbp - 0x30]
    r10 = v6722;

    // 0x141916ff5: sub rdx, rdi
    rdx = v7142;

    // 0x141916ff8: add rcx, rdi
    rcx = v7150;

    // 0x141917005: add rax, rcx
    rax = t264;

    // 0x14191700c: add rax, rdx
    rax = v7182;

    // 0x14191700f: mov rcx, rsi
    rcx = v7101;

    // 0x141917012: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3313;

    // 0x141917028: add rdx, rdi
    rdx = v7204;

    // 0x141917035: imul rsi, rdi
    rsi = t265;

    // 0x141917047: add rdi, rsi
    rdi = v7226;

    // 0x14191704a: mov rsi, r8
    rsi = v6935;

    // 0x141917054: or rsi, r10
    rsi = v7158;

    // 0x14191705f: add rdi, rdx
    rdi = v7216;

    // 0x141917062: or r10, rbx
    r10 = v7099;

    // 0x141917065: mov rsi, rbx
    rsi = v7099;

    // 0x14191706a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5489;

    // 0x14191707d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4466;

    // 0x141917084: or rdx, qword ptr [rbp - 0x100]
    rdx = t266;

    // 0x14191708b: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1419170a8: setne bl
    rbx = t267;

    // 0x1419170ab: and ebx, ecx
    rbx = t268;

    // 0x1419170c2: mov r13, r9
    r13 = v7121;

    // 0x1419170c5: or r13, r14
    r13 = v7399;

    // 0x1419170c8: mov r14, r13
    r14 = v7401;

    // 0x1419170cb: or r14, r11
    r14 = t269;

    // 0x1419170ce: or r10, r8
    r10 = v6935;

    // 0x1419170d1: mov r11, r14
    r11 = v7410;

    // 0x1419170d4: or r11, r10
    r11 = v7424;

    // 0x1419170d7: or r11, rbx
    r11 = t270;

    // 0x1419170da: imul rax, r11
    rax = t271;

    // 0x1419170de: add rax, qword ptr [rbp - 0x68]
    rax = t272;

    // 0x1419170f4: imul r9, qword ptr [rbp - 0x118]
    r9 = t273;

    // 0x1419170fc: or r14, rsi
    r14 = v7410;

    // 0x1419170ff: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3395;

    // 0x141917106: mov rdi, rcx
    rdi = v7476;

    // 0x141917109: mov rax, qword ptr [rbp - 0x98]
    rax = v3378;

    // 0x141917110: or rdi, rax
    rdi = v7480;

    // 0x141917113: lea rdx, [rcx + rax]
    rdx = v7480;

    // 0x141917117: mov r8, rdx
    r8 = v7489;

    // 0x14191711d: or rbx, r14
    rbx = t274;

    // 0x141917120: mov r15, qword ptr [rbp - 0x120]
    r15 = v3425;

    // 0x141917127: imul rbx, r15
    rbx = t275;

    // 0x14191712b: add r9, rbx
    r9 = t276;

    // 0x141917138: mov rdi, rax
    rdi = v7480;

    // 0x14191713b: and rdi, r12
    rdi = t277;

    // 0x14191713e: and r8, r12
    r8 = t278;

    // 0x141917145: shr rax, 0x22
    rax = t279;

    // 0x14191714b: or esi, eax
    rsi = t280;

    // 0x141917150: adc ecx, eax
    rcx = t281;

    // 0x141917158: sbb ecx, esi
    rcx = t282;

    // 0x14191715a: shl rcx, 0x22
    rcx = t283;

    // 0x14191715e: or rcx, rdx
    rcx = v7605;

    // 0x141917161: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3410;

    // 0x141917168: add rdx, rcx
    rdx = t284;

    // 0x14191716b: sub rdx, rbx
    rdx = t285;

    // 0x14191716e: mov rax, r15
    rax = v7508;

    // 0x141917171: sub rax, rbx
    rax = t286;

    // 0x141917174: mov r15, qword ptr [rbp - 0x30]
    r15 = v6722;

    // 0x14191717c: add r9, rdx
    r9 = v7514;

    // 0x14191717f: sub rax, rdx
    rax = v7639;

    // 0x141917182: mov r8, qword ptr [rbp - 0xb8]
    r8 = v6935;

    // 0x14191718d: add rax, r9
    rax = v7653;

    // 0x141917190: mov r12, qword ptr [rbp - 0x88]
    r12 = v2673;

    // 0x1419171a9: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3326;

    // 0x1419171ad: sub rax, rdx
    rax = v7696;

    // 0x1419171b0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5562;

    // 0x1419171b4: imul rax, rdi
    rax = t287;

    // 0x1419171b8: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5034;

    // 0x1419171bf: sub rsi, rdx
    rsi = v7714;

    // 0x1419171c2: sub rsi, rax
    rsi = t288;

    // 0x1419171c5: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5807;

    // 0x1419171c9: imul rsi, rbx
    rsi = v7724;

    // 0x1419171cd: add rsi, rax
    rsi = t289;

    // 0x1419171d0: or r10, r13
    r10 = v7401;

    // 0x1419171d3: add rdx, rsi
    rdx = v7738;

    // 0x1419171d6: neg rsi
    rsi = t290;

    // 0x1419171d9: imul rsi, r10
    rsi = t291;

    // 0x1419171dd: add rsi, rdx
    rsi = t292;

    // 0x1419171f5: imul rax, qword ptr [rbp - 0x80]
    rax = t293;

    // 0x1419171fa: imul rax, r11
    rax = t294;

    // 0x1419171fe: add rax, qword ptr [rbp - 0x50]
    rax = t295;

    // 0x14191720a: mov rax, qword ptr [rbp - 0x98]
    rax = v3378;

    // 0x141917211: sub rax, rcx
    rax = t296;

    // 0x141917214: imul rax, qword ptr [rbp - 0x58]
    rax = v7830;

    // 0x141917219: add rax, rcx
    rax = t297;

    // 0x141917224: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2805;

    // 0x14191723b: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3731;

    // 0x141917242: imul ecx, esi
    rcx = t298;

    // 0x141917245: lea edx, [rax + rcx]
    rdx = t299;

    // 0x141917248: add edx, 0x50b4a2c3
    rdx = t300;

    // 0x141917258: imul rcx, rdx
    rcx = t301;

    // 0x141917266: imul rax, rdx
    rax = t302;

    // 0x14191726a: add rsi, rax
    rsi = t303;

    // 0x14191726d: imul rsi, rdi
    rsi = t304;

    // 0x141917271: sub rax, rsi
    rax = t305;

    // 0x141917274: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3181;

    // 0x14191727b: add rdx, rax
    rdx = t306;

    // 0x14191727e: add rax, qword ptr [rbp - 0x130]
    rax = v7930;

    // 0x141917285: imul r14, rdx
    r14 = t307;

    // 0x141917289: sub rax, r14
    rax = t308;

    // 0x141917290: sub rdx, r14
    rdx = t309;

    // 0x141917293: sub rdx, rax
    rdx = v7972;

    // 0x14191729a: add rsi, rcx
    rsi = t310;

    // 0x14191729d: add rsi, r14
    rsi = t311;

    // 0x1419172a0: add rsi, rax
    rsi = v8000;

    // 0x1419172a3: add rsi, rdx
    rsi = v8008;

    // 0x1419172b8: add rax, qword ptr [rbp - 0xe0]
    rax = t312;

    // 0x1419172bf: imul rax, rdi
    rax = t313;

    // 0x1419172c3: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5925;

    // 0x1419172c7: sub rdx, rax
    rdx = t314;

    // 0x1419172d4: add rcx, rdx
    rcx = t315;

    // 0x1419172d7: mov r8, qword ptr [rbp - 8]
    r8 = v5896;

    // 0x1419172db: imul rcx, r8
    rcx = t316;

    // 0x1419172df: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3261;

    // 0x1419172e6: add rax, rsi
    rax = t317;

    // 0x1419172e9: add rax, rcx
    rax = t318;

    // 0x1419172f6: sub rcx, rax
    rcx = t319;

    // 0x141917303: add rdx, rax
    rdx = t320;

    // 0x141917306: mov r9, qword ptr [rbp - 0x60]
    r9 = v7101;

    // 0x14191730e: add rdx, rcx
    rdx = v8105;

    // 0x14191733c: add rcx, rax
    rcx = v8154;

    // 0x141917351: imul rax, rdi
    rax = t321;

    // 0x14191735f: imul rcx, rdi
    rcx = t322;

    // 0x14191736d: add rdx, rcx
    rdx = t323;

    // 0x141917370: imul rdx, rbx
    rdx = v8195;

    // 0x141917374: sub rcx, rdx
    rcx = t324;

    // 0x141917377: mov rsi, r8
    rsi = v8069;

    // 0x14191737a: imul rsi, rcx
    rsi = t325;

    // 0x14191737e: sub rcx, rsi
    rcx = t326;

    // 0x141917381: mov r8, rsi
    r8 = v8217;

    // 0x14191738e: add rsi, rcx
    rsi = t327;

    // 0x141917395: sub rcx, rsi
    rcx = v8221;

    // 0x1419173a2: add rdi, rcx
    rdi = t328;

    // 0x1419173aa: add rax, qword ptr [rbp - 0xb0]
    rax = t329;

    // 0x1419173b1: add rax, rdx
    rax = t330;

    // 0x1419173b4: add rax, r8
    rax = t331;

    // 0x1419173b7: add rax, rsi
    rax = v8283;

    // 0x1419173ba: add rax, rdi
    rax = v8291;

    // 0x1419173c7: add rcx, rax
    rcx = t332;

    // 0x1419173ca: add rcx, qword ptr [rbp - 0x20]
    rcx = t333;

    // 0x1419173d5: pop rbp
    rbp = v2057;

    // 0x140406252: mov rsp, r12
    rsp = v7683;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7194;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6863;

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
    rsi = v7279;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7675;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7773;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7809;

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
    rbx = v7842;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8016;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140406262: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t334;
    *(uint8_t*)0x7fff001fee4e = t335;
    *(uint8_t*)0x7fff001fee4d = t336;
    *(uint8_t*)0x7fff001fee4c = t337;
    *(uint8_t*)0x7fff001fee4b = t338;
    *(uint8_t*)0x7fff001fee4a = t339;
    *(uint8_t*)0x7fff001fee49 = t340;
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
    *(uint8_t*)0x7fff001fee77 = t341;
    *(uint8_t*)0x7fff001fee76 = t342;
    *(uint8_t*)0x7fff001fee75 = t343;
    *(uint8_t*)0x7fff001fee74 = t344;
    *(uint8_t*)0x7fff001fee73 = t345;
    *(uint8_t*)0x7fff001fee72 = t346;
    *(uint8_t*)0x7fff001fee71 = t347;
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
    *(uint8_t*)0x7fff001fee97 = t348;
    *(uint8_t*)0x7fff001fee96 = t349;
    *(uint8_t*)0x7fff001fee95 = t350;
    *(uint8_t*)0x7fff001fee94 = t351;
    *(uint8_t*)0x7fff001fee93 = t352;
    *(uint8_t*)0x7fff001fee92 = t353;
    *(uint8_t*)0x7fff001fee91 = t354;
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
    *(uint8_t*)0x7fff001feecf = t355;
    *(uint8_t*)0x7fff001feece = t356;
    *(uint8_t*)0x7fff001feecd = t357;
    *(uint8_t*)0x7fff001feecc = t358;
    *(uint8_t*)0x7fff001feecb = t359;
    *(uint8_t*)0x7fff001feeca = t360;
    *(uint8_t*)0x7fff001feec9 = t361;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t362;
    *(uint8_t*)0x7fff001fee26 = t363;
    *(uint8_t*)0x7fff001fee25 = t364;
    *(uint8_t*)0x7fff001fee24 = t365;
    *(uint8_t*)0x7fff001fee23 = t366;
    *(uint8_t*)0x7fff001fee22 = t367;
    *(uint8_t*)0x7fff001fee21 = t368;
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
    *(uint8_t*)0x7fff001fef2f = t369;
    *(uint8_t*)0x7fff001fef2e = t370;
    *(uint8_t*)0x7fff001fef2d = t371;
    *(uint8_t*)0x7fff001fef2c = t372;
    *(uint8_t*)0x7fff001fef2b = t373;
    *(uint8_t*)0x7fff001fef2a = t374;
    *(uint8_t*)0x7fff001fef29 = t375;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t376;
    *(uint8_t*)0x7fff001fef3e = t377;
    *(uint8_t*)0x7fff001fef3d = t378;
    *(uint8_t*)0x7fff001fef3c = t379;
    *(uint8_t*)0x7fff001fef3b = t380;
    *(uint8_t*)0x7fff001fef3a = t381;
    *(uint8_t*)0x7fff001fef39 = t382;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t383;
    *(uint8_t*)0x7fff001fef46 = t384;
    *(uint8_t*)0x7fff001fef45 = t385;
    *(uint8_t*)0x7fff001fef44 = t386;
    *(uint8_t*)0x7fff001fef43 = t387;
    *(uint8_t*)0x7fff001fef42 = t388;
    *(uint8_t*)0x7fff001fef41 = t389;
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
    *(uint8_t*)0x7fff001fef67 = t390;
    *(uint8_t*)0x7fff001fef66 = t391;
    *(uint8_t*)0x7fff001fef65 = t392;
    *(uint8_t*)0x7fff001fef64 = t393;
    *(uint8_t*)0x7fff001fef63 = t394;
    *(uint8_t*)0x7fff001fef62 = t395;
    *(uint8_t*)0x7fff001fef61 = t396;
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
    *(uint8_t*)0x7fff001fef97 = t397;
    *(uint8_t*)0x7fff001fef96 = t398;
    *(uint8_t*)0x7fff001fef95 = t399;
    *(uint8_t*)0x7fff001fef94 = t400;
    *(uint8_t*)0x7fff001fef93 = t401;
    *(uint8_t*)0x7fff001fef92 = t402;
    *(uint8_t*)0x7fff001fef91 = t403;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t404;
    *(uint8_t*)0x7fff001fef9e = t405;
    *(uint8_t*)0x7fff001fef9d = t406;
    *(uint8_t*)0x7fff001fef9c = t407;
    *(uint8_t*)0x7fff001fef9b = t408;
    *(uint8_t*)0x7fff001fef9a = t409;
    *(uint8_t*)0x7fff001fef99 = t410;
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
    *(uint8_t*)0x7fff001fefb7 = t411;
    *(uint8_t*)0x7fff001fefb6 = t412;
    *(uint8_t*)0x7fff001fefb5 = t413;
    *(uint8_t*)0x7fff001fefb4 = t414;
    *(uint8_t*)0x7fff001fefb3 = t415;
    *(uint8_t*)0x7fff001fefb2 = t416;
    *(uint8_t*)0x7fff001fefb1 = t417;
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

    // 0x14045d6ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141348eec: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141348efd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141916203: push rbp
    *(uint8_t*)0x7fff001fee37 = t390;
    *(uint8_t*)0x7fff001fee36 = t391;
    *(uint8_t*)0x7fff001fee35 = t392;
    *(uint8_t*)0x7fff001fee34 = t393;
    *(uint8_t*)0x7fff001fee33 = t394;
    *(uint8_t*)0x7fff001fee32 = t395;
    *(uint8_t*)0x7fff001fee31 = t396;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141916216: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x141916236: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x80;
    *(uint8_t*)0x7fff001fedce = 0x92;
    *(uint8_t*)0x7fff001fedcd = 0x8d;
    *(uint8_t*)0x7fff001fedcc = 0x78;
    *(uint8_t*)0x7fff001fedcb = 0x24;
    *(uint8_t*)0x7fff001fedca = 0xc4;
    *(uint8_t*)0x7fff001fedc9 = 0xd0;
    *(uint64_t*)0x7fff001fedc8 = v2809;

    // 0x141916253: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7e27549bf484858;

    // 0x14191625a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2852;

    // 0x141916298: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa9f2dcf6ca65521b;

    // 0x1419162ab: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa9f2dcf6ca65521c;

    // 0x1419162b5: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2930;

    // 0x1419162c1: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v2945;

    // 0x14191630e: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = t418;
    *(uint8_t*)0x7fff001fed2e = t419;
    *(uint8_t*)0x7fff001fed2d = t420;
    *(uint8_t*)0x7fff001fed2c = t421;
    *(uint8_t*)0x7fff001fed2b = t422;
    *(uint8_t*)0x7fff001fed2a = t423;
    *(uint8_t*)0x7fff001fed29 = t424;
    *(uint64_t*)0x7fff001fed28 = v3037;

    // 0x141916325: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t425;
    *(uint8_t*)0x7fff001fee26 = t426;
    *(uint8_t*)0x7fff001fee25 = t427;
    *(uint8_t*)0x7fff001fee24 = t428;
    *(uint8_t*)0x7fff001fee23 = t429;
    *(uint8_t*)0x7fff001fee22 = t430;
    *(uint8_t*)0x7fff001fee21 = t431;
    *(uint64_t*)0x7fff001fee20 = v3041;

    // 0x141916363: xor r8d, r10d
    *(bytes<0>*)<sym> = t432;

    // 0x141916366: imul eax, r8d
    *(bytes<0>*)<sym> = t433;

    // 0x14191636a: xor r11d, ebx
    *(bytes<0>*)<sym> = t434;

    // 0x14191636d: imul esi, r11d
    *(bytes<0>*)<sym> = t435;

    // 0x141916371: xor esi, eax
    *(bytes<0>*)<sym> = t436;

    // 0x14191637b: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t437;
    *(uint8_t*)0x7fff001fecfe = t438;
    *(uint8_t*)0x7fff001fecfd = t439;
    *(uint8_t*)0x7fff001fecfc = t440;
    *(uint8_t*)0x7fff001fecfb = t441;
    *(uint8_t*)0x7fff001fecfa = t442;
    *(uint8_t*)0x7fff001fecf9 = t443;
    *(uint64_t*)0x7fff001fecf8 = v3181;

    // 0x141916392: xor eax, 0x729d5947
    *(bytes<0>*)<sym> = t444;

    // 0x141916397: xor esi, 0x71812195
    *(bytes<0>*)<sym> = t445;

    // 0x14191639d: add esi, 0xc5515de5
    *(bytes<0>*)<sym> = t446;

    // 0x1419163a3: imul esi, ebx
    *(bytes<0>*)<sym> = t447;

    // 0x1419163a6: add esi, eax
    *(bytes<0>*)<sym> = t448;

    // 0x1419163a8: add esi, 0x40ba44a
    *(bytes<0>*)<sym> = t449;

    // 0x1419163ae: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t450;
    *(uint8_t*)0x7fff001fed1e = t451;
    *(uint8_t*)0x7fff001fed1d = t452;
    *(uint8_t*)0x7fff001fed1c = t453;
    *(uint8_t*)0x7fff001fed1b = t454;
    *(uint8_t*)0x7fff001fed1a = t455;
    *(uint8_t*)0x7fff001fed19 = t456;
    *(uint64_t*)0x7fff001fed18 = v3242;

    // 0x1419163b9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x22;
    *(uint8_t*)0x7fff001fed8e = 0x80;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0xd5;
    *(uint8_t*)0x7fff001fed8b = 0x22;
    *(uint8_t*)0x7fff001fed8a = 0xa8;
    *(uint8_t*)0x7fff001fed89 = 0x8f;
    *(uint64_t*)0x7fff001fed88 = v3261;

    // 0x1419163c5: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t457;
    *(uint8_t*)0x7fff001fedde = t458;
    *(uint8_t*)0x7fff001feddd = t459;
    *(uint8_t*)0x7fff001feddc = t460;
    *(uint8_t*)0x7fff001feddb = t461;
    *(uint8_t*)0x7fff001fedda = t462;
    *(uint8_t*)0x7fff001fedd9 = t463;
    *(uint64_t*)0x7fff001fedd8 = v3274;

    // 0x1419163ce: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3287;

    // 0x1419163d7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t464;
    *(uint8_t*)0x7fff001fed3e = t465;
    *(uint8_t*)0x7fff001fed3d = t466;
    *(uint8_t*)0x7fff001fed3c = t467;
    *(uint8_t*)0x7fff001fed3b = t468;
    *(uint8_t*)0x7fff001fed3a = t469;
    *(uint8_t*)0x7fff001fed39 = t470;
    *(uint64_t*)0x7fff001fed38 = v3300;

    // 0x1419163e6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t471;
    *(uint8_t*)0x7fff001fedc6 = t472;
    *(uint8_t*)0x7fff001fedc5 = t473;
    *(uint8_t*)0x7fff001fedc4 = t474;
    *(uint8_t*)0x7fff001fedc3 = t475;
    *(uint8_t*)0x7fff001fedc2 = t476;
    *(uint8_t*)0x7fff001fedc1 = t477;
    *(uint64_t*)0x7fff001fedc0 = v3313;

    // 0x1419163f2: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3326;

    // 0x1419163fe: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t478;
    *(uint8_t*)0x7fff001fee06 = t479;
    *(uint8_t*)0x7fff001fee05 = t480;
    *(uint8_t*)0x7fff001fee04 = t481;
    *(uint8_t*)0x7fff001fee03 = t482;
    *(uint8_t*)0x7fff001fee02 = t483;
    *(uint8_t*)0x7fff001fee01 = t484;
    *(uint64_t*)0x7fff001fee00 = v3339;

    // 0x14191640a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t485;
    *(uint8_t*)0x7fff001fedb6 = t486;
    *(uint8_t*)0x7fff001fedb5 = t487;
    *(uint8_t*)0x7fff001fedb4 = t488;
    *(uint8_t*)0x7fff001fedb3 = t489;
    *(uint8_t*)0x7fff001fedb2 = t490;
    *(uint8_t*)0x7fff001fedb1 = t491;
    *(uint64_t*)0x7fff001fedb0 = v3352;

    // 0x141916416: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t492;
    *(uint8_t*)0x7fff001fede6 = t493;
    *(uint8_t*)0x7fff001fede5 = t494;
    *(uint8_t*)0x7fff001fede4 = t495;
    *(uint8_t*)0x7fff001fede3 = t496;
    *(uint8_t*)0x7fff001fede2 = t497;
    *(uint8_t*)0x7fff001fede1 = t498;
    *(uint64_t*)0x7fff001fede0 = v3365;

    // 0x141916422: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t499;
    *(uint8_t*)0x7fff001fed9e = t500;
    *(uint8_t*)0x7fff001fed9d = t501;
    *(uint8_t*)0x7fff001fed9c = t502;
    *(uint8_t*)0x7fff001fed9b = t503;
    *(uint8_t*)0x7fff001fed9a = t504;
    *(uint8_t*)0x7fff001fed99 = t505;
    *(uint64_t*)0x7fff001fed98 = v3378;

    // 0x14191643f: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3395;

    // 0x141916454: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t506;
    *(uint8_t*)0x7fff001fed0e = t507;
    *(uint8_t*)0x7fff001fed0d = t508;
    *(uint8_t*)0x7fff001fed0c = t509;
    *(uint8_t*)0x7fff001fed0b = t510;
    *(uint8_t*)0x7fff001fed0a = t511;
    *(uint8_t*)0x7fff001fed09 = t512;
    *(uint64_t*)0x7fff001fed08 = v3410;

    // 0x14191645e: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t513;
    *(uint8_t*)0x7fff001fed16 = t514;
    *(uint8_t*)0x7fff001fed15 = t515;
    *(uint8_t*)0x7fff001fed14 = t516;
    *(uint8_t*)0x7fff001fed13 = t517;
    *(uint8_t*)0x7fff001fed12 = t518;
    *(uint8_t*)0x7fff001fed11 = t519;
    *(uint64_t*)0x7fff001fed10 = v3425;

    // 0x141916495: cmp r8, rax
    *(bytes<0>*)<sym> = v3463;

    // 0x141916498: adc r11d, edi
    *(bytes<0>*)<sym> = t520;

    // 0x1419164be: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x8c;
    *(uint8_t*)0x7fff001fee0e = 0x60;
    *(uint8_t*)0x7fff001fee0d = 0x27;
    *(uint8_t*)0x7fff001fee0c = 0x8b;
    *(uint8_t*)0x7fff001fee0b = 0xfb;
    *(uint8_t*)0x7fff001fee0a = 0x36;
    *(uint8_t*)0x7fff001fee09 = 0x11;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x14191651c: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3652;

    // 0x141916533: cmp rsi, rax
    *(bytes<0>*)<sym> = v3682;

    // 0x141916536: adc edx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x14191654a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141916551: lea r12d, [rax + rbx]
    *(bytes<0>*)<sym> = t522;

    // 0x141916558: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3727;

    // 0x141916575: and ebx, r9d
    *(bytes<0>*)<sym> = t523;

    // 0x141916578: and ecx, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x14191657b: and r12d, r9d
    *(bytes<0>*)<sym> = t524;

    // 0x141916582: mov eax, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x141916585: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = t526;
    *(uint8_t*)0x7fff001fed26 = t527;
    *(uint8_t*)0x7fff001fed25 = t528;
    *(uint8_t*)0x7fff001fed24 = t529;
    *(uint8_t*)0x7fff001fed23 = t530;
    *(uint8_t*)0x7fff001fed22 = t531;
    *(uint8_t*)0x7fff001fed21 = t532;
    *(uint64_t*)0x7fff001fed20 = v3731;

    // 0x14191658c: shr eax, 0xc
    *(bytes<0>*)<sym> = t533;

    // 0x141916593: and eax, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x1419165a0: cmp bx, cx
    *(bytes<0>*)<sym> = t535;

    // 0x1419165aa: cmp r12w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419165b2: add esi, r11d
    *(bytes<0>*)<sym> = t536;

    // 0x1419165b7: and ecx, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x1419165c0: and r9d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x1419165c3: shl esi, 0xc
    *(bytes<0>*)<sym> = t539;

    // 0x1419165c6: or esi, r12d
    *(bytes<0>*)<sym> = t540;

    // 0x1419165d0: mov r12d, r10d
    *(bytes<0>*)<sym> = t525;

    // 0x1419165d3: shr r12d, 0x18
    *(bytes<0>*)<sym> = t541;

    // 0x1419165da: cmp ax, cx
    *(bytes<0>*)<sym> = t542;

    // 0x1419165e0: add r13d, r11d
    *(bytes<0>*)<sym> = t543;

    // 0x1419165e3: test r13d, 0xfff
    *(bytes<0>*)<sym> = t544;

    // 0x1419165f4: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141916601: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14191661d: movzx eax, r12b
    *(bytes<0>*)<sym> = t545;
    *(bytes<0>*)<sym> = t546;

    // 0x141916621: shl eax, 0x18
    *(bytes<0>*)<sym> = t547;

    // 0x141916624: and esi, 0xffffff
    *(bytes<0>*)<sym> = t548;

    // 0x14191662a: or esi, eax
    *(bytes<0>*)<sym> = t549;

    // 0x14191662c: mov dword ptr [r8 + rdx], esi
    *(uint8_t*)0x7fff001feceb = t550;
    *(uint8_t*)0x7fff001fecea = t551;
    *(uint8_t*)0x7fff001fece9 = t552;
    *(uint32_t*)0x7fff001fece8 = v4136;

    // 0x14191670f: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t553;
    *(uint8_t*)0x7fff001fed36 = t554;
    *(uint8_t*)0x7fff001fed35 = t555;
    *(uint8_t*)0x7fff001fed34 = t556;
    *(uint8_t*)0x7fff001fed33 = t557;
    *(uint8_t*)0x7fff001fed32 = t558;
    *(uint8_t*)0x7fff001fed31 = t559;
    *(uint64_t*)0x7fff001fed30 = v4388;

    // 0x141916752: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t560;
    *(uint8_t*)0x7fff001fed46 = t561;
    *(uint8_t*)0x7fff001fed45 = t562;
    *(uint8_t*)0x7fff001fed44 = t563;
    *(uint8_t*)0x7fff001fed43 = t564;
    *(uint8_t*)0x7fff001fed42 = t565;
    *(uint8_t*)0x7fff001fed41 = t566;
    *(uint64_t*)0x7fff001fed40 = v4466;

    // 0x141916761: and ecx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x141916766: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t568;
    *(uint8_t*)0x7fff001fedee = t569;
    *(uint8_t*)0x7fff001feded = t570;
    *(uint8_t*)0x7fff001fedec = t571;
    *(uint8_t*)0x7fff001fedeb = t572;
    *(uint8_t*)0x7fff001fedea = t573;
    *(uint8_t*)0x7fff001fede9 = t574;
    *(uint64_t*)0x7fff001fede8 = v4489;

    // 0x1419167f6: cmp r10, r8
    *(bytes<0>*)<sym> = 0xb815ae53fa6d5664;

    // 0x1419167ff: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v4652;

    // 0x14191688f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t575;
    *(uint8_t*)0x7fff001fede6 = t576;
    *(uint8_t*)0x7fff001fede5 = t577;
    *(uint8_t*)0x7fff001fede4 = t578;
    *(uint8_t*)0x7fff001fede3 = t579;
    *(uint8_t*)0x7fff001fede2 = t580;
    *(uint8_t*)0x7fff001fede1 = t581;
    *(uint64_t*)0x7fff001fede0 = v4814;

    // 0x1419168b5: mov qword ptr [rsi + r9], rdi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4627;

    // 0x141916902: cmp rdx, r8
    *(bytes<0>*)<sym> = v4973;

    // 0x141916905: adc edi, esi
    *(bytes<0>*)<sym> = t582;

    // 0x14191690a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141916917: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t583;
    *(uint8_t*)0x7fff001fed4e = t584;
    *(uint8_t*)0x7fff001fed4d = t585;
    *(uint8_t*)0x7fff001fed4c = t586;
    *(uint8_t*)0x7fff001fed4b = t587;
    *(uint8_t*)0x7fff001fed4a = t588;
    *(uint8_t*)0x7fff001fed49 = t589;
    *(uint64_t*)0x7fff001fed48 = v5034;

    // 0x141916982: mov qword ptr [r15 + rbx], rdx
    *(uint8_t*)0x7fff001ff00f = t590;
    *(uint8_t*)0x7fff001ff00e = t591;
    *(uint8_t*)0x7fff001ff00d = t592;
    *(uint8_t*)0x7fff001ff00c = t593;
    *(uint8_t*)0x7fff001ff00b = t594;
    *(uint8_t*)0x7fff001ff00a = t595;
    *(uint8_t*)0x7fff001ff009 = t596;
    *(uint64_t*)0x7fff001ff008 = v5115;

    // 0x141916993: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t597;
    *(uint8_t*)0x7fff001fed56 = t598;
    *(uint8_t*)0x7fff001fed55 = t599;
    *(uint8_t*)0x7fff001fed54 = t600;
    *(uint8_t*)0x7fff001fed53 = t601;
    *(uint8_t*)0x7fff001fed52 = t602;
    *(uint8_t*)0x7fff001fed51 = t603;
    *(uint64_t*)0x7fff001fed50 = v5185;

    // 0x141916a54: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xd2;
    *(uint8_t*)0x7fff001fed5e = 0xbf;
    *(uint8_t*)0x7fff001fed5d = 0x75;
    *(uint8_t*)0x7fff001fed5c = 0xd7;
    *(uint8_t*)0x7fff001fed5b = 0x2f;
    *(uint8_t*)0x7fff001fed5a = 0xde;
    *(uint8_t*)0x7fff001fed59 = 0xb9;
    *(uint64_t*)0x7fff001fed58 = v5409;

    // 0x141916a9b: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x3a;
    *(uint8_t*)0x7fff001fed66 = 0x7e;
    *(uint8_t*)0x7fff001fed65 = 0xa6;
    *(uint8_t*)0x7fff001fed64 = 0x44;
    *(uint8_t*)0x7fff001fed63 = 0x63;
    *(uint8_t*)0x7fff001fed62 = 0xe7;
    *(uint8_t*)0x7fff001fed61 = 0x31;
    *(uint64_t*)0x7fff001fed60 = v5489;

    // 0x141916adb: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t604;
    *(uint8_t*)0x7fff001fee1e = t605;
    *(uint8_t*)0x7fff001fee1d = t606;
    *(uint8_t*)0x7fff001fee1c = t607;
    *(uint8_t*)0x7fff001fee1b = t572;
    *(uint8_t*)0x7fff001fee1a = t573;
    *(uint8_t*)0x7fff001fee19 = t574;
    *(uint64_t*)0x7fff001fee18 = v5562;

    // 0x141916bab: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5807;

    // 0x141916bee: and edi, r12d
    *(bytes<0>*)<sym> = t608;

    // 0x141916bf1: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t609;
    *(uint8_t*)0x7fff001fee2e = t610;
    *(uint8_t*)0x7fff001fee2d = t611;
    *(uint8_t*)0x7fff001fee2c = t612;
    *(uint8_t*)0x7fff001fee2b = t613;
    *(uint8_t*)0x7fff001fee2a = t614;
    *(uint8_t*)0x7fff001fee29 = t615;
    *(uint64_t*)0x7fff001fee28 = v5896;

    // 0x141916bff: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t616;
    *(uint8_t*)0x7fff001fedee = t617;
    *(uint8_t*)0x7fff001feded = t618;
    *(uint8_t*)0x7fff001fedec = t619;
    *(uint8_t*)0x7fff001fedeb = t620;
    *(uint8_t*)0x7fff001fedea = t621;
    *(uint8_t*)0x7fff001fede9 = t622;
    *(uint64_t*)0x7fff001fede8 = v5925;

    // 0x141916d26: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6269;

    // 0x141916d41: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6297;

    // 0x141916d74: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xc0;
    *(uint8_t*)0x7fff001fed6e = 0xcd;
    *(uint8_t*)0x7fff001fed6d = 0x29;
    *(uint8_t*)0x7fff001fed6c = 0x61;
    *(uint8_t*)0x7fff001fed6b = 0x33;
    *(uint8_t*)0x7fff001fed6a = 0xd9;
    *(uint8_t*)0x7fff001fed69 = 0x9d;
    *(uint64_t*)0x7fff001fed68 = v6368;

    // 0x141916eae: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6722;

    // 0x141916f0e: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6839;

    // 0x141916f49: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t623;
    *(uint8_t*)0x7fff001fee16 = t624;
    *(uint8_t*)0x7fff001fee15 = t625;
    *(uint8_t*)0x7fff001fee14 = t626;
    *(uint8_t*)0x7fff001fee13 = t627;
    *(uint8_t*)0x7fff001fee12 = t628;
    *(uint8_t*)0x7fff001fee11 = t629;
    *(uint64_t*)0x7fff001fee10 = v6937;

    // 0x141916fd5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7101;

    // 0x14191704d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6935;

    // 0x141917057: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7257;

    // 0x141917092: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t623;
    *(uint8_t*)0x7fff001fee46 = t624;
    *(uint8_t*)0x7fff001fee45 = t625;
    *(uint8_t*)0x7fff001fee44 = t626;
    *(uint8_t*)0x7fff001fee43 = t627;
    *(uint8_t*)0x7fff001fee42 = t628;
    *(uint8_t*)0x7fff001fee41 = t629;
    *(uint64_t*)0x7fff001fee40 = v6937;

    // 0x141917096: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t630;
    *(uint8_t*)0x7fff001fee4e = t631;
    *(uint8_t*)0x7fff001fee4d = t632;
    *(uint8_t*)0x7fff001fee4c = t633;
    *(uint8_t*)0x7fff001fee4b = t634;
    *(uint8_t*)0x7fff001fee4a = t635;
    *(uint8_t*)0x7fff001fee49 = t636;
    *(uint64_t*)0x7fff001fee48 = v7194;

    // 0x14191709b: mov qword ptr [r12 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t637;
    *(uint8_t*)0x7fff001fee76 = t638;
    *(uint8_t*)0x7fff001fee75 = t639;
    *(uint8_t*)0x7fff001fee74 = t640;
    *(uint8_t*)0x7fff001fee73 = t641;
    *(uint8_t*)0x7fff001fee72 = t642;
    *(uint8_t*)0x7fff001fee71 = t643;
    *(uint64_t*)0x7fff001fee70 = v6863;

    // 0x1419170a0: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t644;
    *(uint8_t*)0x7fff001feece = t645;
    *(uint8_t*)0x7fff001feecd = t646;
    *(uint8_t*)0x7fff001feecc = t647;
    *(uint8_t*)0x7fff001feecb = t648;
    *(uint8_t*)0x7fff001feeca = t649;
    *(uint8_t*)0x7fff001feec9 = t650;
    *(uint64_t*)0x7fff001feec8 = v7279;

    // 0x1419170ab: and ebx, ecx
    *(bytes<0>*)<sym> = t651;

    // 0x1419170e2: mov qword ptr [r12 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = t652;
    *(uint8_t*)0x7fff001feeee = t653;
    *(uint8_t*)0x7fff001feeed = t654;
    *(uint8_t*)0x7fff001feeec = t655;
    *(uint8_t*)0x7fff001feeeb = t656;
    *(uint8_t*)0x7fff001feeea = t657;
    *(uint8_t*)0x7fff001feee9 = t658;
    *(uint64_t*)0x7fff001feee8 = v7444;

    // 0x14191714b: or esi, eax
    *(bytes<0>*)<sym> = t659;

    // 0x14191714d: cmp r8, rdi
    *(bytes<0>*)<sym> = t660;

    // 0x141917150: adc ecx, eax
    *(bytes<0>*)<sym> = t661;

    // 0x141917155: cmp r8, rdx
    *(bytes<0>*)<sym> = v7533;

    // 0x141917158: sbb ecx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x141917197: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t663;
    *(uint8_t*)0x7fff001fef2e = t664;
    *(uint8_t*)0x7fff001fef2d = t665;
    *(uint8_t*)0x7fff001fef2c = t666;
    *(uint8_t*)0x7fff001fef2b = t667;
    *(uint8_t*)0x7fff001fef2a = t668;
    *(uint8_t*)0x7fff001fef29 = t669;
    *(uint64_t*)0x7fff001fef28 = v7675;

    // 0x1419171e0: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t670;
    *(uint8_t*)0x7fff001fef36 = t671;
    *(uint8_t*)0x7fff001fef35 = t672;
    *(uint8_t*)0x7fff001fef34 = t673;
    *(uint8_t*)0x7fff001fef33 = t674;
    *(uint8_t*)0x7fff001fef32 = t675;
    *(uint8_t*)0x7fff001fef31 = t676;
    *(uint64_t*)0x7fff001fef30 = v7773;

    // 0x141917202: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t677;
    *(uint8_t*)0x7fff001fef46 = t678;
    *(uint8_t*)0x7fff001fef45 = t679;
    *(uint8_t*)0x7fff001fef44 = t680;
    *(uint8_t*)0x7fff001fef43 = t681;
    *(uint8_t*)0x7fff001fef42 = t682;
    *(uint8_t*)0x7fff001fef41 = t683;
    *(uint64_t*)0x7fff001fef40 = v7809;

    // 0x14191721c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t684;
    *(uint8_t*)0x7fff001fef96 = t685;
    *(uint8_t*)0x7fff001fef95 = t686;
    *(uint8_t*)0x7fff001fef94 = t687;
    *(uint8_t*)0x7fff001fef93 = t688;
    *(uint8_t*)0x7fff001fef92 = t689;
    *(uint8_t*)0x7fff001fef91 = t690;
    *(uint64_t*)0x7fff001fef90 = v7842;

    // 0x141917242: imul ecx, esi
    *(bytes<0>*)<sym> = t691;

    // 0x141917245: lea edx, [rax + rcx]
    *(bytes<0>*)<sym> = t692;

    // 0x141917248: add edx, 0x50b4a2c3
    *(bytes<0>*)<sym> = t693;

    // 0x1419172a6: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t694;
    *(uint8_t*)0x7fff001fefb6 = t695;
    *(uint8_t*)0x7fff001fefb5 = t696;
    *(uint8_t*)0x7fff001fefb4 = t697;
    *(uint8_t*)0x7fff001fefb3 = t698;
    *(uint8_t*)0x7fff001fefb2 = t699;
    *(uint8_t*)0x7fff001fefb1 = t700;
    *(uint64_t*)0x7fff001fefb0 = v8016;

    // 0x141917311: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t701;
    *(uint8_t*)0x7fff001fefde = t702;
    *(uint8_t*)0x7fff001fefdd = t703;
    *(uint8_t*)0x7fff001fefdc = t704;
    *(uint8_t*)0x7fff001fefdb = t705;
    *(uint8_t*)0x7fff001fefda = t706;
    *(uint8_t*)0x7fff001fefd9 = t707;
    *(uint64_t*)0x7fff001fefd8 = v8119;

    // 0x14191733f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0xe0;
    *(uint8_t*)0x7fff001fefe6 = 0x76;
    *(uint8_t*)0x7fff001fefe5 = 0x8d;
    *(uint8_t*)0x7fff001fefe4 = 0x9f;
    *(uint8_t*)0x7fff001fefe3 = 0xd2;
    *(uint8_t*)0x7fff001fefe2 = 0xa9;
    *(uint8_t*)0x7fff001fefe1 = 0x23;
    *(uint64_t*)0x7fff001fefe0 = v8162;

    // 0x140406255: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x62;
    *(uint64_t*)0x7fff001fee38 = 0x14040625a;

    // 0x140406262: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x62;
    *(uint64_t*)0x7fff001feff8 = 0x140406266;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t728;
    *(uint8_t*)0x0 = t728;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t729;
    *(uint8_t*)0x0 = t729;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t730;
    *(uint8_t*)0x0 = t730;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t731;
    *(uint8_t*)0x0 = t731;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t732;
    *(uint8_t*)0x0 = t732;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t733;
    *(uint8_t*)0x0 = t733;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t734;
    *(uint8_t*)0x0 = t734;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;
```
