# Devirtualized pseudocode — chain driver_140435595

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140435595` |
| seed | `0xd6aee3fd96483179` |
| insns_emulated | `4000` |
| expected_insns | `983` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1716` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 942 |
| raw mem_writes | 6958 |
| stmts after lifting | 7900 |
| constant-only writes before fold | 7137 |
| constant-only writes after fold  | 7137 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6513 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xffffffffffffffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1718
```

## CSE common sub-expressions

```
    t1 = (v2895 - v3088)
    t2 = (v3247 - v3088)
    t3 = (v3980 ^ v3976)
    t4 = (v3982 * v3976)
    t5 = (v3993 >> 0x3c)
    t6 = (v4002 >> 0x20)
    t7 = (v4004 >> (zext<64>(extract<7:0>(v3995)) & 0x3f))
    t8 = (v4031 ^ v4018)
    t9 = (v4033 * v4018)
   t10 = (v4044 >> 0x3c)
   t11 = (v4053 >> 0x20)
   t12 = (v4055 >> (zext<64>(extract<7:0>(v4046)) & 0x3f))
   t13 = (v4011 ^ v3989)
   t14 = (v4069 * v3976)
   t15 = (v4062 ^ v4040)
   t16 = (v4080 * v4018)
   t17 = (v4076 ^ v4087)
   t18 = (v4098 ^ v4091)
   t19 = (v4109 ^ v4107)
   t20 = (v4111 * v4107)
   t21 = (v4122 >> 0x3c)
   t22 = (v4131 >> 0x20)
   t23 = (v4133 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
   t24 = (v4140 ^ v4118)
   t25 = (v4147 * v4107)
   t26 = (v4154 ^ v4087)
   t27 = (v4165 ^ v4158)
   t28 = (v4176 ^ v4174)
   t29 = (v4178 * v4174)
   t30 = (v4189 >> 0x3c)
   t31 = (v4198 >> 0x20)
   t32 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t33 = (v4167 | v4100)
   t34 = (v4207 ^ v4185)
   t35 = (v4221 * v4174)
   t36 = (v4228 ^ v4087)
   t37 = (v4239 ^ v4232)
   t38 = (v4241 | v4214)
   t39 = concat(0x0, ((v4302 == 1) ? 0x1 : 0x0))
   t40 = (v3978 ^ v4306)
   t41 = (v4308 * v4306)
   t42 = (v4319 >> 0x3c)
   t43 = (v4328 >> 0x20)
   t44 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t45 = (v4337 ^ v4315)
   t46 = (v4362 * v4306)
   t47 = (v4369 ^ v4087)
   t48 = (v4396 + v4388)
   t49 = (v5455 & v5451)
   t50 = (v5457 + v5457)
   t51 = (v5451 + v5453)
   t52 = (v5472 - v5464)
   t53 = (v5490 - v5443)
   t54 = (v5492 + v5500)
   t55 = (v5518 & v5516)
   t56 = (v5480 & v5516)
   t57 = (v5534 >> 0x25)
   t58 = (v5453 >> 0x24)
   t59 = zext<?>(v5550)
   t60 = (v5482 & v5516)
   t61 = concat(0x0, (((~(v5574) & ~(v5578)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v5582)
   t63 = zext<?>(v5598)
   t64 = zext<?>(v5607)
   t65 = zext<?>(v5616)
   t66 = (v5617 << 0x25)
   t67 = (v5558 - v5443)
   t68 = (v5632 + v5625)
   t69 = (v5648 + v5500)
   t70 = (v6330 - v6260)
   t71 = (v6260 + v6340)
   t72 = (v6452 - v6344)
   t73 = (v6536 + v6529)
   t74 = (v6332 - v6558)
   t75 = (v6576 - v6344)
   t76 = (v6617 + v6609)
   t77 = (v6692 - v6694)
   t78 = (v6720 + v6694)
   t79 = (v6794 - v6745)
   t80 = (v6796 - v6787)
   t81 = (v6812 + v6804)
   t82 = (v6869 - v6745)
   t83 = (v6871 - v5382)
   t84 = (v6887 + v6879)
   t85 = (v6940 + v6934)
   t86 = (v6847 + v6861)
   t87 = zext<?>(v6966)
   t88 = zext<?>(v6971)
   t89 = zext<?>(v6979)
   t90 = zext<?>(v6982)
   t91 = zext<?>(v6990)
   t92 = zext<?>(v6999)
   t93 = zext<?>(v7002)
   t94 = zext<?>(v7010)
   t95 = zext<?>(v7019)
   t96 = zext<?>(v7028)
   t97 = zext<?>(v7037)
   t98 = (v7045 >> 0x19)
   t99 = zext<?>(v7054)
  t100 = zext<?>(v7057)
  t101 = (v7067 >> 0x18)
  t102 = zext<?>(v7076)
  t103 = concat(0x0, (((~(v7093) & ~(v7097)) == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v7109)
  t105 = zext<?>(v7137)
  t106 = zext<?>(v7146)
  t107 = (v7147 << 0x19)
  t108 = (v7038 | v7157)
  t109 = zext<?>(v7171)
  t110 = zext<?>(v7179)
  t111 = (v7187 >> 0x32)
  t112 = (v6964 >> 0x31)
  t113 = zext<?>(v7203)
  t114 = zext<?>(v7211)
  t115 = zext<?>(v7220)
  t116 = concat(0x0, ((v7241 == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v7245)
  t118 = concat(0x0, (((~(v7262) & ~(v7266)) == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v7270)
  t120 = zext<?>(v7278)
  t121 = concat(extract<63:16>(v7189), (extract<15:0>(v7189) + zext<?>(v7288)))
  t122 = zext<?>(v7389)
  t123 = (v7164 & v7398)
  t124 = zext<?>(v7407)
  t125 = (v7408 << 0x32)
  t126 = (v7400 - v7423)
  t127 = (v7425 + v7416)
  t128 = (v7461 - v7459)
  t129 = (v6861 - v7459)
  t130 = (v7529 - v7459)
  t131 = extract<63:56>(v2048)
  t132 = extract<55:48>(v2048)
  t133 = extract<47:40>(v2048)
  t134 = extract<39:32>(v2048)
  t135 = extract<31:24>(v2048)
  t136 = extract<23:16>(v2048)
  t137 = extract<15:8>(v2048)
  t138 = extract<63:56>(v2050)
  t139 = extract<55:48>(v2050)
  t140 = extract<47:40>(v2050)
  t141 = extract<39:32>(v2050)
  t142 = extract<31:24>(v2050)
  t143 = extract<23:16>(v2050)
  t144 = extract<15:8>(v2050)
  t145 = extract<63:56>(v2054)
  t146 = extract<55:48>(v2054)
  t147 = extract<47:40>(v2054)
  t148 = extract<39:32>(v2054)
  t149 = extract<31:24>(v2054)
  t150 = extract<23:16>(v2054)
  t151 = extract<15:8>(v2054)
  t152 = extract<63:56>(v2058)
  t153 = extract<55:48>(v2058)
  t154 = extract<47:40>(v2058)
  t155 = extract<39:32>(v2058)
  t156 = extract<31:24>(v2058)
  t157 = extract<23:16>(v2058)
  t158 = extract<15:8>(v2058)
  t159 = extract<63:56>(v2056)
  t160 = extract<55:48>(v2056)
  t161 = extract<47:40>(v2056)
  t162 = extract<39:32>(v2056)
  t163 = extract<31:24>(v2056)
  t164 = extract<23:16>(v2056)
  t165 = extract<15:8>(v2056)
  t166 = extract<63:56>(v2051)
  t167 = extract<55:48>(v2051)
  t168 = extract<47:40>(v2051)
  t169 = extract<39:32>(v2051)
  t170 = extract<31:24>(v2051)
  t171 = extract<23:16>(v2051)
  t172 = extract<15:8>(v2051)
  t173 = extract<63:56>(v2053)
  t174 = extract<55:48>(v2053)
  t175 = extract<47:40>(v2053)
  t176 = extract<39:32>(v2053)
  t177 = extract<31:24>(v2053)
  t178 = extract<23:16>(v2053)
  t179 = extract<15:8>(v2053)
  t180 = extract<63:56>(v2055)
  t181 = extract<55:48>(v2055)
  t182 = extract<47:40>(v2055)
  t183 = extract<39:32>(v2055)
  t184 = extract<31:24>(v2055)
  t185 = extract<23:16>(v2055)
  t186 = extract<15:8>(v2055)
  t187 = extract<63:56>(v2057)
  t188 = extract<55:48>(v2057)
  t189 = extract<47:40>(v2057)
  t190 = extract<39:32>(v2057)
  t191 = extract<31:24>(v2057)
  t192 = extract<23:16>(v2057)
  t193 = extract<15:8>(v2057)
  t194 = extract<63:56>(v2403)
  t195 = extract<55:48>(v2403)
  t196 = extract<47:40>(v2403)
  t197 = extract<39:32>(v2403)
  t198 = extract<31:24>(v2403)
  t199 = extract<23:16>(v2403)
  t200 = extract<15:8>(v2403)
  t201 = extract<63:56>(v2059)
  t202 = extract<55:48>(v2059)
  t203 = extract<47:40>(v2059)
  t204 = extract<39:32>(v2059)
  t205 = extract<31:24>(v2059)
  t206 = extract<23:16>(v2059)
  t207 = extract<15:8>(v2059)
  t208 = extract<63:56>(v2049)
  t209 = extract<55:48>(v2049)
  t210 = extract<47:40>(v2049)
  t211 = extract<39:32>(v2049)
  t212 = extract<31:24>(v2049)
  t213 = extract<23:16>(v2049)
  t214 = extract<15:8>(v2049)
  t215 = extract<63:56>(v2805)
  t216 = extract<55:48>(v2805)
  t217 = extract<47:40>(v2805)
  t218 = extract<39:32>(v2805)
  t219 = extract<31:24>(v2805)
  t220 = extract<23:16>(v2805)
  t221 = extract<15:8>(v2805)
  t222 = extract<63:56>(v2818)
  t223 = extract<55:48>(v2818)
  t224 = extract<47:40>(v2818)
  t225 = extract<39:32>(v2818)
  t226 = extract<31:24>(v2818)
  t227 = extract<23:16>(v2818)
  t228 = extract<15:8>(v2818)
  t229 = extract<63:56>(v2997)
  t230 = extract<55:48>(v2997)
  t231 = extract<47:40>(v2997)
  t232 = extract<39:32>(v2997)
  t233 = extract<31:24>(v2997)
  t234 = extract<23:16>(v2997)
  t235 = extract<15:8>(v2997)
  t236 = extract<63:56>(v3010)
  t237 = extract<55:48>(v3010)
  t238 = extract<47:40>(v3010)
  t239 = extract<39:32>(v3010)
  t240 = extract<31:24>(v3010)
  t241 = extract<23:16>(v3010)
  t242 = extract<15:8>(v3010)
  t243 = extract<63:56>(v3036)
  t244 = extract<55:48>(v3036)
  t245 = extract<47:40>(v3036)
  t246 = extract<39:32>(v3036)
  t247 = extract<31:24>(v3036)
  t248 = extract<23:16>(v3036)
  t249 = extract<15:8>(v3036)
  t250 = extract<63:56>(v3062)
  t251 = extract<55:48>(v3062)
  t252 = extract<47:40>(v3062)
  t253 = extract<39:32>(v3062)
  t254 = extract<31:24>(v3062)
  t255 = extract<23:16>(v3062)
  t256 = extract<15:8>(v3062)
  t257 = extract<63:56>(v3075)
  t258 = extract<55:48>(v3075)
  t259 = extract<47:40>(v3075)
  t260 = extract<39:32>(v3075)
  t261 = extract<31:24>(v3075)
  t262 = extract<23:16>(v3075)
  t263 = extract<15:8>(v3075)
  t264 = extract<63:56>(v3090)
  t265 = extract<55:48>(v3090)
  t266 = extract<47:40>(v3090)
  t267 = extract<39:32>(v3090)
  t268 = extract<31:24>(v3090)
  t269 = extract<23:16>(v3090)
  t270 = extract<15:8>(v3090)
  t271 = extract<63:56>(v3088)
  t272 = extract<55:48>(v3088)
  t273 = extract<47:40>(v3088)
  t274 = extract<39:32>(v3088)
  t275 = extract<31:24>(v3088)
  t276 = extract<23:16>(v3088)
  t277 = extract<15:8>(v3088)
  t278 = (extract<31:0>(v5543) & 0x7e60c78)
  t279 = (v5558 - v5527)
  t280 = (extract<31:0>(v5580) | v5550)
  t281 = (v5527 - v5520)
  t282 = (extract<31:0>(v5536) + zext<?>(v5592))
  t283 = (v5598 - v5582)
  t284 = (v5607 + 0x3f3063c)
  t285 = extract<63:56>(v6673)
  t286 = extract<55:48>(v6673)
  t287 = extract<47:40>(v6673)
  t288 = extract<39:32>(v6673)
  t289 = extract<31:24>(v6673)
  t290 = extract<23:16>(v6673)
  t291 = extract<15:8>(v6673)
  t292 = extract<63:56>(v6726)
  t293 = extract<55:48>(v6726)
  t294 = extract<47:40>(v6726)
  t295 = extract<39:32>(v6726)
  t296 = extract<31:24>(v6726)
  t297 = extract<23:16>(v6726)
  t298 = extract<15:8>(v6726)
  t299 = extract<31:0>(v6964)
  t300 = (v6966 & 0x1ffffff)
  t301 = (v6979 & 0x358985)
  t302 = (v6982 + v6982)
  t303 = extract<31:0>((0x1358985 + v6964))
  t304 = (v6999 & 0x1ffffff)
  t305 = -(v6990)
  t306 = (v7010 + extract<31:0>(v6964))
  t307 = (v7019 + 0x1358985)
  t308 = (v7028 & 0x1ffffff)
  t309 = extract<31:0>(v7047)
  t310 = (v7054 & 0x1ffffff)
  t311 = (extract<31:0>(v7069) & 0x9992b3)
  t312 = (v7037 - v7002)
  t313 = (v7002 - v6971)
  t314 = ((extract<31:0>(v7047) + 0x4cc959) + zext<?>(v7103))
  t315 = (v7109 - v7076)
  t316 = (v7137 - extract<31:0>(v7099))
  t317 = (v7146 & 0x1ffffff)
  t318 = (v7109 & 0x1ffffff)
  t319 = (extract<31:0>(v7196) & 0x29d6)
  t320 = (v7076 + extract<31:0>(v7099))
  t321 = -(v7211)
  t322 = (v7220 & 0x1ffffff)
  t323 = (extract<31:0>(v7243) & extract<31:0>(v7099))
  t324 = (v7171 - v7179)
  t325 = (extract<31:0>(v7268) | v7245)
  t326 = (v7270 | v7203)
  t327 = (v7179 - v7057)
  t328 = extract<63:56>(v7322)
  t329 = extract<55:48>(v7322)
  t330 = extract<47:40>(v7322)
  t331 = extract<39:32>(v7322)
  t332 = extract<31:24>(v7322)
  t333 = extract<23:16>(v7322)
  t334 = extract<15:8>(v7322)
  t335 = extract<63:56>(v7335)
  t336 = extract<55:48>(v7335)
  t337 = extract<47:40>(v7335)
  t338 = extract<39:32>(v7335)
  t339 = extract<31:24>(v7335)
  t340 = extract<23:16>(v7335)
  t341 = extract<15:8>(v7335)
  t342 = extract<63:56>(v6956)
  t343 = extract<55:48>(v6956)
  t344 = extract<47:40>(v6956)
  t345 = extract<39:32>(v6956)
  t346 = extract<31:24>(v6956)
  t347 = extract<23:16>(v6956)
  t348 = extract<15:8>(v6956)
  t349 = extract<63:56>(v6948)
  t350 = extract<55:48>(v6948)
  t351 = extract<47:40>(v6948)
  t352 = extract<39:32>(v6948)
  t353 = extract<31:24>(v6948)
  t354 = extract<23:16>(v6948)
  t355 = extract<15:8>(v6948)
  t356 = (extract<31:0>(v7381) - v7278)
  t357 = (v7389 + 0x34eb)
  t358 = extract<63:56>(v7639)
  t359 = extract<55:48>(v7639)
  t360 = extract<47:40>(v7639)
  t361 = extract<39:32>(v7639)
  t362 = extract<31:24>(v7639)
  t363 = extract<23:16>(v7639)
  t364 = extract<15:8>(v7639)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412504ae: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142363464: mov rbp, rsp
    rbp = v2770;

    // 0x14236346e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142363476: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14236347f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142363488: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142363490: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1423634c3: mov r8, rcx
    r8 = v2882;

    // 0x1423634da: mov rcx, rdi
    rcx = v2831;

    // 0x1423634f4: mov r14, r8
    r14 = v2884;

    // 0x142363518: mov rbx, rdi
    rbx = v2831;

    // 0x142363522: mov r9, rdx
    r9 = v2974;

    // 0x142363531: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14236353a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142363546: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142363555: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142363561: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14236356d: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x14236357c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14236358b: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142363593: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142363616: sub rax, r10
    rax = t1;

    // 0x14236361d: mov rcx, r11
    rcx = v3062;

    // 0x142363620: sub rcx, r10
    rcx = t2;

    // 0x142363623: sub rcx, rax
    rcx = v3249;

    // 0x142363626: add rax, r10
    rax = v3088;

    // 0x14236368e: add r11, rcx
    r11 = v3281;

    // 0x1423636c2: sub rcx, r9
    rcx = v3416;

    // 0x1423636d5: add r11, r9
    r11 = v3442;

    // 0x1423636e0: add r11, r10
    r11 = v3450;

    // 0x142363704: mov rcx, rdi
    rcx = v3023;

    // 0x142363707: sub rcx, rax
    rcx = v3511;

    // 0x142363721: sub r10, r9
    r10 = v3538;

    // 0x142363735: add rcx, r9
    rcx = v3546;

    // 0x142363738: add rax, rcx
    rax = v3572;

    // 0x142363742: add rcx, rax
    rcx = v3580;

    // 0x142363756: mov r10, r13
    r10 = v2995;

    // 0x142363760: mov rcx, r10
    rcx = v3630;

    // 0x142363767: mov rax, r10
    rax = v3630;

    // 0x14236377e: mov rbx, r13
    rbx = v2995;

    // 0x142363788: mov rcx, rbx
    rcx = v3677;

    // 0x14236378f: mov r11, rbx
    r11 = v3677;

    // 0x1423637b1: mov rbx, r13
    rbx = v2995;

    // 0x1423637bb: mov rcx, rbx
    rcx = v3739;

    // 0x1423637c2: mov r14, rbx
    r14 = v3739;

    // 0x1423637fa: mov rbx, r13
    rbx = v2995;

    // 0x142363804: mov rcx, rbx
    rcx = v3816;

    // 0x14236380b: mov r14, rbx
    r14 = v3816;

    // 0x14236383e: mov r11, r13
    r11 = v2995;

    // 0x142363848: mov rcx, r11
    rcx = v3899;

    // 0x14236384f: mov r14, r11
    r14 = v3899;

    // 0x142363885: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2997;

    // 0x142363889: mov rbx, rdx
    rbx = v3978;

    // 0x14236388c: xor rbx, r9
    rbx = t3;

    // 0x14236388f: imul rbx, r9
    rbx = t4;

    // 0x142363893: mov rcx, rbx
    rcx = v3989;

    // 0x142363896: shr rcx, 0x3c
    rcx = t5;

    // 0x14236389a: mov r10, rbx
    r10 = v3989;

    // 0x14236389d: shr r10, 0x20
    r10 = t6;

    // 0x1423638a1: shr r10, cl
    r10 = t7;

    // 0x1423638b5: mov r12, rdx
    r12 = v3978;

    // 0x1423638b8: xor r12, r14
    r12 = t8;

    // 0x1423638bb: imul r12, r14
    r12 = t9;

    // 0x1423638bf: mov rcx, r12
    rcx = v4040;

    // 0x1423638c2: shr rcx, 0x3c
    rcx = t10;

    // 0x1423638c6: mov r11, r12
    r11 = v4040;

    // 0x1423638c9: shr r11, 0x20
    r11 = t11;

    // 0x1423638cd: shr r11, cl
    r11 = t12;

    // 0x1423638d0: xor r10, rbx
    r10 = t13;

    // 0x1423638d3: imul r10, r9
    r10 = t14;

    // 0x1423638d7: xor r11, r12
    r11 = t15;

    // 0x1423638da: imul r11, r14
    r11 = t16;

    // 0x1423638de: xor r10, r11
    r10 = t17;

    // 0x1423638eb: xor r9, r10
    r9 = t18;

    // 0x1423638f8: mov rbx, rdx
    rbx = v3978;

    // 0x1423638fb: xor rbx, r10
    rbx = t19;

    // 0x1423638fe: imul rbx, r10
    rbx = t20;

    // 0x142363902: mov rcx, rbx
    rcx = v4118;

    // 0x142363905: shr rcx, 0x3c
    rcx = t21;

    // 0x142363909: mov r12, rbx
    r12 = v4118;

    // 0x14236390c: shr r12, 0x20
    r12 = t22;

    // 0x142363910: shr r12, cl
    r12 = t23;

    // 0x142363913: xor r12, rbx
    r12 = t24;

    // 0x142363916: imul r12, r10
    r12 = t25;

    // 0x14236391a: xor r12, r11
    r12 = t26;

    // 0x142363927: xor r14, r12
    r14 = t27;

    // 0x142363934: mov rbx, rdx
    rbx = v3978;

    // 0x142363937: xor rbx, r10
    rbx = t28;

    // 0x14236393a: imul rbx, r10
    rbx = t29;

    // 0x14236393e: mov rcx, rbx
    rcx = v4185;

    // 0x142363941: shr rcx, 0x3c
    rcx = t30;

    // 0x142363945: mov r12, rbx
    r12 = v4185;

    // 0x142363948: shr r12, 0x20
    r12 = t31;

    // 0x14236394c: shr r12, cl
    r12 = t32;

    // 0x14236394f: or r14, r9
    r14 = t33;

    // 0x142363952: xor r12, rbx
    r12 = t34;

    // 0x142363955: imul r12, r10
    r12 = t35;

    // 0x142363959: xor r12, r11
    r12 = t36;

    // 0x142363966: xor rcx, r12
    rcx = t37;

    // 0x14236397c: sub rbx, rax
    rbx = v4268;

    // 0x14236398c: or rcx, r14
    rcx = t38;

    // 0x14236398f: sete dil
    rdi = t39;

    // 0x14236399d: xor rdx, r9
    rdx = t40;

    // 0x1423639a0: imul rdx, r9
    rdx = t41;

    // 0x1423639a4: mov rcx, rdx
    rcx = v4315;

    // 0x1423639a7: shr rcx, 0x3c
    rcx = t42;

    // 0x1423639ab: mov r12, rdx
    r12 = v4315;

    // 0x1423639ae: shr r12, 0x20
    r12 = t43;

    // 0x1423639b2: shr r12, cl
    r12 = t44;

    // 0x1423639bb: xor r12, rdx
    r12 = t45;

    // 0x1423639be: imul r12, r9
    r12 = t46;

    // 0x1423639c2: xor r12, r11
    r12 = t47;

    // 0x1423639c5: add rbx, rax
    rbx = v3972;

    // 0x1423639c8: sub r12, rbx
    r12 = v4373;

    // 0x1423639d5: add r10, r12
    r10 = t48;

    // 0x1423639e2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3049;

    // 0x1423639e6: mov r11, rdx
    r11 = v4408;

    // 0x1423639e9: xor r11, r9
    r11 = v4406;

    // 0x1423639f0: mov rcx, r11
    rcx = v4419;

    // 0x1423639f7: mov rax, r11
    rax = v4419;

    // 0x142363a05: add r10, rbx
    r10 = v4380;

    // 0x142363a19: mov r11, rdx
    r11 = v4408;

    // 0x142363a1c: xor r11, r9
    r11 = v4471;

    // 0x142363a23: mov rcx, r11
    rcx = v4482;

    // 0x142363a2a: mov rbx, r11
    rbx = v4482;

    // 0x142363a48: mov r11, rdx
    r11 = v4408;

    // 0x142363a4b: mov rsi, rdx
    rsi = v4408;

    // 0x142363a4e: xor r11, r9
    r11 = v4529;

    // 0x142363a55: mov rcx, r11
    rcx = v4542;

    // 0x142363a5c: mov r14, r11
    r14 = v4542;

    // 0x142363a9a: sub rdi, r10
    rdi = v4616;

    // 0x142363abd: mov r11, rsi
    r11 = v4533;

    // 0x142363ac0: xor r11, rdx
    r11 = v4659;

    // 0x142363ac7: mov rcx, r11
    rcx = v4670;

    // 0x142363ace: mov r14, r11
    r14 = v4670;

    // 0x142363afd: mov r8, rax
    r8 = v4733;

    // 0x142363b0a: mov r9, rsi
    r9 = v4533;

    // 0x142363b0d: xor r9, rdx
    r9 = v4742;

    // 0x142363b14: mov rcx, r9
    rcx = v4753;

    // 0x142363b1b: mov rax, r9
    rax = v4753;

    // 0x142363b36: mov rcx, rax
    rcx = v4793;

    // 0x142363b39: sub rcx, r10
    rcx = v4811;

    // 0x142363b3c: sub rcx, rdi
    rcx = v4813;

    // 0x142363b56: mov rdx, r13
    rdx = v2995;

    // 0x142363b59: mov rbx, r13
    rbx = v2995;

    // 0x142363b63: mov rcx, rbx
    rcx = v4852;

    // 0x142363b6a: mov r11, rbx
    r11 = v4852;

    // 0x142363b7e: mov r14, rdx
    r14 = v4841;

    // 0x142363b88: mov rcx, r14
    rcx = v4892;

    // 0x142363b8f: mov rax, r14
    rax = v4892;

    // 0x142363bc1: mov rbx, rdx
    rbx = v4841;

    // 0x142363bcb: mov rcx, rbx
    rcx = v4970;

    // 0x142363bd2: mov r14, rbx
    r14 = v4970;

    // 0x142363bfd: mov r14, rdx
    r14 = v4841;

    // 0x142363c0e: mov rcx, r14
    rcx = v5048;

    // 0x142363c15: mov r13, r14
    r13 = v5048;

    // 0x142363c39: mov r13, r8
    r13 = v4740;

    // 0x142363c44: mov r12, qword ptr [rbp - 8]
    r12 = v2929;

    // 0x142363c52: add r14, r10
    r14 = v4452;

    // 0x142363c5f: sub r9, r14
    r9 = v5149;

    // 0x142363c7c: mov r11, rcx
    r11 = v5187;

    // 0x142363c89: mov rbx, rdx
    rbx = v4841;

    // 0x142363c93: mov rcx, rbx
    rcx = v5207;

    // 0x142363c9a: mov rdx, rbx
    rdx = v5207;

    // 0x142363cb5: mov rax, rdx
    rax = v5247;

    // 0x142363cb8: sub rax, r10
    rax = v5265;

    // 0x142363cbb: sub rax, rdi
    rax = v5267;

    // 0x142363cbe: sub rax, rsi
    rax = v5275;

    // 0x142363cc1: sub rax, r9
    rax = v5283;

    // 0x142363cd1: add r14, qword ptr [rbp - 0x80]
    r14 = v2792;

    // 0x142363cd5: add r14, r9
    r14 = v5309;

    // 0x142363cdc: mov r10, r11
    r10 = v5194;

    // 0x142363cf0: add r14, rcx
    r14 = v5344;

    // 0x142363d18: mov rax, qword ptr [rbp - 0x70]
    rax = v2831;

    // 0x142363d3b: add rax, rcx
    rax = v5373;

    // 0x142363d48: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3010;

    // 0x142363d4c: mov rdx, rbx
    rdx = v5453;

    // 0x142363d4f: and rdx, rcx
    rdx = t49;

    // 0x142363d52: add rdx, rdx
    rdx = t50;

    // 0x142363d55: add rcx, rbx
    rcx = t51;

    // 0x142363d58: mov r8, rcx
    r8 = v5472;

    // 0x142363d5b: sub rcx, rdx
    rcx = t52;

    // 0x142363d5e: mov r11, qword ptr [rbp - 0x10]
    r11 = v2805;

    // 0x142363d62: sub r11, rax
    r11 = t53;

    // 0x142363d6f: add r11, rsi
    r11 = t54;

    // 0x142363d72: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4344;

    // 0x142363d84: mov rdi, rbx
    rdi = v5453;

    // 0x142363d87: and rdi, r12
    rdi = t55;

    // 0x142363d8a: and r8, r12
    r8 = t56;

    // 0x142363d8d: mov r9, rbx
    r9 = v5453;

    // 0x142363d90: shr r9, 0x25
    r9 = t57;

    // 0x142363d94: shr rbx, 0x24
    rbx = t58;

    // 0x142363d98: and ebx, 0x7e60c78
    rbx = t59;

    // 0x142363d9e: and rcx, r12
    rcx = t60;

    // 0x142363da7: seta r14b
    r14 = t61;

    // 0x142363dab: or r14d, ebx
    r14 = t62;

    // 0x142363db1: adc r9d, 0
    r9 = t63;

    // 0x142363db5: sub r9d, r14d
    r9 = t64;

    // 0x142363db8: add r9d, 0x3f3063c
    r9 = t65;

    // 0x142363dbf: shl r9, 0x25
    r9 = t66;

    // 0x142363dc3: sub rcx, rax
    rcx = t67;

    // 0x142363dc6: add rcx, r9
    rcx = t68;

    // 0x142363dc9: sub rcx, rdx
    rcx = v5640;

    // 0x142363dcc: add rcx, rsi
    rcx = t69;

    // 0x142363de4: sub rsi, rdx
    rsi = v5677;

    // 0x142363de7: add rdx, rcx
    rdx = v5664;

    // 0x142363dea: sub rsi, rcx
    rsi = v5685;

    // 0x142363ded: sub r11, rdx
    r11 = v5502;

    // 0x142363df0: mov rcx, r11
    rcx = v5709;

    // 0x142363df7: sub rsi, rcx
    rsi = v5701;

    // 0x142363e07: add rax, rdx
    rax = v5443;

    // 0x142363e0a: sub r11, rcx
    r11 = v5709;

    // 0x142363e0d: add rax, rcx
    rax = v5741;

    // 0x142363e15: sub r11, rdi
    r11 = v5749;

    // 0x142363e18: add rax, rdi
    rax = v5757;

    // 0x142363e28: mov rdi, rcx
    rdi = v5787;

    // 0x142363e2f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3049;

    // 0x142363e33: mov rsi, r8
    rsi = v5801;

    // 0x142363e44: mov rax, rsi
    rax = v5805;

    // 0x142363e4a: mov rcx, rax
    rcx = v5816;

    // 0x142363e4d: add rdi, r11
    rdi = v5795;

    // 0x142363e66: mov r11, r8
    r11 = v5801;

    // 0x142363e82: mov rsi, rax
    rsi = v5884;

    // 0x142363e87: add rsi, rcx
    rsi = v5821;

    // 0x142363eb6: mov rcx, rsi
    rcx = v5899;

    // 0x142363ec3: mov r8, rsi
    r8 = v5899;

    // 0x142363ef6: mov rax, rsi
    rax = v5899;

    // 0x142363f57: mov rsi, r11
    rsi = v5856;

    // 0x142363f68: mov rax, rsi
    rax = v6269;

    // 0x142363f6e: mov r8, rax
    r8 = v6280;

    // 0x142363f81: mov rsi, rcx
    rsi = v6305;

    // 0x142363f84: or rsi, qword ptr [rbp - 0x78]
    rsi = v3181;

    // 0x142363f88: mov r14, qword ptr [rbp - 0x20]
    r14 = v4344;

    // 0x142363f8c: or rsi, r14
    rsi = v6314;

    // 0x142363f8f: mov r10, qword ptr [rbp - 0x30]
    r10 = v2818;

    // 0x142363f93: sub r10, rdi
    r10 = t70;

    // 0x142363f96: imul rsi, r10
    rsi = v6332;

    // 0x142363f9a: add rdi, rsi
    rdi = t71;

    // 0x142363fb7: add rax, r8
    rax = v6285;

    // 0x142363fc6: lea r8, [rax + rbx]
    r8 = v6384;

    // 0x142363fcd: add rbx, rbx
    rbx = v6388;

    // 0x142363fd0: mov r9, r8
    r9 = v6386;

    // 0x142363fd3: sub r8, rbx
    r8 = v6386;

    // 0x142363fd6: mov rbx, rax
    rbx = v6368;

    // 0x142363fe2: mov rbx, rax
    rbx = v6368;

    // 0x142364017: sub r8, rdi
    r8 = t72;

    // 0x14236401a: add r8, rdx
    r8 = t73;

    // 0x14236401d: mov r9, qword ptr [rbp - 0x28]
    r9 = v4626;

    // 0x142364025: add rsi, r8
    rsi = v6340;

    // 0x142364028: sub r10, rsi
    r10 = t74;

    // 0x142364038: sub rax, rdi
    rax = t75;

    // 0x14236403b: lea rdx, [rdi + r8]
    rdx = v6344;

    // 0x14236403f: sub rax, r8
    rax = v6583;

    // 0x142364042: mov rsi, r10
    rsi = v6566;

    // 0x142364045: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4740;

    // 0x14236404d: sub rax, rsi
    rax = v6593;

    // 0x14236405a: add rdi, rax
    rdi = t76;

    // 0x14236405d: add rdx, rsi
    rdx = v6591;

    // 0x142364060: mov rax, r10
    rax = v6566;

    // 0x142364063: sub rax, rsi
    rax = v6635;

    // 0x142364066: mov r10, qword ptr [rbp - 0x18]
    r10 = v5159;

    // 0x14236406e: add rdx, rdi
    rdx = v6627;

    // 0x142364071: sub rax, rdi
    rax = v6637;

    // 0x142364074: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5194;

    // 0x14236407c: add rax, rdx
    rax = v6651;

    // 0x142364083: mov rax, qword ptr [rbp - 0x38]
    rax = v3036;

    // 0x142364087: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4841;

    // 0x14236408e: sub rax, rdi
    rax = t77;

    // 0x142364091: or rcx, rsi
    rcx = v6667;

    // 0x142364094: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2852;

    // 0x14236409b: or rdx, rcx
    rdx = v6711;

    // 0x14236409e: imul rax, rdx
    rax = v6696;

    // 0x1423640a2: mov rsi, rdx
    rsi = v6713;

    // 0x1423640a5: add rax, rdi
    rax = t78;

    // 0x1423640ac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2831;

    // 0x1423640c7: imul rdx, rsi
    rdx = v6765;

    // 0x1423640df: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3062;

    // 0x1423640e6: sub r8, rdi
    r8 = t79;

    // 0x1423640e9: sub r8, rsi
    r8 = t80;

    // 0x1423640f6: add rax, r8
    rax = t81;

    // 0x1423640f9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3336;

    // 0x142364100: or r11, r10
    r11 = v6822;

    // 0x142364103: mov r15, r10
    r15 = v6645;

    // 0x142364106: or r11, rbx
    r11 = v6824;

    // 0x142364109: or r11, rcx
    r11 = v6833;

    // 0x14236410c: imul r11, rax
    r11 = v6814;

    // 0x142364120: mov rax, qword ptr [rbp - 0xd0]
    rax = v3088;

    // 0x142364127: sub rax, rdi
    rax = t82;

    // 0x14236412a: sub rax, qword ptr [rbp - 0x98]
    rax = t83;

    // 0x14236413b: add rsi, rax
    rsi = t84;

    // 0x14236413e: mov rax, qword ptr [rbp - 0x78]
    rax = v3181;

    // 0x142364142: or rax, r9
    rax = v6897;

    // 0x142364145: or rax, r15
    rax = v6899;

    // 0x142364148: or rax, r14
    rax = v6906;

    // 0x14236414b: or rax, rcx
    rax = v6913;

    // 0x14236414e: or rax, rbx
    rax = v6920;

    // 0x142364151: imul rax, rsi
    rax = v6889;

    // 0x142364166: add rsi, rax
    rsi = t85;

    // 0x142364169: add r11, r10
    r11 = t86;

    // 0x14236416c: mov rax, qword ptr [rbp - 0x60]
    rax = v3010;

    // 0x142364170: mov r9d, eax
    r9 = t87;

    // 0x142364178: and r9d, ebx
    r9 = t88;

    // 0x14236417b: mov ecx, eax
    rcx = t89;

    // 0x14236417d: and ecx, 0x358985
    rcx = t90;

    // 0x142364183: add ecx, ecx
    rcx = t91;

    // 0x142364185: lea r13d, [rax + 0x1358985]
    r13 = t92;

    // 0x14236418c: and r13d, ebx
    r13 = t93;

    // 0x14236418f: neg ecx
    rcx = t94;

    // 0x142364191: add ecx, eax
    rcx = t95;

    // 0x142364193: add ecx, 0x1358985
    rcx = t96;

    // 0x142364199: and ecx, ebx
    rcx = t97;

    // 0x14236419b: mov rdi, rax
    rdi = v6964;

    // 0x14236419e: shr rdi, 0x19
    rdi = t98;

    // 0x1423641a2: mov r8d, edi
    r8 = t99;

    // 0x1423641a5: and r8d, ebx
    r8 = t100;

    // 0x1423641ae: mov rbx, rax
    rbx = v6964;

    // 0x1423641b1: shr rbx, 0x18
    rbx = t101;

    // 0x1423641b5: and ebx, 0x9992b3
    rbx = t102;

    // 0x1423641c1: seta r15b
    r15 = t103;

    // 0x1423641c8: adc edi, 0x4cc959
    rdi = t104;

    // 0x1423641d8: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3473;

    // 0x1423641df: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3600;

    // 0x1423641ea: mov r9d, edi
    r9 = t104;

    // 0x1423641ed: sub r9d, ebx
    r9 = t105;

    // 0x1423641f0: sub r9d, r15d
    r9 = t106;

    // 0x1423641f3: mov r13d, r9d
    r13 = t106;

    // 0x1423641f6: shl r9, 0x19
    r9 = t107;

    // 0x1423641fa: or rcx, r9
    rcx = t108;

    // 0x1423641fd: and r13d, r12d
    r13 = t109;

    // 0x142364200: and edi, r12d
    rdi = t110;

    // 0x142364203: mov r9, rax
    r9 = v6964;

    // 0x142364206: shr r9, 0x32
    r9 = t111;

    // 0x14236420a: shr rax, 0x31
    rax = t112;

    // 0x14236420e: and eax, 0x29d6
    rax = t113;

    // 0x142364213: add ebx, r15d
    rbx = t114;

    // 0x142364216: neg ebx
    rbx = t115;

    // 0x142364221: sete r14b
    r14 = t116;

    // 0x142364225: and r14d, r15d
    r14 = t117;

    // 0x14236422d: seta bl
    rbx = t118;

    // 0x142364230: or ebx, r14d
    rbx = t119;

    // 0x142364233: or ebx, eax
    rbx = t120;

    // 0x142364238: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x14236423f: mov rdi, qword ptr [rbp - 8]
    rdi = v5352;

    // 0x142364247: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5823;

    // 0x14236424f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6673;

    // 0x142364257: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6726;

    // 0x142364277: adc r9w, 0
    r9 = t121;

    // 0x14236427c: sub r9d, ebx
    r9 = t122;

    // 0x142364289: and rcx, rax
    rcx = t123;

    // 0x14236428c: add r9d, 0x34eb
    r9 = t124;

    // 0x142364293: shl r9, 0x32
    r9 = t125;

    // 0x142364297: mov rax, qword ptr [rbp - 0x68]
    rax = v2997;

    // 0x14236429b: sub rcx, rax
    rcx = t126;

    // 0x14236429e: add rcx, r9
    rcx = t127;

    // 0x1423642a1: mov r14, qword ptr [rbp - 0x58]
    r14 = v4250;

    // 0x1423642c5: lea rdi, [rax + rcx]
    rdi = v7423;

    // 0x1423642c9: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3090;

    // 0x1423642d0: sub rbx, rdi
    rbx = t128;

    // 0x1423642dd: add rsi, r14
    rsi = v7471;

    // 0x1423642e0: mov r8, qword ptr [rbp - 0x20]
    r8 = v4344;

    // 0x1423642ec: sub r10, rdi
    r10 = t129;

    // 0x1423642ef: sub r10, r8
    r10 = v7491;

    // 0x1423642f2: mov r15, qword ptr [rbp - 0x28]
    r15 = v4626;

    // 0x1423642fa: sub rbx, r8
    rbx = v7463;

    // 0x1423642fd: sub rbx, r10
    rbx = v7513;

    // 0x142364300: mov r9, qword ptr [rbp - 0x108]
    r9 = v3075;

    // 0x142364307: sub r9, rdi
    r9 = t130;

    // 0x14236430a: sub r9, r8
    r9 = v7531;

    // 0x14236430d: add r8, rax
    r8 = v7423;

    // 0x142364310: add r8, rcx
    r8 = v7547;

    // 0x142364313: mov rcx, rbx
    rcx = v7521;

    // 0x142364316: mov r11, qword ptr [rbp - 0x48]
    r11 = v4740;

    // 0x14236431e: sub r9, rcx
    r9 = v7539;

    // 0x142364321: sub r9, r10
    r9 = v7571;

    // 0x142364324: add r8, r10
    r8 = v7555;

    // 0x142364327: sub rbx, rcx
    rbx = v7521;

    // 0x14236432a: add r8, rcx
    r8 = v7587;

    // 0x14236432d: mov r12, qword ptr [rbp - 0x18]
    r12 = v5159;

    // 0x142364335: sub rbx, r9
    rbx = v7595;

    // 0x142364338: add r8, r9
    r8 = v7603;

    // 0x14236433b: mov r10, qword ptr [rbp - 0x40]
    r10 = v5194;

    // 0x142364343: add r8, rbx
    r8 = v7625;

    // 0x14236434d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4793;

    // 0x142364354: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5247;

    // 0x14236436f: mov rdi, rcx
    rdi = v7680;

    // 0x142364383: add rcx, rax
    rcx = v7692;

    // 0x14236438d: mov r8, r14
    r8 = v7455;

    // 0x142364390: sub r8, rsi
    r8 = v7723;

    // 0x14236439d: add rax, r8
    rax = v7733;

    // 0x1423643a4: sub r8, rax
    r8 = v7725;

    // 0x1423643b1: add rcx, r8
    rcx = v7755;

    // 0x1423643bf: sub r8, rcx
    r8 = v7747;

    // 0x1423643cc: add rdi, r8
    rdi = v7785;

    // 0x1423643d3: sub r8, rdi
    r8 = v7777;

    // 0x1423643d6: mov r9, r8
    r9 = v7799;

    // 0x1423643e3: add r8, r9
    r8 = v7809;

    // 0x1423643ea: add rdx, qword ptr [rbp - 0xf8]
    rdx = v3023;

    // 0x1423643f1: add rdx, rsi
    rdx = v7823;

    // 0x1423643f4: add rdx, rax
    rdx = v7831;

    // 0x1423643f7: add rdx, rcx
    rdx = v7839;

    // 0x1423643fa: add rdx, rdi
    rdx = v7847;

    // 0x1423643fd: add rdx, r8
    rdx = v7855;

    // 0x142364411: mov r12, r13
    r12 = v7294;

    // 0x14236441b: pop rbp
    rbp = v2057;

    // 0x1403e09bd: mov rsp, r12
    rsp = v7889;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7309;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7322;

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
    r9 = v7335;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6777;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6956;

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
    rdi = v6948;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7639;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e09cd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t131;
    *(uint8_t*)0x7fff001fee4e = t132;
    *(uint8_t*)0x7fff001fee4d = t133;
    *(uint8_t*)0x7fff001fee4c = t134;
    *(uint8_t*)0x7fff001fee4b = t135;
    *(uint8_t*)0x7fff001fee4a = t136;
    *(uint8_t*)0x7fff001fee49 = t137;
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
    *(uint8_t*)0x7fff001fee77 = t138;
    *(uint8_t*)0x7fff001fee76 = t139;
    *(uint8_t*)0x7fff001fee75 = t140;
    *(uint8_t*)0x7fff001fee74 = t141;
    *(uint8_t*)0x7fff001fee73 = t142;
    *(uint8_t*)0x7fff001fee72 = t143;
    *(uint8_t*)0x7fff001fee71 = t144;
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
    *(uint8_t*)0x7fff001fee97 = t145;
    *(uint8_t*)0x7fff001fee96 = t146;
    *(uint8_t*)0x7fff001fee95 = t147;
    *(uint8_t*)0x7fff001fee94 = t148;
    *(uint8_t*)0x7fff001fee93 = t149;
    *(uint8_t*)0x7fff001fee92 = t150;
    *(uint8_t*)0x7fff001fee91 = t151;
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
    *(uint8_t*)0x7fff001feecf = t152;
    *(uint8_t*)0x7fff001feece = t153;
    *(uint8_t*)0x7fff001feecd = t154;
    *(uint8_t*)0x7fff001feecc = t155;
    *(uint8_t*)0x7fff001feecb = t156;
    *(uint8_t*)0x7fff001feeca = t157;
    *(uint8_t*)0x7fff001feec9 = t158;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t159;
    *(uint8_t*)0x7fff001fee26 = t160;
    *(uint8_t*)0x7fff001fee25 = t161;
    *(uint8_t*)0x7fff001fee24 = t162;
    *(uint8_t*)0x7fff001fee23 = t163;
    *(uint8_t*)0x7fff001fee22 = t164;
    *(uint8_t*)0x7fff001fee21 = t165;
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
    *(uint8_t*)0x7fff001fef2f = t166;
    *(uint8_t*)0x7fff001fef2e = t167;
    *(uint8_t*)0x7fff001fef2d = t168;
    *(uint8_t*)0x7fff001fef2c = t169;
    *(uint8_t*)0x7fff001fef2b = t170;
    *(uint8_t*)0x7fff001fef2a = t171;
    *(uint8_t*)0x7fff001fef29 = t172;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t173;
    *(uint8_t*)0x7fff001fef3e = t174;
    *(uint8_t*)0x7fff001fef3d = t175;
    *(uint8_t*)0x7fff001fef3c = t176;
    *(uint8_t*)0x7fff001fef3b = t177;
    *(uint8_t*)0x7fff001fef3a = t178;
    *(uint8_t*)0x7fff001fef39 = t179;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t180;
    *(uint8_t*)0x7fff001fef46 = t181;
    *(uint8_t*)0x7fff001fef45 = t182;
    *(uint8_t*)0x7fff001fef44 = t183;
    *(uint8_t*)0x7fff001fef43 = t184;
    *(uint8_t*)0x7fff001fef42 = t185;
    *(uint8_t*)0x7fff001fef41 = t186;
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
    *(uint8_t*)0x7fff001fef67 = t187;
    *(uint8_t*)0x7fff001fef66 = t188;
    *(uint8_t*)0x7fff001fef65 = t189;
    *(uint8_t*)0x7fff001fef64 = t190;
    *(uint8_t*)0x7fff001fef63 = t191;
    *(uint8_t*)0x7fff001fef62 = t192;
    *(uint8_t*)0x7fff001fef61 = t193;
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
    *(uint8_t*)0x7fff001fef97 = t194;
    *(uint8_t*)0x7fff001fef96 = t195;
    *(uint8_t*)0x7fff001fef95 = t196;
    *(uint8_t*)0x7fff001fef94 = t197;
    *(uint8_t*)0x7fff001fef93 = t198;
    *(uint8_t*)0x7fff001fef92 = t199;
    *(uint8_t*)0x7fff001fef91 = t200;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t201;
    *(uint8_t*)0x7fff001fef9e = t202;
    *(uint8_t*)0x7fff001fef9d = t203;
    *(uint8_t*)0x7fff001fef9c = t204;
    *(uint8_t*)0x7fff001fef9b = t205;
    *(uint8_t*)0x7fff001fef9a = t206;
    *(uint8_t*)0x7fff001fef99 = t207;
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
    *(uint8_t*)0x7fff001fefb7 = t208;
    *(uint8_t*)0x7fff001fefb6 = t209;
    *(uint8_t*)0x7fff001fefb5 = t210;
    *(uint8_t*)0x7fff001fefb4 = t211;
    *(uint8_t*)0x7fff001fefb3 = t212;
    *(uint8_t*)0x7fff001fefb2 = t213;
    *(uint8_t*)0x7fff001fefb1 = t214;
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

    // 0x1404355ac: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412504bf: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412504d0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142363463: push rbp
    *(uint8_t*)0x7fff001fee37 = t187;
    *(uint8_t*)0x7fff001fee36 = t188;
    *(uint8_t*)0x7fff001fee35 = t189;
    *(uint8_t*)0x7fff001fee34 = t190;
    *(uint8_t*)0x7fff001fee33 = t191;
    *(uint8_t*)0x7fff001fee32 = t192;
    *(uint8_t*)0x7fff001fee31 = t193;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142363472: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xa2;
    *(uint8_t*)0x7fff001fedb6 = 0x9e;
    *(uint8_t*)0x7fff001fedb5 = 0x35;
    *(uint8_t*)0x7fff001fedb4 = 0xa0;
    *(uint8_t*)0x7fff001fedb3 = 0x60;
    *(uint8_t*)0x7fff001fedb2 = 0x4f;
    *(uint8_t*)0x7fff001fedb1 = 0xae;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14236347b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x142363484: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t222;
    *(uint8_t*)0x7fff001fee06 = t223;
    *(uint8_t*)0x7fff001fee05 = t224;
    *(uint8_t*)0x7fff001fee04 = t225;
    *(uint8_t*)0x7fff001fee03 = t226;
    *(uint8_t*)0x7fff001fee02 = t227;
    *(uint8_t*)0x7fff001fee01 = t228;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1423634a4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7d8b3382fa508775;

    // 0x1423634aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2852;

    // 0x1423634bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7d8b3382fa508776;

    // 0x142363504: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0x51;
    *(uint8_t*)0x7fff001fed4e = 0xd2;
    *(uint8_t*)0x7fff001fed4d = 0x4a;
    *(uint8_t*)0x7fff001fed4c = 0x42;
    *(uint8_t*)0x7fff001fed4b = 0x2c;
    *(uint8_t*)0x7fff001fed4a = 0x8b;
    *(uint8_t*)0x7fff001fed49 = 0xe7;
    *(uint64_t*)0x7fff001fed48 = v2933;

    // 0x14236351b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x142363525: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x7f;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0xcf;
    *(uint8_t*)0x7fff001fed54 = 0xc3;
    *(uint8_t*)0x7fff001fed53 = 0xe1;
    *(uint8_t*)0x7fff001fed52 = 0x2e;
    *(uint8_t*)0x7fff001fed51 = 0xea;
    *(uint64_t*)0x7fff001fed50 = v2974;

    // 0x142363536: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t229;
    *(uint8_t*)0x7fff001fedce = t230;
    *(uint8_t*)0x7fff001fedcd = t231;
    *(uint8_t*)0x7fff001fedcc = t232;
    *(uint8_t*)0x7fff001fedcb = t233;
    *(uint8_t*)0x7fff001fedca = t234;
    *(uint8_t*)0x7fff001fedc9 = t235;
    *(uint64_t*)0x7fff001fedc8 = v2997;

    // 0x142363542: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t236;
    *(uint8_t*)0x7fff001fedd6 = t237;
    *(uint8_t*)0x7fff001fedd5 = t238;
    *(uint8_t*)0x7fff001fedd4 = t239;
    *(uint8_t*)0x7fff001fedd3 = t240;
    *(uint8_t*)0x7fff001fedd2 = t241;
    *(uint8_t*)0x7fff001fedd1 = t242;
    *(uint64_t*)0x7fff001fedd0 = v3010;

    // 0x14236354e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3023;

    // 0x14236355d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t243;
    *(uint8_t*)0x7fff001fedfe = t244;
    *(uint8_t*)0x7fff001fedfd = t245;
    *(uint8_t*)0x7fff001fedfc = t246;
    *(uint8_t*)0x7fff001fedfb = t247;
    *(uint8_t*)0x7fff001fedfa = t248;
    *(uint8_t*)0x7fff001fedf9 = t249;
    *(uint64_t*)0x7fff001fedf8 = v3036;

    // 0x142363569: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3049;

    // 0x142363575: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t250;
    *(uint8_t*)0x7fff001fed6e = t251;
    *(uint8_t*)0x7fff001fed6d = t252;
    *(uint8_t*)0x7fff001fed6c = t253;
    *(uint8_t*)0x7fff001fed6b = t254;
    *(uint8_t*)0x7fff001fed6a = t255;
    *(uint8_t*)0x7fff001fed69 = t256;
    *(uint64_t*)0x7fff001fed68 = v3062;

    // 0x142363584: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t257;
    *(uint8_t*)0x7fff001fed2e = t258;
    *(uint8_t*)0x7fff001fed2d = t259;
    *(uint8_t*)0x7fff001fed2c = t260;
    *(uint8_t*)0x7fff001fed2b = t261;
    *(uint8_t*)0x7fff001fed2a = t262;
    *(uint8_t*)0x7fff001fed29 = t263;
    *(uint64_t*)0x7fff001fed28 = v3075;

    // 0x14236359b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t264;
    *(uint8_t*)0x7fff001fed36 = t265;
    *(uint8_t*)0x7fff001fed35 = t266;
    *(uint8_t*)0x7fff001fed34 = t267;
    *(uint8_t*)0x7fff001fed33 = t268;
    *(uint8_t*)0x7fff001fed32 = t269;
    *(uint8_t*)0x7fff001fed31 = t270;
    *(uint64_t*)0x7fff001fed30 = v3090;

    // 0x1423635a2: mov qword ptr [rsi + rax], r9
    *(uint64_t*)0x7fff001fed20 = v2982;

    // 0x1423635ed: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe10654e1958cd12d;

    // 0x1423635f4: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3181;

    // 0x142363604: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe10654e1958cd12e;

    // 0x14236360b: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fed27 = 0x81;
    *(uint8_t*)0x7fff001fed26 = 0x3;
    *(uint8_t*)0x7fff001fed25 = 0x70;
    *(uint8_t*)0x7fff001fed24 = 0x11;
    *(uint8_t*)0x7fff001fed23 = 0x19;
    *(uint8_t*)0x7fff001fed22 = 0xf5;
    *(uint8_t*)0x7fff001fed21 = 0x16;
    *(uint64_t*)0x7fff001fed20 = v3152;

    // 0x14236360f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t271;
    *(uint8_t*)0x7fff001fed66 = t272;
    *(uint8_t*)0x7fff001fed65 = t273;
    *(uint8_t*)0x7fff001fed64 = t274;
    *(uint8_t*)0x7fff001fed63 = t275;
    *(uint8_t*)0x7fff001fed62 = t276;
    *(uint8_t*)0x7fff001fed61 = t277;
    *(uint64_t*)0x7fff001fed60 = v3088;

    // 0x14236366c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xb5fab399662f4ab3;

    // 0x142363673: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3336;

    // 0x142363687: cmp r15, r9
    *(bytes<0>*)<sym> = 0xb5fab399662f4ab4;

    // 0x1423636d8: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2929;

    // 0x1423636e3: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x6b;
    *(uint8_t*)0x7fff001fed5e = 0x15;
    *(uint8_t*)0x7fff001fed5d = 0xf3;
    *(uint8_t*)0x7fff001fed5c = 0xd5;
    *(uint8_t*)0x7fff001fed5b = 0x3d;
    *(uint8_t*)0x7fff001fed5a = 0x37;
    *(uint8_t*)0x7fff001fed59 = 0x92;
    *(uint64_t*)0x7fff001fed58 = v3473;

    // 0x142363745: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3600;

    // 0x14236386f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa9ca97925b76ca41;

    // 0x1423638ae: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14236396e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4250;

    // 0x1423639b7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4344;

    // 0x142363aa1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4626;

    // 0x142363aec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa7b43b6f6d3b998b;

    // 0x142363b2f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x18;
    *(uint8_t*)0x7fff001fed8e = 0xfd;
    *(uint8_t*)0x7fff001fed8d = 0x2d;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0xb2;
    *(uint8_t*)0x7fff001fed8a = 0x1a;
    *(uint8_t*)0x7fff001fed89 = 0x6a;
    *(uint64_t*)0x7fff001fed88 = v4793;

    // 0x142363c00: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v4841;

    // 0x142363c3c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4740;

    // 0x142363c66: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5159;

    // 0x142363cae: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0x27;
    *(uint8_t*)0x7fff001fedad = 0x7c;
    *(uint8_t*)0x7fff001fedac = 0xc2;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0xad;
    *(uint8_t*)0x7fff001feda9 = 0xef;
    *(uint64_t*)0x7fff001feda8 = v5247;

    // 0x142363cdf: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5194;

    // 0x142363cf3: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0xc4;
    *(uint8_t*)0x7fff001fee2e = 0xb2;
    *(uint8_t*)0x7fff001fee2d = 0xb8;
    *(uint8_t*)0x7fff001fee2c = 0x76;
    *(uint8_t*)0x7fff001fee2b = 0xa1;
    *(uint8_t*)0x7fff001fee2a = 0xaa;
    *(uint8_t*)0x7fff001fee29 = 0xf4;
    *(uint64_t*)0x7fff001fee28 = v5352;

    // 0x142363d11: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x8;
    *(uint8_t*)0x7fff001fed9e = 0xde;
    *(uint8_t*)0x7fff001fed9d = 0x2c;
    *(uint8_t*)0x7fff001fed9c = 0x47;
    *(uint8_t*)0x7fff001fed9b = 0xc8;
    *(uint8_t*)0x7fff001fed9a = 0xf;
    *(uint8_t*)0x7fff001fed99 = 0xf1;
    *(uint64_t*)0x7fff001fed98 = v5382;

    // 0x142363d1f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x8;
    *(uint8_t*)0x7fff001fed96 = 0xde;
    *(uint8_t*)0x7fff001fed95 = 0xac;
    *(uint8_t*)0x7fff001fed94 = 0x46;
    *(uint8_t*)0x7fff001fed93 = 0xc8;
    *(uint8_t*)0x7fff001fed92 = 0x2f;
    *(uint8_t*)0x7fff001fed91 = 0xe1;
    *(uint64_t*)0x7fff001fed90 = v5402;

    // 0x142363d98: and ebx, 0x7e60c78
    *(bytes<0>*)<sym> = t278;

    // 0x142363da4: cmp rcx, r8
    *(bytes<0>*)<sym> = t279;

    // 0x142363dab: or r14d, ebx
    *(bytes<0>*)<sym> = t280;

    // 0x142363dae: cmp r8, rdi
    *(bytes<0>*)<sym> = t281;

    // 0x142363db1: adc r9d, 0
    *(bytes<0>*)<sym> = t282;

    // 0x142363db5: sub r9d, r14d
    *(bytes<0>*)<sym> = t283;

    // 0x142363db8: add r9d, 0x3f3063c
    *(bytes<0>*)<sym> = t284;

    // 0x142363e50: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v5823;

    // 0x142363ed3: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142363ed9: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x3e5a3a;

    // 0x142363f11: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142363f20: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142363f34: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xdaac5f;

    // 0x142363ffa: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142364004: cmp r9, rbx
    *(bytes<0>*)<sym> = v6445;

    // 0x14236407f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t285;
    *(uint8_t*)0x7fff001fee06 = t286;
    *(uint8_t*)0x7fff001fee05 = t287;
    *(uint8_t*)0x7fff001fee04 = t288;
    *(uint8_t*)0x7fff001fee03 = t289;
    *(uint8_t*)0x7fff001fee02 = t290;
    *(uint8_t*)0x7fff001fee01 = t291;
    *(uint64_t*)0x7fff001fee00 = v6673;

    // 0x1423640a8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t292;
    *(uint8_t*)0x7fff001fedfe = t293;
    *(uint8_t*)0x7fff001fedfd = t294;
    *(uint8_t*)0x7fff001fedfc = t295;
    *(uint8_t*)0x7fff001fedfb = t296;
    *(uint8_t*)0x7fff001fedfa = t297;
    *(uint8_t*)0x7fff001fedf9 = t298;
    *(uint64_t*)0x7fff001fedf8 = v6726;

    // 0x142364170: mov r9d, eax
    *(bytes<0>*)<sym> = t299;

    // 0x142364178: and r9d, ebx
    *(bytes<0>*)<sym> = t300;

    // 0x14236417b: mov ecx, eax
    *(bytes<0>*)<sym> = t299;

    // 0x14236417d: and ecx, 0x358985
    *(bytes<0>*)<sym> = t301;

    // 0x142364183: add ecx, ecx
    *(bytes<0>*)<sym> = t302;

    // 0x142364185: lea r13d, [rax + 0x1358985]
    *(bytes<0>*)<sym> = t303;

    // 0x14236418c: and r13d, ebx
    *(bytes<0>*)<sym> = t304;

    // 0x14236418f: neg ecx
    *(bytes<0>*)<sym> = t305;

    // 0x142364191: add ecx, eax
    *(bytes<0>*)<sym> = t306;

    // 0x142364193: add ecx, 0x1358985
    *(bytes<0>*)<sym> = t307;

    // 0x142364199: and ecx, ebx
    *(bytes<0>*)<sym> = t308;

    // 0x1423641a2: mov r8d, edi
    *(bytes<0>*)<sym> = t309;

    // 0x1423641a5: and r8d, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x1423641b5: and ebx, 0x9992b3
    *(bytes<0>*)<sym> = t311;

    // 0x1423641be: cmp ecx, r13d
    *(bytes<0>*)<sym> = t312;

    // 0x1423641c5: cmp r13d, r9d
    *(bytes<0>*)<sym> = t313;

    // 0x1423641c8: adc edi, 0x4cc959
    *(bytes<0>*)<sym> = t314;

    // 0x1423641e6: mov qword ptr [r9 + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v7122;

    // 0x1423641ed: sub r9d, ebx
    *(bytes<0>*)<sym> = t315;

    // 0x1423641f0: sub r9d, r15d
    *(bytes<0>*)<sym> = t316;

    // 0x1423641fd: and r13d, r12d
    *(bytes<0>*)<sym> = t317;

    // 0x142364200: and edi, r12d
    *(bytes<0>*)<sym> = t318;

    // 0x14236420e: and eax, 0x29d6
    *(bytes<0>*)<sym> = t319;

    // 0x142364213: add ebx, r15d
    *(bytes<0>*)<sym> = t320;

    // 0x142364216: neg ebx
    *(bytes<0>*)<sym> = t321;

    // 0x14236421b: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t322;

    // 0x142364225: and r14d, r15d
    *(bytes<0>*)<sym> = t323;

    // 0x14236422a: cmp r13d, edi
    *(bytes<0>*)<sym> = t324;

    // 0x142364230: or ebx, r14d
    *(bytes<0>*)<sym> = t325;

    // 0x142364233: or ebx, eax
    *(bytes<0>*)<sym> = t326;

    // 0x142364235: cmp edi, r8d
    *(bytes<0>*)<sym> = t327;

    // 0x142364243: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = 0xc4;
    *(uint8_t*)0x7fff001fee46 = 0xb2;
    *(uint8_t*)0x7fff001fee45 = 0xb8;
    *(uint8_t*)0x7fff001fee44 = 0x76;
    *(uint8_t*)0x7fff001fee43 = 0xa1;
    *(uint8_t*)0x7fff001fee42 = 0xaa;
    *(uint8_t*)0x7fff001fee41 = 0xf4;
    *(uint64_t*)0x7fff001fee40 = v7296;

    // 0x14236424b: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = 0xff;
    *(uint8_t*)0x7fff001fee4e = 0xff;
    *(uint8_t*)0x7fff001fee4d = 0xff;
    *(uint8_t*)0x7fff001fee4c = 0xff;
    *(uint8_t*)0x7fff001fee4b = 0xff;
    *(uint8_t*)0x7fff001fee4a = 0xff;
    *(uint8_t*)0x7fff001fee49 = 0xff;
    *(uint64_t*)0x7fff001fee48 = v7309;

    // 0x142364253: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t328;
    *(uint8_t*)0x7fff001fee76 = t329;
    *(uint8_t*)0x7fff001fee75 = t330;
    *(uint8_t*)0x7fff001fee74 = t331;
    *(uint8_t*)0x7fff001fee73 = t332;
    *(uint8_t*)0x7fff001fee72 = t333;
    *(uint8_t*)0x7fff001fee71 = t334;
    *(uint64_t*)0x7fff001fee70 = v7322;

    // 0x14236425b: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t335;
    *(uint8_t*)0x7fff001fef2e = t336;
    *(uint8_t*)0x7fff001fef2d = t337;
    *(uint8_t*)0x7fff001fef2c = t338;
    *(uint8_t*)0x7fff001fef2b = t339;
    *(uint8_t*)0x7fff001fef2a = t340;
    *(uint8_t*)0x7fff001fef29 = t341;
    *(uint64_t*)0x7fff001fef28 = v7335;

    // 0x142364262: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6777;

    // 0x142364269: mov qword ptr [r13 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v6956;

    // 0x142364270: mov qword ptr [r13 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t349;
    *(uint8_t*)0x7fff001fef9e = t350;
    *(uint8_t*)0x7fff001fef9d = t351;
    *(uint8_t*)0x7fff001fef9c = t352;
    *(uint8_t*)0x7fff001fef9b = t353;
    *(uint8_t*)0x7fff001fef9a = t354;
    *(uint8_t*)0x7fff001fef99 = t355;
    *(uint64_t*)0x7fff001fef98 = v6948;

    // 0x14236427c: sub r9d, ebx
    *(bytes<0>*)<sym> = t356;

    // 0x14236428c: add r9d, 0x34eb
    *(bytes<0>*)<sym> = t357;

    // 0x142364346: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t358;
    *(uint8_t*)0x7fff001fefb6 = t359;
    *(uint8_t*)0x7fff001fefb5 = t360;
    *(uint8_t*)0x7fff001fefb4 = t361;
    *(uint8_t*)0x7fff001fefb3 = t362;
    *(uint8_t*)0x7fff001fefb2 = t363;
    *(uint8_t*)0x7fff001fefb1 = t364;
    *(uint64_t*)0x7fff001fefb0 = v7639;

    // 0x142364386: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x52;
    *(uint8_t*)0x7fff001fefde = 0xe9;
    *(uint8_t*)0x7fff001fefdd = 0xac;
    *(uint8_t*)0x7fff001fefdc = 0xe3;
    *(uint8_t*)0x7fff001fefdb = 0xc9;
    *(uint8_t*)0x7fff001fefda = 0x31;
    *(uint8_t*)0x7fff001fefd9 = 0x9c;
    *(uint64_t*)0x7fff001fefd8 = v7704;

    // 0x1403e09c0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x1403e09c5;

    // 0x1403e09cd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x1403e09d1;

    // 0x1716: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
