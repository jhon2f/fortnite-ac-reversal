# Devirtualized pseudocode — chain driver_1403b7f3e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b7f3e` |
| seed | `0x2d51505915c9b33d` |
| insns_emulated | `4000` |
| expected_insns | `1128` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d2583e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1047 |
| raw mem_writes | 7039 |
| stmts after lifting | 8086 |
| constant-only writes before fold | 7185 |
| constant-only writes after fold  | 7185 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 6423 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.40 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25840
```

## CSE common sub-expressions

```
    t1 = (v3557 * v3544)
    t2 = zext<?>(v3574)
    t3 = (v3579 ^ v3577)
    t4 = (v3583 * v3577)
    t5 = (v3594 >> 0x3c)
    t6 = (v3603 >> 0x20)
    t7 = (v3605 >> (zext<64>(extract<7:0>(v3596)) & 0x3f))
    t8 = (v3612 ^ v3590)
    t9 = (v3637 * v3577)
   t10 = (v3650 ^ v3648)
   t11 = (v3652 * v3648)
   t12 = (v3663 >> 0x3c)
   t13 = (v3672 >> 0x20)
   t14 = (v3674 >> (zext<64>(extract<7:0>(v3665)) & 0x3f))
   t15 = (v3681 ^ v3659)
   t16 = (v3688 * v3648)
   t17 = (v3644 ^ v3695)
   t18 = (v3726 ^ v3719)
   t19 = concat(0x0, ((v3740 == 0) ? 0x1 : 0x0))
   t20 = (v3770 ^ v3768)
   t21 = (v3783 * v3768)
   t22 = (v3794 >> 0x3c)
   t23 = (v3803 >> 0x20)
   t24 = (v3805 >> (zext<64>(extract<7:0>(v3796)) & 0x3f))
   t25 = (v3812 ^ v3790)
   t26 = (v3819 * v3768)
   t27 = (v3826 ^ v3695)
   t28 = (v3848 ^ v3830)
   t29 = concat(0x0, ((v3862 == 0) ? 0x1 : 0x0))
   t30 = (v3890 ^ v3888)
   t31 = (v3892 * v3888)
   t32 = (v3903 >> 0x3c)
   t33 = (v3912 >> 0x20)
   t34 = (v3914 >> (zext<64>(extract<7:0>(v3905)) & 0x3f))
   t35 = (v3921 ^ v3899)
   t36 = (v3928 * v3888)
   t37 = (v3935 ^ v3695)
   t38 = concat(0x0, ((v3968 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((v3968 == 0) ? 0x1 : 0x0))
   t40 = (v3983 | v4332)
   t41 = (v4346 | v3875)
   t42 = (v4348 | v4339)
   t43 = (v4364 * v4362)
   t44 = extract<127:64>((zext<?>(v4364) * 0xd10d52c4b7015548))
   t45 = (v4375 * v4355)
   t46 = (v4373 + v4377)
   t47 = (v4389 * v4355)
   t48 = (v4397 * v4395)
   t49 = extract<127:64>((zext<?>(v4397) * 0xdb82504382181d0c))
   t50 = (v4400 + v4391)
   t51 = (v4404 + v4414)
   t52 = ((v4435 + v4406) + zext<?>(v4418))
   t53 = (v4456 + v4371)
   t54 = ((v4479 + v4381) + zext<?>(v4460))
   t55 = (v6185 ^ v6181)
   t56 = (v6187 * v6181)
   t57 = (v6198 >> 0x3c)
   t58 = (v6207 >> 0x20)
   t59 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
   t60 = (v6216 ^ v6194)
   t61 = (v6234 * v6181)
   t62 = (v6247 ^ v6245)
   t63 = (v6249 * v6245)
   t64 = (v6260 >> 0x3c)
   t65 = (v6269 >> 0x20)
   t66 = (v6271 >> (zext<64>(extract<7:0>(v6262)) & 0x3f))
   t67 = (v6278 ^ v6256)
   t68 = (v6285 * v6245)
   t69 = (v6292 ^ v6241)
   t70 = (v6305 ^ v6303)
   t71 = (v6307 * v6303)
   t72 = (v6318 >> 0x3c)
   t73 = (v6327 >> 0x20)
   t74 = (v6329 >> (zext<64>(extract<7:0>(v6320)) & 0x3f))
   t75 = (v6343 ^ v6296)
   t76 = (v6336 ^ v6314)
   t77 = (v6352 * v6303)
   t78 = (v6359 ^ v6241)
   t79 = (v6370 ^ v6363)
   t80 = (v6372 | v6345)
   t81 = concat(0x0, ((v6412 == 1) ? 0x1 : 0x0))
   t82 = (v6435 ^ v6433)
   t83 = (v6437 * v6433)
   t84 = (v6448 >> 0x3c)
   t85 = (v6457 >> 0x20)
   t86 = (v6459 >> (zext<64>(extract<7:0>(v6450)) & 0x3f))
   t87 = (v6466 ^ v6444)
   t88 = (v6488 * v6433)
   t89 = (v6495 ^ v6241)
   t90 = concat(0x0, ((v6530 == 1) ? 0x1 : 0x0))
   t91 = (v6183 ^ v6543)
   t92 = (v6545 * v6543)
   t93 = (v6556 >> 0x3c)
   t94 = (v6565 >> 0x20)
   t95 = (v6567 >> (zext<64>(extract<7:0>(v6558)) & 0x3f))
   t96 = (v6574 ^ v6552)
   t97 = (v6581 * v6543)
   t98 = (v6588 ^ v6241)
   t99 = (v6617 + v6609)
  t100 = (v6679 | v3735)
  t101 = concat(0x6794e6, ((v6686 == 1) ? 0x1 : 0x0))
  t102 = (v6721 ^ v6719)
  t103 = (v6723 * v6719)
  t104 = (v6734 >> 0x3c)
  t105 = (v6743 >> 0x20)
  t106 = (v6745 >> (zext<64>(extract<7:0>(v6736)) & 0x3f))
  t107 = (v6752 ^ v6730)
  t108 = (v6759 * v6719)
  t109 = (v6766 ^ v3695)
  t110 = (v6795 + v6787)
  t111 = (v7023 * v7025)
  t112 = (v6592 - v6227)
  t113 = (v7192 + v7184)
  t114 = (v6770 - v7360)
  t115 = (v7420 + v7412)
  t116 = (v7871 ^ v7867)
  t117 = (v7873 * v7867)
  t118 = (v7884 >> 0x3c)
  t119 = (v7893 >> 0x20)
  t120 = (v7895 >> (zext<64>(extract<7:0>(v7886)) & 0x3f))
  t121 = (v7869 ^ v7920)
  t122 = (v7922 * v7920)
  t123 = (v7933 >> 0x3c)
  t124 = (v7942 >> 0x20)
  t125 = (v7944 >> (zext<64>(extract<7:0>(v7935)) & 0x3f))
  t126 = zext<?>(v7958)
  t127 = zext<?>(v7966)
  t128 = zext<?>(v7971)
  t129 = zext<?>(v7979)
  t130 = zext<?>(v7984)
  t131 = concat(extract<63:8>(v7985), (extract<7:0>(v7984) ^ 0x2e))
  t132 = concat(extract<63:8>(v7985), ((extract<7:0>(v7984) ^ 0x2e) + 0xd1))
  t133 = (v8009 & 0xffffffffffffff00)
  t134 = zext<?>(v8023)
  t135 = (v8024 | v8020)
  t136 = (v8033 * v8026)
  t137 = (v8039 * v8041)
  t138 = concat(0x0, (((v3862 == 0) ? 0x1 : 0x0) | v3993))
  t139 = concat(0x0, (((v3740 == 0) ? 0x1 : 0x0) | 0x1))
  t140 = concat(0x0, ((((v3740 == 0) ? 0x1 : 0x0) | 0x1) | (((v3862 == 0) ? 0x1 : 0x0) | v3993)))
  t141 = concat(0x0, (((((v3740 == 0) ? 0x1 : 0x0) | 0x1) | (((v3862 == 0) ? 0x1 : 0x0) | v3993)) & 0x97))
  t142 = (v8235 - v8237)
  t143 = zext<?>(v8248)
  t144 = (v8239 * v8251)
  t145 = (v8258 + v8237)
  t146 = (v8383 * v3544)
  t147 = (v8385 * v8251)
  t148 = (v8389 + v3559)
  t149 = extract<63:56>(v2048)
  t150 = extract<55:48>(v2048)
  t151 = extract<47:40>(v2048)
  t152 = extract<39:32>(v2048)
  t153 = extract<31:24>(v2048)
  t154 = extract<23:16>(v2048)
  t155 = extract<15:8>(v2048)
  t156 = extract<63:56>(v2050)
  t157 = extract<55:48>(v2050)
  t158 = extract<47:40>(v2050)
  t159 = extract<39:32>(v2050)
  t160 = extract<31:24>(v2050)
  t161 = extract<23:16>(v2050)
  t162 = extract<15:8>(v2050)
  t163 = extract<63:56>(v2054)
  t164 = extract<55:48>(v2054)
  t165 = extract<47:40>(v2054)
  t166 = extract<39:32>(v2054)
  t167 = extract<31:24>(v2054)
  t168 = extract<23:16>(v2054)
  t169 = extract<15:8>(v2054)
  t170 = extract<63:56>(v2058)
  t171 = extract<55:48>(v2058)
  t172 = extract<47:40>(v2058)
  t173 = extract<39:32>(v2058)
  t174 = extract<31:24>(v2058)
  t175 = extract<23:16>(v2058)
  t176 = extract<15:8>(v2058)
  t177 = extract<63:56>(v2056)
  t178 = extract<55:48>(v2056)
  t179 = extract<47:40>(v2056)
  t180 = extract<39:32>(v2056)
  t181 = extract<31:24>(v2056)
  t182 = extract<23:16>(v2056)
  t183 = extract<15:8>(v2056)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2053)
  t192 = extract<55:48>(v2053)
  t193 = extract<47:40>(v2053)
  t194 = extract<39:32>(v2053)
  t195 = extract<31:24>(v2053)
  t196 = extract<23:16>(v2053)
  t197 = extract<15:8>(v2053)
  t198 = extract<63:56>(v2055)
  t199 = extract<55:48>(v2055)
  t200 = extract<47:40>(v2055)
  t201 = extract<39:32>(v2055)
  t202 = extract<31:24>(v2055)
  t203 = extract<23:16>(v2055)
  t204 = extract<15:8>(v2055)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2403)
  t213 = extract<55:48>(v2403)
  t214 = extract<47:40>(v2403)
  t215 = extract<39:32>(v2403)
  t216 = extract<31:24>(v2403)
  t217 = extract<23:16>(v2403)
  t218 = extract<15:8>(v2403)
  t219 = extract<63:56>(v2059)
  t220 = extract<55:48>(v2059)
  t221 = extract<47:40>(v2059)
  t222 = extract<39:32>(v2059)
  t223 = extract<31:24>(v2059)
  t224 = extract<23:16>(v2059)
  t225 = extract<15:8>(v2059)
  t226 = extract<63:56>(v2049)
  t227 = extract<55:48>(v2049)
  t228 = extract<47:40>(v2049)
  t229 = extract<39:32>(v2049)
  t230 = extract<31:24>(v2049)
  t231 = extract<23:16>(v2049)
  t232 = extract<15:8>(v2049)
  t233 = extract<63:56>(v2794)
  t234 = extract<55:48>(v2794)
  t235 = extract<47:40>(v2794)
  t236 = extract<39:32>(v2794)
  t237 = extract<31:24>(v2794)
  t238 = extract<23:16>(v2794)
  t239 = extract<15:8>(v2794)
  t240 = extract<63:56>(v3544)
  t241 = extract<55:48>(v3544)
  t242 = extract<47:40>(v3544)
  t243 = extract<39:32>(v3544)
  t244 = extract<31:24>(v3544)
  t245 = extract<23:16>(v3544)
  t246 = extract<15:8>(v3544)
  t247 = extract<63:56>(v3559)
  t248 = extract<55:48>(v3559)
  t249 = extract<47:40>(v3559)
  t250 = extract<39:32>(v3559)
  t251 = extract<31:24>(v3559)
  t252 = extract<23:16>(v3559)
  t253 = extract<15:8>(v3559)
  t254 = extract<31:0>(v3559)
  t255 = extract<63:56>(v3735)
  t256 = extract<55:48>(v3735)
  t257 = extract<47:40>(v3735)
  t258 = extract<39:32>(v3735)
  t259 = extract<31:24>(v3735)
  t260 = extract<23:16>(v3735)
  t261 = extract<15:8>(v3735)
  t262 = extract<63:56>(v3581)
  t263 = extract<55:48>(v3581)
  t264 = extract<47:40>(v3581)
  t265 = extract<39:32>(v3581)
  t266 = extract<63:56>(v3695)
  t267 = extract<55:48>(v3695)
  t268 = extract<47:40>(v3695)
  t269 = extract<39:32>(v3695)
  t270 = extract<31:24>(v3695)
  t271 = extract<23:16>(v3695)
  t272 = extract<15:8>(v3695)
  t273 = extract<63:56>(v3857)
  t274 = extract<55:48>(v3857)
  t275 = extract<47:40>(v3857)
  t276 = extract<39:32>(v3857)
  t277 = extract<31:24>(v3857)
  t278 = extract<23:16>(v3857)
  t279 = extract<15:8>(v3857)
  t280 = (v3939 - v3946)
  t281 = extract<63:56>(v4416)
  t282 = extract<55:48>(v4416)
  t283 = extract<47:40>(v4416)
  t284 = extract<39:32>(v4416)
  t285 = extract<31:24>(v4416)
  t286 = extract<23:16>(v4416)
  t287 = extract<15:8>(v4416)
  t288 = extract<63:56>(v4437)
  t289 = extract<55:48>(v4437)
  t290 = extract<47:40>(v4437)
  t291 = extract<39:32>(v4437)
  t292 = extract<31:24>(v4437)
  t293 = extract<23:16>(v4437)
  t294 = extract<15:8>(v4437)
  t295 = extract<63:56>(v4458)
  t296 = extract<55:48>(v4458)
  t297 = extract<47:40>(v4458)
  t298 = extract<39:32>(v4458)
  t299 = extract<31:24>(v4458)
  t300 = extract<23:16>(v4458)
  t301 = extract<15:8>(v4458)
  t302 = extract<63:56>(v4481)
  t303 = extract<55:48>(v4481)
  t304 = extract<47:40>(v4481)
  t305 = extract<39:32>(v4481)
  t306 = extract<31:24>(v4481)
  t307 = extract<23:16>(v4481)
  t308 = extract<15:8>(v4481)
  t309 = extract<63:56>(v4857)
  t310 = extract<55:48>(v4857)
  t311 = extract<47:40>(v4857)
  t312 = extract<39:32>(v4857)
  t313 = extract<31:24>(v4857)
  t314 = extract<23:16>(v4857)
  t315 = extract<15:8>(v4857)
  t316 = extract<63:56>(v5515)
  t317 = extract<55:48>(v5515)
  t318 = extract<47:40>(v5515)
  t319 = extract<39:32>(v5515)
  t320 = extract<31:24>(v5515)
  t321 = extract<23:16>(v5515)
  t322 = extract<15:8>(v5515)
  t323 = extract<63:56>(v5541)
  t324 = extract<55:48>(v5541)
  t325 = extract<47:40>(v5541)
  t326 = extract<39:32>(v5541)
  t327 = extract<31:24>(v5541)
  t328 = extract<23:16>(v5541)
  t329 = extract<15:8>(v5541)
  t330 = extract<63:56>(v5554)
  t331 = extract<55:48>(v5554)
  t332 = extract<47:40>(v5554)
  t333 = extract<39:32>(v5554)
  t334 = extract<31:24>(v5554)
  t335 = extract<23:16>(v5554)
  t336 = extract<15:8>(v5554)
  t337 = extract<63:56>(v5567)
  t338 = extract<55:48>(v5567)
  t339 = extract<47:40>(v5567)
  t340 = extract<39:32>(v5567)
  t341 = extract<31:24>(v5567)
  t342 = extract<23:16>(v5567)
  t343 = extract<15:8>(v5567)
  t344 = extract<63:56>(v5580)
  t345 = extract<55:48>(v5580)
  t346 = extract<47:40>(v5580)
  t347 = extract<39:32>(v5580)
  t348 = extract<31:24>(v5580)
  t349 = extract<23:16>(v5580)
  t350 = extract<15:8>(v5580)
  t351 = extract<63:56>(v5606)
  t352 = extract<55:48>(v5606)
  t353 = extract<47:40>(v5606)
  t354 = extract<39:32>(v5606)
  t355 = extract<31:24>(v5606)
  t356 = extract<23:16>(v5606)
  t357 = extract<15:8>(v5606)
  t358 = (v6508 - v6515)
  t359 = extract<63:56>(v7059)
  t360 = extract<55:48>(v7059)
  t361 = extract<47:40>(v7059)
  t362 = extract<39:32>(v7059)
  t363 = extract<31:24>(v7059)
  t364 = extract<23:16>(v7059)
  t365 = extract<15:8>(v7059)
  t366 = (extract<31:0>(v7880) ^ extract<31:0>(v7902))
  t367 = (0xdce8e649 * v7958)
  t368 = (extract<31:0>(v7929) ^ extract<31:0>(v7951))
  t369 = (0xddcdd8db * v7971)
  t370 = (v7979 ^ v7966)
  t371 = ((extract<7:0>(v7984) ^ 0x2e) + 0xd1)
  t372 = zext<?>(v8022)
  t373 = (((((v3740 == 0) ? 0x1 : 0x0) | 0x1) | (((v3862 == 0) ? 0x1 : 0x0) | v3993)) & 0x97)
  t374 = zext<?>(v8247)
  t375 = extract<63:56>(v8262)
  t376 = extract<55:48>(v8262)
  t377 = extract<47:40>(v8262)
  t378 = extract<39:32>(v8262)
  t379 = extract<31:24>(v8262)
  t380 = extract<23:16>(v8262)
  t381 = extract<15:8>(v8262)
  t382 = extract<63:56>(v8393)
  t383 = extract<55:48>(v8393)
  t384 = extract<47:40>(v8393)
  t385 = extract<39:32>(v8393)
  t386 = extract<31:24>(v8393)
  t387 = extract<23:16>(v8393)
  t388 = extract<15:8>(v8393)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1425327dd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1416ef066: mov rbp, rsp
    rbp = v2770;

    // 0x1416ef070: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1416ef078: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1416ef087: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1416ef08f: mov r11, r12
    r11 = v2673;

    // 0x1416ef0d3: mov rbx, rsi
    rbx = v2837;

    // 0x1416ef115: add r9, rax
    r9 = v2813;

    // 0x1416ef118: mov rax, r12
    rax = v2945;

    // 0x1416ef141: mov rdi, rdx
    rdi = v3002;

    // 0x1416ef154: sub rax, rcx
    rax = v3015;

    // 0x1416ef16f: add r9, rcx
    r9 = v3056;

    // 0x1416ef172: add r9, rdx
    r9 = v3064;

    // 0x1416ef1be: lea rdx, [rax + r8]
    rdx = v2794;

    // 0x1416ef1ca: mov rax, rcx
    rax = v3119;

    // 0x1416ef1cd: sub rax, rdx
    rax = v3176;

    // 0x1416ef1e8: add rdx, rcx
    rdx = v3192;

    // 0x1416ef1eb: mov r8, rdx
    r8 = v3211;

    // 0x1416ef203: mov rsi, r9
    rsi = v3232;

    // 0x1416ef20d: mov rcx, rsi
    rcx = v3245;

    // 0x1416ef214: mov rdi, rsi
    rdi = v3245;

    // 0x1416ef21e: add r8, rax
    r8 = v3186;

    // 0x1416ef236: mov rdx, r9
    rdx = v3232;

    // 0x1416ef240: mov rcx, rdx
    rcx = v3315;

    // 0x1416ef247: mov rsi, rdx
    rsi = v3315;

    // 0x1416ef24e: shr rsi, cl
    rsi = v3330;

    // 0x1416ef272: mov rsi, r9
    rsi = v3232;

    // 0x1416ef27c: mov rcx, rsi
    rcx = v3382;

    // 0x1416ef283: mov r8, rsi
    r8 = v3382;

    // 0x1416ef2ba: mov rsi, r9
    rsi = v3232;

    // 0x1416ef2c4: mov rcx, rsi
    rcx = v3476;

    // 0x1416ef2cb: mov r8, rsi
    r8 = v3476;

    // 0x1416ef2f1: mov rdi, rdx
    rdi = v3540;

    // 0x1416ef2f4: mov rcx, qword ptr [r11 + 0x120]
    rcx = v2057;

    // 0x1416ef30c: imul rdx, rcx
    rdx = t1;

    // 0x1416ef317: mov ecx, edx
    rcx = t2;

    // 0x1416ef323: mov r8, rcx
    r8 = v3575;

    // 0x1416ef326: mov r10, rcx
    r10 = v3575;

    // 0x1416ef329: xor r8, rsi
    r8 = t3;

    // 0x1416ef32c: imul r8, rsi
    r8 = t4;

    // 0x1416ef330: mov rcx, r8
    rcx = v3590;

    // 0x1416ef333: shr rcx, 0x3c
    rcx = t5;

    // 0x1416ef337: mov rdx, r8
    rdx = v3590;

    // 0x1416ef33a: shr rdx, 0x20
    rdx = t6;

    // 0x1416ef33e: shr rdx, cl
    rdx = t7;

    // 0x1416ef347: xor rdx, r8
    rdx = t8;

    // 0x1416ef34a: imul rdx, rsi
    rdx = t9;

    // 0x1416ef358: mov rsi, r10
    rsi = v3581;

    // 0x1416ef35b: xor rsi, rax
    rsi = t10;

    // 0x1416ef35e: imul rsi, rax
    rsi = t11;

    // 0x1416ef362: mov rcx, rsi
    rcx = v3659;

    // 0x1416ef365: shr rcx, 0x3c
    rcx = t12;

    // 0x1416ef369: mov rdi, rsi
    rdi = v3659;

    // 0x1416ef36c: shr rdi, 0x20
    rdi = t13;

    // 0x1416ef370: shr rdi, cl
    rdi = t14;

    // 0x1416ef373: xor rdi, rsi
    rdi = t15;

    // 0x1416ef376: imul rdi, rax
    rdi = t16;

    // 0x1416ef383: xor rdx, rdi
    rdx = t17;

    // 0x1416ef392: xor rcx, rdx
    rcx = t18;

    // 0x1416ef39c: setne al
    rax = t19;

    // 0x1416ef39f: mov r13, rax
    r13 = v3753;

    // 0x1416ef3b3: mov rdx, r10
    rdx = v3581;

    // 0x1416ef3bd: xor rdx, rax
    rdx = t20;

    // 0x1416ef3c0: imul rdx, rax
    rdx = t21;

    // 0x1416ef3c4: mov rcx, rdx
    rcx = v3790;

    // 0x1416ef3c7: shr rcx, 0x3c
    rcx = t22;

    // 0x1416ef3cb: mov rsi, rdx
    rsi = v3790;

    // 0x1416ef3ce: shr rsi, 0x20
    rsi = t23;

    // 0x1416ef3d2: shr rsi, cl
    rsi = t24;

    // 0x1416ef3d5: xor rsi, rdx
    rsi = t25;

    // 0x1416ef3d8: imul rsi, rax
    rsi = t26;

    // 0x1416ef3dc: xor rsi, rdi
    rsi = t27;

    // 0x1416ef3f2: xor rcx, rsi
    rcx = t28;

    // 0x1416ef3fc: setne bl
    rbx = t29;

    // 0x1416ef410: mov rdx, r10
    rdx = v3581;

    // 0x1416ef413: xor rdx, rax
    rdx = t30;

    // 0x1416ef416: imul rdx, rax
    rdx = t31;

    // 0x1416ef41a: mov rcx, rdx
    rcx = v3899;

    // 0x1416ef41d: shr rcx, 0x3c
    rcx = t32;

    // 0x1416ef421: mov rsi, rdx
    rsi = v3899;

    // 0x1416ef424: shr rsi, 0x20
    rsi = t33;

    // 0x1416ef428: shr rsi, cl
    rsi = t34;

    // 0x1416ef42b: xor rsi, rdx
    rsi = t35;

    // 0x1416ef42e: imul rsi, rax
    rsi = t36;

    // 0x1416ef432: xor rsi, rdi
    rsi = t37;

    // 0x1416ef447: sete dl
    rdx = t38;

    // 0x1416ef451: setne r11b
    r11 = t39;

    // 0x1416ef466: mov rsi, r9
    rsi = v3232;

    // 0x1416ef470: mov rcx, rsi
    rcx = v4007;

    // 0x1416ef477: mov rax, rsi
    rax = v4007;

    // 0x1416ef48b: mov rdx, r9
    rdx = v3232;

    // 0x1416ef495: mov rcx, rdx
    rcx = v4047;

    // 0x1416ef49c: mov r10, rdx
    r10 = v4047;

    // 0x1416ef4da: mov rdx, r9
    rdx = v3232;

    // 0x1416ef4e4: mov rcx, rdx
    rcx = v4143;

    // 0x1416ef4eb: mov rsi, rdx
    rsi = v4143;

    // 0x1416ef529: mov rcx, r9
    rcx = v4226;

    // 0x1416ef530: mov rsi, r9
    rsi = v4226;

    // 0x1416ef557: mov r9, r14
    r9 = v2807;

    // 0x1416ef55d: mov r14, qword ptr [rbp - 0x28]
    r14 = v3004;

    // 0x1416ef564: or rax, qword ptr [rbp - 0xe8]
    rax = v2889;

    // 0x1416ef577: or rcx, rax
    rcx = v4302;

    // 0x1416ef57a: or r11, rcx
    r11 = t40;

    // 0x1416ef57d: mov rsi, r13
    rsi = v3755;

    // 0x1416ef580: or rsi, rbx
    rsi = t41;

    // 0x1416ef583: or rsi, r11
    rsi = t42;

    // 0x1416ef590: mov rax, rsi
    rax = v4355;

    // 0x1416ef593: mul rcx
    rax = t43;
    rdx = t44;

    // 0x1416ef596: mov r8, rax
    r8 = v4366;

    // 0x1416ef599: mov rcx, rdx
    rcx = v4367;

    // 0x1416ef5a6: imul rax, rsi
    rax = t45;

    // 0x1416ef5aa: add rcx, rax
    rcx = t46;

    // 0x1416ef5b7: imul r10, rsi
    r10 = t47;

    // 0x1416ef5c5: mov rax, rsi
    rax = v4355;

    // 0x1416ef5c8: mul rdx
    rax = t48;
    rdx = t49;

    // 0x1416ef5cb: mov rbx, rax
    rbx = v4399;

    // 0x1416ef5ce: add rdx, r10
    rdx = t50;

    // 0x1416ef5db: add rbx, rsi
    rbx = t51;

    // 0x1416ef5ef: adc rax, rdx
    rax = t52;

    // 0x1416ef603: add rax, r8
    rax = t53;

    // 0x1416ef606: mov r13, rax
    r13 = v4458;

    // 0x1416ef61a: adc rax, rcx
    rax = t54;

    // 0x1416ef64e: mov rax, r12
    rax = v2945;

    // 0x1416ef661: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2870;

    // 0x1416ef669: mov r8, qword ptr [rbp - 8]
    r8 = v2792;

    // 0x1416ef670: add rsi, rcx
    rsi = v4564;

    // 0x1416ef6ac: add rsi, rax
    rsi = v4593;

    // 0x1416ef6d4: sub rcx, rax
    rcx = v4681;

    // 0x1416ef6e7: add rsi, rax
    rsi = v4707;

    // 0x1416ef6ee: add rsi, rdx
    rsi = v4715;

    // 0x1416ef6f8: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2809;

    // 0x1416ef6ff: mov rdi, qword ptr [r11 + 0xf0]
    rdi = v2406;

    // 0x1416ef706: mov r8, rdi
    r8 = v4748;

    // 0x1416ef717: mov rax, r8
    rax = v4752;

    // 0x1416ef71d: mov rcx, rax
    rcx = v4763;

    // 0x1416ef72e: mov r8, rdi
    r8 = v4748;

    // 0x1416ef744: mov r14, r8
    r14 = v4774;

    // 0x1416ef764: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3140;

    // 0x1416ef76b: sub r8, r10
    r8 = v4834;

    // 0x1416ef775: mov rdi, qword ptr [r11 + 0x30]
    rdi = v2050;

    // 0x1416ef779: add rdi, r8
    rdi = v4855;

    // 0x1416ef7a4: add rdi, qword ptr [r11 + 0xc0]
    rdi = v2390;

    // 0x1416ef7b2: add rax, rcx
    rax = v4768;

    // 0x1416ef7c1: mov rsi, rax
    rsi = v4918;

    // 0x1416ef7c7: add rsi, rsi
    rsi = v4938;

    // 0x1416ef7d4: lea rcx, [rax + rdi]
    rcx = v4953;

    // 0x1416ef7d8: mov r8, rcx
    r8 = v4955;

    // 0x1416ef7db: sub rcx, rsi
    rcx = v4955;

    // 0x1416ef7e4: mov rsi, rax
    rsi = v4918;

    // 0x1416ef82a: mov rcx, r14
    rcx = v4792;

    // 0x1416ef843: mov rax, rcx
    rax = v5107;

    // 0x1416ef849: mov r8, rax
    r8 = v5122;

    // 0x1416ef84c: mov r9, rdx
    r9 = v5123;

    // 0x1416ef84f: add r9, rcx
    r9 = v5107;

    // 0x1416ef85c: mov rax, r14
    rax = v4792;

    // 0x1416ef865: mov rcx, rax
    rcx = v5150;

    // 0x1416ef868: add r9, rsi
    r9 = v5116;

    // 0x1416ef86b: add rcx, r8
    rcx = v5127;

    // 0x1416ef871: mov r8, rdx
    r8 = v5173;

    // 0x1416ef8a7: mov r10, rcx
    r10 = v5165;

    // 0x1416ef8b4: mov rdx, rcx
    rdx = v5165;

    // 0x1416ef8e8: mov r8, rcx
    r8 = v5165;

    // 0x1416ef8fb: mov r9, rcx
    r9 = v5165;

    // 0x1416ef937: mov rdi, qword ptr [r11]
    rdi = v2710;

    // 0x1416ef941: mov rdi, qword ptr [r11 + 8]
    rdi = v2048;

    // 0x1416ef957: mov rdi, qword ptr [r11 + 0x50]
    rdi = v2054;

    // 0x1416ef962: mov rdi, qword ptr [r11 + 0x88]
    rdi = v2058;

    // 0x1416ef970: mov rdi, qword ptr [r11 + 0xe8]
    rdi = v2051;

    // 0x1416ef97e: mov rdi, qword ptr [r11 + 0xf8]
    rdi = v2053;

    // 0x1416ef99a: mov rdi, qword ptr [r11 + 0x170]
    rdi = v2049;

    // 0x1416ef9b2: mov r10, qword ptr [rbp - 0x20]
    r10 = v3072;

    // 0x1416ef9b6: mov r11, qword ptr [rbp - 0x60]
    r11 = v3274;

    // 0x1416ef9e0: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5173;

    // 0x1416efa23: btr r10, 0x3f
    r10 = v5672;

    // 0x1416efa28: mov r9, qword ptr [rbp - 8]
    r9 = v5076;

    // 0x1416efa2f: add r10, rax
    r10 = v5792;

    // 0x1416efa36: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4792;

    // 0x1416efa3a: mov r8, rsi
    r8 = v5831;

    // 0x1416efa4b: mov rax, r8
    rax = v5835;

    // 0x1416efa51: mov rcx, rax
    rcx = v5846;

    // 0x1416efa67: mov rdx, rsi
    rdx = v5831;

    // 0x1416efa81: mov rsi, r10
    rsi = v5812;

    // 0x1416efa84: mov r14, qword ptr [rbp - 0x38]
    r14 = v2870;

    // 0x1416efa8c: add rax, rcx
    rax = v5851;

    // 0x1416efa9b: add rcx, rax
    rcx = v5930;

    // 0x1416efaab: add rdi, rdi
    rdi = v5942;

    // 0x1416efaae: mov r8, rcx
    r8 = v5932;

    // 0x1416efab1: sub rcx, rdi
    rcx = v5932;

    // 0x1416efab7: mov rdi, rax
    rdi = v5914;

    // 0x1416efac0: mov rdx, rax
    rdx = v5914;

    // 0x1416efaff: mov rax, rdi
    rax = v6085;

    // 0x1416efb02: sub rax, rsi
    rax = v6104;

    // 0x1416efb0a: add rax, rsi
    rax = v5910;

    // 0x1416efb0d: add rax, r9
    rax = v5802;

    // 0x1416efb1a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3232;

    // 0x1416efb25: mov rcx, rdi
    rcx = v6145;

    // 0x1416efb2c: mov r12, rdi
    r12 = v6145;

    // 0x1416efb43: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v2794;

    // 0x1416efb4a: mov r9, rdx
    r9 = v6183;

    // 0x1416efb4d: xor r9, r8
    r9 = t55;

    // 0x1416efb50: imul r9, r8
    r9 = t56;

    // 0x1416efb54: mov rcx, r9
    rcx = v6194;

    // 0x1416efb57: shr rcx, 0x3c
    rcx = t57;

    // 0x1416efb5b: mov rdi, r9
    rdi = v6194;

    // 0x1416efb5e: shr rdi, 0x20
    rdi = t58;

    // 0x1416efb62: shr rdi, cl
    rdi = t59;

    // 0x1416efb6d: xor rdi, r9
    rdi = t60;

    // 0x1416efb70: imul rdi, r8
    rdi = t61;

    // 0x1416efb7e: mov r8, rdx
    r8 = v6183;

    // 0x1416efb81: xor r8, rsi
    r8 = t62;

    // 0x1416efb84: imul r8, rsi
    r8 = t63;

    // 0x1416efb88: mov rcx, r8
    rcx = v6256;

    // 0x1416efb8b: shr rcx, 0x3c
    rcx = t64;

    // 0x1416efb8f: mov r9, r8
    r9 = v6256;

    // 0x1416efb92: shr r9, 0x20
    r9 = t65;

    // 0x1416efb96: shr r9, cl
    r9 = t66;

    // 0x1416efb99: xor r9, r8
    r9 = t67;

    // 0x1416efb9c: imul r9, rsi
    r9 = t68;

    // 0x1416efba0: xor r9, rdi
    r9 = t69;

    // 0x1416efbad: mov r8, rdx
    r8 = v6183;

    // 0x1416efbb0: xor r8, rsi
    r8 = t70;

    // 0x1416efbb3: imul r8, rsi
    r8 = t71;

    // 0x1416efbb7: mov rcx, r8
    rcx = v6314;

    // 0x1416efbba: shr rcx, 0x3c
    rcx = t72;

    // 0x1416efbbe: mov r10, r8
    r10 = v6314;

    // 0x1416efbc1: shr r10, 0x20
    r10 = t73;

    // 0x1416efbc5: shr r10, cl
    r10 = t74;

    // 0x1416efbd2: xor rcx, r9
    rcx = t75;

    // 0x1416efbd5: xor r10, r8
    r10 = t76;

    // 0x1416efbd8: imul r10, rsi
    r10 = t77;

    // 0x1416efbdc: xor r10, rdi
    r10 = t78;

    // 0x1416efbe9: xor rsi, r10
    rsi = t79;

    // 0x1416efc08: sub r8, r9
    r8 = v6393;

    // 0x1416efc10: or rsi, rcx
    rsi = t80;

    // 0x1416efc1d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4572;

    // 0x1416efc29: sete bl
    rbx = t81;

    // 0x1416efc36: mov r10, rdx
    r10 = v6183;

    // 0x1416efc39: xor r10, rsi
    r10 = t82;

    // 0x1416efc3c: imul r10, rsi
    r10 = t83;

    // 0x1416efc40: mov rcx, r10
    rcx = v6444;

    // 0x1416efc43: shr rcx, 0x3c
    rcx = t84;

    // 0x1416efc47: mov r11, r10
    r11 = v6444;

    // 0x1416efc4a: shr r11, 0x20
    r11 = t85;

    // 0x1416efc4e: shr r11, cl
    r11 = t86;

    // 0x1416efc5b: mov r15, qword ptr [rbp - 0x100]
    r15 = v4727;

    // 0x1416efc66: xor r11, r10
    r11 = t87;

    // 0x1416efc69: imul r11, rsi
    r11 = t88;

    // 0x1416efc6d: mov rcx, r14
    rcx = v5908;

    // 0x1416efc72: xor r11, rdi
    r11 = t89;

    // 0x1416efc85: sete r13b
    r13 = t90;

    // 0x1416efc99: xor rdx, rax
    rdx = t91;

    // 0x1416efc9c: imul rdx, rax
    rdx = t92;

    // 0x1416efca0: mov rcx, rdx
    rcx = v6552;

    // 0x1416efca3: shr rcx, 0x3c
    rcx = t93;

    // 0x1416efca7: mov r11, rdx
    r11 = v6552;

    // 0x1416efcaa: shr r11, 0x20
    r11 = t94;

    // 0x1416efcae: shr r11, cl
    r11 = t95;

    // 0x1416efcb1: xor r11, rdx
    r11 = t96;

    // 0x1416efcb4: imul r11, rax
    r11 = t97;

    // 0x1416efcb8: xor r11, rdi
    r11 = t98;

    // 0x1416efcbb: add r8, r9
    r8 = v6389;

    // 0x1416efcbe: mov rcx, r11
    rcx = v6592;

    // 0x1416efcc1: sub rcx, r8
    rcx = v6607;

    // 0x1416efcce: add rdx, rcx
    rdx = t99;

    // 0x1416efcd5: add rdx, r8
    rdx = v6599;

    // 0x1416efcd8: mov r14, qword ptr [rbp - 0xc8]
    r14 = v4289;

    // 0x1416efce2: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2919;

    // 0x1416efcf3: sub rsi, rdx
    rsi = v6652;

    // 0x1416efd01: mov rax, qword ptr [rbp - 0x88]
    rax = v3857;

    // 0x1416efd08: or rax, qword ptr [rbp - 0x98]
    rax = t100;

    // 0x1416efd0f: sete cl
    rcx = t101;

    // 0x1416efd18: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3970;

    // 0x1416efd33: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3581;

    // 0x1416efd3a: xor r8, rdi
    r8 = t102;

    // 0x1416efd3d: imul r8, rdi
    r8 = t103;

    // 0x1416efd41: mov rcx, r8
    rcx = v6730;

    // 0x1416efd44: shr rcx, 0x3c
    rcx = t104;

    // 0x1416efd48: mov r15, r8
    r15 = v6730;

    // 0x1416efd4b: shr r15, 0x20
    r15 = t105;

    // 0x1416efd4f: shr r15, cl
    r15 = t106;

    // 0x1416efd52: xor r15, r8
    r15 = t107;

    // 0x1416efd55: imul r15, rdi
    r15 = t108;

    // 0x1416efd59: xor r15, qword ptr [rbp - 0x90]
    r15 = t109;

    // 0x1416efd60: mov rcx, r15
    rcx = v6770;

    // 0x1416efd63: sub rcx, rdx
    rcx = v6777;

    // 0x1416efd66: sub rcx, rsi
    rcx = v6779;

    // 0x1416efd73: add rdi, rcx
    rdi = t110;

    // 0x1416efd80: mov r8, qword ptr [rbp - 0x40]
    r8 = v3232;

    // 0x1416efd8b: mov rax, r8
    rax = v6816;

    // 0x1416efd92: mov rbx, r8
    rbx = v6816;

    // 0x1416efdb1: add rcx, rdx
    rcx = v6631;

    // 0x1416efdb4: mov r8, rbx
    r8 = v6858;

    // 0x1416efdb7: sub r8, rdx
    r8 = v6879;

    // 0x1416efdba: sub r8, rsi
    r8 = v6881;

    // 0x1416efdbd: sub r8, rdi
    r8 = v6889;

    // 0x1416efdcc: mov rax, qword ptr [rbp - 0x28]
    rax = v3004;

    // 0x1416efde3: sub rsi, rcx
    rsi = v6950;

    // 0x1416efdf1: sub r8, rsi
    r8 = v6897;

    // 0x1416efe01: add rcx, qword ptr [rbp - 0xd8]
    rcx = v5502;

    // 0x1416efe08: add rcx, rsi
    rcx = v6995;

    // 0x1416efe0f: add rcx, rax
    rcx = v7003;

    // 0x1416efe1c: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5515;

    // 0x1416efe23: imul rax, rsi
    rax = t111;

    // 0x1416efe27: mov r8, qword ptr [rbp - 0x18]
    r8 = v6418;

    // 0x1416efe2b: sub rsi, r8
    rsi = v7025;

    // 0x1416efe2e: mov rdi, rsi
    rdi = v7033;

    // 0x1416efe31: mov r9, qword ptr [rbp - 0x10]
    r9 = v3619;

    // 0x1416efe39: add r8, rdi
    r8 = v7045;

    // 0x1416efe3c: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5554;

    // 0x1416efe43: sub rdx, r8
    rdx = v7057;

    // 0x1416efe4d: mov r14, r8
    r14 = v7049;

    // 0x1416efe54: mov r8, rdx
    r8 = v7059;

    // 0x1416efe57: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3701;

    // 0x1416efe5f: add rdi, r8
    rdi = v7095;

    // 0x1416efe62: sub rsi, rdi
    rsi = v7033;

    // 0x1416efe65: mov r10, r13
    r10 = v6536;

    // 0x1416efe68: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6662;

    // 0x1416efe6c: or r10, rdi
    r10 = v7117;

    // 0x1416efe77: sub rax, r14
    rax = v7027;

    // 0x1416efe7a: sub rax, r8
    rax = v7141;

    // 0x1416efe7d: add r8, rsi
    r8 = v7137;

    // 0x1416efe84: sub rax, rsi
    rax = v7149;

    // 0x1416efe87: sub r11, r12
    r11 = t112;

    // 0x1416efe94: add r8, r11
    r8 = t113;

    // 0x1416efecb: add r14, rsi
    r14 = v7241;

    // 0x1416efed2: sub rsi, r14
    rsi = v7204;

    // 0x1416efed5: add r9, rsi
    r9 = v7212;

    // 0x1416efedc: mov r10, r9
    r10 = v7271;

    // 0x1416efee6: or r13, rdx
    r13 = v7093;

    // 0x1416efef8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4792;

    // 0x1416eff00: mov rcx, qword ptr [rbp - 8]
    rcx = v5076;

    // 0x1416eff04: add rcx, r13
    rcx = v7307;

    // 0x1416eff0e: mov rcx, rdi
    rcx = v7117;

    // 0x1416eff15: add r13, r9
    r13 = v7338;

    // 0x1416eff18: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6085;

    // 0x1416eff1c: sub rdi, r13
    rdi = v7350;

    // 0x1416eff1f: add r8, r12
    r8 = v6227;

    // 0x1416eff3e: sub r15, r8
    r15 = t114;

    // 0x1416eff41: sub r15, r11
    r15 = v7404;

    // 0x1416eff4e: add r13, r15
    r13 = t115;

    // 0x1416eff51: mov r12, qword ptr [rbp - 0xb0]
    r12 = v6701;

    // 0x1416eff66: sub rbx, r11
    rbx = v7447;

    // 0x1416eff69: sub rbx, r13
    rbx = v7455;

    // 0x1416eff79: mov r11, r8
    r11 = v7473;

    // 0x1416eff7c: sub rsi, r10
    rsi = v7255;

    // 0x1416eff89: add r8, rsi
    r8 = v7491;

    // 0x1416eff97: sub rsi, r8
    rsi = v7483;

    // 0x1416effa4: add rcx, rsi
    rcx = v7524;

    // 0x1416effaf: sub rsi, rcx
    rsi = v7516;

    // 0x1416effbc: add rcx, rsi
    rcx = v7557;

    // 0x1416effbf: mov r8, qword ptr [rbp - 0x40]
    r8 = v6960;

    // 0x1416effcb: sub rsi, rcx
    rsi = v7549;

    // 0x1416effd8: add rcx, rsi
    rcx = v7592;

    // 0x1416effdb: mov rsi, rcx
    rsi = v7594;

    // 0x1416effe8: mov rcx, rdx
    rcx = v7301;

    // 0x1416effef: mov rbx, qword ptr [rbp - 8]
    rbx = v7309;

    // 0x1416efff6: sub r10, r9
    r10 = v7614;

    // 0x1416efffd: mov rdx, rdi
    rdx = v7352;

    // 0x1416f0000: sub rdx, r10
    rdx = v7634;

    // 0x1416f000e: sub rcx, r9
    rcx = v7659;

    // 0x1416f0011: sub rcx, r10
    rcx = v7667;

    // 0x1416f0014: sub rcx, rdx
    rcx = v7675;

    // 0x1416f0017: mov r13, qword ptr [rbp - 0x48]
    r13 = v6925;

    // 0x1416f0033: or r13, r8
    r13 = v7567;

    // 0x1416f0036: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7049;

    // 0x1416f003a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7157;

    // 0x1416f003e: add rcx, rsi
    rcx = v7747;

    // 0x1416f0041: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v7059;

    // 0x1416f0048: sub rdx, rsi
    rdx = v7757;

    // 0x1416f004f: add rcx, rax
    rcx = v7767;

    // 0x1416f0052: sub rdx, rax
    rdx = v7759;

    // 0x1416f0059: add rdx, rcx
    rdx = v7771;

    // 0x1416f005c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v2809;

    // 0x1416f0063: mov rax, qword ptr [rbp - 0x10]
    rax = v7222;

    // 0x1416f006e: mov rcx, qword ptr [rbp - 0x170]
    rcx = v4481;

    // 0x1416f0075: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5528;

    // 0x1416f0080: mov rax, qword ptr [rbp - 0x138]
    rax = v4458;

    // 0x1416f008a: add rdx, rcx
    rdx = v7829;

    // 0x1416f008d: add rdx, qword ptr [rbp - 0x140]
    rdx = v4804;

    // 0x1416f00a2: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3581;

    // 0x1416f00a9: mov rsi, r15
    rsi = v7869;

    // 0x1416f00ac: xor rsi, rdi
    rsi = t116;

    // 0x1416f00af: imul rsi, rdi
    rsi = t117;

    // 0x1416f00b3: mov rcx, rsi
    rcx = v7880;

    // 0x1416f00b6: shr rcx, 0x3c
    rcx = t118;

    // 0x1416f00ba: mov rdx, rsi
    rdx = v7880;

    // 0x1416f00bd: shr rdx, 0x20
    rdx = t119;

    // 0x1416f00c1: shr rdx, cl
    rdx = t120;

    // 0x1416f00d2: xor r15, rbx
    r15 = t121;

    // 0x1416f00d5: imul r15, rbx
    r15 = t122;

    // 0x1416f00d9: mov rcx, r15
    rcx = v7929;

    // 0x1416f00dc: shr rcx, 0x3c
    rcx = t123;

    // 0x1416f00e0: mov rax, r15
    rax = v7929;

    // 0x1416f00e3: shr rax, 0x20
    rax = t124;

    // 0x1416f00e7: shr rax, cl
    rax = t125;

    // 0x1416f00ea: xor esi, edx
    rsi = t126;

    // 0x1416f00ec: imul edi, esi
    rdi = t127;

    // 0x1416f00ef: xor r15d, eax
    r15 = t128;

    // 0x1416f00f2: imul ebx, r15d
    rbx = t129;

    // 0x1416f00f6: xor ebx, edi
    rbx = t130;

    // 0x1416f00f8: xor bl, 0x2e
    rbx = t131;

    // 0x1416f00fb: add bl, 0xd1
    rbx = t132;

    // 0x1416f00fe: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4836;

    // 0x1416f0105: mov rax, qword ptr [rbp - 0x110]
    rax = v5606;

    // 0x1416f010c: lea rsi, [rdi + rax]
    rsi = v8009;

    // 0x1416f0110: and rax, 0xffffffffffffff00
    rax = t133;

    // 0x1416f0116: mov rcx, rax
    rcx = v8013;

    // 0x1416f0119: movzx eax, bl
    rax = t134;

    // 0x1416f011c: or rax, rcx
    rax = t135;

    // 0x1416f0129: imul r8, rax
    r8 = t136;

    // 0x1416f0137: mov rax, qword ptr [rbp - 0x118]
    rax = v5567;

    // 0x1416f013e: imul rdx, rax
    rdx = t137;

    // 0x1416f0142: add rax, rdi
    rax = v8041;

    // 0x1416f0145: add rdx, rdi
    rdx = v8043;

    // 0x1416f0148: add r8, rdi
    r8 = v8035;

    // 0x1416f014b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7119;

    // 0x1416f0153: sub rdx, rax
    rdx = v8055;

    // 0x1416f0156: mov rdi, r12
    rdi = v7430;

    // 0x1416f0161: sub r8, rsi
    r8 = v8063;

    // 0x1416f0168: or rdi, rcx
    rdi = v8071;

    // 0x1416f0173: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3119;

    // 0x1416f017a: mov r15, qword ptr [rbp - 0x150]
    r15 = v4819;

    // 0x1416f0181: sub rbx, r15
    rbx = v8118;

    // 0x1416f018b: add r15, qword ptr [rbp - 0x1a8]
    r15 = v3192;

    // 0x1416f0192: sub rbx, rdi
    rbx = v8122;

    // 0x1416f0199: add rdi, r15
    rdi = v8141;

    // 0x1416f019c: add rdi, rbx
    rdi = v8157;

    // 0x1416f01a3: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3875;

    // 0x1416f01aa: or cl, byte ptr [rbp - 0x190]
    rcx = t138;

    // 0x1416f01b0: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4289;

    // 0x1416f01bb: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2889;

    // 0x1416f01c5: mov r12, qword ptr [rbp - 0x188]
    r12 = v3753;

    // 0x1416f01cc: or r12b, dil
    r12 = t139;

    // 0x1416f01cf: or r12b, cl
    r12 = t140;

    // 0x1416f01d2: and r12b, bl
    r12 = t141;

    // 0x1416f01d5: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5541;

    // 0x1416f01dc: mov rbx, qword ptr [rbp - 0x120]
    rbx = v5580;

    // 0x1416f01e3: sub rcx, rbx
    rcx = t142;

    // 0x1416f01e6: movzx edi, r12b
    rdi = t143;

    // 0x1416f01ea: or rdi, r13
    rdi = v8249;

    // 0x1416f01ed: imul rcx, rdi
    rcx = t144;

    // 0x1416f01f1: add rcx, rbx
    rcx = t145;

    // 0x1416f01f8: mov r12, qword ptr [rbp - 0xc0]
    r12 = v8122;

    // 0x1416f01ff: mov rbx, r12
    rbx = v8281;

    // 0x1416f0202: sub rbx, rax
    rbx = v8283;

    // 0x1416f0205: sub rbx, rdx
    rbx = v8285;

    // 0x1416f0208: add rax, r15
    rax = v8141;

    // 0x1416f020b: add rax, rdx
    rax = v8087;

    // 0x1416f0212: add rax, rbx
    rax = v8317;

    // 0x1416f021c: add r9, qword ptr [rbp - 8]
    r9 = v7309;

    // 0x1416f0220: add r9, r10
    r9 = v8340;

    // 0x1416f0223: add r9, qword ptr [rbp - 0x20]
    r9 = v8348;

    // 0x1416f0227: add r9, qword ptr [rbp - 0x50]
    r9 = v8356;

    // 0x1416f023c: imul rax, qword ptr [rbp - 0x1a0]
    rax = t146;

    // 0x1416f0244: imul rax, rdi
    rax = t147;

    // 0x1416f0248: add rax, qword ptr [rbp - 0x198]
    rax = t148;

    // 0x1416f0256: mov rcx, qword ptr [rbp - 0x178]
    rcx = v4437;

    // 0x1416f025d: mov rdx, qword ptr [rbp - 0x130]
    rdx = v5593;

    // 0x1416f0268: mov rax, qword ptr [rbp - 0x158]
    rax = v4416;

    // 0x1416f0272: add rdx, rcx
    rdx = v8416;

    // 0x1416f0275: add rdx, qword ptr [rbp - 0x160]
    rdx = v4878;

    // 0x1416f028a: mov rax, r12
    rax = v8281;

    // 0x1416f028d: sub rax, rsi
    rax = v8465;

    // 0x1416f0290: sub rax, r8
    rax = v8467;

    // 0x1416f0297: add rsi, r15
    rsi = v8141;

    // 0x1416f029a: add rsi, r8
    rsi = v8103;

    // 0x1416f029d: add rsi, rax
    rsi = v8483;

    // 0x1416f02a7: mov rax, qword ptr [rbp - 0x90]
    rax = v7360;

    // 0x1416f02b5: add rax, qword ptr [rbp - 0x30]
    rax = v8524;

    // 0x1416f02b9: add rax, qword ptr [rbp - 0x98]
    rax = v8532;

    // 0x1416f02c0: mov rcx, rax
    rcx = v8540;

    // 0x1416f02d0: add rax, qword ptr [rbp - 0x68]
    rax = v8552;

    // 0x1416f02db: add r14, qword ptr [rbp - 0x168]
    r14 = v4899;

    // 0x1416f02e2: add r14, qword ptr [rbp - 0xa0]
    r14 = v8579;

    // 0x1416f02e9: add r14, qword ptr [rbp - 0x88]
    r14 = v8587;

    // 0x1416f02f0: add r14, qword ptr [rbp - 0x80]
    r14 = v8595;

    // 0x1416f02f4: add r14, qword ptr [rbp - 0x78]
    r14 = v8603;

    // 0x1416f02f8: add r14, qword ptr [rbp - 0x70]
    r14 = v8611;

    // 0x1416f030d: mov r12, r11
    r12 = v7799;

    // 0x1416f0317: pop rbp
    rbp = v2057;

    // 0x14046c4d7: mov rsp, r12
    rsp = v8645;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7791;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8169;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8262;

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
    r9 = v8321;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8364;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8393;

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
    rdx = v8503;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046c4e7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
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
    *(uint8_t*)0x7fff001fee77 = t156;
    *(uint8_t*)0x7fff001fee76 = t157;
    *(uint8_t*)0x7fff001fee75 = t158;
    *(uint8_t*)0x7fff001fee74 = t159;
    *(uint8_t*)0x7fff001fee73 = t160;
    *(uint8_t*)0x7fff001fee72 = t161;
    *(uint8_t*)0x7fff001fee71 = t162;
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
    *(uint8_t*)0x7fff001fee97 = t163;
    *(uint8_t*)0x7fff001fee96 = t164;
    *(uint8_t*)0x7fff001fee95 = t165;
    *(uint8_t*)0x7fff001fee94 = t166;
    *(uint8_t*)0x7fff001fee93 = t167;
    *(uint8_t*)0x7fff001fee92 = t168;
    *(uint8_t*)0x7fff001fee91 = t169;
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
    *(uint8_t*)0x7fff001feecf = t170;
    *(uint8_t*)0x7fff001feece = t171;
    *(uint8_t*)0x7fff001feecd = t172;
    *(uint8_t*)0x7fff001feecc = t173;
    *(uint8_t*)0x7fff001feecb = t174;
    *(uint8_t*)0x7fff001feeca = t175;
    *(uint8_t*)0x7fff001feec9 = t176;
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
    *(uint8_t*)0x7fff001fee27 = t177;
    *(uint8_t*)0x7fff001fee26 = t178;
    *(uint8_t*)0x7fff001fee25 = t179;
    *(uint8_t*)0x7fff001fee24 = t180;
    *(uint8_t*)0x7fff001fee23 = t181;
    *(uint8_t*)0x7fff001fee22 = t182;
    *(uint8_t*)0x7fff001fee21 = t183;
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
    *(uint8_t*)0x7fff001fef2f = t184;
    *(uint8_t*)0x7fff001fef2e = t185;
    *(uint8_t*)0x7fff001fef2d = t186;
    *(uint8_t*)0x7fff001fef2c = t187;
    *(uint8_t*)0x7fff001fef2b = t188;
    *(uint8_t*)0x7fff001fef2a = t189;
    *(uint8_t*)0x7fff001fef29 = t190;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t191;
    *(uint8_t*)0x7fff001fef3e = t192;
    *(uint8_t*)0x7fff001fef3d = t193;
    *(uint8_t*)0x7fff001fef3c = t194;
    *(uint8_t*)0x7fff001fef3b = t195;
    *(uint8_t*)0x7fff001fef3a = t196;
    *(uint8_t*)0x7fff001fef39 = t197;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t198;
    *(uint8_t*)0x7fff001fef46 = t199;
    *(uint8_t*)0x7fff001fef45 = t200;
    *(uint8_t*)0x7fff001fef44 = t201;
    *(uint8_t*)0x7fff001fef43 = t202;
    *(uint8_t*)0x7fff001fef42 = t203;
    *(uint8_t*)0x7fff001fef41 = t204;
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
    *(uint8_t*)0x7fff001fef67 = t205;
    *(uint8_t*)0x7fff001fef66 = t206;
    *(uint8_t*)0x7fff001fef65 = t207;
    *(uint8_t*)0x7fff001fef64 = t208;
    *(uint8_t*)0x7fff001fef63 = t209;
    *(uint8_t*)0x7fff001fef62 = t210;
    *(uint8_t*)0x7fff001fef61 = t211;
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
    *(uint8_t*)0x7fff001fef97 = t212;
    *(uint8_t*)0x7fff001fef96 = t213;
    *(uint8_t*)0x7fff001fef95 = t214;
    *(uint8_t*)0x7fff001fef94 = t215;
    *(uint8_t*)0x7fff001fef93 = t216;
    *(uint8_t*)0x7fff001fef92 = t217;
    *(uint8_t*)0x7fff001fef91 = t218;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t219;
    *(uint8_t*)0x7fff001fef9e = t220;
    *(uint8_t*)0x7fff001fef9d = t221;
    *(uint8_t*)0x7fff001fef9c = t222;
    *(uint8_t*)0x7fff001fef9b = t223;
    *(uint8_t*)0x7fff001fef9a = t224;
    *(uint8_t*)0x7fff001fef99 = t225;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t226;
    *(uint8_t*)0x7fff001fefb6 = t227;
    *(uint8_t*)0x7fff001fefb5 = t228;
    *(uint8_t*)0x7fff001fefb4 = t229;
    *(uint8_t*)0x7fff001fefb3 = t230;
    *(uint8_t*)0x7fff001fefb2 = t231;
    *(uint8_t*)0x7fff001fefb1 = t232;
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

    // 0x1403b7f55: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1425327ee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1425327ff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1416ef065: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1416ef080: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t233;
    *(uint8_t*)0x7fff001fed96 = t234;
    *(uint8_t*)0x7fff001fed95 = t235;
    *(uint8_t*)0x7fff001fed94 = t236;
    *(uint8_t*)0x7fff001fed93 = t237;
    *(uint8_t*)0x7fff001fed92 = t238;
    *(uint8_t*)0x7fff001fed91 = t239;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x1416ef0ab: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf5be070902d245e8;

    // 0x1416ef0e2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xad38284303e32adf;

    // 0x1416ef0e9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v2889;

    // 0x1416ef0fc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xad38284303e32ae0;

    // 0x1416ef103: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2919;

    // 0x1416ef10e: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2792;

    // 0x1416ef13b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x87329bb498619d7c;

    // 0x1416ef168: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3004;

    // 0x1416ef175: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3072;

    // 0x1416ef1a3: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3119;

    // 0x1416ef1b7: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3140;

    // 0x1416ef1c6: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2870;

    // 0x1416ef1e1: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3192;

    // 0x1416ef1ee: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2809;

    // 0x1416ef221: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3274;

    // 0x1416ef297: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3300;

    // 0x1416ef2eb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcd12a9ede66eb90b;

    // 0x1416ef2fb: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t240;
    *(uint8_t*)0x7fff001fec96 = t241;
    *(uint8_t*)0x7fff001fec95 = t242;
    *(uint8_t*)0x7fff001fec94 = t243;
    *(uint8_t*)0x7fff001fec93 = t244;
    *(uint8_t*)0x7fff001fec92 = t245;
    *(uint8_t*)0x7fff001fec91 = t246;
    *(uint64_t*)0x7fff001fec90 = v3544;

    // 0x1416ef310: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t247;
    *(uint8_t*)0x7fff001fec9e = t248;
    *(uint8_t*)0x7fff001fec9d = t249;
    *(uint8_t*)0x7fff001fec9c = t250;
    *(uint8_t*)0x7fff001fec9b = t251;
    *(uint8_t*)0x7fff001fec9a = t252;
    *(uint8_t*)0x7fff001fec99 = t253;
    *(uint64_t*)0x7fff001fec98 = v3559;

    // 0x1416ef317: mov ecx, edx
    *(bytes<0>*)<sym> = t254;

    // 0x1416ef343: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3619;

    // 0x1416ef37f: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3701;

    // 0x1416ef395: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t255;
    *(uint8_t*)0x7fff001fed9e = t256;
    *(uint8_t*)0x7fff001fed9d = t257;
    *(uint8_t*)0x7fff001fed9c = t258;
    *(uint8_t*)0x7fff001fed9b = t259;
    *(uint8_t*)0x7fff001fed9a = t260;
    *(uint8_t*)0x7fff001fed99 = t261;
    *(uint64_t*)0x7fff001fed98 = v3735;

    // 0x1416ef3a2: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3753;

    // 0x1416ef3b6: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t262;
    *(uint8_t*)0x7fff001fed56 = t263;
    *(uint8_t*)0x7fff001fed55 = t264;
    *(uint8_t*)0x7fff001fed54 = t265;
    *(uint8_t*)0x7fff001fed53 = t251;
    *(uint8_t*)0x7fff001fed52 = t252;
    *(uint8_t*)0x7fff001fed51 = t253;
    *(uint64_t*)0x7fff001fed50 = v3581;

    // 0x1416ef3df: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t266;
    *(uint8_t*)0x7fff001feda6 = t267;
    *(uint8_t*)0x7fff001feda5 = t268;
    *(uint8_t*)0x7fff001feda4 = t269;
    *(uint8_t*)0x7fff001feda3 = t270;
    *(uint8_t*)0x7fff001feda2 = t271;
    *(uint8_t*)0x7fff001feda1 = t272;
    *(uint64_t*)0x7fff001feda0 = v3695;

    // 0x1416ef3f5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t273;
    *(uint8_t*)0x7fff001fedae = t274;
    *(uint8_t*)0x7fff001fedad = t275;
    *(uint8_t*)0x7fff001fedac = t276;
    *(uint8_t*)0x7fff001fedab = t277;
    *(uint8_t*)0x7fff001fedaa = t278;
    *(uint8_t*)0x7fff001feda9 = t279;
    *(uint64_t*)0x7fff001feda8 = v3857;

    // 0x1416ef3ff: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3875;

    // 0x1416ef444: cmp rsi, rax
    *(bytes<0>*)<sym> = t280;

    // 0x1416ef44a: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3970;

    // 0x1416ef455: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3983;

    // 0x1416ef4c1: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x310a7c6b26c75f2a;

    // 0x1416ef4d6: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3232;

    // 0x1416ef4ff: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4094;

    // 0x1416ef50d: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x51f49be555f7c4d0;

    // 0x1416ef54e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xd60603dd87510694;

    // 0x1416ef5de: mov qword ptr [rbp - 0x158], rbx
    *(uint8_t*)0x7fff001fecdf = t281;
    *(uint8_t*)0x7fff001fecde = t282;
    *(uint8_t*)0x7fff001fecdd = t283;
    *(uint8_t*)0x7fff001fecdc = t284;
    *(uint8_t*)0x7fff001fecdb = t285;
    *(uint8_t*)0x7fff001fecda = t286;
    *(uint8_t*)0x7fff001fecd9 = t287;
    *(uint64_t*)0x7fff001fecd8 = v4416;

    // 0x1416ef5f2: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t288;
    *(uint8_t*)0x7fff001fecbe = t289;
    *(uint8_t*)0x7fff001fecbd = t290;
    *(uint8_t*)0x7fff001fecbc = t291;
    *(uint8_t*)0x7fff001fecbb = t292;
    *(uint8_t*)0x7fff001fecba = t293;
    *(uint8_t*)0x7fff001fecb9 = t294;
    *(uint64_t*)0x7fff001fecb8 = v4437;

    // 0x1416ef609: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t295;
    *(uint8_t*)0x7fff001fecfe = t296;
    *(uint8_t*)0x7fff001fecfd = t297;
    *(uint8_t*)0x7fff001fecfc = t298;
    *(uint8_t*)0x7fff001fecfb = t299;
    *(uint8_t*)0x7fff001fecfa = t300;
    *(uint8_t*)0x7fff001fecf9 = t301;
    *(uint64_t*)0x7fff001fecf8 = v4458;

    // 0x1416ef61d: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t302;
    *(uint8_t*)0x7fff001fecc6 = t303;
    *(uint8_t*)0x7fff001fecc5 = t304;
    *(uint8_t*)0x7fff001fecc4 = t305;
    *(uint8_t*)0x7fff001fecc3 = t306;
    *(uint8_t*)0x7fff001fecc2 = t307;
    *(uint8_t*)0x7fff001fecc1 = t308;
    *(uint64_t*)0x7fff001fecc0 = v4481;

    // 0x1416ef673: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4572;

    // 0x1416ef691: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x34;
    *(uint8_t*)0x7fff001fed6e = 0x6a;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x80;
    *(uint8_t*)0x7fff001fed6b = 0x67;
    *(uint8_t*)0x7fff001fed6a = 0x94;
    *(uint8_t*)0x7fff001fed69 = 0xe6;
    *(uint64_t*)0x7fff001fed68 = v4289;

    // 0x1416ef6f1: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x39;
    *(uint8_t*)0x7fff001fed36 = 0xa1;
    *(uint8_t*)0x7fff001fed35 = 0xf;
    *(uint8_t*)0x7fff001fed34 = 0x24;
    *(uint8_t*)0x7fff001fed33 = 0x69;
    *(uint8_t*)0x7fff001fed32 = 0x74;
    *(uint8_t*)0x7fff001fed31 = 0x33;
    *(uint64_t*)0x7fff001fed30 = v4727;

    // 0x1416ef751: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4804;

    // 0x1416ef75d: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4819;

    // 0x1416ef76e: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4836;

    // 0x1416ef77c: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t309;
    *(uint8_t*)0x7fff001fecee = t310;
    *(uint8_t*)0x7fff001feced = t311;
    *(uint8_t*)0x7fff001fecec = t312;
    *(uint8_t*)0x7fff001feceb = t313;
    *(uint8_t*)0x7fff001fecea = t314;
    *(uint8_t*)0x7fff001fece9 = t315;
    *(uint64_t*)0x7fff001fece8 = v4857;

    // 0x1416ef78e: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4878;

    // 0x1416ef7ab: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v4899;

    // 0x1416ef807: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef810: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef822: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v5076;

    // 0x1416ef826: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4792;

    // 0x1416ef874: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5173;

    // 0x1416ef8c3: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef8c8: cmp edi, eax
    *(bytes<0>*)<sym> = 0x12424a;

    // 0x1416ef912: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef923: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416ef92d: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x8f1c6;

    // 0x1416ef93a: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x68;
    *(uint8_t*)0x7fff001fed5e = 0xd0;
    *(uint8_t*)0x7fff001fed5d = 0x8b;
    *(uint8_t*)0x7fff001fed5c = 0xe3;
    *(uint8_t*)0x7fff001fed5b = 0x1a;
    *(uint8_t*)0x7fff001fed5a = 0xdc;
    *(uint8_t*)0x7fff001fed59 = 0x68;
    *(uint64_t*)0x7fff001fed58 = v5502;

    // 0x1416ef945: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t316;
    *(uint8_t*)0x7fff001fed3e = t317;
    *(uint8_t*)0x7fff001fed3d = t318;
    *(uint8_t*)0x7fff001fed3c = t319;
    *(uint8_t*)0x7fff001fed3b = t320;
    *(uint8_t*)0x7fff001fed3a = t321;
    *(uint8_t*)0x7fff001fed39 = t322;
    *(uint64_t*)0x7fff001fed38 = v5515;

    // 0x1416ef950: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5528;

    // 0x1416ef95b: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t323;
    *(uint8_t*)0x7fff001fed0e = t324;
    *(uint8_t*)0x7fff001fed0d = t325;
    *(uint8_t*)0x7fff001fed0c = t326;
    *(uint8_t*)0x7fff001fed0b = t327;
    *(uint8_t*)0x7fff001fed0a = t328;
    *(uint8_t*)0x7fff001fed09 = t329;
    *(uint64_t*)0x7fff001fed08 = v5541;

    // 0x1416ef969: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t330;
    *(uint8_t*)0x7fff001fed8e = t331;
    *(uint8_t*)0x7fff001fed8d = t332;
    *(uint8_t*)0x7fff001fed8c = t333;
    *(uint8_t*)0x7fff001fed8b = t334;
    *(uint8_t*)0x7fff001fed8a = t335;
    *(uint8_t*)0x7fff001fed89 = t336;
    *(uint64_t*)0x7fff001fed88 = v5554;

    // 0x1416ef977: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t337;
    *(uint8_t*)0x7fff001fed1e = t338;
    *(uint8_t*)0x7fff001fed1d = t339;
    *(uint8_t*)0x7fff001fed1c = t340;
    *(uint8_t*)0x7fff001fed1b = t341;
    *(uint8_t*)0x7fff001fed1a = t342;
    *(uint8_t*)0x7fff001fed19 = t343;
    *(uint64_t*)0x7fff001fed18 = v5567;

    // 0x1416ef985: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t344;
    *(uint8_t*)0x7fff001fed16 = t345;
    *(uint8_t*)0x7fff001fed15 = t346;
    *(uint8_t*)0x7fff001fed14 = t347;
    *(uint8_t*)0x7fff001fed13 = t348;
    *(uint8_t*)0x7fff001fed12 = t349;
    *(uint8_t*)0x7fff001fed11 = t350;
    *(uint64_t*)0x7fff001fed10 = v5580;

    // 0x1416ef993: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5593;

    // 0x1416ef9a1: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t351;
    *(uint8_t*)0x7fff001fed26 = t352;
    *(uint8_t*)0x7fff001fed25 = t353;
    *(uint8_t*)0x7fff001fed24 = t354;
    *(uint8_t*)0x7fff001fed23 = t355;
    *(uint8_t*)0x7fff001fed22 = t356;
    *(uint8_t*)0x7fff001fed21 = t357;
    *(uint64_t*)0x7fff001fed20 = v5606;

    // 0x1416ef9ba: mov qword ptr [rdi + r10], r11
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5623;

    // 0x1416ef9f0: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0xfffb0a2b;

    // 0x1416efa05: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416efa11: cmp eax, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416efa32: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5812;

    // 0x1416efadc: cmp r8, rdx
    *(bytes<0>*)<sym> = v6001;

    // 0x1416efae5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416efafb: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6085;

    // 0x1416efc25: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6418;

    // 0x1416efc62: mov qword ptr [rcx + r15], rax
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v6126;

    // 0x1416efc82: cmp r11, rax
    *(bytes<0>*)<sym> = t358;

    // 0x1416efcf9: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6662;

    // 0x1416efd22: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6701;

    // 0x1416efdd2: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6925;

    // 0x1416efde9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6960;

    // 0x1416efe46: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t359;
    *(uint8_t*)0x7fff001fed8e = t360;
    *(uint8_t*)0x7fff001fed8d = t361;
    *(uint8_t*)0x7fff001fed8c = t362;
    *(uint8_t*)0x7fff001fed8b = t363;
    *(uint8_t*)0x7fff001fed8a = t364;
    *(uint8_t*)0x7fff001fed89 = t365;
    *(uint64_t*)0x7fff001fed88 = v7059;

    // 0x1416efe50: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7049;

    // 0x1416efe6f: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7119;

    // 0x1416efe80: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7157;

    // 0x1416efebd: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x4f;
    *(uint8_t*)0x7fff001fee26 = 0xbe;
    *(uint8_t*)0x7fff001fee25 = 0xfa;
    *(uint8_t*)0x7fff001fee24 = 0x33;
    *(uint8_t*)0x7fff001fee23 = 0xaf;
    *(uint8_t*)0x7fff001fee22 = 0x15;
    *(uint8_t*)0x7fff001fee21 = 0xc5;
    *(uint64_t*)0x7fff001fee20 = v7222;

    // 0x1416efedf: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7271;

    // 0x1416eff07: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x13;
    *(uint8_t*)0x7fff001fee2e = 0xd7;
    *(uint8_t*)0x7fff001fee2d = 0x55;
    *(uint8_t*)0x7fff001fee2c = 0x1e;
    *(uint8_t*)0x7fff001fee2b = 0x38;
    *(uint8_t*)0x7fff001fee2a = 0xd2;
    *(uint8_t*)0x7fff001fee29 = 0x42;
    *(uint64_t*)0x7fff001fee28 = v7309;

    // 0x1416eff22: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0xa4;
    *(uint8_t*)0x7fff001feda6 = 0x31;
    *(uint8_t*)0x7fff001feda5 = 0xbc;
    *(uint8_t*)0x7fff001feda4 = 0x27;
    *(uint8_t*)0x7fff001feda3 = 0xc9;
    *(uint8_t*)0x7fff001feda2 = 0xa8;
    *(uint8_t*)0x7fff001feda1 = 0x79;
    *(uint64_t*)0x7fff001feda0 = v7360;

    // 0x1416eff3a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7389;

    // 0x1416eff5c: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7432;

    // 0x1416eff90: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7501;

    // 0x1416effab: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7534;

    // 0x1416effc7: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7569;

    // 0x1416f0007: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7644;

    // 0x1416f001f: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7693;

    // 0x1416f0027: mov qword ptr [rbp - 0x68], r11
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7708;

    // 0x1416f002f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7723;

    // 0x1416f0067: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = 0x4f;
    *(uint8_t*)0x7fff001fee46 = 0xbe;
    *(uint8_t*)0x7fff001fee45 = 0xfa;
    *(uint8_t*)0x7fff001fee44 = 0x33;
    *(uint8_t*)0x7fff001fee43 = 0xaf;
    *(uint8_t*)0x7fff001fee42 = 0x15;
    *(uint8_t*)0x7fff001fee41 = 0xc5;
    *(uint64_t*)0x7fff001fee40 = v7801;

    // 0x1416f006a: mov qword ptr [r11 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7791;

    // 0x1416f0094: mov qword ptr [r11 + 0x18], rdx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint64_t*)0x7fff001fee58 = v7848;

    // 0x1416f00c4: mov qword ptr [r11 + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v7835;

    // 0x1416f00ea: xor esi, edx
    *(bytes<0>*)<sym> = t366;

    // 0x1416f00ec: imul edi, esi
    *(bytes<0>*)<sym> = t367;

    // 0x1416f00ef: xor r15d, eax
    *(bytes<0>*)<sym> = t368;

    // 0x1416f00f2: imul ebx, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x1416f00f6: xor ebx, edi
    *(bytes<0>*)<sym> = t370;

    // 0x1416f0119: movzx eax, bl
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x1416f0184: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0xb8;
    *(uint8_t*)0x7fff001fed76 = 0xfe;
    *(uint8_t*)0x7fff001fed75 = 0x34;
    *(uint8_t*)0x7fff001fed74 = 0xa7;
    *(uint8_t*)0x7fff001fed73 = 0x54;
    *(uint8_t*)0x7fff001fed72 = 0x15;
    *(uint8_t*)0x7fff001fed71 = 0x81;
    *(uint64_t*)0x7fff001fed70 = v8122;

    // 0x1416f019f: mov qword ptr [r11 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8169;

    // 0x1416f01e6: movzx edi, r12b
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x1416f01f4: mov qword ptr [r11 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t375;
    *(uint8_t*)0x7fff001fee96 = t376;
    *(uint8_t*)0x7fff001fee95 = t377;
    *(uint8_t*)0x7fff001fee94 = t378;
    *(uint8_t*)0x7fff001fee93 = t379;
    *(uint8_t*)0x7fff001fee92 = t380;
    *(uint8_t*)0x7fff001fee91 = t381;
    *(uint64_t*)0x7fff001fee90 = v8262;

    // 0x1416f0215: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8321;

    // 0x1416f022b: mov qword ptr [r11 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x13;
    *(uint8_t*)0x7fff001fef36 = 0xd7;
    *(uint8_t*)0x7fff001fef35 = 0x55;
    *(uint8_t*)0x7fff001fef34 = 0x1e;
    *(uint8_t*)0x7fff001fef33 = 0x38;
    *(uint8_t*)0x7fff001fef32 = 0xd2;
    *(uint8_t*)0x7fff001fef31 = 0x42;
    *(uint64_t*)0x7fff001fef30 = v8364;

    // 0x1416f024f: mov qword ptr [r11 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
    *(uint64_t*)0x7fff001fef60 = v8393;

    // 0x1416f027c: mov qword ptr [r11 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v8435;

    // 0x1416f0283: mov qword ptr [r11 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v8422;

    // 0x1416f02a0: mov qword ptr [r11 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8503;

    // 0x1416f02d4: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf7;
    *(uint8_t*)0x7fff001fefde = 0x66;
    *(uint8_t*)0x7fff001fefdd = 0x84;
    *(uint8_t*)0x7fff001fefdc = 0x60;
    *(uint8_t*)0x7fff001fefdb = 0x54;
    *(uint8_t*)0x7fff001fefda = 0x5d;
    *(uint8_t*)0x7fff001fefd9 = 0xd2;
    *(uint64_t*)0x7fff001fefd8 = v8560;

    // 0x14046c4da: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14046c4df;

    // 0x14046c4e7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14046c4eb;

    // 0x13d7551e38d2583e: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = 0x8e;
```
