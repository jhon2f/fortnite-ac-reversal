# Devirtualized pseudocode — chain driver_14045ce3d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045ce3d` |
| seed | `0xad4e54ca2332d1b4` |
| insns_emulated | `4000` |
| expected_insns | `743` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760f2d6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 709 |
| raw mem_writes | 7377 |
| stmts after lifting | 8086 |
| constant-only writes before fold | 7358 |
| constant-only writes after fold  | 7358 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 6804 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760f2d8
```

## CSE common sub-expressions

```
    t1 = (v3674 ^ v3672)
    t2 = (v3676 * v3672)
    t3 = (v3687 >> 0x3c)
    t4 = (v3696 >> 0x20)
    t5 = (v3698 >> (zext<64>(extract<7:0>(v3689)) & 0x3f))
    t6 = (v3714 ^ v3712)
    t7 = (v3716 * v3712)
    t8 = (v3727 >> 0x3c)
    t9 = (v3736 >> 0x20)
   t10 = (v3738 >> (zext<64>(extract<7:0>(v3729)) & 0x3f))
   t11 = (v3705 ^ v3683)
   t12 = (v3752 * v3672)
   t13 = (v3745 ^ v3723)
   t14 = (v3763 * v3712)
   t15 = (v3759 ^ v3770)
   t16 = (v3781 + v3774)
   t17 = (v3793 ^ v3791)
   t18 = (v3795 * v3791)
   t19 = (v3806 >> 0x3c)
   t20 = (v3815 >> 0x20)
   t21 = (v3817 >> (zext<64>(extract<7:0>(v3808)) & 0x3f))
   t22 = (v3824 ^ v3802)
   t23 = (v3831 * v3791)
   t24 = (v3838 ^ v3770)
   t25 = (v3849 ^ v3842)
   t26 = (v3860 ^ v3858)
   t27 = (v3862 * v3858)
   t28 = (v3873 >> 0x3c)
   t29 = (v3882 >> 0x20)
   t30 = (v3884 >> (zext<64>(extract<7:0>(v3875)) & 0x3f))
   t31 = (v3891 ^ v3869)
   t32 = (v3898 * v3858)
   t33 = (v3905 ^ v3770)
   t34 = (v3916 ^ v3909)
   t35 = (v3918 | v3851)
   t36 = concat(0x0, ((v3949 == 1) ? 0x1 : 0x0))
   t37 = (v3670 ^ v4086)
   t38 = (v4088 * v4086)
   t39 = (v4099 >> 0x3c)
   t40 = (v4108 >> 0x20)
   t41 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t42 = (v4117 ^ v4095)
   t43 = (v4137 * v4086)
   t44 = (v4144 ^ v3770)
   t45 = concat(0x0, ((v4170 == 1) ? 0x1 : 0x0))
   t46 = (v4178 ^ v4176)
   t47 = (v4180 * v4176)
   t48 = (v4191 >> 0x3c)
   t49 = (v4200 >> 0x20)
   t50 = (v4202 >> (zext<64>(extract<7:0>(v4193)) & 0x3f))
   t51 = zext<?>(v4216)
   t52 = (v4209 ^ v4187)
   t53 = (v4237 * v4176)
   t54 = (v4250 ^ v4248)
   t55 = (v4252 * v4248)
   t56 = (v4263 >> 0x3c)
   t57 = (v4272 >> 0x20)
   t58 = (v4274 >> (zext<64>(extract<7:0>(v4265)) & 0x3f))
   t59 = (v4281 ^ v4259)
   t60 = (v4288 * v4248)
   t61 = (v4244 ^ v4295)
   t62 = (v4306 ^ v4299)
   t63 = (v4330 ^ v4328)
   t64 = (v4332 * v4328)
   t65 = (v4343 >> 0x3c)
   t66 = (v4352 >> 0x20)
   t67 = (v4354 >> (zext<64>(extract<7:0>(v4345)) & 0x3f))
   t68 = (v4361 ^ v4339)
   t69 = (v4368 * v4328)
   t70 = (v4375 ^ v4295)
   t71 = (v4388 ^ v4386)
   t72 = (v4390 * v4386)
   t73 = (v4401 >> 0x3c)
   t74 = (v4410 >> 0x20)
   t75 = (v4412 >> (zext<64>(extract<7:0>(v4403)) & 0x3f))
   t76 = (v4426 ^ v4379)
   t77 = (v4419 ^ v4397)
   t78 = (v4448 * v4386)
   t79 = (v4455 ^ v4295)
   t80 = (v4466 ^ v4459)
   t81 = (v3783 * v4224)
   t82 = (v4516 - v4488)
   t83 = (v4530 | v4315)
   t84 = (v4532 | v4475)
   t85 = concat(0x0, ((v4551 == 1) ? 0x1 : 0x0))
   t86 = (v3992 ^ v4555)
   t87 = (v4557 * v4555)
   t88 = (v4568 >> 0x3c)
   t89 = (v4577 >> 0x20)
   t90 = (v4579 >> (zext<64>(extract<7:0>(v4570)) & 0x3f))
   t91 = (v4586 ^ v4564)
   t92 = (v4600 * v4555)
   t93 = (v4607 ^ v4295)
   t94 = (v4611 - v4618)
   t95 = (v4634 + v4626)
   t96 = (v4888 - v4669)
   t97 = (v5057 - v4669)
   t98 = (v5080 + v5072)
   t99 = (v5092 ^ v5090)
  t100 = (v5094 * v5090)
  t101 = (v5105 >> 0x3c)
  t102 = (v5114 >> 0x20)
  t103 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
  t104 = (v5132 ^ v5130)
  t105 = (v5134 * v5130)
  t106 = (v5145 >> 0x3c)
  t107 = (v5154 >> 0x20)
  t108 = (v5156 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
  t109 = (v5123 ^ v5101)
  t110 = (v5170 * v5090)
  t111 = (v5163 ^ v5141)
  t112 = (v5181 * v5130)
  t113 = (v5188 ^ v5177)
  t114 = (v5199 ^ v5192)
  t115 = (v5221 ^ v5208)
  t116 = (v5223 * v5208)
  t117 = (v5234 >> 0x3c)
  t118 = (v5243 >> 0x20)
  t119 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
  t120 = (v5252 ^ v5230)
  t121 = (v5259 * v5208)
  t122 = (v5266 ^ v5177)
  t123 = (v5277 ^ v5270)
  t124 = (v5288 ^ v5286)
  t125 = (v5290 * v5286)
  t126 = (v5301 >> 0x3c)
  t127 = (v5310 >> 0x20)
  t128 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
  t129 = (v5279 | v5201)
  t130 = (v5319 ^ v5297)
  t131 = (v5333 * v5286)
  t132 = (v5340 ^ v5177)
  t133 = (v5366 ^ v5344)
  t134 = concat(0x0, ((v5380 == 1) ? 0x1 : 0x0))
  t135 = (v5375 | v5326)
  t136 = concat(0x0, ((v5396 == 0) ? 0x1 : 0x0))
  t137 = (v5428 - v5420)
  t138 = (v5450 - v5442)
  t139 = (v4669 + v3951)
  t140 = (v5492 + v5484)
  t141 = (v5684 - v5677)
  t142 = (v5694 + v5686)
  t143 = concat(0x0, ((v5716 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5720)
  t145 = (v5730 | v5721)
  t146 = (v5696 * v5748)
  t147 = (v5757 + v5765)
  t148 = (v5884 | v4308)
  t149 = (v5897 & v5899)
  t150 = (v5908 - v5901)
  t151 = (v5910 * v5748)
  t152 = (v5918 + v5901)
  t153 = (v5930 - v5932)
  t154 = (v5886 | v4428)
  t155 = concat(0x95376691a760d9, ((v5956 == 0) ? 0x1 : 0x0))
  t156 = concat(0x95376691a760d9, (((v5956 == 0) ? 0x1 : 0x0) | 0x1))
  t157 = concat(0x95376691a760d9, ((((v5956 == 0) ? 0x1 : 0x0) | 0x1) & 0x95))
  t158 = zext<?>(v6045)
  t159 = (v6048 * v5934)
  t160 = (v6055 + v5932)
  t161 = (v5899 - v5901)
  t162 = (v6078 * v5748)
  t163 = (v6086 + v5901)
  t164 = concat(extract<63:8>(v6046), 0x0)
  t165 = concat(extract<63:8>(v6111), 0x0)
  t166 = (v6109 - v6115)
  t167 = (v6146 - v6115)
  t168 = (v6261 * v6263)
  t169 = (v6269 * v6263)
  t170 = (v6275 + v6271)
  t171 = (v6297 + v6289)
  t172 = (v6319 + v6311)
  t173 = (v6341 + v6333)
  t174 = (v6363 + v6355)
  t175 = (v6265 + v3618)
  t176 = (v6425 + v6417)
  t177 = (v6427 + v5510)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v3964)
  t263 = extract<55:48>(v3964)
  t264 = extract<47:40>(v3964)
  t265 = extract<39:32>(v3964)
  t266 = extract<31:24>(v3964)
  t267 = extract<23:16>(v3964)
  t268 = extract<15:8>(v3964)
  t269 = extract<63:56>(v3977)
  t270 = extract<55:48>(v3977)
  t271 = extract<47:40>(v3977)
  t272 = extract<39:32>(v3977)
  t273 = extract<31:24>(v3977)
  t274 = extract<23:16>(v3977)
  t275 = extract<15:8>(v3977)
  t276 = extract<63:56>(v3994)
  t277 = extract<55:48>(v3994)
  t278 = extract<47:40>(v3994)
  t279 = extract<39:32>(v3994)
  t280 = extract<31:24>(v3994)
  t281 = extract<23:16>(v3994)
  t282 = extract<15:8>(v3994)
  t283 = extract<63:56>(v4007)
  t284 = extract<55:48>(v4007)
  t285 = extract<47:40>(v4007)
  t286 = extract<39:32>(v4007)
  t287 = extract<31:24>(v4007)
  t288 = extract<23:16>(v4007)
  t289 = extract<15:8>(v4007)
  t290 = extract<63:56>(v4020)
  t291 = extract<55:48>(v4020)
  t292 = extract<47:40>(v4020)
  t293 = extract<39:32>(v4020)
  t294 = extract<31:24>(v4020)
  t295 = extract<23:16>(v4020)
  t296 = extract<15:8>(v4020)
  t297 = extract<63:56>(v4033)
  t298 = extract<55:48>(v4033)
  t299 = extract<47:40>(v4033)
  t300 = extract<39:32>(v4033)
  t301 = extract<31:24>(v4033)
  t302 = extract<23:16>(v4033)
  t303 = extract<15:8>(v4033)
  t304 = (v4148 - v4155)
  t305 = (extract<31:0>(v4174) & extract<31:0>(v4084))
  t306 = extract<63:56>(v4217)
  t307 = extract<55:48>(v4217)
  t308 = extract<47:40>(v4217)
  t309 = extract<39:32>(v4217)
  t310 = extract<31:24>(v4216)
  t311 = extract<23:16>(v4216)
  t312 = extract<15:8>(v4216)
  t313 = extract<63:56>(v4308)
  t314 = extract<55:48>(v4308)
  t315 = extract<47:40>(v4308)
  t316 = extract<39:32>(v4308)
  t317 = extract<31:24>(v4308)
  t318 = extract<23:16>(v4308)
  t319 = extract<15:8>(v4308)
  t320 = extract<63:56>(v4428)
  t321 = extract<55:48>(v4428)
  t322 = extract<47:40>(v4428)
  t323 = extract<39:32>(v4428)
  t324 = extract<31:24>(v4428)
  t325 = extract<23:16>(v4428)
  t326 = extract<15:8>(v4428)
  t327 = extract<63:56>(v4468)
  t328 = extract<55:48>(v4468)
  t329 = extract<47:40>(v4468)
  t330 = extract<39:32>(v4468)
  t331 = extract<31:24>(v4468)
  t332 = extract<23:16>(v4468)
  t333 = extract<15:8>(v4468)
  t334 = extract<63:56>(v3990)
  t335 = extract<55:48>(v3990)
  t336 = extract<47:40>(v3990)
  t337 = extract<39:32>(v3990)
  t338 = extract<31:24>(v3990)
  t339 = extract<23:16>(v3990)
  t340 = extract<15:8>(v3990)
  t341 = extract<63:56>(v5510)
  t342 = extract<55:48>(v5510)
  t343 = extract<47:40>(v5510)
  t344 = extract<39:32>(v5510)
  t345 = extract<31:24>(v5510)
  t346 = extract<23:16>(v5510)
  t347 = extract<15:8>(v5510)
  t348 = (extract<31:0>(v5382) & extract<31:0>(v5718))
  t349 = extract<63:56>(v5748)
  t350 = extract<55:48>(v5748)
  t351 = extract<47:40>(v5748)
  t352 = extract<39:32>(v5748)
  t353 = extract<31:24>(v5748)
  t354 = extract<23:16>(v5748)
  t355 = extract<15:8>(v5748)
  t356 = extract<63:56>(v5960)
  t357 = extract<55:48>(v5960)
  t358 = extract<47:40>(v5960)
  t359 = extract<39:32>(v5960)
  t360 = extract<31:24>(v5960)
  t361 = extract<23:16>(v5960)
  t362 = extract<15:8>(v5960)
  t363 = extract<63:56>(v5780)
  t364 = extract<55:48>(v5780)
  t365 = extract<47:40>(v5780)
  t366 = extract<39:32>(v5780)
  t367 = extract<31:24>(v5780)
  t368 = extract<23:16>(v5780)
  t369 = extract<15:8>(v5780)
  t370 = extract<63:56>(v5922)
  t371 = extract<55:48>(v5922)
  t372 = extract<47:40>(v5922)
  t373 = extract<39:32>(v5922)
  t374 = extract<31:24>(v5922)
  t375 = extract<23:16>(v5922)
  t376 = extract<15:8>(v5922)
  t377 = ((((v5956 == 0) ? 0x1 : 0x0) | 0x1) & 0x95)
  t378 = zext<?>(v6044)
  t379 = extract<63:56>(v6059)
  t380 = extract<55:48>(v6059)
  t381 = extract<47:40>(v6059)
  t382 = extract<39:32>(v6059)
  t383 = extract<31:24>(v6059)
  t384 = extract<23:16>(v6059)
  t385 = extract<15:8>(v6059)
  t386 = extract<63:56>(v6090)
  t387 = extract<55:48>(v6090)
  t388 = extract<47:40>(v6090)
  t389 = extract<39:32>(v6090)
  t390 = extract<31:24>(v6090)
  t391 = extract<23:16>(v6090)
  t392 = extract<15:8>(v6090)
  t393 = extract<63:56>(v6111)
  t394 = extract<55:48>(v6111)
  t395 = extract<47:40>(v6111)
  t396 = extract<39:32>(v6111)
  t397 = extract<31:24>(v6111)
  t398 = extract<23:16>(v6111)
  t399 = extract<15:8>(v6111)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ef7a7a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14199890a: mov rbp, rsp
    rbp = v2783;

    // 0x141998914: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x14199891c: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x141998959: mov r8, rdi
    r8 = v2860;

    // 0x141998963: mov rdi, rdx
    rdi = v2805;

    // 0x141998969: mov rax, rcx
    rax = v2868;

    // 0x141998987: add r9, rdx
    r9 = v2911;

    // 0x14199899b: mov rax, rcx
    rax = v2868;

    // 0x1419989b5: add r14, rdx
    r14 = v2971;

    // 0x141998a05: mov r9, rdx
    r9 = v3076;

    // 0x141998a3a: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141998a53: add rcx, rsi
    rcx = v3165;

    // 0x141998a56: sub rcx, rax
    rcx = v3173;

    // 0x141998a69: add r10, rax
    r10 = v3199;

    // 0x141998a70: add r10, rdx
    r10 = v3207;

    // 0x141998a78: mov rcx, r12
    rcx = v3139;

    // 0x141998a7e: mov r15, r12
    r15 = v3139;

    // 0x141998a96: mov rcx, r8
    rcx = v3258;

    // 0x141998aa4: mov rdi, rbx
    rdi = v3271;

    // 0x141998aab: add rdi, r11
    rdi = v3254;

    // 0x141998aae: mov r13, rdi
    r13 = v3284;

    // 0x141998ab1: add rdi, rcx
    rdi = v3264;

    // 0x141998ace: mov rax, rdi
    rax = v3294;

    // 0x141998ad4: mov rsi, rdi
    rsi = v3294;

    // 0x141998ad7: add rdi, rdx
    rdi = v3318;

    // 0x141998ada: add rax, rax
    rax = v3322;

    // 0x141998add: mov r9, rdi
    r9 = v3331;

    // 0x141998ae0: sub rdi, rax
    rdi = v3331;

    // 0x141998b2d: mov r8, rcx
    r8 = v3311;

    // 0x141998b78: mov r12, qword ptr [rbp - 0x38]
    r12 = v2807;

    // 0x141998b7f: mov r13, qword ptr [rbp - 0x50]
    r13 = v2673;

    // 0x141998b83: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x141998b97: mov r15, r8
    r15 = v3598;

    // 0x141998bab: mov rdx, qword ptr [r13 + 0x158]
    rdx = v2059;

    // 0x141998bbc: mov r9, rdx
    r9 = v3670;

    // 0x141998bbf: xor r9, r8
    r9 = t1;

    // 0x141998bc2: imul r9, r8
    r9 = t2;

    // 0x141998bc6: mov rcx, r9
    rcx = v3683;

    // 0x141998bc9: shr rcx, 0x3c
    rcx = t3;

    // 0x141998bcd: mov rsi, r9
    rsi = v3683;

    // 0x141998bd0: shr rsi, 0x20
    rsi = t4;

    // 0x141998bd4: shr rsi, cl
    rsi = t5;

    // 0x141998be1: mov rbx, rdx
    rbx = v3670;

    // 0x141998be4: xor rbx, r11
    rbx = t6;

    // 0x141998be7: imul rbx, r11
    rbx = t7;

    // 0x141998beb: mov rcx, rbx
    rcx = v3723;

    // 0x141998bee: shr rcx, 0x3c
    rcx = t8;

    // 0x141998bf2: mov rax, rbx
    rax = v3723;

    // 0x141998bf5: shr rax, 0x20
    rax = t9;

    // 0x141998bf9: shr rax, cl
    rax = t10;

    // 0x141998bfc: xor rsi, r9
    rsi = t11;

    // 0x141998bff: imul rsi, r8
    rsi = t12;

    // 0x141998c03: xor rax, rbx
    rax = t13;

    // 0x141998c06: imul rax, r11
    rax = t14;

    // 0x141998c0a: xor rsi, rax
    rsi = t15;

    // 0x141998c17: add r8, rsi
    r8 = t16;

    // 0x141998c24: mov r9, rdx
    r9 = v3670;

    // 0x141998c27: xor r9, rsi
    r9 = t17;

    // 0x141998c2a: imul r9, rsi
    r9 = t18;

    // 0x141998c2e: mov rcx, r9
    rcx = v3802;

    // 0x141998c31: shr rcx, 0x3c
    rcx = t19;

    // 0x141998c35: mov r11, r9
    r11 = v3802;

    // 0x141998c38: shr r11, 0x20
    r11 = t20;

    // 0x141998c3c: shr r11, cl
    r11 = t21;

    // 0x141998c3f: xor r11, r9
    r11 = t22;

    // 0x141998c42: imul r11, rsi
    r11 = t23;

    // 0x141998c46: xor r11, rax
    r11 = t24;

    // 0x141998c53: xor rsi, r11
    rsi = t25;

    // 0x141998c60: mov r11, rdx
    r11 = v3670;

    // 0x141998c63: xor r11, r9
    r11 = t26;

    // 0x141998c66: imul r11, r9
    r11 = t27;

    // 0x141998c6a: mov rcx, r11
    rcx = v3869;

    // 0x141998c6d: shr rcx, 0x3c
    rcx = t28;

    // 0x141998c71: mov rbx, r11
    rbx = v3869;

    // 0x141998c74: shr rbx, 0x20
    rbx = t29;

    // 0x141998c78: shr rbx, cl
    rbx = t30;

    // 0x141998c7b: xor rbx, r11
    rbx = t31;

    // 0x141998c7e: imul rbx, r9
    rbx = t32;

    // 0x141998c82: xor rbx, rax
    rbx = t33;

    // 0x141998c8f: xor rcx, rbx
    rcx = t34;

    // 0x141998c97: add rdi, r15
    rdi = v3647;

    // 0x141998c9c: or rcx, rsi
    rcx = t35;

    // 0x141998c9f: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x141998ca7: mov rsi, qword ptr [r13 + 8]
    rsi = v2048;

    // 0x141998caf: mov rsi, qword ptr [r13 + 0x30]
    rsi = v2050;

    // 0x141998cba: mov r15, qword ptr [r13 + 0x50]
    r15 = v2054;

    // 0x141998cbe: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x141998cc5: mov r11, qword ptr [r13 + 0xe8]
    r11 = v2051;

    // 0x141998cd3: mov r11, qword ptr [r13 + 0x100]
    r11 = v2055;

    // 0x141998ce1: mov r11, qword ptr [r13 + 0x150]
    r11 = v2403;

    // 0x141998cef: mov r11, qword ptr [r13 + 0x170]
    r11 = v2049;

    // 0x141998cfd: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x141998d15: mov r11, qword ptr [rbp - 0x30]
    r11 = v2919;

    // 0x141998d35: sete bl
    rbx = t36;

    // 0x141998d42: xor rdx, r11
    rdx = t37;

    // 0x141998d45: imul rdx, r11
    rdx = t38;

    // 0x141998d49: mov rcx, rdx
    rcx = v4095;

    // 0x141998d4c: shr rcx, 0x3c
    rcx = t39;

    // 0x141998d50: mov r14, rdx
    r14 = v4095;

    // 0x141998d53: shr r14, 0x20
    r14 = t40;

    // 0x141998d57: shr r14, cl
    r14 = t41;

    // 0x141998d68: xor r14, rdx
    r14 = t42;

    // 0x141998d6b: imul r14, r11
    r14 = t43;

    // 0x141998d6f: xor r14, rax
    r14 = t44;

    // 0x141998d81: sete cl
    rcx = t45;

    // 0x141998d84: mov r10, rcx
    r10 = v4172;

    // 0x141998d91: mov rdi, rsi
    rdi = v3992;

    // 0x141998d94: xor rdi, rax
    rdi = t46;

    // 0x141998d97: imul rdi, rax
    rdi = t47;

    // 0x141998d9b: mov rcx, rdi
    rcx = v4187;

    // 0x141998d9e: shr rcx, 0x3c
    rcx = t48;

    // 0x141998da2: mov rdx, rdi
    rdx = v4187;

    // 0x141998da5: shr rdx, 0x20
    rdx = t49;

    // 0x141998da9: shr rdx, cl
    rdx = t50;

    // 0x141998dac: and r10d, ebx
    r10 = t51;

    // 0x141998daf: mov rbx, r10
    rbx = v4217;

    // 0x141998db9: xor rdx, rdi
    rdx = t52;

    // 0x141998dbc: imul rdx, rax
    rdx = t53;

    // 0x141998dca: mov r10, rsi
    r10 = v3992;

    // 0x141998dcd: xor r10, rdi
    r10 = t54;

    // 0x141998dd0: imul r10, rdi
    r10 = t55;

    // 0x141998dd4: mov rcx, r10
    rcx = v4259;

    // 0x141998dd7: shr rcx, 0x3c
    rcx = t56;

    // 0x141998ddb: mov rax, r10
    rax = v4259;

    // 0x141998dde: shr rax, 0x20
    rax = t57;

    // 0x141998de2: shr rax, cl
    rax = t58;

    // 0x141998de5: xor rax, r10
    rax = t59;

    // 0x141998de8: imul rax, rdi
    rax = t60;

    // 0x141998dec: xor rdx, rax
    rdx = t61;

    // 0x141998df9: xor rcx, rdx
    rcx = t62;

    // 0x141998dfc: mov r14, rcx
    r14 = v4308;

    // 0x141998e10: mov r10, rsi
    r10 = v3992;

    // 0x141998e13: xor r10, rdi
    r10 = t63;

    // 0x141998e16: imul r10, rdi
    r10 = t64;

    // 0x141998e1a: mov rcx, r10
    rcx = v4339;

    // 0x141998e1d: shr rcx, 0x3c
    rcx = t65;

    // 0x141998e21: mov rdx, r10
    rdx = v4339;

    // 0x141998e24: shr rdx, 0x20
    rdx = t66;

    // 0x141998e28: shr rdx, cl
    rdx = t67;

    // 0x141998e2b: xor rdx, r10
    rdx = t68;

    // 0x141998e2e: imul rdx, rdi
    rdx = t69;

    // 0x141998e32: xor rdx, rax
    rdx = t70;

    // 0x141998e3f: mov r10, rsi
    r10 = v3992;

    // 0x141998e42: xor r10, rdi
    r10 = t71;

    // 0x141998e45: imul r10, rdi
    r10 = t72;

    // 0x141998e49: mov rcx, r10
    rcx = v4397;

    // 0x141998e4c: shr rcx, 0x3c
    rcx = t73;

    // 0x141998e50: mov r11, r10
    r11 = v4397;

    // 0x141998e53: shr r11, 0x20
    r11 = t74;

    // 0x141998e57: shr r11, cl
    r11 = t75;

    // 0x141998e64: xor rcx, rdx
    rcx = t76;

    // 0x141998e67: mov rdx, rcx
    rdx = v4428;

    // 0x141998e71: xor r11, r10
    r11 = t77;

    // 0x141998e74: imul r11, rdi
    r11 = t78;

    // 0x141998e78: xor r11, rax
    r11 = t79;

    // 0x141998e85: xor rcx, r11
    rcx = t80;

    // 0x141998e88: mov r10, rcx
    r10 = v4468;

    // 0x141998e92: imul r8, rbx
    r8 = t81;

    // 0x141998e96: mov r11, r12
    r11 = v3607;

    // 0x141998e9c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2862;

    // 0x141998eb3: sub rdi, r8
    rdi = t82;

    // 0x141998eba: mov rcx, rdx
    rcx = v4435;

    // 0x141998ebd: or rcx, r14
    rcx = t83;

    // 0x141998ec3: or rcx, r10
    rcx = t84;

    // 0x141998ec6: sete r14b
    r14 = t85;

    // 0x141998ed4: xor rsi, rdx
    rsi = t86;

    // 0x141998ed7: imul rsi, rdx
    rsi = t87;

    // 0x141998edb: mov rcx, rsi
    rcx = v4564;

    // 0x141998ede: shr rcx, 0x3c
    rcx = t88;

    // 0x141998ee2: mov r10, rsi
    r10 = v4564;

    // 0x141998ee5: shr r10, 0x20
    r10 = t89;

    // 0x141998ee9: shr r10, cl
    r10 = t90;

    // 0x141998eef: xor r10, rsi
    r10 = t91;

    // 0x141998ef2: imul r10, rdx
    r10 = t92;

    // 0x141998ef6: xor r10, rax
    r10 = t93;

    // 0x141998ef9: add rdi, r8
    rdi = v4488;

    // 0x141998efc: sub r10, rdi
    r10 = t94;

    // 0x141998f09: add rax, r10
    rax = t95;

    // 0x141998f1f: mov r9, r12
    r9 = v3607;

    // 0x141998f25: add rax, rdi
    rax = v4618;

    // 0x141998f32: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3139;

    // 0x141998f36: mov rdi, rbx
    rdi = v4679;

    // 0x141998f39: xor rdi, r8
    rdi = v4677;

    // 0x141998f40: mov rcx, rdi
    rcx = v4690;

    // 0x141998f47: mov rsi, rdi
    rsi = v4690;

    // 0x141998f5e: mov r11, rbx
    r11 = v4679;

    // 0x141998f61: xor r11, r10
    r11 = v4726;

    // 0x141998f68: mov rcx, r11
    rcx = v4737;

    // 0x141998f6f: mov rdi, r11
    rdi = v4737;

    // 0x141998f91: mov r10, rbx
    r10 = v4679;

    // 0x141998f94: mov r12, rbx
    r12 = v4679;

    // 0x141998f97: xor r10, r8
    r10 = v4788;

    // 0x141998f9e: mov rcx, r10
    rcx = v4801;

    // 0x141998fa5: mov r11, r10
    r11 = v4801;

    // 0x141998fac: shr r11, cl
    r11 = v4816;

    // 0x141998fea: sub rsi, rax
    rsi = t96;

    // 0x141999001: mov r10, r12
    r10 = v4792;

    // 0x141999004: xor r10, r8
    r10 = v4911;

    // 0x14199900b: mov rcx, r10
    rcx = v4922;

    // 0x141999012: mov r11, r10
    r11 = v4922;

    // 0x14199903c: mov r10, r8
    r10 = v4993;

    // 0x14199904c: mov r11, r12
    r11 = v4792;

    // 0x14199904f: xor r11, r8
    r11 = v4999;

    // 0x141999056: mov rcx, r11
    rcx = v5010;

    // 0x14199905d: mov rbx, r11
    rbx = v5010;

    // 0x141999074: sub rbx, rax
    rbx = t97;

    // 0x141999077: sub rbx, rsi
    rbx = v5064;

    // 0x141999084: add rdx, rbx
    rdx = t98;

    // 0x141999091: mov r11, r15
    r11 = v3990;

    // 0x141999094: xor r11, rdi
    r11 = t99;

    // 0x141999097: imul r11, rdi
    r11 = t100;

    // 0x14199909b: mov rcx, r11
    rcx = v5101;

    // 0x14199909e: shr rcx, 0x3c
    rcx = t101;

    // 0x1419990a2: mov r8, r11
    r8 = v5101;

    // 0x1419990a5: shr r8, 0x20
    r8 = t102;

    // 0x1419990a9: shr r8, cl
    r8 = t103;

    // 0x1419990b6: mov r12, r15
    r12 = v3990;

    // 0x1419990b9: xor r12, rbx
    r12 = t104;

    // 0x1419990bc: imul r12, rbx
    r12 = t105;

    // 0x1419990c0: mov rcx, r12
    rcx = v5141;

    // 0x1419990c3: shr rcx, 0x3c
    rcx = t106;

    // 0x1419990c7: mov r13, r12
    r13 = v5141;

    // 0x1419990ca: shr r13, 0x20
    r13 = t107;

    // 0x1419990ce: shr r13, cl
    r13 = t108;

    // 0x1419990d1: xor r8, r11
    r8 = t109;

    // 0x1419990d4: imul r8, rdi
    r8 = t110;

    // 0x1419990d8: xor r13, r12
    r13 = t111;

    // 0x1419990db: imul r13, rbx
    r13 = t112;

    // 0x1419990df: xor r13, r8
    r13 = t113;

    // 0x1419990ec: xor r11, r13
    r11 = t114;

    // 0x1419990fd: mov rbx, r15
    rbx = v3990;

    // 0x141999100: xor rbx, rdi
    rbx = t115;

    // 0x141999103: imul rbx, rdi
    rbx = t116;

    // 0x141999107: mov rcx, rbx
    rcx = v5230;

    // 0x14199910a: shr rcx, 0x3c
    rcx = t117;

    // 0x14199910e: mov r12, rbx
    r12 = v5230;

    // 0x141999111: shr r12, 0x20
    r12 = t118;

    // 0x141999115: shr r12, cl
    r12 = t119;

    // 0x141999118: xor r12, rbx
    r12 = t120;

    // 0x14199911b: imul r12, rdi
    r12 = t121;

    // 0x14199911f: xor r12, r8
    r12 = t122;

    // 0x14199912c: xor rdi, r12
    rdi = t123;

    // 0x141999139: mov r12, r15
    r12 = v3990;

    // 0x14199913c: xor r12, rbx
    r12 = t124;

    // 0x14199913f: imul r12, rbx
    r12 = t125;

    // 0x141999143: mov rcx, r12
    rcx = v5297;

    // 0x141999146: shr rcx, 0x3c
    rcx = t126;

    // 0x14199914a: mov r13, r12
    r13 = v5297;

    // 0x14199914d: shr r13, 0x20
    r13 = t127;

    // 0x141999151: shr r13, cl
    r13 = t128;

    // 0x141999154: or rdi, r11
    rdi = t129;

    // 0x141999157: xor r13, r12
    r13 = t130;

    // 0x14199915a: imul r13, rbx
    r13 = t131;

    // 0x14199915e: xor r13, r8
    r13 = t132;

    // 0x141999175: xor r11, r13
    r11 = t133;

    // 0x141999178: sete cl
    rcx = t134;

    // 0x14199917e: or r11, rdi
    r11 = t135;

    // 0x141999181: setne r9b
    r9 = t136;

    // 0x141999185: mov r11, qword ptr [rbp - 0x10]
    r11 = v3076;

    // 0x141999190: mov r13, r11
    r13 = v5409;

    // 0x141999193: lea r11, [rax + rsi]
    r11 = v4669;

    // 0x141999197: add r11, rdx
    r11 = v5418;

    // 0x1419991a4: sub rbx, r11
    rbx = t137;

    // 0x1419991ab: add r11, rbx
    r11 = v5420;

    // 0x1419991b8: sub r12, r11
    r12 = t138;

    // 0x1419991bb: add rax, qword ptr [rbp - 0x58]
    rax = t139;

    // 0x1419991bf: add rax, rsi
    rax = v5460;

    // 0x1419991c2: add rax, rdx
    rax = v5468;

    // 0x1419991c5: add rax, rbx
    rax = v5476;

    // 0x1419991d2: add rdx, rax
    rdx = t140;

    // 0x1419991dd: mov r13, rax
    r13 = v5502;

    // 0x1419991e0: add rdx, r12
    rdx = v5494;

    // 0x1419991e7: mov rax, r14
    rax = v4593;

    // 0x1419991ea: or rax, qword ptr [rbp - 0x88]
    rax = v4498;

    // 0x1419991f5: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3964;

    // 0x1419991f9: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4063;

    // 0x141999200: sub rsi, r8
    rsi = v5549;

    // 0x141999203: mov r15, qword ptr [rbp - 0x20]
    r15 = v4875;

    // 0x141999207: mov r14, r15
    r14 = v5561;

    // 0x14199920a: or r14, r10
    r14 = v5039;

    // 0x14199920d: or r14, rax
    r14 = v5531;

    // 0x141999210: mov rdx, r14
    rdx = v5572;

    // 0x141999217: mov rax, rsi
    rax = v5553;

    // 0x14199921a: mov rbx, qword ptr [rbp - 0x70]
    rbx = v3990;

    // 0x14199921e: sub rbx, r8
    rbx = v5587;

    // 0x141999225: sub rbx, rdx
    rbx = v5589;

    // 0x141999228: sub rax, rdx
    rax = v5585;

    // 0x14199922b: mov rsi, r9
    rsi = v5402;

    // 0x141999236: add r11, rbx
    r11 = v5628;

    // 0x141999239: sub rax, rbx
    rax = v5607;

    // 0x14199923c: mov r8, r13
    r8 = v5508;

    // 0x141999243: add rax, r11
    rax = v5632;

    // 0x141999254: mov r13, qword ptr [rbp - 0x38]
    r13 = v2807;

    // 0x14199925b: mov rax, qword ptr [rbp - 0xb0]
    rax = v3977;

    // 0x141999262: sub rax, rdx
    rax = t141;

    // 0x14199926f: add r9, rax
    r9 = t142;

    // 0x141999277: sete bl
    rbx = t143;

    // 0x14199927a: and ecx, ebx
    rcx = t144;

    // 0x14199927c: mov r10, qword ptr [rbp - 0x48]
    r10 = v3046;

    // 0x141999280: or r10, r8
    r10 = v5728;

    // 0x141999287: or r10, rcx
    r10 = t145;

    // 0x141999297: imul r9, r10
    r9 = t146;

    // 0x14199929f: add rcx, r9
    rcx = t147;

    // 0x1419992c3: mov rdi, r15
    rdi = v5561;

    // 0x1419992c6: or rdi, r8
    rdi = v5648;

    // 0x1419992c9: or rdi, rsi
    rdi = v5615;

    // 0x1419992cc: mov r9, qword ptr [rbp - 0x18]
    r9 = v5531;

    // 0x1419992d0: or r9, rdi
    r9 = v5824;

    // 0x1419992d3: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5039;

    // 0x1419992d7: or r9, rsi
    r9 = v5840;

    // 0x1419992da: mov r8, qword ptr [rbp - 0x28]
    r8 = v3139;

    // 0x1419992de: mov rax, qword ptr [rbp - 0x80]
    rax = v3598;

    // 0x1419992e9: add r8, rax
    r8 = v5851;

    // 0x1419992f0: mov r15, qword ptr [rbp - 0x90]
    r15 = v4468;

    // 0x1419992f7: or r15, qword ptr [rbp - 0x98]
    r15 = t148;

    // 0x141999303: mov r9, rdx
    r9 = v5807;

    // 0x141999306: mov r12, qword ptr [rbp - 0xc0]
    r12 = v4020;

    // 0x14199930d: and r9, r12
    r9 = t149;

    // 0x141999310: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3994;

    // 0x141999317: sub r8, r9
    r8 = t150;

    // 0x14199931a: imul r8, r10
    r8 = t151;

    // 0x14199931e: add r8, r9
    r8 = t152;

    // 0x141999321: mov rax, qword ptr [rbp - 0xd8]
    rax = v4007;

    // 0x141999328: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4046;

    // 0x14199932f: sub rax, r10
    rax = t153;

    // 0x141999339: or r15, qword ptr [rbp - 0xa0]
    r15 = t154;

    // 0x141999340: mov r15, qword ptr [rbp - 0x50]
    r15 = v2673;

    // 0x141999344: mov r13, qword ptr [rbp - 0x10]
    r13 = v5510;

    // 0x14199934b: mov r13, qword ptr [rbp - 0x40]
    r13 = v5654;

    // 0x14199935e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5865;

    // 0x141999369: setne cl
    rcx = t155;

    // 0x14199936c: or cl, r11b
    rcx = t156;

    // 0x14199936f: and cl, bl
    rcx = t157;

    // 0x141999371: or rdi, rsi
    rdi = v5840;

    // 0x141999374: movzx ecx, cl
    rcx = t158;

    // 0x141999377: or rdi, rcx
    rdi = v6046;

    // 0x14199937a: imul rdi, rax
    rdi = t159;

    // 0x14199937e: add rdi, r10
    rdi = t160;

    // 0x141999388: sub r12, r9
    r12 = t161;

    // 0x14199938b: imul r12, qword ptr [rbp - 0x48]
    r12 = t162;

    // 0x141999390: add r12, r9
    r12 = t163;

    // 0x14199939a: mov rax, qword ptr [rbp - 0xe0]
    rax = v4033;

    // 0x1419993a1: mov rdi, rax
    rdi = v6109;

    // 0x1419993a4: mov cl, byte ptr [rbp - 0x30]
    rcx = t164;

    // 0x1419993a7: mov dil, cl
    rdi = t165;

    // 0x1419993aa: sub rax, rdi
    rax = t166;

    // 0x1419993b1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2807;

    // 0x1419993be: sub rdx, rdi
    rdx = t167;

    // 0x1419993c1: lea rcx, [r14 + rdi]
    rcx = v6115;

    // 0x1419993c5: sub rdx, r14
    rdx = v6153;

    // 0x1419993c8: sub rax, r14
    rax = v6117;

    // 0x1419993cb: mov r8, qword ptr [rbp - 0x60]
    r8 = v5402;

    // 0x1419993d3: add rcx, rdx
    rcx = v6161;

    // 0x1419993d6: sub rax, rdx
    rax = v6171;

    // 0x1419993d9: mov rbx, qword ptr [rbp - 0x78]
    rbx = v5648;

    // 0x1419993e1: add rax, rcx
    rax = v6185;

    // 0x141999407: add rcx, rdx
    rcx = v6228;

    // 0x14199941b: mov rax, qword ptr [rbp - 0xb8]
    rax = v4217;

    // 0x141999422: imul rcx, rax
    rcx = t168;

    // 0x141999430: imul rdi, rax
    rdi = t169;

    // 0x14199943e: add rdx, rdi
    rdx = t170;

    // 0x141999446: sub rdi, rdx
    rdi = v6271;

    // 0x141999453: add r9, rdi
    r9 = t171;

    // 0x14199945b: sub rdi, r9
    rdi = v6289;

    // 0x141999468: add r11, rdi
    r11 = t172;

    // 0x14199946f: sub rdi, r11
    rdi = v6311;

    // 0x14199947c: add r10, rdi
    r10 = t173;

    // 0x141999483: sub rdi, r10
    rdi = v6333;

    // 0x141999490: add r8, rdi
    r8 = t174;

    // 0x141999497: add rcx, qword ptr [rbp - 0xf0]
    rcx = t175;

    // 0x14199949e: add rcx, rdx
    rcx = v6377;

    // 0x1419994a1: add rcx, r9
    rcx = v6385;

    // 0x1419994a4: add rcx, r11
    rcx = v6393;

    // 0x1419994a7: add rcx, r10
    rcx = v6401;

    // 0x1419994aa: add rcx, r8
    rcx = v6409;

    // 0x1419994b7: add rax, rcx
    rax = t176;

    // 0x1419994ba: add rax, qword ptr [rbp - 0x10]
    rax = t177;

    // 0x1419994be: mov r12, r15
    r12 = v5958;

    // 0x1419994c8: pop rbp
    rbp = v2057;

    // 0x1403f470e: mov rsp, r12
    rsp = v6443;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5973;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5780;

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
    r9 = v5922;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6008;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6059;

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
    rbx = v6090;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6207;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f471e: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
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
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x14045ce54: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ef7a8b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ef7a99: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140ef7aae: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x4b;
    *(uint8_t*)0x7fff001fefe6 = 0xb;
    *(uint8_t*)0x7fff001fefe5 = 0xd6;
    *(uint8_t*)0x7fff001fefe4 = 0x30;
    *(uint8_t*)0x7fff001fefe3 = 0xfe;
    *(uint8_t*)0x7fff001fefe2 = 0x53;
    *(uint8_t*)0x7fff001fefe1 = 0xc1;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141998909: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141998924: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14199893f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfc7921f836cc3065;

    // 0x141998942: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x141998952: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xfc7921f836cc3066;

    // 0x141998980: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2862;

    // 0x14199898a: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x80;
    *(uint8_t*)0x7fff001fee06 = 0x8d;
    *(uint8_t*)0x7fff001fee05 = 0x23;
    *(uint8_t*)0x7fff001fee04 = 0x93;
    *(uint8_t*)0x7fff001fee03 = 0x86;
    *(uint8_t*)0x7fff001fee02 = 0x9b;
    *(uint8_t*)0x7fff001fee01 = 0xfb;
    *(uint64_t*)0x7fff001fee00 = v2919;

    // 0x1419989c2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x4b;
    *(uint8_t*)0x7fff001fedfe = 0xb;
    *(uint8_t*)0x7fff001fedfd = 0xd6;
    *(uint8_t*)0x7fff001fedfc = 0x30;
    *(uint8_t*)0x7fff001fedfb = 0xfe;
    *(uint8_t*)0x7fff001fedfa = 0x53;
    *(uint8_t*)0x7fff001fedf9 = 0xc1;
    *(uint64_t*)0x7fff001fedf8 = v2807;

    // 0x1419989e9: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7b34b0d100f1fc57;

    // 0x1419989ef: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3046;

    // 0x1419989ff: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x7b34b0d100f1fc58;

    // 0x141998a08: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3076;

    // 0x141998a23: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v2866;

    // 0x141998a48: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3143;

    // 0x141998af8: cmp rdi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141998b05: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3139;

    // 0x141998b36: cmp r11, r13
    *(bytes<0>*)<sym> = v3254;

    // 0x141998b3c: cmp rcx, r13
    *(bytes<0>*)<sym> = v3311;

    // 0x141998b57: cmp r9, rsi
    *(bytes<0>*)<sym> = v3366;

    // 0x141998b8a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3618;

    // 0x141998b9a: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x95;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x66;
    *(uint8_t*)0x7fff001fedb4 = 0x91;
    *(uint8_t*)0x7fff001fedb3 = 0xa7;
    *(uint8_t*)0x7fff001fedb2 = 0x60;
    *(uint8_t*)0x7fff001fedb1 = 0xd9;
    *(uint64_t*)0x7fff001fedb0 = v3598;

    // 0x141998ca3: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xbd;
    *(uint8_t*)0x7fff001fedde = 0xf2;
    *(uint8_t*)0x7fff001feddd = 0x87;
    *(uint8_t*)0x7fff001feddc = 0x7e;
    *(uint8_t*)0x7fff001feddb = 0x54;
    *(uint8_t*)0x7fff001fedda = 0xd0;
    *(uint8_t*)0x7fff001fedd9 = 0x1d;
    *(uint64_t*)0x7fff001fedd8 = v3951;

    // 0x141998cab: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t262;
    *(uint8_t*)0x7fff001fedf6 = t263;
    *(uint8_t*)0x7fff001fedf5 = t264;
    *(uint8_t*)0x7fff001fedf4 = t265;
    *(uint8_t*)0x7fff001fedf3 = t266;
    *(uint8_t*)0x7fff001fedf2 = t267;
    *(uint8_t*)0x7fff001fedf1 = t268;
    *(uint64_t*)0x7fff001fedf0 = v3964;

    // 0x141998cb3: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t269;
    *(uint8_t*)0x7fff001fed86 = t270;
    *(uint8_t*)0x7fff001fed85 = t271;
    *(uint8_t*)0x7fff001fed84 = t272;
    *(uint8_t*)0x7fff001fed83 = t273;
    *(uint8_t*)0x7fff001fed82 = t274;
    *(uint8_t*)0x7fff001fed81 = t275;
    *(uint64_t*)0x7fff001fed80 = v3977;

    // 0x141998ccc: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t276;
    *(uint8_t*)0x7fff001fed66 = t277;
    *(uint8_t*)0x7fff001fed65 = t278;
    *(uint8_t*)0x7fff001fed64 = t279;
    *(uint8_t*)0x7fff001fed63 = t280;
    *(uint8_t*)0x7fff001fed62 = t281;
    *(uint8_t*)0x7fff001fed61 = t282;
    *(uint64_t*)0x7fff001fed60 = v3994;

    // 0x141998cda: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t283;
    *(uint8_t*)0x7fff001fed5e = t284;
    *(uint8_t*)0x7fff001fed5d = t285;
    *(uint8_t*)0x7fff001fed5c = t286;
    *(uint8_t*)0x7fff001fed5b = t287;
    *(uint8_t*)0x7fff001fed5a = t288;
    *(uint8_t*)0x7fff001fed59 = t289;
    *(uint64_t*)0x7fff001fed58 = v4007;

    // 0x141998ce8: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t290;
    *(uint8_t*)0x7fff001fed76 = t291;
    *(uint8_t*)0x7fff001fed75 = t292;
    *(uint8_t*)0x7fff001fed74 = t293;
    *(uint8_t*)0x7fff001fed73 = t294;
    *(uint8_t*)0x7fff001fed72 = t295;
    *(uint8_t*)0x7fff001fed71 = t296;
    *(uint64_t*)0x7fff001fed70 = v4020;

    // 0x141998cf6: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t297;
    *(uint8_t*)0x7fff001fed56 = t298;
    *(uint8_t*)0x7fff001fed55 = t299;
    *(uint8_t*)0x7fff001fed54 = t300;
    *(uint8_t*)0x7fff001fed53 = t301;
    *(uint8_t*)0x7fff001fed52 = t302;
    *(uint8_t*)0x7fff001fed51 = t303;
    *(uint64_t*)0x7fff001fed50 = v4033;

    // 0x141998d04: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xfd;
    *(uint8_t*)0x7fff001fed6e = 0x40;
    *(uint8_t*)0x7fff001fed6d = 0xa5;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0x81;
    *(uint8_t*)0x7fff001fed6a = 0x9e;
    *(uint8_t*)0x7fff001fed69 = 0x6c;
    *(uint64_t*)0x7fff001fed68 = v4046;

    // 0x141998d1d: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4063;

    // 0x141998d64: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v3929;

    // 0x141998d7e: cmp r14, rax
    *(bytes<0>*)<sym> = t304;

    // 0x141998dac: and r10d, ebx
    *(bytes<0>*)<sym> = t305;

    // 0x141998db2: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t306;
    *(uint8_t*)0x7fff001fed7e = t307;
    *(uint8_t*)0x7fff001fed7d = t308;
    *(uint8_t*)0x7fff001fed7c = t309;
    *(uint8_t*)0x7fff001fed7b = t310;
    *(uint8_t*)0x7fff001fed7a = t311;
    *(uint8_t*)0x7fff001fed79 = t312;
    *(uint64_t*)0x7fff001fed78 = v4217;

    // 0x141998dff: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t313;
    *(uint8_t*)0x7fff001fed9e = t314;
    *(uint8_t*)0x7fff001fed9d = t315;
    *(uint8_t*)0x7fff001fed9c = t316;
    *(uint8_t*)0x7fff001fed9b = t317;
    *(uint8_t*)0x7fff001fed9a = t318;
    *(uint8_t*)0x7fff001fed99 = t319;
    *(uint64_t*)0x7fff001fed98 = v4308;

    // 0x141998e6a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t320;
    *(uint8_t*)0x7fff001fed96 = t321;
    *(uint8_t*)0x7fff001fed95 = t322;
    *(uint8_t*)0x7fff001fed94 = t323;
    *(uint8_t*)0x7fff001fed93 = t324;
    *(uint8_t*)0x7fff001fed92 = t325;
    *(uint8_t*)0x7fff001fed91 = t326;
    *(uint64_t*)0x7fff001fed90 = v4428;

    // 0x141998e8b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t327;
    *(uint8_t*)0x7fff001feda6 = t328;
    *(uint8_t*)0x7fff001feda5 = t329;
    *(uint8_t*)0x7fff001feda4 = t330;
    *(uint8_t*)0x7fff001feda3 = t331;
    *(uint8_t*)0x7fff001feda2 = t332;
    *(uint8_t*)0x7fff001feda1 = t333;
    *(uint64_t*)0x7fff001feda0 = v4468;

    // 0x141998ea2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4498;

    // 0x141998f1c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xdf1c3346eaffb906;

    // 0x141998fdc: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4875;

    // 0x141999035: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xdb86290073a725c1;

    // 0x1419990f9: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t334;
    *(uint8_t*)0x7fff001fedc6 = t335;
    *(uint8_t*)0x7fff001fedc5 = t336;
    *(uint8_t*)0x7fff001fedc4 = t337;
    *(uint8_t*)0x7fff001fedc3 = t338;
    *(uint8_t*)0x7fff001fedc2 = t339;
    *(uint8_t*)0x7fff001fedc1 = t340;
    *(uint64_t*)0x7fff001fedc0 = v3990;

    // 0x141999165: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5039;

    // 0x1419991e3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t341;
    *(uint8_t*)0x7fff001fee26 = t342;
    *(uint8_t*)0x7fff001fee25 = t343;
    *(uint8_t*)0x7fff001fee24 = t344;
    *(uint8_t*)0x7fff001fee23 = t345;
    *(uint8_t*)0x7fff001fee22 = t346;
    *(uint8_t*)0x7fff001fee21 = t347;
    *(uint64_t*)0x7fff001fee20 = v5510;

    // 0x1419991f1: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5531;

    // 0x14199922e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5402;

    // 0x141999246: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5654;

    // 0x141999274: test rdi, rdi
    *(bytes<0>*)<sym> = v5326;

    // 0x14199927a: and ecx, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x141999283: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5648;

    // 0x14199929b: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t349;
    *(uint8_t*)0x7fff001fedee = t350;
    *(uint8_t*)0x7fff001feded = t351;
    *(uint8_t*)0x7fff001fedec = t352;
    *(uint8_t*)0x7fff001fedeb = t353;
    *(uint8_t*)0x7fff001fedea = t354;
    *(uint8_t*)0x7fff001fede9 = t355;
    *(uint64_t*)0x7fff001fede8 = v5748;

    // 0x1419992ec: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x95;
    *(uint8_t*)0x7fff001fee0e = 0x37;
    *(uint8_t*)0x7fff001fee0d = 0x66;
    *(uint8_t*)0x7fff001fee0c = 0x91;
    *(uint8_t*)0x7fff001fee0b = 0xa7;
    *(uint8_t*)0x7fff001fee0a = 0x60;
    *(uint8_t*)0x7fff001fee09 = 0xd9;
    *(uint64_t*)0x7fff001fee08 = v5865;

    // 0x141999348: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t356;
    *(uint8_t*)0x7fff001fee46 = t357;
    *(uint8_t*)0x7fff001fee45 = t358;
    *(uint8_t*)0x7fff001fee44 = t359;
    *(uint8_t*)0x7fff001fee43 = t360;
    *(uint8_t*)0x7fff001fee42 = t361;
    *(uint8_t*)0x7fff001fee41 = t362;
    *(uint64_t*)0x7fff001fee40 = v5960;

    // 0x14199934f: mov qword ptr [r15 + 8], r13
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v5973;

    // 0x141999353: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t363;
    *(uint8_t*)0x7fff001fee76 = t364;
    *(uint8_t*)0x7fff001fee75 = t365;
    *(uint8_t*)0x7fff001fee74 = t366;
    *(uint8_t*)0x7fff001fee73 = t367;
    *(uint8_t*)0x7fff001fee72 = t368;
    *(uint8_t*)0x7fff001fee71 = t369;
    *(uint64_t*)0x7fff001fee70 = v5780;

    // 0x141999357: mov qword ptr [r15 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v5922;

    // 0x141999362: mov qword ptr [r15 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x95;
    *(uint8_t*)0x7fff001fef36 = 0x37;
    *(uint8_t*)0x7fff001fef35 = 0x66;
    *(uint8_t*)0x7fff001fef34 = 0x91;
    *(uint8_t*)0x7fff001fef33 = 0xa7;
    *(uint8_t*)0x7fff001fef32 = 0x60;
    *(uint8_t*)0x7fff001fef31 = 0xd9;
    *(uint64_t*)0x7fff001fef30 = v6008;

    // 0x141999374: movzx ecx, cl
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x141999381: mov qword ptr [r15 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
    *(uint64_t*)0x7fff001fef40 = v6059;

    // 0x141999393: mov qword ptr [r15 + 0x150], r12
    *(uint8_t*)0x7fff001fef97 = t386;
    *(uint8_t*)0x7fff001fef96 = t387;
    *(uint8_t*)0x7fff001fef95 = t388;
    *(uint8_t*)0x7fff001fef94 = t389;
    *(uint8_t*)0x7fff001fef93 = t390;
    *(uint8_t*)0x7fff001fef92 = t391;
    *(uint8_t*)0x7fff001fef91 = t392;
    *(uint64_t*)0x7fff001fef90 = v6090;

    // 0x1419993e4: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t393;
    *(uint8_t*)0x7fff001fefb6 = t394;
    *(uint8_t*)0x7fff001fefb5 = t395;
    *(uint8_t*)0x7fff001fefb4 = t396;
    *(uint8_t*)0x7fff001fefb3 = t397;
    *(uint8_t*)0x7fff001fefb2 = t398;
    *(uint8_t*)0x7fff001fefb1 = t399;
    *(uint64_t*)0x7fff001fefb0 = v6207;

    // 0x14199940a: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xfe;
    *(uint8_t*)0x7fff001fefde = 0xc9;
    *(uint8_t*)0x7fff001fefdd = 0xce;
    *(uint8_t*)0x7fff001fefdc = 0xe2;
    *(uint8_t*)0x7fff001fefdb = 0xab;
    *(uint8_t*)0x7fff001fefda = 0xee;
    *(uint8_t*)0x7fff001fefd9 = 0x3b;
    *(uint64_t*)0x7fff001fefd8 = v6242;

    // 0x1403f4711: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x1403f4716;

    // 0x1403f471e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x1403f4722;

    // 0x95376691a760f2d6: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = 0x80;
```
