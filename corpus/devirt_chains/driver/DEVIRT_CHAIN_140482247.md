# Devirtualized pseudocode — chain driver_140482247

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140482247` |
| seed | `0x3354ad084e89fc16` |
| insns_emulated | `4000` |
| expected_insns | `800` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1bc30196e38e1bb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 759 |
| raw mem_writes | 7330 |
| stmts after lifting | 8089 |
| constant-only writes before fold | 7376 |
| constant-only writes after fold  | 7376 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 6769 |
| CSE duplicate RHS avoided | 13 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x1bc30196e38c937
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1bc30196e38e1bd
```

## CSE common sub-expressions

```
    t1 = (v3412 ^ v3410)
    t2 = (v3416 * v3410)
    t3 = (v3427 >> 0x3c)
    t4 = (v3436 >> 0x20)
    t5 = (v3438 >> (zext<64>(extract<7:0>(v3429)) & 0x3f))
    t6 = (v3445 ^ v3423)
    t7 = (v3462 * v3410)
    t8 = (v3475 ^ v3473)
    t9 = (v3479 * v3473)
   t10 = (v3490 >> 0x3c)
   t11 = (v3499 >> 0x20)
   t12 = (v3501 >> (zext<64>(extract<7:0>(v3492)) & 0x3f))
   t13 = (v3508 ^ v3486)
   t14 = (v3515 * v3473)
   t15 = (v3522 ^ v3469)
   t16 = (v3535 ^ v3533)
   t17 = (v3537 * v3533)
   t18 = (v3548 >> 0x3c)
   t19 = (v3557 >> 0x20)
   t20 = (v3559 >> (zext<64>(extract<7:0>(v3550)) & 0x3f))
   t21 = (v3573 + v3526)
   t22 = (v3566 ^ v3544)
   t23 = (v3583 * v3533)
   t24 = (v3590 ^ v3469)
   t25 = (v3603 ^ v3601)
   t26 = (v3616 * v3601)
   t27 = (v3627 >> 0x3c)
   t28 = (v3636 >> 0x20)
   t29 = (v3638 >> (zext<64>(extract<7:0>(v3629)) & 0x3f))
   t30 = (v3652 ^ v3594)
   t31 = (v3645 ^ v3623)
   t32 = (v3661 * v3601)
   t33 = (v3668 ^ v3469)
   t34 = (v3679 ^ v3672)
   t35 = (v3681 | v3654)
   t36 = concat(0x0, ((v3723 == 1) ? 0x1 : 0x0))
   t37 = (v3729 ^ v3727)
   t38 = (v3731 * v3727)
   t39 = (v3742 >> 0x3c)
   t40 = (v3751 >> 0x20)
   t41 = (v3753 >> (zext<64>(extract<7:0>(v3744)) & 0x3f))
   t42 = (v3760 ^ v3738)
   t43 = (v3767 * v3727)
   t44 = (v3774 ^ v3469)
   t45 = concat(0x0, ((v3800 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v3901)
   t47 = (v3902 * v3575)
   t48 = (v4142 - v3949)
   t49 = (v4144 + 0x92ef5)
   t50 = (v4381 - v4373)
   t51 = (v4391 + v4383)
   t52 = (v4415 ^ v4413)
   t53 = (v4417 * v4413)
   t54 = (v4428 >> 0x3c)
   t55 = (v4437 >> 0x20)
   t56 = (v4439 >> (zext<64>(extract<7:0>(v4430)) & 0x3f))
   t57 = (v4446 ^ v4424)
   t58 = (v4462 ^ v4460)
   t59 = (v4464 * v4460)
   t60 = (v4475 >> 0x3c)
   t61 = (v4484 >> 0x20)
   t62 = (v4486 >> (zext<64>(extract<7:0>(v4477)) & 0x3f))
   t63 = (v4453 * v4413)
   t64 = (v4493 ^ v4471)
   t65 = (v4504 * v4460)
   t66 = (v4500 ^ v4511)
   t67 = (v4524 ^ v4522)
   t68 = (v4526 * v4522)
   t69 = (v4537 >> 0x3c)
   t70 = (v4546 >> 0x20)
   t71 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t72 = (v4562 ^ v4515)
   t73 = (v4555 ^ v4533)
   t74 = (v4571 * v4522)
   t75 = (v4578 ^ v4511)
   t76 = (v4589 ^ v4582)
   t77 = (v4591 | v4564)
   t78 = (v4607 ^ v4605)
   t79 = (v4620 * v4605)
   t80 = (v4631 >> 0x3c)
   t81 = (v4640 >> 0x20)
   t82 = (v4642 >> (zext<64>(extract<7:0>(v4633)) & 0x3f))
   t83 = (v4649 ^ v4627)
   t84 = (v4656 * v4605)
   t85 = (v4663 ^ v4511)
   t86 = (v4674 ^ v4667)
   t87 = (v4703 - v4405)
   t88 = (v4676 | v4598)
   t89 = concat(0x0, ((v4742 == 1) ? 0x1 : 0x0))
   t90 = (v4750 ^ v4748)
   t91 = (v4752 * v4748)
   t92 = (v4763 >> 0x3c)
   t93 = (v4772 >> 0x20)
   t94 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t95 = (v4781 ^ v4759)
   t96 = (v4806 * v4748)
   t97 = (v4813 ^ v4511)
   t98 = (v4835 - v4405)
   t99 = (v4853 + v4845)
  t100 = (v5175 - v5167)
  t101 = (v5292 - v4405)
  t102 = (v5326 + v5318)
  t103 = (v5167 + v3813)
  t104 = (v5344 + v5369)
  t105 = -(v5426)
  t106 = (v5477 * v5479)
  t107 = (v5479 - v5460)
  t108 = (v5481 - v5460)
  t109 = (v5579 - v5577)
  t110 = (v5713 + v5577)
  t111 = zext<?>(v5740)
  t112 = zext<?>(v5748)
  t113 = zext<?>(v5774)
  t114 = (v5807 >> 0x1e)
  t115 = zext<?>(v5818)
  t116 = zext<?>(v5821)
  t117 = concat(0x0, (((~(v5838) & ~(v5842)) == 1) ? 0x1 : 0x0))
  t118 = concat(0x0, (((~(v5855) & ~(v5859)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v5863)
  t120 = zext<?>(v5874)
  t121 = zext<?>(v5882)
  t122 = zext<?>(v5891)
  t123 = zext<?>(v5900)
  t124 = (v5892 << 0x1e)
  t125 = (v5922 >> 0x3c)
  t126 = concat(0x0, extract<7:0>(v5924))
  t127 = zext<?>(v5976)
  t128 = concat(extract<63:8>(v5977), ((v5990 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, ((((~(v5838) & ~(v5842)) == 1) ? 0x1 : 0x0) & ((v5990 == 1) ? 0x1 : 0x0)))
  t130 = concat(0x0, (((((~(v5838) & ~(v5842)) == 1) ? 0x1 : 0x0) & ((v5990 == 1) ? 0x1 : 0x0)) | (((~(v5949) & ~(v5953)) == 1) ? 0x1 : 0x0)))
  t131 = concat(extract<63:8>(v6042), (((~(v6010) & ~(v6014)) == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v6057)
  t133 = zext<?>(v6066)
  t134 = concat(extract<63:8>(v5901), ((v6080 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, (extract<7:0>(v5924) + (((((~(v5838) & ~(v5842)) == 1) ? 0x1 : 0x0) & ((v5990 == 1) ? 0x1 : 0x0)) | (((~(v5949) & ~(v5953)) == 1) ? 0x1 : 0x0))))
  t136 = concat(0x0, ((((~(v5855) & ~(v5859)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)))
  t137 = concat(0x0, (((((~(v5855) & ~(v5859)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)) | (((~(v6010) & ~(v6014)) == 1) ? 0x1 : 0x0)))
  t138 = concat(0x0, ((((((~(v5855) & ~(v5859)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)) | (((~(v6010) & ~(v6014)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5924)))
  t139 = concat(0x0, ((extract<7:0>(v5924) + (((((~(v5838) & ~(v5842)) == 1) ? 0x1 : 0x0) & ((v5990 == 1) ? 0x1 : 0x0)) | (((~(v5949) & ~(v5953)) == 1) ? 0x1 : 0x0))) - ((((((~(v5855) & ~(v5859)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)) | (((~(v6010) & ~(v6014)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5924))))
  t140 = (v6130 & v5915)
  t141 = zext<?>(v6140)
  t142 = (v6141 << 0x3c)
  t143 = (v6132 | v6143)
  t144 = (v6177 - v6150)
  t145 = (v6187 + v6150)
  t146 = (v6243 - v6150)
  t147 = (v6253 + v6150)
  t148 = (v6373 * v6375)
  t149 = (v6404 - v6400)
  t150 = (v6547 + v4817)
  t151 = (v6780 + v6016)
  t152 = extract<63:56>(v2048)
  t153 = extract<55:48>(v2048)
  t154 = extract<47:40>(v2048)
  t155 = extract<39:32>(v2048)
  t156 = extract<31:24>(v2048)
  t157 = extract<23:16>(v2048)
  t158 = extract<15:8>(v2048)
  t159 = extract<63:56>(v2050)
  t160 = extract<55:48>(v2050)
  t161 = extract<47:40>(v2050)
  t162 = extract<39:32>(v2050)
  t163 = extract<31:24>(v2050)
  t164 = extract<23:16>(v2050)
  t165 = extract<15:8>(v2050)
  t166 = extract<63:56>(v2054)
  t167 = extract<55:48>(v2054)
  t168 = extract<47:40>(v2054)
  t169 = extract<39:32>(v2054)
  t170 = extract<31:24>(v2054)
  t171 = extract<23:16>(v2054)
  t172 = extract<15:8>(v2054)
  t173 = extract<63:56>(v2058)
  t174 = extract<55:48>(v2058)
  t175 = extract<47:40>(v2058)
  t176 = extract<39:32>(v2058)
  t177 = extract<31:24>(v2058)
  t178 = extract<23:16>(v2058)
  t179 = extract<15:8>(v2058)
  t180 = extract<63:56>(v2056)
  t181 = extract<55:48>(v2056)
  t182 = extract<47:40>(v2056)
  t183 = extract<39:32>(v2056)
  t184 = extract<31:24>(v2056)
  t185 = extract<23:16>(v2056)
  t186 = extract<15:8>(v2056)
  t187 = extract<63:56>(v2051)
  t188 = extract<55:48>(v2051)
  t189 = extract<47:40>(v2051)
  t190 = extract<39:32>(v2051)
  t191 = extract<31:24>(v2051)
  t192 = extract<23:16>(v2051)
  t193 = extract<15:8>(v2051)
  t194 = extract<63:56>(v2053)
  t195 = extract<55:48>(v2053)
  t196 = extract<47:40>(v2053)
  t197 = extract<39:32>(v2053)
  t198 = extract<31:24>(v2053)
  t199 = extract<23:16>(v2053)
  t200 = extract<15:8>(v2053)
  t201 = extract<63:56>(v2055)
  t202 = extract<55:48>(v2055)
  t203 = extract<47:40>(v2055)
  t204 = extract<39:32>(v2055)
  t205 = extract<31:24>(v2055)
  t206 = extract<23:16>(v2055)
  t207 = extract<15:8>(v2055)
  t208 = extract<63:56>(v2057)
  t209 = extract<55:48>(v2057)
  t210 = extract<47:40>(v2057)
  t211 = extract<39:32>(v2057)
  t212 = extract<31:24>(v2057)
  t213 = extract<23:16>(v2057)
  t214 = extract<15:8>(v2057)
  t215 = extract<63:56>(v2403)
  t216 = extract<55:48>(v2403)
  t217 = extract<47:40>(v2403)
  t218 = extract<39:32>(v2403)
  t219 = extract<31:24>(v2403)
  t220 = extract<23:16>(v2403)
  t221 = extract<15:8>(v2403)
  t222 = extract<63:56>(v2059)
  t223 = extract<55:48>(v2059)
  t224 = extract<47:40>(v2059)
  t225 = extract<39:32>(v2059)
  t226 = extract<31:24>(v2059)
  t227 = extract<23:16>(v2059)
  t228 = extract<15:8>(v2059)
  t229 = extract<63:56>(v2049)
  t230 = extract<55:48>(v2049)
  t231 = extract<47:40>(v2049)
  t232 = extract<39:32>(v2049)
  t233 = extract<31:24>(v2049)
  t234 = extract<23:16>(v2049)
  t235 = extract<15:8>(v2049)
  t236 = extract<63:56>(v3477)
  t237 = extract<55:48>(v3477)
  t238 = extract<47:40>(v3477)
  t239 = extract<39:32>(v3477)
  t240 = extract<31:24>(v3477)
  t241 = extract<23:16>(v3477)
  t242 = extract<15:8>(v3477)
  t243 = (v3778 - v3785)
  t244 = extract<63:56>(v3828)
  t245 = extract<55:48>(v3828)
  t246 = extract<47:40>(v3828)
  t247 = extract<39:32>(v3828)
  t248 = extract<31:24>(v3828)
  t249 = extract<23:16>(v3828)
  t250 = extract<15:8>(v3828)
  t251 = extract<63:56>(v3843)
  t252 = extract<55:48>(v3843)
  t253 = extract<47:40>(v3843)
  t254 = extract<39:32>(v3843)
  t255 = extract<31:24>(v3843)
  t256 = extract<23:16>(v3843)
  t257 = extract<15:8>(v3843)
  t258 = extract<63:56>(v3856)
  t259 = extract<55:48>(v3856)
  t260 = extract<47:40>(v3856)
  t261 = extract<39:32>(v3856)
  t262 = extract<31:24>(v3856)
  t263 = extract<23:16>(v3856)
  t264 = extract<15:8>(v3856)
  t265 = extract<63:56>(v3869)
  t266 = extract<55:48>(v3869)
  t267 = extract<47:40>(v3869)
  t268 = extract<39:32>(v3869)
  t269 = extract<31:24>(v3869)
  t270 = extract<23:16>(v3869)
  t271 = extract<15:8>(v3869)
  t272 = extract<63:56>(v3882)
  t273 = extract<55:48>(v3882)
  t274 = extract<47:40>(v3882)
  t275 = extract<39:32>(v3882)
  t276 = extract<31:24>(v3882)
  t277 = extract<23:16>(v3882)
  t278 = extract<15:8>(v3882)
  t279 = (extract<31:0>(v3899) & extract<31:0>(v3725))
  t280 = extract<63:56>(v3826)
  t281 = extract<55:48>(v3826)
  t282 = extract<47:40>(v3826)
  t283 = extract<39:32>(v3826)
  t284 = extract<31:24>(v3826)
  t285 = extract<23:16>(v3826)
  t286 = extract<15:8>(v3826)
  t287 = extract<63:56>(v4817)
  t288 = extract<55:48>(v4817)
  t289 = extract<47:40>(v4817)
  t290 = extract<39:32>(v4817)
  t291 = extract<31:24>(v4817)
  t292 = extract<23:16>(v4817)
  t293 = extract<15:8>(v4817)
  t294 = extract<63:56>(v5379)
  t295 = extract<55:48>(v5379)
  t296 = extract<47:40>(v5379)
  t297 = extract<39:32>(v5379)
  t298 = extract<31:24>(v5379)
  t299 = extract<23:16>(v5379)
  t300 = extract<15:8>(v5379)
  t301 = extract<63:56>(v5717)
  t302 = extract<55:48>(v5717)
  t303 = extract<47:40>(v5717)
  t304 = extract<39:32>(v5717)
  t305 = extract<31:24>(v5717)
  t306 = extract<23:16>(v5717)
  t307 = extract<15:8>(v5717)
  t308 = extract<31:0>(v5738)
  t309 = (v5748 & 0x3fffffff)
  t310 = extract<31:0>(v5811)
  t311 = -(v5774)
  t312 = (v5818 + extract<31:0>(v5844))
  t313 = (v5863 & 0x3fffffff)
  t314 = (v5863 - v5821)
  t315 = (v5882 - extract<31:0>(v5861))
  t316 = (0x3fffffff & v5891)
  t317 = -(v5874)
  t318 = (extract<31:0>(v5811) + extract<31:0>(v5844))
  t319 = (v5976 & 0x3fffffff)
  t320 = (v5900 - v5874)
  t321 = extract<63:56>(v6016)
  t322 = extract<55:48>(v6016)
  t323 = extract<47:40>(v6016)
  t324 = extract<39:32>(v6016)
  t325 = extract<31:24>(v6016)
  t326 = extract<23:16>(v6016)
  t327 = extract<15:8>(v6016)
  t328 = extract<63:56>(v5560)
  t329 = extract<55:48>(v5560)
  t330 = extract<47:40>(v5560)
  t331 = extract<39:32>(v5560)
  t332 = extract<31:24>(v5560)
  t333 = extract<23:16>(v5560)
  t334 = extract<15:8>(v5560)
  t335 = extract<63:56>(v6042)
  t336 = extract<55:48>(v6042)
  t337 = extract<47:40>(v6042)
  t338 = extract<39:32>(v6042)
  t339 = extract<31:24>(v6042)
  t340 = extract<23:16>(v6042)
  t341 = extract<15:8>(v6042)
  t342 = (v5821 + extract<31:0>(v5861))
  t343 = -(v6057)
  t344 = (v6066 & 0x3fffffff)
  t345 = ((extract<7:0>(v5924) + (((((~(v5838) & ~(v5842)) == 1) ? 0x1 : 0x0) & ((v5990 == 1) ? 0x1 : 0x0)) | (((~(v5949) & ~(v5953)) == 1) ? 0x1 : 0x0))) - ((((((~(v5855) & ~(v5859)) == 1) ? 0x1 : 0x0) & ((v6080 == 1) ? 0x1 : 0x0)) | (((~(v6010) & ~(v6014)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v5924)))
  t346 = zext<?>(v6139)
  t347 = extract<63:56>(v6191)
  t348 = extract<55:48>(v6191)
  t349 = extract<47:40>(v6191)
  t350 = extract<39:32>(v6191)
  t351 = extract<31:24>(v6191)
  t352 = extract<23:16>(v6191)
  t353 = extract<15:8>(v6191)
  t354 = extract<63:56>(v6257)
  t355 = extract<55:48>(v6257)
  t356 = extract<47:40>(v6257)
  t357 = extract<39:32>(v6257)
  t358 = extract<31:24>(v6257)
  t359 = extract<23:16>(v6257)
  t360 = extract<15:8>(v6257)
  t361 = extract<63:56>(v6432)
  t362 = extract<55:48>(v6432)
  t363 = extract<47:40>(v6432)
  t364 = extract<39:32>(v6432)
  t365 = extract<31:24>(v6432)
  t366 = extract<23:16>(v6432)
  t367 = extract<15:8>(v6432)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141990b8d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b2fac9: mov rbp, rsp
    rbp = v2770;

    // 0x141b2fad3: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141b2fadb: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141b2fb03: mov rdi, rsi
    rdi = v2822;

    // 0x141b2fb06: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141b2fb37: mov rbx, rdi
    rbx = v2824;

    // 0x141b2fb48: mov rdi, rcx
    rdi = v2885;

    // 0x141b2fb4e: mov r8, rdi
    r8 = v2889;

    // 0x141b2fb61: imul r9, rdx
    r9 = v2909;

    // 0x141b2fb88: imul r8, rdx
    r8 = v2956;

    // 0x141b2fbd5: sub rcx, r8
    rcx = v3057;

    // 0x141b2fbe8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141b2fbf3: add r9, r8
    r9 = v3093;

    // 0x141b2fbf6: mov r11, r9
    r11 = v3101;

    // 0x141b2fc1d: add r11, rdi
    r11 = v3109;

    // 0x141b2fc37: add r9, r8
    r9 = v3195;

    // 0x141b2fc3a: add rdx, r9
    rdx = v3199;

    // 0x141b2fc47: mov r8, rdx
    r8 = v3207;

    // 0x141b2fc4d: add r8, r8
    r8 = v3219;

    // 0x141b2fc50: add rcx, rdx
    rcx = v3215;

    // 0x141b2fc53: mov rdi, rcx
    rdi = v3234;

    // 0x141b2fc56: sub rcx, r8
    rcx = v3234;

    // 0x141b2fc63: mov r9, rdx
    r9 = v3207;

    // 0x141b2fc6f: mov r8, rdx
    r8 = v3207;

    // 0x141b2fcb5: mov rbx, r8
    rbx = v3363;

    // 0x141b2fcbf: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141b2fcce: mov r9, rcx
    r9 = v3408;

    // 0x141b2fcd1: mov r10, rcx
    r10 = v3408;

    // 0x141b2fcd4: xor r9, r8
    r9 = t1;

    // 0x141b2fcd7: imul r9, r8
    r9 = t2;

    // 0x141b2fcdb: mov rcx, r9
    rcx = v3423;

    // 0x141b2fcde: shr rcx, 0x3c
    rcx = t3;

    // 0x141b2fce2: mov rdx, r9
    rdx = v3423;

    // 0x141b2fce5: shr rdx, 0x20
    rdx = t4;

    // 0x141b2fce9: shr rdx, cl
    rdx = t5;

    // 0x141b2fcf9: xor rdx, r9
    rdx = t6;

    // 0x141b2fcfc: imul rdx, r8
    rdx = t7;

    // 0x141b2fd0a: mov r8, r10
    r8 = v3414;

    // 0x141b2fd0d: mov r15, r10
    r15 = v3414;

    // 0x141b2fd10: xor r8, rdi
    r8 = t8;

    // 0x141b2fd13: imul r8, rdi
    r8 = t9;

    // 0x141b2fd17: mov rcx, r8
    rcx = v3486;

    // 0x141b2fd1a: shr rcx, 0x3c
    rcx = t10;

    // 0x141b2fd1e: mov r9, r8
    r9 = v3486;

    // 0x141b2fd21: shr r9, 0x20
    r9 = t11;

    // 0x141b2fd25: shr r9, cl
    r9 = t12;

    // 0x141b2fd28: xor r9, r8
    r9 = t13;

    // 0x141b2fd2b: imul r9, rdi
    r9 = t14;

    // 0x141b2fd2f: xor r9, rdx
    r9 = t15;

    // 0x141b2fd3c: mov r11, r15
    r11 = v3477;

    // 0x141b2fd3f: xor r11, r10
    r11 = t16;

    // 0x141b2fd42: imul r11, r10
    r11 = t17;

    // 0x141b2fd46: mov rcx, r11
    rcx = v3544;

    // 0x141b2fd49: shr rcx, 0x3c
    rcx = t18;

    // 0x141b2fd4d: mov r8, r11
    r8 = v3544;

    // 0x141b2fd50: shr r8, 0x20
    r8 = t19;

    // 0x141b2fd54: shr r8, cl
    r8 = t20;

    // 0x141b2fd61: add rdi, r9
    rdi = t21;

    // 0x141b2fd64: xor r8, r11
    r8 = t22;

    // 0x141b2fd67: imul r8, r10
    r8 = t23;

    // 0x141b2fd6b: xor r8, rdx
    r8 = t24;

    // 0x141b2fd78: mov r10, r15
    r10 = v3477;

    // 0x141b2fd7f: xor r10, r9
    r10 = t25;

    // 0x141b2fd82: imul r10, r9
    r10 = t26;

    // 0x141b2fd86: mov rcx, r10
    rcx = v3623;

    // 0x141b2fd89: shr rcx, 0x3c
    rcx = t27;

    // 0x141b2fd8d: mov r11, r10
    r11 = v3623;

    // 0x141b2fd90: shr r11, 0x20
    r11 = t28;

    // 0x141b2fd94: shr r11, cl
    r11 = t29;

    // 0x141b2fda1: xor rcx, r8
    rcx = t30;

    // 0x141b2fda4: xor r11, r10
    r11 = t31;

    // 0x141b2fda7: imul r11, r9
    r11 = t32;

    // 0x141b2fdab: xor r11, rdx
    r11 = t33;

    // 0x141b2fdb8: xor r8, r11
    r8 = t34;

    // 0x141b2fdbf: add r13, rbx
    r13 = v3395;

    // 0x141b2fdcb: or r8, rcx
    r8 = t35;

    // 0x141b2fdce: sete bl
    rbx = t36;

    // 0x141b2fddb: mov r8, r15
    r8 = v3477;

    // 0x141b2fdde: xor r8, r13
    r8 = t37;

    // 0x141b2fde1: imul r8, r13
    r8 = t38;

    // 0x141b2fde5: mov rcx, r8
    rcx = v3738;

    // 0x141b2fde8: shr rcx, 0x3c
    rcx = t39;

    // 0x141b2fdec: mov r9, r8
    r9 = v3738;

    // 0x141b2fdef: shr r9, 0x20
    r9 = t40;

    // 0x141b2fdf3: shr r9, cl
    r9 = t41;

    // 0x141b2fdf6: xor r9, r8
    r9 = t42;

    // 0x141b2fdf9: imul r9, r13
    r9 = t43;

    // 0x141b2fdfd: xor r9, rdx
    r9 = t44;

    // 0x141b2fe16: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141b2fe1e: mov r15, qword ptr [r12 + 8]
    r15 = v2048;

    // 0x141b2fe23: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141b2fe31: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141b2fe3d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141b2fe4c: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141b2fe58: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141b2fe75: sete dl
    rdx = t45;

    // 0x141b2fe78: and edx, ebx
    rdx = t46;

    // 0x141b2fe84: mov r10, r11
    r10 = v3897;

    // 0x141b2fe87: xor r10, rax
    r10 = v3909;

    // 0x141b2fe8e: mov rcx, r10
    rcx = v3920;

    // 0x141b2fe95: mov r9, r10
    r9 = v3920;

    // 0x141b2fe9f: imul rdx, rdi
    rdx = t47;

    // 0x141b2feb4: mov r10, r11
    r10 = v3897;

    // 0x141b2feb7: xor r10, rdi
    r10 = v3964;

    // 0x141b2febe: mov rcx, r10
    rcx = v3975;

    // 0x141b2fec5: mov rax, r10
    rax = v3975;

    // 0x141b2fee6: mov rbx, rcx
    rbx = v4024;

    // 0x141b2fef7: mov r9, r11
    r9 = v3897;

    // 0x141b2fefa: xor r9, rdi
    r9 = v4044;

    // 0x141b2ff01: mov rcx, r9
    rcx = v4055;

    // 0x141b2ff08: mov r10, r9
    r10 = v4055;

    // 0x141b2ff40: sub r9, rdx
    r9 = t48;

    // 0x141b2ff43: add r9, 0x92ef5
    r9 = t49;

    // 0x141b2ff4e: mov rcx, rbx
    rcx = v4031;

    // 0x141b2ff61: mov r10, r11
    r10 = v3897;

    // 0x141b2ff64: mov r12, r11
    r12 = v3897;

    // 0x141b2ff6e: xor r10, rdi
    r10 = v4175;

    // 0x141b2ff75: mov rcx, r10
    rcx = v4199;

    // 0x141b2ff7c: mov r11, r10
    r11 = v4199;

    // 0x141b2ffac: mov r11, rcx
    r11 = v4280;

    // 0x141b2ffbd: mov r10, r12
    r10 = v4179;

    // 0x141b2ffc0: xor r10, rdi
    r10 = v4286;

    // 0x141b2ffc7: mov rcx, r10
    rcx = v4297;

    // 0x141b2ffce: mov rbx, r10
    rbx = v4297;

    // 0x141b2fff0: add r9, rdx
    r9 = v3949;

    // 0x141b2fff3: mov rax, rbx
    rax = v4355;

    // 0x141b2fff6: sub rax, r9
    rax = t50;

    // 0x141b30003: add rsi, rax
    rsi = t51;

    // 0x141b3000a: add rsi, r9
    rsi = v4373;

    // 0x141b30017: mov rax, r15
    rax = v3826;

    // 0x141b3001a: xor rax, rdi
    rax = t52;

    // 0x141b3001d: imul rax, rdi
    rax = t53;

    // 0x141b30021: mov rcx, rax
    rcx = v4424;

    // 0x141b30024: shr rcx, 0x3c
    rcx = t54;

    // 0x141b30028: mov rdx, rax
    rdx = v4424;

    // 0x141b3002b: shr rdx, 0x20
    rdx = t55;

    // 0x141b3002f: shr rdx, cl
    rdx = t56;

    // 0x141b30032: xor rdx, rax
    rdx = t57;

    // 0x141b3003f: mov r10, r15
    r10 = v3826;

    // 0x141b30042: xor r10, r9
    r10 = t58;

    // 0x141b30045: imul r10, r9
    r10 = t59;

    // 0x141b30049: mov rcx, r10
    rcx = v4471;

    // 0x141b3004c: shr rcx, 0x3c
    rcx = t60;

    // 0x141b30050: mov rax, r10
    rax = v4471;

    // 0x141b30053: shr rax, 0x20
    rax = t61;

    // 0x141b30057: shr rax, cl
    rax = t62;

    // 0x141b3005a: imul rdx, rdi
    rdx = t63;

    // 0x141b3005e: xor rax, r10
    rax = t64;

    // 0x141b30061: imul rax, r9
    rax = t65;

    // 0x141b30065: xor rdx, rax
    rdx = t66;

    // 0x141b30072: mov r9, r15
    r9 = v3826;

    // 0x141b30075: xor r9, rdi
    r9 = t67;

    // 0x141b30078: imul r9, rdi
    r9 = t68;

    // 0x141b3007c: mov rcx, r9
    rcx = v4533;

    // 0x141b3007f: shr rcx, 0x3c
    rcx = t69;

    // 0x141b30083: mov r10, r9
    r10 = v4533;

    // 0x141b30086: shr r10, 0x20
    r10 = t70;

    // 0x141b3008a: shr r10, cl
    r10 = t71;

    // 0x141b30097: xor rcx, rdx
    rcx = t72;

    // 0x141b3009a: xor r10, r9
    r10 = t73;

    // 0x141b3009d: imul r10, rdi
    r10 = t74;

    // 0x141b300a1: xor r10, rax
    r10 = t75;

    // 0x141b300ae: xor rdi, r10
    rdi = t76;

    // 0x141b300b1: or rdi, rcx
    rdi = t77;

    // 0x141b300be: mov r9, r15
    r9 = v3826;

    // 0x141b300c5: xor r9, rdx
    r9 = t78;

    // 0x141b300c8: imul r9, rdx
    r9 = t79;

    // 0x141b300cc: mov rcx, r9
    rcx = v4627;

    // 0x141b300cf: shr rcx, 0x3c
    rcx = t80;

    // 0x141b300d3: mov r10, r9
    r10 = v4627;

    // 0x141b300d6: shr r10, 0x20
    r10 = t81;

    // 0x141b300da: shr r10, cl
    r10 = t82;

    // 0x141b300dd: xor r10, r9
    r10 = t83;

    // 0x141b300e0: imul r10, rdx
    r10 = t84;

    // 0x141b300e4: xor r10, rax
    r10 = t85;

    // 0x141b300f1: xor rcx, r10
    rcx = t86;

    // 0x141b300fe: mov r10, qword ptr [rbp - 8]
    r10 = v2824;

    // 0x141b3010f: sub rdx, rsi
    rdx = t87;

    // 0x141b30121: or rcx, rdi
    rcx = t88;

    // 0x141b30124: sete r9b
    r9 = t89;

    // 0x141b30128: mov r11, r9
    r11 = v4744;

    // 0x141b30135: mov r9, r15
    r9 = v3826;

    // 0x141b30138: xor r9, rdi
    r9 = t90;

    // 0x141b3013b: imul r9, rdi
    r9 = t91;

    // 0x141b3013f: mov rcx, r9
    rcx = v4759;

    // 0x141b30142: shr rcx, 0x3c
    rcx = t92;

    // 0x141b30146: mov rbx, r9
    rbx = v4759;

    // 0x141b30149: shr rbx, 0x20
    rbx = t93;

    // 0x141b3014d: shr rbx, cl
    rbx = t94;

    // 0x141b30157: xor rbx, r9
    rbx = t95;

    // 0x141b3015a: imul rbx, rdi
    rbx = t96;

    // 0x141b3015e: xor rbx, rax
    rbx = t97;

    // 0x141b30168: mov rcx, rbx
    rcx = v4817;

    // 0x141b3016b: sub rcx, rsi
    rcx = t98;

    // 0x141b3016e: sub rcx, rdx
    rcx = v4837;

    // 0x141b3017b: add rax, rcx
    rax = t99;

    // 0x141b30194: mov rdi, r8
    rdi = v3841;

    // 0x141b3019e: mov r11, r13
    r11 = v3727;

    // 0x141b301a1: mov rcx, rdi
    rcx = v4895;

    // 0x141b301a8: mov r13, rdi
    r13 = v4895;

    // 0x141b301af: shr r13, cl
    r13 = v4912;

    // 0x141b301bf: mov r10, r8
    r10 = v3841;

    // 0x141b301c9: mov rcx, r10
    rcx = v4944;

    // 0x141b301d0: mov rdi, r10
    rdi = v4944;

    // 0x141b301f2: mov r10, r8
    r10 = v3841;

    // 0x141b301fc: mov rcx, r10
    rcx = v5006;

    // 0x141b30203: mov r11, r10
    r11 = v5006;

    // 0x141b3023e: mov r10, r8
    r10 = v3841;

    // 0x141b30248: mov rcx, r10
    rcx = v5089;

    // 0x141b3024f: mov r11, r10
    r11 = v5089;

    // 0x141b30281: add r11, rsi
    r11 = v4405;

    // 0x141b3028e: sub rdi, r11
    rdi = t100;

    // 0x141b302be: mov rcx, r8
    rcx = v5234;

    // 0x141b302c5: mov r10, r8
    r10 = v5234;

    // 0x141b302e0: mov rcx, r10
    rcx = v5274;

    // 0x141b302e3: sub rcx, rsi
    rcx = t101;

    // 0x141b302e6: sub rcx, rdx
    rcx = v5294;

    // 0x141b302e9: sub rcx, rax
    rcx = v5302;

    // 0x141b302ec: sub rcx, rdi
    rcx = v5310;

    // 0x141b302f9: add rax, rcx
    rax = t102;

    // 0x141b302fc: add r11, qword ptr [rbp - 0x70]
    r11 = t103;

    // 0x141b30300: add r11, rdi
    r11 = v5336;

    // 0x141b30303: mov rsi, rbx
    rsi = v5218;

    // 0x141b3031b: add r11, rcx
    r11 = t104;

    // 0x141b3031e: add r11, rax
    r11 = v5371;

    // 0x141b3032e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3897;

    // 0x141b30335: mov rax, r9
    rax = v5415;

    // 0x141b3033b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3869;

    // 0x141b3033f: sub rax, rcx
    rax = t105;

    // 0x141b30342: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4326;

    // 0x141b30346: or rdx, qword ptr [rbp - 0x68]
    rdx = v4124;

    // 0x141b30352: add rax, rcx
    rax = v5426;

    // 0x141b30355: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4713;

    // 0x141b30359: or rdx, qword ptr [rbp - 8]
    rdx = v4788;

    // 0x141b30367: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3826;

    // 0x141b3036b: imul rcx, rbx
    rcx = t106;

    // 0x141b3036f: sub rbx, rax
    rbx = t107;

    // 0x141b30376: mov r10, rdx
    r10 = v5470;

    // 0x141b3037d: sub rcx, rax
    rcx = t108;

    // 0x141b30380: sub rcx, rbx
    rcx = v5510;

    // 0x141b30383: add rbx, rax
    rbx = v5460;

    // 0x141b30386: mov rax, rsi
    rax = v5352;

    // 0x141b30389: or rax, r15
    rax = v5185;

    // 0x141b30390: mov r11, rax
    r11 = v5536;

    // 0x141b30397: add rbx, rcx
    rbx = v5526;

    // 0x141b3039a: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4262;

    // 0x141b303a5: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3843;

    // 0x141b303a9: mov r8, qword ptr [rbp - 0x50]
    r8 = v3828;

    // 0x141b303ad: sub r8, rdi
    r8 = t109;

    // 0x141b303d1: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2987;

    // 0x141b303eb: or r11, r10
    r11 = v5497;

    // 0x141b303f2: mov rcx, r11
    rcx = v5673;

    // 0x141b303f5: or rcx, rax
    rcx = v5660;

    // 0x141b303fc: mov rax, r8
    rax = v5581;

    // 0x141b303ff: imul rax, rcx
    rax = v5711;

    // 0x141b30403: add rax, rdi
    rax = t110;

    // 0x141b3040d: mov r15, qword ptr [rbp - 0x60]
    r15 = v3477;

    // 0x141b30411: or eax, r15d
    rax = t111;

    // 0x141b30414: lea r11d, [r9 + r15]
    r11 = t112;

    // 0x141b30418: mov rdx, r15
    rdx = v5738;

    // 0x141b3041b: mov edi, r11d
    rdi = t112;

    // 0x141b3042b: and edi, esi
    rdi = t113;

    // 0x141b30430: mov r8, r9
    r8 = v5415;

    // 0x141b3043d: mov rcx, rdx
    rcx = v5751;

    // 0x141b30440: mov r14, rdx
    r14 = v5751;

    // 0x141b30443: shr rcx, 0x1e
    rcx = t114;

    // 0x141b30447: lea r10d, [r8 + rcx]
    r10 = t115;

    // 0x141b3044b: or r8d, ecx
    r8 = t116;

    // 0x141b30452: seta dl
    rdx = t117;

    // 0x141b3045a: seta al
    rax = t118;

    // 0x141b3045d: add r10d, edx
    r10 = t119;

    // 0x141b30460: mov edi, r10d
    rdi = t119;

    // 0x141b30463: and edi, esi
    rdi = t120;

    // 0x141b30465: sub r10d, r8d
    r10 = t121;

    // 0x141b30468: sub r10d, eax
    r10 = t122;

    // 0x141b3046b: and esi, r10d
    rsi = t123;

    // 0x141b3046e: shl r10, 0x1e
    r10 = t124;

    // 0x141b30472: or r11, r10
    r11 = v5908;

    // 0x141b30475: mov r10, r14
    r10 = v5809;

    // 0x141b30478: shr r10, 0x3c
    r10 = t125;

    // 0x141b30483: or r14b, r10b
    r14 = t126;

    // 0x141b30497: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3163;

    // 0x141b3049e: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3692;

    // 0x141b304a9: add ecx, edx
    rcx = t127;

    // 0x141b304b1: sete cl
    rcx = t128;

    // 0x141b304b4: and dl, cl
    rdx = t129;

    // 0x141b304b6: or dl, byte ptr [rbp - 0x30]
    rdx = t130;

    // 0x141b304bb: mov r15, qword ptr [rbp - 0x78]
    r15 = v5379;

    // 0x141b304bf: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x141b304cf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5717;

    // 0x141b304d8: seta cl
    rcx = t131;

    // 0x141b304db: add r8d, eax
    r8 = t132;

    // 0x141b304de: neg r8d
    r8 = t133;

    // 0x141b304e8: sete sil
    rsi = t134;

    // 0x141b304ec: add r9b, r10b
    r9 = t126;

    // 0x141b304ef: add r9b, dl
    r9 = t135;

    // 0x141b304f2: and al, sil
    rax = t136;

    // 0x141b304f5: or al, cl
    rax = t137;

    // 0x141b304f7: add al, r14b
    rax = t138;

    // 0x141b304fa: sub r9b, al
    r9 = t139;

    // 0x141b30507: and rax, r11
    rax = t140;

    // 0x141b3050a: movzx ecx, r9b
    rcx = t141;

    // 0x141b3050e: shl rcx, 0x3c
    rcx = t142;

    // 0x141b30512: or rax, rcx
    rax = t143;

    // 0x141b30515: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5673;

    // 0x141b30519: or rcx, qword ptr [rbp - 0x18]
    rcx = v5602;

    // 0x141b3051d: mov r8, qword ptr [rbp - 0x58]
    r8 = v4326;

    // 0x141b30521: or rcx, r8
    rcx = v6159;

    // 0x141b30524: mov rdx, rcx
    rdx = v6168;

    // 0x141b30527: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3477;

    // 0x141b3052b: sub rcx, rax
    rcx = t144;

    // 0x141b3052e: imul rcx, rdx
    rcx = v6179;

    // 0x141b30532: add rcx, rax
    rcx = t145;

    // 0x141b30544: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x141b3054f: mov r11, qword ptr [rbp - 0x10]
    r11 = v5536;

    // 0x141b30557: add rcx, rdx
    rcx = v6212;

    // 0x141b30562: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3856;

    // 0x141b30569: sub rcx, rax
    rcx = t146;

    // 0x141b3056c: imul rcx, qword ptr [rbp - 0x28]
    rcx = v6245;

    // 0x141b30571: add rcx, rax
    rcx = t147;

    // 0x141b30586: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3091;

    // 0x141b30591: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3363;

    // 0x141b305a0: add rax, rcx
    rax = v6284;

    // 0x141b305b4: mov r10, qword ptr [rbp - 0x48]
    r10 = v5470;

    // 0x141b305bf: add rax, rdx
    rax = v6298;

    // 0x141b305c2: sub rcx, rdx
    rcx = v6326;

    // 0x141b305c9: add rcx, rax
    rcx = v6334;

    // 0x141b305de: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3882;

    // 0x141b305e5: imul rax, rcx
    rax = t148;

    // 0x141b305e9: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5631;

    // 0x141b305ed: sub rcx, rdx
    rcx = v6375;

    // 0x141b305f0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5660;

    // 0x141b305f4: or rsi, r10
    rsi = v6391;

    // 0x141b305f7: imul rsi, rcx
    rsi = v6383;

    // 0x141b305fb: sub rax, rdx
    rax = v6377;

    // 0x141b305fe: sub rax, rsi
    rax = t149;

    // 0x141b30605: add rax, rsi
    rax = v6400;

    // 0x141b30608: add rax, rdx
    rax = v6424;

    // 0x141b30624: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3813;

    // 0x141b30628: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4355;

    // 0x141b30635: mov rdx, rcx
    rdx = v6464;

    // 0x141b30649: add rcx, rdx
    rcx = v6480;

    // 0x141b3066a: add rdx, rax
    rdx = v6516;

    // 0x141b3067f: add rax, qword ptr [rbp - 0xc0]
    rax = t150;

    // 0x141b3068b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2826;

    // 0x141b30692: add rax, rdi
    rax = v6561;

    // 0x141b306aa: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5274;

    // 0x141b306b4: sub rdx, rcx
    rdx = v6587;

    // 0x141b306b7: mov r9, rdx
    r9 = v6595;

    // 0x141b306d2: add rax, rcx
    rax = v6619;

    // 0x141b306e2: add rcx, rdx
    rcx = v6637;

    // 0x141b306f7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v4124;

    // 0x141b30717: add rcx, rsi
    rcx = v6678;

    // 0x141b30725: sub rsi, rcx
    rsi = v6674;

    // 0x141b30732: add rdx, rsi
    rdx = v6708;

    // 0x141b30739: sub rsi, rdx
    rsi = v6700;

    // 0x141b3073c: mov r8, rsi
    r8 = v6722;

    // 0x141b30749: add rsi, r8
    rsi = v6732;

    // 0x141b30750: add rax, rdi
    rax = v6561;

    // 0x141b30753: add rax, rcx
    rax = v6746;

    // 0x141b30756: add rax, rdx
    rax = v6754;

    // 0x141b30759: add rax, rsi
    rax = v6762;

    // 0x141b30769: add rcx, r15
    rcx = t151;

    // 0x141b30773: pop rbp
    rbp = v2057;

    // 0x1403ef33e: mov rsp, r12
    rsp = v6018;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5560;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6042;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6191;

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
    r9 = v6257;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6354;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6432;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ef34e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t152;
    *(uint8_t*)0x7fff001fee4e = t153;
    *(uint8_t*)0x7fff001fee4d = t154;
    *(uint8_t*)0x7fff001fee4c = t155;
    *(uint8_t*)0x7fff001fee4b = t156;
    *(uint8_t*)0x7fff001fee4a = t157;
    *(uint8_t*)0x7fff001fee49 = t158;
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
    *(uint8_t*)0x7fff001fee77 = t159;
    *(uint8_t*)0x7fff001fee76 = t160;
    *(uint8_t*)0x7fff001fee75 = t161;
    *(uint8_t*)0x7fff001fee74 = t162;
    *(uint8_t*)0x7fff001fee73 = t163;
    *(uint8_t*)0x7fff001fee72 = t164;
    *(uint8_t*)0x7fff001fee71 = t165;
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
    *(uint8_t*)0x7fff001fee97 = t166;
    *(uint8_t*)0x7fff001fee96 = t167;
    *(uint8_t*)0x7fff001fee95 = t168;
    *(uint8_t*)0x7fff001fee94 = t169;
    *(uint8_t*)0x7fff001fee93 = t170;
    *(uint8_t*)0x7fff001fee92 = t171;
    *(uint8_t*)0x7fff001fee91 = t172;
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
    *(uint8_t*)0x7fff001feecf = t173;
    *(uint8_t*)0x7fff001feece = t174;
    *(uint8_t*)0x7fff001feecd = t175;
    *(uint8_t*)0x7fff001feecc = t176;
    *(uint8_t*)0x7fff001feecb = t177;
    *(uint8_t*)0x7fff001feeca = t178;
    *(uint8_t*)0x7fff001feec9 = t179;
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
    *(uint8_t*)0x7fff001fee27 = t180;
    *(uint8_t*)0x7fff001fee26 = t181;
    *(uint8_t*)0x7fff001fee25 = t182;
    *(uint8_t*)0x7fff001fee24 = t183;
    *(uint8_t*)0x7fff001fee23 = t184;
    *(uint8_t*)0x7fff001fee22 = t185;
    *(uint8_t*)0x7fff001fee21 = t186;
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
    *(uint8_t*)0x7fff001fef2f = t187;
    *(uint8_t*)0x7fff001fef2e = t188;
    *(uint8_t*)0x7fff001fef2d = t189;
    *(uint8_t*)0x7fff001fef2c = t190;
    *(uint8_t*)0x7fff001fef2b = t191;
    *(uint8_t*)0x7fff001fef2a = t192;
    *(uint8_t*)0x7fff001fef29 = t193;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t194;
    *(uint8_t*)0x7fff001fef3e = t195;
    *(uint8_t*)0x7fff001fef3d = t196;
    *(uint8_t*)0x7fff001fef3c = t197;
    *(uint8_t*)0x7fff001fef3b = t198;
    *(uint8_t*)0x7fff001fef3a = t199;
    *(uint8_t*)0x7fff001fef39 = t200;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t201;
    *(uint8_t*)0x7fff001fef46 = t202;
    *(uint8_t*)0x7fff001fef45 = t203;
    *(uint8_t*)0x7fff001fef44 = t204;
    *(uint8_t*)0x7fff001fef43 = t205;
    *(uint8_t*)0x7fff001fef42 = t206;
    *(uint8_t*)0x7fff001fef41 = t207;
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
    *(uint8_t*)0x7fff001fef67 = t208;
    *(uint8_t*)0x7fff001fef66 = t209;
    *(uint8_t*)0x7fff001fef65 = t210;
    *(uint8_t*)0x7fff001fef64 = t211;
    *(uint8_t*)0x7fff001fef63 = t212;
    *(uint8_t*)0x7fff001fef62 = t213;
    *(uint8_t*)0x7fff001fef61 = t214;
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
    *(uint8_t*)0x7fff001fef97 = t215;
    *(uint8_t*)0x7fff001fef96 = t216;
    *(uint8_t*)0x7fff001fef95 = t217;
    *(uint8_t*)0x7fff001fef94 = t218;
    *(uint8_t*)0x7fff001fef93 = t219;
    *(uint8_t*)0x7fff001fef92 = t220;
    *(uint8_t*)0x7fff001fef91 = t221;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t222;
    *(uint8_t*)0x7fff001fef9e = t223;
    *(uint8_t*)0x7fff001fef9d = t224;
    *(uint8_t*)0x7fff001fef9c = t225;
    *(uint8_t*)0x7fff001fef9b = t226;
    *(uint8_t*)0x7fff001fef9a = t227;
    *(uint8_t*)0x7fff001fef99 = t228;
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
    *(uint8_t*)0x7fff001fefb7 = t229;
    *(uint8_t*)0x7fff001fefb6 = t230;
    *(uint8_t*)0x7fff001fefb5 = t231;
    *(uint8_t*)0x7fff001fefb4 = t232;
    *(uint8_t*)0x7fff001fefb3 = t233;
    *(uint8_t*)0x7fff001fefb2 = t234;
    *(uint8_t*)0x7fff001fefb1 = t235;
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

    // 0x14048225e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141990b9e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141990baf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141b2fac8: push rbp
    *(uint8_t*)0x7fff001fee37 = t208;
    *(uint8_t*)0x7fff001fee36 = t209;
    *(uint8_t*)0x7fff001fee35 = t210;
    *(uint8_t*)0x7fff001fee34 = t211;
    *(uint8_t*)0x7fff001fee33 = t212;
    *(uint8_t*)0x7fff001fee32 = t213;
    *(uint8_t*)0x7fff001fee31 = t214;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b2fafc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7bed86e50fab2b4a;

    // 0x141b2fb1a: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd18422c1c36bb036;

    // 0x141b2fb2b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd18422c1c36bb035;

    // 0x141b2fb3a: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2824;

    // 0x141b2fb8f: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2826;

    // 0x141b2fb99: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v2987;

    // 0x141b2fbcb: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x141b2fbf9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3091;

    // 0x141b2fc20: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x6c;
    *(uint8_t*)0x7fff001fed46 = 0x48;
    *(uint8_t*)0x7fff001fed45 = 0x55;
    *(uint8_t*)0x7fff001fed44 = 0xe0;
    *(uint8_t*)0x7fff001fed43 = 0xcc;
    *(uint8_t*)0x7fff001fed42 = 0x28;
    *(uint8_t*)0x7fff001fed41 = 0xf1;
    *(uint64_t*)0x7fff001fed40 = v3163;

    // 0x141b2fc82: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b2fc8a: cmp rdi, r9
    *(bytes<0>*)<sym> = v3263;

    // 0x141b2fcb8: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x1;
    *(uint8_t*)0x7fff001fed56 = 0xbc;
    *(uint8_t*)0x7fff001fed55 = 0x30;
    *(uint8_t*)0x7fff001fed54 = 0x19;
    *(uint8_t*)0x7fff001fed53 = 0x6e;
    *(uint8_t*)0x7fff001fed52 = 0x38;
    *(uint8_t*)0x7fff001fed51 = 0xc9;
    *(uint64_t*)0x7fff001fed50 = v3363;

    // 0x141b2fd7b: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = t236;
    *(uint8_t*)0x7fff001fedd6 = t237;
    *(uint8_t*)0x7fff001fedd5 = t238;
    *(uint8_t*)0x7fff001fedd4 = t239;
    *(uint8_t*)0x7fff001fedd3 = t240;
    *(uint8_t*)0x7fff001fedd2 = t241;
    *(uint8_t*)0x7fff001fedd1 = t242;
    *(uint64_t*)0x7fff001fedd0 = v3477;

    // 0x141b2fdc2: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x1;
    *(uint8_t*)0x7fff001fed66 = 0xbc;
    *(uint8_t*)0x7fff001fed65 = 0x30;
    *(uint8_t*)0x7fff001fed64 = 0x19;
    *(uint8_t*)0x7fff001fed63 = 0x6e;
    *(uint8_t*)0x7fff001fed62 = 0x38;
    *(uint8_t*)0x7fff001fed61 = 0xc9;
    *(uint64_t*)0x7fff001fed60 = v3692;

    // 0x141b2fe0c: cmp r9, rcx
    *(bytes<0>*)<sym> = t243;

    // 0x141b2fe0f: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x141b2fe1a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xc3;
    *(uint8_t*)0x7fff001fedc6 = 0x2f;
    *(uint8_t*)0x7fff001fedc5 = 0x2a;
    *(uint8_t*)0x7fff001fedc4 = 0xfb;
    *(uint8_t*)0x7fff001fedc3 = 0xc3;
    *(uint8_t*)0x7fff001fedc2 = 0x75;
    *(uint8_t*)0x7fff001fedc1 = 0x33;
    *(uint64_t*)0x7fff001fedc0 = v3813;

    // 0x141b2fe28: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t244;
    *(uint8_t*)0x7fff001fede6 = t245;
    *(uint8_t*)0x7fff001fede5 = t246;
    *(uint8_t*)0x7fff001fede4 = t247;
    *(uint8_t*)0x7fff001fede3 = t248;
    *(uint8_t*)0x7fff001fede2 = t249;
    *(uint8_t*)0x7fff001fede1 = t250;
    *(uint64_t*)0x7fff001fede0 = v3828;

    // 0x141b2fe39: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t251;
    *(uint8_t*)0x7fff001fee06 = t252;
    *(uint8_t*)0x7fff001fee05 = t253;
    *(uint8_t*)0x7fff001fee04 = t254;
    *(uint8_t*)0x7fff001fee03 = t255;
    *(uint8_t*)0x7fff001fee02 = t256;
    *(uint8_t*)0x7fff001fee01 = t257;
    *(uint64_t*)0x7fff001fee00 = v3843;

    // 0x141b2fe45: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t258;
    *(uint8_t*)0x7fff001fed5e = t259;
    *(uint8_t*)0x7fff001fed5d = t260;
    *(uint8_t*)0x7fff001fed5c = t261;
    *(uint8_t*)0x7fff001fed5b = t262;
    *(uint8_t*)0x7fff001fed5a = t263;
    *(uint8_t*)0x7fff001fed59 = t264;
    *(uint64_t*)0x7fff001fed58 = v3856;

    // 0x141b2fe54: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t265;
    *(uint8_t*)0x7fff001fee0e = t266;
    *(uint8_t*)0x7fff001fee0d = t267;
    *(uint8_t*)0x7fff001fee0c = t268;
    *(uint8_t*)0x7fff001fee0b = t269;
    *(uint8_t*)0x7fff001fee0a = t270;
    *(uint8_t*)0x7fff001fee09 = t271;
    *(uint64_t*)0x7fff001fee08 = v3869;

    // 0x141b2fe60: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t272;
    *(uint8_t*)0x7fff001fed4e = t273;
    *(uint8_t*)0x7fff001fed4d = t274;
    *(uint8_t*)0x7fff001fed4c = t275;
    *(uint8_t*)0x7fff001fed4b = t276;
    *(uint8_t*)0x7fff001fed4a = t277;
    *(uint8_t*)0x7fff001fed49 = t278;
    *(uint64_t*)0x7fff001fed48 = v3882;

    // 0x141b2fe78: and edx, ebx
    *(bytes<0>*)<sym> = t279;

    // 0x141b2fee9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4024;

    // 0x141b2ff29: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4104;

    // 0x141b2ff32: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4124;

    // 0x141b2ff67: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3897;

    // 0x141b2ffa2: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0xed;
    *(uint8_t*)0x7fff001fed7e = 0xe;
    *(uint8_t*)0x7fff001fed7d = 0x24;
    *(uint8_t*)0x7fff001fed7c = 0x68;
    *(uint8_t*)0x7fff001fed7b = 0x66;
    *(uint8_t*)0x7fff001fed7a = 0x55;
    *(uint8_t*)0x7fff001fed79 = 0x77;
    *(uint64_t*)0x7fff001fed78 = v4262;

    // 0x141b2ffdb: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4326;

    // 0x141b2ffe9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x7;
    *(uint8_t*)0x7fff001fed6e = 0x65;
    *(uint8_t*)0x7fff001fed6d = 0x45;
    *(uint8_t*)0x7fff001fed6c = 0xd7;
    *(uint8_t*)0x7fff001fed6b = 0x6a;
    *(uint8_t*)0x7fff001fed6a = 0x12;
    *(uint8_t*)0x7fff001fed69 = 0xe9;
    *(uint64_t*)0x7fff001fed68 = v4355;

    // 0x141b300c1: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
    *(uint64_t*)0x7fff001fee20 = v3826;

    // 0x141b30116: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4713;

    // 0x141b30153: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v4788;

    // 0x141b30161: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = t287;
    *(uint8_t*)0x7fff001fed76 = t288;
    *(uint8_t*)0x7fff001fed75 = t289;
    *(uint8_t*)0x7fff001fed74 = t290;
    *(uint8_t*)0x7fff001fed73 = t291;
    *(uint8_t*)0x7fff001fed72 = t292;
    *(uint8_t*)0x7fff001fed71 = t293;
    *(uint64_t*)0x7fff001fed70 = v4817;

    // 0x141b3018e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x51b6a98282e0d1ac;

    // 0x141b30270: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x1e;
    *(uint8_t*)0x7fff001feda6 = 0xd8;
    *(uint8_t*)0x7fff001feda5 = 0xf9;
    *(uint8_t*)0x7fff001feda4 = 0x17;
    *(uint8_t*)0x7fff001feda3 = 0xa2;
    *(uint8_t*)0x7fff001feda2 = 0x6d;
    *(uint8_t*)0x7fff001feda1 = 0x52;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x141b30299: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5185;

    // 0x141b302d9: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x2a;
    *(uint8_t*)0x7fff001fed8e = 0x21;
    *(uint8_t*)0x7fff001fed8d = 0x3a;
    *(uint8_t*)0x7fff001fed8c = 0x6a;
    *(uint8_t*)0x7fff001fed8b = 0x87;
    *(uint8_t*)0x7fff001fed8a = 0x3f;
    *(uint8_t*)0x7fff001fed89 = 0x79;
    *(uint64_t*)0x7fff001fed88 = v5274;

    // 0x141b30306: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5218;

    // 0x141b30321: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t294;
    *(uint8_t*)0x7fff001fedbe = t295;
    *(uint8_t*)0x7fff001fedbd = t296;
    *(uint8_t*)0x7fff001fedbc = t297;
    *(uint8_t*)0x7fff001fedbb = t298;
    *(uint8_t*)0x7fff001fedba = t299;
    *(uint8_t*)0x7fff001fedb9 = t300;
    *(uint64_t*)0x7fff001fedb8 = v5379;

    // 0x141b3034a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5438;

    // 0x141b30379: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5470;

    // 0x141b30393: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5536;

    // 0x141b303bf: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5602;

    // 0x141b303d9: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5631;

    // 0x141b303e7: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5660;

    // 0x141b303ee: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5673;

    // 0x141b303f8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5693;

    // 0x141b30406: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t301;
    *(uint8_t*)0x7fff001fede6 = t302;
    *(uint8_t*)0x7fff001fede5 = t303;
    *(uint8_t*)0x7fff001fede4 = t304;
    *(uint8_t*)0x7fff001fede3 = t305;
    *(uint8_t*)0x7fff001fede2 = t306;
    *(uint8_t*)0x7fff001fede1 = t307;
    *(uint64_t*)0x7fff001fede0 = v5717;

    // 0x141b30411: or eax, r15d
    *(bytes<0>*)<sym> = t308;

    // 0x141b30414: lea r11d, [r9 + r15]
    *(bytes<0>*)<sym> = t308;

    // 0x141b3042b: and edi, esi
    *(bytes<0>*)<sym> = t309;

    // 0x141b30447: lea r10d, [r8 + rcx]
    *(bytes<0>*)<sym> = t310;

    // 0x141b3044b: or r8d, ecx
    *(bytes<0>*)<sym> = t310;

    // 0x141b30450: cmp eax, edi
    *(bytes<0>*)<sym> = t311;

    // 0x141b30457: cmp r11d, edi
    *(bytes<0>*)<sym> = t311;

    // 0x141b3045d: add r10d, edx
    *(bytes<0>*)<sym> = t312;

    // 0x141b30463: and edi, esi
    *(bytes<0>*)<sym> = t313;

    // 0x141b30465: sub r10d, r8d
    *(bytes<0>*)<sym> = t314;

    // 0x141b30468: sub r10d, eax
    *(bytes<0>*)<sym> = t315;

    // 0x141b3046b: and esi, r10d
    *(bytes<0>*)<sym> = t316;

    // 0x141b30486: cmp r15d, edi
    *(bytes<0>*)<sym> = t317;

    // 0x141b304a5: mov qword ptr [r12 + r15], r13
    *(uint8_t*)0x7fff001ff00f = 0x1;
    *(uint8_t*)0x7fff001ff00e = 0xbc;
    *(uint8_t*)0x7fff001ff00d = 0x30;
    *(uint8_t*)0x7fff001ff00c = 0x19;
    *(uint8_t*)0x7fff001ff00b = 0x6e;
    *(uint8_t*)0x7fff001ff00a = 0x38;
    *(uint8_t*)0x7fff001ff009 = 0xc9;
    *(uint64_t*)0x7fff001ff008 = v5963;

    // 0x141b304a9: add ecx, edx
    *(bytes<0>*)<sym> = t318;

    // 0x141b304ab: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t319;

    // 0x141b304b9: cmp esi, edi
    *(bytes<0>*)<sym> = t320;

    // 0x141b304c6: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t321;
    *(uint8_t*)0x7fff001fee46 = t322;
    *(uint8_t*)0x7fff001fee45 = t323;
    *(uint8_t*)0x7fff001fee44 = t324;
    *(uint8_t*)0x7fff001fee43 = t325;
    *(uint8_t*)0x7fff001fee42 = t326;
    *(uint8_t*)0x7fff001fee41 = t327;
    *(uint64_t*)0x7fff001fee40 = v6016;

    // 0x141b304ca: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
    *(uint64_t*)0x7fff001fee48 = v5560;

    // 0x141b304d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
    *(uint64_t*)0x7fff001fee70 = v6042;

    // 0x141b304db: add r8d, eax
    *(bytes<0>*)<sym> = t342;

    // 0x141b304de: neg r8d
    *(bytes<0>*)<sym> = t343;

    // 0x141b304e1: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t344;

    // 0x141b3050a: movzx ecx, r9b
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x141b30535: mov qword ptr [r12 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t347;
    *(uint8_t*)0x7fff001fee96 = t348;
    *(uint8_t*)0x7fff001fee95 = t349;
    *(uint8_t*)0x7fff001fee94 = t350;
    *(uint8_t*)0x7fff001fee93 = t351;
    *(uint8_t*)0x7fff001fee92 = t352;
    *(uint8_t*)0x7fff001fee91 = t353;
    *(uint64_t*)0x7fff001fee90 = v6191;

    // 0x141b3055a: mov qword ptr [r12 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6224;

    // 0x141b30574: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t354;
    *(uint8_t*)0x7fff001fef2e = t355;
    *(uint8_t*)0x7fff001fef2d = t356;
    *(uint8_t*)0x7fff001fef2c = t357;
    *(uint8_t*)0x7fff001fef2b = t358;
    *(uint8_t*)0x7fff001fef2a = t359;
    *(uint8_t*)0x7fff001fef29 = t360;
    *(uint64_t*)0x7fff001fef28 = v6257;

    // 0x141b305cc: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x1;
    *(uint8_t*)0x7fff001fef36 = 0xbc;
    *(uint8_t*)0x7fff001fef35 = 0x30;
    *(uint8_t*)0x7fff001fef34 = 0x19;
    *(uint8_t*)0x7fff001fef33 = 0x6e;
    *(uint8_t*)0x7fff001fef32 = 0x38;
    *(uint8_t*)0x7fff001fef31 = 0xc9;
    *(uint64_t*)0x7fff001fef30 = v6354;

    // 0x141b3060b: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t361;
    *(uint8_t*)0x7fff001fefb6 = t362;
    *(uint8_t*)0x7fff001fefb5 = t363;
    *(uint8_t*)0x7fff001fefb4 = t364;
    *(uint8_t*)0x7fff001fefb3 = t365;
    *(uint8_t*)0x7fff001fefb2 = t366;
    *(uint8_t*)0x7fff001fefb1 = t367;
    *(uint64_t*)0x7fff001fefb0 = v6432;

    // 0x141b3066d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xbf;
    *(uint8_t*)0x7fff001fefde = 0x99;
    *(uint8_t*)0x7fff001fefdd = 0x28;
    *(uint8_t*)0x7fff001fefdc = 0x86;
    *(uint8_t*)0x7fff001fefdb = 0x2c;
    *(uint8_t*)0x7fff001fefda = 0x77;
    *(uint8_t*)0x7fff001fefd9 = 0x64;
    *(uint64_t*)0x7fff001fefd8 = v6528;

    // 0x141b306e5: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x3e;
    *(uint8_t*)0x7fff001fefe1 = 0x49;
    *(uint64_t*)0x7fff001fefe0 = v6645;

    // 0x1403ef341: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x1403ef346;

    // 0x1403ef34e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x1403ef352;

    // 0x1bc30196e38e1bb: add byte ptr [rax], al
    *(uint8_t*)0x1bc30196e38c937 = 0x65;
```
