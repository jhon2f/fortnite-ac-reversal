# Devirtualized pseudocode — chain bdll_1803d6a75

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d6a75` |
| seed | `0xfe4e553e48b83bd4` |
| insns_emulated | `910` |
| expected_insns | `818` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 802 |
| raw mem_writes | 1165 |
| stmts after lifting | 1967 |
| constant-only writes before fold | 1107 |
| constant-only writes after fold  | 1107 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 525 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v3043 ^ v3041)
    t2 = (v3045 * v3041)
    t3 = (v3056 >> 0x3c)
    t4 = (v3065 >> 0x20)
    t5 = (v3067 >> (zext<64>(extract<7:0>(v3058)) & 0x3f))
    t6 = (v3074 ^ v3052)
    t7 = (v3093 * v3041)
    t8 = (v3106 ^ v3104)
    t9 = (v3108 * v3104)
   t10 = (v3119 >> 0x3c)
   t11 = (v3128 >> 0x20)
   t12 = (v3130 >> (zext<64>(extract<7:0>(v3121)) & 0x3f))
   t13 = (v3146 ^ v3144)
   t14 = (v3148 * v3144)
   t15 = (v3159 >> 0x3c)
   t16 = (v3168 >> 0x20)
   t17 = (v3170 >> (zext<64>(extract<7:0>(v3161)) & 0x3f))
   t18 = (v3137 ^ v3115)
   t19 = (v3184 * v3104)
   t20 = (v3177 ^ v3155)
   t21 = (v3195 * v3144)
   t22 = (v3208 ^ v3206)
   t23 = (v3210 * v3206)
   t24 = (v3221 >> 0x3c)
   t25 = (v3230 >> 0x20)
   t26 = (v3232 >> (zext<64>(extract<7:0>(v3223)) & 0x3f))
   t27 = (v3239 ^ v3217)
   t28 = (v3246 * v3206)
   t29 = (v3191 ^ v3100)
   t30 = (v3202 ^ v3100)
   t31 = (v3253 ^ v3100)
   t32 = concat(0x0, ((v3300 == 0) ? 0x1 : 0x0))
   t33 = concat(0x0, ((v3300 == 1) ? 0x1 : 0x0))
   t34 = (v3317 ^ v3264)
   t35 = concat(0x0, ((v3331 == 0) ? 0x1 : 0x0))
   t36 = (v3346 ^ v3257)
   t37 = concat(0x0, ((v3360 == 0) ? 0x1 : 0x0))
   t38 = (v3355 | v3326)
   t39 = concat(0x0, ((v3387 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v3391)
   t41 = (v3565 - v2854)
   t42 = (v3586 * v3567)
   t43 = (v3601 + v2854)
   t44 = (v3605 - v3618)
   t45 = -(v3654)
   t46 = (v3673 - v2854)
   t47 = (v2854 ^ v3704)
   t48 = (v3706 * v3704)
   t49 = (v3717 >> 0x3c)
   t50 = (v3726 >> 0x20)
   t51 = (v3728 >> (zext<64>(extract<7:0>(v3719)) & 0x3f))
   t52 = (v3735 ^ v3713)
   t53 = (v3750 * v3704)
   t54 = (v3757 ^ v3100)
   t55 = (v3692 + 0x600000000400)
   t56 = (v3985 + v3803)
   t57 = (v3987 * v3588)
   t58 = (v3999 - v3995)
   t59 = (v4352 - v4344)
   t60 = (v4362 + v4354)
   t61 = (v4584 - v4376)
   t62 = (v4781 - v4586)
   t63 = (v4868 + v4820)
   t64 = (v5070 - v5051)
   t65 = (v5210 | v3333)
   t66 = (v5219 | v5212)
   t67 = (v5291 * v5284)
   t68 = (v5297 + v5293)
   t69 = (v5362 * v5364)
   t70 = (v5370 + v5366)
   t71 = (v5403 + v5395)
   t72 = (v5436 + v5428)
   t73 = (v5469 + v5461)
   t74 = (v5512 - v4586)
   t75 = (v5548 + v5540)
   t76 = (v5558 + v4075)
   t77 = (v5576 + v5568)
   t78 = (v5621 - v3654)
   t79 = (v5633 - v5631)
   t80 = (v5643 + v5635)
   t81 = (v5505 - v5631)
   t82 = (v5684 + v5676)
   t83 = (v5704 + v5696)
   t84 = (v5739 + v5731)
   t85 = (v5893 - v5895)
   t86 = (v5905 * v4114)
   t87 = (v5911 * v5364)
   t88 = (v5947 * v4153)
   t89 = (v5949 + v5955)
   t90 = (v5963 * v5364)
   t91 = (v5975 * v5364)
   t92 = (v5919 * v5897)
   t93 = (v6036 - v5895)
   t94 = (v6038 - v5981)
   t95 = (v6066 - v6058)
   t96 = (v6068 - v5895)
   t97 = (v5895 + v6058)
   t98 = (v5897 - v6058)
   t99 = (v6076 + v6122)
  t100 = -(v6112)
  t101 = (v6173 + v6165)
  t102 = (v6208 - v6007)
  t103 = (v6210 - v6222)
  t104 = (v6239 + v6237)
  t105 = (v6276 - v6305)
  t106 = (v6313 + v6251)
  t107 = (v6329 - v6351)
  t108 = (v6351 + v6295)
  t109 = (v6295 - v6305)
  t110 = (v6373 + v6381)
  t111 = (v6397 - v6371)
  t112 = -(v6451)
  t113 = (v6497 + v6489)
  t114 = (v6534 + v6355)
  t115 = (v6363 + v6544)
  t116 = (v6579 + v5971)
  t117 = (v6589 - v6581)
  t118 = (v6591 + v6601)
  t119 = (v6617 + v5955)
  t120 = (v6619 - v5971)
  t121 = (v5955 + v3605)
  t122 = (v6647 - v5971)
  t123 = (v6731 + v6723)
  t124 = (v4166 - v6007)
  t125 = (v6764 - v6766)
  t126 = (v6776 + v6768)
  t127 = (v6790 - v6786)
  t128 = (v6806 + v6798)
  t129 = (v6786 + v6017)
  t130 = (v6862 + v4075)
  t131 = (v6882 + v6880)
  t132 = (v5977 + v2792)
  t133 = (v6967 + v6959)
  t134 = (v6969 + v5590)
  t135 = (v7131 * v7129)
  t136 = (v7137 >> 0x20)
  t137 = (v7146 >> 0x3c)
  t138 = (v7139 >> (zext<64>(extract<7:0>(v7148)) & 0x3f))
  t139 = (v7155 ^ v7133)
  t140 = (v7162 * v7129)
  t141 = (v7169 ^ v7127)
  t142 = (v7180 * v7173)
  t143 = (v7186 ^ v7182)
  t144 = (v7173 * v7203)
  t145 = (v7209 ^ v7205)
  t146 = (v7228 * v7125)
  t147 = extract<127:64>((zext<?>(v7228) * zext<?>(v7125)))
  t148 = extract<63:0>(bvudiv(concat(v7231, v7230), zext<?>(v7017)))
  t149 = extract<63:0>(bvurem(concat(v7231, v7230), zext<?>(v7017)))
  t150 = extract<63:56>(v2059)
  t151 = extract<55:48>(v2059)
  t152 = extract<47:40>(v2059)
  t153 = extract<39:32>(v2059)
  t154 = extract<31:24>(v2059)
  t155 = extract<23:16>(v2059)
  t156 = extract<15:8>(v2059)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2056)
  t165 = extract<55:48>(v2056)
  t166 = extract<47:40>(v2056)
  t167 = extract<39:32>(v2056)
  t168 = extract<31:24>(v2056)
  t169 = extract<23:16>(v2056)
  t170 = extract<15:8>(v2056)
  t171 = extract<63:56>(v2048)
  t172 = extract<55:48>(v2048)
  t173 = extract<47:40>(v2048)
  t174 = extract<39:32>(v2048)
  t175 = extract<31:24>(v2048)
  t176 = extract<23:16>(v2048)
  t177 = extract<15:8>(v2048)
  t178 = extract<63:56>(v2049)
  t179 = extract<55:48>(v2049)
  t180 = extract<47:40>(v2049)
  t181 = extract<39:32>(v2049)
  t182 = extract<31:24>(v2049)
  t183 = extract<23:16>(v2049)
  t184 = extract<15:8>(v2049)
  t185 = extract<63:56>(v2055)
  t186 = extract<55:48>(v2055)
  t187 = extract<47:40>(v2055)
  t188 = extract<39:32>(v2055)
  t189 = extract<31:24>(v2055)
  t190 = extract<23:16>(v2055)
  t191 = extract<15:8>(v2055)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2051)
  t200 = extract<55:48>(v2051)
  t201 = extract<47:40>(v2051)
  t202 = extract<39:32>(v2051)
  t203 = extract<31:24>(v2051)
  t204 = extract<23:16>(v2051)
  t205 = extract<15:8>(v2051)
  t206 = extract<63:56>(v2247)
  t207 = extract<55:48>(v2247)
  t208 = extract<47:40>(v2247)
  t209 = extract<39:32>(v2247)
  t210 = extract<31:24>(v2247)
  t211 = extract<23:16>(v2247)
  t212 = extract<15:8>(v2247)
  t213 = extract<63:56>(v2058)
  t214 = extract<55:48>(v2058)
  t215 = extract<47:40>(v2058)
  t216 = extract<39:32>(v2058)
  t217 = extract<31:24>(v2058)
  t218 = extract<23:16>(v2058)
  t219 = extract<15:8>(v2058)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2057)
  t228 = extract<55:48>(v2057)
  t229 = extract<47:40>(v2057)
  t230 = extract<39:32>(v2057)
  t231 = extract<31:24>(v2057)
  t232 = extract<23:16>(v2057)
  t233 = extract<15:8>(v2057)
  t234 = (v3271 - v3278)
  t235 = (extract<31:0>(v3315) & extract<31:0>(v3389))
  t236 = extract<63:56>(v3567)
  t237 = extract<55:48>(v3567)
  t238 = extract<47:40>(v3567)
  t239 = extract<39:32>(v3567)
  t240 = extract<31:24>(v3567)
  t241 = extract<23:16>(v3567)
  t242 = extract<15:8>(v3567)
  t243 = extract<63:56>(v3399)
  t244 = extract<55:48>(v3399)
  t245 = extract<47:40>(v3399)
  t246 = extract<39:32>(v3399)
  t247 = extract<31:24>(v3391)
  t248 = extract<23:16>(v3391)
  t249 = extract<15:8>(v3391)
  t250 = extract<63:56>(v3605)
  t251 = extract<55:48>(v3605)
  t252 = extract<47:40>(v3605)
  t253 = extract<39:32>(v3605)
  t254 = extract<31:24>(v3605)
  t255 = extract<23:16>(v3605)
  t256 = extract<15:8>(v3605)
  t257 = extract<63:56>(v3618)
  t258 = extract<55:48>(v3618)
  t259 = extract<47:40>(v3618)
  t260 = extract<39:32>(v3618)
  t261 = extract<31:24>(v3618)
  t262 = extract<23:16>(v3618)
  t263 = extract<15:8>(v3618)
  t264 = extract<63:56>(v3654)
  t265 = extract<55:48>(v3654)
  t266 = extract<47:40>(v3654)
  t267 = extract<39:32>(v3654)
  t268 = extract<31:24>(v3654)
  t269 = extract<23:16>(v3654)
  t270 = extract<15:8>(v3654)
  t271 = extract<63:56>(v3673)
  t272 = extract<55:48>(v3673)
  t273 = extract<47:40>(v3673)
  t274 = extract<39:32>(v3673)
  t275 = extract<31:24>(v3673)
  t276 = extract<23:16>(v3673)
  t277 = extract<15:8>(v3673)
  t278 = extract<63:56>(v3803)
  t279 = extract<55:48>(v3803)
  t280 = extract<47:40>(v3803)
  t281 = extract<39:32>(v3803)
  t282 = extract<31:24>(v3803)
  t283 = extract<23:16>(v3803)
  t284 = extract<15:8>(v3803)
  t285 = extract<63:56>(v3966)
  t286 = extract<55:48>(v3966)
  t287 = extract<47:40>(v3966)
  t288 = extract<39:32>(v3966)
  t289 = extract<31:24>(v3966)
  t290 = extract<23:16>(v3966)
  t291 = extract<15:8>(v3966)
  t292 = extract<63:56>(v4088)
  t293 = extract<55:48>(v4088)
  t294 = extract<47:40>(v4088)
  t295 = extract<39:32>(v4088)
  t296 = extract<31:24>(v4088)
  t297 = extract<23:16>(v4088)
  t298 = extract<15:8>(v4088)
  t299 = extract<63:56>(v4101)
  t300 = extract<55:48>(v4101)
  t301 = extract<47:40>(v4101)
  t302 = extract<39:32>(v4101)
  t303 = extract<31:24>(v4101)
  t304 = extract<23:16>(v4101)
  t305 = extract<15:8>(v4101)
  t306 = extract<63:56>(v4114)
  t307 = extract<55:48>(v4114)
  t308 = extract<47:40>(v4114)
  t309 = extract<39:32>(v4114)
  t310 = extract<31:24>(v4114)
  t311 = extract<23:16>(v4114)
  t312 = extract<15:8>(v4114)
  t313 = extract<63:56>(v4127)
  t314 = extract<55:48>(v4127)
  t315 = extract<47:40>(v4127)
  t316 = extract<39:32>(v4127)
  t317 = extract<31:24>(v4127)
  t318 = extract<23:16>(v4127)
  t319 = extract<15:8>(v4127)
  t320 = extract<63:56>(v4153)
  t321 = extract<55:48>(v4153)
  t322 = extract<47:40>(v4153)
  t323 = extract<39:32>(v4153)
  t324 = extract<31:24>(v4153)
  t325 = extract<23:16>(v4153)
  t326 = extract<15:8>(v4153)
  t327 = extract<63:56>(v4166)
  t328 = extract<55:48>(v4166)
  t329 = extract<47:40>(v4166)
  t330 = extract<39:32>(v4166)
  t331 = extract<31:24>(v4166)
  t332 = extract<23:16>(v4166)
  t333 = extract<15:8>(v4166)
  t334 = extract<63:56>(v4179)
  t335 = extract<55:48>(v4179)
  t336 = extract<47:40>(v4179)
  t337 = extract<39:32>(v4179)
  t338 = extract<31:24>(v4179)
  t339 = extract<23:16>(v4179)
  t340 = extract<15:8>(v4179)
  t341 = extract<63:56>(v4586)
  t342 = extract<55:48>(v4586)
  t343 = extract<47:40>(v4586)
  t344 = extract<39:32>(v4586)
  t345 = extract<31:24>(v4586)
  t346 = extract<23:16>(v4586)
  t347 = extract<15:8>(v4586)
  t348 = extract<63:56>(v5051)
  t349 = extract<55:48>(v5051)
  t350 = extract<47:40>(v5051)
  t351 = extract<39:32>(v5051)
  t352 = extract<31:24>(v5051)
  t353 = extract<23:16>(v5051)
  t354 = extract<15:8>(v5051)
  t355 = extract<63:56>(v5590)
  t356 = extract<55:48>(v5590)
  t357 = extract<47:40>(v5590)
  t358 = extract<39:32>(v5590)
  t359 = extract<31:24>(v5590)
  t360 = extract<23:16>(v5590)
  t361 = extract<15:8>(v5590)
  t362 = extract<63:56>(v5598)
  t363 = extract<55:48>(v5598)
  t364 = extract<47:40>(v5598)
  t365 = extract<39:32>(v5598)
  t366 = extract<31:24>(v5598)
  t367 = extract<23:16>(v5598)
  t368 = extract<15:8>(v5598)
  t369 = extract<63:56>(v5861)
  t370 = extract<55:48>(v5861)
  t371 = extract<47:40>(v5861)
  t372 = extract<39:32>(v5861)
  t373 = extract<31:24>(v5861)
  t374 = extract<23:16>(v5861)
  t375 = extract<15:8>(v5861)
  t376 = extract<63:56>(v6187)
  t377 = extract<55:48>(v6187)
  t378 = extract<47:40>(v6187)
  t379 = extract<39:32>(v6187)
  t380 = extract<31:24>(v6187)
  t381 = extract<23:16>(v6187)
  t382 = extract<15:8>(v6187)
  t383 = extract<63:56>((v4166 - v6007))
  t384 = extract<55:48>((v4166 - v6007))
  t385 = extract<47:40>((v4166 - v6007))
  t386 = extract<39:32>((v4166 - v6007))
  t387 = extract<31:24>((v4166 - v6007))
  t388 = extract<23:16>((v4166 - v6007))
  t389 = extract<15:8>((v4166 - v6007))
  t390 = extract<63:56>(v6513)
  t391 = extract<55:48>(v6513)
  t392 = extract<47:40>(v6513)
  t393 = extract<39:32>(v6513)
  t394 = extract<31:24>(v6513)
  t395 = extract<23:16>(v6513)
  t396 = extract<15:8>(v6513)
  t397 = extract<63:56>(v6558)
  t398 = extract<55:48>(v6558)
  t399 = extract<47:40>(v6558)
  t400 = extract<39:32>(v6558)
  t401 = extract<31:24>(v6558)
  t402 = extract<23:16>(v6558)
  t403 = extract<15:8>(v6558)
  t404 = extract<63:56>(v6745)
  t405 = extract<55:48>(v6745)
  t406 = extract<47:40>(v6745)
  t407 = extract<39:32>(v6745)
  t408 = extract<31:24>(v6745)
  t409 = extract<23:16>(v6745)
  t410 = extract<15:8>(v6745)
  t411 = extract<63:56>(v6828)
  t412 = extract<55:48>(v6828)
  t413 = extract<47:40>(v6828)
  t414 = extract<39:32>(v6828)
  t415 = extract<31:24>(v6828)
  t416 = extract<23:16>(v6828)
  t417 = extract<15:8>(v6828)
  t418 = extract<63:56>(v6892)
  t419 = extract<55:48>(v6892)
  t420 = extract<47:40>(v6892)
  t421 = extract<39:32>(v6892)
  t422 = extract<31:24>(v6892)
  t423 = extract<23:16>(v6892)
  t424 = extract<15:8>(v6892)
  t425 = extract<63:56>(v7053)
  t426 = extract<55:48>(v7053)
  t427 = extract<47:40>(v7053)
  t428 = extract<39:32>(v7053)
  t429 = extract<31:24>(v7053)
  t430 = extract<23:16>(v7053)
  t431 = extract<15:8>(v7053)
  t432 = extract<63:56>(v7011)
  t433 = extract<55:48>(v7011)
  t434 = extract<47:40>(v7011)
  t435 = extract<39:32>(v7011)
  t436 = extract<31:24>(v7011)
  t437 = extract<23:16>(v7011)
  t438 = extract<15:8>(v7011)
  t439 = extract<63:56>(v7045)
  t440 = extract<55:48>(v7045)
  t441 = extract<47:40>(v7045)
  t442 = extract<39:32>(v7045)
  t443 = extract<31:24>(v7045)
  t444 = extract<23:16>(v7045)
  t445 = extract<15:8>(v7045)
  t446 = (v7039 & v7188)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180da3155: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1813388cc: mov rbp, rsp
    rbp = v2770;

    // 0x1813388d6: mov r15, qword ptr [r12 + 0x50]
    r15 = v2234;

    // 0x1813388db: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x18133891d: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x181338932: mov rax, r8
    rax = v2794;

    // 0x18133896e: add rdx, rcx
    rdx = v2798;

    // 0x181338999: mov r11, r8
    r11 = v2975;

    // 0x1813389b0: sub rdi, rcx
    rdi = v2999;

    // 0x1813389c3: add rdx, rcx
    rdx = v3025;

    // 0x1813389d0: mov r10, rsi
    r10 = v2854;

    // 0x1813389d3: xor r10, r9
    r10 = t1;

    // 0x1813389d6: imul r10, r9
    r10 = t2;

    // 0x1813389da: mov rcx, r10
    rcx = v3052;

    // 0x1813389dd: shr rcx, 0x3c
    rcx = t3;

    // 0x1813389e1: mov rdi, r10
    rdi = v3052;

    // 0x1813389e4: shr rdi, 0x20
    rdi = t4;

    // 0x1813389e8: shr rdi, cl
    rdi = t5;

    // 0x1813389ef: add rdx, r8
    rdx = v3033;

    // 0x1813389f2: xor rdi, r10
    rdi = t6;

    // 0x1813389f5: imul rdi, r9
    rdi = t7;

    // 0x181338a03: mov r11, rsi
    r11 = v2854;

    // 0x181338a06: xor r11, r10
    r11 = t8;

    // 0x181338a09: imul r11, r10
    r11 = t9;

    // 0x181338a0d: mov rcx, r11
    rcx = v3115;

    // 0x181338a10: shr rcx, 0x3c
    rcx = t10;

    // 0x181338a14: mov r8, r11
    r8 = v3115;

    // 0x181338a17: shr r8, 0x20
    r8 = t11;

    // 0x181338a1b: shr r8, cl
    r8 = t12;

    // 0x181338a28: mov r14, rsi
    r14 = v2854;

    // 0x181338a2b: xor r14, rbx
    r14 = t13;

    // 0x181338a2e: imul r14, rbx
    r14 = t14;

    // 0x181338a32: mov rcx, r14
    rcx = v3155;

    // 0x181338a35: shr rcx, 0x3c
    rcx = t15;

    // 0x181338a39: mov r9, r14
    r9 = v3155;

    // 0x181338a3c: shr r9, 0x20
    r9 = t16;

    // 0x181338a40: shr r9, cl
    r9 = t17;

    // 0x181338a43: xor r8, r11
    r8 = t18;

    // 0x181338a46: imul r8, r10
    r8 = t19;

    // 0x181338a4a: xor r9, r14
    r9 = t20;

    // 0x181338a4d: imul r9, rbx
    r9 = t21;

    // 0x181338a5b: mov r11, rsi
    r11 = v2854;

    // 0x181338a5e: xor r11, r10
    r11 = t22;

    // 0x181338a61: imul r11, r10
    r11 = t23;

    // 0x181338a65: mov rcx, r11
    rcx = v3217;

    // 0x181338a68: shr rcx, 0x3c
    rcx = t24;

    // 0x181338a6c: mov r14, r11
    r14 = v3217;

    // 0x181338a6f: shr r14, 0x20
    r14 = t25;

    // 0x181338a73: shr r14, cl
    r14 = t26;

    // 0x181338a76: xor r14, r11
    r14 = t27;

    // 0x181338a79: imul r14, r10
    r14 = t28;

    // 0x181338a7d: xor r8, rdi
    r8 = t29;

    // 0x181338a80: xor r9, rdi
    r9 = t30;

    // 0x181338a83: xor r14, rdi
    r14 = t31;

    // 0x181338a99: setne r11b
    r11 = t32;

    // 0x181338aa1: sete r10b
    r10 = t33;

    // 0x181338ab2: xor rcx, r9
    rcx = t34;

    // 0x181338ab5: setne r11b
    r11 = t35;

    // 0x181338aca: xor r9, r8
    r9 = t36;

    // 0x181338acd: setne r11b
    r11 = t37;

    // 0x181338ad8: or r9, rcx
    r9 = t38;

    // 0x181338adb: sete r8b
    r8 = t39;

    // 0x181338adf: and r10d, r8d
    r10 = t40;

    // 0x181338ae2: mov r14, r10
    r14 = v3392;

    // 0x181338b13: mov rcx, r9
    rcx = v3441;

    // 0x181338b31: sub r10, rcx
    r10 = v3475;

    // 0x181338b41: sub r9, rcx
    r9 = v3441;

    // 0x181338b47: add r8, rcx
    r8 = v3509;

    // 0x181338b4f: sub r9, r11
    r9 = v3501;

    // 0x181338b52: add r8, r11
    r8 = v3517;

    // 0x181338b5e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181338b63: sub rax, rsi
    rax = t41;

    // 0x181338b6a: mov rbx, r14
    rbx = v3399;

    // 0x181338b6d: mov r15, r14
    r15 = v3399;

    // 0x181338b77: imul rbx, rax
    rbx = t42;

    // 0x181338b7b: mov r10, qword ptr [r12 + 0x120]
    r10 = v2058;

    // 0x181338b8a: lea rax, [rbx + rsi]
    rax = t43;

    // 0x181338b92: sub r10, rax
    r10 = t44;

    // 0x181338b9d: add rbx, r10
    rbx = v3601;

    // 0x181338ba4: neg rbx
    rbx = t45;

    // 0x181338bab: sub rbx, rsi
    rbx = t46;

    // 0x181338bbd: xor rsi, r10
    rsi = t47;

    // 0x181338bc0: imul rsi, r10
    rsi = t48;

    // 0x181338bc4: mov rcx, rsi
    rcx = v3713;

    // 0x181338bc7: shr rcx, 0x3c
    rcx = t49;

    // 0x181338bcb: mov rax, rsi
    rax = v3713;

    // 0x181338bce: shr rax, 0x20
    rax = t50;

    // 0x181338bd2: shr rax, cl
    rax = t51;

    // 0x181338bd5: add r8, r9
    r8 = v3537;

    // 0x181338bd8: xor rax, rsi
    rax = t52;

    // 0x181338bdb: imul rax, r10
    rax = t53;

    // 0x181338bdf: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x181338bf1: mov r10, r11
    r10 = v3761;

    // 0x181338bf4: xor r10, rsi
    r10 = v3763;

    // 0x181338bfb: mov rcx, r10
    rcx = v3774;

    // 0x181338c02: mov r9, r10
    r9 = v3774;

    // 0x181338c0c: xor rax, rdi
    rax = t54;

    // 0x181338c27: mov rdi, r11
    rdi = v3761;

    // 0x181338c2a: xor rdi, rsi
    rdi = v3832;

    // 0x181338c31: mov rcx, rdi
    rcx = v3843;

    // 0x181338c38: mov r10, rdi
    r10 = v3843;

    // 0x181338c63: mov r10, r11
    r10 = v3761;

    // 0x181338c66: xor r10, rsi
    r10 = v3899;

    // 0x181338c6d: mov rcx, r10
    rcx = v3910;

    // 0x181338c74: mov r14, r10
    r14 = v3910;

    // 0x181338c95: add rbx, qword ptr [r12 + 0xf8]
    rbx = t55;

    // 0x181338cab: add r10, rax
    r10 = t56;

    // 0x181338cae: imul r10, r15
    r10 = t57;

    // 0x181338cbc: sub rsi, r10
    rsi = t58;

    // 0x181338cd5: mov r15, r11
    r15 = v3761;

    // 0x181338cd8: xor r15, r14
    r15 = v4022;

    // 0x181338cdf: mov rcx, r15
    rcx = v4033;

    // 0x181338ce6: mov rax, r12
    rax = v2673;

    // 0x181338ce9: mov r12, r15
    r12 = v4033;

    // 0x181338cf7: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x181338d01: mov rcx, qword ptr [rax + 8]
    rcx = v2059;

    // 0x181338d0c: mov rcx, qword ptr [rax + 0x78]
    rcx = v2048;

    // 0x181338d17: mov rcx, qword ptr [rax + 0x80]
    rcx = v2049;

    // 0x181338d25: mov rcx, qword ptr [rax + 0xa0]
    rcx = v2055;

    // 0x181338d33: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2398;

    // 0x181338d41: mov rcx, qword ptr [rax + 0xc8]
    rcx = v2051;

    // 0x181338d4f: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2247;

    // 0x181338d5d: mov rcx, qword ptr [rax + 0x138]
    rcx = v2053;

    // 0x181338da6: mov r14, rax
    r14 = v4251;

    // 0x181338db3: mov r8, r11
    r8 = v3761;

    // 0x181338db6: xor r8, rdx
    r8 = v4255;

    // 0x181338dbd: mov rcx, r8
    rcx = v4266;

    // 0x181338dc4: mov rdi, r8
    rdi = v4266;

    // 0x181338dea: add rsi, r10
    rsi = v3995;

    // 0x181338ded: mov rax, rdi
    rax = v4326;

    // 0x181338df0: sub rax, rsi
    rax = t59;

    // 0x181338dfd: add rbx, rax
    rbx = t60;

    // 0x181338e04: add rbx, rsi
    rbx = v4344;

    // 0x181338e11: mov r8, r12
    r8 = v4249;

    // 0x181338e14: xor r8, rsi
    r8 = v4384;

    // 0x181338e1b: mov rcx, r8
    rcx = v4395;

    // 0x181338e22: mov rdx, r8
    rdx = v4395;

    // 0x181338e36: mov r10, r12
    r10 = v4249;

    // 0x181338e39: xor r10, r9
    r10 = v4424;

    // 0x181338e40: mov rcx, r10
    rcx = v4435;

    // 0x181338e47: mov rax, r10
    rax = v4435;

    // 0x181338e79: mov r10, r12
    r10 = v4249;

    // 0x181338e7c: mov r8, r12
    r8 = v4249;

    // 0x181338e7f: xor r8, rdx
    r8 = v4502;

    // 0x181338e86: mov rcx, r8
    rcx = v4515;

    // 0x181338e8d: mov r9, r8
    r9 = v4515;

    // 0x181338eae: mov r14, qword ptr [rbp - 0x88]
    r14 = v2865;

    // 0x181338eb8: mov r13, qword ptr [rbp - 8]
    r13 = v2906;

    // 0x181338ec9: mov rdi, rbx
    rdi = v4376;

    // 0x181338ecc: sub r15, rbx
    r15 = t61;

    // 0x181338eda: mov r12, r15
    r12 = v4609;

    // 0x181338eee: mov r8, r10
    r8 = v4504;

    // 0x181338ef8: xor r8, rdx
    r8 = v4624;

    // 0x181338eff: mov rcx, r8
    rcx = v4646;

    // 0x181338f06: mov r9, r8
    r9 = v4646;

    // 0x181338f39: mov r9, r10
    r9 = v4504;

    // 0x181338f3c: xor r9, r8
    r9 = v4719;

    // 0x181338f43: mov rcx, r9
    rcx = v4730;

    // 0x181338f4a: mov rdx, r9
    rdx = v4730;

    // 0x181338f5a: mov r15, rbx
    r15 = v4761;

    // 0x181338f67: sub rdx, rdi
    rdx = t62;

    // 0x181338f6a: mov rax, rdi
    rax = v4586;

    // 0x181338f78: sub rdx, r12
    rdx = v4788;

    // 0x181338f85: mov r8, r11
    r8 = v3761;

    // 0x181338f88: xor r8, rsi
    r8 = v4828;

    // 0x181338f8f: mov rcx, r8
    rcx = v4839;

    // 0x181338f96: mov rbx, r8
    rbx = v4839;

    // 0x181338faa: add r10, rdx
    r10 = t63;

    // 0x181338fbe: mov rsi, r11
    rsi = v3761;

    // 0x181338fc1: xor rsi, rdx
    rsi = v4889;

    // 0x181338fc8: mov rcx, rsi
    rcx = v4900;

    // 0x181338fcf: mov r8, rsi
    r8 = v4900;

    // 0x181338ffa: mov r8, r11
    r8 = v3761;

    // 0x181338ffd: xor r8, rdx
    r8 = v4956;

    // 0x181339004: mov rcx, r8
    rcx = v4967;

    // 0x18133900b: mov r9, r8
    r9 = v4967;

    // 0x181339037: mov r14, qword ptr [rbp - 0x10]
    r14 = v2975;

    // 0x181339042: add rdi, rax
    rdi = v4796;

    // 0x181339056: sub rax, rdi
    rax = t64;

    // 0x181339080: mov r9, r11
    r9 = v3761;

    // 0x181339083: xor r9, r8
    r9 = v5117;

    // 0x18133908a: mov rcx, r9
    rcx = v5128;

    // 0x181339091: mov r10, r9
    r10 = v5128;

    // 0x1813390c3: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3362;

    // 0x1813390c7: or rcx, qword ptr [rbp - 0x50]
    rcx = t65;

    // 0x1813390cb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3302;

    // 0x1813390cf: or rsi, rcx
    rsi = t66;

    // 0x1813390d2: mov r8, r15
    r8 = v4768;

    // 0x1813390d5: mov rax, r15
    rax = v4768;

    // 0x1813390d8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4596;

    // 0x1813390dc: or rax, rdi
    rax = v5232;

    // 0x1813390e3: mov r10, qword ptr [rbp - 0x18]
    r10 = v3547;

    // 0x1813390e7: or rsi, r10
    rsi = v5221;

    // 0x1813390ea: or rsi, r12
    rsi = v5254;

    // 0x1813390ed: or rsi, r14
    rsi = v5261;

    // 0x1813390f0: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4297;

    // 0x1813390f7: or rsi, r15
    rsi = v5268;

    // 0x1813390fa: or rsi, rax
    rsi = v5277;

    // 0x181339107: imul rcx, rsi
    rcx = t67;

    // 0x181339115: add rax, rcx
    rax = t68;

    // 0x181339122: mov r9, r11
    r9 = v3761;

    // 0x181339125: xor r9, r13
    r9 = v5307;

    // 0x18133912c: mov rcx, r9
    rcx = v5318;

    // 0x181339133: mov rsi, r9
    rsi = v5318;

    // 0x18133914f: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3399;

    // 0x181339156: imul rcx, r11
    rcx = t69;

    // 0x181339164: add rax, rcx
    rax = t70;

    // 0x18133916f: sub rcx, rax
    rcx = v5366;

    // 0x18133917c: add rax, rcx
    rax = t71;

    // 0x181339187: sub rcx, rax
    rcx = v5395;

    // 0x181339194: add rax, rcx
    rax = t72;

    // 0x18133919f: sub rcx, rax
    rcx = v5428;

    // 0x1813391ac: add r10, rcx
    r10 = t73;

    // 0x1813391c4: mov rax, rsi
    rax = v5505;

    // 0x1813391c7: sub rax, qword ptr [rbp - 0xe0]
    rax = t74;

    // 0x1813391ce: sub rax, qword ptr [rbp - 0x20]
    rax = v5514;

    // 0x1813391d2: sub rax, qword ptr [rbp - 8]
    rax = v5522;

    // 0x1813391d6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5082;

    // 0x1813391dd: sub rax, rdx
    rax = v5530;

    // 0x1813391ea: add r8, rax
    r8 = t75;

    // 0x1813391ed: mov rax, qword ptr [rbp - 0xd8]
    rax = v5051;

    // 0x1813391f4: add rax, qword ptr [rbp - 0xb8]
    rax = t76;

    // 0x1813391fb: add rax, rdx
    rax = v5560;

    // 0x181339208: add rdx, rax
    rdx = t77;

    // 0x18133920f: add rdx, r8
    rdx = v5578;

    // 0x181339212: mov r9, rdx
    r9 = v5590;

    // 0x181339219: mov r8, qword ptr [rbp - 0x58]
    r8 = v3639;

    // 0x18133921d: add r8, qword ptr [rbp - 0x68]
    r8 = v3618;

    // 0x181339221: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3567;

    // 0x181339225: sub rdx, qword ptr [rbp - 0x60]
    rdx = t78;

    // 0x181339229: mov rax, qword ptr [rbp - 0x98]
    rax = v3803;

    // 0x181339230: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4326;

    // 0x181339234: sub rdi, rax
    rdi = t79;

    // 0x181339241: add rbx, rdi
    rbx = t80;

    // 0x18133924c: sub rsi, rax
    rsi = t81;

    // 0x18133924f: sub rsi, rbx
    rsi = v5668;

    // 0x18133925c: add rax, rsi
    rax = t82;

    // 0x18133925f: mov rsi, rax
    rsi = v5686;

    // 0x181339262: sub rcx, r10
    rcx = v5461;

    // 0x18133926f: add rax, rcx
    rax = t83;

    // 0x181339272: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5080;

    // 0x181339281: sub rcx, rax
    rcx = v5696;

    // 0x18133928e: add rax, rcx
    rax = t84;

    // 0x1813392a1: or r14, rdi
    r14 = v5714;

    // 0x1813392a4: mov rax, rdx
    rax = v5623;

    // 0x1813392ab: mov rbx, r15
    rbx = v5275;

    // 0x1813392ae: mov rcx, r8
    rcx = v5613;

    // 0x1813392b1: add rcx, rax
    rcx = v5794;

    // 0x1813392b4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3673;

    // 0x1813392b8: sub rsi, rax
    rsi = v5804;

    // 0x1813392bb: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3966;

    // 0x1813392bf: sub rdx, rax
    rdx = v5814;

    // 0x1813392c2: mov r12, qword ptr [rbp - 0x10]
    r12 = v5234;

    // 0x1813392ca: add rcx, rsi
    rcx = v5796;

    // 0x1813392cd: sub rdx, rsi
    rdx = v5816;

    // 0x1813392d8: add rdx, rcx
    rdx = v5830;

    // 0x1813392db: mov rax, qword ptr [rbp - 0x80]
    rax = v4046;

    // 0x1813392e6: mov r9, qword ptr [rbp - 0x100]
    r9 = v4101;

    // 0x1813392ed: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4179;

    // 0x1813392f4: sub r9, rsi
    r9 = t85;

    // 0x181339301: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t86;

    // 0x181339309: sub rdx, qword ptr [rbp - 0x90]
    rdx = v5907;

    // 0x181339310: mov rax, r11
    rax = v5364;

    // 0x181339313: imul rdx, r11
    rdx = t87;

    // 0x181339321: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2865;

    // 0x181339339: imul r15, qword ptr [rbp - 0xa8]
    r15 = t88;

    // 0x18133934e: add r15, r8
    r15 = t89;

    // 0x181339351: imul r15, r11
    r15 = t90;

    // 0x18133935f: imul r10, r11
    r10 = t91;

    // 0x181339363: imul rax, r9
    rax = t92;

    // 0x181339382: mov r11, qword ptr [rbp - 0x108]
    r11 = v4140;

    // 0x181339393: mov rcx, r13
    rcx = v6017;

    // 0x181339396: sub rcx, rsi
    rcx = t93;

    // 0x181339399: sub rcx, rax
    rcx = t94;

    // 0x1813393a1: add rcx, rax
    rcx = v5981;

    // 0x1813393a4: mov rax, r11
    rax = v6007;

    // 0x1813393a7: sub rax, rcx
    rax = t95;

    // 0x1813393aa: sub rax, rsi
    rax = t96;

    // 0x1813393ad: add rsi, rcx
    rsi = t97;

    // 0x1813393b0: sub r9, rcx
    r9 = t98;

    // 0x1813393b7: add rsi, r9
    rsi = v6084;

    // 0x1813393ba: add rcx, r9
    rcx = v6058;

    // 0x1813393ca: add rax, r13
    rax = t99;

    // 0x1813393cd: sub rax, r9
    rax = v6129;

    // 0x1813393d0: neg rcx
    rcx = t100;

    // 0x1813393d7: add rsi, rcx
    rsi = v6104;

    // 0x1813393da: sub rax, rcx
    rax = v6137;

    // 0x1813393e7: add rcx, rax
    rcx = t101;

    // 0x1813393ee: add rcx, rsi
    rcx = v6157;

    // 0x1813393f1: mov rax, qword ptr [rbp - 0x80]
    rax = v4046;

    // 0x1813393f9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4127;

    // 0x181339400: sub rcx, r11
    rcx = t102;

    // 0x18133940d: mov rax, rdi
    rax = v5927;

    // 0x181339413: sub rcx, rsi
    rcx = t103;

    // 0x181339416: mov rdi, rcx
    rdi = v6229;

    // 0x181339423: add rcx, rdi
    rcx = t104;

    // 0x18133943d: or r9, qword ptr [rbp - 0x130]
    r9 = v2822;

    // 0x181339444: mov rax, r11
    rax = v6007;

    // 0x181339451: mov r14, qword ptr [rbp - 0x90]
    r14 = v4504;

    // 0x181339458: add r14, rdx
    r14 = v5921;

    // 0x18133945b: sub rax, r14
    rax = t105;

    // 0x18133945e: add rax, rdi
    rax = t106;

    // 0x181339464: or r9, rbx
    r9 = v6269;

    // 0x181339467: or r9, r12
    r9 = v6337;

    // 0x18133946a: imul rcx, r9
    rcx = v6241;

    // 0x18133946e: sub rdi, rcx
    rdi = t107;

    // 0x181339471: add rcx, r11
    rcx = t108;

    // 0x181339474: mov rsi, r14
    rsi = v6305;

    // 0x181339477: sub r11, r14
    r11 = t109;

    // 0x181339484: add r11, r14
    r11 = t110;

    // 0x181339487: mov r12, qword ptr [rbp - 0x18]
    r12 = v3547;

    // 0x18133948f: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4114;

    // 0x181339496: sub r14, rsi
    r14 = t111;

    // 0x181339499: add rsi, r11
    rsi = v6371;

    // 0x18133949c: sub r14, r11
    r14 = v6399;

    // 0x18133949f: add rdx, r11
    rdx = v5921;

    // 0x1813394a2: sub rax, r11
    rax = v6321;

    // 0x1813394a9: add rsi, r14
    rsi = v6407;

    // 0x1813394ac: add rdx, r14
    rdx = v6423;

    // 0x1813394af: sub rax, r14
    rax = v6431;

    // 0x1813394b2: neg rdx
    rdx = t112;

    // 0x1813394b5: mov r11, qword ptr [rbp - 0x10]
    r11 = v5234;

    // 0x1813394bd: add rsi, rdx
    rsi = v6443;

    // 0x1813394c0: sub rax, rdx
    rax = v6459;

    // 0x1813394cd: add rdx, rax
    rdx = t113;

    // 0x1813394d0: mov r14, qword ptr [rbp - 0x30]
    r14 = v5779;

    // 0x1813394d8: add rdx, rsi
    rdx = v6481;

    // 0x1813394db: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4046;

    // 0x1813394f0: add rax, rdi
    rax = t114;

    // 0x1813394fd: add rcx, rdx
    rcx = t115;

    // 0x181339504: add rcx, rax
    rcx = v6546;

    // 0x18133950e: mov rdi, rsi
    rdi = v6521;

    // 0x181339511: mov rax, qword ptr [rbp - 0x38]
    rax = v5929;

    // 0x181339515: add rax, r15
    rax = t116;

    // 0x181339518: mov rdx, qword ptr [rbp - 0x118]
    rdx = v4088;

    // 0x18133951f: sub rdx, rax
    rdx = t117;

    // 0x181339522: mov rsi, rax
    rsi = v6581;

    // 0x18133952f: add rdx, rax
    rdx = t118;

    // 0x181339532: mov rax, rdx
    rax = v6603;

    // 0x181339539: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4153;

    // 0x181339540: add rcx, r8
    rcx = t119;

    // 0x181339543: sub rcx, r15
    rcx = t120;

    // 0x181339546: sub rcx, rax
    rcx = v6627;

    // 0x18133954d: add r8, qword ptr [rbp - 0x120]
    r8 = t121;

    // 0x181339554: sub r8, r15
    r8 = t122;

    // 0x181339557: sub r8, rax
    r8 = v6655;

    // 0x18133955a: sub r8, rcx
    r8 = v6663;

    // 0x181339561: sub rdx, rax
    rdx = v6603;

    // 0x181339564: add rax, rsi
    rax = v6599;

    // 0x181339567: sub rdx, rcx
    rdx = v6683;

    // 0x18133956a: add rax, rcx
    rax = v6691;

    // 0x18133956d: sub rdx, r8
    rdx = v6699;

    // 0x181339570: add rax, r8
    rax = v6707;

    // 0x18133957d: add rcx, rax
    rcx = t123;

    // 0x181339584: add rcx, rdx
    rcx = v6733;

    // 0x18133958e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = t124;

    // 0x181339595: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5987;

    // 0x181339599: sub rcx, rsi
    rcx = t125;

    // 0x1813395a6: add rax, rcx
    rax = t126;

    // 0x1813395a9: imul rax, r9
    rax = v6778;

    // 0x1813395b0: sub r13, rax
    r13 = t127;

    // 0x1813395bd: add rcx, r13
    rcx = t128;

    // 0x1813395c4: add rax, qword ptr [rbp - 0x78]
    rax = t129;

    // 0x1813395c8: add rax, rcx
    rax = v6820;

    // 0x1813395cb: mov r12, rdi
    r12 = v6577;

    // 0x1813395d5: mov rax, qword ptr [rbp - 0x50]
    rax = v5347;

    // 0x1813395e0: mov rax, qword ptr [rbp - 0x98]
    rax = v3803;

    // 0x1813395e7: add rax, qword ptr [rbp - 0xb8]
    rax = t130;

    // 0x1813395ee: add rax, qword ptr [rbp - 0x68]
    rax = v6864;

    // 0x1813395f2: mov rcx, rax
    rcx = v6872;

    // 0x1813395ff: add rax, rcx
    rax = t131;

    // 0x181339602: add rax, qword ptr [rbp - 0x60]
    rax = v6884;

    // 0x18133960d: add r10, qword ptr [rbp - 0x128]
    r10 = t132;

    // 0x181339614: add r10, qword ptr [rbp - 0x48]
    r10 = v6911;

    // 0x181339618: add r10, qword ptr [rbp - 0x40]
    r10 = v6919;

    // 0x18133961c: add r10, qword ptr [rbp - 0x28]
    r10 = v6927;

    // 0x181339620: add r10, qword ptr [rbp - 0xc8]
    r10 = v6935;

    // 0x181339627: add r10, qword ptr [rbp - 8]
    r10 = v6943;

    // 0x18133962b: add r10, qword ptr [rbp - 0x70]
    r10 = v6951;

    // 0x181339639: add rax, r10
    rax = t133;

    // 0x18133963c: add rax, qword ptr [rbp - 0x20]
    rax = t134;

    // 0x181339647: pop rbp
    rbp = v2057;

    // 0x1803beffd: mov rsp, r12
    rsp = v6836;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5861;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6187;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6513;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6558;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v6745;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6828;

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
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6849;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7027;

    // 0x18014a178: mov rax, rcx
    rax = v7025;

    // 0x18014a185: mov rsi, rcx
    rsi = v7025;

    // 0x18014a188: imul rsi, r11
    rsi = t135;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7133;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t136;

    // 0x18014a193: mov rcx, rsi
    rcx = v7133;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t137;

    // 0x18014a19a: shr rdx, cl
    rdx = t138;

    // 0x18014a19d: xor rdx, rsi
    rdx = t139;

    // 0x18014a1a0: imul rdx, r11
    rdx = t140;

    // 0x18014a1a4: xor rdx, rax
    rdx = t141;

    // 0x18014a1b1: imul rax, rdx
    rax = t142;

    // 0x18014a1bf: xor rcx, rax
    rcx = t143;

    // 0x18014a1d1: imul rdx, rax
    rdx = t144;

    // 0x18014a1df: xor rsi, rdx
    rsi = t145;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7188;

    // 0x18014a1ea: mov rax, r11
    rax = v7218;

    // 0x18014a1ed: mul r10
    rax = t146;
    rdx = t147;

    // 0x18014a1f0: div r8
    rax = t148;
    rdx = t149;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee7f = t157;
    *(uint8_t*)0x7fff001fee7e = t158;
    *(uint8_t*)0x7fff001fee7d = t159;
    *(uint8_t*)0x7fff001fee7c = t160;
    *(uint8_t*)0x7fff001fee7b = t161;
    *(uint8_t*)0x7fff001fee7a = t162;
    *(uint8_t*)0x7fff001fee79 = t163;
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
    *(uint8_t*)0x7fff001fee27 = t164;
    *(uint8_t*)0x7fff001fee26 = t165;
    *(uint8_t*)0x7fff001fee25 = t166;
    *(uint8_t*)0x7fff001fee24 = t167;
    *(uint8_t*)0x7fff001fee23 = t168;
    *(uint8_t*)0x7fff001fee22 = t169;
    *(uint8_t*)0x7fff001fee21 = t170;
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
    *(uint8_t*)0x7fff001feebf = t171;
    *(uint8_t*)0x7fff001feebe = t172;
    *(uint8_t*)0x7fff001feebd = t173;
    *(uint8_t*)0x7fff001feebc = t174;
    *(uint8_t*)0x7fff001feebb = t175;
    *(uint8_t*)0x7fff001feeba = t176;
    *(uint8_t*)0x7fff001feeb9 = t177;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t178;
    *(uint8_t*)0x7fff001feec6 = t179;
    *(uint8_t*)0x7fff001feec5 = t180;
    *(uint8_t*)0x7fff001feec4 = t181;
    *(uint8_t*)0x7fff001feec3 = t182;
    *(uint8_t*)0x7fff001feec2 = t183;
    *(uint8_t*)0x7fff001feec1 = t184;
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
    *(uint8_t*)0x7fff001feee7 = t185;
    *(uint8_t*)0x7fff001feee6 = t186;
    *(uint8_t*)0x7fff001feee5 = t187;
    *(uint8_t*)0x7fff001feee4 = t188;
    *(uint8_t*)0x7fff001feee3 = t189;
    *(uint8_t*)0x7fff001feee2 = t190;
    *(uint8_t*)0x7fff001feee1 = t191;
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
    *(uint8_t*)0x7fff001feeff = t192;
    *(uint8_t*)0x7fff001feefe = t193;
    *(uint8_t*)0x7fff001feefd = t194;
    *(uint8_t*)0x7fff001feefc = t195;
    *(uint8_t*)0x7fff001feefb = t196;
    *(uint8_t*)0x7fff001feefa = t197;
    *(uint8_t*)0x7fff001feef9 = t198;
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
    *(uint8_t*)0x7fff001fef0f = t199;
    *(uint8_t*)0x7fff001fef0e = t200;
    *(uint8_t*)0x7fff001fef0d = t201;
    *(uint8_t*)0x7fff001fef0c = t202;
    *(uint8_t*)0x7fff001fef0b = t203;
    *(uint8_t*)0x7fff001fef0a = t204;
    *(uint8_t*)0x7fff001fef09 = t205;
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
    *(uint8_t*)0x7fff001fef37 = t206;
    *(uint8_t*)0x7fff001fef36 = t207;
    *(uint8_t*)0x7fff001fef35 = t208;
    *(uint8_t*)0x7fff001fef34 = t209;
    *(uint8_t*)0x7fff001fef33 = t210;
    *(uint8_t*)0x7fff001fef32 = t211;
    *(uint8_t*)0x7fff001fef31 = t212;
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
    *(uint8_t*)0x7fff001fef67 = t213;
    *(uint8_t*)0x7fff001fef66 = t214;
    *(uint8_t*)0x7fff001fef65 = t215;
    *(uint8_t*)0x7fff001fef64 = t216;
    *(uint8_t*)0x7fff001fef63 = t217;
    *(uint8_t*)0x7fff001fef62 = t218;
    *(uint8_t*)0x7fff001fef61 = t219;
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
    *(uint8_t*)0x7fff001fef7f = t220;
    *(uint8_t*)0x7fff001fef7e = t221;
    *(uint8_t*)0x7fff001fef7d = t222;
    *(uint8_t*)0x7fff001fef7c = t223;
    *(uint8_t*)0x7fff001fef7b = t224;
    *(uint8_t*)0x7fff001fef7a = t225;
    *(uint8_t*)0x7fff001fef79 = t226;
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
    *(uint8_t*)0x7fff001fefbf = t227;
    *(uint8_t*)0x7fff001fefbe = t228;
    *(uint8_t*)0x7fff001fefbd = t229;
    *(uint8_t*)0x7fff001fefbc = t230;
    *(uint8_t*)0x7fff001fefbb = t231;
    *(uint8_t*)0x7fff001fefba = t232;
    *(uint8_t*)0x7fff001fefb9 = t233;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803d6a8c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180da3166: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180da3177: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1813388cb: push rbp
    *(uint8_t*)0x7fff001fee37 = t227;
    *(uint8_t*)0x7fff001fee36 = t228;
    *(uint8_t*)0x7fff001fee35 = t229;
    *(uint8_t*)0x7fff001fee34 = t230;
    *(uint8_t*)0x7fff001fee33 = t231;
    *(uint8_t*)0x7fff001fee32 = t232;
    *(uint8_t*)0x7fff001fee31 = t233;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1813388fc: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd56ec9d55c44f129;

    // 0x181338902: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2822;

    // 0x181338916: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xd56ec9d55c44f12a;

    // 0x181338956: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xc0d9d085efbe645a;

    // 0x18133895d: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2906;

    // 0x181338992: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xa255fc2665b3eb7e;

    // 0x18133899c: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2975;

    // 0x181338a96: cmp r14, rcx
    *(bytes<0>*)<sym> = t234;

    // 0x181338a9d: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3302;

    // 0x181338ab9: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3333;

    // 0x181338ad1: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3362;

    // 0x181338adf: and r10d, r8d
    *(bytes<0>*)<sym> = t235;

    // 0x181338af9: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xb6;
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x181338b27: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x53;
    *(uint8_t*)0x7fff001fedae = 0x8d;
    *(uint8_t*)0x7fff001fedad = 0x5d;
    *(uint8_t*)0x7fff001fedac = 0xdd;
    *(uint8_t*)0x7fff001fedab = 0x1;
    *(uint8_t*)0x7fff001fedaa = 0x47;
    *(uint8_t*)0x7fff001feda9 = 0x5c;
    *(uint64_t*)0x7fff001feda8 = v2865;

    // 0x181338b5a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3547;

    // 0x181338b66: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t236;
    *(uint8_t*)0x7fff001fedc6 = t237;
    *(uint8_t*)0x7fff001fedc5 = t238;
    *(uint8_t*)0x7fff001fedc4 = t239;
    *(uint8_t*)0x7fff001fedc3 = t240;
    *(uint8_t*)0x7fff001fedc2 = t241;
    *(uint8_t*)0x7fff001fedc1 = t242;
    *(uint64_t*)0x7fff001fedc0 = v3567;

    // 0x181338b70: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = t243;
    *(uint8_t*)0x7fff001fed46 = t244;
    *(uint8_t*)0x7fff001fed45 = t245;
    *(uint8_t*)0x7fff001fed44 = t246;
    *(uint8_t*)0x7fff001fed43 = t247;
    *(uint8_t*)0x7fff001fed42 = t248;
    *(uint8_t*)0x7fff001fed41 = t249;
    *(uint64_t*)0x7fff001fed40 = v3399;

    // 0x181338b83: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t250;
    *(uint8_t*)0x7fff001fed16 = t251;
    *(uint8_t*)0x7fff001fed15 = t252;
    *(uint8_t*)0x7fff001fed14 = t253;
    *(uint8_t*)0x7fff001fed13 = t254;
    *(uint8_t*)0x7fff001fed12 = t255;
    *(uint8_t*)0x7fff001fed11 = t256;
    *(uint64_t*)0x7fff001fed10 = v3605;

    // 0x181338b8e: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t257;
    *(uint8_t*)0x7fff001fedce = t258;
    *(uint8_t*)0x7fff001fedcd = t259;
    *(uint8_t*)0x7fff001fedcc = t260;
    *(uint8_t*)0x7fff001fedcb = t261;
    *(uint8_t*)0x7fff001fedca = t262;
    *(uint8_t*)0x7fff001fedc9 = t263;
    *(uint64_t*)0x7fff001fedc8 = v3618;

    // 0x181338b99: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3639;

    // 0x181338ba0: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t264;
    *(uint8_t*)0x7fff001fedd6 = t265;
    *(uint8_t*)0x7fff001fedd5 = t266;
    *(uint8_t*)0x7fff001fedd4 = t267;
    *(uint8_t*)0x7fff001fedd3 = t268;
    *(uint8_t*)0x7fff001fedd2 = t269;
    *(uint8_t*)0x7fff001fedd1 = t270;
    *(uint64_t*)0x7fff001fedd0 = v3654;

    // 0x181338ba7: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t271;
    *(uint8_t*)0x7fff001fedbe = t272;
    *(uint8_t*)0x7fff001fedbd = t273;
    *(uint8_t*)0x7fff001fedbc = t274;
    *(uint8_t*)0x7fff001fedbb = t275;
    *(uint8_t*)0x7fff001fedba = t276;
    *(uint8_t*)0x7fff001fedb9 = t277;
    *(uint64_t*)0x7fff001fedb8 = v3673;

    // 0x181338c0f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t278;
    *(uint8_t*)0x7fff001fed9e = t279;
    *(uint8_t*)0x7fff001fed9d = t280;
    *(uint8_t*)0x7fff001fed9c = t281;
    *(uint8_t*)0x7fff001fed9b = t282;
    *(uint8_t*)0x7fff001fed9a = t283;
    *(uint8_t*)0x7fff001fed99 = t284;
    *(uint64_t*)0x7fff001fed98 = v3803;

    // 0x181338c9d: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t285;
    *(uint8_t*)0x7fff001fedfe = t286;
    *(uint8_t*)0x7fff001fedfd = t287;
    *(uint8_t*)0x7fff001fedfc = t288;
    *(uint8_t*)0x7fff001fedfb = t289;
    *(uint8_t*)0x7fff001fedfa = t290;
    *(uint8_t*)0x7fff001fedf9 = t291;
    *(uint64_t*)0x7fff001fedf8 = v3966;

    // 0x181338cf3: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v4046;

    // 0x181338cfa: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x7e;
    *(uint8_t*)0x7fff001fed7e = 0xb6;
    *(uint8_t*)0x7fff001fed7d = 0xe3;
    *(uint8_t*)0x7fff001fed7c = 0x86;
    *(uint8_t*)0x7fff001fed7b = 0xc;
    *(uint8_t*)0x7fff001fed7a = 0x46;
    *(uint8_t*)0x7fff001fed79 = 0x77;
    *(uint64_t*)0x7fff001fed78 = v4075;

    // 0x181338d05: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t292;
    *(uint8_t*)0x7fff001fed1e = t293;
    *(uint8_t*)0x7fff001fed1d = t294;
    *(uint8_t*)0x7fff001fed1c = t295;
    *(uint8_t*)0x7fff001fed1b = t296;
    *(uint8_t*)0x7fff001fed1a = t297;
    *(uint8_t*)0x7fff001fed19 = t298;
    *(uint64_t*)0x7fff001fed18 = v4088;

    // 0x181338d10: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t299;
    *(uint8_t*)0x7fff001fed36 = t300;
    *(uint8_t*)0x7fff001fed35 = t301;
    *(uint8_t*)0x7fff001fed34 = t302;
    *(uint8_t*)0x7fff001fed33 = t303;
    *(uint8_t*)0x7fff001fed32 = t304;
    *(uint8_t*)0x7fff001fed31 = t305;
    *(uint64_t*)0x7fff001fed30 = v4101;

    // 0x181338d1e: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t306;
    *(uint8_t*)0x7fff001fed96 = t307;
    *(uint8_t*)0x7fff001fed95 = t308;
    *(uint8_t*)0x7fff001fed94 = t309;
    *(uint8_t*)0x7fff001fed93 = t310;
    *(uint8_t*)0x7fff001fed92 = t311;
    *(uint8_t*)0x7fff001fed91 = t312;
    *(uint64_t*)0x7fff001fed90 = v4114;

    // 0x181338d2c: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t313;
    *(uint8_t*)0x7fff001fed26 = t314;
    *(uint8_t*)0x7fff001fed25 = t315;
    *(uint8_t*)0x7fff001fed24 = t316;
    *(uint8_t*)0x7fff001fed23 = t317;
    *(uint8_t*)0x7fff001fed22 = t318;
    *(uint8_t*)0x7fff001fed21 = t319;
    *(uint64_t*)0x7fff001fed20 = v4127;

    // 0x181338d3a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xf0;
    *(uint64_t*)0x7fff001fed28 = v4140;

    // 0x181338d48: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t320;
    *(uint8_t*)0x7fff001fed8e = t321;
    *(uint8_t*)0x7fff001fed8d = t322;
    *(uint8_t*)0x7fff001fed8c = t323;
    *(uint8_t*)0x7fff001fed8b = t324;
    *(uint8_t*)0x7fff001fed8a = t325;
    *(uint8_t*)0x7fff001fed89 = t326;
    *(uint64_t*)0x7fff001fed88 = v4153;

    // 0x181338d56: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t327;
    *(uint8_t*)0x7fff001fed86 = t328;
    *(uint8_t*)0x7fff001fed85 = t329;
    *(uint8_t*)0x7fff001fed84 = t330;
    *(uint8_t*)0x7fff001fed83 = t331;
    *(uint8_t*)0x7fff001fed82 = t332;
    *(uint8_t*)0x7fff001fed81 = t333;
    *(uint64_t*)0x7fff001fed80 = v4166;

    // 0x181338d64: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t334;
    *(uint8_t*)0x7fff001fed3e = t335;
    *(uint8_t*)0x7fff001fed3d = t336;
    *(uint8_t*)0x7fff001fed3c = t337;
    *(uint8_t*)0x7fff001fed3b = t338;
    *(uint8_t*)0x7fff001fed3a = t339;
    *(uint8_t*)0x7fff001fed39 = t340;
    *(uint64_t*)0x7fff001fed38 = v4179;

    // 0x181338d75: mov qword ptr [rcx + rdx], r11
    *(uint8_t*)0x1803208df = 0x0;
    *(uint8_t*)0x1803208de = 0x0;
    *(uint8_t*)0x1803208dd = 0x0;
    *(uint8_t*)0x1803208dc = 0x0;
    *(uint8_t*)0x1803208db = 0x0;
    *(uint8_t*)0x1803208da = 0x0;
    *(uint8_t*)0x1803208d9 = 0x0;
    *(uint64_t*)0x1803208d8 = v3761;

    // 0x181338d92: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd548abd6c1454b86;

    // 0x181338dd5: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4297;

    // 0x181338de6: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4326;

    // 0x181338ed2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4596;

    // 0x181338ef1: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4504;

    // 0x181338f29: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd8ec96f3f61fbcf3;

    // 0x181338f6d: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t341;
    *(uint8_t*)0x7fff001fed56 = t342;
    *(uint8_t*)0x7fff001fed55 = t343;
    *(uint8_t*)0x7fff001fed54 = t344;
    *(uint8_t*)0x7fff001fed53 = t345;
    *(uint8_t*)0x7fff001fed52 = t346;
    *(uint8_t*)0x7fff001fed51 = t347;
    *(uint64_t*)0x7fff001fed50 = v4586;

    // 0x181338f74: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4613;

    // 0x181339030: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5023;

    // 0x181339045: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t348;
    *(uint8_t*)0x7fff001fed5e = t349;
    *(uint8_t*)0x7fff001fed5d = t350;
    *(uint8_t*)0x7fff001fed5c = t351;
    *(uint8_t*)0x7fff001fed5b = t352;
    *(uint8_t*)0x7fff001fed5a = t353;
    *(uint8_t*)0x7fff001fed59 = t354;
    *(uint64_t*)0x7fff001fed58 = v5051;

    // 0x181339061: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5082;

    // 0x181339068: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5080;

    // 0x1813390b5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x87b8e1b7f1112b30;

    // 0x1813390df: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5234;

    // 0x181339141: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5347;

    // 0x18133916b: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5380;

    // 0x181339183: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5413;

    // 0x18133919b: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5446;

    // 0x1813391b3: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5479;

    // 0x181339215: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t355;
    *(uint8_t*)0x7fff001fee16 = t356;
    *(uint8_t*)0x7fff001fee15 = t357;
    *(uint8_t*)0x7fff001fee14 = t358;
    *(uint8_t*)0x7fff001fee13 = t359;
    *(uint8_t*)0x7fff001fee12 = t360;
    *(uint8_t*)0x7fff001fee11 = t361;
    *(uint64_t*)0x7fff001fee10 = v5590;

    // 0x181339248: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5653;

    // 0x18133927d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5716;

    // 0x181339295: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5749;

    // 0x18133929d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5764;

    // 0x1813392d4: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5779;

    // 0x1813392df: mov qword ptr [rax], r9
    *(uint8_t*)0x7fff001fee47 = t362;
    *(uint8_t*)0x7fff001fee46 = t363;
    *(uint8_t*)0x7fff001fee45 = t364;
    *(uint8_t*)0x7fff001fee44 = t365;
    *(uint8_t*)0x7fff001fee43 = t366;
    *(uint8_t*)0x7fff001fee42 = t367;
    *(uint8_t*)0x7fff001fee41 = t368;
    *(uint64_t*)0x7fff001fee40 = v5598;

    // 0x1813392e2: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t369;
    *(uint8_t*)0x7fff001fee7e = t370;
    *(uint8_t*)0x7fff001fee7d = t371;
    *(uint8_t*)0x7fff001fee7c = t372;
    *(uint8_t*)0x7fff001fee7b = t373;
    *(uint8_t*)0x7fff001fee7a = t374;
    *(uint8_t*)0x7fff001fee79 = t375;
    *(uint64_t*)0x7fff001fee78 = v5861;

    // 0x18133932b: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x6a;
    *(uint8_t*)0x7fff001fedfe = 0x12;
    *(uint8_t*)0x7fff001fedfd = 0x49;
    *(uint8_t*)0x7fff001fedfc = 0xfe;
    *(uint8_t*)0x7fff001fedfb = 0xdf;
    *(uint8_t*)0x7fff001fedfa = 0x68;
    *(uint8_t*)0x7fff001fedf9 = 0x2c;
    *(uint64_t*)0x7fff001fedf8 = v5929;

    // 0x181339374: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xac;
    *(uint8_t*)0x7fff001fedde = 0xce;
    *(uint8_t*)0x7fff001feddd = 0x56;
    *(uint8_t*)0x7fff001feddc = 0xbe;
    *(uint8_t*)0x7fff001feddb = 0x74;
    *(uint8_t*)0x7fff001fedda = 0xf4;
    *(uint8_t*)0x7fff001fedd9 = 0x1c;
    *(uint64_t*)0x7fff001fedd8 = v5987;

    // 0x18133938f: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x33;
    *(uint8_t*)0x7fff001fedbe = 0xd1;
    *(uint8_t*)0x7fff001fedbd = 0x21;
    *(uint8_t*)0x7fff001fedbc = 0x33;
    *(uint8_t*)0x7fff001fedbb = 0x42;
    *(uint8_t*)0x7fff001fedba = 0x4f;
    *(uint8_t*)0x7fff001fedb9 = 0x87;
    *(uint64_t*)0x7fff001fedb8 = v6017;

    // 0x1813393f5: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t376;
    *(uint8_t*)0x7fff001feebe = t377;
    *(uint8_t*)0x7fff001feebd = t378;
    *(uint8_t*)0x7fff001feebc = t379;
    *(uint8_t*)0x7fff001feebb = t380;
    *(uint8_t*)0x7fff001feeba = t381;
    *(uint8_t*)0x7fff001feeb9 = t382;
    *(uint64_t*)0x7fff001feeb8 = v6187;

    // 0x181339447: sub qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t383;
    *(uint8_t*)0x7fff001fed86 = t384;
    *(uint8_t*)0x7fff001fed85 = t385;
    *(uint8_t*)0x7fff001fed84 = t386;
    *(uint8_t*)0x7fff001fed83 = t387;
    *(uint8_t*)0x7fff001fed82 = t388;
    *(uint8_t*)0x7fff001fed81 = t389;
    *(uint64_t*)0x7fff001fed80 = t124;

    // 0x1813394df: mov qword ptr [rsi + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t390;
    *(uint8_t*)0x7fff001feec6 = t391;
    *(uint8_t*)0x7fff001feec5 = t392;
    *(uint8_t*)0x7fff001feec4 = t393;
    *(uint8_t*)0x7fff001feec3 = t394;
    *(uint8_t*)0x7fff001feec2 = t395;
    *(uint8_t*)0x7fff001feec1 = t396;
    *(uint64_t*)0x7fff001feec0 = v6513;

    // 0x181339507: mov qword ptr [rsi + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t397;
    *(uint8_t*)0x7fff001feee6 = t398;
    *(uint8_t*)0x7fff001feee5 = t399;
    *(uint8_t*)0x7fff001feee4 = t400;
    *(uint8_t*)0x7fff001feee3 = t401;
    *(uint8_t*)0x7fff001feee2 = t402;
    *(uint8_t*)0x7fff001feee1 = t403;
    *(uint64_t*)0x7fff001feee0 = v6558;

    // 0x181339587: mov qword ptr [rdi + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t404;
    *(uint8_t*)0x7fff001fef0e = t405;
    *(uint8_t*)0x7fff001fef0d = t406;
    *(uint8_t*)0x7fff001fef0c = t407;
    *(uint8_t*)0x7fff001fef0b = t408;
    *(uint8_t*)0x7fff001fef0a = t409;
    *(uint8_t*)0x7fff001fef09 = t410;
    *(uint64_t*)0x7fff001fef08 = v6745;

    // 0x1813395ce: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t411;
    *(uint8_t*)0x7fff001fef36 = t412;
    *(uint8_t*)0x7fff001fef35 = t413;
    *(uint8_t*)0x7fff001fef34 = t414;
    *(uint8_t*)0x7fff001fef33 = t415;
    *(uint8_t*)0x7fff001fef32 = t416;
    *(uint8_t*)0x7fff001fef31 = t417;
    *(uint64_t*)0x7fff001fef30 = v6828;

    // 0x1813395d9: mov qword ptr [rdi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6849;

    // 0x181339606: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t418;
    *(uint8_t*)0x7fff001fefde = t419;
    *(uint8_t*)0x7fff001fefdd = t420;
    *(uint8_t*)0x7fff001fefdc = t421;
    *(uint8_t*)0x7fff001fefdb = t422;
    *(uint8_t*)0x7fff001fefda = t423;
    *(uint8_t*)0x7fff001fefd9 = t424;
    *(uint64_t*)0x7fff001fefd8 = v6892;

    // 0x1803bf000: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf0;
    *(uint64_t*)0x7fff001fee38 = 0x1803bf005;

    // 0x1803bf00d: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf0;
    *(uint64_t*)0x7fff001feff8 = 0x1803bf012;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t425;
    *(uint8_t*)0x7fff001feff6 = t426;
    *(uint8_t*)0x7fff001feff5 = t427;
    *(uint8_t*)0x7fff001feff4 = t428;
    *(uint8_t*)0x7fff001feff3 = t429;
    *(uint8_t*)0x7fff001feff2 = t430;
    *(uint8_t*)0x7fff001feff1 = t431;
    *(uint64_t*)0x7fff001feff0 = v7053;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t432;
    *(uint8_t*)0x7fff001fefee = t433;
    *(uint8_t*)0x7fff001fefed = t434;
    *(uint8_t*)0x7fff001fefec = t435;
    *(uint8_t*)0x7fff001fefeb = t436;
    *(uint8_t*)0x7fff001fefea = t437;
    *(uint8_t*)0x7fff001fefe9 = t438;
    *(uint64_t*)0x7fff001fefe8 = v7011;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t439;
    *(uint8_t*)0x7fff001fefe6 = t440;
    *(uint8_t*)0x7fff001fefe5 = t441;
    *(uint8_t*)0x7fff001fefe4 = t442;
    *(uint8_t*)0x7fff001fefe3 = t443;
    *(uint8_t*)0x7fff001fefe2 = t444;
    *(uint8_t*)0x7fff001fefe1 = t445;
    *(uint64_t*)0x7fff001fefe0 = v7045;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7039;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t446;
```
