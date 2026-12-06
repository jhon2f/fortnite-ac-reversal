# Devirtualized pseudocode — chain driver_1403d8a85

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d8a85` |
| seed | `0x9aae1695bb4804fe` |
| insns_emulated | `3189` |
| expected_insns | `737` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x48a3cba9b102c262` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 743 |
| raw mem_writes | 5670 |
| stmts after lifting | 1779 |
| constant-only writes before fold | 982 |
| constant-only writes after fold  | 982 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 453 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.83 |

## Final register state (meta.final_regs)

```
   rax = 0x48a3cba9b102aff4
   rcx = 0x16cf02de9838241a
   rdx = 0x8868ce2d8b3b10e5
   r12 = 0x7fff001ff038
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x48a3cba9b102c264
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2863)
    t2 = (v3295 ^ v3293)
    t3 = (v3297 * v3293)
    t4 = (v3308 >> 0x3c)
    t5 = (v3317 >> 0x20)
    t6 = (v3319 >> (zext<64>(extract<7:0>(v3310)) & 0x3f))
    t7 = (v3326 ^ v3304)
    t8 = (v3342 ^ v3340)
    t9 = (v3344 * v3340)
   t10 = (v3355 >> 0x3c)
   t11 = (v3364 >> 0x20)
   t12 = (v3366 >> (zext<64>(extract<7:0>(v3357)) & 0x3f))
   t13 = (v3333 * v3293)
   t14 = (v3373 ^ v3351)
   t15 = (v3384 * v3340)
   t16 = (v3397 ^ v3395)
   t17 = (v3399 * v3395)
   t18 = (v3410 >> 0x3c)
   t19 = (v3419 >> 0x20)
   t20 = (v3421 >> (zext<64>(extract<7:0>(v3412)) & 0x3f))
   t21 = (v3428 ^ v3406)
   t22 = (v3435 * v3395)
   t23 = (v3442 ^ v3391)
   t24 = (v3453 ^ v3446)
   t25 = (v3464 ^ v3462)
   t26 = (v3466 * v3462)
   t27 = (v3477 >> 0x3c)
   t28 = (v3486 >> 0x20)
   t29 = (v3488 >> (zext<64>(extract<7:0>(v3479)) & 0x3f))
   t30 = (v3495 ^ v3473)
   t31 = (v3502 * v3462)
   t32 = (v3509 ^ v3391)
   t33 = (v3520 ^ v3513)
   t34 = (v3380 ^ v3391)
   t35 = (v3551 + v3533)
   t36 = (v3522 | v3455)
   t37 = concat(0x0, ((v3573 == 1) ? 0x1 : 0x0))
   t38 = (v3579 ^ v3577)
   t39 = (v3581 * v3577)
   t40 = (v3592 >> 0x3c)
   t41 = (v3612 >> 0x20)
   t42 = (v3614 >> (zext<64>(extract<7:0>(v3594)) & 0x3f))
   t43 = (v3621 ^ v3588)
   t44 = (v3628 * v3577)
   t45 = (v3635 ^ v3391)
   t46 = concat(0x0, ((v3661 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v3720)
   t48 = (v3553 * v3721)
   t49 = (v3912 - v3886)
   t50 = (v3914 + 0xd087d)
   t51 = (v3930 + v3886)
   t52 = (v4128 - v4120)
   t53 = (v4138 + v4130)
   t54 = (v4356 - v4152)
   t55 = (v4565 - v4152)
   t56 = (v4587 ^ v4583)
   t57 = (v4589 * v4583)
   t58 = (v4600 >> 0x3c)
   t59 = (v4609 >> 0x20)
   t60 = (v4611 >> (zext<64>(extract<7:0>(v4602)) & 0x3f))
   t61 = (v4625 + v4575)
   t62 = (v4618 ^ v4596)
   t63 = (v4635 * v4583)
   t64 = (v4648 ^ v4646)
   t65 = (v4650 * v4646)
   t66 = (v4661 >> 0x3c)
   t67 = (v4670 >> 0x20)
   t68 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
   t69 = (v4679 ^ v4657)
   t70 = (v4686 * v4646)
   t71 = (v4642 ^ v4693)
   t72 = (v4704 ^ v4697)
   t73 = (v4715 ^ v4713)
   t74 = (v4717 * v4713)
   t75 = (v4728 >> 0x3c)
   t76 = (v4737 >> 0x20)
   t77 = (v4739 >> (zext<64>(extract<7:0>(v4730)) & 0x3f))
   t78 = (v4746 ^ v4724)
   t79 = (v4753 * v4713)
   t80 = (v4760 ^ v4693)
   t81 = (v4773 ^ v4771)
   t82 = (v4775 * v4771)
   t83 = (v4786 >> 0x3c)
   t84 = (v4795 >> 0x20)
   t85 = (v4797 >> (zext<64>(extract<7:0>(v4788)) & 0x3f))
   t86 = (v4811 ^ v4764)
   t87 = (v4813 | v4706)
   t88 = (v4804 ^ v4782)
   t89 = (v4827 * v4771)
   t90 = (v4834 ^ v4693)
   t91 = (v4845 ^ v4838)
   t92 = (v4879 - v4871)
   t93 = (v4847 | v4820)
   t94 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t95 = (v4926 ^ v4924)
   t96 = (v4928 * v4924)
   t97 = (v4939 >> 0x3c)
   t98 = (v4948 >> 0x20)
   t99 = (v4950 >> (zext<64>(extract<7:0>(v4941)) & 0x3f))
  t100 = (v4957 ^ v4935)
  t101 = (v4964 * v4924)
  t102 = (v4971 ^ v4693)
  t103 = (v4975 - v4152)
  t104 = (v5014 + v5006)
  t105 = (v4871 + v2792)
  t106 = (v5032 + v5055)
  t107 = (v5086 & v5084)
  t108 = (v5088 + v5088)
  t109 = (v5084 + v2857)
  t110 = (v5103 - v5095)
  t111 = (v5105 & v5115)
  t112 = (v5124 >> 0x28)
  t113 = (v2857 >> 0x27)
  t114 = zext<?>(v5140)
  t115 = (v5107 & v5115)
  t116 = concat(0x0, (((~(v5164) & ~(v5168)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v5172)
  t118 = zext<?>(v5188)
  t119 = zext<?>(v5197)
  t120 = zext<?>(v5206)
  t121 = (v5207 << 0x28)
  t122 = (v5215 | v5148)
  t123 = (v5258 - v5222)
  t124 = (v5272 - v5222)
  t125 = (v5778 | v5780)
  t126 = (v5828 - v5764)
  t127 = (v5938 * v5931)
  t128 = (v5944 + v5940)
  t129 = (v5969 * v5931)
  t130 = (v5975 + v5971)
  t131 = (v5977 * v3010)
  t132 = (v6000 + v3533)
  t133 = (v6012 * v6014)
  t134 = (v6002 * v5780)
  t135 = (v5780 * v6014)
  t136 = (v6030 * v6028)
  t137 = (v6032 + v6016)
  t138 = (v6024 * v6010)
  t139 = (v6048 * v6014)
  t140 = (v6050 + v5904)
  t141 = (v6014 * v6028)
  t142 = (v6054 + v6044)
  t143 = (v6062 + v6044)
  t144 = (v6036 + v6084)
  t145 = (v6074 - v6084)
  t146 = (v6127 - v6020)
  t147 = (v6137 + v6129)
  t148 = (v6151 - v6020)
  t149 = (v6171 + v6169)
  t150 = (v6020 + v2792)
  t151 = (v6197 + v6189)
  t152 = (v6404 + v5065)
  t153 = (v6590 * v6588)
  t154 = (v6596 >> 0x20)
  t155 = (v6605 >> 0x3c)
  t156 = (v6598 >> (zext<64>(extract<7:0>(v6607)) & 0x3f))
  t157 = (v6614 ^ v6592)
  t158 = (v6621 * v6588)
  t159 = (v6628 ^ v6584)
  t160 = (v6652 * v6632)
  t161 = (v6658 ^ v6584)
  t162 = (v6660 ^ v6654)
  t163 = (v6632 * v6586)
  t164 = (v6678 - v6674)
  t165 = extract<63:56>(v2048)
  t166 = extract<55:48>(v2048)
  t167 = extract<47:40>(v2048)
  t168 = extract<39:32>(v2048)
  t169 = extract<31:24>(v2048)
  t170 = extract<23:16>(v2048)
  t171 = extract<15:8>(v2048)
  t172 = extract<63:56>(v2050)
  t173 = extract<55:48>(v2050)
  t174 = extract<47:40>(v2050)
  t175 = extract<39:32>(v2050)
  t176 = extract<31:24>(v2050)
  t177 = extract<23:16>(v2050)
  t178 = extract<15:8>(v2050)
  t179 = extract<63:56>(v2054)
  t180 = extract<55:48>(v2054)
  t181 = extract<47:40>(v2054)
  t182 = extract<39:32>(v2054)
  t183 = extract<31:24>(v2054)
  t184 = extract<23:16>(v2054)
  t185 = extract<15:8>(v2054)
  t186 = extract<63:56>(v2058)
  t187 = extract<55:48>(v2058)
  t188 = extract<47:40>(v2058)
  t189 = extract<39:32>(v2058)
  t190 = extract<31:24>(v2058)
  t191 = extract<23:16>(v2058)
  t192 = extract<15:8>(v2058)
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2051)
  t201 = extract<55:48>(v2051)
  t202 = extract<47:40>(v2051)
  t203 = extract<39:32>(v2051)
  t204 = extract<31:24>(v2051)
  t205 = extract<23:16>(v2051)
  t206 = extract<15:8>(v2051)
  t207 = extract<63:56>(v2053)
  t208 = extract<55:48>(v2053)
  t209 = extract<47:40>(v2053)
  t210 = extract<39:32>(v2053)
  t211 = extract<31:24>(v2053)
  t212 = extract<23:16>(v2053)
  t213 = extract<15:8>(v2053)
  t214 = extract<63:56>(v2055)
  t215 = extract<55:48>(v2055)
  t216 = extract<47:40>(v2055)
  t217 = extract<39:32>(v2055)
  t218 = extract<31:24>(v2055)
  t219 = extract<23:16>(v2055)
  t220 = extract<15:8>(v2055)
  t221 = extract<63:56>(v2057)
  t222 = extract<55:48>(v2057)
  t223 = extract<47:40>(v2057)
  t224 = extract<39:32>(v2057)
  t225 = extract<31:24>(v2057)
  t226 = extract<23:16>(v2057)
  t227 = extract<15:8>(v2057)
  t228 = extract<63:56>(v2403)
  t229 = extract<55:48>(v2403)
  t230 = extract<47:40>(v2403)
  t231 = extract<39:32>(v2403)
  t232 = extract<31:24>(v2403)
  t233 = extract<23:16>(v2403)
  t234 = extract<15:8>(v2403)
  t235 = extract<63:56>(v2059)
  t236 = extract<55:48>(v2059)
  t237 = extract<47:40>(v2059)
  t238 = extract<39:32>(v2059)
  t239 = extract<31:24>(v2059)
  t240 = extract<23:16>(v2059)
  t241 = extract<15:8>(v2059)
  t242 = extract<63:56>(v2049)
  t243 = extract<55:48>(v2049)
  t244 = extract<47:40>(v2049)
  t245 = extract<39:32>(v2049)
  t246 = extract<31:24>(v2049)
  t247 = extract<23:16>(v2049)
  t248 = extract<15:8>(v2049)
  t249 = extract<63:56>(v2805)
  t250 = extract<55:48>(v2805)
  t251 = extract<47:40>(v2805)
  t252 = extract<39:32>(v2805)
  t253 = extract<31:24>(v2805)
  t254 = extract<23:16>(v2805)
  t255 = extract<15:8>(v2805)
  t256 = extract<63:56>(v2818)
  t257 = extract<55:48>(v2818)
  t258 = extract<47:40>(v2818)
  t259 = extract<39:32>(v2818)
  t260 = extract<31:24>(v2818)
  t261 = extract<23:16>(v2818)
  t262 = extract<15:8>(v2818)
  t263 = extract<63:56>(v2844)
  t264 = extract<55:48>(v2844)
  t265 = extract<47:40>(v2844)
  t266 = extract<39:32>(v2844)
  t267 = extract<31:24>(v2844)
  t268 = extract<23:16>(v2844)
  t269 = extract<15:8>(v2844)
  t270 = extract<63:56>(v2997)
  t271 = extract<55:48>(v2997)
  t272 = extract<47:40>(v2997)
  t273 = extract<39:32>(v2997)
  t274 = extract<31:24>(v2997)
  t275 = extract<23:16>(v2997)
  t276 = extract<15:8>(v2997)
  t277 = extract<63:56>(v3010)
  t278 = extract<55:48>(v3010)
  t279 = extract<47:40>(v3010)
  t280 = extract<39:32>(v3010)
  t281 = extract<31:24>(v3010)
  t282 = extract<23:16>(v3010)
  t283 = extract<15:8>(v3010)
  t284 = extract<63:56>(v3023)
  t285 = extract<55:48>(v3023)
  t286 = extract<47:40>(v3023)
  t287 = extract<39:32>(v3023)
  t288 = extract<31:24>(v3023)
  t289 = extract<23:16>(v3023)
  t290 = extract<15:8>(v3023)
  t291 = extract<63:56>(v3533)
  t292 = extract<55:48>(v3533)
  t293 = extract<47:40>(v3533)
  t294 = extract<39:32>(v3533)
  t295 = extract<31:24>(v3533)
  t296 = extract<23:16>(v3533)
  t297 = extract<15:8>(v3533)
  t298 = (v3639 - v3646)
  t299 = (extract<31:0>(v3718) & extract<31:0>(v3575))
  t300 = extract<63:56>(v3721)
  t301 = extract<55:48>(v3721)
  t302 = extract<47:40>(v3721)
  t303 = extract<39:32>(v3721)
  t304 = extract<31:24>(v3720)
  t305 = extract<23:16>(v3720)
  t306 = extract<15:8>(v3720)
  t307 = extract<63:56>(v5065)
  t308 = extract<55:48>(v5065)
  t309 = extract<47:40>(v5065)
  t310 = extract<39:32>(v5065)
  t311 = extract<31:24>(v5065)
  t312 = extract<23:16>(v5065)
  t313 = extract<15:8>(v5065)
  t314 = (extract<31:0>(v5133) & 0x1758ee)
  t315 = (v5148 - v5117)
  t316 = (extract<31:0>(v5170) | v5140)
  t317 = (v5117 - v5084)
  t318 = (extract<31:0>(v5126) + zext<?>(v5182))
  t319 = (v5188 - v5172)
  t320 = (v5197 + 0xbac77)
  t321 = extract<63:56>(v5369)
  t322 = extract<55:48>(v5369)
  t323 = extract<47:40>(v5369)
  t324 = extract<39:32>(v5369)
  t325 = extract<31:24>(v5369)
  t326 = extract<23:16>(v5369)
  t327 = extract<15:8>(v5369)
  t328 = extract<63:56>(v5723)
  t329 = extract<55:48>(v5723)
  t330 = extract<47:40>(v5723)
  t331 = extract<39:32>(v5723)
  t332 = extract<31:24>(v5723)
  t333 = extract<23:16>(v5723)
  t334 = extract<15:8>(v5723)
  t335 = extract<63:56>(v5736)
  t336 = extract<55:48>(v5736)
  t337 = extract<47:40>(v5736)
  t338 = extract<39:32>(v5736)
  t339 = extract<31:24>(v5736)
  t340 = extract<23:16>(v5736)
  t341 = extract<15:8>(v5736)
  t342 = extract<63:56>(v5985)
  t343 = extract<55:48>(v5985)
  t344 = extract<47:40>(v5985)
  t345 = extract<39:32>(v5985)
  t346 = extract<31:24>(v5985)
  t347 = extract<23:16>(v5985)
  t348 = extract<15:8>(v5985)
  t349 = extract<63:56>(v6108)
  t350 = extract<55:48>(v6108)
  t351 = extract<47:40>(v6108)
  t352 = extract<39:32>(v6108)
  t353 = extract<31:24>(v6108)
  t354 = extract<23:16>(v6108)
  t355 = extract<15:8>(v6108)
  t356 = extract<63:56>(v6211)
  t357 = extract<55:48>(v6211)
  t358 = extract<47:40>(v6211)
  t359 = extract<39:32>(v6211)
  t360 = extract<31:24>(v6211)
  t361 = extract<23:16>(v6211)
  t362 = extract<15:8>(v6211)
  t363 = extract<63:56>(v6460)
  t364 = extract<55:48>(v6460)
  t365 = extract<47:40>(v6460)
  t366 = extract<39:32>(v6460)
  t367 = extract<31:24>(v6460)
  t368 = extract<23:16>(v6460)
  t369 = extract<15:8>(v6460)
  t370 = extract<63:56>(v6468)
  t371 = extract<55:48>(v6468)
  t372 = extract<47:40>(v6468)
  t373 = extract<39:32>(v6468)
  t374 = extract<31:24>(v6468)
  t375 = extract<23:16>(v6468)
  t376 = extract<15:8>(v6468)
  t377 = extract<63:56>(v6500)
  t378 = extract<55:48>(v6500)
  t379 = extract<47:40>(v6500)
  t380 = extract<39:32>(v6500)
  t381 = extract<31:24>(v6500)
  t382 = extract<23:16>(v6500)
  t383 = extract<15:8>(v6500)
  t384 = extract<63:56>(v6498)
  t385 = extract<55:48>(v6498)
  t386 = extract<47:40>(v6498)
  t387 = extract<39:32>(v6498)
  t388 = extract<31:24>(v6498)
  t389 = extract<23:16>(v6498)
  t390 = extract<15:8>(v6498)
  t391 = extract<7:0>(v6680)
  t392 = (0x2 * extract<7:0>(v6680))
  t393 = (0x3 * extract<7:0>(v6680))
  t394 = (0x4 * extract<7:0>(v6680))
  t395 = (0x5 * extract<7:0>(v6680))
  t396 = (0x6 * extract<7:0>(v6680))
  t397 = (0x7 * extract<7:0>(v6680))
  t398 = (0x8 * extract<7:0>(v6680))
  t399 = (0x9 * extract<7:0>(v6680))
  t400 = (0xa * extract<7:0>(v6680))
  t401 = (0xb * extract<7:0>(v6680))
  t402 = (0xc * extract<7:0>(v6680))
  t403 = (0xd * extract<7:0>(v6680))
  t404 = (0xe * extract<7:0>(v6680))
  t405 = (0xf * extract<7:0>(v6680))
  t406 = (0x10 * extract<7:0>(v6680))
  t407 = (0x11 * extract<7:0>(v6680))
  t408 = (0x12 * extract<7:0>(v6680))
  t409 = (0x13 * extract<7:0>(v6680))
  t410 = (0x14 * extract<7:0>(v6680))
  t411 = (0x15 * extract<7:0>(v6680))
  t412 = (0x16 * extract<7:0>(v6680))
  t413 = (0x17 * extract<7:0>(v6680))
  t414 = (0x18 * extract<7:0>(v6680))
  t415 = (0x19 * extract<7:0>(v6680))
  t416 = (0x1a * extract<7:0>(v6680))
  t417 = (0x1b * extract<7:0>(v6680))
  t418 = (0x1c * extract<7:0>(v6680))
  t419 = (0x1d * extract<7:0>(v6680))
  t420 = (0x1e * extract<7:0>(v6680))
  t421 = (0x1f * extract<7:0>(v6680))
  t422 = (0x20 * extract<7:0>(v6680))
  t423 = (0x21 * extract<7:0>(v6680))
  t424 = (0x22 * extract<7:0>(v6680))
  t425 = (0x23 * extract<7:0>(v6680))
  t426 = (0x24 * extract<7:0>(v6680))
  t427 = (0x25 * extract<7:0>(v6680))
  t428 = (0x26 * extract<7:0>(v6680))
  t429 = (0x27 * extract<7:0>(v6680))
  t430 = (0x28 * extract<7:0>(v6680))
  t431 = (0x29 * extract<7:0>(v6680))
  t432 = (0x2a * extract<7:0>(v6680))
  t433 = (0x2b * extract<7:0>(v6680))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428f496b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141635208: mov rbp, rsp
    rbp = v2770;

    // 0x141635212: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14163521a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141635226: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14163523e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141635247: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x14163524f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141635257: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x141635266: sub rcx, r8
    rcx = t1;

    // 0x14163527f: mov r14, rax
    r14 = v2890;

    // 0x141635298: mov rdx, rsi
    rdx = v2831;

    // 0x14163529e: sub rdx, rcx
    rdx = v2930;

    // 0x1416352a1: add rcx, r8
    rcx = v2863;

    // 0x1416352a8: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1416352b7: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1416352c6: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1416352d2: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1416352de: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1416352ed: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x141635325: mov rcx, rbx
    rcx = v2958;

    // 0x141635348: imul rsi, r10
    rsi = v3100;

    // 0x141635359: mov rax, rdi
    rax = v2861;

    // 0x141635391: add r8, rdi
    r8 = v3177;

    // 0x141635394: sub rdx, rdi
    rdx = v3185;

    // 0x1416353b4: mov rdx, r11
    rdx = v3036;

    // 0x1416353d8: add r9, rsi
    r9 = v3273;

    // 0x1416353e5: mov rsi, r13
    rsi = v2857;

    // 0x1416353e8: xor rsi, rdx
    rsi = t2;

    // 0x1416353eb: imul rsi, rdx
    rsi = t3;

    // 0x1416353ef: mov rcx, rsi
    rcx = v3304;

    // 0x1416353f2: shr rcx, 0x3c
    rcx = t4;

    // 0x1416353f6: mov rax, rsi
    rax = v3304;

    // 0x1416353f9: shr rax, 0x20
    rax = t5;

    // 0x1416353fd: shr rax, cl
    rax = t6;

    // 0x141635400: xor rax, rsi
    rax = t7;

    // 0x14163540d: mov r14, r13
    r14 = v2857;

    // 0x141635410: xor r14, rbx
    r14 = t8;

    // 0x141635413: imul r14, rbx
    r14 = t9;

    // 0x141635417: mov rcx, r14
    rcx = v3351;

    // 0x14163541a: shr rcx, 0x3c
    rcx = t10;

    // 0x14163541e: mov rsi, r14
    rsi = v3351;

    // 0x141635421: shr rsi, 0x20
    rsi = t11;

    // 0x141635425: shr rsi, cl
    rsi = t12;

    // 0x141635428: imul rax, rdx
    rax = t13;

    // 0x14163542c: xor rsi, r14
    rsi = t14;

    // 0x14163542f: imul rsi, rbx
    rsi = t15;

    // 0x14163543d: mov rbx, r13
    rbx = v2857;

    // 0x141635440: xor rbx, rdx
    rbx = t16;

    // 0x141635443: imul rbx, rdx
    rbx = t17;

    // 0x141635447: mov rcx, rbx
    rcx = v3406;

    // 0x14163544a: shr rcx, 0x3c
    rcx = t18;

    // 0x14163544e: mov r15, rbx
    r15 = v3406;

    // 0x141635451: shr r15, 0x20
    r15 = t19;

    // 0x141635455: shr r15, cl
    r15 = t20;

    // 0x141635458: xor r15, rbx
    r15 = t21;

    // 0x14163545b: imul r15, rdx
    r15 = t22;

    // 0x14163545f: xor r15, rsi
    r15 = t23;

    // 0x14163546c: xor r14, r15
    r14 = t24;

    // 0x141635479: mov rbx, r13
    rbx = v2857;

    // 0x14163547c: xor rbx, rdx
    rbx = t25;

    // 0x14163547f: imul rbx, rdx
    rbx = t26;

    // 0x141635483: mov rcx, rbx
    rcx = v3473;

    // 0x141635486: shr rcx, 0x3c
    rcx = t27;

    // 0x14163548a: mov r15, rbx
    r15 = v3473;

    // 0x14163548d: shr r15, 0x20
    r15 = t28;

    // 0x141635491: shr r15, cl
    r15 = t29;

    // 0x141635494: xor r15, rbx
    r15 = t30;

    // 0x141635497: imul r15, rdx
    r15 = t31;

    // 0x14163549b: xor r15, rsi
    r15 = t32;

    // 0x1416354a8: xor rcx, r15
    rcx = t33;

    // 0x1416354b0: xor rax, rsi
    rax = t34;

    // 0x1416354c4: add rdx, rax
    rdx = t35;

    // 0x1416354c9: or rcx, r14
    rcx = t36;

    // 0x1416354cc: sete bl
    rbx = t37;

    // 0x1416354d9: mov r15, r13
    r15 = v2857;

    // 0x1416354dc: xor r15, r14
    r15 = t38;

    // 0x1416354df: imul r15, r14
    r15 = t39;

    // 0x1416354e3: mov rcx, r15
    rcx = v3588;

    // 0x1416354e6: shr rcx, 0x3c
    rcx = t40;

    // 0x1416354f1: mov r12, r15
    r12 = v3588;

    // 0x1416354f4: shr r12, 0x20
    r12 = t41;

    // 0x1416354f8: shr r12, cl
    r12 = t42;

    // 0x1416354fb: xor r12, r15
    r12 = t43;

    // 0x1416354fe: imul r12, r14
    r12 = t44;

    // 0x141635502: xor r12, rsi
    r12 = t45;

    // 0x141635514: sete al
    rax = t46;

    // 0x141635521: mov r12, qword ptr [rbp - 0x38]
    r12 = v2984;

    // 0x141635525: mov r15, r12
    r15 = v3667;

    // 0x141635528: xor r15, r14
    r15 = v3665;

    // 0x14163552f: mov rcx, r15
    rcx = v3678;

    // 0x141635536: mov rsi, r15
    rsi = v3678;

    // 0x141635544: mov r8, rax
    r8 = v3663;

    // 0x141635547: and r8d, ebx
    r8 = t47;

    // 0x14163555f: mov r9, r12
    r9 = v3667;

    // 0x141635562: mov r14, r12
    r14 = v3667;

    // 0x141635565: xor r9, rdi
    r9 = v3750;

    // 0x14163556c: mov rcx, r9
    rcx = v3763;

    // 0x141635573: mov rax, r9
    rax = v3763;

    // 0x141635591: mov r9, r12
    r9 = v3667;

    // 0x141635594: xor r9, rdi
    r9 = v3810;

    // 0x14163559b: mov rcx, r9
    rcx = v3821;

    // 0x1416355a2: mov rbx, r9
    rbx = v3821;

    // 0x1416355d0: imul rdx, r8
    rdx = t48;

    // 0x1416355d4: mov r12, qword ptr [rbp - 0x30]
    r12 = v3121;

    // 0x1416355ec: sub rdi, rdx
    rdi = t49;

    // 0x1416355ef: add rdi, 0xd087d
    rdi = t50;

    // 0x1416355f6: imul rdi, r8
    rdi = v3922;

    // 0x14163560a: mov r8, r14
    r8 = v3754;

    // 0x14163560d: mov r9, r14
    r9 = v3754;

    // 0x141635610: xor r9, rsi
    r9 = v3943;

    // 0x141635617: mov rcx, r9
    rcx = v3956;

    // 0x14163561e: mov r14, r9
    r14 = v3956;

    // 0x141635648: mov rbx, rsi
    rbx = v4027;

    // 0x141635655: mov r9, r8
    r9 = v3945;

    // 0x141635658: xor r9, rsi
    r9 = v4031;

    // 0x14163565f: mov rcx, r9
    rcx = v4042;

    // 0x141635666: mov r8, r9
    r8 = v4042;

    // 0x141635688: add rdi, rdx
    rdi = t51;

    // 0x14163568b: mov rax, r8
    rax = v4102;

    // 0x14163568e: sub rax, rdi
    rax = t52;

    // 0x14163569b: add r15, rax
    r15 = t53;

    // 0x1416356a2: add r15, rdi
    r15 = v4120;

    // 0x1416356af: mov rdi, r11
    rdi = v3036;

    // 0x1416356b2: xor rdi, rdx
    rdi = v4160;

    // 0x1416356b9: mov rcx, rdi
    rcx = v4171;

    // 0x1416356c0: mov rax, rdi
    rax = v4171;

    // 0x1416356d4: mov r10, r11
    r10 = v3036;

    // 0x1416356d7: xor r10, r9
    r10 = v4200;

    // 0x1416356de: mov rcx, r10
    rcx = v4211;

    // 0x1416356e5: mov rbx, r10
    rbx = v4211;

    // 0x141635717: mov r9, r11
    r9 = v3036;

    // 0x14163571a: xor r9, rdi
    r9 = v4278;

    // 0x141635721: mov rcx, r9
    rcx = v4289;

    // 0x141635728: mov r10, r9
    r10 = v4289;

    // 0x14163574c: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2896;

    // 0x14163575d: sub rdi, r15
    rdi = t54;

    // 0x14163577c: mov r10, r11
    r10 = v3036;

    // 0x14163577f: xor r10, r9
    r10 = v4392;

    // 0x141635786: mov rcx, r10
    rcx = v4403;

    // 0x14163578d: mov rbx, r10
    rbx = v4403;

    // 0x1416357c2: xor r11, r9
    r11 = v4476;

    // 0x1416357c9: mov rcx, r11
    rcx = v4485;

    // 0x1416357d0: mov rsi, r11
    rsi = v4485;

    // 0x1416357e0: mov rdx, r8
    rdx = v4516;

    // 0x1416357f5: mov rax, rsi
    rax = v4547;

    // 0x1416357f8: sub rax, r15
    rax = t55;

    // 0x1416357fb: sub rax, rdi
    rax = v4567;

    // 0x141635808: mov r14, qword ptr [rbp - 0x70]
    r14 = v2844;

    // 0x14163580c: mov r10, r14
    r10 = v4585;

    // 0x14163580f: xor r10, r8
    r10 = t56;

    // 0x141635812: imul r10, r8
    r10 = t57;

    // 0x141635816: mov rcx, r10
    rcx = v4596;

    // 0x141635819: shr rcx, 0x3c
    rcx = t58;

    // 0x14163581d: mov r9, r10
    r9 = v4596;

    // 0x141635820: shr r9, 0x20
    r9 = t59;

    // 0x141635824: shr r9, cl
    r9 = t60;

    // 0x141635831: add rsi, rax
    rsi = t61;

    // 0x141635834: xor r9, r10
    r9 = t62;

    // 0x141635837: imul r9, r8
    r9 = t63;

    // 0x141635845: mov r10, r14
    r10 = v4585;

    // 0x141635848: xor r10, r8
    r10 = t64;

    // 0x14163584b: imul r10, r8
    r10 = t65;

    // 0x14163584f: mov rcx, r10
    rcx = v4657;

    // 0x141635852: shr rcx, 0x3c
    rcx = t66;

    // 0x141635856: mov rax, r10
    rax = v4657;

    // 0x141635859: shr rax, 0x20
    rax = t67;

    // 0x14163585d: shr rax, cl
    rax = t68;

    // 0x141635860: xor rax, r10
    rax = t69;

    // 0x141635863: imul rax, r8
    rax = t70;

    // 0x141635867: xor r9, rax
    r9 = t71;

    // 0x141635874: xor r8, r9
    r8 = t72;

    // 0x141635881: mov r11, r14
    r11 = v4585;

    // 0x141635884: xor r11, r10
    r11 = t73;

    // 0x141635887: imul r11, r10
    r11 = t74;

    // 0x14163588b: mov rcx, r11
    rcx = v4724;

    // 0x14163588e: shr rcx, 0x3c
    rcx = t75;

    // 0x141635892: mov r9, r11
    r9 = v4724;

    // 0x141635895: shr r9, 0x20
    r9 = t76;

    // 0x141635899: shr r9, cl
    r9 = t77;

    // 0x14163589c: xor r9, r11
    r9 = t78;

    // 0x14163589f: imul r9, r10
    r9 = t79;

    // 0x1416358a3: xor r9, rax
    r9 = t80;

    // 0x1416358b0: mov r11, r14
    r11 = v4585;

    // 0x1416358b3: xor r11, r10
    r11 = t81;

    // 0x1416358b6: imul r11, r10
    r11 = t82;

    // 0x1416358ba: mov rcx, r11
    rcx = v4782;

    // 0x1416358bd: shr rcx, 0x3c
    rcx = t83;

    // 0x1416358c1: mov rbx, r11
    rbx = v4782;

    // 0x1416358c4: shr rbx, 0x20
    rbx = t84;

    // 0x1416358c8: shr rbx, cl
    rbx = t85;

    // 0x1416358d5: xor rcx, r9
    rcx = t86;

    // 0x1416358d8: or rcx, r8
    rcx = t87;

    // 0x1416358db: xor rbx, r11
    rbx = t88;

    // 0x1416358de: imul rbx, r10
    rbx = t89;

    // 0x1416358e2: xor rbx, rax
    rbx = t90;

    // 0x1416358ef: xor r9, rbx
    r9 = t91;

    // 0x1416358f6: mov r10, qword ptr [rbp - 0x10]
    r10 = v2915;

    // 0x141635904: add rdx, r15
    rdx = v4152;

    // 0x141635911: sub r8, rdx
    r8 = t92;

    // 0x14163591f: or r9, rcx
    r9 = t93;

    // 0x141635928: sete r11b
    r11 = t94;

    // 0x141635939: mov rbx, r14
    rbx = v4585;

    // 0x14163593c: xor rbx, r9
    rbx = t95;

    // 0x14163593f: imul rbx, r9
    rbx = t96;

    // 0x141635943: mov rcx, rbx
    rcx = v4935;

    // 0x141635946: shr rcx, 0x3c
    rcx = t97;

    // 0x14163594a: mov r10, rbx
    r10 = v4935;

    // 0x14163594d: shr r10, 0x20
    r10 = t98;

    // 0x141635951: shr r10, cl
    r10 = t99;

    // 0x141635954: xor r10, rbx
    r10 = t100;

    // 0x141635957: imul r10, r9
    r10 = t101;

    // 0x14163595b: xor r10, rax
    r10 = t102;

    // 0x14163595e: sub r10, r15
    r10 = t103;

    // 0x141635961: sub r10, rdi
    r10 = v4982;

    // 0x141635964: sub r10, rsi
    r10 = v4990;

    // 0x141635967: sub r10, r8
    r10 = v4998;

    // 0x141635974: add rax, r10
    rax = t104;

    // 0x141635977: add rdx, qword ptr [rbp - 0x50]
    rdx = t105;

    // 0x14163597b: add rdx, r8
    rdx = v5024;

    // 0x141635990: add rdx, rcx
    rdx = t106;

    // 0x141635993: add rdx, rax
    rdx = v5057;

    // 0x1416359a4: mov rax, r13
    rax = v2857;

    // 0x1416359a7: and rax, rdx
    rax = t107;

    // 0x1416359aa: add rax, rax
    rax = t108;

    // 0x1416359ad: lea rcx, [rdx + r13]
    rcx = t109;

    // 0x1416359b1: mov rsi, rcx
    rsi = v5103;

    // 0x1416359b4: sub rcx, rax
    rcx = t110;

    // 0x1416359c1: and rsi, rdi
    rsi = t111;

    // 0x1416359c4: mov rax, r13
    rax = v2857;

    // 0x1416359c7: shr rax, 0x28
    rax = t112;

    // 0x1416359cb: shr r13, 0x27
    r13 = t113;

    // 0x1416359cf: and r13d, 0x1758ee
    r13 = t114;

    // 0x1416359d6: and rcx, rdi
    rcx = t115;

    // 0x1416359de: seta dil
    rdi = t116;

    // 0x1416359e2: or edi, r13d
    rdi = t117;

    // 0x1416359e8: adc eax, 0
    rax = t118;

    // 0x1416359eb: sub eax, edi
    rax = t119;

    // 0x1416359ed: add eax, 0xbac77
    rax = t120;

    // 0x1416359f2: shl rax, 0x28
    rax = t121;

    // 0x1416359f6: or rax, rcx
    rax = t122;

    // 0x141635a09: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4073;

    // 0x141635a0d: or rcx, r14
    rcx = v5242;

    // 0x141635a10: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2805;

    // 0x141635a17: sub rsi, rax
    rsi = t123;

    // 0x141635a1e: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2997;

    // 0x141635a22: sub rdx, rax
    rdx = t124;

    // 0x141635a25: add rax, rcx
    rax = v5222;

    // 0x141635a28: sub rdx, rcx
    rdx = v5274;

    // 0x141635a2b: sub rsi, rcx
    rsi = v5260;

    // 0x141635a2e: mov rcx, rdx
    rcx = v5290;

    // 0x141635a36: add rax, rcx
    rax = v5282;

    // 0x141635a39: sub rsi, rcx
    rsi = v5298;

    // 0x141635a3c: sub rdx, rcx
    rdx = v5290;

    // 0x141635a3f: mov r15, qword ptr [rbp - 0x58]
    r15 = v4516;

    // 0x141635a47: add rax, rsi
    rax = v5312;

    // 0x141635a4a: sub rdx, rsi
    rdx = v5328;

    // 0x141635a4d: or r11, qword ptr [rbp - 0x18]
    r11 = v4889;

    // 0x141635a55: add rdx, rax
    rdx = v5342;

    // 0x141635a61: mov r12, qword ptr [rbp - 0x38]
    r12 = v2984;

    // 0x141635a65: mov r8, r12
    r8 = v5390;

    // 0x141635a6b: mov rcx, r12
    rcx = v5390;

    // 0x141635a7c: mov rdi, r13
    rdi = v5417;

    // 0x141635a8a: mov rsi, rdx
    rsi = v5430;

    // 0x141635a98: add rsi, rbx
    rsi = v5443;

    // 0x141635a9b: mov r9, rsi
    r9 = v5447;

    // 0x141635a9e: add rsi, rdi
    rsi = v5423;

    // 0x141635aae: add rax, rax
    rax = v5467;

    // 0x141635abb: add rdi, rsi
    rdi = v5482;

    // 0x141635abe: mov r10, rdi
    r10 = v5484;

    // 0x141635ac1: sub rdi, rax
    rdi = v5484;

    // 0x141635acb: mov r8, r12
    r8 = v5390;

    // 0x141635b03: mov rcx, rsi
    rcx = v5457;

    // 0x141635b16: mov rsi, rax
    rsi = v5578;

    // 0x141635b4b: mov rbx, qword ptr [rbp - 0x88]
    rbx = v2673;

    // 0x141635b52: mov rax, qword ptr [rbp - 0x10]
    rax = v5065;

    // 0x141635b59: mov rax, qword ptr [rbp - 0x28]
    rax = v5369;

    // 0x141635b6e: or r11, qword ptr [rbp - 0x20]
    r11 = v4366;

    // 0x141635b72: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3894;

    // 0x141635b76: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3721;

    // 0x141635b7a: or rcx, rdi
    rcx = t125;

    // 0x141635b7d: mov r13, qword ptr [rbp - 0x40]
    r13 = v4073;

    // 0x141635b81: or rcx, r13
    rcx = v5782;

    // 0x141635b84: or rcx, r11
    rcx = v5791;

    // 0x141635b87: mov r10, r11
    r10 = v5771;

    // 0x141635b8a: or r10, r13
    r10 = v5789;

    // 0x141635b8d: or r10, r15
    r10 = v5336;

    // 0x141635b90: or r14, r10
    r14 = v5814;

    // 0x141635b93: mov rax, qword ptr [rbp - 0xb8]
    rax = v2818;

    // 0x141635b9a: sub rax, rsi
    rax = t126;

    // 0x141635ba1: add rax, rsi
    rax = v5764;

    // 0x141635bbd: mov rax, qword ptr [rbp - 0xa8]
    rax = v2831;

    // 0x141635be5: add rsi, rax
    rsi = v5904;

    // 0x141635bec: or rcx, r15
    rcx = v5798;

    // 0x141635bf9: imul rdx, rcx
    rdx = t127;

    // 0x141635c07: add rsi, rdx
    rsi = t128;

    // 0x141635c1f: imul rdx, rcx
    rdx = t129;

    // 0x141635c2d: add rcx, rdx
    rcx = t130;

    // 0x141635c30: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t131;

    // 0x141635c49: add rcx, qword ptr [rbp - 0x98]
    rcx = t132;

    // 0x141635c5e: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3023;

    // 0x141635c65: imul rsi, r11
    rsi = t133;

    // 0x141635c69: imul rcx, rdi
    rcx = t134;

    // 0x141635c6d: imul rdi, r11
    rdi = t135;

    // 0x141635c7b: mov r9, rdi
    r9 = v6024;

    // 0x141635c7e: imul r9, r8
    r9 = t136;

    // 0x141635c82: add r9, rsi
    r9 = t137;

    // 0x141635c85: imul rdi, rdx
    rdi = t138;

    // 0x141635c8d: imul rdx, r11
    rdx = t139;

    // 0x141635c91: add rdx, rax
    rdx = t140;

    // 0x141635c94: imul r11, r8
    r11 = t141;

    // 0x141635c98: add rdx, rdi
    rdx = t142;

    // 0x141635c9b: add r11, rdi
    r11 = t143;

    // 0x141635c9e: mov r8, qword ptr [rbp - 0x48]
    r8 = v3894;

    // 0x141635ca2: imul rdx, r8
    rdx = v6066;

    // 0x141635ca6: add r9, rdx
    r9 = t144;

    // 0x141635ca9: sub r11, rdx
    r11 = t145;

    // 0x141635cb0: add r11, r9
    r11 = v6088;

    // 0x141635cba: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4102;

    // 0x141635cbe: sub rdx, rcx
    rdx = t146;

    // 0x141635ccb: add rax, rdx
    rax = t147;

    // 0x141635cd2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4547;

    // 0x141635cd6: sub rdx, rcx
    rdx = t148;

    // 0x141635cd9: sub rdx, rax
    rdx = v6153;

    // 0x141635cdc: mov rsi, rdx
    rsi = v6161;

    // 0x141635ce9: add rdx, rsi
    rdx = t149;

    // 0x141635cec: add rcx, qword ptr [rbp - 0x50]
    rcx = t150;

    // 0x141635cf0: add rcx, rax
    rcx = v6181;

    // 0x141635cfd: add rax, rcx
    rax = t151;

    // 0x141635d04: add rax, rdx
    rax = v6199;

    // 0x141635d18: imul rax, r8
    rax = v6230;

    // 0x141635d26: imul r8, rcx
    r8 = v6236;

    // 0x141635d42: sub r8, rcx
    r8 = v6238;

    // 0x141635d57: sub r8, rdx
    r8 = v6264;

    // 0x141635d6b: sub r8, rsi
    r8 = v6286;

    // 0x141635d80: sub r8, rdi
    r8 = v6308;

    // 0x141635d83: mov r9, r8
    r9 = v6330;

    // 0x141635d9f: add rax, rcx
    rax = v6354;

    // 0x141635da2: add rax, rdx
    rax = v6362;

    // 0x141635da5: add rax, rsi
    rax = v6370;

    // 0x141635da8: add rax, rdi
    rax = v6378;

    // 0x141635dab: add rax, r8
    rax = v6386;

    // 0x141635dbb: add rcx, qword ptr [rbp - 0x10]
    rcx = t152;

    // 0x141635dbf: mov r12, rbx
    r12 = v5721;

    // 0x141635dc9: pop rbp
    rbp = v2057;

    // 0x1404812e3: mov rsp, r12
    rsp = v6420;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5736;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5842;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5912;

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
    rax = v5954;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v5985;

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
    rdx = v6108;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140016039: mov rsi, rdx
    rsi = v6504;

    // 0x14001603c: mov rax, rcx
    rax = v6448;

    // 0x14001603f: movabs rdx, 0x8868ce2d8b3b10e5
    rdx = 0x8868ce2d8b3b10e5;

    // 0x140016049: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x140016053: mov r10, rcx
    r10 = v6448;

    // 0x140016056: imul r10, r9
    r10 = t153;

    // 0x14001605a: mov rbx, r10
    rbx = v6592;

    // 0x14001605d: shr rbx, 0x20
    rbx = t154;

    // 0x140016061: mov rcx, r10
    rcx = v6592;

    // 0x140016064: shr rcx, 0x3c
    rcx = t155;

    // 0x140016068: shr rbx, cl
    rbx = t156;

    // 0x14001606b: xor rbx, r10
    rbx = t157;

    // 0x14001606e: imul rbx, r9
    rbx = t158;

    // 0x140016072: xor rbx, rax
    rbx = t159;

    // 0x140016078: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14001608b: imul rcx, rbx
    rcx = t160;

    // 0x140016099: xor rdi, rax
    rdi = t161;

    // 0x14001609c: xor rdi, rcx
    rdi = t162;

    // 0x14001609f: imul rbx, rdx
    rbx = t163;

    // 0x1400160aa: sub rax, rbx
    rax = t164;

    // 0x1400160ad: mov rcx, rdi
    rcx = v6667;

    // 0x1400160b0: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t165;
    *(uint8_t*)0x7fff001fee4e = t166;
    *(uint8_t*)0x7fff001fee4d = t167;
    *(uint8_t*)0x7fff001fee4c = t168;
    *(uint8_t*)0x7fff001fee4b = t169;
    *(uint8_t*)0x7fff001fee4a = t170;
    *(uint8_t*)0x7fff001fee49 = t171;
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
    *(uint8_t*)0x7fff001fee77 = t172;
    *(uint8_t*)0x7fff001fee76 = t173;
    *(uint8_t*)0x7fff001fee75 = t174;
    *(uint8_t*)0x7fff001fee74 = t175;
    *(uint8_t*)0x7fff001fee73 = t176;
    *(uint8_t*)0x7fff001fee72 = t177;
    *(uint8_t*)0x7fff001fee71 = t178;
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
    *(uint8_t*)0x7fff001fee97 = t179;
    *(uint8_t*)0x7fff001fee96 = t180;
    *(uint8_t*)0x7fff001fee95 = t181;
    *(uint8_t*)0x7fff001fee94 = t182;
    *(uint8_t*)0x7fff001fee93 = t183;
    *(uint8_t*)0x7fff001fee92 = t184;
    *(uint8_t*)0x7fff001fee91 = t185;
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
    *(uint8_t*)0x7fff001feecf = t186;
    *(uint8_t*)0x7fff001feece = t187;
    *(uint8_t*)0x7fff001feecd = t188;
    *(uint8_t*)0x7fff001feecc = t189;
    *(uint8_t*)0x7fff001feecb = t190;
    *(uint8_t*)0x7fff001feeca = t191;
    *(uint8_t*)0x7fff001feec9 = t192;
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
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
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
    *(uint8_t*)0x7fff001fef2f = t200;
    *(uint8_t*)0x7fff001fef2e = t201;
    *(uint8_t*)0x7fff001fef2d = t202;
    *(uint8_t*)0x7fff001fef2c = t203;
    *(uint8_t*)0x7fff001fef2b = t204;
    *(uint8_t*)0x7fff001fef2a = t205;
    *(uint8_t*)0x7fff001fef29 = t206;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t207;
    *(uint8_t*)0x7fff001fef3e = t208;
    *(uint8_t*)0x7fff001fef3d = t209;
    *(uint8_t*)0x7fff001fef3c = t210;
    *(uint8_t*)0x7fff001fef3b = t211;
    *(uint8_t*)0x7fff001fef3a = t212;
    *(uint8_t*)0x7fff001fef39 = t213;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t214;
    *(uint8_t*)0x7fff001fef46 = t215;
    *(uint8_t*)0x7fff001fef45 = t216;
    *(uint8_t*)0x7fff001fef44 = t217;
    *(uint8_t*)0x7fff001fef43 = t218;
    *(uint8_t*)0x7fff001fef42 = t219;
    *(uint8_t*)0x7fff001fef41 = t220;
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
    *(uint8_t*)0x7fff001fef67 = t221;
    *(uint8_t*)0x7fff001fef66 = t222;
    *(uint8_t*)0x7fff001fef65 = t223;
    *(uint8_t*)0x7fff001fef64 = t224;
    *(uint8_t*)0x7fff001fef63 = t225;
    *(uint8_t*)0x7fff001fef62 = t226;
    *(uint8_t*)0x7fff001fef61 = t227;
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
    *(uint8_t*)0x7fff001fef97 = t228;
    *(uint8_t*)0x7fff001fef96 = t229;
    *(uint8_t*)0x7fff001fef95 = t230;
    *(uint8_t*)0x7fff001fef94 = t231;
    *(uint8_t*)0x7fff001fef93 = t232;
    *(uint8_t*)0x7fff001fef92 = t233;
    *(uint8_t*)0x7fff001fef91 = t234;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t235;
    *(uint8_t*)0x7fff001fef9e = t236;
    *(uint8_t*)0x7fff001fef9d = t237;
    *(uint8_t*)0x7fff001fef9c = t238;
    *(uint8_t*)0x7fff001fef9b = t239;
    *(uint8_t*)0x7fff001fef9a = t240;
    *(uint8_t*)0x7fff001fef99 = t241;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t242;
    *(uint8_t*)0x7fff001fefb6 = t243;
    *(uint8_t*)0x7fff001fefb5 = t244;
    *(uint8_t*)0x7fff001fefb4 = t245;
    *(uint8_t*)0x7fff001fefb3 = t246;
    *(uint8_t*)0x7fff001fefb2 = t247;
    *(uint8_t*)0x7fff001fefb1 = t248;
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

    // 0x1403d8a9c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428f497c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428f498d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141635207: push rbp
    *(uint8_t*)0x7fff001fee37 = t221;
    *(uint8_t*)0x7fff001fee36 = t222;
    *(uint8_t*)0x7fff001fee35 = t223;
    *(uint8_t*)0x7fff001fee34 = t224;
    *(uint8_t*)0x7fff001fee33 = t225;
    *(uint8_t*)0x7fff001fee32 = t226;
    *(uint8_t*)0x7fff001fee31 = t227;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141635216: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xcb;
    *(uint8_t*)0x7fff001fede6 = 0xe8;
    *(uint8_t*)0x7fff001fede5 = 0x96;
    *(uint8_t*)0x7fff001fede4 = 0x48;
    *(uint8_t*)0x7fff001fede3 = 0x1d;
    *(uint8_t*)0x7fff001fede2 = 0x95;
    *(uint8_t*)0x7fff001fede1 = 0x8d;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x14163521f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t249;
    *(uint8_t*)0x7fff001feda6 = t250;
    *(uint8_t*)0x7fff001feda5 = t251;
    *(uint8_t*)0x7fff001feda4 = t252;
    *(uint8_t*)0x7fff001feda3 = t253;
    *(uint8_t*)0x7fff001feda2 = t254;
    *(uint8_t*)0x7fff001feda1 = t255;
    *(uint64_t*)0x7fff001feda0 = v2805;

    // 0x14163522b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t256;
    *(uint8_t*)0x7fff001fed7e = t257;
    *(uint8_t*)0x7fff001fed7d = t258;
    *(uint8_t*)0x7fff001fed7c = t259;
    *(uint8_t*)0x7fff001fed7b = t260;
    *(uint8_t*)0x7fff001fed7a = t261;
    *(uint8_t*)0x7fff001fed79 = t262;
    *(uint64_t*)0x7fff001fed78 = v2818;

    // 0x141635237: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x60;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x4;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x141635243: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t263;
    *(uint8_t*)0x7fff001fedc6 = t264;
    *(uint8_t*)0x7fff001fedc5 = t265;
    *(uint8_t*)0x7fff001fedc4 = t266;
    *(uint8_t*)0x7fff001fedc3 = t267;
    *(uint8_t*)0x7fff001fedc2 = t268;
    *(uint8_t*)0x7fff001fedc1 = t269;
    *(uint64_t*)0x7fff001fedc0 = v2844;

    // 0x141635275: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xb6aba0179d66acf0;

    // 0x14163528e: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x7261d2226fcfcd0e;

    // 0x141635294: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2915;

    // 0x1416352b0: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2958;

    // 0x1416352bf: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2971;

    // 0x1416352ce: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2984;

    // 0x1416352da: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t270;
    *(uint8_t*)0x7fff001fee0e = t271;
    *(uint8_t*)0x7fff001fee0d = t272;
    *(uint8_t*)0x7fff001fee0c = t273;
    *(uint8_t*)0x7fff001fee0b = t274;
    *(uint8_t*)0x7fff001fee0a = t275;
    *(uint8_t*)0x7fff001fee09 = t276;
    *(uint64_t*)0x7fff001fee08 = v2997;

    // 0x1416352e6: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t277;
    *(uint8_t*)0x7fff001fed86 = t278;
    *(uint8_t*)0x7fff001fed85 = t279;
    *(uint8_t*)0x7fff001fed84 = t280;
    *(uint8_t*)0x7fff001fed83 = t281;
    *(uint8_t*)0x7fff001fed82 = t282;
    *(uint8_t*)0x7fff001fed81 = t283;
    *(uint64_t*)0x7fff001fed80 = v3010;

    // 0x1416352f5: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t284;
    *(uint8_t*)0x7fff001fed76 = t285;
    *(uint8_t*)0x7fff001fed75 = t286;
    *(uint8_t*)0x7fff001fed74 = t287;
    *(uint8_t*)0x7fff001fed73 = t288;
    *(uint8_t*)0x7fff001fed72 = t289;
    *(uint8_t*)0x7fff001fed71 = t290;
    *(uint64_t*)0x7fff001fed70 = v3023;

    // 0x14163530a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb9798088ddf51;

    // 0x14163530d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14163531e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb9798088ddf52;

    // 0x14163537c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x2d;
    *(uint8_t*)0x7fff001fee06 = 0xce;
    *(uint8_t*)0x7fff001fee05 = 0xe9;
    *(uint8_t*)0x7fff001fee04 = 0x94;
    *(uint8_t*)0x7fff001fee03 = 0x22;
    *(uint8_t*)0x7fff001fee02 = 0x1e;
    *(uint8_t*)0x7fff001fee01 = 0x9a;
    *(uint64_t*)0x7fff001fee00 = v3121;

    // 0x141635389: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2896;

    // 0x1416354b3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t291;
    *(uint8_t*)0x7fff001fed9e = t292;
    *(uint8_t*)0x7fff001fed9d = t293;
    *(uint8_t*)0x7fff001fed9c = t294;
    *(uint8_t*)0x7fff001fed9b = t295;
    *(uint8_t*)0x7fff001fed9a = t296;
    *(uint8_t*)0x7fff001fed99 = t297;
    *(uint64_t*)0x7fff001fed98 = v3533;

    // 0x1416354ea: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141635511: cmp r12, rcx
    *(bytes<0>*)<sym> = t298;

    // 0x141635540: mov qword ptr [rdi + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0x60;
    *(uint64_t*)0x7fff001ff008 = v3285;

    // 0x141635547: and r8d, ebx
    *(bytes<0>*)<sym> = t299;

    // 0x14163554a: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t300;
    *(uint8_t*)0x7fff001fedbe = t301;
    *(uint8_t*)0x7fff001fedbd = t302;
    *(uint8_t*)0x7fff001fedbc = t303;
    *(uint8_t*)0x7fff001fedbb = t304;
    *(uint8_t*)0x7fff001fedba = t305;
    *(uint8_t*)0x7fff001fedb9 = t306;
    *(uint64_t*)0x7fff001fedb8 = v3721;

    // 0x1416355de: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3894;

    // 0x141635641: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ba4b874ee950341;

    // 0x141635676: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4073;

    // 0x141635684: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x4;
    *(uint8_t*)0x7fff001fedb6 = 0x14;
    *(uint8_t*)0x7fff001fedb5 = 0x75;
    *(uint8_t*)0x7fff001fedb4 = 0x93;
    *(uint8_t*)0x7fff001fedb3 = 0x72;
    *(uint8_t*)0x7fff001fedb2 = 0x81;
    *(uint8_t*)0x7fff001fedb1 = 0x9c;
    *(uint64_t*)0x7fff001fedb0 = v4102;

    // 0x141635764: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4366;

    // 0x1416357b1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xe0440a8e62904400;

    // 0x1416357e3: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4516;

    // 0x1416357f1: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xea;
    *(uint8_t*)0x7fff001fedce = 0x67;
    *(uint8_t*)0x7fff001fedcd = 0xef;
    *(uint8_t*)0x7fff001fedcc = 0x45;
    *(uint8_t*)0x7fff001fedcb = 0x32;
    *(uint8_t*)0x7fff001fedca = 0x43;
    *(uint8_t*)0x7fff001fedc9 = 0xc2;
    *(uint64_t*)0x7fff001fedc8 = v4547;

    // 0x141635917: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4889;

    // 0x14163597e: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4917;

    // 0x141635996: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v5065;

    // 0x1416359cf: and r13d, 0x1758ee
    *(bytes<0>*)<sym> = t314;

    // 0x1416359db: cmp rcx, rsi
    *(bytes<0>*)<sym> = t315;

    // 0x1416359e2: or edi, r13d
    *(bytes<0>*)<sym> = t316;

    // 0x1416359e5: cmp rsi, rdx
    *(bytes<0>*)<sym> = t317;

    // 0x1416359e8: adc eax, 0
    *(bytes<0>*)<sym> = t318;

    // 0x1416359eb: sub eax, edi
    *(bytes<0>*)<sym> = t319;

    // 0x1416359ed: add eax, 0xbac77
    *(bytes<0>*)<sym> = t320;

    // 0x141635a58: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t321;
    *(uint8_t*)0x7fff001fee0e = t322;
    *(uint8_t*)0x7fff001fee0d = t323;
    *(uint8_t*)0x7fff001fee0c = t324;
    *(uint8_t*)0x7fff001fee0b = t325;
    *(uint8_t*)0x7fff001fee0a = t326;
    *(uint8_t*)0x7fff001fee09 = t327;
    *(uint64_t*)0x7fff001fee08 = v5369;

    // 0x141635b1f: cmp rbx, r9
    *(bytes<0>*)<sym> = v5443;

    // 0x141635b25: cmp rax, r9
    *(bytes<0>*)<sym> = v5578;

    // 0x141635b3e: cmp r10, rcx
    *(bytes<0>*)<sym> = v5596;

    // 0x141635b46: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141635b56: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v5723;

    // 0x141635b5d: mov qword ptr [rbx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
    *(uint64_t*)0x7fff001fee48 = v5736;

    // 0x141635ba4: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x71;
    *(uint8_t*)0x7fff001fee76 = 0x61;
    *(uint8_t*)0x7fff001fee75 = 0x44;
    *(uint8_t*)0x7fff001fee74 = 0xb5;
    *(uint8_t*)0x7fff001fee73 = 0xf2;
    *(uint8_t*)0x7fff001fee72 = 0xef;
    *(uint8_t*)0x7fff001fee71 = 0xe4;
    *(uint64_t*)0x7fff001fee70 = v5842;

    // 0x141635be8: mov qword ptr [rbx + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xf0;
    *(uint64_t*)0x7fff001fee88 = v5912;

    // 0x141635c0e: mov qword ptr [rbx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5954;

    // 0x141635c38: mov qword ptr [rbx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v5985;

    // 0x141635cb3: mov qword ptr [rbx + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t349;
    *(uint8_t*)0x7fff001fefb6 = t350;
    *(uint8_t*)0x7fff001fefb5 = t351;
    *(uint8_t*)0x7fff001fefb4 = t352;
    *(uint8_t*)0x7fff001fefb3 = t353;
    *(uint8_t*)0x7fff001fefb2 = t354;
    *(uint8_t*)0x7fff001fefb1 = t355;
    *(uint64_t*)0x7fff001fefb0 = v6108;

    // 0x141635d07: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t356;
    *(uint8_t*)0x7fff001fefde = t357;
    *(uint8_t*)0x7fff001fefdd = t358;
    *(uint8_t*)0x7fff001fefdc = t359;
    *(uint8_t*)0x7fff001fefdb = t360;
    *(uint8_t*)0x7fff001fefda = t361;
    *(uint8_t*)0x7fff001fefd9 = t362;
    *(uint64_t*)0x7fff001fefd8 = v6211;

    // 0x1404812e6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1404812eb;

    // 0x1404812f3: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x1404812f7;

    // 0x140016030: push r14
    *(uint8_t*)0x7fff001feff7 = t363;
    *(uint8_t*)0x7fff001feff6 = t364;
    *(uint8_t*)0x7fff001feff5 = t365;
    *(uint8_t*)0x7fff001feff4 = t366;
    *(uint8_t*)0x7fff001feff3 = t367;
    *(uint8_t*)0x7fff001feff2 = t368;
    *(uint8_t*)0x7fff001feff1 = t369;
    *(uint64_t*)0x7fff001feff0 = v6460;

    // 0x140016032: push rsi
    *(uint8_t*)0x7fff001fefef = t370;
    *(uint8_t*)0x7fff001fefee = t371;
    *(uint8_t*)0x7fff001fefed = t372;
    *(uint8_t*)0x7fff001fefec = t373;
    *(uint8_t*)0x7fff001fefeb = t374;
    *(uint8_t*)0x7fff001fefea = t375;
    *(uint8_t*)0x7fff001fefe9 = t376;
    *(uint64_t*)0x7fff001fefe8 = v6468;

    // 0x140016033: push rdi
    *(uint8_t*)0x7fff001fefe7 = t377;
    *(uint8_t*)0x7fff001fefe6 = t378;
    *(uint8_t*)0x7fff001fefe5 = t379;
    *(uint8_t*)0x7fff001fefe4 = t380;
    *(uint8_t*)0x7fff001fefe3 = t381;
    *(uint8_t*)0x7fff001fefe2 = t382;
    *(uint8_t*)0x7fff001fefe1 = t383;
    *(uint64_t*)0x7fff001fefe0 = v6500;

    // 0x140016034: push rbx
    *(uint8_t*)0x7fff001fefdf = t384;
    *(uint8_t*)0x7fff001fefde = t385;
    *(uint8_t*)0x7fff001fefdd = t386;
    *(uint8_t*)0x7fff001fefdc = t387;
    *(uint8_t*)0x7fff001fefdb = t388;
    *(uint8_t*)0x7fff001fefda = t389;
    *(uint8_t*)0x7fff001fefd9 = t390;
    *(uint64_t*)0x7fff001fefd8 = v6498;

    // 0x140016075: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff03f = 0x71;
    *(uint8_t*)0x7fff001ff03e = 0x61;
    *(uint8_t*)0x7fff001ff03d = 0x44;
    *(uint8_t*)0x7fff001ff03c = 0xb5;
    *(uint8_t*)0x7fff001ff03b = 0xf2;
    *(uint8_t*)0x7fff001ff03a = 0xef;
    *(uint8_t*)0x7fff001ff039 = 0xe4;
    *(uint64_t*)0x7fff001ff038 = v6454;

    // 0x1400160b0: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x1;
    *(uint8_t*)0x7fff001fefa9 = 0x60;
    *(uint64_t*)0x7fff001fefa8 = 0x1400160b2;

    // 0x48a3cba9b102aff4: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t391;
    *(uint8_t*)0x48a3cba9b102aff4 = t391;

    // 0x48a3cba9b102aff6: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t392;
    *(uint8_t*)0x48a3cba9b102aff4 = t392;

    // 0x48a3cba9b102aff8: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t393;
    *(uint8_t*)0x48a3cba9b102aff4 = t393;

    // 0x48a3cba9b102affa: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t394;
    *(uint8_t*)0x48a3cba9b102aff4 = t394;

    // 0x48a3cba9b102affc: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t395;
    *(uint8_t*)0x48a3cba9b102aff4 = t395;

    // 0x48a3cba9b102affe: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t396;
    *(uint8_t*)0x48a3cba9b102aff4 = t396;

    // 0x48a3cba9b102b000: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t397;
    *(uint8_t*)0x48a3cba9b102aff4 = t397;

    // 0x48a3cba9b102b002: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t398;
    *(uint8_t*)0x48a3cba9b102aff4 = t398;

    // 0x48a3cba9b102b004: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t399;
    *(uint8_t*)0x48a3cba9b102aff4 = t399;

    // 0x48a3cba9b102b006: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t400;
    *(uint8_t*)0x48a3cba9b102aff4 = t400;

    // 0x48a3cba9b102b008: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t401;
    *(uint8_t*)0x48a3cba9b102aff4 = t401;

    // 0x48a3cba9b102b00a: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t402;
    *(uint8_t*)0x48a3cba9b102aff4 = t402;

    // 0x48a3cba9b102b00c: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t403;
    *(uint8_t*)0x48a3cba9b102aff4 = t403;

    // 0x48a3cba9b102b00e: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t404;
    *(uint8_t*)0x48a3cba9b102aff4 = t404;

    // 0x48a3cba9b102b010: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t405;
    *(uint8_t*)0x48a3cba9b102aff4 = t405;

    // 0x48a3cba9b102b012: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t406;
    *(uint8_t*)0x48a3cba9b102aff4 = t406;

    // 0x48a3cba9b102b014: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t407;
    *(uint8_t*)0x48a3cba9b102aff4 = t407;

    // 0x48a3cba9b102b016: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t408;
    *(uint8_t*)0x48a3cba9b102aff4 = t408;

    // 0x48a3cba9b102b018: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t409;
    *(uint8_t*)0x48a3cba9b102aff4 = t409;

    // 0x48a3cba9b102b01a: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t410;
    *(uint8_t*)0x48a3cba9b102aff4 = t410;

    // 0x48a3cba9b102b01c: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t411;
    *(uint8_t*)0x48a3cba9b102aff4 = t411;

    // 0x48a3cba9b102b01e: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t412;
    *(uint8_t*)0x48a3cba9b102aff4 = t412;

    // 0x48a3cba9b102b020: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t413;
    *(uint8_t*)0x48a3cba9b102aff4 = t413;

    // 0x48a3cba9b102b022: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t414;
    *(uint8_t*)0x48a3cba9b102aff4 = t414;

    // 0x48a3cba9b102b024: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t415;
    *(uint8_t*)0x48a3cba9b102aff4 = t415;

    // 0x48a3cba9b102b026: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t416;
    *(uint8_t*)0x48a3cba9b102aff4 = t416;

    // 0x48a3cba9b102b028: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t417;
    *(uint8_t*)0x48a3cba9b102aff4 = t417;

    // 0x48a3cba9b102b02a: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t418;
    *(uint8_t*)0x48a3cba9b102aff4 = t418;

    // 0x48a3cba9b102b02c: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t419;
    *(uint8_t*)0x48a3cba9b102aff4 = t419;

    // 0x48a3cba9b102b02e: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t420;
    *(uint8_t*)0x48a3cba9b102aff4 = t420;

    // 0x48a3cba9b102b030: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t421;
    *(uint8_t*)0x48a3cba9b102aff4 = t421;

    // 0x48a3cba9b102b032: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t422;
    *(uint8_t*)0x48a3cba9b102aff4 = t422;

    // 0x48a3cba9b102b034: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t423;
    *(uint8_t*)0x48a3cba9b102aff4 = t423;

    // 0x48a3cba9b102b036: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t424;
    *(uint8_t*)0x48a3cba9b102aff4 = t424;

    // 0x48a3cba9b102b038: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t425;
    *(uint8_t*)0x48a3cba9b102aff4 = t425;

    // 0x48a3cba9b102b03a: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t426;
    *(uint8_t*)0x48a3cba9b102aff4 = t426;

    // 0x48a3cba9b102b03c: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t427;
    *(uint8_t*)0x48a3cba9b102aff4 = t427;

    // 0x48a3cba9b102b03e: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t428;
    *(uint8_t*)0x48a3cba9b102aff4 = t428;

    // 0x48a3cba9b102b040: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t429;
    *(uint8_t*)0x48a3cba9b102aff4 = t429;

    // 0x48a3cba9b102b042: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t430;
    *(uint8_t*)0x48a3cba9b102aff4 = t430;

    // 0x48a3cba9b102b044: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t431;
    *(uint8_t*)0x48a3cba9b102aff4 = t431;

    // 0x48a3cba9b102b046: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t432;
    *(uint8_t*)0x48a3cba9b102aff4 = t432;

    // 0x48a3cba9b102b048: add byte ptr [rax], al
    *(uint8_t*)0x48a3cba9b102aff4 = t433;
    *(uint8_t*)0x48a3cba9b102aff4 = t433;
```
