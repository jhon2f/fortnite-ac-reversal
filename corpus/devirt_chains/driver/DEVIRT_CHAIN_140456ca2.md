# Devirtualized pseudocode — chain driver_140456ca2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140456ca2` |
| seed | `0xf42d83dc8c35dcf0` |
| insns_emulated | `3402` |
| expected_insns | `685` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18019e1e3c56df25` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 704 |
| raw mem_writes | 6240 |
| stmts after lifting | 1804 |
| constant-only writes before fold | 1017 |
| constant-only writes after fold  | 1017 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 521 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x18019e1e3c56cabd
   rcx = 0xe99ef570709fa4c5
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x18019e1e3c56df27
```

## CSE common sub-expressions

```
    t1 = (v2925 ^ v2059)
    t2 = (v3850 ^ v3848)
    t3 = (v3852 * v3848)
    t4 = (v3863 >> 0x3c)
    t5 = (v3872 >> 0x20)
    t6 = (v3874 >> (zext<64>(extract<7:0>(v3865)) & 0x3f))
    t7 = (v3881 ^ v3859)
    t8 = (v3906 * v3848)
    t9 = (v3919 ^ v3917)
   t10 = (v3921 * v3917)
   t11 = (v3932 >> 0x3c)
   t12 = (v3941 >> 0x20)
   t13 = (v3943 >> (zext<64>(extract<7:0>(v3934)) & 0x3f))
   t14 = (v3950 ^ v3928)
   t15 = (v3957 * v3917)
   t16 = (v3913 ^ v3964)
   t17 = (v3975 ^ v3968)
   t18 = (v3986 ^ v3984)
   t19 = (v3988 * v3984)
   t20 = (v3999 >> 0x3c)
   t21 = (v4008 >> 0x20)
   t22 = (v4010 >> (zext<64>(extract<7:0>(v4001)) & 0x3f))
   t23 = (v4017 ^ v3995)
   t24 = (v4024 * v3984)
   t25 = (v4031 ^ v3964)
   t26 = (v4044 ^ v4042)
   t27 = (v4046 * v4042)
   t28 = (v4057 >> 0x3c)
   t29 = (v4066 >> 0x20)
   t30 = (v4068 >> (zext<64>(extract<7:0>(v4059)) & 0x3f))
   t31 = (v4082 ^ v4035)
   t32 = (v4084 | v3977)
   t33 = (v4075 ^ v4053)
   t34 = (v4098 * v4042)
   t35 = (v4105 ^ v3964)
   t36 = (v4116 ^ v4109)
   t37 = (v4118 | v4091)
   t38 = concat(0x0, ((v4177 == 1) ? 0x1 : 0x0))
   t39 = (v4183 ^ v4181)
   t40 = (v4185 * v4181)
   t41 = (v4196 >> 0x3c)
   t42 = (v4205 >> 0x20)
   t43 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t44 = zext<?>(v4221)
   t45 = (v4214 ^ v4192)
   t46 = (v4240 * v4181)
   t47 = (v4247 ^ v3964)
   t48 = (v4277 - v4269)
   t49 = (v4287 + v4279)
   t50 = (v4289 * v4222)
   t51 = (v4297 + v4269)
   t52 = (v4615 - v4301)
   t53 = (v4738 - v4301)
   t54 = (v4740 - v4638)
   t55 = (v4756 + v4748)
   t56 = (v4968 + v4301)
   t57 = (v4978 - v4970)
   t58 = (v5153 - v4301)
   t59 = (v5160 - v4638)
   t60 = (v5192 + v5184)
   t61 = (v4970 + v5202)
   t62 = (v5220 + v5212)
   t63 = (v3646 - v5266)
   t64 = (v5276 | v4222)
   t65 = (v5316 * v5268)
   t66 = -(v5266)
   t67 = (v5266 + v5318)
   t68 = (v5324 - v5318)
   t69 = (v5268 - v5318)
   t70 = (v5332 + v5378)
   t71 = (v5348 - v5378)
   t72 = concat(extract<63:8>(v5378), 0x0)
   t73 = (v5626 * v5634)
   t74 = -(v5636)
   t75 = (v5648 + v5640)
   t76 = (v5640 - v5660)
   t77 = (v5672 + v5664)
   t78 = (v5696 + v5688)
   t79 = (v5717 | v5634)
   t80 = (v5744 * v5757)
   t81 = (v5790 - v5792)
   t82 = (v5825 - v5751)
   t83 = (v5835 - v5751)
   t84 = (v5847 * v5827)
   t85 = (v5837 - v5849)
   t86 = (v5845 + v5849)
   t87 = (v5827 - v5849)
   t88 = (v5865 + v5861)
   t89 = (v5873 - v5861)
   t90 = (v5959 + v4251)
   t91 = (v5961 * v4222)
   t92 = (v5987 + v5969)
   t93 = (v6024 + v6016)
   t94 = (v6038 + v5636)
   t95 = (v6046 + v5660)
   t96 = (v6086 + v6078)
   t97 = (v6088 + v5245)
   t98 = (v6320 * v6318)
   t99 = (v6326 >> 0x20)
  t100 = (v6335 >> 0x3c)
  t101 = (v6328 >> (zext<64>(extract<7:0>(v6337)) & 0x3f))
  t102 = (v6344 ^ v6322)
  t103 = (v6353 * v6318)
  t104 = (v6360 ^ v6160)
  t105 = (v6386 * v6364)
  t106 = (v6392 ^ v6388)
  t107 = (v6394 * v6316)
  t108 = (v6405 * v6364)
  t109 = (v6411 ^ v6160)
  t110 = (v6413 ^ v6407)
  t111 = (v6351 * v6364)
  t112 = (v6431 - v6427)
  t113 = extract<63:56>(v2048)
  t114 = extract<55:48>(v2048)
  t115 = extract<47:40>(v2048)
  t116 = extract<39:32>(v2048)
  t117 = extract<31:24>(v2048)
  t118 = extract<23:16>(v2048)
  t119 = extract<15:8>(v2048)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2054)
  t128 = extract<55:48>(v2054)
  t129 = extract<47:40>(v2054)
  t130 = extract<39:32>(v2054)
  t131 = extract<31:24>(v2054)
  t132 = extract<23:16>(v2054)
  t133 = extract<15:8>(v2054)
  t134 = extract<63:56>(v2058)
  t135 = extract<55:48>(v2058)
  t136 = extract<47:40>(v2058)
  t137 = extract<39:32>(v2058)
  t138 = extract<31:24>(v2058)
  t139 = extract<23:16>(v2058)
  t140 = extract<15:8>(v2058)
  t141 = extract<63:56>(v2056)
  t142 = extract<55:48>(v2056)
  t143 = extract<47:40>(v2056)
  t144 = extract<39:32>(v2056)
  t145 = extract<31:24>(v2056)
  t146 = extract<23:16>(v2056)
  t147 = extract<15:8>(v2056)
  t148 = extract<63:56>(v2051)
  t149 = extract<55:48>(v2051)
  t150 = extract<47:40>(v2051)
  t151 = extract<39:32>(v2051)
  t152 = extract<31:24>(v2051)
  t153 = extract<23:16>(v2051)
  t154 = extract<15:8>(v2051)
  t155 = extract<63:56>(v2053)
  t156 = extract<55:48>(v2053)
  t157 = extract<47:40>(v2053)
  t158 = extract<39:32>(v2053)
  t159 = extract<31:24>(v2053)
  t160 = extract<23:16>(v2053)
  t161 = extract<15:8>(v2053)
  t162 = extract<63:56>(v2055)
  t163 = extract<55:48>(v2055)
  t164 = extract<47:40>(v2055)
  t165 = extract<39:32>(v2055)
  t166 = extract<31:24>(v2055)
  t167 = extract<23:16>(v2055)
  t168 = extract<15:8>(v2055)
  t169 = extract<63:56>(v2057)
  t170 = extract<55:48>(v2057)
  t171 = extract<47:40>(v2057)
  t172 = extract<39:32>(v2057)
  t173 = extract<31:24>(v2057)
  t174 = extract<23:16>(v2057)
  t175 = extract<15:8>(v2057)
  t176 = extract<63:56>(v2403)
  t177 = extract<55:48>(v2403)
  t178 = extract<47:40>(v2403)
  t179 = extract<39:32>(v2403)
  t180 = extract<31:24>(v2403)
  t181 = extract<23:16>(v2403)
  t182 = extract<15:8>(v2403)
  t183 = extract<63:56>(v2059)
  t184 = extract<55:48>(v2059)
  t185 = extract<47:40>(v2059)
  t186 = extract<39:32>(v2059)
  t187 = extract<31:24>(v2059)
  t188 = extract<23:16>(v2059)
  t189 = extract<15:8>(v2059)
  t190 = extract<63:56>(v2049)
  t191 = extract<55:48>(v2049)
  t192 = extract<47:40>(v2049)
  t193 = extract<39:32>(v2049)
  t194 = extract<31:24>(v2049)
  t195 = extract<23:16>(v2049)
  t196 = extract<15:8>(v2049)
  t197 = extract<63:56>(v2933)
  t198 = extract<55:48>(v2933)
  t199 = extract<47:40>(v2933)
  t200 = extract<39:32>(v2933)
  t201 = extract<31:24>(v2933)
  t202 = extract<23:16>(v2933)
  t203 = extract<15:8>(v2933)
  t204 = extract<63:56>(v3648)
  t205 = extract<55:48>(v3648)
  t206 = extract<47:40>(v3648)
  t207 = extract<39:32>(v3648)
  t208 = extract<31:24>(v3648)
  t209 = extract<23:16>(v3648)
  t210 = extract<15:8>(v3648)
  t211 = extract<63:56>(v3674)
  t212 = extract<55:48>(v3674)
  t213 = extract<47:40>(v3674)
  t214 = extract<39:32>(v3674)
  t215 = extract<31:24>(v3674)
  t216 = extract<23:16>(v3674)
  t217 = extract<15:8>(v3674)
  t218 = extract<63:56>(v3687)
  t219 = extract<55:48>(v3687)
  t220 = extract<47:40>(v3687)
  t221 = extract<39:32>(v3687)
  t222 = extract<31:24>(v3687)
  t223 = extract<23:16>(v3687)
  t224 = extract<15:8>(v3687)
  t225 = extract<63:56>(v3700)
  t226 = extract<55:48>(v3700)
  t227 = extract<47:40>(v3700)
  t228 = extract<39:32>(v3700)
  t229 = extract<31:24>(v3700)
  t230 = extract<23:16>(v3700)
  t231 = extract<15:8>(v3700)
  t232 = extract<63:56>(v3713)
  t233 = extract<55:48>(v3713)
  t234 = extract<47:40>(v3713)
  t235 = extract<39:32>(v3713)
  t236 = extract<31:24>(v3713)
  t237 = extract<23:16>(v3713)
  t238 = extract<15:8>(v3713)
  t239 = (extract<31:0>(v4179) & 0x1)
  t240 = extract<63:56>(v4222)
  t241 = extract<55:48>(v4222)
  t242 = extract<47:40>(v4222)
  t243 = extract<39:32>(v4222)
  t244 = extract<31:24>(v4221)
  t245 = extract<23:16>(v4221)
  t246 = extract<15:8>(v4221)
  t247 = extract<63:56>(v4251)
  t248 = extract<55:48>(v4251)
  t249 = extract<47:40>(v4251)
  t250 = extract<39:32>(v4251)
  t251 = extract<31:24>(v4251)
  t252 = extract<23:16>(v4251)
  t253 = extract<15:8>(v4251)
  t254 = extract<63:56>(v5245)
  t255 = extract<55:48>(v5245)
  t256 = extract<47:40>(v5245)
  t257 = extract<39:32>(v5245)
  t258 = extract<31:24>(v5245)
  t259 = extract<23:16>(v5245)
  t260 = extract<15:8>(v5245)
  t261 = extract<63:56>(v5278)
  t262 = extract<55:48>(v5278)
  t263 = extract<47:40>(v5278)
  t264 = extract<39:32>(v5278)
  t265 = extract<31:24>(v5278)
  t266 = extract<23:16>(v5278)
  t267 = extract<15:8>(v5278)
  t268 = extract<63:56>(v5298)
  t269 = extract<55:48>(v5298)
  t270 = extract<47:40>(v5298)
  t271 = extract<39:32>(v5298)
  t272 = extract<31:24>(v5298)
  t273 = extract<23:16>(v5298)
  t274 = extract<15:8>(v5298)
  t275 = extract<63:56>(v5253)
  t276 = extract<55:48>(v5253)
  t277 = extract<47:40>(v5253)
  t278 = extract<39:32>(v5253)
  t279 = extract<31:24>(v5253)
  t280 = extract<23:16>(v5253)
  t281 = extract<15:8>(v5253)
  t282 = extract<63:56>(v5426)
  t283 = extract<55:48>(v5426)
  t284 = extract<47:40>(v5426)
  t285 = extract<39:32>(v5426)
  t286 = extract<31:24>(v5426)
  t287 = extract<23:16>(v5426)
  t288 = extract<15:8>(v5426)
  t289 = extract<63:56>(v5769)
  t290 = extract<55:48>(v5769)
  t291 = extract<47:40>(v5769)
  t292 = extract<39:32>(v5769)
  t293 = extract<31:24>(v5769)
  t294 = extract<23:16>(v5769)
  t295 = extract<15:8>(v5769)
  t296 = extract<63:56>(v5806)
  t297 = extract<55:48>(v5806)
  t298 = extract<47:40>(v5806)
  t299 = extract<39:32>(v5806)
  t300 = extract<31:24>(v5806)
  t301 = extract<23:16>(v5806)
  t302 = extract<15:8>(v5806)
  t303 = extract<63:56>(v5901)
  t304 = extract<55:48>(v5901)
  t305 = extract<47:40>(v5901)
  t306 = extract<39:32>(v5901)
  t307 = extract<31:24>(v5901)
  t308 = extract<23:16>(v5901)
  t309 = extract<15:8>(v5901)
  t310 = extract<63:56>(v5995)
  t311 = extract<55:48>(v5995)
  t312 = extract<47:40>(v5995)
  t313 = extract<39:32>(v5995)
  t314 = extract<31:24>(v5995)
  t315 = extract<23:16>(v5995)
  t316 = extract<15:8>(v5995)
  t317 = extract<63:56>(v6166)
  t318 = extract<55:48>(v6166)
  t319 = extract<47:40>(v6166)
  t320 = extract<39:32>(v6166)
  t321 = extract<31:24>(v6166)
  t322 = extract<23:16>(v6166)
  t323 = extract<15:8>(v6166)
  t324 = extract<63:56>(v6142)
  t325 = extract<55:48>(v6142)
  t326 = extract<47:40>(v6142)
  t327 = extract<39:32>(v6142)
  t328 = extract<31:24>(v6142)
  t329 = extract<23:16>(v6142)
  t330 = extract<15:8>(v6142)
  t331 = extract<63:56>(v6164)
  t332 = extract<55:48>(v6164)
  t333 = extract<47:40>(v6164)
  t334 = extract<39:32>(v6164)
  t335 = extract<31:24>(v6164)
  t336 = extract<23:16>(v6164)
  t337 = extract<15:8>(v6164)
  t338 = extract<63:56>(v6140)
  t339 = extract<55:48>(v6140)
  t340 = extract<47:40>(v6140)
  t341 = extract<39:32>(v6140)
  t342 = extract<31:24>(v6140)
  t343 = extract<23:16>(v6140)
  t344 = extract<15:8>(v6140)
  t345 = extract<63:56>(v6150)
  t346 = extract<55:48>(v6150)
  t347 = extract<47:40>(v6150)
  t348 = extract<39:32>(v6150)
  t349 = extract<31:24>(v6150)
  t350 = extract<23:16>(v6150)
  t351 = extract<15:8>(v6150)
  t352 = extract<63:56>(v6182)
  t353 = extract<55:48>(v6182)
  t354 = extract<47:40>(v6182)
  t355 = extract<39:32>(v6182)
  t356 = extract<31:24>(v6182)
  t357 = extract<23:16>(v6182)
  t358 = extract<15:8>(v6182)
  t359 = extract<63:56>(v6172)
  t360 = extract<55:48>(v6172)
  t361 = extract<47:40>(v6172)
  t362 = extract<39:32>(v6172)
  t363 = extract<31:24>(v6172)
  t364 = extract<23:16>(v6172)
  t365 = extract<15:8>(v6172)
  t366 = extract<63:56>(v6180)
  t367 = extract<55:48>(v6180)
  t368 = extract<47:40>(v6180)
  t369 = extract<39:32>(v6180)
  t370 = extract<31:24>(v6180)
  t371 = extract<23:16>(v6180)
  t372 = extract<15:8>(v6180)
  t373 = extract<7:0>(v6433)
  t374 = (0x2 * extract<7:0>(v6433))
  t375 = (0x3 * extract<7:0>(v6433))
  t376 = (0x4 * extract<7:0>(v6433))
  t377 = (0x5 * extract<7:0>(v6433))
  t378 = (0x6 * extract<7:0>(v6433))
  t379 = (0x7 * extract<7:0>(v6433))
  t380 = (0x8 * extract<7:0>(v6433))
  t381 = (0x9 * extract<7:0>(v6433))
  t382 = (0xa * extract<7:0>(v6433))
  t383 = (0xb * extract<7:0>(v6433))
  t384 = (0xc * extract<7:0>(v6433))
  t385 = (0xd * extract<7:0>(v6433))
  t386 = (0xe * extract<7:0>(v6433))
  t387 = (0xf * extract<7:0>(v6433))
  t388 = (0x10 * extract<7:0>(v6433))
  t389 = (0x11 * extract<7:0>(v6433))
  t390 = (0x12 * extract<7:0>(v6433))
  t391 = (0x13 * extract<7:0>(v6433))
  t392 = (0x14 * extract<7:0>(v6433))
  t393 = (0x15 * extract<7:0>(v6433))
  t394 = (0x16 * extract<7:0>(v6433))
  t395 = (0x17 * extract<7:0>(v6433))
  t396 = (0x18 * extract<7:0>(v6433))
  t397 = (0x19 * extract<7:0>(v6433))
  t398 = (0x1a * extract<7:0>(v6433))
  t399 = (0x1b * extract<7:0>(v6433))
  t400 = (0x1c * extract<7:0>(v6433))
  t401 = (0x1d * extract<7:0>(v6433))
  t402 = (0x1e * extract<7:0>(v6433))
  t403 = (0x1f * extract<7:0>(v6433))
  t404 = (0x20 * extract<7:0>(v6433))
  t405 = (0x21 * extract<7:0>(v6433))
  t406 = (0x22 * extract<7:0>(v6433))
  t407 = (0x23 * extract<7:0>(v6433))
  t408 = (0x24 * extract<7:0>(v6433))
  t409 = (0x25 * extract<7:0>(v6433))
  t410 = (0x26 * extract<7:0>(v6433))
  t411 = (0x27 * extract<7:0>(v6433))
  t412 = (0x28 * extract<7:0>(v6433))
  t413 = (0x29 * extract<7:0>(v6433))
  t414 = (0x2a * extract<7:0>(v6433))
  t415 = (0x2b * extract<7:0>(v6433))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14268960d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412e92b9: mov rbp, rsp
    rbp = v2770;

    // 0x1412e92c3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1412e92cb: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1412e9307: mov r13, r8
    r13 = v2841;

    // 0x1412e9320: mov r15, rdi
    r15 = v2822;

    // 0x1412e9330: mov rdi, rsi
    rdi = v2874;

    // 0x1412e9364: xor rdi, qword ptr [r12 + 0x158]
    rdi = t1;

    // 0x1412e9370: add rdx, r8
    rdx = v2906;

    // 0x1412e9394: mov r8, rsi
    r8 = v2874;

    // 0x1412e93a7: mov r8, rdi
    r8 = v2999;

    // 0x1412e93aa: imul r8, r14
    r8 = v3007;

    // 0x1412e93d7: imul r11, r13
    r11 = v3040;

    // 0x1412e93e9: add r9, rdi
    r9 = v3099;

    // 0x1412e9409: mov rsi, rdi
    rsi = v3134;

    // 0x1412e940c: imul rsi, r14
    rsi = v3142;

    // 0x1412e9437: imul r11, r13
    r11 = v3175;

    // 0x1412e944b: add r10, rdi
    r10 = v3234;

    // 0x1412e947c: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1412e949b: imul rdi, r13
    rdi = v3289;

    // 0x1412e94a2: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1412e94b4: mov rdi, rax
    rdi = v3340;

    // 0x1412e94b7: xor rdi, rsi
    rdi = v3342;

    // 0x1412e94be: mov rcx, rdi
    rcx = v3353;

    // 0x1412e94c5: mov r8, rdi
    r8 = v3353;

    // 0x1412e94dc: mov rbx, r12
    rbx = v2673;

    // 0x1412e94df: mov r12, rax
    r12 = v3340;

    // 0x1412e94e2: xor r12, r15
    r12 = v3389;

    // 0x1412e94e9: mov rcx, r12
    rcx = v3402;

    // 0x1412e94f0: mov rdi, r12
    rdi = v3402;

    // 0x1412e94f7: shr rdi, cl
    rdi = v3417;

    // 0x1412e9512: mov r12, rax
    r12 = v3340;

    // 0x1412e9515: xor r12, r15
    r12 = v3453;

    // 0x1412e951c: mov rcx, r12
    rcx = v3464;

    // 0x1412e9523: mov r13, r12
    r13 = v3464;

    // 0x1412e955b: mov r12, rax
    r12 = v3340;

    // 0x1412e9562: xor r12, r15
    r12 = v3530;

    // 0x1412e9569: mov rcx, r12
    rcx = v3552;

    // 0x1412e9570: mov r13, r12
    r13 = v3552;

    // 0x1412e959b: mov rcx, qword ptr [rbx]
    rcx = v2710;

    // 0x1412e95a2: mov r13, qword ptr [rbx + 8]
    r13 = v2048;

    // 0x1412e95a6: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x1412e95b9: mov rcx, qword ptr [rbx + 0x88]
    rcx = v2058;

    // 0x1412e95c7: mov rcx, qword ptr [rbx + 0xe8]
    rcx = v2051;

    // 0x1412e95d5: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x1412e95e3: mov rcx, qword ptr [rbx + 0x170]
    rcx = v2049;

    // 0x1412e9623: xor rax, rdx
    rax = v3758;

    // 0x1412e962a: mov rcx, rax
    rcx = v3767;

    // 0x1412e9631: mov r12, rax
    r12 = v3767;

    // 0x1412e9638: shr r12, cl
    r12 = v3782;

    // 0x1412e9665: mov r8, rdx
    r8 = v3844;

    // 0x1412e9672: mov rdi, r13
    rdi = v3646;

    // 0x1412e9675: xor rdi, rdx
    rdi = t2;

    // 0x1412e9678: imul rdi, rdx
    rdi = t3;

    // 0x1412e967c: mov rcx, rdi
    rcx = v3859;

    // 0x1412e967f: shr rcx, 0x3c
    rcx = t4;

    // 0x1412e9683: mov r9, rdi
    r9 = v3859;

    // 0x1412e9686: shr r9, 0x20
    r9 = t5;

    // 0x1412e968a: shr r9, cl
    r9 = t6;

    // 0x1412e9694: xor r9, rdi
    r9 = t7;

    // 0x1412e9697: imul r9, rdx
    r9 = t8;

    // 0x1412e96a5: mov r10, r13
    r10 = v3646;

    // 0x1412e96a8: xor r10, rdi
    r10 = t9;

    // 0x1412e96ab: imul r10, rdi
    r10 = t10;

    // 0x1412e96af: mov rcx, r10
    rcx = v3928;

    // 0x1412e96b2: shr rcx, 0x3c
    rcx = t11;

    // 0x1412e96b6: mov rdx, r10
    rdx = v3928;

    // 0x1412e96b9: shr rdx, 0x20
    rdx = t12;

    // 0x1412e96bd: shr rdx, cl
    rdx = t13;

    // 0x1412e96c0: xor rdx, r10
    rdx = t14;

    // 0x1412e96c3: imul rdx, rdi
    rdx = t15;

    // 0x1412e96c7: xor r9, rdx
    r9 = t16;

    // 0x1412e96d4: xor rdi, r9
    rdi = t17;

    // 0x1412e96e1: mov r11, r13
    r11 = v3646;

    // 0x1412e96e4: xor r11, r10
    r11 = t18;

    // 0x1412e96e7: imul r11, r10
    r11 = t19;

    // 0x1412e96eb: mov rcx, r11
    rcx = v3995;

    // 0x1412e96ee: shr rcx, 0x3c
    rcx = t20;

    // 0x1412e96f2: mov r9, r11
    r9 = v3995;

    // 0x1412e96f5: shr r9, 0x20
    r9 = t21;

    // 0x1412e96f9: shr r9, cl
    r9 = t22;

    // 0x1412e96fc: xor r9, r11
    r9 = t23;

    // 0x1412e96ff: imul r9, r10
    r9 = t24;

    // 0x1412e9703: xor r9, rdx
    r9 = t25;

    // 0x1412e9710: mov r11, r13
    r11 = v3646;

    // 0x1412e9713: xor r11, r10
    r11 = t26;

    // 0x1412e9716: imul r11, r10
    r11 = t27;

    // 0x1412e971a: mov rcx, r11
    rcx = v4053;

    // 0x1412e971d: shr rcx, 0x3c
    rcx = t28;

    // 0x1412e9721: mov r15, r11
    r15 = v4053;

    // 0x1412e9724: shr r15, 0x20
    r15 = t29;

    // 0x1412e9728: shr r15, cl
    r15 = t30;

    // 0x1412e9735: xor rcx, r9
    rcx = t31;

    // 0x1412e9738: or rcx, rdi
    rcx = t32;

    // 0x1412e973b: xor r15, r11
    r15 = t33;

    // 0x1412e973e: imul r15, r10
    r15 = t34;

    // 0x1412e9742: xor r15, rdx
    r15 = t35;

    // 0x1412e974f: xor rdi, r15
    rdi = t36;

    // 0x1412e9756: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2794;

    // 0x1412e976d: sub r9, rsi
    r9 = v4151;

    // 0x1412e9770: imul r9, rax
    r9 = v4153;

    // 0x1412e9777: or rdi, rcx
    rdi = t37;

    // 0x1412e977a: sete r8b
    r8 = t38;

    // 0x1412e9788: mov r10, r13
    r10 = v3646;

    // 0x1412e978b: xor r10, rdi
    r10 = t39;

    // 0x1412e978e: imul r10, rdi
    r10 = t40;

    // 0x1412e9792: mov rcx, r10
    rcx = v4192;

    // 0x1412e9795: shr rcx, 0x3c
    rcx = t41;

    // 0x1412e9799: mov r11, r10
    r11 = v4192;

    // 0x1412e979c: shr r11, 0x20
    r11 = t42;

    // 0x1412e97a0: shr r11, cl
    r11 = t43;

    // 0x1412e97a3: and r8d, r14d
    r8 = t44;

    // 0x1412e97aa: xor r11, r10
    r11 = t45;

    // 0x1412e97ad: imul r11, rdi
    r11 = t46;

    // 0x1412e97b1: xor r11, rdx
    r11 = t47;

    // 0x1412e97bb: add r9, rsi
    r9 = v4161;

    // 0x1412e97be: mov rax, r11
    rax = v4251;

    // 0x1412e97c1: sub rax, r9
    rax = t48;

    // 0x1412e97ce: add r11, rax
    r11 = t49;

    // 0x1412e97d1: imul r11, r8
    r11 = t50;

    // 0x1412e97d5: add r11, r9
    r11 = t51;

    // 0x1412e97e2: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3661;

    // 0x1412e97e6: mov rax, rdi
    rax = v4311;

    // 0x1412e97f0: mov rcx, rax
    rcx = v4322;

    // 0x1412e97f7: mov rdx, rax
    rdx = v4322;

    // 0x1412e980e: mov r10, rdi
    r10 = v4311;

    // 0x1412e9818: mov rcx, r10
    rcx = v4369;

    // 0x1412e981f: mov rax, r10
    rax = v4369;

    // 0x1412e9841: mov r9, rdi
    r9 = v4311;

    // 0x1412e984b: mov rcx, r9
    rcx = v4431;

    // 0x1412e9852: mov r10, r9
    r10 = v4431;

    // 0x1412e9869: mov r14, rcx
    r14 = v4462;

    // 0x1412e988a: mov r10, rcx
    r10 = v4502;

    // 0x1412e989e: mov rsi, rdi
    rsi = v4311;

    // 0x1412e98a1: mov r8, rdi
    r8 = v4311;

    // 0x1412e98ab: mov rcx, rsi
    rcx = v4535;

    // 0x1412e98b2: mov r9, rsi
    r9 = v4535;

    // 0x1412e98d3: mov rsi, rcx
    rsi = v4584;

    // 0x1412e98dd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2843;

    // 0x1412e98ef: sub rdi, r11
    rdi = t52;

    // 0x1412e98f9: imul rdi, rcx
    rdi = v4617;

    // 0x1412e98fd: mov rcx, r10
    rcx = v4509;

    // 0x1412e9921: mov r9, r8
    r9 = v4526;

    // 0x1412e992b: mov rcx, r9
    rcx = v4691;

    // 0x1412e9932: mov r14, r9
    r14 = v4691;

    // 0x1412e9946: mov rax, r14
    rax = v4731;

    // 0x1412e9949: sub rax, r11
    rax = t53;

    // 0x1412e994c: sub rax, rdi
    rax = t54;

    // 0x1412e9959: add rsi, rax
    rsi = t55;

    // 0x1412e9966: mov r8, qword ptr [rbp - 0x18]
    r8 = v3340;

    // 0x1412e996a: mov r15, r8
    r15 = v4768;

    // 0x1412e996d: xor r15, r10
    r15 = v4766;

    // 0x1412e9974: mov rcx, r15
    rcx = v4779;

    // 0x1412e997b: mov r9, r15
    r9 = v4779;

    // 0x1412e998f: mov rax, r8
    rax = v4768;

    // 0x1412e9992: xor rax, r12
    rax = v4808;

    // 0x1412e9999: mov rcx, rax
    rcx = v4819;

    // 0x1412e99a0: mov rdx, rax
    rdx = v4819;

    // 0x1412e99d2: mov r9, r8
    r9 = v4768;

    // 0x1412e99d5: xor r9, rax
    r9 = v4886;

    // 0x1412e99dc: mov rcx, r9
    rcx = v4897;

    // 0x1412e99e3: mov r15, r9
    r15 = v4897;

    // 0x1412e9a08: mov r12, qword ptr [rbp - 0x10]
    r12 = v2868;

    // 0x1412e9a12: lea r9, [rdi + rsi]
    r9 = v4638;

    // 0x1412e9a16: add r9, r11
    r9 = t56;

    // 0x1412e9a23: sub r15, r9
    r15 = t57;

    // 0x1412e9a44: mov rax, r8
    rax = v4768;

    // 0x1412e9a47: xor rax, r10
    rax = v5021;

    // 0x1412e9a4e: mov rcx, rax
    rcx = v5032;

    // 0x1412e9a55: mov r12, rax
    r12 = v5032;

    // 0x1412e9a83: mov r12, rcx
    r12 = v5095;

    // 0x1412e9a90: xor r8, rax
    r8 = v5104;

    // 0x1412e9a97: mov rcx, r8
    rcx = v5113;

    // 0x1412e9a9e: mov r10, r8
    r10 = v5113;

    // 0x1412e9ab2: sub r10, r11
    r10 = t58;

    // 0x1412e9ab5: sub r10, rdi
    r10 = t59;

    // 0x1412e9ab8: sub r10, rsi
    r10 = v5168;

    // 0x1412e9abb: sub r10, r15
    r10 = v5176;

    // 0x1412e9ac8: add rax, r10
    rax = t60;

    // 0x1412e9acb: mov r8, qword ptr [rbp - 0x60]
    r8 = v3633;

    // 0x1412e9acf: add r9, r8
    r9 = t61;

    // 0x1412e9ad2: add r9, r15
    r9 = v5204;

    // 0x1412e9adf: add rcx, r9
    rcx = t62;

    // 0x1412e9aea: add rcx, rax
    rcx = v5222;

    // 0x1412e9aed: mov r15, rcx
    r15 = v5245;

    // 0x1412e9af4: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2933;

    // 0x1412e9af8: sub r13, rcx
    r13 = t63;

    // 0x1412e9afb: mov rax, qword ptr [rbp - 0x40]
    rax = v4133;

    // 0x1412e9aff: or rax, qword ptr [rbp - 0x68]
    rax = t64;

    // 0x1412e9b07: mov rdx, rax
    rdx = v5278;

    // 0x1412e9b0a: or rdx, qword ptr [rbp - 0x50]
    rdx = v5296;

    // 0x1412e9b12: mov rax, rdx
    rax = v5298;

    // 0x1412e9b15: imul rax, r13
    rax = t65;

    // 0x1412e9b19: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3728;

    // 0x1412e9b1d: sub rdx, rcx
    rdx = t66;

    // 0x1412e9b20: add rcx, rax
    rcx = t67;

    // 0x1412e9b23: sub rdx, rax
    rdx = t68;

    // 0x1412e9b26: sub r13, rax
    r13 = t69;

    // 0x1412e9b29: mov r11, qword ptr [rbp - 0x88]
    r11 = v4662;

    // 0x1412e9b30: mov rax, r11
    rax = v5356;

    // 0x1412e9b33: or rax, qword ptr [rbp - 0x48]
    rax = v4625;

    // 0x1412e9b3b: imul rdx, rax
    rdx = v5340;

    // 0x1412e9b3f: add rcx, rdx
    rcx = t70;

    // 0x1412e9b42: sub r13, rdx
    r13 = t71;

    // 0x1412e9b45: mov rax, r12
    rax = v5102;

    // 0x1412e9b48: mov r12, qword ptr [rbp - 0x80]
    r12 = v4988;

    // 0x1412e9b4c: or rax, r12
    rax = v5400;

    // 0x1412e9b53: mov rdi, rax
    rdi = v5402;

    // 0x1412e9b5a: add r13, rcx
    r13 = v5382;

    // 0x1412e9b5d: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4584;

    // 0x1412e9b6b: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2794;

    // 0x1412e9b73: mov r9, qword ptr [rbp - 0x70]
    r9 = v3743;

    // 0x1412e9b77: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3648;

    // 0x1412e9b7e: sub rbx, r9
    rbx = v5451;

    // 0x1412e9b81: mov dl, byte ptr [rbp - 1]
    rdx = t72;

    // 0x1412e9b8d: mov r10, qword ptr [rbp - 0x78]
    r10 = v3391;

    // 0x1412e9ba3: or r15, rdi
    r15 = v5413;

    // 0x1412e9ba6: mov rax, rbx
    rax = v5453;

    // 0x1412e9bad: add rax, r9
    rax = v5449;

    // 0x1412e9bc1: mov rax, r8
    rax = v5202;

    // 0x1412e9bd7: mov rdx, r11
    rdx = v5356;

    // 0x1412e9bde: sub rax, r8
    rax = v5562;

    // 0x1412e9bfc: mov rax, qword ptr [rbp - 0x50]
    rax = v3888;

    // 0x1412e9c0e: add rbx, r14
    rbx = v5624;

    // 0x1412e9c11: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5278;

    // 0x1412e9c15: imul rbx, rdi
    rbx = t73;

    // 0x1412e9c19: sub r14, rbx
    r14 = t74;

    // 0x1412e9c26: add r10, r14
    r10 = t75;

    // 0x1412e9c29: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4625;

    // 0x1412e9c2d: imul r10, rcx
    r10 = v5650;

    // 0x1412e9c31: sub r14, r10
    r14 = t76;

    // 0x1412e9c3e: add rsi, r14
    rsi = t77;

    // 0x1412e9c45: mov r13, rdx
    r13 = v5588;

    // 0x1412e9c48: sub r14, rsi
    r14 = v5664;

    // 0x1412e9c55: add rdx, r14
    rdx = t78;

    // 0x1412e9c5c: or r12, rcx
    r12 = v5658;

    // 0x1412e9c5f: or r12, r13
    r12 = v5710;

    // 0x1412e9c62: or r12, rdi
    r12 = t79;

    // 0x1412e9c73: or rax, qword ptr [rbp - 0x10]
    rax = v5102;

    // 0x1412e9c77: or rax, r12
    rax = v5724;

    // 0x1412e9c7a: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3661;

    // 0x1412e9c7e: mov r12, rcx
    r12 = v5751;

    // 0x1412e9c81: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3743;

    // 0x1412e9c85: sub r12, rdi
    r12 = v5753;

    // 0x1412e9c88: imul rax, r12
    rax = t80;

    // 0x1412e9c8c: add rax, rdi
    rax = v5765;

    // 0x1412e9c8f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3391;

    // 0x1412e9c97: mov rax, qword ptr [rbp - 0xc0]
    rax = v3687;

    // 0x1412e9c9e: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3700;

    // 0x1412e9ca5: sub rax, r12
    rax = t81;

    // 0x1412e9cac: add rax, r12
    rax = v5792;

    // 0x1412e9cb6: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3713;

    // 0x1412e9cbd: sub r12, rcx
    r12 = t82;

    // 0x1412e9cc0: mov r15, qword ptr [rbp - 0xd0]
    r15 = v3674;

    // 0x1412e9cc7: sub r15, rcx
    r15 = t83;

    // 0x1412e9cca: mov rax, rcx
    rax = v5751;

    // 0x1412e9ccd: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5298;

    // 0x1412e9cd1: imul rcx, r12
    rcx = t84;

    // 0x1412e9cd5: sub r15, rcx
    r15 = t85;

    // 0x1412e9cd8: imul r15, qword ptr [rbp - 0x30]
    r15 = v5853;

    // 0x1412e9cdd: add rax, rcx
    rax = t86;

    // 0x1412e9ce0: sub r12, rcx
    r12 = t87;

    // 0x1412e9ce3: add rax, r15
    rax = t88;

    // 0x1412e9ce6: sub r12, r15
    r12 = t89;

    // 0x1412e9cee: add r12, rax
    r12 = v5881;

    // 0x1412e9cf1: mov rcx, rdi
    rcx = v5777;

    // 0x1412e9cfb: add r8, r9
    r8 = v5553;

    // 0x1412e9d0b: add rax, r11
    rax = v5932;

    // 0x1412e9d1f: add rax, qword ptr [rbp - 0xa8]
    rax = t90;

    // 0x1412e9d26: imul rax, qword ptr [rbp - 0x68]
    rax = t91;

    // 0x1412e9d2b: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3297;

    // 0x1412e9d32: mov r9, qword ptr [rbp - 0x60]
    r9 = v3633;

    // 0x1412e9d46: add rdi, rax
    rdi = t92;

    // 0x1412e9d50: mov r12, rcx
    r12 = v5909;

    // 0x1412e9d53: sub r14, rdx
    r14 = v5688;

    // 0x1412e9d60: add rax, r14
    rax = t93;

    // 0x1412e9d68: add r13, r8
    r13 = v5973;

    // 0x1412e9d6b: add r13, rbx
    r13 = t94;

    // 0x1412e9d6e: add r13, r10
    r13 = t95;

    // 0x1412e9d71: add r13, rsi
    r13 = v6054;

    // 0x1412e9d74: add r13, rdx
    r13 = v6062;

    // 0x1412e9d77: add r13, rax
    r13 = v6070;

    // 0x1412e9d84: add rax, r13
    rax = t96;

    // 0x1412e9d87: add rax, qword ptr [rbp - 0x20]
    rax = t97;

    // 0x1412e9d92: pop rbp
    rbp = v2057;

    // 0x1403f5211: mov rsp, r12
    rsp = v6014;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5426;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5532;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v5769;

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
    r9 = v5806;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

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
    rdx = v5901;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14003c5bf: mov r14, r8
    r14 = v6136;

    // 0x14003c5c2: mov rsi, rdx
    rsi = v6186;

    // 0x14003c5c5: mov r15, rcx
    r15 = v6130;

    // 0x14003c5d2: mov rdx, r9
    rdx = v6160;

    // 0x14003c5d5: imul rdx, rax
    rdx = t98;

    // 0x14003c5d9: mov rdi, rdx
    rdi = v6322;

    // 0x14003c5dc: shr rdi, 0x20
    rdi = t99;

    // 0x14003c5e0: mov rcx, rdx
    rcx = v6322;

    // 0x14003c5e3: shr rcx, 0x3c
    rcx = t100;

    // 0x14003c5e7: shr rdi, cl
    rdi = t101;

    // 0x14003c5f4: xor rdi, rdx
    rdi = t102;

    // 0x14003c5f7: imul rdi, rax
    rdi = t103;

    // 0x14003c5fb: xor rdi, r9
    rdi = t104;

    // 0x14003c60f: imul rax, rdi
    rax = t105;

    // 0x14003c61d: xor rdx, rax
    rdx = t106;

    // 0x14003c620: imul rdx, r15
    rdx = t107;

    // 0x14003c62e: imul rax, rdi
    rax = t108;

    // 0x14003c63c: xor rbp, r9
    rbp = t109;

    // 0x14003c63f: xor rbp, rax
    rbp = t110;

    // 0x14003c642: imul r12, rdi
    r12 = t111;

    // 0x14003c64d: sub rax, r12
    rax = t112;

    // 0x14003c650: mov rcx, rbp
    rcx = v6420;

    // 0x14003c653: mov r8, rsi
    r8 = v6314;

    // 0x14003c656: call rax
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee77 = t120;
    *(uint8_t*)0x7fff001fee76 = t121;
    *(uint8_t*)0x7fff001fee75 = t122;
    *(uint8_t*)0x7fff001fee74 = t123;
    *(uint8_t*)0x7fff001fee73 = t124;
    *(uint8_t*)0x7fff001fee72 = t125;
    *(uint8_t*)0x7fff001fee71 = t126;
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
    *(uint8_t*)0x7fff001fee97 = t127;
    *(uint8_t*)0x7fff001fee96 = t128;
    *(uint8_t*)0x7fff001fee95 = t129;
    *(uint8_t*)0x7fff001fee94 = t130;
    *(uint8_t*)0x7fff001fee93 = t131;
    *(uint8_t*)0x7fff001fee92 = t132;
    *(uint8_t*)0x7fff001fee91 = t133;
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
    *(uint8_t*)0x7fff001feecf = t134;
    *(uint8_t*)0x7fff001feece = t135;
    *(uint8_t*)0x7fff001feecd = t136;
    *(uint8_t*)0x7fff001feecc = t137;
    *(uint8_t*)0x7fff001feecb = t138;
    *(uint8_t*)0x7fff001feeca = t139;
    *(uint8_t*)0x7fff001feec9 = t140;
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
    *(uint8_t*)0x7fff001fee27 = t141;
    *(uint8_t*)0x7fff001fee26 = t142;
    *(uint8_t*)0x7fff001fee25 = t143;
    *(uint8_t*)0x7fff001fee24 = t144;
    *(uint8_t*)0x7fff001fee23 = t145;
    *(uint8_t*)0x7fff001fee22 = t146;
    *(uint8_t*)0x7fff001fee21 = t147;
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
    *(uint8_t*)0x7fff001fef2f = t148;
    *(uint8_t*)0x7fff001fef2e = t149;
    *(uint8_t*)0x7fff001fef2d = t150;
    *(uint8_t*)0x7fff001fef2c = t151;
    *(uint8_t*)0x7fff001fef2b = t152;
    *(uint8_t*)0x7fff001fef2a = t153;
    *(uint8_t*)0x7fff001fef29 = t154;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t155;
    *(uint8_t*)0x7fff001fef3e = t156;
    *(uint8_t*)0x7fff001fef3d = t157;
    *(uint8_t*)0x7fff001fef3c = t158;
    *(uint8_t*)0x7fff001fef3b = t159;
    *(uint8_t*)0x7fff001fef3a = t160;
    *(uint8_t*)0x7fff001fef39 = t161;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t162;
    *(uint8_t*)0x7fff001fef46 = t163;
    *(uint8_t*)0x7fff001fef45 = t164;
    *(uint8_t*)0x7fff001fef44 = t165;
    *(uint8_t*)0x7fff001fef43 = t166;
    *(uint8_t*)0x7fff001fef42 = t167;
    *(uint8_t*)0x7fff001fef41 = t168;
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
    *(uint8_t*)0x7fff001fef67 = t169;
    *(uint8_t*)0x7fff001fef66 = t170;
    *(uint8_t*)0x7fff001fef65 = t171;
    *(uint8_t*)0x7fff001fef64 = t172;
    *(uint8_t*)0x7fff001fef63 = t173;
    *(uint8_t*)0x7fff001fef62 = t174;
    *(uint8_t*)0x7fff001fef61 = t175;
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
    *(uint8_t*)0x7fff001fef97 = t176;
    *(uint8_t*)0x7fff001fef96 = t177;
    *(uint8_t*)0x7fff001fef95 = t178;
    *(uint8_t*)0x7fff001fef94 = t179;
    *(uint8_t*)0x7fff001fef93 = t180;
    *(uint8_t*)0x7fff001fef92 = t181;
    *(uint8_t*)0x7fff001fef91 = t182;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t183;
    *(uint8_t*)0x7fff001fef9e = t184;
    *(uint8_t*)0x7fff001fef9d = t185;
    *(uint8_t*)0x7fff001fef9c = t186;
    *(uint8_t*)0x7fff001fef9b = t187;
    *(uint8_t*)0x7fff001fef9a = t188;
    *(uint8_t*)0x7fff001fef99 = t189;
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
    *(uint8_t*)0x7fff001fefb7 = t190;
    *(uint8_t*)0x7fff001fefb6 = t191;
    *(uint8_t*)0x7fff001fefb5 = t192;
    *(uint8_t*)0x7fff001fefb4 = t193;
    *(uint8_t*)0x7fff001fefb3 = t194;
    *(uint8_t*)0x7fff001fefb2 = t195;
    *(uint8_t*)0x7fff001fefb1 = t196;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140456cb9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14268961e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14268962f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412e92b8: push rbp
    *(uint8_t*)0x7fff001fee37 = t169;
    *(uint8_t*)0x7fff001fee36 = t170;
    *(uint8_t*)0x7fff001fee35 = t171;
    *(uint8_t*)0x7fff001fee34 = t172;
    *(uint8_t*)0x7fff001fee33 = t173;
    *(uint8_t*)0x7fff001fee32 = t174;
    *(uint8_t*)0x7fff001fee31 = t175;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412e92ec: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaffb8410dfd9c9da;

    // 0x1412e9300: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x214b03aeaa2d6d20;

    // 0x1412e9314: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x214b03aeaa2d6d1f;

    // 0x1412e931a: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412e936c: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t197;
    *(uint8_t*)0x7fff001fee06 = t198;
    *(uint8_t*)0x7fff001fee05 = t199;
    *(uint8_t*)0x7fff001fee04 = t200;
    *(uint8_t*)0x7fff001fee03 = t201;
    *(uint8_t*)0x7fff001fee02 = t202;
    *(uint8_t*)0x7fff001fee01 = t203;
    *(uint64_t*)0x7fff001fee00 = v2933;

    // 0x1412e938d: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x4946d96efcecccb0;

    // 0x1412e93de: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2868;

    // 0x1412e9433: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v2843;

    // 0x1412e9458: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x7d;
    *(uint8_t*)0x7fff001fedfe = 0xe9;
    *(uint8_t*)0x7fff001fedfd = 0x33;
    *(uint8_t*)0x7fff001fedfc = 0xe;
    *(uint8_t*)0x7fff001fedfb = 0xb5;
    *(uint8_t*)0x7fff001fedfa = 0xa2;
    *(uint8_t*)0x7fff001fedf9 = 0x34;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x1412e9484: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3297;

    // 0x1412e955e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3340;

    // 0x1412e9597: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v3391;

    // 0x1412e959e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xd3;
    *(uint8_t*)0x7fff001fedd6 = 0x32;
    *(uint8_t*)0x7fff001fedd5 = 0x55;
    *(uint8_t*)0x7fff001fedd4 = 0x95;
    *(uint8_t*)0x7fff001fedd3 = 0x43;
    *(uint8_t*)0x7fff001fedd2 = 0xfe;
    *(uint8_t*)0x7fff001fedd1 = 0x70;
    *(uint64_t*)0x7fff001fedd0 = v3633;

    // 0x1412e95aa: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t204;
    *(uint8_t*)0x7fff001fed86 = t205;
    *(uint8_t*)0x7fff001fed85 = t206;
    *(uint8_t*)0x7fff001fed84 = t207;
    *(uint8_t*)0x7fff001fed83 = t208;
    *(uint8_t*)0x7fff001fed82 = t209;
    *(uint8_t*)0x7fff001fed81 = t210;
    *(uint64_t*)0x7fff001fed80 = v3648;

    // 0x1412e95b5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v3661;

    // 0x1412e95c0: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t211;
    *(uint8_t*)0x7fff001fed66 = t212;
    *(uint8_t*)0x7fff001fed65 = t213;
    *(uint8_t*)0x7fff001fed64 = t214;
    *(uint8_t*)0x7fff001fed63 = t215;
    *(uint8_t*)0x7fff001fed62 = t216;
    *(uint8_t*)0x7fff001fed61 = t217;
    *(uint64_t*)0x7fff001fed60 = v3674;

    // 0x1412e95ce: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t218;
    *(uint8_t*)0x7fff001fed76 = t219;
    *(uint8_t*)0x7fff001fed75 = t220;
    *(uint8_t*)0x7fff001fed74 = t221;
    *(uint8_t*)0x7fff001fed73 = t222;
    *(uint8_t*)0x7fff001fed72 = t223;
    *(uint8_t*)0x7fff001fed71 = t224;
    *(uint64_t*)0x7fff001fed70 = v3687;

    // 0x1412e95dc: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t225;
    *(uint8_t*)0x7fff001fed7e = t226;
    *(uint8_t*)0x7fff001fed7d = t227;
    *(uint8_t*)0x7fff001fed7c = t228;
    *(uint8_t*)0x7fff001fed7b = t229;
    *(uint8_t*)0x7fff001fed7a = t230;
    *(uint8_t*)0x7fff001fed79 = t231;
    *(uint64_t*)0x7fff001fed78 = v3700;

    // 0x1412e95ea: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t232;
    *(uint8_t*)0x7fff001fed6e = t233;
    *(uint8_t*)0x7fff001fed6d = t234;
    *(uint8_t*)0x7fff001fed6c = t235;
    *(uint8_t*)0x7fff001fed6b = t236;
    *(uint8_t*)0x7fff001fed6a = t237;
    *(uint8_t*)0x7fff001fed69 = t238;
    *(uint64_t*)0x7fff001fed68 = v3713;

    // 0x1412e95ff: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3728;

    // 0x1412e9611: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3743;

    // 0x1412e9645: mov qword ptr [rcx + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x3;
    *(uint8_t*)0x7fff001ff009 = 0xc5;
    *(uint64_t*)0x7fff001ff008 = v3332;

    // 0x1412e965f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x71f9312f2c52b47d;

    // 0x1412e9690: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3888;

    // 0x1412e975f: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4133;

    // 0x1412e97a3: and r8d, r14d
    *(bytes<0>*)<sym> = t239;

    // 0x1412e97a6: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t240;
    *(uint8_t*)0x7fff001fedce = t241;
    *(uint8_t*)0x7fff001fedcd = t242;
    *(uint8_t*)0x7fff001fedcc = t243;
    *(uint8_t*)0x7fff001fedcb = t244;
    *(uint8_t*)0x7fff001fedca = t245;
    *(uint8_t*)0x7fff001fedc9 = t246;
    *(uint64_t*)0x7fff001fedc8 = v4222;

    // 0x1412e97b4: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = t247;
    *(uint8_t*)0x7fff001fed8e = t248;
    *(uint8_t*)0x7fff001fed8d = t249;
    *(uint8_t*)0x7fff001fed8c = t250;
    *(uint8_t*)0x7fff001fed8b = t251;
    *(uint8_t*)0x7fff001fed8a = t252;
    *(uint8_t*)0x7fff001fed89 = t253;
    *(uint64_t*)0x7fff001fed88 = v4251;

    // 0x1412e986c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x76;
    *(uint8_t*)0x7fff001fed96 = 0xfd;
    *(uint8_t*)0x7fff001fed95 = 0xb;
    *(uint8_t*)0x7fff001fed94 = 0xa5;
    *(uint8_t*)0x7fff001fed93 = 0x6a;
    *(uint8_t*)0x7fff001fed92 = 0xa1;
    *(uint8_t*)0x7fff001fed91 = 0x4d;
    *(uint64_t*)0x7fff001fed90 = v4462;

    // 0x1412e988d: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x8;
    *(uint8_t*)0x7fff001fed9e = 0xaa;
    *(uint8_t*)0x7fff001fed9d = 0xeb;
    *(uint8_t*)0x7fff001fed9c = 0xb3;
    *(uint8_t*)0x7fff001fed9b = 0x5e;
    *(uint8_t*)0x7fff001fed9a = 0xc6;
    *(uint8_t*)0x7fff001fed99 = 0x53;
    *(uint64_t*)0x7fff001fed98 = v4502;

    // 0x1412e98d6: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa9;
    *(uint8_t*)0x7fff001feda6 = 0xc2;
    *(uint8_t*)0x7fff001feda5 = 0xb6;
    *(uint8_t*)0x7fff001feda4 = 0xba;
    *(uint8_t*)0x7fff001feda3 = 0x77;
    *(uint8_t*)0x7fff001feda2 = 0x4e;
    *(uint8_t*)0x7fff001feda1 = 0xf2;
    *(uint64_t*)0x7fff001feda0 = v4584;

    // 0x1412e98f5: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4625;

    // 0x1412e9910: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4662;

    // 0x1412e9a29: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4988;

    // 0x1412e9a73: cmp r12, rax
    *(bytes<0>*)<sym> = 0x24ec4181a207da0c;

    // 0x1412e9ae2: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5102;

    // 0x1412e9af0: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t254;
    *(uint8_t*)0x7fff001fee16 = t255;
    *(uint8_t*)0x7fff001fee15 = t256;
    *(uint8_t*)0x7fff001fee14 = t257;
    *(uint8_t*)0x7fff001fee13 = t258;
    *(uint8_t*)0x7fff001fee12 = t259;
    *(uint8_t*)0x7fff001fee11 = t260;
    *(uint64_t*)0x7fff001fee10 = v5245;

    // 0x1412e9b03: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t261;
    *(uint8_t*)0x7fff001fedf6 = t262;
    *(uint8_t*)0x7fff001fedf5 = t263;
    *(uint8_t*)0x7fff001fedf4 = t264;
    *(uint8_t*)0x7fff001fedf3 = t265;
    *(uint8_t*)0x7fff001fedf2 = t266;
    *(uint8_t*)0x7fff001fedf1 = t267;
    *(uint64_t*)0x7fff001fedf0 = v5278;

    // 0x1412e9b0e: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t268;
    *(uint8_t*)0x7fff001fee1e = t269;
    *(uint8_t*)0x7fff001fee1d = t270;
    *(uint8_t*)0x7fff001fee1c = t271;
    *(uint8_t*)0x7fff001fee1b = t272;
    *(uint8_t*)0x7fff001fee1a = t273;
    *(uint8_t*)0x7fff001fee19 = t274;
    *(uint64_t*)0x7fff001fee18 = v5298;

    // 0x1412e9b37: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5360;

    // 0x1412e9b56: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5402;

    // 0x1412e9b91: mov qword ptr [r10], r15
    *(uint8_t*)0x7fff001fee47 = t275;
    *(uint8_t*)0x7fff001fee46 = t276;
    *(uint8_t*)0x7fff001fee45 = t277;
    *(uint8_t*)0x7fff001fee44 = t278;
    *(uint8_t*)0x7fff001fee43 = t279;
    *(uint8_t*)0x7fff001fee42 = t280;
    *(uint8_t*)0x7fff001fee41 = t281;
    *(uint64_t*)0x7fff001fee40 = v5253;

    // 0x1412e9b94: mov qword ptr [r10 + 8], r13
    *(uint8_t*)0x7fff001fee4f = t282;
    *(uint8_t*)0x7fff001fee4e = t283;
    *(uint8_t*)0x7fff001fee4d = t284;
    *(uint8_t*)0x7fff001fee4c = t285;
    *(uint8_t*)0x7fff001fee4b = t286;
    *(uint8_t*)0x7fff001fee4a = t287;
    *(uint8_t*)0x7fff001fee49 = t288;
    *(uint64_t*)0x7fff001fee48 = v5426;

    // 0x1412e9bb0: mov qword ptr [r10 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v5532;

    // 0x1412e9c93: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t289;
    *(uint8_t*)0x7fff001fee8e = t290;
    *(uint8_t*)0x7fff001fee8d = t291;
    *(uint8_t*)0x7fff001fee8c = t292;
    *(uint8_t*)0x7fff001fee8b = t293;
    *(uint8_t*)0x7fff001fee8a = t294;
    *(uint8_t*)0x7fff001fee89 = t295;
    *(uint64_t*)0x7fff001fee88 = v5769;

    // 0x1412e9caf: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t296;
    *(uint8_t*)0x7fff001fef2e = t297;
    *(uint8_t*)0x7fff001fef2d = t298;
    *(uint8_t*)0x7fff001fef2c = t299;
    *(uint8_t*)0x7fff001fef2b = t300;
    *(uint8_t*)0x7fff001fef2a = t301;
    *(uint8_t*)0x7fff001fef29 = t302;
    *(uint64_t*)0x7fff001fef28 = v5806;

    // 0x1412e9cf4: mov qword ptr [rdi + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t303;
    *(uint8_t*)0x7fff001fefb6 = t304;
    *(uint8_t*)0x7fff001fefb5 = t305;
    *(uint8_t*)0x7fff001fefb4 = t306;
    *(uint8_t*)0x7fff001fefb3 = t307;
    *(uint8_t*)0x7fff001fefb2 = t308;
    *(uint8_t*)0x7fff001fefb1 = t309;
    *(uint64_t*)0x7fff001fefb0 = v5901;

    // 0x1412e9d0e: mov qword ptr [rdi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5940;

    // 0x1412e9d49: mov qword ptr [rcx + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t310;
    *(uint8_t*)0x7fff001fefe6 = t311;
    *(uint8_t*)0x7fff001fefe5 = t312;
    *(uint8_t*)0x7fff001fefe4 = t313;
    *(uint8_t*)0x7fff001fefe3 = t314;
    *(uint8_t*)0x7fff001fefe2 = t315;
    *(uint8_t*)0x7fff001fefe1 = t316;
    *(uint64_t*)0x7fff001fefe0 = v5995;

    // 0x1403f5214: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x52;
    *(uint64_t*)0x7fff001fee38 = 0x1403f5219;

    // 0x1403f5221: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x52;
    *(uint64_t*)0x7fff001feff8 = 0x1403f5225;

    // 0x14003c5af: push r15
    *(uint8_t*)0x7fff001feff7 = t317;
    *(uint8_t*)0x7fff001feff6 = t318;
    *(uint8_t*)0x7fff001feff5 = t319;
    *(uint8_t*)0x7fff001feff4 = t320;
    *(uint8_t*)0x7fff001feff3 = t321;
    *(uint8_t*)0x7fff001feff2 = t322;
    *(uint8_t*)0x7fff001feff1 = t323;
    *(uint64_t*)0x7fff001feff0 = v6166;

    // 0x14003c5b1: push r14
    *(uint8_t*)0x7fff001fefef = t324;
    *(uint8_t*)0x7fff001fefee = t325;
    *(uint8_t*)0x7fff001fefed = t326;
    *(uint8_t*)0x7fff001fefec = t327;
    *(uint8_t*)0x7fff001fefeb = t328;
    *(uint8_t*)0x7fff001fefea = t329;
    *(uint8_t*)0x7fff001fefe9 = t330;
    *(uint64_t*)0x7fff001fefe8 = v6142;

    // 0x14003c5b3: push r13
    *(uint8_t*)0x7fff001fefe7 = t331;
    *(uint8_t*)0x7fff001fefe6 = t332;
    *(uint8_t*)0x7fff001fefe5 = t333;
    *(uint8_t*)0x7fff001fefe4 = t334;
    *(uint8_t*)0x7fff001fefe3 = t335;
    *(uint8_t*)0x7fff001fefe2 = t336;
    *(uint8_t*)0x7fff001fefe1 = t337;
    *(uint64_t*)0x7fff001fefe0 = v6164;

    // 0x14003c5b5: push r12
    *(uint8_t*)0x7fff001fefdf = t338;
    *(uint8_t*)0x7fff001fefde = t339;
    *(uint8_t*)0x7fff001fefdd = t340;
    *(uint8_t*)0x7fff001fefdc = t341;
    *(uint8_t*)0x7fff001fefdb = t342;
    *(uint8_t*)0x7fff001fefda = t343;
    *(uint8_t*)0x7fff001fefd9 = t344;
    *(uint64_t*)0x7fff001fefd8 = v6140;

    // 0x14003c5b7: push rsi
    *(uint8_t*)0x7fff001fefd7 = t345;
    *(uint8_t*)0x7fff001fefd6 = t346;
    *(uint8_t*)0x7fff001fefd5 = t347;
    *(uint8_t*)0x7fff001fefd4 = t348;
    *(uint8_t*)0x7fff001fefd3 = t349;
    *(uint8_t*)0x7fff001fefd2 = t350;
    *(uint8_t*)0x7fff001fefd1 = t351;
    *(uint64_t*)0x7fff001fefd0 = v6150;

    // 0x14003c5b8: push rdi
    *(uint8_t*)0x7fff001fefcf = t352;
    *(uint8_t*)0x7fff001fefce = t353;
    *(uint8_t*)0x7fff001fefcd = t354;
    *(uint8_t*)0x7fff001fefcc = t355;
    *(uint8_t*)0x7fff001fefcb = t356;
    *(uint8_t*)0x7fff001fefca = t357;
    *(uint8_t*)0x7fff001fefc9 = t358;
    *(uint64_t*)0x7fff001fefc8 = v6182;

    // 0x14003c5b9: push rbp
    *(uint8_t*)0x7fff001fefc7 = t359;
    *(uint8_t*)0x7fff001fefc6 = t360;
    *(uint8_t*)0x7fff001fefc5 = t361;
    *(uint8_t*)0x7fff001fefc4 = t362;
    *(uint8_t*)0x7fff001fefc3 = t363;
    *(uint8_t*)0x7fff001fefc2 = t364;
    *(uint8_t*)0x7fff001fefc1 = t365;
    *(uint64_t*)0x7fff001fefc0 = v6172;

    // 0x14003c5ba: push rbx
    *(uint8_t*)0x7fff001fefbf = t366;
    *(uint8_t*)0x7fff001fefbe = t367;
    *(uint8_t*)0x7fff001fefbd = t368;
    *(uint8_t*)0x7fff001fefbc = t369;
    *(uint8_t*)0x7fff001fefbb = t370;
    *(uint8_t*)0x7fff001fefba = t371;
    *(uint8_t*)0x7fff001fefb9 = t372;
    *(uint64_t*)0x7fff001fefb8 = v6180;

    // 0x14003c600: mov byte ptr [rsi], al
    *(uint8_t*)0x0 = 0x0;

    // 0x14003c602: mov byte ptr [rsi + 0x1f], al
    *(uint8_t*)0x1f = 0x0;

    // 0x14003c656: call rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x3;
    *(uint8_t*)0x7fff001fef39 = 0xc6;
    *(uint64_t*)0x7fff001fef38 = 0x14003c658;

    // 0x18019e1e3c56cabd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t373;
    *(uint8_t*)0x18019e1e3c56cabd = t373;

    // 0x18019e1e3c56cabf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t374;
    *(uint8_t*)0x18019e1e3c56cabd = t374;

    // 0x18019e1e3c56cac1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t375;
    *(uint8_t*)0x18019e1e3c56cabd = t375;

    // 0x18019e1e3c56cac3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t376;
    *(uint8_t*)0x18019e1e3c56cabd = t376;

    // 0x18019e1e3c56cac5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t377;
    *(uint8_t*)0x18019e1e3c56cabd = t377;

    // 0x18019e1e3c56cac7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t378;
    *(uint8_t*)0x18019e1e3c56cabd = t378;

    // 0x18019e1e3c56cac9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t379;
    *(uint8_t*)0x18019e1e3c56cabd = t379;

    // 0x18019e1e3c56cacb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t380;
    *(uint8_t*)0x18019e1e3c56cabd = t380;

    // 0x18019e1e3c56cacd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t381;
    *(uint8_t*)0x18019e1e3c56cabd = t381;

    // 0x18019e1e3c56cacf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t382;
    *(uint8_t*)0x18019e1e3c56cabd = t382;

    // 0x18019e1e3c56cad1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t383;
    *(uint8_t*)0x18019e1e3c56cabd = t383;

    // 0x18019e1e3c56cad3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t384;
    *(uint8_t*)0x18019e1e3c56cabd = t384;

    // 0x18019e1e3c56cad5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t385;
    *(uint8_t*)0x18019e1e3c56cabd = t385;

    // 0x18019e1e3c56cad7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t386;
    *(uint8_t*)0x18019e1e3c56cabd = t386;

    // 0x18019e1e3c56cad9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t387;
    *(uint8_t*)0x18019e1e3c56cabd = t387;

    // 0x18019e1e3c56cadb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t388;
    *(uint8_t*)0x18019e1e3c56cabd = t388;

    // 0x18019e1e3c56cadd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t389;
    *(uint8_t*)0x18019e1e3c56cabd = t389;

    // 0x18019e1e3c56cadf: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t390;
    *(uint8_t*)0x18019e1e3c56cabd = t390;

    // 0x18019e1e3c56cae1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t391;
    *(uint8_t*)0x18019e1e3c56cabd = t391;

    // 0x18019e1e3c56cae3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t392;
    *(uint8_t*)0x18019e1e3c56cabd = t392;

    // 0x18019e1e3c56cae5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t393;
    *(uint8_t*)0x18019e1e3c56cabd = t393;

    // 0x18019e1e3c56cae7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t394;
    *(uint8_t*)0x18019e1e3c56cabd = t394;

    // 0x18019e1e3c56cae9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t395;
    *(uint8_t*)0x18019e1e3c56cabd = t395;

    // 0x18019e1e3c56caeb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t396;
    *(uint8_t*)0x18019e1e3c56cabd = t396;

    // 0x18019e1e3c56caed: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t397;
    *(uint8_t*)0x18019e1e3c56cabd = t397;

    // 0x18019e1e3c56caef: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t398;
    *(uint8_t*)0x18019e1e3c56cabd = t398;

    // 0x18019e1e3c56caf1: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t399;
    *(uint8_t*)0x18019e1e3c56cabd = t399;

    // 0x18019e1e3c56caf3: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t400;
    *(uint8_t*)0x18019e1e3c56cabd = t400;

    // 0x18019e1e3c56caf5: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t401;
    *(uint8_t*)0x18019e1e3c56cabd = t401;

    // 0x18019e1e3c56caf7: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t402;
    *(uint8_t*)0x18019e1e3c56cabd = t402;

    // 0x18019e1e3c56caf9: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t403;
    *(uint8_t*)0x18019e1e3c56cabd = t403;

    // 0x18019e1e3c56cafb: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t404;
    *(uint8_t*)0x18019e1e3c56cabd = t404;

    // 0x18019e1e3c56cafd: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t405;
    *(uint8_t*)0x18019e1e3c56cabd = t405;

    // 0x18019e1e3c56caff: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t406;
    *(uint8_t*)0x18019e1e3c56cabd = t406;

    // 0x18019e1e3c56cb01: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t407;
    *(uint8_t*)0x18019e1e3c56cabd = t407;

    // 0x18019e1e3c56cb03: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t408;
    *(uint8_t*)0x18019e1e3c56cabd = t408;

    // 0x18019e1e3c56cb05: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t409;
    *(uint8_t*)0x18019e1e3c56cabd = t409;

    // 0x18019e1e3c56cb07: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t410;
    *(uint8_t*)0x18019e1e3c56cabd = t410;

    // 0x18019e1e3c56cb09: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t411;
    *(uint8_t*)0x18019e1e3c56cabd = t411;

    // 0x18019e1e3c56cb0b: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t412;
    *(uint8_t*)0x18019e1e3c56cabd = t412;

    // 0x18019e1e3c56cb0d: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t413;
    *(uint8_t*)0x18019e1e3c56cabd = t413;

    // 0x18019e1e3c56cb0f: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t414;
    *(uint8_t*)0x18019e1e3c56cabd = t414;

    // 0x18019e1e3c56cb11: add byte ptr [rax], al
    *(uint8_t*)0x18019e1e3c56cabd = t415;
    *(uint8_t*)0x18019e1e3c56cabd = t415;
```
