# Devirtualized pseudocode — chain driver_1404291c3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404291c3` |
| seed | `0x8e92e1caaa0ed0a8` |
| insns_emulated | `4000` |
| expected_insns | `768` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b89b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 738 |
| raw mem_writes | 7259 |
| stmts after lifting | 7997 |
| constant-only writes before fold | 7313 |
| constant-only writes after fold  | 7313 |
| byte-stores coalesced | 86 |
| stmts killed by DCE | 6817 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x0
   rdx = 0x1
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff548438909b89d
```

## CSE common sub-expressions

```
    t1 = (v3822 ^ v3820)
    t2 = (v3826 * v3820)
    t3 = (v3837 >> 0x3c)
    t4 = (v3846 >> 0x20)
    t5 = (v3848 >> (zext<64>(extract<7:0>(v3839)) & 0x3f))
    t6 = (v3864 ^ v3862)
    t7 = (v3866 * v3862)
    t8 = (v3877 >> 0x3c)
    t9 = (v3886 >> 0x20)
   t10 = (v3888 >> (zext<64>(extract<7:0>(v3879)) & 0x3f))
   t11 = (v3855 ^ v3833)
   t12 = (v3902 * v3820)
   t13 = (v3895 ^ v3873)
   t14 = (v3913 * v3862)
   t15 = (v3926 ^ v3924)
   t16 = (v3928 * v3924)
   t17 = (v3939 >> 0x3c)
   t18 = (v3948 >> 0x20)
   t19 = (v3950 >> (zext<64>(extract<7:0>(v3941)) & 0x3f))
   t20 = (v3957 ^ v3935)
   t21 = (v3964 * v3924)
   t22 = (v3971 ^ v3920)
   t23 = (v3984 ^ v3982)
   t24 = (v3997 * v3982)
   t25 = (v4008 >> 0x3c)
   t26 = (v4017 >> 0x20)
   t27 = (v4019 >> (zext<64>(extract<7:0>(v4010)) & 0x3f))
   t28 = (v4033 ^ v3975)
   t29 = (v4026 ^ v4004)
   t30 = (v4042 * v3982)
   t31 = (v4049 ^ v3920)
   t32 = (v4060 ^ v4053)
   t33 = (v3909 ^ v3920)
   t34 = (v4087 + v4069)
   t35 = (v4062 | v4035)
   t36 = concat(0x0, ((v4109 == 1) ? 0x1 : 0x0))
   t37 = (v4115 ^ v4113)
   t38 = (v4117 * v4113)
   t39 = (v4128 >> 0x3c)
   t40 = (v4137 >> 0x20)
   t41 = (v4139 >> (zext<64>(extract<7:0>(v4130)) & 0x3f))
   t42 = (v4146 ^ v4124)
   t43 = (v4153 * v4113)
   t44 = (v4160 ^ v3920)
   t45 = concat(0x0, ((v4186 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4348)
   t47 = (v4089 * v4349)
   t48 = (v4529 - v4512)
   t49 = (v4552 + v4512)
   t50 = (v4733 - v4740)
   t51 = (v4756 + v4748)
   t52 = (v4770 - v4740)
   t53 = (v5175 - v4740)
   t54 = (v5190 - v5016)
   t55 = (v5206 + v5198)
   t56 = (v4740 + v4188)
   t57 = (v5224 + v5016)
   t58 = (v5240 + v5232)
   t59 = (v5313 * v5315)
   t60 = -(v5347)
   t61 = (v5317 + v5363)
   t62 = (v5305 - v5367)
   t63 = (v4240 - v5347)
   t64 = (v5347 + v5363)
   t65 = (v5383 - v5363)
   t66 = (v5417 + v5443)
   t67 = (v5433 - v5443)
   t68 = (v5488 - v5486)
   t69 = concat(extract<63:8>(v5447), 0x0)
   t70 = concat(extract<63:8>(v5447), 0xce)
   t71 = zext<?>(v5509)
   t72 = (v5517 * v5490)
   t73 = (v5541 - v5486)
   t74 = (v5548 - v5535)
   t75 = (v5566 + v5558)
   t76 = (v5535 + v5556)
   t77 = (v5490 - v5535)
   t78 = (v5576 + v5586)
   t79 = (v5598 - v5586)
   t80 = (v5654 & v5656)
   t81 = (v5644 & v5656)
   t82 = (v5672 >> 0x24)
   t83 = zext<?>(v5692)
   t84 = zext<?>(v5708)
   t85 = zext<?>(v5732)
   t86 = (v5733 << 0x24)
   t87 = zext<?>(v5757)
   t88 = zext<?>(v5765)
   t89 = zext<?>(v5778)
   t90 = zext<?>(v5783)
   t91 = zext<?>(v5791)
   t92 = (v5806 >> 0x16)
   t93 = zext<?>(v5815)
   t94 = zext<?>(v5818)
   t95 = zext<?>(v5837)
   t96 = zext<?>(v5840)
   t97 = concat(0x0, (((~(v5874) & ~(v5878)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5892)
   t99 = zext<?>(v5908)
  t100 = zext<?>(v5917)
  t101 = (v5909 << 0x16)
  t102 = (v5633 >> 0x2c)
  t103 = zext<?>(v5955)
  t104 = concat(0x0, (((~(v6027) & ~(v6031)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6076)
  t106 = zext<?>(v6085)
  t107 = concat(0x0, ((v6106 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6110)
  t109 = zext<?>(v6118)
  t110 = zext<?>(v6126)
  t111 = zext<?>(v6135)
  t112 = zext<?>(v6152)
  t113 = (v5932 & v6161)
  t114 = (v6153 << 0x2c)
  t115 = (v6163 - v5748)
  t116 = (v6177 + v6170)
  t117 = (v6214 * v6206)
  t118 = (v6220 - v6216)
  t119 = (v6236 + v6228)
  t120 = (v6252 * v6254)
  t121 = (v6260 + v6256)
  t122 = (v6256 - v6270)
  t123 = (v6282 + v6274)
  t124 = (v6306 + v6298)
  t125 = (v6298 - v6318)
  t126 = (v6330 + v6322)
  t127 = concat(extract<63:8>(v6322), 0xce)
  t128 = (v6206 - v6216)
  t129 = (v6369 - v6365)
  t130 = (v6407 - v5748)
  t131 = (v6409 - v6248)
  t132 = (v6425 + v6248)
  t133 = (v6429 + v5748)
  t134 = (v6495 + v6365)
  t135 = (v6532 + v4069)
  t136 = (v6559 * v6254)
  t137 = (v6561 + v2925)
  t138 = (v6565 + v6270)
  t139 = (v6581 + v6318)
  t140 = (v6597 + v5284)
  t141 = (v6613 + v6605)
  t142 = extract<63:56>(v2048)
  t143 = extract<55:48>(v2048)
  t144 = extract<47:40>(v2048)
  t145 = extract<39:32>(v2048)
  t146 = extract<31:24>(v2048)
  t147 = extract<23:16>(v2048)
  t148 = extract<15:8>(v2048)
  t149 = extract<63:56>(v2050)
  t150 = extract<55:48>(v2050)
  t151 = extract<47:40>(v2050)
  t152 = extract<39:32>(v2050)
  t153 = extract<31:24>(v2050)
  t154 = extract<23:16>(v2050)
  t155 = extract<15:8>(v2050)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2058)
  t164 = extract<55:48>(v2058)
  t165 = extract<47:40>(v2058)
  t166 = extract<39:32>(v2058)
  t167 = extract<31:24>(v2058)
  t168 = extract<23:16>(v2058)
  t169 = extract<15:8>(v2058)
  t170 = extract<63:56>(v2056)
  t171 = extract<55:48>(v2056)
  t172 = extract<47:40>(v2056)
  t173 = extract<39:32>(v2056)
  t174 = extract<31:24>(v2056)
  t175 = extract<23:16>(v2056)
  t176 = extract<15:8>(v2056)
  t177 = extract<63:56>(v2051)
  t178 = extract<55:48>(v2051)
  t179 = extract<47:40>(v2051)
  t180 = extract<39:32>(v2051)
  t181 = extract<31:24>(v2051)
  t182 = extract<23:16>(v2051)
  t183 = extract<15:8>(v2051)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2055)
  t192 = extract<55:48>(v2055)
  t193 = extract<47:40>(v2055)
  t194 = extract<39:32>(v2055)
  t195 = extract<31:24>(v2055)
  t196 = extract<23:16>(v2055)
  t197 = extract<15:8>(v2055)
  t198 = extract<63:56>(v2057)
  t199 = extract<55:48>(v2057)
  t200 = extract<47:40>(v2057)
  t201 = extract<39:32>(v2057)
  t202 = extract<31:24>(v2057)
  t203 = extract<23:16>(v2057)
  t204 = extract<15:8>(v2057)
  t205 = extract<63:56>(v2403)
  t206 = extract<55:48>(v2403)
  t207 = extract<47:40>(v2403)
  t208 = extract<39:32>(v2403)
  t209 = extract<31:24>(v2403)
  t210 = extract<23:16>(v2403)
  t211 = extract<15:8>(v2403)
  t212 = extract<63:56>(v2059)
  t213 = extract<55:48>(v2059)
  t214 = extract<47:40>(v2059)
  t215 = extract<39:32>(v2059)
  t216 = extract<31:24>(v2059)
  t217 = extract<23:16>(v2059)
  t218 = extract<15:8>(v2059)
  t219 = extract<63:56>(v2049)
  t220 = extract<55:48>(v2049)
  t221 = extract<47:40>(v2049)
  t222 = extract<39:32>(v2049)
  t223 = extract<31:24>(v2049)
  t224 = extract<23:16>(v2049)
  t225 = extract<15:8>(v2049)
  t226 = extract<63:56>(v3824)
  t227 = extract<55:48>(v3824)
  t228 = extract<47:40>(v3824)
  t229 = extract<39:32>(v3824)
  t230 = extract<31:24>(v3824)
  t231 = extract<23:16>(v3824)
  t232 = extract<15:8>(v3824)
  t233 = extract<63:56>(v4069)
  t234 = extract<55:48>(v4069)
  t235 = extract<47:40>(v4069)
  t236 = extract<39:32>(v4069)
  t237 = extract<31:24>(v4069)
  t238 = extract<23:16>(v4069)
  t239 = extract<15:8>(v4069)
  t240 = (v4164 - v4171)
  t241 = extract<63:56>(v4201)
  t242 = extract<55:48>(v4201)
  t243 = extract<47:40>(v4201)
  t244 = extract<39:32>(v4201)
  t245 = extract<31:24>(v4201)
  t246 = extract<23:16>(v4201)
  t247 = extract<15:8>(v4201)
  t248 = extract<63:56>(v4214)
  t249 = extract<55:48>(v4214)
  t250 = extract<47:40>(v4214)
  t251 = extract<39:32>(v4214)
  t252 = extract<31:24>(v4214)
  t253 = extract<23:16>(v4214)
  t254 = extract<15:8>(v4214)
  t255 = extract<63:56>(v4227)
  t256 = extract<55:48>(v4227)
  t257 = extract<47:40>(v4227)
  t258 = extract<39:32>(v4227)
  t259 = extract<31:24>(v4227)
  t260 = extract<23:16>(v4227)
  t261 = extract<15:8>(v4227)
  t262 = extract<63:56>(v4242)
  t263 = extract<55:48>(v4242)
  t264 = extract<47:40>(v4242)
  t265 = extract<39:32>(v4242)
  t266 = extract<31:24>(v4242)
  t267 = extract<23:16>(v4242)
  t268 = extract<15:8>(v4242)
  t269 = extract<63:56>(v4255)
  t270 = extract<55:48>(v4255)
  t271 = extract<47:40>(v4255)
  t272 = extract<39:32>(v4255)
  t273 = extract<31:24>(v4255)
  t274 = extract<23:16>(v4255)
  t275 = extract<15:8>(v4255)
  t276 = (extract<31:0>(v4291) & extract<31:0>(v4111))
  t277 = extract<63:56>(v4349)
  t278 = extract<55:48>(v4349)
  t279 = extract<47:40>(v4349)
  t280 = extract<39:32>(v4349)
  t281 = extract<31:24>(v4348)
  t282 = extract<23:16>(v4348)
  t283 = extract<15:8>(v4348)
  t284 = extract<63:56>(v5284)
  t285 = extract<55:48>(v5284)
  t286 = extract<47:40>(v5284)
  t287 = extract<39:32>(v5284)
  t288 = extract<31:24>(v5284)
  t289 = extract<23:16>(v5284)
  t290 = extract<15:8>(v5284)
  t291 = extract<63:56>(v5467)
  t292 = extract<55:48>(v5467)
  t293 = extract<47:40>(v5467)
  t294 = extract<39:32>(v5467)
  t295 = extract<31:24>(v5467)
  t296 = extract<23:16>(v5467)
  t297 = extract<15:8>(v5467)
  t298 = (0xce & v4348)
  t299 = extract<63:56>(v5517)
  t300 = extract<55:48>(v5517)
  t301 = extract<47:40>(v5517)
  t302 = extract<39:32>(v5517)
  t303 = extract<31:24>(v5509)
  t304 = extract<23:16>(v5509)
  t305 = extract<15:8>(v5509)
  t306 = extract<63:56>(v5612)
  t307 = extract<55:48>(v5612)
  t308 = extract<47:40>(v5612)
  t309 = extract<39:32>(v5612)
  t310 = extract<31:24>(v5612)
  t311 = extract<23:16>(v5612)
  t312 = extract<15:8>(v5612)
  t313 = extract<31:0>(v5674)
  t314 = (v5665 - v5658)
  t315 = (extract<31:0>(v5674) + zext<?>(v5702))
  t316 = (v5708 - (v5692 + zext<?>(v5726)))
  t317 = extract<31:0>(v5633)
  t318 = (v5778 & 0x3fffff)
  t319 = (v5765 & 0x3fffff)
  t320 = extract<31:0>(v5808)
  t321 = (v5815 & 0x3fffff)
  t322 = -(v5791)
  t323 = (v5837 & 0x3fffff)
  t324 = -(extract<31:0>(v5880))
  t325 = (0x3fffff & v5908)
  t326 = extract<31:0>(v5946)
  t327 = (v5917 - v5892)
  t328 = extract<63:56>(v6035)
  t329 = extract<55:48>(v6035)
  t330 = extract<47:40>(v6035)
  t331 = extract<39:32>(v6035)
  t332 = extract<31:24>(v6035)
  t333 = extract<23:16>(v6035)
  t334 = extract<15:8>(v6035)
  t335 = extract<63:56>(v6048)
  t336 = extract<55:48>(v6048)
  t337 = extract<47:40>(v6048)
  t338 = extract<39:32>(v6048)
  t339 = extract<31:24>(v6048)
  t340 = extract<23:16>(v6048)
  t341 = extract<15:8>(v6048)
  t342 = extract<63:56>(v6061)
  t343 = extract<55:48>(v6061)
  t344 = extract<47:40>(v6061)
  t345 = extract<39:32>(v6061)
  t346 = extract<31:24>(v6061)
  t347 = extract<23:16>(v6061)
  t348 = extract<15:8>(v6061)
  t349 = (v5840 + extract<31:0>(v5880))
  t350 = -(v6076)
  t351 = (v6085 & 0x3fffff)
  t352 = (extract<31:0>(v6108) & extract<31:0>(v5880))
  t353 = (v6110 | extract<31:0>(v6074))
  t354 = (v6118 + v5955)
  t355 = (v6135 - v6126)
  t356 = extract<63:56>(v6437)
  t357 = extract<55:48>(v6437)
  t358 = extract<47:40>(v6437)
  t359 = extract<39:32>(v6437)
  t360 = extract<31:24>(v6437)
  t361 = extract<23:16>(v6437)
  t362 = extract<15:8>(v6437)
  t363 = extract<63:56>(v6511)
  t364 = extract<55:48>(v6511)
  t365 = extract<47:40>(v6511)
  t366 = extract<39:32>(v6511)
  t367 = extract<31:24>(v6511)
  t368 = extract<23:16>(v6511)
  t369 = extract<15:8>(v6511)
  t370 = extract<63:56>(v6540)
  t371 = extract<55:48>(v6540)
  t372 = extract<47:40>(v6540)
  t373 = extract<39:32>(v6540)
  t374 = extract<31:24>(v6540)
  t375 = extract<23:16>(v6540)
  t376 = extract<15:8>(v6540)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420963b6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e91427: mov rbp, rsp
    rbp = v2770;

    // 0x141e91431: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141e91439: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x141e91441: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x141e91449: mov r14, r12
    r14 = v2673;

    // 0x141e91480: mov rdi, rcx
    rdi = v2851;

    // 0x141e914a0: imul rax, rdi
    rax = v2874;

    // 0x141e914a4: mov r10, rdi
    r10 = v2853;

    // 0x141e914cb: mov r8, rdi
    r8 = v2919;

    // 0x141e914d5: mov rdi, rdx
    rdi = v2792;

    // 0x141e914db: mov rdx, rcx
    rdx = v2927;

    // 0x141e914f1: imul rsi, r8
    rsi = v2955;

    // 0x141e9153d: imul rsi, r10
    rsi = v3050;

    // 0x141e91554: mov rcx, qword ptr [r14 + 0xa8]
    rcx = v2315;

    // 0x141e91562: imul rdx, r8
    rdx = v3080;

    // 0x141e9158c: imul rsi, r10
    rsi = v3156;

    // 0x141e91590: mov r14, r10
    r14 = v2886;

    // 0x141e915b7: imul rax, r8
    rax = v3208;

    // 0x141e915f7: mov rcx, rbx
    rcx = v2794;

    // 0x141e91608: mov rax, rcx
    rax = v3307;

    // 0x141e9160e: mov rsi, rax
    rsi = v3318;

    // 0x141e91611: mov rdi, rdx
    rdi = v3319;

    // 0x141e9161a: imul r11, r14
    r11 = v3286;

    // 0x141e91628: mov rax, rbx
    rax = v2794;

    // 0x141e9163b: mov r8, rdx
    r8 = v3355;

    // 0x141e9163e: mov rdx, rax
    rdx = v3354;

    // 0x141e91641: add rdx, rsi
    rdx = v3323;

    // 0x141e9166f: mov rdi, rdx
    rdi = v3363;

    // 0x141e91676: mov rcx, rdx
    rcx = v3363;

    // 0x141e916b2: mov r8, rdx
    r8 = v3363;

    // 0x141e91754: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3786;

    // 0x141e9175c: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2673;

    // 0x141e91760: mov rcx, qword ptr [rbx + 0x50]
    rcx = v2054;

    // 0x141e9176e: mov rdi, rcx
    rdi = v3818;

    // 0x141e91771: mov r11, rcx
    r11 = v3818;

    // 0x141e91774: xor rdi, rax
    rdi = t1;

    // 0x141e91777: imul rdi, rax
    rdi = t2;

    // 0x141e9177b: mov rcx, rdi
    rcx = v3833;

    // 0x141e9177e: shr rcx, 0x3c
    rcx = t3;

    // 0x141e91782: mov r9, rdi
    r9 = v3833;

    // 0x141e91785: shr r9, 0x20
    r9 = t4;

    // 0x141e91789: shr r9, cl
    r9 = t5;

    // 0x141e91796: mov r10, r11
    r10 = v3824;

    // 0x141e91799: xor r10, r8
    r10 = t6;

    // 0x141e9179c: imul r10, r8
    r10 = t7;

    // 0x141e917a0: mov rcx, r10
    rcx = v3873;

    // 0x141e917a3: shr rcx, 0x3c
    rcx = t8;

    // 0x141e917a7: mov rsi, r10
    rsi = v3873;

    // 0x141e917aa: shr rsi, 0x20
    rsi = t9;

    // 0x141e917ae: shr rsi, cl
    rsi = t10;

    // 0x141e917b1: xor r9, rdi
    r9 = t11;

    // 0x141e917b4: imul r9, rax
    r9 = t12;

    // 0x141e917b8: xor rsi, r10
    rsi = t13;

    // 0x141e917bb: imul rsi, r8
    rsi = t14;

    // 0x141e917c9: mov r8, r11
    r8 = v3824;

    // 0x141e917cc: xor r8, rdi
    r8 = t15;

    // 0x141e917cf: imul r8, rdi
    r8 = t16;

    // 0x141e917d3: mov rcx, r8
    rcx = v3935;

    // 0x141e917d6: shr rcx, 0x3c
    rcx = t17;

    // 0x141e917da: mov rax, r8
    rax = v3935;

    // 0x141e917dd: shr rax, 0x20
    rax = t18;

    // 0x141e917e1: shr rax, cl
    rax = t19;

    // 0x141e917e4: xor rax, r8
    rax = t20;

    // 0x141e917e7: imul rax, rdi
    rax = t21;

    // 0x141e917eb: xor rax, rsi
    rax = t22;

    // 0x141e917f8: mov r8, r11
    r8 = v3824;

    // 0x141e91802: xor r8, rdi
    r8 = t23;

    // 0x141e91805: imul r8, rdi
    r8 = t24;

    // 0x141e91809: mov rcx, r8
    rcx = v4004;

    // 0x141e9180c: shr rcx, 0x3c
    rcx = t25;

    // 0x141e91810: mov r10, r8
    r10 = v4004;

    // 0x141e91813: shr r10, 0x20
    r10 = t26;

    // 0x141e91817: shr r10, cl
    r10 = t27;

    // 0x141e91824: xor rcx, rax
    rcx = t28;

    // 0x141e91827: xor r10, r8
    r10 = t29;

    // 0x141e9182a: imul r10, rdi
    r10 = t30;

    // 0x141e9182e: xor r10, rsi
    r10 = t31;

    // 0x141e9183b: xor r8, r10
    r8 = t32;

    // 0x141e9183e: xor r9, rsi
    r9 = t33;

    // 0x141e91852: add rdi, r9
    rdi = t34;

    // 0x141e91857: or r8, rcx
    r8 = t35;

    // 0x141e9185a: sete al
    rax = t36;

    // 0x141e91867: mov r10, r11
    r10 = v3824;

    // 0x141e9186a: xor r10, r8
    r10 = t37;

    // 0x141e9186d: imul r10, r8
    r10 = t38;

    // 0x141e91871: mov rcx, r10
    rcx = v4124;

    // 0x141e91874: shr rcx, 0x3c
    rcx = t39;

    // 0x141e91878: mov r11, r10
    r11 = v4124;

    // 0x141e9187b: shr r11, 0x20
    r11 = t40;

    // 0x141e9187f: shr r11, cl
    r11 = t41;

    // 0x141e91882: xor r11, r10
    r11 = t42;

    // 0x141e91885: imul r11, r8
    r11 = t43;

    // 0x141e91889: xor r11, rsi
    r11 = t44;

    // 0x141e9189b: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x141e918a2: mov r8, qword ptr [rbx + 8]
    r8 = v2048;

    // 0x141e918aa: mov r8, qword ptr [rbx + 0x30]
    r8 = v2050;

    // 0x141e918b2: mov r8, qword ptr [rbx + 0xe8]
    r8 = v2051;

    // 0x141e918c0: mov r11, qword ptr [rbx + 0x100]
    r11 = v2055;

    // 0x141e918c7: mov r8, qword ptr [rbx + 0x150]
    r8 = v2403;

    // 0x141e918d5: mov r8, qword ptr [rbx + 0x170]
    r8 = v2049;

    // 0x141e918ed: mov r8, qword ptr [rbp - 0x28]
    r8 = v2994;

    // 0x141e9190a: sete sil
    rsi = t45;

    // 0x141e9190e: mov rbx, rsi
    rbx = v4289;

    // 0x141e9191b: mov r9, r14
    r9 = v4287;

    // 0x141e9191e: xor r9, rsi
    r9 = v4293;

    // 0x141e91925: mov rcx, r9
    rcx = v4304;

    // 0x141e9192c: mov r8, r9
    r8 = v4304;

    // 0x141e91933: shr r8, cl
    r8 = v4319;

    // 0x141e91940: mov r10, qword ptr [rbp - 0x18]
    r10 = v3228;

    // 0x141e91948: and ebx, eax
    rbx = t46;

    // 0x141e9195f: mov rsi, r14
    rsi = v4287;

    // 0x141e91962: xor rsi, rax
    rsi = v4378;

    // 0x141e91969: mov rcx, rsi
    rcx = v4389;

    // 0x141e91970: mov rdx, rsi
    rdx = v4389;

    // 0x141e9198e: mov rsi, r14
    rsi = v4287;

    // 0x141e91991: xor rsi, rax
    rsi = v4436;

    // 0x141e91998: mov rcx, rsi
    rcx = v4447;

    // 0x141e9199f: mov r9, rsi
    r9 = v4447;

    // 0x141e919cd: imul rdi, rbx
    rdi = t47;

    // 0x141e919d1: mov r8, qword ptr [rbp - 0x20]
    r8 = v2886;

    // 0x141e919d8: mov r13, qword ptr [rbp - 0x60]
    r13 = v2796;

    // 0x141e919e9: sub r9, rdi
    r9 = t48;

    // 0x141e919f3: imul r9, rsi
    r9 = v4531;

    // 0x141e91a0a: mov r8, r14
    r8 = v4287;

    // 0x141e91a11: xor r8, rsi
    r8 = v4572;

    // 0x141e91a18: mov rcx, r8
    rcx = v4594;

    // 0x141e91a1f: mov rbx, r8
    rbx = v4594;

    // 0x141e91a46: mov r10, rsi
    r10 = v4658;

    // 0x141e91a53: mov r8, r14
    r8 = v4287;

    // 0x141e91a56: xor r8, rsi
    r8 = v4662;

    // 0x141e91a5d: mov rcx, r8
    rcx = v4673;

    // 0x141e91a64: mov rbx, r8
    rbx = v4673;

    // 0x141e91a82: add r9, rdi
    r9 = t49;

    // 0x141e91a85: sub rbx, r9
    rbx = t50;

    // 0x141e91a92: add rdx, rbx
    rdx = t51;

    // 0x141e91aa3: sub r15, r9
    r15 = t52;

    // 0x141e91aa6: sub r15, rdx
    r15 = v4772;

    // 0x141e91ab3: mov r14, qword ptr [rbp - 0x68]
    r14 = v2794;

    // 0x141e91ab7: mov rdi, r14
    rdi = v4790;

    // 0x141e91aba: xor rdi, rsi
    rdi = v4788;

    // 0x141e91ac1: mov rcx, rdi
    rcx = v4801;

    // 0x141e91ac8: mov rax, rdi
    rax = v4801;

    // 0x141e91adc: mov rbx, r14
    rbx = v4790;

    // 0x141e91adf: xor rbx, r8
    rbx = v4830;

    // 0x141e91ae6: mov rcx, rbx
    rcx = v4841;

    // 0x141e91aed: mov r12, rbx
    r12 = v4841;

    // 0x141e91b1f: mov r12, r14
    r12 = v4790;

    // 0x141e91b22: mov r8, r14
    r8 = v4790;

    // 0x141e91b25: xor r8, rdi
    r8 = v4908;

    // 0x141e91b2c: mov rcx, r8
    rcx = v4921;

    // 0x141e91b33: mov rbx, r8
    rbx = v4921;

    // 0x141e91b54: mov r10, r13
    r10 = v4520;

    // 0x141e91b63: mov r14, qword ptr [rbp - 0x10]
    r14 = v2921;

    // 0x141e91b71: imul r15, rdi
    r15 = v4780;

    // 0x141e91b86: mov r8, r12
    r8 = v4910;

    // 0x141e91b89: mov r13, r12
    r13 = v4910;

    // 0x141e91b8c: xor r8, rsi
    r8 = v5029;

    // 0x141e91b93: mov rcx, r8
    rcx = v5042;

    // 0x141e91b9a: mov rbx, r8
    rbx = v5042;

    // 0x141e91bcf: mov r8, r13
    r8 = v5033;

    // 0x141e91bd2: xor r8, rsi
    r8 = v5115;

    // 0x141e91bd9: mov rcx, r8
    rcx = v5126;

    // 0x141e91be0: mov rbx, r8
    rbx = v5126;

    // 0x141e91bfb: sub rbx, r9
    rbx = t53;

    // 0x141e91bfe: sub rbx, rdx
    rbx = v5182;

    // 0x141e91c01: sub rbx, r15
    rbx = t54;

    // 0x141e91c0e: add rsi, rbx
    rsi = t55;

    // 0x141e91c11: add r9, qword ptr [rbp - 0x78]
    r9 = t56;

    // 0x141e91c15: add r9, rdx
    r9 = v5216;

    // 0x141e91c18: add r9, r15
    r9 = t57;

    // 0x141e91c25: add rax, r9
    rax = t58;

    // 0x141e91c28: mov rdx, rax
    rdx = v5242;

    // 0x141e91c38: mov r14, qword ptr [rbp - 0x88]
    r14 = v4272;

    // 0x141e91c3f: mov rax, r14
    rax = v5273;

    // 0x141e91c45: add rdx, rsi
    rdx = v5250;

    // 0x141e91c4c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4201;

    // 0x141e91c50: sub rdi, rax
    rdi = v5303;

    // 0x141e91c53: mov rdx, rdi
    rdx = v5305;

    // 0x141e91c56: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4349;

    // 0x141e91c5a: imul rdx, rbx
    rdx = t59;

    // 0x141e91c67: mov rsi, r14
    rsi = v5273;

    // 0x141e91c6d: add rax, rdx
    rax = v5317;

    // 0x141e91c70: sub rsi, rax
    rsi = t60;

    // 0x141e91c73: imul rsi, qword ptr [rbp - 0x28]
    rsi = v5355;

    // 0x141e91c78: add rdx, rsi
    rdx = t61;

    // 0x141e91c7b: sub rdi, rdx
    rdi = t62;

    // 0x141e91c7e: sub r11, rax
    r11 = t63;

    // 0x141e91c81: add rax, rsi
    rax = t64;

    // 0x141e91c84: sub r11, rsi
    r11 = t65;

    // 0x141e91c87: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4704;

    // 0x141e91c8b: mov rcx, rsi
    rcx = v5407;

    // 0x141e91c8e: mov rdx, rdi
    rdx = v5375;

    // 0x141e91c95: add rax, rcx
    rax = v5391;

    // 0x141e91c98: sub r11, rcx
    r11 = v5399;

    // 0x141e91c9b: sub rdx, rcx
    rdx = v5411;

    // 0x141e91c9e: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5003;

    // 0x141e91ca2: imul r11, rdi
    r11 = v5425;

    // 0x141e91ca6: add rax, r11
    rax = t66;

    // 0x141e91ca9: sub rdx, r11
    rdx = t67;

    // 0x141e91cb0: add rdx, rax
    rdx = v5447;

    // 0x141e91cb7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3824;

    // 0x141e91cbe: mov r8, qword ptr [rbp - 0x40]
    r8 = v4214;

    // 0x141e91cc2: sub r8, rdx
    r8 = t68;

    // 0x141e91cc5: mov al, byte ptr [rbp - 0x30]
    rax = t69;

    // 0x141e91cc8: or al, byte ptr [rbp - 0x20]
    rax = t70;

    // 0x141e91cce: and eax, ebx
    rax = t71;

    // 0x141e91cd0: or eax, esi
    rax = t71;

    // 0x141e91cd6: imul rax, r8
    rax = t72;

    // 0x141e91ce7: sub rcx, rdx
    rcx = t73;

    // 0x141e91cea: mov rsi, rdx
    rsi = v5486;

    // 0x141e91ced: sub rcx, rax
    rcx = t74;

    // 0x141e91cfa: add rdx, rcx
    rdx = t75;

    // 0x141e91cfd: lea rcx, [rax + rsi]
    rcx = t76;

    // 0x141e91d01: sub r8, rax
    r8 = t77;

    // 0x141e91d04: imul rdx, rdi
    rdx = v5568;

    // 0x141e91d08: add rcx, rdx
    rcx = t78;

    // 0x141e91d0b: mov rax, r8
    rax = v5578;

    // 0x141e91d0e: sub rax, rdx
    rax = t79;

    // 0x141e91d15: add rax, rcx
    rax = v5590;

    // 0x141e91d1c: mov rax, r14
    rax = v5273;

    // 0x141e91d1f: mov r8, qword ptr [rbp - 0x98]
    r8 = v4242;

    // 0x141e91d26: or rax, r8
    rax = v5633;

    // 0x141e91d29: lea rcx, [r14 + r8]
    rcx = v5633;

    // 0x141e91d2d: mov rdx, rcx
    rdx = v5642;

    // 0x141e91d33: mov rax, r8
    rax = v5633;

    // 0x141e91d40: and rax, r9
    rax = t80;

    // 0x141e91d43: and rdx, r9
    rdx = t81;

    // 0x141e91d46: mov rsi, r8
    rsi = v5633;

    // 0x141e91d49: shr rsi, 0x24
    rsi = t82;

    // 0x141e91d4d: mov r15, r14
    r15 = v5273;

    // 0x141e91d57: or edi, esi
    rdi = t83;

    // 0x141e91d5c: adc r15d, esi
    r15 = t84;

    // 0x141e91d65: sbb r15d, edi
    r15 = t85;

    // 0x141e91d68: shl r15, 0x24
    r15 = t86;

    // 0x141e91d6c: or r15, rcx
    r15 = v5741;

    // 0x141e91d72: or eax, r8d
    rax = t87;

    // 0x141e91d75: lea r9d, [r14 + r8]
    r9 = t88;

    // 0x141e91d79: mov ecx, r9d
    rcx = t88;

    // 0x141e91d7f: mov edx, r8d
    rdx = t89;

    // 0x141e91d87: and edx, esi
    rdx = t90;

    // 0x141e91d89: and ecx, esi
    rcx = t91;

    // 0x141e91d8e: mov rax, r8
    rax = v5633;

    // 0x141e91d91: shr rax, 0x16
    rax = t92;

    // 0x141e91d95: mov edi, eax
    rdi = t93;

    // 0x141e91d97: and edi, esi
    rdi = t94;

    // 0x141e91d9f: mov r11, r14
    r11 = v5273;

    // 0x141e91da6: lea esi, [r11 + rax]
    rsi = t95;

    // 0x141e91daa: or eax, r11d
    rax = t96;

    // 0x141e91dbb: seta bl
    rbx = t97;

    // 0x141e91dbe: add esi, r13d
    rsi = t95;

    // 0x141e91dc1: mov edx, esi
    rdx = t95;

    // 0x141e91dc3: and edx, r10d
    rdx = t98;

    // 0x141e91dc8: sub esi, ebx
    rsi = t99;

    // 0x141e91dca: and r10d, esi
    r10 = t100;

    // 0x141e91dcd: shl rsi, 0x16
    rsi = t101;

    // 0x141e91dd1: or r9, rsi
    r9 = v5925;

    // 0x141e91dd8: shr r8, 0x2c
    r8 = t102;

    // 0x141e91ddf: or esi, r8d
    rsi = t103;

    // 0x141e91e03: mov r10, qword ptr [rbp - 0x48]
    r10 = v2673;

    // 0x141e91e07: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5284;

    // 0x141e91e0e: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5467;

    // 0x141e91e16: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5612;

    // 0x141e91e1e: seta cl
    rcx = t104;

    // 0x141e91e21: add eax, ebx
    rax = t105;

    // 0x141e91e23: neg eax
    rax = t106;

    // 0x141e91e2c: sete dl
    rdx = t107;

    // 0x141e91e2f: and edx, ebx
    rdx = t108;

    // 0x141e91e31: or edx, ecx
    rdx = t109;

    // 0x141e91e33: add edx, esi
    rdx = t110;

    // 0x141e91e35: add r14d, r8d
    r14 = t111;

    // 0x141e91e38: add r14d, edi
    r14 = t111;

    // 0x141e91e3b: sub r14d, edx
    r14 = t112;

    // 0x141e91e48: and r9, rax
    r9 = t113;

    // 0x141e91e4b: shl r14, 0x2c
    r14 = t114;

    // 0x141e91e4f: sub r9, r15
    r9 = t115;

    // 0x141e91e52: add r9, r14
    r9 = t116;

    // 0x141e91e63: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4255;

    // 0x141e91e6a: mov rax, qword ptr [rbp - 0x70]
    rax = v4287;

    // 0x141e91e6e: sub rbx, rax
    rbx = v6202;

    // 0x141e91e71: mov r11, qword ptr [rbp - 0x30]
    r11 = v5517;

    // 0x141e91e75: imul r11, rbx
    r11 = t117;

    // 0x141e91e79: sub rcx, rax
    rcx = v6195;

    // 0x141e91e7c: sub rcx, r11
    rcx = t118;

    // 0x141e91e89: add rax, rcx
    rax = t119;

    // 0x141e91e8c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4539;

    // 0x141e91e90: imul r9, rcx
    r9 = v6185;

    // 0x141e91e9e: mov r14, qword ptr [rbp - 0x58]
    r14 = v4349;

    // 0x141e91ea2: imul rdi, r14
    rdi = t120;

    // 0x141e91eb0: add rdx, rdi
    rdx = t121;

    // 0x141e91eb3: imul rdx, rcx
    rdx = v6262;

    // 0x141e91eb7: sub rdi, rdx
    rdi = t122;

    // 0x141e91ec4: add rsi, rdi
    rsi = t123;

    // 0x141e91ec7: mov r13, qword ptr [rbp - 0x18]
    r13 = v4704;

    // 0x141e91ecf: sub rdi, rsi
    rdi = v6274;

    // 0x141e91edc: add r10, rdi
    r10 = t124;

    // 0x141e91edf: mov r8, qword ptr [rbp - 0x50]
    r8 = v5003;

    // 0x141e91ee3: imul r10, r8
    r10 = v6308;

    // 0x141e91ee7: sub rdi, r10
    rdi = t125;

    // 0x141e91ef4: add rcx, rdi
    rcx = t126;

    // 0x141e91ef7: mov dil, byte ptr [rbp - 0x20]
    rdi = t127;

    // 0x141e91efb: or dil, byte ptr [rbp - 1]
    rdi = t127;

    // 0x141e91f06: or rdi, r12
    rdi = v5157;

    // 0x141e91f09: imul rax, r8
    rax = v6238;

    // 0x141e91f0d: sub rbx, r11
    rbx = t128;

    // 0x141e91f10: sub rbx, rax
    rbx = t129;

    // 0x141e91f1b: or r12, r8
    r12 = v6316;

    // 0x141e91f1e: or r12, r13
    r12 = v6393;

    // 0x141e91f21: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4227;

    // 0x141e91f28: sub r13, r15
    r13 = t130;

    // 0x141e91f2b: sub r13, r9
    r13 = t131;

    // 0x141e91f2e: imul r13, r12
    r13 = v6417;

    // 0x141e91f32: add r13, r9
    r13 = t132;

    // 0x141e91f35: add r13, r15
    r13 = t133;

    // 0x141e91f38: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x141e91f44: mov r8, qword ptr [rbp - 0x68]
    r8 = v2794;

    // 0x141e91f48: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3742;

    // 0x141e91f56: add r8, r9
    r8 = v6460;

    // 0x141e91f61: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4287;

    // 0x141e91f65: add rdi, r11
    rdi = v6216;

    // 0x141e91f68: add rdi, rax
    rdi = t134;

    // 0x141e91f6b: add rbx, rdi
    rbx = v6503;

    // 0x141e91f84: add rax, qword ptr [rbp - 0xb0]
    rax = t135;

    // 0x141e91f9d: imul rax, r14
    rax = t136;

    // 0x141e91fa1: add rax, qword ptr [rbp - 0x80]
    rax = t137;

    // 0x141e91fa5: add rax, rdx
    rax = t138;

    // 0x141e91fa8: add rax, rsi
    rax = v6573;

    // 0x141e91fab: add rax, r10
    rax = t139;

    // 0x141e91fae: add rax, rcx
    rax = v6589;

    // 0x141e91fb1: add rax, qword ptr [rbp - 0x10]
    rax = t140;

    // 0x141e91fbf: add rcx, rax
    rcx = t141;

    // 0x141e91fc9: pop rbp
    rbp = v2057;

    // 0x140487b68: mov rsp, r12
    rsp = v6445;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6061;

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
    r9 = v6437;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6474;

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
    rdx = v6511;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140487b78: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t142;
    *(uint8_t*)0x7fff001fee4e = t143;
    *(uint8_t*)0x7fff001fee4d = t144;
    *(uint8_t*)0x7fff001fee4c = t145;
    *(uint8_t*)0x7fff001fee4b = t146;
    *(uint8_t*)0x7fff001fee4a = t147;
    *(uint8_t*)0x7fff001fee49 = t148;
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
    *(uint8_t*)0x7fff001fee77 = t149;
    *(uint8_t*)0x7fff001fee76 = t150;
    *(uint8_t*)0x7fff001fee75 = t151;
    *(uint8_t*)0x7fff001fee74 = t152;
    *(uint8_t*)0x7fff001fee73 = t153;
    *(uint8_t*)0x7fff001fee72 = t154;
    *(uint8_t*)0x7fff001fee71 = t155;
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
    *(uint8_t*)0x7fff001fee97 = t156;
    *(uint8_t*)0x7fff001fee96 = t157;
    *(uint8_t*)0x7fff001fee95 = t158;
    *(uint8_t*)0x7fff001fee94 = t159;
    *(uint8_t*)0x7fff001fee93 = t160;
    *(uint8_t*)0x7fff001fee92 = t161;
    *(uint8_t*)0x7fff001fee91 = t162;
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
    *(uint8_t*)0x7fff001feecf = t163;
    *(uint8_t*)0x7fff001feece = t164;
    *(uint8_t*)0x7fff001feecd = t165;
    *(uint8_t*)0x7fff001feecc = t166;
    *(uint8_t*)0x7fff001feecb = t167;
    *(uint8_t*)0x7fff001feeca = t168;
    *(uint8_t*)0x7fff001feec9 = t169;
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
    *(uint8_t*)0x7fff001fee27 = t170;
    *(uint8_t*)0x7fff001fee26 = t171;
    *(uint8_t*)0x7fff001fee25 = t172;
    *(uint8_t*)0x7fff001fee24 = t173;
    *(uint8_t*)0x7fff001fee23 = t174;
    *(uint8_t*)0x7fff001fee22 = t175;
    *(uint8_t*)0x7fff001fee21 = t176;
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
    *(uint8_t*)0x7fff001fef2f = t177;
    *(uint8_t*)0x7fff001fef2e = t178;
    *(uint8_t*)0x7fff001fef2d = t179;
    *(uint8_t*)0x7fff001fef2c = t180;
    *(uint8_t*)0x7fff001fef2b = t181;
    *(uint8_t*)0x7fff001fef2a = t182;
    *(uint8_t*)0x7fff001fef29 = t183;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t184;
    *(uint8_t*)0x7fff001fef3e = t185;
    *(uint8_t*)0x7fff001fef3d = t186;
    *(uint8_t*)0x7fff001fef3c = t187;
    *(uint8_t*)0x7fff001fef3b = t188;
    *(uint8_t*)0x7fff001fef3a = t189;
    *(uint8_t*)0x7fff001fef39 = t190;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t191;
    *(uint8_t*)0x7fff001fef46 = t192;
    *(uint8_t*)0x7fff001fef45 = t193;
    *(uint8_t*)0x7fff001fef44 = t194;
    *(uint8_t*)0x7fff001fef43 = t195;
    *(uint8_t*)0x7fff001fef42 = t196;
    *(uint8_t*)0x7fff001fef41 = t197;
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
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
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
    *(uint8_t*)0x7fff001fef97 = t205;
    *(uint8_t*)0x7fff001fef96 = t206;
    *(uint8_t*)0x7fff001fef95 = t207;
    *(uint8_t*)0x7fff001fef94 = t208;
    *(uint8_t*)0x7fff001fef93 = t209;
    *(uint8_t*)0x7fff001fef92 = t210;
    *(uint8_t*)0x7fff001fef91 = t211;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t212;
    *(uint8_t*)0x7fff001fef9e = t213;
    *(uint8_t*)0x7fff001fef9d = t214;
    *(uint8_t*)0x7fff001fef9c = t215;
    *(uint8_t*)0x7fff001fef9b = t216;
    *(uint8_t*)0x7fff001fef9a = t217;
    *(uint8_t*)0x7fff001fef99 = t218;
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
    *(uint8_t*)0x7fff001fefb7 = t219;
    *(uint8_t*)0x7fff001fefb6 = t220;
    *(uint8_t*)0x7fff001fefb5 = t221;
    *(uint8_t*)0x7fff001fefb4 = t222;
    *(uint8_t*)0x7fff001fefb3 = t223;
    *(uint8_t*)0x7fff001fefb2 = t224;
    *(uint8_t*)0x7fff001fefb1 = t225;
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

    // 0x1404291da: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420963c7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420963d8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e91426: push rbp
    *(uint8_t*)0x7fff001fee37 = t198;
    *(uint8_t*)0x7fff001fee36 = t199;
    *(uint8_t*)0x7fff001fee35 = t200;
    *(uint8_t*)0x7fff001fee34 = t201;
    *(uint8_t*)0x7fff001fee33 = t202;
    *(uint8_t*)0x7fff001fee32 = t203;
    *(uint8_t*)0x7fff001fee31 = t204;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e9144c: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141e91467: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc3658ee9a94b3fb1;

    // 0x141e9147a: cmp r9, rax
    *(bytes<0>*)<sym> = 0xc3658ee9a94b3fb2;

    // 0x141e914b1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x79ecfd3945d428bb;

    // 0x141e914b4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141e914c4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x79ecfd3945d428bc;

    // 0x141e914f8: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2925;

    // 0x141e91502: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2994;

    // 0x141e9155e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2921;

    // 0x141e91593: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v2886;

    // 0x141e915c1: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3228;

    // 0x141e915cf: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xf3;
    *(uint8_t*)0x7fff001fedd6 = 0x5b;
    *(uint8_t*)0x7fff001fedd5 = 0xba;
    *(uint8_t*)0x7fff001fedd4 = 0xd2;
    *(uint8_t*)0x7fff001fedd3 = 0x28;
    *(uint8_t*)0x7fff001fedd2 = 0x3;
    *(uint8_t*)0x7fff001fedd1 = 0x1c;
    *(uint64_t*)0x7fff001fedd0 = v2796;

    // 0x141e915f3: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x141e91685: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e9168d: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e916d2: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e916e6: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e916f2: cmp r13d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91729: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0xf;
    *(uint8_t*)0x7fff001fed7e = 0xf5;
    *(uint8_t*)0x7fff001fed7d = 0x48;
    *(uint8_t*)0x7fff001fed7c = 0x43;
    *(uint8_t*)0x7fff001fed7b = 0x89;
    *(uint8_t*)0x7fff001fed7a = 0x9;
    *(uint8_t*)0x7fff001fed79 = 0x9f;
    *(uint64_t*)0x7fff001fed78 = v3742;

    // 0x141e917fb: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t226;
    *(uint8_t*)0x7fff001feda6 = t227;
    *(uint8_t*)0x7fff001feda5 = t228;
    *(uint8_t*)0x7fff001feda4 = t229;
    *(uint8_t*)0x7fff001feda3 = t230;
    *(uint8_t*)0x7fff001feda2 = t231;
    *(uint8_t*)0x7fff001feda1 = t232;
    *(uint64_t*)0x7fff001feda0 = v3824;

    // 0x141e91841: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t233;
    *(uint8_t*)0x7fff001fed86 = t234;
    *(uint8_t*)0x7fff001fed85 = t235;
    *(uint8_t*)0x7fff001fed84 = t236;
    *(uint8_t*)0x7fff001fed83 = t237;
    *(uint8_t*)0x7fff001fed82 = t238;
    *(uint8_t*)0x7fff001fed81 = t239;
    *(uint64_t*)0x7fff001fed80 = v4069;

    // 0x141e91898: cmp r11, rcx
    *(bytes<0>*)<sym> = t240;

    // 0x141e9189e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x75;
    *(uint8_t*)0x7fff001fedbe = 0xb0;
    *(uint8_t*)0x7fff001fedbd = 0xa5;
    *(uint8_t*)0x7fff001fedbc = 0xbe;
    *(uint8_t*)0x7fff001fedbb = 0x1e;
    *(uint8_t*)0x7fff001fedba = 0x7b;
    *(uint8_t*)0x7fff001fedb9 = 0xb;
    *(uint64_t*)0x7fff001fedb8 = v4188;

    // 0x141e918a6: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t241;
    *(uint8_t*)0x7fff001fedfe = t242;
    *(uint8_t*)0x7fff001fedfd = t243;
    *(uint8_t*)0x7fff001fedfc = t244;
    *(uint8_t*)0x7fff001fedfb = t245;
    *(uint8_t*)0x7fff001fedfa = t246;
    *(uint8_t*)0x7fff001fedf9 = t247;
    *(uint64_t*)0x7fff001fedf8 = v4201;

    // 0x141e918ae: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t248;
    *(uint8_t*)0x7fff001fedf6 = t249;
    *(uint8_t*)0x7fff001fedf5 = t250;
    *(uint8_t*)0x7fff001fedf4 = t251;
    *(uint8_t*)0x7fff001fedf3 = t252;
    *(uint8_t*)0x7fff001fedf2 = t253;
    *(uint8_t*)0x7fff001fedf1 = t254;
    *(uint64_t*)0x7fff001fedf0 = v4214;

    // 0x141e918b9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t255;
    *(uint8_t*)0x7fff001fed8e = t256;
    *(uint8_t*)0x7fff001fed8d = t257;
    *(uint8_t*)0x7fff001fed8c = t258;
    *(uint8_t*)0x7fff001fed8b = t259;
    *(uint8_t*)0x7fff001fed8a = t260;
    *(uint8_t*)0x7fff001fed89 = t261;
    *(uint64_t*)0x7fff001fed88 = v4227;

    // 0x141e918ce: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t262;
    *(uint8_t*)0x7fff001fed9e = t263;
    *(uint8_t*)0x7fff001fed9d = t264;
    *(uint8_t*)0x7fff001fed9c = t265;
    *(uint8_t*)0x7fff001fed9b = t266;
    *(uint8_t*)0x7fff001fed9a = t267;
    *(uint8_t*)0x7fff001fed99 = t268;
    *(uint64_t*)0x7fff001fed98 = v4242;

    // 0x141e918dc: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t269;
    *(uint8_t*)0x7fff001fed96 = t270;
    *(uint8_t*)0x7fff001fed95 = t271;
    *(uint8_t*)0x7fff001fed94 = t272;
    *(uint8_t*)0x7fff001fed93 = t273;
    *(uint8_t*)0x7fff001fed92 = t274;
    *(uint8_t*)0x7fff001fed91 = t275;
    *(uint64_t*)0x7fff001fed90 = v4255;

    // 0x141e918f5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4272;

    // 0x141e91944: mov qword ptr [rcx + r10], rdx
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0xf5;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x43;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x9f;
    *(uint64_t*)0x7fff001ff008 = v3808;

    // 0x141e91948: and ebx, eax
    *(bytes<0>*)<sym> = t276;

    // 0x141e9194a: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t277;
    *(uint8_t*)0x7fff001fedde = t278;
    *(uint8_t*)0x7fff001feddd = t279;
    *(uint8_t*)0x7fff001feddc = t280;
    *(uint8_t*)0x7fff001feddb = t281;
    *(uint8_t*)0x7fff001fedda = t282;
    *(uint8_t*)0x7fff001fedd9 = t283;
    *(uint64_t*)0x7fff001fedd8 = v4349;

    // 0x141e919ef: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4539;

    // 0x141e91a0d: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4287;

    // 0x141e91a3f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x80e23a3d12175d46;

    // 0x141e91a74: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4704;

    // 0x141e91b6d: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5003;

    // 0x141e91bbe: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1c359f4a8604d291;

    // 0x141e91c48: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v5284;

    // 0x141e91cb3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t291;
    *(uint8_t*)0x7fff001fedfe = t292;
    *(uint8_t*)0x7fff001fedfd = t293;
    *(uint8_t*)0x7fff001fedfc = t294;
    *(uint8_t*)0x7fff001fedfb = t295;
    *(uint8_t*)0x7fff001fedfa = t296;
    *(uint8_t*)0x7fff001fedf9 = t297;
    *(uint64_t*)0x7fff001fedf8 = v5467;

    // 0x141e91cce: and eax, ebx
    *(bytes<0>*)<sym> = t298;

    // 0x141e91cd2: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t299;
    *(uint8_t*)0x7fff001fee06 = t300;
    *(uint8_t*)0x7fff001fee05 = t301;
    *(uint8_t*)0x7fff001fee04 = t302;
    *(uint8_t*)0x7fff001fee03 = t303;
    *(uint8_t*)0x7fff001fee02 = t304;
    *(uint8_t*)0x7fff001fee01 = t305;
    *(uint64_t*)0x7fff001fee00 = v5517;

    // 0x141e91d18: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t306;
    *(uint8_t*)0x7fff001fedf6 = t307;
    *(uint8_t*)0x7fff001fedf5 = t308;
    *(uint8_t*)0x7fff001fedf4 = t309;
    *(uint8_t*)0x7fff001fedf3 = t310;
    *(uint8_t*)0x7fff001fedf2 = t311;
    *(uint8_t*)0x7fff001fedf1 = t312;
    *(uint64_t*)0x7fff001fedf0 = v5612;

    // 0x141e91d57: or edi, esi
    *(bytes<0>*)<sym> = t313;

    // 0x141e91d59: cmp rdx, rax
    *(bytes<0>*)<sym> = t314;

    // 0x141e91d5c: adc r15d, esi
    *(bytes<0>*)<sym> = t315;

    // 0x141e91d62: cmp rdx, rcx
    *(bytes<0>*)<sym> = v5665;

    // 0x141e91d65: sbb r15d, edi
    *(bytes<0>*)<sym> = t316;

    // 0x141e91d72: or eax, r8d
    *(bytes<0>*)<sym> = t317;

    // 0x141e91d75: lea r9d, [r14 + r8]
    *(bytes<0>*)<sym> = t317;

    // 0x141e91d7f: mov edx, r8d
    *(bytes<0>*)<sym> = t317;

    // 0x141e91d87: and edx, esi
    *(bytes<0>*)<sym> = t318;

    // 0x141e91d89: and ecx, esi
    *(bytes<0>*)<sym> = t319;

    // 0x141e91d95: mov edi, eax
    *(bytes<0>*)<sym> = t320;

    // 0x141e91d97: and edi, esi
    *(bytes<0>*)<sym> = t321;

    // 0x141e91da6: lea esi, [r11 + rax]
    *(bytes<0>*)<sym> = t320;

    // 0x141e91daa: or eax, r11d
    *(bytes<0>*)<sym> = t320;

    // 0x141e91db0: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91db8: cmp r9d, ecx
    *(bytes<0>*)<sym> = t322;

    // 0x141e91dc3: and edx, r10d
    *(bytes<0>*)<sym> = t323;

    // 0x141e91dc8: sub esi, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x141e91dca: and r10d, esi
    *(bytes<0>*)<sym> = t325;

    // 0x141e91ddf: or esi, r8d
    *(bytes<0>*)<sym> = t326;

    // 0x141e91de4: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91dee: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e91e00: cmp r10d, edx
    *(bytes<0>*)<sym> = t327;

    // 0x141e91e0b: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t328;
    *(uint8_t*)0x7fff001fee46 = t329;
    *(uint8_t*)0x7fff001fee45 = t330;
    *(uint8_t*)0x7fff001fee44 = t331;
    *(uint8_t*)0x7fff001fee43 = t332;
    *(uint8_t*)0x7fff001fee42 = t333;
    *(uint8_t*)0x7fff001fee41 = t334;
    *(uint64_t*)0x7fff001fee40 = v6035;

    // 0x141e91e12: mov qword ptr [r10 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
    *(uint64_t*)0x7fff001fee48 = v6048;

    // 0x141e91e1a: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
    *(uint64_t*)0x7fff001fee70 = v6061;

    // 0x141e91e21: add eax, ebx
    *(bytes<0>*)<sym> = t349;

    // 0x141e91e23: neg eax
    *(bytes<0>*)<sym> = t350;

    // 0x141e91e27: test eax, 0x3fffff
    *(bytes<0>*)<sym> = t351;

    // 0x141e91e2f: and edx, ebx
    *(bytes<0>*)<sym> = t352;

    // 0x141e91e31: or edx, ecx
    *(bytes<0>*)<sym> = t353;

    // 0x141e91e33: add edx, esi
    *(bytes<0>*)<sym> = t354;

    // 0x141e91e35: add r14d, r8d
    *(bytes<0>*)<sym> = t326;

    // 0x141e91e3b: sub r14d, edx
    *(bytes<0>*)<sym> = t355;

    // 0x141e91f3c: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t356;
    *(uint8_t*)0x7fff001fef2e = t357;
    *(uint8_t*)0x7fff001fef2d = t358;
    *(uint8_t*)0x7fff001fef2c = t359;
    *(uint8_t*)0x7fff001fef2b = t360;
    *(uint8_t*)0x7fff001fef2a = t361;
    *(uint8_t*)0x7fff001fef29 = t362;
    *(uint64_t*)0x7fff001fef28 = v6437;

    // 0x141e91f59: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0xf;
    *(uint8_t*)0x7fff001fef36 = 0xf5;
    *(uint8_t*)0x7fff001fef35 = 0x48;
    *(uint8_t*)0x7fff001fef34 = 0x43;
    *(uint8_t*)0x7fff001fef33 = 0x89;
    *(uint8_t*)0x7fff001fef32 = 0x9;
    *(uint8_t*)0x7fff001fef31 = 0x9f;
    *(uint64_t*)0x7fff001fef30 = v6474;

    // 0x141e91f6e: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t363;
    *(uint8_t*)0x7fff001fefb6 = t364;
    *(uint8_t*)0x7fff001fefb5 = t365;
    *(uint8_t*)0x7fff001fefb4 = t366;
    *(uint8_t*)0x7fff001fefb3 = t367;
    *(uint8_t*)0x7fff001fefb2 = t368;
    *(uint8_t*)0x7fff001fefb1 = t369;
    *(uint64_t*)0x7fff001fefb0 = v6511;

    // 0x141e91f8b: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t370;
    *(uint8_t*)0x7fff001fefde = t371;
    *(uint8_t*)0x7fff001fefdd = t372;
    *(uint8_t*)0x7fff001fefdc = t373;
    *(uint8_t*)0x7fff001fefdb = t374;
    *(uint8_t*)0x7fff001fefda = t375;
    *(uint8_t*)0x7fff001fefd9 = t376;
    *(uint64_t*)0x7fff001fefd8 = v6540;

    // 0x140487b6b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x7b;
    *(uint64_t*)0x7fff001fee38 = 0x140487b70;

    // 0x140487b78: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x7b;
    *(uint64_t*)0x7fff001feff8 = 0x140487b7c;

    // 0xff548438909b89b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = 0x25;
```
