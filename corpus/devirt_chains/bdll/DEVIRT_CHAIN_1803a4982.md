# Devirtualized pseudocode — chain bdll_1803a4982

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803a4982` |
| seed | `0x85a287424d719f60` |
| insns_emulated | `3682` |
| expected_insns | `1234` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8f4f8e62fda50291` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1193 |
| raw mem_writes | 6117 |
| stmts after lifting | 2716 |
| constant-only writes before fold | 1507 |
| constant-only writes after fold  | 1507 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 808 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.51 |

## Final register state (meta.final_regs)

```
   rax = 0x65930322136cd155
   rcx = 0xa2ba9181e126ebf5
   rdx = 0x80
   r12 = 0xaef6765f971fe49d
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0x8f4f8e62fda50293
```

## CSE common sub-expressions

```
    t1 = (v3170 - v2963)
    t2 = (v3180 - v3163)
    t3 = (v3190 + v3182)
    t4 = (v3163 + v2963)
    t5 = (v3231 - v3224)
    t6 = (v3241 + v3233)
    t7 = (v3224 + v3212)
    t8 = (v3293 - v3286)
    t9 = (v3303 + v3295)
   t10 = (v3286 + v3263)
   t11 = (v3378 + v3263)
   t12 = (v3387 + v3172)
   t13 = (v3442 + v3406)
   t14 = (v3614 * v2978)
   t15 = (v3622 + v2870)
   t16 = (v3636 ^ v3634)
   t17 = (v3640 * v3634)
   t18 = (v3651 >> 0x3c)
   t19 = (v3660 >> 0x20)
   t20 = (v3662 >> (zext<64>(extract<7:0>(v3653)) & 0x3f))
   t21 = (v3669 ^ v3647)
   t22 = (v3685 ^ v3683)
   t23 = (v3687 * v3683)
   t24 = (v3698 >> 0x3c)
   t25 = (v3707 >> 0x20)
   t26 = (v3709 >> (zext<64>(extract<7:0>(v3700)) & 0x3f))
   t27 = (v3676 * v3634)
   t28 = (v3716 ^ v3694)
   t29 = (v3727 * v3683)
   t30 = (v3723 ^ v3734)
   t31 = (v3747 ^ v3745)
   t32 = (v3762 * v3745)
   t33 = (v3773 >> 0x3c)
   t34 = (v3782 >> 0x20)
   t35 = (v3784 >> (zext<64>(extract<7:0>(v3775)) & 0x3f))
   t36 = (v3798 ^ v3738)
   t37 = (v3791 ^ v3769)
   t38 = (v3807 * v3745)
   t39 = (v3814 ^ v3734)
   t40 = (v3836 ^ v3818)
   t41 = (v3838 | v3800)
   t42 = concat(0x0, ((v3875 == 1) ? 0x1 : 0x0))
   t43 = (v3881 ^ v3879)
   t44 = (v3883 * v3879)
   t45 = (v3894 >> 0x3c)
   t46 = (v3903 >> 0x20)
   t47 = (v3905 >> (zext<64>(extract<7:0>(v3896)) & 0x3f))
   t48 = (v3912 ^ v3890)
   t49 = (v3934 * v3879)
   t50 = (v3941 ^ v3734)
   t51 = concat(0x0, ((v3960 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v3987)
   t53 = (v3595 * v3988)
   t54 = (v4006 + v3855)
   t55 = (v4039 - v4047)
   t56 = (v4029 + v3172)
   t57 = (v4020 + v4047)
   t58 = (v3172 - v4191)
   t59 = (v4206 + v4198)
   t60 = (v4191 + v4047)
   t61 = (v4256 * v2844)
   t62 = (v4258 + v4277)
   t63 = (v4285 - v4249)
   t64 = zext<?>(v4376)
   t65 = zext<?>(v4381)
   t66 = zext<?>(v4389)
   t67 = zext<?>(v4392)
   t68 = zext<?>(v4400)
   t69 = zext<?>(v4409)
   t70 = zext<?>(v4412)
   t71 = zext<?>(v4420)
   t72 = zext<?>(v4429)
   t73 = zext<?>(v4438)
   t74 = zext<?>(v4447)
   t75 = (v4455 >> 0x1f)
   t76 = zext<?>(v4464)
   t77 = zext<?>(v4467)
   t78 = (v4475 >> 0x1e)
   t79 = zext<?>(v4484)
   t80 = concat(0x0, (((~(v4501) & ~(v4505)) == 1) ? 0x1 : 0x0))
   t81 = zext<?>(v4534)
   t82 = zext<?>(v4545)
   t83 = zext<?>(v4554)
   t84 = (v4555 << 0x1f)
   t85 = (v4448 | v4565)
   t86 = zext<?>(v4579)
   t87 = zext<?>(v4587)
   t88 = (v4374 >> 0x3e)
   t89 = concat(extract<63:8>(v4595), (extract<7:0>(v4595) + zext<?>(v4604)))
   t90 = zext<?>(v4618)
   t91 = zext<?>(v4627)
   t92 = concat(extract<63:8>(v4565), ((v4641 == 1) ? 0x1 : 0x0))
   t93 = concat(0x0, ((((~(v4501) & ~(v4505)) == 1) ? 0x1 : 0x0) & ((v4641 == 1) ? 0x1 : 0x0)))
   t94 = concat(0x7fff001fed, (((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0))
   t95 = concat(0x7fff001fed, ((((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0) | ((((~(v4501) & ~(v4505)) == 1) ? 0x1 : 0x0) & ((v4641 == 1) ? 0x1 : 0x0))))
   t96 = (v4572 & v4688)
   t97 = concat(extract<63:8>(v4595), ((extract<7:0>(v4595) + zext<?>(v4604)) - ((((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0) | ((((~(v4501) & ~(v4505)) == 1) ? 0x1 : 0x0) & ((v4641 == 1) ? 0x1 : 0x0)))))
   t98 = zext<?>(v4706)
   t99 = (v4707 << 0x3e)
  t100 = (v4690 | v4709)
  t101 = -(v4716)
  t102 = (v5947 ^ v5943)
  t103 = (v5949 * v5943)
  t104 = (v5960 >> 0x3c)
  t105 = (v5969 >> 0x20)
  t106 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
  t107 = (v5987 ^ v5985)
  t108 = (v5989 * v5985)
  t109 = (v6000 >> 0x3c)
  t110 = (v6009 >> 0x20)
  t111 = (v6011 >> (zext<64>(extract<7:0>(v6002)) & 0x3f))
  t112 = (v5978 ^ v5956)
  t113 = (v6025 * v5943)
  t114 = (v6018 ^ v5996)
  t115 = (v6036 * v5985)
  t116 = (v6032 ^ v6043)
  t117 = (v6054 ^ v6047)
  t118 = (v6065 ^ v6063)
  t119 = (v6067 * v6063)
  t120 = (v6078 >> 0x3c)
  t121 = (v6087 >> 0x20)
  t122 = (v6089 >> (zext<64>(extract<7:0>(v6080)) & 0x3f))
  t123 = (v6096 ^ v6074)
  t124 = (v6103 * v6063)
  t125 = (v6110 ^ v6043)
  t126 = (v6121 ^ v6114)
  t127 = (v6132 ^ v6130)
  t128 = (v6136 * v6130)
  t129 = (v6147 >> 0x3c)
  t130 = (v6156 >> 0x20)
  t131 = (v6158 >> (zext<64>(extract<7:0>(v6149)) & 0x3f))
  t132 = (v6123 | v6056)
  t133 = (v6165 ^ v6143)
  t134 = (v6179 * v6130)
  t135 = (v6186 ^ v6043)
  t136 = (v6197 ^ v6190)
  t137 = (v6199 | v6172)
  t138 = concat(0x0, ((v6215 == 1) ? 0x1 : 0x0))
  t139 = (v6243 ^ v6241)
  t140 = (v6245 * v6241)
  t141 = (v6256 >> 0x3c)
  t142 = (v6265 >> 0x20)
  t143 = (v6267 >> (zext<64>(extract<7:0>(v6258)) & 0x3f))
  t144 = (v6274 ^ v6252)
  t145 = (v6281 * v6241)
  t146 = (v6288 ^ v6043)
  t147 = (v6317 ^ v6315)
  t148 = (v6319 * v6315)
  t149 = (v6330 >> 0x3c)
  t150 = (v6339 >> 0x20)
  t151 = (v6341 >> (zext<64>(extract<7:0>(v6332)) & 0x3f))
  t152 = (v6355 + v6307)
  t153 = (v6348 ^ v6326)
  t154 = (v6365 * v6315)
  t155 = (v6372 ^ v3734)
  t156 = (v6513 + v6505)
  t157 = (v7052 - v7045)
  t158 = (v7062 + v7054)
  t159 = zext<?>(v7206)
  t160 = zext<?>(v7211)
  t161 = zext<?>(v7219)
  t162 = zext<?>(v7222)
  t163 = (v7230 >> 0x18)
  t164 = zext<?>(v7239)
  t165 = zext<?>(v7242)
  t166 = concat(0x0, ((v7259 == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v7267)
  t168 = (v7270 << 0x18)
  t169 = (v7223 | v7272)
  t170 = (v7286 >> 0x30)
  t171 = concat(0x0, ((v7320 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v7324)
  t173 = zext<?>(v7332)
  t174 = (v7333 << 0x30)
  t175 = (v7279 & v7348)
  t176 = (v7350 | v7341)
  t177 = (v7364 * v7357)
  t178 = zext<?>(v7530)
  t179 = zext<?>(v7533)
  t180 = concat(0x0, (((~(v7575) & ~(v7579)) == 1) ? 0x1 : 0x0))
  t181 = zext<?>(v7583)
  t182 = zext<?>(v7586)
  t183 = (v7587 << 0x18)
  t184 = (v7534 | v7597)
  t185 = zext<?>(v7611)
  t186 = zext<?>(v7641)
  t187 = concat(0x0, (((~(v7659) & ~(v7663)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, ((v7689 == 1) ? 0x1 : 0x0))
  t189 = zext<?>(v7693)
  t190 = zext<?>(v7701)
  t191 = zext<?>(v7709)
  t192 = (v7710 << 0x30)
  t193 = (v7604 & v7725)
  t194 = (v7727 | v7718)
  t195 = (v7741 * v7734)
  t196 = (v7890 - v3406)
  t197 = (v7892 + v7900)
  t198 = (v7910 - v3212)
  t199 = (v8037 * v8019)
  t200 = (v8043 + v8039)
  t201 = -(v8019)
  t202 = (v8175 - v8168)
  t203 = (v8185 + v8177)
  t204 = (v8606 - v8548)
  t205 = (v8632 + v8624)
  t206 = (v9352 * v9350)
  t207 = (v9358 >> 0x20)
  t208 = (v9367 >> 0x3c)
  t209 = (v9360 >> (zext<64>(extract<7:0>(v9369)) & 0x3f))
  t210 = (v9376 ^ v9354)
  t211 = (v9387 * v9350)
  t212 = (v9394 ^ v9348)
  t213 = (v9433 * v9398)
  t214 = (v9439 ^ v9435)
  t215 = (v9412 << (zext<64>(extract<7:0>(v9441)) & 0x3f))
  t216 = (v9471 * v9398)
  t217 = (v9477 ^ v9348)
  t218 = (v9479 ^ v9473)
  t219 = (v9493 * v9398)
  t220 = (v9499 - v9495)
  t221 = extract<63:56>(v2059)
  t222 = extract<55:48>(v2059)
  t223 = extract<47:40>(v2059)
  t224 = extract<39:32>(v2059)
  t225 = extract<31:24>(v2059)
  t226 = extract<23:16>(v2059)
  t227 = extract<15:8>(v2059)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2056)
  t236 = extract<55:48>(v2056)
  t237 = extract<47:40>(v2056)
  t238 = extract<39:32>(v2056)
  t239 = extract<31:24>(v2056)
  t240 = extract<23:16>(v2056)
  t241 = extract<15:8>(v2056)
  t242 = extract<63:56>(v2048)
  t243 = extract<55:48>(v2048)
  t244 = extract<47:40>(v2048)
  t245 = extract<39:32>(v2048)
  t246 = extract<31:24>(v2048)
  t247 = extract<23:16>(v2048)
  t248 = extract<15:8>(v2048)
  t249 = extract<63:56>(v2049)
  t250 = extract<55:48>(v2049)
  t251 = extract<47:40>(v2049)
  t252 = extract<39:32>(v2049)
  t253 = extract<31:24>(v2049)
  t254 = extract<23:16>(v2049)
  t255 = extract<15:8>(v2049)
  t256 = extract<63:56>(v2055)
  t257 = extract<55:48>(v2055)
  t258 = extract<47:40>(v2055)
  t259 = extract<39:32>(v2055)
  t260 = extract<31:24>(v2055)
  t261 = extract<23:16>(v2055)
  t262 = extract<15:8>(v2055)
  t263 = extract<63:56>(v2054)
  t264 = extract<55:48>(v2054)
  t265 = extract<47:40>(v2054)
  t266 = extract<39:32>(v2054)
  t267 = extract<31:24>(v2054)
  t268 = extract<23:16>(v2054)
  t269 = extract<15:8>(v2054)
  t270 = extract<63:56>(v2051)
  t271 = extract<55:48>(v2051)
  t272 = extract<47:40>(v2051)
  t273 = extract<39:32>(v2051)
  t274 = extract<31:24>(v2051)
  t275 = extract<23:16>(v2051)
  t276 = extract<15:8>(v2051)
  t277 = extract<63:56>(v2247)
  t278 = extract<55:48>(v2247)
  t279 = extract<47:40>(v2247)
  t280 = extract<39:32>(v2247)
  t281 = extract<31:24>(v2247)
  t282 = extract<23:16>(v2247)
  t283 = extract<15:8>(v2247)
  t284 = extract<63:56>(v2058)
  t285 = extract<55:48>(v2058)
  t286 = extract<47:40>(v2058)
  t287 = extract<39:32>(v2058)
  t288 = extract<31:24>(v2058)
  t289 = extract<23:16>(v2058)
  t290 = extract<15:8>(v2058)
  t291 = extract<63:56>(v2053)
  t292 = extract<55:48>(v2053)
  t293 = extract<47:40>(v2053)
  t294 = extract<39:32>(v2053)
  t295 = extract<31:24>(v2053)
  t296 = extract<23:16>(v2053)
  t297 = extract<15:8>(v2053)
  t298 = extract<63:56>(v2057)
  t299 = extract<55:48>(v2057)
  t300 = extract<47:40>(v2057)
  t301 = extract<39:32>(v2057)
  t302 = extract<31:24>(v2057)
  t303 = extract<23:16>(v2057)
  t304 = extract<15:8>(v2057)
  t305 = extract<63:56>(v2805)
  t306 = extract<55:48>(v2805)
  t307 = extract<47:40>(v2805)
  t308 = extract<39:32>(v2805)
  t309 = extract<31:24>(v2805)
  t310 = extract<23:16>(v2805)
  t311 = extract<15:8>(v2805)
  t312 = extract<63:56>(v2818)
  t313 = extract<55:48>(v2818)
  t314 = extract<47:40>(v2818)
  t315 = extract<39:32>(v2818)
  t316 = extract<31:24>(v2818)
  t317 = extract<23:16>(v2818)
  t318 = extract<15:8>(v2818)
  t319 = extract<63:56>(v2844)
  t320 = extract<55:48>(v2844)
  t321 = extract<47:40>(v2844)
  t322 = extract<39:32>(v2844)
  t323 = extract<31:24>(v2844)
  t324 = extract<23:16>(v2844)
  t325 = extract<15:8>(v2844)
  t326 = extract<63:56>(v2857)
  t327 = extract<55:48>(v2857)
  t328 = extract<47:40>(v2857)
  t329 = extract<39:32>(v2857)
  t330 = extract<31:24>(v2857)
  t331 = extract<23:16>(v2857)
  t332 = extract<15:8>(v2857)
  t333 = extract<63:56>(v2870)
  t334 = extract<55:48>(v2870)
  t335 = extract<47:40>(v2870)
  t336 = extract<39:32>(v2870)
  t337 = extract<31:24>(v2870)
  t338 = extract<23:16>(v2870)
  t339 = extract<15:8>(v2870)
  t340 = extract<63:56>(v2937)
  t341 = extract<55:48>(v2937)
  t342 = extract<47:40>(v2937)
  t343 = extract<39:32>(v2937)
  t344 = extract<31:24>(v2937)
  t345 = extract<23:16>(v2937)
  t346 = extract<15:8>(v2937)
  t347 = extract<63:56>(v2965)
  t348 = extract<55:48>(v2965)
  t349 = extract<47:40>(v2965)
  t350 = extract<39:32>(v2965)
  t351 = extract<31:24>(v2965)
  t352 = extract<23:16>(v2965)
  t353 = extract<15:8>(v2965)
  t354 = extract<63:56>(v2978)
  t355 = extract<55:48>(v2978)
  t356 = extract<47:40>(v2978)
  t357 = extract<39:32>(v2978)
  t358 = extract<31:24>(v2978)
  t359 = extract<23:16>(v2978)
  t360 = extract<15:8>(v2978)
  t361 = extract<63:56>(v3212)
  t362 = extract<55:48>(v3212)
  t363 = extract<47:40>(v3212)
  t364 = extract<39:32>(v3212)
  t365 = extract<31:24>(v3212)
  t366 = extract<23:16>(v3212)
  t367 = extract<15:8>(v3212)
  t368 = extract<63:56>(v3325)
  t369 = extract<55:48>(v3325)
  t370 = extract<47:40>(v3325)
  t371 = extract<39:32>(v3325)
  t372 = extract<31:24>(v3325)
  t373 = extract<23:16>(v3325)
  t374 = extract<15:8>(v3325)
  t375 = extract<63:56>(v3406)
  t376 = extract<55:48>(v3406)
  t377 = extract<47:40>(v3406)
  t378 = extract<39:32>(v3406)
  t379 = extract<31:24>(v3406)
  t380 = extract<23:16>(v3406)
  t381 = extract<15:8>(v3406)
  t382 = extract<63:56>(v3444)
  t383 = extract<55:48>(v3444)
  t384 = extract<47:40>(v3444)
  t385 = extract<39:32>(v3444)
  t386 = extract<31:24>(v3444)
  t387 = extract<23:16>(v3444)
  t388 = extract<15:8>(v3444)
  t389 = extract<63:56>(v3638)
  t390 = extract<55:48>(v3638)
  t391 = extract<47:40>(v3638)
  t392 = extract<39:32>(v3638)
  t393 = extract<31:24>(v3638)
  t394 = extract<23:16>(v3638)
  t395 = extract<15:8>(v3638)
  t396 = extract<63:56>(v3734)
  t397 = extract<55:48>(v3734)
  t398 = extract<47:40>(v3734)
  t399 = extract<39:32>(v3734)
  t400 = extract<31:24>(v3734)
  t401 = extract<23:16>(v3734)
  t402 = extract<15:8>(v3734)
  t403 = extract<63:56>(v3921)
  t404 = extract<55:48>(v3921)
  t405 = extract<47:40>(v3921)
  t406 = extract<39:32>(v3921)
  t407 = extract<31:24>(v3921)
  t408 = extract<23:16>(v3921)
  t409 = extract<15:8>(v3921)
  t410 = (v3945 - v3952)
  t411 = (extract<31:0>(v3985) & extract<31:0>(v3877))
  t412 = extract<63:56>(v3988)
  t413 = extract<55:48>(v3988)
  t414 = extract<47:40>(v3988)
  t415 = extract<39:32>(v3988)
  t416 = extract<31:24>(v3987)
  t417 = extract<23:16>(v3987)
  t418 = extract<15:8>(v3987)
  t419 = extract<63:56>(v4228)
  t420 = extract<55:48>(v4228)
  t421 = extract<47:40>(v4228)
  t422 = extract<39:32>(v4228)
  t423 = extract<31:24>(v4228)
  t424 = extract<23:16>(v4228)
  t425 = extract<15:8>(v4228)
  t426 = extract<63:56>(v4258)
  t427 = extract<55:48>(v4258)
  t428 = extract<47:40>(v4258)
  t429 = extract<39:32>(v4258)
  t430 = extract<31:24>(v4258)
  t431 = extract<23:16>(v4258)
  t432 = extract<15:8>(v4258)
  t433 = extract<31:0>(v4374)
  t434 = (v4376 & 0x7fffffff)
  t435 = (v4389 & 0x3830c729)
  t436 = (v4392 + v4392)
  t437 = extract<31:0>((0x7830c729 + v4374))
  t438 = (v4409 & 0x7fffffff)
  t439 = -(v4400)
  t440 = (v4420 + extract<31:0>(v4374))
  t441 = (v4429 + 0x7830c729)
  t442 = (v4438 & 0x7fffffff)
  t443 = extract<31:0>(v4457)
  t444 = (v4464 & 0x7fffffff)
  t445 = (extract<31:0>(v4477) & 0x699e75f9)
  t446 = (v4447 - v4412)
  t447 = (v4412 - v4381)
  t448 = ((extract<31:0>(v4457) + 0x34cf3afc) + zext<?>(v4528))
  t449 = (v4534 - v4484)
  t450 = (v4545 - extract<31:0>(v4507))
  t451 = (v4554 & 0x7fffffff)
  t452 = (v4534 & 0x7fffffff)
  t453 = (v4587 - v4467)
  t454 = (v4484 + extract<31:0>(v4507))
  t455 = -(v4618)
  t456 = (v4627 & 0x7fffffff)
  t457 = (v4579 - v4587)
  t458 = ((extract<7:0>(v4595) + zext<?>(v4604)) - ((((~(v4654) & ~(v4658)) == 1) ? 0x1 : 0x0) | ((((~(v4501) & ~(v4505)) == 1) ? 0x1 : 0x0) & ((v4641 == 1) ? 0x1 : 0x0))))
  t459 = zext<?>(v4705)
  t460 = extract<63:56>(v4737)
  t461 = extract<55:48>(v4737)
  t462 = extract<47:40>(v4737)
  t463 = extract<39:32>(v4737)
  t464 = extract<31:24>(v4737)
  t465 = extract<23:16>(v4737)
  t466 = extract<15:8>(v4737)
  t467 = extract<31:24>(v5869)
  t468 = extract<23:16>(v5869)
  t469 = extract<15:8>(v5869)
  t470 = extract<7:0>(v5869)
  t471 = extract<31:0>(v5869)
  t472 = extract<63:56>(v6376)
  t473 = extract<55:48>(v6376)
  t474 = extract<47:40>(v6376)
  t475 = extract<39:32>(v6376)
  t476 = extract<31:24>(v6376)
  t477 = extract<23:16>(v6376)
  t478 = extract<15:8>(v6376)
  t479 = extract<63:56>(v6809)
  t480 = extract<55:48>(v6809)
  t481 = extract<47:40>(v6809)
  t482 = extract<39:32>(v6809)
  t483 = extract<31:24>(v6809)
  t484 = extract<23:16>(v6809)
  t485 = extract<15:8>(v6809)
  t486 = extract<63:56>(v7170)
  t487 = extract<55:48>(v7170)
  t488 = extract<47:40>(v7170)
  t489 = extract<39:32>(v7170)
  t490 = extract<31:24>(v7170)
  t491 = extract<23:16>(v7170)
  t492 = extract<15:8>(v7170)
  t493 = extract<31:0>(v7204)
  t494 = (v7206 & 0xffffff)
  t495 = extract<31:0>((0x8 + v7204))
  t496 = (v7219 & 0xffffff)
  t497 = extract<31:0>(v7232)
  t498 = (v7239 & 0xffffff)
  t499 = (v7222 - 0x8)
  t500 = extract<31:0>((v7265 + v7232))
  t501 = extract<63:56>(v7288)
  t502 = extract<55:48>(v7288)
  t503 = extract<47:40>(v7288)
  t504 = extract<39:32>(v7288)
  t505 = extract<31:24>(v7288)
  t506 = extract<23:16>(v7288)
  t507 = extract<15:8>(v7288)
  t508 = (v7267 & 0xffffff)
  t509 = (extract<31:0>(v7322) & extract<31:0>(v7265))
  t510 = (v7324 + extract<31:0>(v7295))
  t511 = extract<31:0>((v7488 + v7204))
  t512 = (v7530 & 0xffffff)
  t513 = (v7211 - v7533)
  t514 = extract<31:0>((v7581 + v7543))
  t515 = (extract<31:0>(v7232) + v7583)
  t516 = (v7586 & 0xffffff)
  t517 = (extract<31:0>(v7639) + 0x2e06)
  t518 = (v7242 - v7611)
  t519 = (v7583 & 0xffffff)
  t520 = (extract<31:0>(v7691) & extract<31:0>(v7581))
  t521 = (v7693 | extract<31:0>(v7665))
  t522 = (v7701 + v7641)
  t523 = extract<63:56>(v7991)
  t524 = extract<55:48>(v7991)
  t525 = extract<47:40>(v7991)
  t526 = extract<39:32>(v7991)
  t527 = extract<31:24>(v7991)
  t528 = extract<23:16>(v7991)
  t529 = extract<15:8>(v7991)
  t530 = extract<63:56>(v8406)
  t531 = extract<55:48>(v8406)
  t532 = extract<47:40>(v8406)
  t533 = extract<39:32>(v8406)
  t534 = extract<31:24>(v8406)
  t535 = extract<23:16>(v8406)
  t536 = extract<15:8>(v8406)
  t537 = extract<63:56>(v8158)
  t538 = extract<55:48>(v8158)
  t539 = extract<47:40>(v8158)
  t540 = extract<39:32>(v8158)
  t541 = extract<31:24>(v8158)
  t542 = extract<23:16>(v8158)
  t543 = extract<15:8>(v8158)
  t544 = extract<63:56>(v8634)
  t545 = extract<55:48>(v8634)
  t546 = extract<47:40>(v8634)
  t547 = extract<39:32>(v8634)
  t548 = extract<31:24>(v8634)
  t549 = extract<23:16>(v8634)
  t550 = extract<15:8>(v8634)
  t551 = extract<63:56>(v9210)
  t552 = extract<55:48>(v9210)
  t553 = extract<47:40>(v9210)
  t554 = extract<39:32>(v9210)
  t555 = extract<31:24>(v9210)
  t556 = extract<23:16>(v9210)
  t557 = extract<15:8>(v9210)
  t558 = extract<63:56>(v9214)
  t559 = extract<55:48>(v9214)
  t560 = extract<47:40>(v9214)
  t561 = extract<39:32>(v9214)
  t562 = extract<31:24>(v9214)
  t563 = extract<23:16>(v9214)
  t564 = extract<15:8>(v9214)
  t565 = extract<63:56>(v9230)
  t566 = extract<55:48>(v9230)
  t567 = extract<47:40>(v9230)
  t568 = extract<39:32>(v9230)
  t569 = extract<31:24>(v9230)
  t570 = extract<23:16>(v9230)
  t571 = extract<15:8>(v9230)
  t572 = extract<63:56>(v9188)
  t573 = extract<55:48>(v9188)
  t574 = extract<47:40>(v9188)
  t575 = extract<39:32>(v9188)
  t576 = extract<31:24>(v9188)
  t577 = extract<23:16>(v9188)
  t578 = extract<15:8>(v9188)
  t579 = extract<63:56>(v9222)
  t580 = extract<55:48>(v9222)
  t581 = extract<47:40>(v9222)
  t582 = extract<39:32>(v9222)
  t583 = extract<31:24>(v9222)
  t584 = extract<23:16>(v9222)
  t585 = extract<15:8>(v9222)
  t586 = extract<7:0>(v9495)
  t587 = (0x2 * extract<7:0>(v9495))
  t588 = (0x3 * extract<7:0>(v9495))
  t589 = (0x4 * extract<7:0>(v9495))
  t590 = (0x5 * extract<7:0>(v9495))
  t591 = (0x6 * extract<7:0>(v9495))
  t592 = (0x7 * extract<7:0>(v9495))
  t593 = (0x8 * extract<7:0>(v9495))
  t594 = (0x9 * extract<7:0>(v9495))
  t595 = (0xa * extract<7:0>(v9495))
  t596 = (0xb * extract<7:0>(v9495))
  t597 = (0xc * extract<7:0>(v9495))
  t598 = (0xd * extract<7:0>(v9495))
  t599 = (0xe * extract<7:0>(v9495))
  t600 = (0xf * extract<7:0>(v9495))
  t601 = (0x10 * extract<7:0>(v9495))
  t602 = (0x11 * extract<7:0>(v9495))
  t603 = (0x12 * extract<7:0>(v9495))
  t604 = (0x13 * extract<7:0>(v9495))
  t605 = (0x14 * extract<7:0>(v9495))
  t606 = (0x15 * extract<7:0>(v9495))
  t607 = (0x16 * extract<7:0>(v9495))
  t608 = (0x17 * extract<7:0>(v9495))
  t609 = (0x18 * extract<7:0>(v9495))
  t610 = (0x19 * extract<7:0>(v9495))
  t611 = (0x1a * extract<7:0>(v9495))
  t612 = (0x1b * extract<7:0>(v9495))
  t613 = (0x1c * extract<7:0>(v9495))
  t614 = (0x1d * extract<7:0>(v9495))
  t615 = (0x1e * extract<7:0>(v9495))
  t616 = (0x1f * extract<7:0>(v9495))
  t617 = (0x20 * extract<7:0>(v9495))
  t618 = (0x21 * extract<7:0>(v9495))
  t619 = (0x22 * extract<7:0>(v9495))
  t620 = (0x23 * extract<7:0>(v9495))
  t621 = (0x24 * extract<7:0>(v9495))
  t622 = (0x25 * extract<7:0>(v9495))
  t623 = (0x26 * extract<7:0>(v9495))
  t624 = (0x27 * extract<7:0>(v9495))
  t625 = (0x28 * extract<7:0>(v9495))
  t626 = (0x29 * extract<7:0>(v9495))
  t627 = (0x2a * extract<7:0>(v9495))
  t628 = (0x2b * extract<7:0>(v9495))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a3d258: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180a0970e: mov rbp, rsp
    rbp = v2770;

    // 0x180a09718: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180a09723: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180a0972c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180a09735: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180a09741: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180a0974a: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180a09759: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180a09771: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180a09779: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x180a0979a: mov rax, rbx
    rax = v2908;

    // 0x180a0979d: sub rax, rsi
    rax = v2910;

    // 0x180a097a4: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180a097b0: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180a097ce: mov r14, qword ptr [r12 + 0x120]
    r14 = v2058;

    // 0x180a097d6: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180a097e2: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x180a097fc: mov rcx, rsi
    rcx = v2885;

    // 0x180a097ff: mov r10, rsi
    r10 = v2885;

    // 0x180a09811: mov r8, rcx
    r8 = v3041;

    // 0x180a09818: or rax, r8
    rax = v3006;

    // 0x180a0981b: mov r8, r10
    r8 = v3015;

    // 0x180a09846: or rax, rcx
    rax = v3109;

    // 0x180a09849: mov rcx, rbx
    rcx = v2908;

    // 0x180a09857: mov r13, r10
    r13 = v3015;

    // 0x180a0986e: mov r10, rbx
    r10 = v2908;

    // 0x180a09871: sub r10, r14
    r10 = t1;

    // 0x180a09874: mov rcx, r10
    rcx = v3172;

    // 0x180a09877: sub rcx, rax
    rcx = t2;

    // 0x180a09884: add rsi, rcx
    rsi = t3;

    // 0x180a0988b: add rax, r14
    rax = t4;

    // 0x180a0988e: mov r8, r14
    r8 = v2963;

    // 0x180a09891: add rax, rsi
    rax = v3204;

    // 0x180a098a1: mov rcx, r10
    rcx = v3172;

    // 0x180a098a4: sub rcx, r14
    rcx = t5;

    // 0x180a098b1: add rsi, rcx
    rsi = t6;

    // 0x180a098b8: add r14, r8
    r14 = t7;

    // 0x180a098bb: mov r15, r8
    r15 = v3212;

    // 0x180a098c5: add r14, rsi
    r14 = v3255;

    // 0x180a098d5: mov rcx, r10
    rcx = v3172;

    // 0x180a098d8: sub rcx, r8
    rcx = t8;

    // 0x180a098e5: add rsi, rcx
    rsi = t9;

    // 0x180a098ec: add r8, r15
    r8 = t10;

    // 0x180a098ef: add r8, rsi
    r8 = v3317;

    // 0x180a09903: mov r8, r11
    r8 = v2887;

    // 0x180a0993e: add rsi, r15
    rsi = t11;

    // 0x180a09948: lea r15, [rcx + r10]
    r15 = t12;

    // 0x180a0995e: add rcx, rsi
    rcx = t13;

    // 0x180a099ba: mov rax, qword ptr [rbp - 0xd8]
    rax = v2831;

    // 0x180a099fb: imul rcx, rdi
    rcx = t14;

    // 0x180a099ff: add rcx, qword ptr [rbp - 0xc8]
    rcx = t15;

    // 0x180a09a10: mov r9, rcx
    r9 = v3626;

    // 0x180a09a13: mov rax, rcx
    rax = v3626;

    // 0x180a09a16: xor r9, rsi
    r9 = t16;

    // 0x180a09a19: imul r9, rsi
    r9 = t17;

    // 0x180a09a1d: mov rcx, r9
    rcx = v3647;

    // 0x180a09a20: shr rcx, 0x3c
    rcx = t18;

    // 0x180a09a24: mov r13, r9
    r13 = v3647;

    // 0x180a09a27: shr r13, 0x20
    r13 = t19;

    // 0x180a09a2b: shr r13, cl
    r13 = t20;

    // 0x180a09a2e: xor r13, r9
    r13 = t21;

    // 0x180a09a3b: mov r11, rax
    r11 = v3638;

    // 0x180a09a3e: xor r11, r9
    r11 = t22;

    // 0x180a09a41: imul r11, r9
    r11 = t23;

    // 0x180a09a45: mov rcx, r11
    rcx = v3694;

    // 0x180a09a48: shr rcx, 0x3c
    rcx = t24;

    // 0x180a09a4c: mov rdx, r11
    rdx = v3694;

    // 0x180a09a4f: shr rdx, 0x20
    rdx = t25;

    // 0x180a09a53: shr rdx, cl
    rdx = t26;

    // 0x180a09a56: imul r13, rsi
    r13 = t27;

    // 0x180a09a5a: xor rdx, r11
    rdx = t28;

    // 0x180a09a5d: imul rdx, r9
    rdx = t29;

    // 0x180a09a61: xor r13, rdx
    r13 = t30;

    // 0x180a09a6e: mov r9, rax
    r9 = v3638;

    // 0x180a09a71: mov rsi, rax
    rsi = v3638;

    // 0x180a09a78: xor r9, rdi
    r9 = t31;

    // 0x180a09a7b: imul r9, rdi
    r9 = t32;

    // 0x180a09a7f: mov rcx, r9
    rcx = v3769;

    // 0x180a09a82: shr rcx, 0x3c
    rcx = t33;

    // 0x180a09a86: mov r11, r9
    r11 = v3769;

    // 0x180a09a89: shr r11, 0x20
    r11 = t34;

    // 0x180a09a8d: shr r11, cl
    r11 = t35;

    // 0x180a09a9a: xor rcx, r13
    rcx = t36;

    // 0x180a09a9d: xor r11, r9
    r11 = t37;

    // 0x180a09aa0: imul r11, rdi
    r11 = t38;

    // 0x180a09aa4: xor r11, rdx
    r11 = t39;

    // 0x180a09ab8: xor r9, r11
    r9 = t40;

    // 0x180a09ac5: sub r12, qword ptr [rbp - 0x20]
    r12 = v3847;

    // 0x180a09acb: or r9, rcx
    r9 = t41;

    // 0x180a09ace: sete al
    rax = t42;

    // 0x180a09adb: mov r11, rsi
    r11 = v3749;

    // 0x180a09ade: xor r11, r9
    r11 = t43;

    // 0x180a09ae1: imul r11, r9
    r11 = t44;

    // 0x180a09ae5: mov rcx, r11
    rcx = v3890;

    // 0x180a09ae8: shr rcx, 0x3c
    rcx = t45;

    // 0x180a09aec: mov r13, r11
    r13 = v3890;

    // 0x180a09aef: shr r13, 0x20
    r13 = t46;

    // 0x180a09af3: shr r13, cl
    r13 = t47;

    // 0x180a09b00: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2965;

    // 0x180a09b08: xor r13, r11
    r13 = t48;

    // 0x180a09b0b: imul r13, r9
    r13 = t49;

    // 0x180a09b0f: xor r13, rdx
    r13 = t50;

    // 0x180a09b1f: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3444;

    // 0x180a09b30: sete cl
    rcx = t51;

    // 0x180a09b33: and ecx, eax
    rcx = t52;

    // 0x180a09b39: imul rbx, rcx
    rbx = t53;

    // 0x180a09b3d: add rbx, r12
    rbx = t54;

    // 0x180a09b5a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3472;

    // 0x180a09b61: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3212;

    // 0x180a09b68: sub rcx, r9
    rcx = t55;

    // 0x180a09b6b: mov r15, qword ptr [rbp - 0x38]
    r15 = v2906;

    // 0x180a09b73: add rax, r10
    rax = t56;

    // 0x180a09b76: sub rax, rcx
    rax = v4063;

    // 0x180a09b79: add r14, r9
    r14 = t57;

    // 0x180a09b7c: add r14, rcx
    r14 = v4079;

    // 0x180a09b7f: mov r11, qword ptr [rbp - 0x30]
    r11 = v3527;

    // 0x180a09b87: add r14, rax
    r14 = v4087;

    // 0x180a09bc5: add rsi, rdx
    rsi = v4147;

    // 0x180a09be0: sub r10, rdx
    r10 = t58;

    // 0x180a09bed: add rax, r10
    rax = t59;

    // 0x180a09bf4: add rdx, r9
    rdx = t60;

    // 0x180a09bf7: add rdx, rax
    rdx = v4220;

    // 0x180a09c15: imul rcx, qword ptr [rbp - 8]
    rcx = t61;

    // 0x180a09c28: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2924;

    // 0x180a09c2f: add rcx, rax
    rcx = t62;

    // 0x180a09c32: sub rcx, rsi
    rcx = t63;

    // 0x180a09c49: sub rax, rcx
    rax = v4311;

    // 0x180a09c4c: add rsi, rcx
    rsi = v4319;

    // 0x180a09c53: add rsi, rax
    rsi = v4339;

    // 0x180a09c61: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2805;

    // 0x180a09c65: mov eax, esi
    rax = t64;

    // 0x180a09c6c: and eax, edi
    rax = t65;

    // 0x180a09c6e: mov ecx, esi
    rcx = t66;

    // 0x180a09c70: and ecx, 0x3830c729
    rcx = t67;

    // 0x180a09c76: add ecx, ecx
    rcx = t68;

    // 0x180a09c78: lea r9d, [rsi + 0x7830c729]
    r9 = t69;

    // 0x180a09c7f: and r9d, edi
    r9 = t70;

    // 0x180a09c82: neg ecx
    rcx = t71;

    // 0x180a09c84: add ecx, esi
    rcx = t72;

    // 0x180a09c86: add ecx, 0x7830c729
    rcx = t73;

    // 0x180a09c8c: and ecx, edi
    rcx = t74;

    // 0x180a09c8e: mov r15, rsi
    r15 = v4374;

    // 0x180a09c91: shr r15, 0x1f
    r15 = t75;

    // 0x180a09c95: mov edx, r15d
    rdx = t76;

    // 0x180a09c98: and edx, edi
    rdx = t77;

    // 0x180a09c9a: mov r13, rsi
    r13 = v4374;

    // 0x180a09c9d: shr r13, 0x1e
    r13 = t78;

    // 0x180a09ca1: and r13d, 0x699e75f9
    r13 = t79;

    // 0x180a09cae: seta r12b
    r12 = t80;

    // 0x180a09cbc: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3325;

    // 0x180a09cc3: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3357;

    // 0x180a09cd1: adc r15d, 0x34cf3afc
    r15 = t81;

    // 0x180a09cd8: mov eax, r15d
    rax = t81;

    // 0x180a09cdb: sub eax, r13d
    rax = t82;

    // 0x180a09cde: sub eax, r12d
    rax = t83;

    // 0x180a09ce1: mov r8d, eax
    r8 = t83;

    // 0x180a09ce4: shl rax, 0x1f
    rax = t84;

    // 0x180a09ce8: or rcx, rax
    rcx = t85;

    // 0x180a09ceb: and r8d, edi
    r8 = t86;

    // 0x180a09cee: and r15d, edi
    r15 = t87;

    // 0x180a09cf1: shr rsi, 0x3e
    rsi = t88;

    // 0x180a09cf8: adc sil, 0
    rsi = t89;

    // 0x180a09cfc: add r13d, r12d
    r13 = t90;

    // 0x180a09cff: neg r13d
    r13 = t91;

    // 0x180a09d09: sete al
    rax = t92;

    // 0x180a09d0c: and r12b, al
    r12 = t93;

    // 0x180a09d12: mov rax, qword ptr [rbp - 0x20]
    rax = v3495;

    // 0x180a09d1d: lea rax, [rax + rdx]
    rax = v4662;

    // 0x180a09d2c: seta al
    rax = t94;

    // 0x180a09d2f: or al, r12b
    rax = t95;

    // 0x180a09d3c: and rcx, rdi
    rcx = t96;

    // 0x180a09d3f: sub sil, al
    rsi = t97;

    // 0x180a09d42: movzx eax, sil
    rax = t98;

    // 0x180a09d46: shl rax, 0x3e
    rax = t99;

    // 0x180a09d4a: or rcx, rax
    rcx = t100;

    // 0x180a09d4d: sub rdx, rcx
    rdx = t101;

    // 0x180a09d50: mov r15, qword ptr [rbp - 0x38]
    r15 = v2906;

    // 0x180a09d58: add rdx, rcx
    rdx = v4716;

    // 0x180a09d69: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3015;

    // 0x180a09d70: mov rsi, r9
    rsi = v4758;

    // 0x180a09d73: xor rsi, rdx
    rsi = v4756;

    // 0x180a09d7a: mov rcx, rsi
    rcx = v4769;

    // 0x180a09d81: mov rax, rsi
    rax = v4769;

    // 0x180a09d95: mov r8, r9
    r8 = v4758;

    // 0x180a09d98: mov r11, r9
    r11 = v4758;

    // 0x180a09d9b: xor r8, rdi
    r8 = v4798;

    // 0x180a09da2: mov rcx, r8
    rcx = v4811;

    // 0x180a09da9: mov r9, r8
    r9 = v4811;

    // 0x180a09dcb: mov rdi, r11
    rdi = v4802;

    // 0x180a09dce: xor rdi, rsi
    rdi = v4862;

    // 0x180a09dd5: mov rcx, rdi
    rcx = v4873;

    // 0x180a09ddc: mov rdx, rdi
    rdx = v4873;

    // 0x180a09dfa: mov rdi, r11
    rdi = v4802;

    // 0x180a09dfd: xor rdi, rsi
    rdi = v4920;

    // 0x180a09e04: mov rcx, rdi
    rcx = v4931;

    // 0x180a09e0b: mov r8, rdi
    r8 = v4931;

    // 0x180a09e63: mov r8, r11
    r8 = v4802;

    // 0x180a09e66: xor r8, rdi
    r8 = v5040;

    // 0x180a09e6d: mov rcx, r8
    rcx = v5051;

    // 0x180a09e74: mov r9, r8
    r9 = v5051;

    // 0x180a09ea7: mov rax, qword ptr [rbp - 0x48]
    rax = v3346;

    // 0x180a09ebc: sub rcx, rdx
    rcx = v5154;

    // 0x180a09ec3: add rcx, rdx
    rcx = v5130;

    // 0x180a09ec6: mov r13, rcx
    r13 = v5168;

    // 0x180a09eda: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3472;

    // 0x180a09ef4: mov rdx, rcx
    rdx = v5191;

    // 0x180a09ef7: mov r10, rcx
    r10 = v5191;

    // 0x180a09efe: mov r8, rdx
    r8 = v5233;

    // 0x180a09f08: mov rdx, rax
    rdx = v5187;

    // 0x180a09f35: mov rdi, r10
    rdi = v5231;

    // 0x180a09f3c: mov r10, rdi
    r10 = v5346;

    // 0x180a09fa2: mov rsi, r12
    rsi = v5522;

    // 0x180a09fac: mov rcx, rsi
    rcx = v5540;

    // 0x180a09fb3: mov rdx, rsi
    rdx = v5540;

    // 0x180a09fc7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4159;

    // 0x180a09fe3: mov rsi, r12
    rsi = v5522;

    // 0x180a09fed: mov rcx, rsi
    rcx = v5606;

    // 0x180a09ff4: mov rdi, rsi
    rdi = v5606;

    // 0x180a0a00f: mov rcx, rdi
    rcx = v5646;

    // 0x180a0a012: sub rcx, r13
    rcx = v5664;

    // 0x180a0a02c: mov rdi, r12
    rdi = v5522;

    // 0x180a0a036: mov rcx, rdi
    rcx = v5695;

    // 0x180a0a03d: mov r8, rdi
    r8 = v5695;

    // 0x180a0a068: mov r8, r12
    r8 = v5522;

    // 0x180a0a072: mov rcx, r8
    rcx = v5762;

    // 0x180a0a079: mov r9, r8
    r9 = v5762;

    // 0x180a0a0aa: mov rdi, r12
    rdi = v5522;

    // 0x180a0a0b4: mov rcx, rdi
    rcx = v5838;

    // 0x180a0a0bb: mov r8, rdi
    r8 = v5838;

    // 0x180a0a0cf: mov rax, qword ptr [rbp - 0x40]
    rax = v2978;

    // 0x180a0a0d3: mov r9, qword ptr [rbp - 0x50]
    r9 = v4228;

    // 0x180a0a104: mov r10, rax
    r10 = v5923;

    // 0x180a0a115: mov rax, qword ptr [rbp - 0x58]
    rax = v4258;

    // 0x180a0a119: mov r8, rax
    r8 = v5945;

    // 0x180a0a11c: xor r8, rsi
    r8 = t102;

    // 0x180a0a11f: imul r8, rsi
    r8 = t103;

    // 0x180a0a123: mov rcx, r8
    rcx = v5956;

    // 0x180a0a126: shr rcx, 0x3c
    rcx = t104;

    // 0x180a0a12a: mov rdi, r8
    rdi = v5956;

    // 0x180a0a12d: shr rdi, 0x20
    rdi = t105;

    // 0x180a0a131: shr rdi, cl
    rdi = t106;

    // 0x180a0a13e: mov r11, rax
    r11 = v5945;

    // 0x180a0a141: xor r11, r9
    r11 = t107;

    // 0x180a0a144: imul r11, r9
    r11 = t108;

    // 0x180a0a148: mov rcx, r11
    rcx = v5996;

    // 0x180a0a14b: shr rcx, 0x3c
    rcx = t109;

    // 0x180a0a14f: mov rdx, r11
    rdx = v5996;

    // 0x180a0a152: shr rdx, 0x20
    rdx = t110;

    // 0x180a0a156: shr rdx, cl
    rdx = t111;

    // 0x180a0a159: xor rdi, r8
    rdi = t112;

    // 0x180a0a15c: imul rdi, rsi
    rdi = t113;

    // 0x180a0a160: xor rdx, r11
    rdx = t114;

    // 0x180a0a163: imul rdx, r9
    rdx = t115;

    // 0x180a0a167: xor rdi, rdx
    rdi = t116;

    // 0x180a0a174: xor rsi, rdi
    rsi = t117;

    // 0x180a0a181: mov r8, rax
    r8 = v5945;

    // 0x180a0a184: xor r8, rdi
    r8 = t118;

    // 0x180a0a187: imul r8, rdi
    r8 = t119;

    // 0x180a0a18b: mov rcx, r8
    rcx = v6074;

    // 0x180a0a18e: shr rcx, 0x3c
    rcx = t120;

    // 0x180a0a192: mov r9, r8
    r9 = v6074;

    // 0x180a0a195: shr r9, 0x20
    r9 = t121;

    // 0x180a0a199: shr r9, cl
    r9 = t122;

    // 0x180a0a19c: xor r9, r8
    r9 = t123;

    // 0x180a0a19f: imul r9, rdi
    r9 = t124;

    // 0x180a0a1a3: xor r9, rdx
    r9 = t125;

    // 0x180a0a1b0: xor rdi, r9
    rdi = t126;

    // 0x180a0a1bd: mov r9, rax
    r9 = v5945;

    // 0x180a0a1c0: mov rbx, rax
    rbx = v5945;

    // 0x180a0a1c3: xor r9, r8
    r9 = t127;

    // 0x180a0a1c6: imul r9, r8
    r9 = t128;

    // 0x180a0a1ca: mov rcx, r9
    rcx = v6143;

    // 0x180a0a1cd: shr rcx, 0x3c
    rcx = t129;

    // 0x180a0a1d1: mov r11, r9
    r11 = v6143;

    // 0x180a0a1d4: shr r11, 0x20
    r11 = t130;

    // 0x180a0a1d8: shr r11, cl
    r11 = t131;

    // 0x180a0a1db: or rdi, rsi
    rdi = t132;

    // 0x180a0a1de: xor r11, r9
    r11 = t133;

    // 0x180a0a1e1: imul r11, r8
    r11 = t134;

    // 0x180a0a1e5: xor r11, rdx
    r11 = t135;

    // 0x180a0a1f2: xor rcx, r11
    rcx = t136;

    // 0x180a0a1f9: or rcx, rdi
    rcx = t137;

    // 0x180a0a201: sete al
    rax = t138;

    // 0x180a0a207: mov r9, rax
    r9 = v6221;

    // 0x180a0a218: mov r8, rbx
    r8 = v6134;

    // 0x180a0a21b: xor r8, rdi
    r8 = t139;

    // 0x180a0a21e: imul r8, rdi
    r8 = t140;

    // 0x180a0a222: mov rcx, r8
    rcx = v6252;

    // 0x180a0a225: shr rcx, 0x3c
    rcx = t141;

    // 0x180a0a229: mov rsi, r8
    rsi = v6252;

    // 0x180a0a22c: shr rsi, 0x20
    rsi = t142;

    // 0x180a0a230: shr rsi, cl
    rsi = t143;

    // 0x180a0a233: xor rsi, r8
    rsi = t144;

    // 0x180a0a236: imul rsi, rdi
    rsi = t145;

    // 0x180a0a23a: xor rsi, rdx
    rsi = t146;

    // 0x180a0a23d: sub rsi, r13
    rsi = v6292;

    // 0x180a0a240: sub rsi, r14
    rsi = v6299;

    // 0x180a0a24d: mov rax, qword ptr [rbp - 0x10]
    rax = v3638;

    // 0x180a0a251: xor rax, rdi
    rax = t147;

    // 0x180a0a254: imul rax, rdi
    rax = t148;

    // 0x180a0a258: mov rcx, rax
    rcx = v6326;

    // 0x180a0a25b: shr rcx, 0x3c
    rcx = t149;

    // 0x180a0a25f: mov rdx, rax
    rdx = v6326;

    // 0x180a0a262: shr rdx, 0x20
    rdx = t150;

    // 0x180a0a266: shr rdx, cl
    rdx = t151;

    // 0x180a0a273: add rbx, rsi
    rbx = t152;

    // 0x180a0a276: xor rdx, rax
    rdx = t153;

    // 0x180a0a279: imul rdx, rdi
    rdx = t154;

    // 0x180a0a27d: xor rdx, qword ptr [rbp - 0x90]
    rdx = t155;

    // 0x180a0a28f: mov r8, qword ptr [rbp - 0x30]
    r8 = v3527;

    // 0x180a0a2a5: add rax, r13
    rax = v5176;

    // 0x180a0a2b6: sub r9, rax
    r9 = v6452;

    // 0x180a0a2c4: mov rcx, rdx
    rcx = v6376;

    // 0x180a0a2c7: sub rcx, r13
    rcx = v6479;

    // 0x180a0a2ca: sub rcx, r14
    rcx = v6481;

    // 0x180a0a2cd: sub rcx, rbx
    rcx = v6489;

    // 0x180a0a2d0: sub rcx, r9
    rcx = v6497;

    // 0x180a0a2dd: add r15, rcx
    r15 = t156;

    // 0x180a0a2ea: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3015;

    // 0x180a0a2f1: mov r11, rdi
    r11 = v6525;

    // 0x180a0a2f4: xor r11, r10
    r11 = v6523;

    // 0x180a0a2fb: mov rcx, r11
    rcx = v6536;

    // 0x180a0a302: mov rsi, r11
    rsi = v6536;

    // 0x180a0a316: mov rdx, rdi
    rdx = v6525;

    // 0x180a0a319: xor rdx, r14
    rdx = v6565;

    // 0x180a0a320: mov rcx, rdx
    rcx = v6576;

    // 0x180a0a327: mov rax, rdx
    rax = v6576;

    // 0x180a0a33f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3988;

    // 0x180a0a343: mov rdx, r8
    rdx = v6398;

    // 0x180a0a374: mov rdx, rdi
    rdx = v6525;

    // 0x180a0a377: xor rdx, rax
    rdx = v6686;

    // 0x180a0a37e: mov rcx, rdx
    rcx = v6697;

    // 0x180a0a385: mov r10, rdx
    r10 = v6697;

    // 0x180a0a3b7: mov rdx, rdi
    rdx = v6525;

    // 0x180a0a3ba: mov rax, rdi
    rax = v6525;

    // 0x180a0a3bd: xor rdx, r8
    rdx = v6763;

    // 0x180a0a3c4: mov rcx, rdx
    rcx = v6776;

    // 0x180a0a3cb: mov r10, rdx
    r10 = v6776;

    // 0x180a0a3df: mov rdi, qword ptr [rbp - 0x88]
    rdi = v4351;

    // 0x180a0a3e6: mov r13, qword ptr [rbp - 0x80]
    r13 = v4737;

    // 0x180a0a415: mov rdx, rax
    rdx = v6767;

    // 0x180a0a418: mov r13, rax
    r13 = v6767;

    // 0x180a0a41b: xor rdx, r8
    rdx = v6859;

    // 0x180a0a422: mov rcx, rdx
    rcx = v6872;

    // 0x180a0a429: mov r10, rdx
    r10 = v6872;

    // 0x180a0a443: sub r10, qword ptr [rbp - 0x78]
    r10 = v6926;

    // 0x180a0a447: sub r10, qword ptr [rbp - 0x50]
    r10 = v6933;

    // 0x180a0a44b: sub r10, rbx
    r10 = v6941;

    // 0x180a0a44e: sub r10, r9
    r10 = v6949;

    // 0x180a0a451: sub r10, r15
    r10 = v6957;

    // 0x180a0a461: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6433;

    // 0x180a0a465: add rcx, qword ptr [rbp - 0xe0]
    rcx = v2792;

    // 0x180a0a46c: add rcx, r9
    rcx = v6985;

    // 0x180a0a46f: add rcx, r15
    rcx = v6993;

    // 0x180a0a47a: add rcx, rax
    rcx = v7001;

    // 0x180a0a48f: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x180a0a493: sub rdx, rcx
    rdx = t157;

    // 0x180a0a4a0: add rax, rdx
    rax = t158;

    // 0x180a0a4b0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5112;

    // 0x180a0a4b4: mov rbx, rcx
    rbx = v7082;

    // 0x180a0a4b7: mov r8, qword ptr [rbp - 0x18]
    r8 = v5136;

    // 0x180a0a4bb: or rbx, r8
    rbx = v7086;

    // 0x180a0a4be: mov rsi, rbx
    rsi = v7088;

    // 0x180a0a4c1: or rsi, qword ptr [rbp - 0x38]
    rsi = v6462;

    // 0x180a0a4c5: or rsi, rdi
    rsi = v6908;

    // 0x180a0a4c8: or rsi, qword ptr [rbp - 0x20]
    rsi = v6221;

    // 0x180a0a4cc: or rsi, qword ptr [rbp - 0x28]
    rsi = v6631;

    // 0x180a0a4d0: or rsi, qword ptr [rbp - 0x40]
    rsi = v5923;

    // 0x180a0a4dc: add rdx, rax
    rdx = v7143;

    // 0x180a0a4e6: mov rax, qword ptr [rbp - 8]
    rax = v2844;

    // 0x180a0a4ea: mov rsi, r13
    rsi = v6863;

    // 0x180a0a4ed: sub rax, r13
    rax = v7166;

    // 0x180a0a4fc: mov r11, qword ptr [rbp - 0x58]
    r11 = v4258;

    // 0x180a0a500: mov r15d, r11d
    r15 = t159;

    // 0x180a0a508: and r15d, edx
    r15 = t160;

    // 0x180a0a50b: lea eax, [r11 + 8]
    rax = t161;

    // 0x180a0a50f: and eax, edx
    rax = t162;

    // 0x180a0a511: mov r14, r11
    r14 = v7204;

    // 0x180a0a514: shr r14, 0x18
    r14 = t163;

    // 0x180a0a518: mov r10d, r14d
    r10 = t164;

    // 0x180a0a51b: and r10d, edx
    r10 = t165;

    // 0x180a0a523: setb cl
    rcx = t166;

    // 0x180a0a526: lea edx, [rcx + r14]
    rdx = t167;

    // 0x180a0a52a: mov rdi, rdx
    rdi = v7268;

    // 0x180a0a52d: shl rdi, 0x18
    rdi = t168;

    // 0x180a0a531: or rax, rdi
    rax = t169;

    // 0x180a0a534: mov rdi, r11
    rdi = v7204;

    // 0x180a0a537: shr rdi, 0x30
    rdi = t170;

    // 0x180a0a53b: mov r9, rdi
    r9 = v7288;

    // 0x180a0a54d: sete dil
    rdi = t171;

    // 0x180a0a551: and edi, ecx
    rdi = t172;

    // 0x180a0a553: add edi, r9d
    rdi = t173;

    // 0x180a0a556: shl rdi, 0x30
    rdi = t174;

    // 0x180a0a564: and rax, rcx
    rax = t175;

    // 0x180a0a567: or rax, rdi
    rax = t176;

    // 0x180a0a574: imul rdx, rax
    rdx = t177;

    // 0x180a0a582: mov r9, r12
    r9 = v5522;

    // 0x180a0a58c: mov rcx, r9
    rcx = v7381;

    // 0x180a0a593: mov rdi, r9
    rdi = v7381;

    // 0x180a0a5b1: mov rcx, r12
    rcx = v7426;

    // 0x180a0a5b8: mov r13, r12
    r13 = v7426;

    // 0x180a0a5ea: mov rax, qword ptr [rbp - 0x70]
    rax = v7189;

    // 0x180a0a5f2: sub rdx, rcx
    rdx = v7366;

    // 0x180a0a606: lea eax, [r9 + r11]
    rax = t178;

    // 0x180a0a60a: and eax, esi
    rax = t179;

    // 0x180a0a60c: mov r12, r9
    r12 = v7488;

    // 0x180a0a620: seta dil
    rdi = t180;

    // 0x180a0a624: lea r8d, [rdi + r12]
    r8 = t181;

    // 0x180a0a628: add r14d, r8d
    r14 = t182;

    // 0x180a0a62b: mov r13d, r14d
    r13 = t182;

    // 0x180a0a62e: shl r14, 0x18
    r14 = t183;

    // 0x180a0a632: or rax, r14
    rax = t184;

    // 0x180a0a635: and r13d, esi
    r13 = t185;

    // 0x180a0a638: mov rsi, r9
    rsi = v7488;

    // 0x180a0a646: mov r11, qword ptr [rbp - 0xf8]
    r11 = v7288;

    // 0x180a0a64d: add r11d, esi
    r11 = t186;

    // 0x180a0a656: seta r15b
    r15 = t187;

    // 0x180a0a65a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3472;

    // 0x180a0a66a: sete sil
    rsi = t188;

    // 0x180a0a66e: and esi, edi
    rsi = t189;

    // 0x180a0a670: or esi, r15d
    rsi = t190;

    // 0x180a0a673: add esi, r11d
    rsi = t191;

    // 0x180a0a676: shl rsi, 0x30
    rsi = t192;

    // 0x180a0a684: and rax, rdi
    rax = t193;

    // 0x180a0a687: or rax, rsi
    rax = t194;

    // 0x180a0a694: imul rsi, rax
    rsi = t195;

    // 0x180a0a698: add rcx, rdx
    rcx = v7508;

    // 0x180a0a69b: add rdx, qword ptr [rbp - 0x70]
    rdx = v7189;

    // 0x180a0a69f: mov rax, qword ptr [rbp - 8]
    rax = v7170;

    // 0x180a0a6a3: sub rax, rdx
    rax = v7763;

    // 0x180a0a6a6: sub rsi, rcx
    rsi = v7743;

    // 0x180a0a6a9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5923;

    // 0x180a0a6b1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4258;

    // 0x180a0a6b5: sub rdx, rcx
    rdx = v7787;

    // 0x180a0a6b8: sub rdx, rsi
    rdx = v7789;

    // 0x180a0a6bb: sub rax, rsi
    rax = v7765;

    // 0x180a0a6be: add rsi, rcx
    rsi = v7747;

    // 0x180a0a6c1: mov r10, qword ptr [rbp - 0x20]
    r10 = v6221;

    // 0x180a0a6c9: sub rax, rdx
    rax = v7805;

    // 0x180a0a6cc: add rsi, rdx
    rsi = v7823;

    // 0x180a0a6cf: mov r11, qword ptr [rbp - 0x30]
    r11 = v6908;

    // 0x180a0a6d3: mov rcx, r11
    rcx = v7843;

    // 0x180a0a6d6: mov r13, qword ptr [rbp - 0x38]
    r13 = v6462;

    // 0x180a0a6da: or rcx, r13
    rcx = v7847;

    // 0x180a0a6dd: mov r8, qword ptr [rbp - 0x28]
    r8 = v6631;

    // 0x180a0a6e1: or rcx, r8
    rcx = v7856;

    // 0x180a0a6e8: mov r14, rcx
    r14 = v7858;

    // 0x180a0a6ef: add rsi, rax
    rsi = v7865;

    // 0x180a0a6f2: mov rcx, qword ptr [rbp - 0x130]
    rcx = v2857;

    // 0x180a0a6f9: sub rcx, qword ptr [rbp - 0x118]
    rcx = t196;

    // 0x180a0a70a: add rcx, rax
    rcx = t197;

    // 0x180a0a70d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3387;

    // 0x180a0a714: sub rdx, qword ptr [rbp - 0xb8]
    rdx = t198;

    // 0x180a0a71f: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4666;

    // 0x180a0a726: add rdx, r15
    rdx = v7912;

    // 0x180a0a729: sub rdx, rbx
    rdx = v7926;

    // 0x180a0a730: mov rax, r14
    rax = v7869;

    // 0x180a0a733: or rax, r10
    rax = v7821;

    // 0x180a0a736: sub rcx, rbx
    rcx = v7902;

    // 0x180a0a739: sub rcx, rdx
    rcx = v7955;

    // 0x180a0a740: add rbx, qword ptr [rbp - 0xc0]
    rbx = v3444;

    // 0x180a0a747: add rbx, rdx
    rbx = v7975;

    // 0x180a0a74a: add rbx, rcx
    rbx = v7983;

    // 0x180a0a751: mov rax, rdi
    rax = v7781;

    // 0x180a0a754: or rax, r10
    rax = v7821;

    // 0x180a0a757: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2870;

    // 0x180a0a788: imul rax, r10
    rax = t199;

    // 0x180a0a796: add rdi, rax
    rdi = t200;

    // 0x180a0a799: add rdx, r10
    rdx = v8019;

    // 0x180a0a79c: add rdi, rcx
    rdi = v8045;

    // 0x180a0a7a3: add rdx, rdi
    rdx = v8053;

    // 0x180a0a7a6: sub rcx, rdi
    rcx = v8033;

    // 0x180a0a7b3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3346;

    // 0x180a0a7ba: add rax, rcx
    rax = v8093;

    // 0x180a0a7bd: sub rcx, r10
    rcx = t201;

    // 0x180a0a7c0: add rcx, r15
    rcx = v8108;

    // 0x180a0a7c7: add rdx, rcx
    rdx = v8073;

    // 0x180a0a7ca: sub rax, rcx
    rax = v8100;

    // 0x180a0a7de: add rcx, rdx
    rcx = v8128;

    // 0x180a0a7ee: mov rdx, qword ptr [rbp - 0x138]
    rdx = v2937;

    // 0x180a0a7f5: sub rdx, rax
    rdx = t202;

    // 0x180a0a802: add rdi, rdx
    rdi = t203;

    // 0x180a0a817: add rdx, rdi
    rdx = v8201;

    // 0x180a0a824: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5136;

    // 0x180a0a82c: mov r13, qword ptr [rbp - 0x128]
    r13 = v2950;

    // 0x180a0a833: add rax, r13
    rax = v8225;

    // 0x180a0a848: mov r11, r10
    r11 = v8248;

    // 0x180a0a862: mov rbx, qword ptr [rbp - 0x110]
    rbx = v5233;

    // 0x180a0a879: mov rax, qword ptr [rbp - 0x100]
    rax = v7621;

    // 0x180a0a897: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7024;

    // 0x180a0a8a7: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2673;

    // 0x180a0a8b1: mov r14, qword ptr [rbp - 0x88]
    r14 = v7147;

    // 0x180a0a8c0: mov rsi, qword ptr [rbp - 8]
    rsi = v7991;

    // 0x180a0a93b: mov rax, qword ptr [rbp - 0xa8]
    rax = v4996;

    // 0x180a0a945: mov r11, qword ptr [rbp - 0x18]
    r11 = v5136;

    // 0x180a0a94d: add rsi, rax
    rsi = v8532;

    // 0x180a0a950: mov rax, qword ptr [rbp - 0x98]
    rax = v5646;

    // 0x180a0a967: mov r8, qword ptr [rbp - 0x40]
    r8 = v5923;

    // 0x180a0a97c: sub r15, r14
    r15 = v8584;

    // 0x180a0a97f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6462;

    // 0x180a0a987: mov rax, qword ptr [rbp - 0x90]
    rax = v6376;

    // 0x180a0a98e: sub rax, rsi
    rax = t204;

    // 0x180a0a991: sub rax, r14
    rax = v8608;

    // 0x180a0a994: sub rax, r15
    rax = v8616;

    // 0x180a0a9a1: add rbx, rax
    rbx = t205;

    // 0x180a0a9c1: add rax, rbx
    rax = v8659;

    // 0x180a0a9c8: mov r11, rax
    r11 = v8669;

    // 0x180a0a9cf: mov rax, r8
    rax = v8576;

    // 0x180a0a9d6: sub r10, rdx
    r10 = v8248;

    // 0x180a0a9d9: mov r8, rcx
    r8 = v8520;

    // 0x180a0a9dc: add r8, r10
    r8 = v8700;

    // 0x180a0a9df: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6221;

    // 0x180a0a9eb: sub r10, r8
    r10 = v8692;

    // 0x180a0a9ee: add r9, r10
    r9 = v8526;

    // 0x180a0a9f5: mov r8, rdi
    r8 = v8600;

    // 0x180a0a9f8: sub rbx, r11
    rbx = v8655;

    // 0x180a0aa05: add r12, rbx
    r12 = v8757;

    // 0x180a0aa0c: sub rbx, r12
    rbx = v8749;

    // 0x180a0aa19: add r13, rbx
    r13 = v8779;

    // 0x180a0aa20: sub rbx, r13
    rbx = v8771;

    // 0x180a0aa2d: add rdi, rbx
    rdi = v8801;

    // 0x180a0aa34: mov rax, qword ptr [rbp - 0x28]
    rax = v6631;

    // 0x180a0aa38: mov rcx, qword ptr [rbp - 8]
    rcx = v8634;

    // 0x180a0aa44: sub rbx, rdi
    rbx = v8793;

    // 0x180a0aa51: add rcx, rbx
    rcx = v8842;

    // 0x180a0aa58: or rax, qword ptr [rbp - 0x30]
    rax = v6908;

    // 0x180a0aa5c: sub r10, r9
    r10 = v8727;

    // 0x180a0aa63: add rdx, qword ptr [rbp - 0x58]
    rdx = v8227;

    // 0x180a0aa67: add rdx, qword ptr [rbp - 0x10]
    rdx = v8875;

    // 0x180a0aa6b: add rdx, r9
    rdx = v8883;

    // 0x180a0aa6e: add rdx, r10
    rdx = v8891;

    // 0x180a0aa71: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2673;

    // 0x180a0aa7f: mov rax, qword ptr [rbp - 0x40]
    rax = v5923;

    // 0x180a0aa83: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3015;

    // 0x180a0aa9c: add rdx, r10
    rdx = v8922;

    // 0x180a0aabb: add r10, r9
    r10 = v8950;

    // 0x180a0aac3: add rdx, r10
    rdx = v8962;

    // 0x180a0aac6: sub r9, r10
    r9 = v8950;

    // 0x180a0aace: add r9, rdx
    r9 = v8966;

    // 0x180a0aadf: add rsi, r14
    rsi = v9005;

    // 0x180a0aae2: add rsi, r15
    rsi = v9013;

    // 0x180a0aaf2: add rax, qword ptr [rbp - 8]
    rax = v9031;

    // 0x180a0ab0c: sub rbx, rcx
    rbx = v8834;

    // 0x180a0ab19: add rdx, rbx
    rdx = v9072;

    // 0x180a0ab21: add rax, qword ptr [rbp - 0xd8]
    rax = v2831;

    // 0x180a0ab28: add rax, qword ptr [rbp - 0x18]
    rax = v9086;

    // 0x180a0ab2c: add rax, r12
    rax = v9094;

    // 0x180a0ab2f: add rax, r13
    rax = v9102;

    // 0x180a0ab32: add rax, rdi
    rax = v9110;

    // 0x180a0ab35: add rax, rcx
    rax = v9118;

    // 0x180a0ab38: add rax, rdx
    rax = v9126;

    // 0x180a0ab4c: mov r12, r11
    r12 = v8907;

    // 0x180a0ab56: pop rbp
    rbp = v2057;

    // 0x1803f7ae3: mov rsp, r12
    rsp = v9160;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8382;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7882;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8406;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8158;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8209;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v8899;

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
    rax = v8986;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1800905a9: mov rsi, rcx
    rsi = v9202;

    // 0x1800905ac: mov rbx, qword ptr [rsp + 0x80]
    rbx = v6809;

    // 0x1800905be: mov r10, rbx
    r10 = v9348;

    // 0x1800905c1: imul r10, rax
    r10 = t206;

    // 0x1800905c5: mov r12, r10
    r12 = v9354;

    // 0x1800905c8: shr r12, 0x20
    r12 = t207;

    // 0x1800905cc: mov rcx, r10
    rcx = v9354;

    // 0x1800905cf: shr rcx, 0x3c
    rcx = t208;

    // 0x1800905d3: shr r12, cl
    r12 = t209;

    // 0x1800905d6: mov rdi, r8
    rdi = v9194;

    // 0x1800905d9: mov r14, rdx
    r14 = v9204;

    // 0x1800905dc: xor r12, r10
    r12 = t210;

    // 0x1800905df: imul r12, rax
    r12 = t211;

    // 0x1800905e3: xor r12, rbx
    r12 = t212;

    // 0x1800905ea: or rdi, r9
    rdi = v9216;

    // 0x1800905f4: mov r8, rdx
    r8 = v9421;

    // 0x1800905f7: sub r8, rax
    r8 = v9423;

    // 0x180090604: imul r9, r12
    r9 = t213;

    // 0x180090612: xor rcx, r9
    rcx = t214;

    // 0x180090621: shl rdi, cl
    rdi = t215;

    // 0x18009062e: imul rax, r12
    rax = t216;

    // 0x18009063c: xor rcx, rbx
    rcx = t217;

    // 0x18009063f: xor rcx, rax
    rcx = t218;

    // 0x18009064c: imul rax, r12
    rax = t219;

    // 0x180090657: sub r8, rax
    r8 = t220;

    // 0x18009065a: mov rdx, rdi
    rdx = v9464;

    // 0x18009065d: call r8
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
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
    *(uint8_t*)0x7fff001fee7f = t228;
    *(uint8_t*)0x7fff001fee7e = t229;
    *(uint8_t*)0x7fff001fee7d = t230;
    *(uint8_t*)0x7fff001fee7c = t231;
    *(uint8_t*)0x7fff001fee7b = t232;
    *(uint8_t*)0x7fff001fee7a = t233;
    *(uint8_t*)0x7fff001fee79 = t234;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t235;
    *(uint8_t*)0x7fff001fee26 = t236;
    *(uint8_t*)0x7fff001fee25 = t237;
    *(uint8_t*)0x7fff001fee24 = t238;
    *(uint8_t*)0x7fff001fee23 = t239;
    *(uint8_t*)0x7fff001fee22 = t240;
    *(uint8_t*)0x7fff001fee21 = t241;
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
    *(uint8_t*)0x7fff001feebf = t242;
    *(uint8_t*)0x7fff001feebe = t243;
    *(uint8_t*)0x7fff001feebd = t244;
    *(uint8_t*)0x7fff001feebc = t245;
    *(uint8_t*)0x7fff001feebb = t246;
    *(uint8_t*)0x7fff001feeba = t247;
    *(uint8_t*)0x7fff001feeb9 = t248;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t249;
    *(uint8_t*)0x7fff001feec6 = t250;
    *(uint8_t*)0x7fff001feec5 = t251;
    *(uint8_t*)0x7fff001feec4 = t252;
    *(uint8_t*)0x7fff001feec3 = t253;
    *(uint8_t*)0x7fff001feec2 = t254;
    *(uint8_t*)0x7fff001feec1 = t255;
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
    *(uint8_t*)0x7fff001feee7 = t256;
    *(uint8_t*)0x7fff001feee6 = t257;
    *(uint8_t*)0x7fff001feee5 = t258;
    *(uint8_t*)0x7fff001feee4 = t259;
    *(uint8_t*)0x7fff001feee3 = t260;
    *(uint8_t*)0x7fff001feee2 = t261;
    *(uint8_t*)0x7fff001feee1 = t262;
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
    *(uint8_t*)0x7fff001feeff = t263;
    *(uint8_t*)0x7fff001feefe = t264;
    *(uint8_t*)0x7fff001feefd = t265;
    *(uint8_t*)0x7fff001feefc = t266;
    *(uint8_t*)0x7fff001feefb = t267;
    *(uint8_t*)0x7fff001feefa = t268;
    *(uint8_t*)0x7fff001feef9 = t269;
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
    *(uint8_t*)0x7fff001fef0f = t270;
    *(uint8_t*)0x7fff001fef0e = t271;
    *(uint8_t*)0x7fff001fef0d = t272;
    *(uint8_t*)0x7fff001fef0c = t273;
    *(uint8_t*)0x7fff001fef0b = t274;
    *(uint8_t*)0x7fff001fef0a = t275;
    *(uint8_t*)0x7fff001fef09 = t276;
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
    *(uint8_t*)0x7fff001fef37 = t277;
    *(uint8_t*)0x7fff001fef36 = t278;
    *(uint8_t*)0x7fff001fef35 = t279;
    *(uint8_t*)0x7fff001fef34 = t280;
    *(uint8_t*)0x7fff001fef33 = t281;
    *(uint8_t*)0x7fff001fef32 = t282;
    *(uint8_t*)0x7fff001fef31 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef7f = t291;
    *(uint8_t*)0x7fff001fef7e = t292;
    *(uint8_t*)0x7fff001fef7d = t293;
    *(uint8_t*)0x7fff001fef7c = t294;
    *(uint8_t*)0x7fff001fef7b = t295;
    *(uint8_t*)0x7fff001fef7a = t296;
    *(uint8_t*)0x7fff001fef79 = t297;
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
    *(uint8_t*)0x7fff001fefbf = t298;
    *(uint8_t*)0x7fff001fefbe = t299;
    *(uint8_t*)0x7fff001fefbd = t300;
    *(uint8_t*)0x7fff001fefbc = t301;
    *(uint8_t*)0x7fff001fefbb = t302;
    *(uint8_t*)0x7fff001fefba = t303;
    *(uint8_t*)0x7fff001fefb9 = t304;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803a4999: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a3d269: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a3d27a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180a0970d: push rbp
    *(uint8_t*)0x7fff001fee37 = t298;
    *(uint8_t*)0x7fff001fee36 = t299;
    *(uint8_t*)0x7fff001fee35 = t300;
    *(uint8_t*)0x7fff001fee34 = t301;
    *(uint8_t*)0x7fff001fee33 = t302;
    *(uint8_t*)0x7fff001fee32 = t303;
    *(uint8_t*)0x7fff001fee31 = t304;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180a0971c: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x3b;
    *(uint8_t*)0x7fff001fed56 = 0xf1;
    *(uint8_t*)0x7fff001fed55 = 0xb5;
    *(uint8_t*)0x7fff001fed54 = 0xb6;
    *(uint8_t*)0x7fff001fed53 = 0x8c;
    *(uint8_t*)0x7fff001fed52 = 0x29;
    *(uint8_t*)0x7fff001fed51 = 0x43;
    *(uint64_t*)0x7fff001fed50 = v2792;

    // 0x180a09728: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t305;
    *(uint8_t*)0x7fff001fedd6 = t306;
    *(uint8_t*)0x7fff001fedd5 = t307;
    *(uint8_t*)0x7fff001fedd4 = t308;
    *(uint8_t*)0x7fff001fedd3 = t309;
    *(uint8_t*)0x7fff001fedd2 = t310;
    *(uint8_t*)0x7fff001fedd1 = t311;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x180a09731: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t312;
    *(uint8_t*)0x7fff001fedc6 = t313;
    *(uint8_t*)0x7fff001fedc5 = t314;
    *(uint8_t*)0x7fff001fedc4 = t315;
    *(uint8_t*)0x7fff001fedc3 = t316;
    *(uint8_t*)0x7fff001fedc2 = t317;
    *(uint8_t*)0x7fff001fedc1 = t318;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x180a0973a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x7f;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xb6;
    *(uint64_t*)0x7fff001fed58 = v2831;

    // 0x180a09746: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t319;
    *(uint8_t*)0x7fff001fee2e = t320;
    *(uint8_t*)0x7fff001fee2d = t321;
    *(uint8_t*)0x7fff001fee2c = t322;
    *(uint8_t*)0x7fff001fee2b = t323;
    *(uint8_t*)0x7fff001fee2a = t324;
    *(uint8_t*)0x7fff001fee29 = t325;
    *(uint64_t*)0x7fff001fee28 = v2844;

    // 0x180a09752: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t326;
    *(uint8_t*)0x7fff001fed06 = t327;
    *(uint8_t*)0x7fff001fed05 = t328;
    *(uint8_t*)0x7fff001fed04 = t329;
    *(uint8_t*)0x7fff001fed03 = t330;
    *(uint8_t*)0x7fff001fed02 = t331;
    *(uint8_t*)0x7fff001fed01 = t332;
    *(uint64_t*)0x7fff001fed00 = v2857;

    // 0x180a09761: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t333;
    *(uint8_t*)0x7fff001fed6e = t334;
    *(uint8_t*)0x7fff001fed6d = t335;
    *(uint8_t*)0x7fff001fed6c = t336;
    *(uint8_t*)0x7fff001fed6b = t337;
    *(uint8_t*)0x7fff001fed6a = t338;
    *(uint8_t*)0x7fff001fed69 = t339;
    *(uint64_t*)0x7fff001fed68 = v2870;

    // 0x180a0978d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfe8fc0ec8943ac2c;

    // 0x180a097ac: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2924;

    // 0x180a097b8: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t340;
    *(uint8_t*)0x7fff001fecfe = t341;
    *(uint8_t*)0x7fff001fecfd = t342;
    *(uint8_t*)0x7fff001fecfc = t343;
    *(uint8_t*)0x7fff001fecfb = t344;
    *(uint8_t*)0x7fff001fecfa = t345;
    *(uint8_t*)0x7fff001fecf9 = t346;
    *(uint64_t*)0x7fff001fecf8 = v2937;

    // 0x180a097c7: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v2950;

    // 0x180a097de: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t347;
    *(uint8_t*)0x7fff001fee0e = t348;
    *(uint8_t*)0x7fff001fee0d = t349;
    *(uint8_t*)0x7fff001fee0c = t350;
    *(uint8_t*)0x7fff001fee0b = t351;
    *(uint8_t*)0x7fff001fee0a = t352;
    *(uint8_t*)0x7fff001fee09 = t353;
    *(uint64_t*)0x7fff001fee08 = v2965;

    // 0x180a097ea: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t354;
    *(uint8_t*)0x7fff001fedf6 = t355;
    *(uint8_t*)0x7fff001fedf5 = t356;
    *(uint8_t*)0x7fff001fedf4 = t357;
    *(uint8_t*)0x7fff001fedf3 = t358;
    *(uint8_t*)0x7fff001fedf2 = t359;
    *(uint8_t*)0x7fff001fedf1 = t360;
    *(uint64_t*)0x7fff001fedf0 = v2978;

    // 0x180a097ee: mov qword ptr [rax + rsi], rsi
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = v2885;

    // 0x180a09808: cmp eax, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a09822: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a09853: mov qword ptr [rcx + rax], r10
    *(uint8_t*)0xf = 0x0;
    *(uint8_t*)0xe = 0x0;
    *(uint8_t*)0xd = 0x0;
    *(uint8_t*)0xc = 0x0;
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint64_t*)0x8 = v3015;

    // 0x180a0985a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3015;

    // 0x180a098be: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t361;
    *(uint8_t*)0x7fff001fed7e = t362;
    *(uint8_t*)0x7fff001fed7d = t363;
    *(uint8_t*)0x7fff001fed7c = t364;
    *(uint8_t*)0x7fff001fed7b = t365;
    *(uint8_t*)0x7fff001fed7a = t366;
    *(uint8_t*)0x7fff001fed79 = t367;
    *(uint64_t*)0x7fff001fed78 = v3212;

    // 0x180a098f2: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t368;
    *(uint8_t*)0x7fff001fed8e = t369;
    *(uint8_t*)0x7fff001fed8d = t370;
    *(uint8_t*)0x7fff001fed8c = t371;
    *(uint8_t*)0x7fff001fed8b = t372;
    *(uint8_t*)0x7fff001fed8a = t373;
    *(uint8_t*)0x7fff001fed89 = t374;
    *(uint64_t*)0x7fff001fed88 = v3325;

    // 0x180a09916: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3357;

    // 0x180a09937: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xff;
    *(uint8_t*)0x7fff001fed16 = 0xff;
    *(uint8_t*)0x7fff001fed15 = 0xff;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v3387;

    // 0x180a09941: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t375;
    *(uint8_t*)0x7fff001fed1e = t376;
    *(uint8_t*)0x7fff001fed1d = t377;
    *(uint8_t*)0x7fff001fed1c = t378;
    *(uint8_t*)0x7fff001fed1b = t379;
    *(uint8_t*)0x7fff001fed1a = t380;
    *(uint8_t*)0x7fff001fed19 = t381;
    *(uint64_t*)0x7fff001fed18 = v3406;

    // 0x180a0994c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2906;

    // 0x180a09961: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t382;
    *(uint8_t*)0x7fff001fed76 = t383;
    *(uint8_t*)0x7fff001fed75 = t384;
    *(uint8_t*)0x7fff001fed74 = t385;
    *(uint8_t*)0x7fff001fed73 = t386;
    *(uint8_t*)0x7fff001fed72 = t387;
    *(uint8_t*)0x7fff001fed71 = t388;
    *(uint64_t*)0x7fff001fed70 = v3444;

    // 0x180a09979: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3472;

    // 0x180a09984: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3495;

    // 0x180a09994: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9dd70eff922a4160;

    // 0x180a0999a: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3527;

    // 0x180a099a8: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x9f = 0x0;
    *(uint8_t*)0x9e = 0x0;
    *(uint8_t*)0x9d = 0x0;
    *(uint8_t*)0x9c = 0x0;
    *(uint8_t*)0x9b = 0x0;
    *(uint8_t*)0x9a = 0x0;
    *(uint8_t*)0x99 = 0x0;
    *(uint64_t*)0x98 = v3148;

    // 0x180a099ac: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x180a09a74: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v3638;

    // 0x180a09aa7: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t396;
    *(uint8_t*)0x7fff001feda6 = t397;
    *(uint8_t*)0x7fff001feda5 = t398;
    *(uint8_t*)0x7fff001feda4 = t399;
    *(uint8_t*)0x7fff001feda3 = t400;
    *(uint8_t*)0x7fff001feda2 = t401;
    *(uint8_t*)0x7fff001feda1 = t402;
    *(uint64_t*)0x7fff001feda0 = v3734;

    // 0x180a09b04: mov qword ptr [rcx + r14], rsi
    *(uint8_t*)0xbf = t403;
    *(uint8_t*)0xbe = t404;
    *(uint8_t*)0xbd = t405;
    *(uint8_t*)0xbc = t406;
    *(uint8_t*)0xbb = t407;
    *(uint8_t*)0xba = t408;
    *(uint8_t*)0xb9 = t409;
    *(uint64_t*)0xb8 = v3921;

    // 0x180a09b1c: cmp r13, rcx
    *(bytes<0>*)<sym> = t410;

    // 0x180a09b26: movups xmmword ptr [r15 + rcx], xmm0
    *(uint8_t*)0xb7 = 0x0;
    *(uint8_t*)0xb6 = 0x0;
    *(uint8_t*)0xb5 = 0x0;
    *(uint8_t*)0xb4 = 0x0;
    *(uint8_t*)0xb3 = 0x0;
    *(uint8_t*)0xb2 = 0x0;
    *(uint8_t*)0xb1 = 0x0;
    *(uint8_t*)0xb0 = 0x0;
    *(uint8_t*)0xaf = 0x0;
    *(uint8_t*)0xae = 0x0;
    *(uint8_t*)0xad = 0x0;
    *(uint8_t*)0xac = 0x0;
    *(uint8_t*)0xab = 0x0;
    *(uint8_t*)0xaa = 0x0;
    *(uint8_t*)0xa9 = 0x0;
    *(uint128_t*)0xa8 = 0x0;

    // 0x180a09b33: and ecx, eax
    *(bytes<0>*)<sym> = t411;

    // 0x180a09b35: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t412;
    *(uint8_t*)0x7fff001fee0e = t413;
    *(uint8_t*)0x7fff001fee0d = t414;
    *(uint8_t*)0x7fff001fee0c = t415;
    *(uint8_t*)0x7fff001fee0b = t416;
    *(uint8_t*)0x7fff001fee0a = t417;
    *(uint8_t*)0x7fff001fee09 = t418;
    *(uint64_t*)0x7fff001fee08 = v3988;

    // 0x180a09bc8: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4159;

    // 0x180a09bd9: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3346;

    // 0x180a09bfa: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t419;
    *(uint8_t*)0x7fff001fede6 = t420;
    *(uint8_t*)0x7fff001fede5 = t421;
    *(uint8_t*)0x7fff001fede4 = t422;
    *(uint8_t*)0x7fff001fede3 = t423;
    *(uint8_t*)0x7fff001fede2 = t424;
    *(uint8_t*)0x7fff001fede1 = t425;
    *(uint64_t*)0x7fff001fede0 = v4228;

    // 0x180a09c1a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t426;
    *(uint8_t*)0x7fff001fedde = t427;
    *(uint8_t*)0x7fff001feddd = t428;
    *(uint8_t*)0x7fff001feddc = t429;
    *(uint8_t*)0x7fff001feddb = t430;
    *(uint8_t*)0x7fff001fedda = t431;
    *(uint8_t*)0x7fff001fedd9 = t432;
    *(uint64_t*)0x7fff001fedd8 = v4258;

    // 0x180a09c56: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4351;

    // 0x180a09c65: mov eax, esi
    *(bytes<0>*)<sym> = t433;

    // 0x180a09c6c: and eax, edi
    *(bytes<0>*)<sym> = t434;

    // 0x180a09c6e: mov ecx, esi
    *(bytes<0>*)<sym> = t433;

    // 0x180a09c70: and ecx, 0x3830c729
    *(bytes<0>*)<sym> = t435;

    // 0x180a09c76: add ecx, ecx
    *(bytes<0>*)<sym> = t436;

    // 0x180a09c78: lea r9d, [rsi + 0x7830c729]
    *(bytes<0>*)<sym> = t437;

    // 0x180a09c7f: and r9d, edi
    *(bytes<0>*)<sym> = t438;

    // 0x180a09c82: neg ecx
    *(bytes<0>*)<sym> = t439;

    // 0x180a09c84: add ecx, esi
    *(bytes<0>*)<sym> = t440;

    // 0x180a09c86: add ecx, 0x7830c729
    *(bytes<0>*)<sym> = t441;

    // 0x180a09c8c: and ecx, edi
    *(bytes<0>*)<sym> = t442;

    // 0x180a09c95: mov edx, r15d
    *(bytes<0>*)<sym> = t443;

    // 0x180a09c98: and edx, edi
    *(bytes<0>*)<sym> = t444;

    // 0x180a09ca1: and r13d, 0x699e75f9
    *(bytes<0>*)<sym> = t445;

    // 0x180a09cab: cmp ecx, r9d
    *(bytes<0>*)<sym> = t446;

    // 0x180a09cca: mov qword ptr [r11 + r8], r10
    *(uint8_t*)0xc7 = 0x0;
    *(uint8_t*)0xc6 = 0x0;
    *(uint8_t*)0xc5 = 0x0;
    *(uint8_t*)0xc4 = 0x0;
    *(uint8_t*)0xc3 = 0x0;
    *(uint8_t*)0xc2 = 0x0;
    *(uint8_t*)0xc1 = 0x0;
    *(uint64_t*)0xc0 = v4513;

    // 0x180a09cce: cmp r9d, eax
    *(bytes<0>*)<sym> = t447;

    // 0x180a09cd1: adc r15d, 0x34cf3afc
    *(bytes<0>*)<sym> = t448;

    // 0x180a09cdb: sub eax, r13d
    *(bytes<0>*)<sym> = t449;

    // 0x180a09cde: sub eax, r12d
    *(bytes<0>*)<sym> = t450;

    // 0x180a09ceb: and r8d, edi
    *(bytes<0>*)<sym> = t451;

    // 0x180a09cee: and r15d, edi
    *(bytes<0>*)<sym> = t452;

    // 0x180a09cf5: cmp r15d, edx
    *(bytes<0>*)<sym> = t453;

    // 0x180a09cfc: add r13d, r12d
    *(bytes<0>*)<sym> = t454;

    // 0x180a09cff: neg r13d
    *(bytes<0>*)<sym> = t455;

    // 0x180a09d02: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t456;

    // 0x180a09d0f: cmp r8d, r15d
    *(bytes<0>*)<sym> = t457;

    // 0x180a09d25: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4666;

    // 0x180a09d42: movzx eax, sil
    *(bytes<0>*)<sym> = t458;
    *(bytes<0>*)<sym> = t459;

    // 0x180a09d5b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t460;
    *(uint8_t*)0x7fff001fedb6 = t461;
    *(uint8_t*)0x7fff001fedb5 = t462;
    *(uint8_t*)0x7fff001fedb4 = t463;
    *(uint8_t*)0x7fff001fedb3 = t464;
    *(uint8_t*)0x7fff001fedb2 = t465;
    *(uint8_t*)0x7fff001fedb1 = t466;
    *(uint64_t*)0x7fff001fedb0 = v4737;

    // 0x180a09e3c: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x51;
    *(uint8_t*)0x7fff001fed8e = 0xa2;
    *(uint8_t*)0x7fff001fed8d = 0x33;
    *(uint8_t*)0x7fff001fed8c = 0xa1;
    *(uint8_t*)0x7fff001fed8b = 0xbe;
    *(uint8_t*)0x7fff001fed8a = 0x1e;
    *(uint8_t*)0x7fff001fed89 = 0x96;
    *(uint64_t*)0x7fff001fed88 = v4996;

    // 0x180a09e92: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb80cef7ae7bb2c2;

    // 0x180a09e9f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5112;

    // 0x180a09eae: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5136;

    // 0x180a09f01: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x46;
    *(uint8_t*)0x7fff001fed23 = 0x14;
    *(uint8_t*)0x7fff001fed22 = 0x4d;
    *(uint8_t*)0x7fff001fed21 = 0x30;
    *(uint64_t*)0x7fff001fed20 = v5233;

    // 0x180a09f11: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a09f18: cmp edi, r12d
    *(bytes<0>*)<sym> = 0xff1b9400;

    // 0x180a09f3f: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x46;
    *(uint64_t*)0x7fff001fed28 = v5346;

    // 0x180a09f54: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xffb2cf2f;

    // 0x180a09f5c: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x4d30d1;

    // 0x180a09f70: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180a09fce: mov qword ptr [rcx + r14], rdi
    *(uint8_t*)0xcf = 0x0;
    *(uint8_t*)0xce = 0x0;
    *(uint8_t*)0xcd = 0x0;
    *(uint8_t*)0xcc = 0x0;
    *(uint8_t*)0xcb = 0x0;
    *(uint8_t*)0xca = 0x0;
    *(uint8_t*)0xc9 = 0x0;
    *(uint64_t*)0xc8 = v5571;

    // 0x180a0a008: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x5c;
    *(uint8_t*)0x7fff001fed9e = 0x1a;
    *(uint8_t*)0x7fff001fed9d = 0x8a;
    *(uint8_t*)0x7fff001fed9c = 0xdb;
    *(uint8_t*)0x7fff001fed9b = 0x6a;
    *(uint8_t*)0x7fff001fed9a = 0xae;
    *(uint8_t*)0x7fff001fed99 = 0x7c;
    *(uint64_t*)0x7fff001fed98 = v5646;

    // 0x180a0a0d7: mov dword ptr [rcx + r9], eax
    *(uint8_t*)0x93 = t467;
    *(uint8_t*)0x92 = t468;
    *(uint8_t*)0x91 = t469;
    *(uint8_t*)0x90 = t470;
    *(uint32_t*)0x90 = t471;

    // 0x180a0a0f4: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xe3e07f9a8189c7f3;

    // 0x180a0a107: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5923;

    // 0x180a0a20a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6221;

    // 0x180a0a284: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t472;
    *(uint8_t*)0x7fff001feda6 = t473;
    *(uint8_t*)0x7fff001feda5 = t474;
    *(uint8_t*)0x7fff001feda4 = t475;
    *(uint8_t*)0x7fff001feda3 = t476;
    *(uint8_t*)0x7fff001feda2 = t477;
    *(uint8_t*)0x7fff001feda1 = t478;
    *(uint64_t*)0x7fff001feda0 = v6376;

    // 0x180a0a299: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6206;

    // 0x180a0a2a1: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5176;

    // 0x180a0a2a8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6433;

    // 0x180a0a2bc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6462;

    // 0x180a0a348: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6631;

    // 0x180a0a360: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xaee9abed7e4e89e6;

    // 0x180a0a3a6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdf0a47dcf4a15eac;

    // 0x180a0a3ea: mov qword ptr [rcx + rdi], r13
    *(uint8_t*)0x7fff001ff027 = t479;
    *(uint8_t*)0x7fff001ff026 = t480;
    *(uint8_t*)0x7fff001ff025 = t481;
    *(uint8_t*)0x7fff001ff024 = t482;
    *(uint8_t*)0x7fff001ff023 = t483;
    *(uint8_t*)0x7fff001ff022 = t484;
    *(uint8_t*)0x7fff001ff021 = t485;
    *(uint64_t*)0x7fff001ff020 = v6809;

    // 0x180a0a404: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x61065bea103d536f;

    // 0x180a0a472: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6908;

    // 0x180a0a47d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7024;

    // 0x180a0a4d4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7125;

    // 0x180a0a4df: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7147;

    // 0x180a0a4f0: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t486;
    *(uint8_t*)0x7fff001fee2e = t487;
    *(uint8_t*)0x7fff001fee2d = t488;
    *(uint8_t*)0x7fff001fee2c = t489;
    *(uint8_t*)0x7fff001fee2b = t490;
    *(uint8_t*)0x7fff001fee2a = t491;
    *(uint8_t*)0x7fff001fee29 = t492;
    *(uint64_t*)0x7fff001fee28 = v7170;

    // 0x180a0a4f8: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7189;

    // 0x180a0a500: mov r15d, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x180a0a508: and r15d, edx
    *(bytes<0>*)<sym> = t494;

    // 0x180a0a50b: lea eax, [r11 + 8]
    *(bytes<0>*)<sym> = t495;

    // 0x180a0a50f: and eax, edx
    *(bytes<0>*)<sym> = t496;

    // 0x180a0a518: mov r10d, r14d
    *(bytes<0>*)<sym> = t497;

    // 0x180a0a51b: and r10d, edx
    *(bytes<0>*)<sym> = t498;

    // 0x180a0a520: cmp eax, 8
    *(bytes<0>*)<sym> = t499;

    // 0x180a0a526: lea edx, [rcx + r14]
    *(bytes<0>*)<sym> = t500;

    // 0x180a0a53e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t501;
    *(uint8_t*)0x7fff001fed3e = t502;
    *(uint8_t*)0x7fff001fed3d = t503;
    *(uint8_t*)0x7fff001fed3c = t504;
    *(uint8_t*)0x7fff001fed3b = t505;
    *(uint8_t*)0x7fff001fed3a = t506;
    *(uint8_t*)0x7fff001fed39 = t507;
    *(uint64_t*)0x7fff001fed38 = v7288;

    // 0x180a0a547: test edx, 0xffffff
    *(bytes<0>*)<sym> = t508;

    // 0x180a0a551: and edi, ecx
    *(bytes<0>*)<sym> = t509;

    // 0x180a0a553: add edi, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x180a0a603: mov dword ptr [rbp - 0x78], eax
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x4c;
    *(uint8_t*)0x7fff001fedb9 = 0x59;
    *(uint32_t*)0x7fff001fedb8 = 0x4c5938;

    // 0x180a0a606: lea eax, [r9 + r11]
    *(bytes<0>*)<sym> = t511;

    // 0x180a0a60a: and eax, esi
    *(bytes<0>*)<sym> = t512;

    // 0x180a0a618: mov dword ptr [rbp - 0x50], edi
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0xb1;
    *(uint8_t*)0x7fff001fede1 = 0x20;
    *(uint32_t*)0x7fff001fede0 = 0xb120a4;

    // 0x180a0a61d: cmp r15d, eax
    *(bytes<0>*)<sym> = t513;

    // 0x180a0a624: lea r8d, [rdi + r12]
    *(bytes<0>*)<sym> = t514;

    // 0x180a0a628: add r14d, r8d
    *(bytes<0>*)<sym> = t515;

    // 0x180a0a635: and r13d, esi
    *(bytes<0>*)<sym> = t516;

    // 0x180a0a63f: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x2e;
    *(uint64_t*)0x7fff001fed30 = v7621;

    // 0x180a0a64d: add r11d, esi
    *(bytes<0>*)<sym> = t517;

    // 0x180a0a653: cmp r10d, r13d
    *(bytes<0>*)<sym> = t518;

    // 0x180a0a663: test r8d, 0xffffff
    *(bytes<0>*)<sym> = t519;

    // 0x180a0a66e: and esi, edi
    *(bytes<0>*)<sym> = t520;

    // 0x180a0a670: or esi, r15d
    *(bytes<0>*)<sym> = t521;

    // 0x180a0a673: add esi, r11d
    *(bytes<0>*)<sym> = t522;

    // 0x180a0a6eb: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7858;

    // 0x180a0a74d: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t523;
    *(uint8_t*)0x7fff001fee2e = t524;
    *(uint8_t*)0x7fff001fee2d = t525;
    *(uint8_t*)0x7fff001fee2c = t526;
    *(uint8_t*)0x7fff001fee2b = t527;
    *(uint8_t*)0x7fff001fee2a = t528;
    *(uint8_t*)0x7fff001fee29 = t529;
    *(uint64_t*)0x7fff001fee28 = v7991;

    // 0x180a0a836: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v8227;

    // 0x180a0a85a: cmp dword ptr [rbp - 0x78], r9d
    *(bytes<0>*)<sym> = 0x1b9400;

    // 0x180a0a889: cmp dword ptr [rbp - 0x50], r14d
    *(bytes<0>*)<sym> = 0xffb2cf2e;

    // 0x180a0a8a3: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x8e;
    *(uint8_t*)0x7fff001fedee = 0xd7;
    *(uint8_t*)0x7fff001feded = 0x9a;
    *(uint8_t*)0x7fff001fedec = 0x25;
    *(uint8_t*)0x7fff001fedeb = 0xce;
    *(uint8_t*)0x7fff001fedea = 0x2;
    *(uint8_t*)0x7fff001fede9 = 0x56;
    *(uint64_t*)0x7fff001fede8 = v8356;

    // 0x180a0a8ae: mov qword ptr [rdi], r14
    *(uint8_t*)0x7fff001fee47 = 0x8e;
    *(uint8_t*)0x7fff001fee46 = 0xd7;
    *(uint8_t*)0x7fff001fee45 = 0x9a;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0xce;
    *(uint8_t*)0x7fff001fee42 = 0x2;
    *(uint8_t*)0x7fff001fee41 = 0x56;
    *(uint64_t*)0x7fff001fee40 = v8356;

    // 0x180a0a8b8: mov qword ptr [rdi + 0x38], r14
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8382;

    // 0x180a0a8bc: mov qword ptr [rdi + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7882;

    // 0x180a0a8c4: mov qword ptr [rdi + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t530;
    *(uint8_t*)0x7fff001feec6 = t531;
    *(uint8_t*)0x7fff001feec5 = t532;
    *(uint8_t*)0x7fff001feec4 = t533;
    *(uint8_t*)0x7fff001feec3 = t534;
    *(uint8_t*)0x7fff001feec2 = t535;
    *(uint8_t*)0x7fff001feec1 = t536;
    *(uint64_t*)0x7fff001feec0 = v8406;

    // 0x180a0a8cb: mov qword ptr [rdi + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t537;
    *(uint8_t*)0x7fff001feee6 = t538;
    *(uint8_t*)0x7fff001feee5 = t539;
    *(uint8_t*)0x7fff001feee4 = t540;
    *(uint8_t*)0x7fff001feee3 = t541;
    *(uint8_t*)0x7fff001feee2 = t542;
    *(uint8_t*)0x7fff001feee1 = t543;
    *(uint64_t*)0x7fff001feee0 = v8158;

    // 0x180a0a8d2: mov qword ptr [rdi + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v8209;

    // 0x180a0a8df: test ebx, 0xffffff
    *(bytes<0>*)<sym> = 0x4d30d2;

    // 0x180a0a9a4: mov qword ptr [rbp - 8], rbx
    *(uint8_t*)0x7fff001fee2f = t544;
    *(uint8_t*)0x7fff001fee2e = t545;
    *(uint8_t*)0x7fff001fee2d = t546;
    *(uint8_t*)0x7fff001fee2c = t547;
    *(uint8_t*)0x7fff001fee2b = t548;
    *(uint8_t*)0x7fff001fee2a = t549;
    *(uint8_t*)0x7fff001fee29 = t550;
    *(uint64_t*)0x7fff001fee28 = v8634;

    // 0x180a0a9cb: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8669;

    // 0x180a0a9e7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8712;

    // 0x180a0aa40: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v8819;

    // 0x180a0aa78: mov qword ptr [r11 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v8899;

    // 0x180a0aad1: mov qword ptr [r11 + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8986;

    // 0x180a0aaf6: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9039;

    // 0x1803f7ae6: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1803f7aeb;

    // 0x1803f7af3: call 0x18009059c
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x1803f7af8;

    // 0x18009059c: push r15
    *(uint8_t*)0x7fff001feff7 = t551;
    *(uint8_t*)0x7fff001feff6 = t552;
    *(uint8_t*)0x7fff001feff5 = t553;
    *(uint8_t*)0x7fff001feff4 = t554;
    *(uint8_t*)0x7fff001feff3 = t555;
    *(uint8_t*)0x7fff001feff2 = t556;
    *(uint8_t*)0x7fff001feff1 = t557;
    *(uint64_t*)0x7fff001feff0 = v9210;

    // 0x18009059e: push r14
    *(uint8_t*)0x7fff001fefef = t558;
    *(uint8_t*)0x7fff001fefee = t559;
    *(uint8_t*)0x7fff001fefed = t560;
    *(uint8_t*)0x7fff001fefec = t561;
    *(uint8_t*)0x7fff001fefeb = t562;
    *(uint8_t*)0x7fff001fefea = t563;
    *(uint8_t*)0x7fff001fefe9 = t564;
    *(uint64_t*)0x7fff001fefe8 = v9214;

    // 0x1800905a0: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v9224;

    // 0x1800905a2: push rsi
    *(uint8_t*)0x7fff001fefdf = t565;
    *(uint8_t*)0x7fff001fefde = t566;
    *(uint8_t*)0x7fff001fefdd = t567;
    *(uint8_t*)0x7fff001fefdc = t568;
    *(uint8_t*)0x7fff001fefdb = t569;
    *(uint8_t*)0x7fff001fefda = t570;
    *(uint8_t*)0x7fff001fefd9 = t571;
    *(uint64_t*)0x7fff001fefd8 = v9230;

    // 0x1800905a3: push rdi
    *(uint8_t*)0x7fff001fefd7 = t572;
    *(uint8_t*)0x7fff001fefd6 = t573;
    *(uint8_t*)0x7fff001fefd5 = t574;
    *(uint8_t*)0x7fff001fefd4 = t575;
    *(uint8_t*)0x7fff001fefd3 = t576;
    *(uint8_t*)0x7fff001fefd2 = t577;
    *(uint8_t*)0x7fff001fefd1 = t578;
    *(uint64_t*)0x7fff001fefd0 = v9188;

    // 0x1800905a4: push rbx
    *(uint8_t*)0x7fff001fefcf = t579;
    *(uint8_t*)0x7fff001fefce = t580;
    *(uint8_t*)0x7fff001fefcd = t581;
    *(uint8_t*)0x7fff001fefcc = t582;
    *(uint8_t*)0x7fff001fefcb = t583;
    *(uint8_t*)0x7fff001fefca = t584;
    *(uint8_t*)0x7fff001fefc9 = t585;
    *(uint64_t*)0x7fff001fefc8 = v9222;

    // 0x180090618: cmp r8, rdi
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x18009065d: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x9;
    *(uint8_t*)0x7fff001fef99 = 0x6;
    *(uint64_t*)0x7fff001fef98 = 0x180090660;

    // 0x8f4f8e62fda4f04b: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t586;
    *(uint8_t*)0x65930322136cd155 = t586;

    // 0x8f4f8e62fda4f04d: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t587;
    *(uint8_t*)0x65930322136cd155 = t587;

    // 0x8f4f8e62fda4f04f: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t588;
    *(uint8_t*)0x65930322136cd155 = t588;

    // 0x8f4f8e62fda4f051: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t589;
    *(uint8_t*)0x65930322136cd155 = t589;

    // 0x8f4f8e62fda4f053: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t590;
    *(uint8_t*)0x65930322136cd155 = t590;

    // 0x8f4f8e62fda4f055: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t591;
    *(uint8_t*)0x65930322136cd155 = t591;

    // 0x8f4f8e62fda4f057: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t592;
    *(uint8_t*)0x65930322136cd155 = t592;

    // 0x8f4f8e62fda4f059: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t593;
    *(uint8_t*)0x65930322136cd155 = t593;

    // 0x8f4f8e62fda4f05b: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t594;
    *(uint8_t*)0x65930322136cd155 = t594;

    // 0x8f4f8e62fda4f05d: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t595;
    *(uint8_t*)0x65930322136cd155 = t595;

    // 0x8f4f8e62fda4f05f: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t596;
    *(uint8_t*)0x65930322136cd155 = t596;

    // 0x8f4f8e62fda4f061: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t597;
    *(uint8_t*)0x65930322136cd155 = t597;

    // 0x8f4f8e62fda4f063: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t598;
    *(uint8_t*)0x65930322136cd155 = t598;

    // 0x8f4f8e62fda4f065: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t599;
    *(uint8_t*)0x65930322136cd155 = t599;

    // 0x8f4f8e62fda4f067: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t600;
    *(uint8_t*)0x65930322136cd155 = t600;

    // 0x8f4f8e62fda4f069: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t601;
    *(uint8_t*)0x65930322136cd155 = t601;

    // 0x8f4f8e62fda4f06b: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t602;
    *(uint8_t*)0x65930322136cd155 = t602;

    // 0x8f4f8e62fda4f06d: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t603;
    *(uint8_t*)0x65930322136cd155 = t603;

    // 0x8f4f8e62fda4f06f: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t604;
    *(uint8_t*)0x65930322136cd155 = t604;

    // 0x8f4f8e62fda4f071: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t605;
    *(uint8_t*)0x65930322136cd155 = t605;

    // 0x8f4f8e62fda4f073: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t606;
    *(uint8_t*)0x65930322136cd155 = t606;

    // 0x8f4f8e62fda4f075: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t607;
    *(uint8_t*)0x65930322136cd155 = t607;

    // 0x8f4f8e62fda4f077: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t608;
    *(uint8_t*)0x65930322136cd155 = t608;

    // 0x8f4f8e62fda4f079: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t609;
    *(uint8_t*)0x65930322136cd155 = t609;

    // 0x8f4f8e62fda4f07b: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t610;
    *(uint8_t*)0x65930322136cd155 = t610;

    // 0x8f4f8e62fda4f07d: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t611;
    *(uint8_t*)0x65930322136cd155 = t611;

    // 0x8f4f8e62fda4f07f: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t612;
    *(uint8_t*)0x65930322136cd155 = t612;

    // 0x8f4f8e62fda4f081: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t613;
    *(uint8_t*)0x65930322136cd155 = t613;

    // 0x8f4f8e62fda4f083: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t614;
    *(uint8_t*)0x65930322136cd155 = t614;

    // 0x8f4f8e62fda4f085: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t615;
    *(uint8_t*)0x65930322136cd155 = t615;

    // 0x8f4f8e62fda4f087: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t616;
    *(uint8_t*)0x65930322136cd155 = t616;

    // 0x8f4f8e62fda4f089: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t617;
    *(uint8_t*)0x65930322136cd155 = t617;

    // 0x8f4f8e62fda4f08b: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t618;
    *(uint8_t*)0x65930322136cd155 = t618;

    // 0x8f4f8e62fda4f08d: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t619;
    *(uint8_t*)0x65930322136cd155 = t619;

    // 0x8f4f8e62fda4f08f: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t620;
    *(uint8_t*)0x65930322136cd155 = t620;

    // 0x8f4f8e62fda4f091: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t621;
    *(uint8_t*)0x65930322136cd155 = t621;

    // 0x8f4f8e62fda4f093: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t622;
    *(uint8_t*)0x65930322136cd155 = t622;

    // 0x8f4f8e62fda4f095: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t623;
    *(uint8_t*)0x65930322136cd155 = t623;

    // 0x8f4f8e62fda4f097: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t624;
    *(uint8_t*)0x65930322136cd155 = t624;

    // 0x8f4f8e62fda4f099: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t625;
    *(uint8_t*)0x65930322136cd155 = t625;

    // 0x8f4f8e62fda4f09b: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t626;
    *(uint8_t*)0x65930322136cd155 = t626;

    // 0x8f4f8e62fda4f09d: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t627;
    *(uint8_t*)0x65930322136cd155 = t627;

    // 0x8f4f8e62fda4f09f: add byte ptr [rax], al
    *(uint8_t*)0x65930322136cd155 = t628;
    *(uint8_t*)0x65930322136cd155 = t628;
```
