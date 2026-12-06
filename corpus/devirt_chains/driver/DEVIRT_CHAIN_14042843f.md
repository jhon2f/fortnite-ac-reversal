# Devirtualized pseudocode — chain driver_14042843f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042843f` |
| seed | `0xd122d02fe8be8c56` |
| insns_emulated | `4000` |
| expected_insns | `918` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1228f700cbf1a6a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 929 |
| raw mem_writes | 7077 |
| stmts after lifting | 8006 |
| constant-only writes before fold | 7197 |
| constant-only writes after fold  | 7197 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 6573 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x736346b2de900fa0
   rcx = 0x1f08268d68e04ca1
   rdx = 0x0
   r12 = 0x31d37f35acaf3399
   r13 = 0x4
   rsp = 0x7fff001fef98
   rip = 0x1228f700cbf1a6aa
```

## CSE common sub-expressions

```
    t1 = (0x18 + v2803)
    t2 = (v2850 >> 0x24)
    t3 = (v2859 & v2848)
    t4 = zext<?>(v2876)
    t5 = (v2877 << 0x24)
    t6 = (v2885 | v2861)
    t7 = (v2903 ^ v2901)
    t8 = (v2905 * v2901)
    t9 = (v2916 >> 0x3c)
   t10 = (v2942 >> 0x28)
   t11 = zext<?>(v2953)
   t12 = (v2946 >> (zext<64>(extract<7:0>(v2918)) & 0x3f))
   t13 = (v2956 ^ v2912)
   t14 = (v2972 ^ v2970)
   t15 = (v2974 * v2970)
   t16 = (v2985 >> 0x3c)
   t17 = (v2994 >> 0x28)
   t18 = zext<?>(v3005)
   t19 = (v2998 >> (zext<64>(extract<7:0>(v2987)) & 0x3f))
   t20 = (v2963 * v2901)
   t21 = (v3008 ^ v2981)
   t22 = (v3019 * v2970)
   t23 = (v3015 ^ v3026)
   t24 = (v3041 ^ v3039)
   t25 = (v3043 * v3039)
   t26 = (v3054 >> 0x3c)
   t27 = (v3063 >> 0x28)
   t28 = zext<?>(v3082)
   t29 = (v3073 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t30 = (v3080 ^ v3030)
   t31 = (v3085 ^ v3050)
   t32 = (v3108 - v2892)
   t33 = (v2892 - v2899)
   t34 = (v3101 * v3039)
   t35 = (v3126 ^ v3037)
   t36 = (v3148 ^ v3130)
   t37 = (v3150 | v3092)
   t38 = concat(0x0, ((v3169 == 1) ? 0x1 : 0x0))
   t39 = (v3175 ^ v3173)
   t40 = (v3177 * v3173)
   t41 = (v3188 >> 0x3c)
   t42 = (v3197 >> 0x28)
   t43 = zext<?>(v3208)
   t44 = (v3201 >> (zext<64>(extract<7:0>(v3190)) & 0x3f))
   t45 = (v3211 ^ v3184)
   t46 = (v3218 * v3173)
   t47 = (v3225 ^ v3037)
   t48 = concat(0x0, ((v3244 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v3254)
   t50 = (v3110 * v3262)
   t51 = (v3340 + v3118)
   t52 = -(v3632)
   t53 = (v3655 - v2803)
   t54 = (v3736 + v3717)
   t55 = (v3978 * v3255)
   t56 = (v4010 + v4018)
   t57 = (v4211 ^ v4209)
   t58 = (v4213 * v4209)
   t59 = (v4224 >> 0x3c)
   t60 = (v4252 >> 0x1c)
   t61 = zext<?>(v4263)
   t62 = (v4256 >> (zext<64>(extract<7:0>(v4226)) & 0x3f))
   t63 = (v4266 ^ v4220)
   t64 = (v4273 * v4209)
   t65 = (v4286 ^ v4284)
   t66 = (v4288 * v4284)
   t67 = (v4299 >> 0x3c)
   t68 = (v4308 >> 0x1c)
   t69 = zext<?>(v4319)
   t70 = (v4312 >> (zext<64>(extract<7:0>(v4301)) & 0x3f))
   t71 = (v4322 ^ v4295)
   t72 = (v4329 * v4284)
   t73 = (v4336 ^ v4280)
   t74 = (v4347 ^ v4340)
   t75 = (v4358 ^ v4356)
   t76 = (v4360 * v4356)
   t77 = (v4371 >> 0x3c)
   t78 = (v4380 >> 0x1c)
   t79 = zext<?>(v4391)
   t80 = (v4384 >> (zext<64>(extract<7:0>(v4373)) & 0x3f))
   t81 = (v4394 ^ v4367)
   t82 = (v4401 * v4356)
   t83 = (v4408 ^ v4280)
   t84 = (v4419 ^ v4412)
   t85 = (v4421 | v4349)
   t86 = concat(extract<63:8>(v4349), ((v4482 == 1) ? 0x1 : 0x0))
   t87 = (v4488 ^ v4486)
   t88 = (v4490 * v4486)
   t89 = (v4501 >> 0x3c)
   t90 = (v4510 >> 0x1c)
   t91 = zext<?>(v4521)
   t92 = (v4514 >> (zext<64>(extract<7:0>(v4503)) & 0x3f))
   t93 = (v4524 ^ v4497)
   t94 = (v4531 * v4486)
   t95 = concat(extract<63:8>(v4349), 0x0)
   t96 = (v4538 ^ v4280)
   t97 = concat(0x0, ((v4564 == 1) ? 0x1 : 0x0))
   t98 = (v3826 ^ v4592)
   t99 = (v4594 * v4592)
  t100 = (v4605 >> 0x3c)
  t101 = (v4614 >> 0x1c)
  t102 = zext<?>(v4627)
  t103 = (v4620 >> (zext<64>(extract<7:0>(v4607)) & 0x3f))
  t104 = (v4630 ^ v4601)
  t105 = (v4637 * v4592)
  t106 = (v4644 ^ v4280)
  t107 = (v4671 + v4663)
  t108 = (v5597 ^ v5593)
  t109 = (v5599 * v5593)
  t110 = (v5610 >> 0x3c)
  t111 = (v5619 >> 0x28)
  t112 = zext<?>(v5630)
  t113 = (v5623 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
  t114 = (v5633 ^ v5606)
  t115 = (v5649 * v5593)
  t116 = (v5656 ^ v3037)
  t117 = (v5714 + v5706)
  t118 = (v5794 * v3655)
  t119 = (v5796 + v3717)
  t120 = (v6046 & 0xffffffffffffff00)
  t121 = (v6066 | v6048)
  t122 = (v6075 * v6068)
  t123 = (v6089 * v6091)
  t124 = (v6091 - v6081)
  t125 = (v6097 + v6118)
  t126 = (v6093 - v6105)
  t127 = (v6144 + v6118)
  t128 = (v6259 - v6261)
  t129 = (v6077 - v6044)
  t130 = (v6520 + v6048)
  t131 = (v6522 + v6532)
  t132 = (v6548 * v6522)
  t133 = (v6550 + v6542)
  t134 = (v6852 - v6854)
  t135 = (v6856 + v6864)
  t136 = (v6983 + v6975)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v2403)
  t201 = extract<55:48>(v2403)
  t202 = extract<47:40>(v2403)
  t203 = extract<39:32>(v2403)
  t204 = extract<31:24>(v2403)
  t205 = extract<23:16>(v2403)
  t206 = extract<15:8>(v2403)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = (v2861 - 0x18)
  t222 = (extract<31:0>(v2852) + zext<?>(v2870))
  t223 = extract<31:0>(v2918)
  t224 = extract<31:0>(v2987)
  t225 = extract<31:0>(v3056)
  t226 = extract<63:56>(v3037)
  t227 = extract<55:48>(v3037)
  t228 = extract<47:40>(v3037)
  t229 = extract<39:32>(v3037)
  t230 = extract<31:24>(v3037)
  t231 = extract<23:16>(v3037)
  t232 = extract<15:8>(v3037)
  t233 = extract<31:0>(v3190)
  t234 = (v3229 - v3236)
  t235 = (extract<31:0>(v3252) & extract<31:0>(v3171))
  t236 = extract<63:56>(v3255)
  t237 = extract<55:48>(v3255)
  t238 = extract<47:40>(v3255)
  t239 = extract<39:32>(v3255)
  t240 = extract<31:24>(v3254)
  t241 = extract<23:16>(v3254)
  t242 = extract<15:8>(v3254)
  t243 = extract<63:56>(v2803)
  t244 = extract<55:48>(v2803)
  t245 = extract<47:40>(v2803)
  t246 = extract<39:32>(v2803)
  t247 = extract<31:24>(v2803)
  t248 = extract<23:16>(v2803)
  t249 = extract<15:8>(v2803)
  t250 = extract<63:56>(v3634)
  t251 = extract<55:48>(v3634)
  t252 = extract<47:40>(v3634)
  t253 = extract<39:32>(v3634)
  t254 = extract<31:24>(v3634)
  t255 = extract<23:16>(v3634)
  t256 = extract<15:8>(v3634)
  t257 = extract<63:56>(v3655)
  t258 = extract<55:48>(v3655)
  t259 = extract<47:40>(v3655)
  t260 = extract<39:32>(v3655)
  t261 = extract<31:24>(v3655)
  t262 = extract<23:16>(v3655)
  t263 = extract<15:8>(v3655)
  t264 = extract<63:56>(v3668)
  t265 = extract<55:48>(v3668)
  t266 = extract<47:40>(v3668)
  t267 = extract<39:32>(v3668)
  t268 = extract<31:24>(v3668)
  t269 = extract<23:16>(v3668)
  t270 = extract<15:8>(v3668)
  t271 = extract<63:56>(v3717)
  t272 = extract<55:48>(v3717)
  t273 = extract<47:40>(v3717)
  t274 = extract<39:32>(v3717)
  t275 = extract<31:24>(v3717)
  t276 = extract<23:16>(v3717)
  t277 = extract<15:8>(v3717)
  t278 = extract<63:56>(v3738)
  t279 = extract<55:48>(v3738)
  t280 = extract<47:40>(v3738)
  t281 = extract<39:32>(v3738)
  t282 = extract<31:24>(v3738)
  t283 = extract<23:16>(v3738)
  t284 = extract<15:8>(v3738)
  t285 = extract<63:56>(v3800)
  t286 = extract<55:48>(v3800)
  t287 = extract<47:40>(v3800)
  t288 = extract<39:32>(v3800)
  t289 = extract<31:24>(v3800)
  t290 = extract<23:16>(v3800)
  t291 = extract<15:8>(v3800)
  t292 = extract<63:56>(v3843)
  t293 = extract<55:48>(v3843)
  t294 = extract<47:40>(v3843)
  t295 = extract<39:32>(v3843)
  t296 = extract<31:24>(v3843)
  t297 = extract<23:16>(v3843)
  t298 = extract<15:8>(v3843)
  t299 = extract<63:56>(v3882)
  t300 = extract<55:48>(v3882)
  t301 = extract<47:40>(v3882)
  t302 = extract<39:32>(v3882)
  t303 = extract<31:24>(v3882)
  t304 = extract<23:16>(v3882)
  t305 = extract<15:8>(v3882)
  t306 = extract<31:0>(v4226)
  t307 = extract<31:0>(v4301)
  t308 = extract<31:0>(v4373)
  t309 = extract<31:0>(v4503)
  t310 = (v4549 - v4556)
  t311 = extract<31:0>(v4607)
  t312 = extract<31:0>(v5612)
  t313 = extract<63:56>(v5660)
  t314 = extract<55:48>(v5660)
  t315 = extract<47:40>(v5660)
  t316 = extract<39:32>(v5660)
  t317 = extract<31:24>(v5660)
  t318 = extract<23:16>(v5660)
  t319 = extract<15:8>(v5660)
  t320 = extract<63:56>(v5966)
  t321 = extract<55:48>(v5966)
  t322 = extract<47:40>(v5966)
  t323 = extract<39:32>(v5966)
  t324 = extract<31:24>(v5966)
  t325 = extract<23:16>(v5966)
  t326 = extract<15:8>(v5966)
  t327 = extract<63:56>(v6048)
  t328 = extract<55:48>(v6048)
  t329 = extract<47:40>(v6048)
  t330 = extract<39:32>(v6048)
  t331 = extract<31:24>(v6048)
  t332 = extract<23:16>(v6048)
  t333 = extract<15:8>(v6048)
  t334 = extract<63:56>(v6614)
  t335 = extract<55:48>(v6614)
  t336 = extract<47:40>(v6614)
  t337 = extract<39:32>(v6614)
  t338 = extract<31:24>(v6614)
  t339 = extract<23:16>(v6614)
  t340 = extract<15:8>(v6614)
  t341 = extract<63:56>(v7194)
  t342 = extract<55:48>(v7194)
  t343 = extract<47:40>(v7194)
  t344 = extract<39:32>(v7194)
  t345 = extract<31:24>(v7194)
  t346 = extract<23:16>(v7194)
  t347 = extract<15:8>(v7194)
  t348 = extract<63:56>(v7170)
  t349 = extract<55:48>(v7170)
  t350 = extract<47:40>(v7170)
  t351 = extract<39:32>(v7170)
  t352 = extract<31:24>(v7170)
  t353 = extract<23:16>(v7170)
  t354 = extract<15:8>(v7170)
  t355 = extract<63:56>(v7192)
  t356 = extract<55:48>(v7192)
  t357 = extract<47:40>(v7192)
  t358 = extract<39:32>(v7192)
  t359 = extract<31:24>(v7192)
  t360 = extract<23:16>(v7192)
  t361 = extract<15:8>(v7192)
  t362 = extract<63:56>(v7178)
  t363 = extract<55:48>(v7178)
  t364 = extract<47:40>(v7178)
  t365 = extract<39:32>(v7178)
  t366 = extract<31:24>(v7178)
  t367 = extract<23:16>(v7178)
  t368 = extract<15:8>(v7178)
  t369 = extract<63:56>(v7210)
  t370 = extract<55:48>(v7210)
  t371 = extract<47:40>(v7210)
  t372 = extract<39:32>(v7210)
  t373 = extract<31:24>(v7210)
  t374 = extract<23:16>(v7210)
  t375 = extract<15:8>(v7210)
  t376 = extract<63:56>(v7208)
  t377 = extract<55:48>(v7208)
  t378 = extract<47:40>(v7208)
  t379 = extract<39:32>(v7208)
  t380 = extract<31:24>(v7208)
  t381 = extract<23:16>(v7208)
  t382 = extract<15:8>(v7208)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401feaa7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fc9441: mov rbp, rsp
    rbp = v2770;

    // 0x140fc944f: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x140fc9457: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140fc9479: lea rax, [r14 + 0x18]
    rax = t1;

    // 0x140fc947d: mov rdi, r14
    rdi = v2803;

    // 0x140fc9480: shr rdi, 0x24
    rdi = t2;

    // 0x140fc948e: and rcx, rax
    rcx = t3;

    // 0x140fc9495: adc edi, 0
    rdi = t4;

    // 0x140fc9498: shl rdi, 0x24
    rdi = t5;

    // 0x140fc949c: or rdi, rcx
    rdi = t6;

    // 0x140fc94b0: mov r8, r14
    r8 = v2803;

    // 0x140fc94b3: xor r8, rsi
    r8 = t7;

    // 0x140fc94b6: imul r8, rsi
    r8 = t8;

    // 0x140fc94ba: mov rax, r8
    rax = v2912;

    // 0x140fc94bd: shr rax, 0x3c
    rax = t9;

    // 0x140fc94c9: mov rdx, r8
    rdx = v2912;

    // 0x140fc94ce: shr rdx, cl
    rdx = t10;

    // 0x140fc94d1: mov ecx, eax
    rcx = t11;

    // 0x140fc94d3: shr rdx, cl
    rdx = t12;

    // 0x140fc94d6: xor rdx, r8
    rdx = t13;

    // 0x140fc94e3: mov r9, r14
    r9 = v2803;

    // 0x140fc94e6: xor r9, r8
    r9 = t14;

    // 0x140fc94e9: imul r9, r8
    r9 = t15;

    // 0x140fc94ed: mov rax, r9
    rax = v2981;

    // 0x140fc94f0: shr rax, 0x3c
    rax = t16;

    // 0x140fc94f4: mov r11, r9
    r11 = v2981;

    // 0x140fc94f9: shr r11, cl
    r11 = t17;

    // 0x140fc94fc: mov ecx, eax
    rcx = t18;

    // 0x140fc94fe: shr r11, cl
    r11 = t19;

    // 0x140fc9501: imul rdx, rsi
    rdx = t20;

    // 0x140fc9505: xor r11, r9
    r11 = t21;

    // 0x140fc9508: imul r11, r8
    r11 = t22;

    // 0x140fc950c: xor rdx, r11
    rdx = t23;

    // 0x140fc950f: mov r13, r11
    r13 = v3026;

    // 0x140fc951c: mov r8, r14
    r8 = v2803;

    // 0x140fc951f: xor r8, r10
    r8 = t24;

    // 0x140fc9522: imul r8, r10
    r8 = t25;

    // 0x140fc9526: mov rax, r8
    rax = v3050;

    // 0x140fc9529: shr rax, 0x3c
    rax = t26;

    // 0x140fc952d: mov r9, r8
    r9 = v3050;

    // 0x140fc9537: shr r9, cl
    r9 = t27;

    // 0x140fc9544: mov ecx, eax
    rcx = t28;

    // 0x140fc9546: shr r9, cl
    r9 = t29;

    // 0x140fc9549: xor rbx, rdx
    rbx = t30;

    // 0x140fc9553: xor r9, r8
    r9 = t31;

    // 0x140fc9556: mov r11, r15
    r11 = v3099;

    // 0x140fc9559: sub r11, rdi
    r11 = t32;

    // 0x140fc955c: sub rdi, r12
    rdi = t33;

    // 0x140fc955f: imul r9, r10
    r9 = t34;

    // 0x140fc9563: xor r9, r13
    r9 = t35;

    // 0x140fc9574: xor rax, r9
    rax = t36;

    // 0x140fc9579: or rax, rbx
    rax = t37;

    // 0x140fc957c: sete dl
    rdx = t38;

    // 0x140fc9589: mov r8, r14
    r8 = v2803;

    // 0x140fc958c: xor r8, r10
    r8 = t39;

    // 0x140fc958f: imul r8, r10
    r8 = t40;

    // 0x140fc9593: mov rax, r8
    rax = v3184;

    // 0x140fc9596: shr rax, 0x3c
    rax = t41;

    // 0x140fc959a: mov r9, r8
    r9 = v3184;

    // 0x140fc959f: shr r9, cl
    r9 = t42;

    // 0x140fc95a2: mov ecx, eax
    rcx = t43;

    // 0x140fc95a4: shr r9, cl
    r9 = t44;

    // 0x140fc95a7: xor r9, r8
    r9 = t45;

    // 0x140fc95aa: imul r9, r10
    r9 = t46;

    // 0x140fc95ae: xor r9, r13
    r9 = t47;

    // 0x140fc95be: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x140fc95c2: mov rcx, qword ptr [rax + 0xf0]
    rcx = v2406;

    // 0x140fc95ce: sete al
    rax = t48;

    // 0x140fc95d1: and eax, edx
    rax = t49;

    // 0x140fc95d3: mov rbx, rax
    rbx = v3255;

    // 0x140fc95e4: mov r8, rcx
    r8 = v3248;

    // 0x140fc95e7: mov r9, rcx
    r9 = v3248;

    // 0x140fc95ea: xor r8, rdx
    r8 = v3275;

    // 0x140fc95f1: mov rsi, r8
    rsi = v3288;

    // 0x140fc95f8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2805;

    // 0x140fc9603: mov r13, r8
    r13 = v3288;

    // 0x140fc9610: imul r11, rbx
    r11 = t50;

    // 0x140fc9614: add r11, rdi
    r11 = t51;

    // 0x140fc9628: mov rdi, r9
    rdi = v3279;

    // 0x140fc962b: xor rdi, rdx
    rdi = v3363;

    // 0x140fc9632: mov rsi, rdi
    rsi = v3374;

    // 0x140fc9639: mov r8, rdi
    r8 = v3374;

    // 0x140fc9667: mov r8, r9
    r8 = v3279;

    // 0x140fc966a: mov rbx, r9
    rbx = v3279;

    // 0x140fc9674: xor r8, rdx
    r8 = v3434;

    // 0x140fc967b: mov rsi, r8
    rsi = v3458;

    // 0x140fc9682: mov r9, r8
    r9 = v3458;

    // 0x140fc96bd: mov r8, rbx
    r8 = v3438;

    // 0x140fc96c0: xor r8, rdi
    r8 = v3538;

    // 0x140fc96c7: mov rsi, r8
    rsi = v3549;

    // 0x140fc96ce: mov r9, r8
    r9 = v3549;

    // 0x140fc9703: mov rdx, r14
    rdx = v2803;

    // 0x140fc9706: neg rdx
    rdx = t52;

    // 0x140fc9710: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2673;

    // 0x140fc9714: mov rdi, qword ptr [rsi + 8]
    rdi = v2048;

    // 0x140fc971c: sub rdi, r14
    rdi = t53;

    // 0x140fc9723: mov r9, rcx
    r9 = v3614;

    // 0x140fc9726: mov r8, rcx
    r8 = v3614;

    // 0x140fc973b: sub rdx, r9
    rdx = v3634;

    // 0x140fc9742: mov rcx, qword ptr [rsi + 0x150]
    rcx = v2403;

    // 0x140fc9749: add rcx, rdx
    rcx = t54;

    // 0x140fc975a: mov rdx, r10
    rdx = v3301;

    // 0x140fc9770: mov rbx, rdx
    rbx = v3759;

    // 0x140fc9773: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x140fc977d: mov rcx, qword ptr [rsi + 0x30]
    rcx = v2050;

    // 0x140fc9790: mov r14, qword ptr [rsi + 0x50]
    r14 = v2054;

    // 0x140fc9794: mov rdx, qword ptr [rsi + 0xa8]
    rdx = v2315;

    // 0x140fc979b: mov rdi, qword ptr [rsi + 0xc0]
    rdi = v2390;

    // 0x140fc97a9: mov rcx, qword ptr [rsi + 0xe8]
    rcx = v2051;

    // 0x140fc97d0: mov rcx, qword ptr [rsi + 0x170]
    rcx = v2049;

    // 0x140fc97ed: mov rsi, rdx
    rsi = v3828;

    // 0x140fc9813: mov r11, rsi
    r11 = v3910;

    // 0x140fc982e: mov r12, r10
    r12 = v3908;

    // 0x140fc9834: sub rdx, rcx
    rdx = v3992;

    // 0x140fc9844: imul rsi, qword ptr [rbp - 0x28]
    rsi = t55;

    // 0x140fc9849: add r10, rsi
    r10 = t56;

    // 0x140fc984f: add r9, rcx
    r9 = v4030;

    // 0x140fc9852: mov r11, qword ptr [rbp - 0x10]
    r11 = v2835;

    // 0x140fc985a: add r9, r10
    r9 = v4038;

    // 0x140fc989b: add rdx, rsi
    rdx = v4106;

    // 0x140fc98ac: mov r11, qword ptr [rbp - 0x88]
    r11 = v3279;

    // 0x140fc98b3: xor r11, rdx
    r11 = v4137;

    // 0x140fc98ba: mov rsi, r11
    rsi = v4148;

    // 0x140fc98c1: mov r15, r11
    r15 = v4148;

    // 0x140fc98cb: shr r15, cl
    r15 = v4165;

    // 0x140fc98ef: mov r15, r14
    r15 = v3826;

    // 0x140fc98f2: xor r15, r11
    r15 = t57;

    // 0x140fc98f5: imul r15, r11
    r15 = t58;

    // 0x140fc98f9: mov rsi, r15
    rsi = v4220;

    // 0x140fc98fc: shr rsi, 0x3c
    rsi = t59;

    // 0x140fc9902: mov r10, rbx
    r10 = v3785;

    // 0x140fc990b: mov rdx, r15
    rdx = v4220;

    // 0x140fc9910: shr rdx, cl
    rdx = t60;

    // 0x140fc9913: mov ecx, esi
    rcx = t61;

    // 0x140fc9915: shr rdx, cl
    rdx = t62;

    // 0x140fc9918: xor rdx, r15
    rdx = t63;

    // 0x140fc991b: imul rdx, r11
    rdx = t64;

    // 0x140fc9929: mov r15, r14
    r15 = v3826;

    // 0x140fc992c: xor r15, r11
    r15 = t65;

    // 0x140fc992f: imul r15, r11
    r15 = t66;

    // 0x140fc9933: mov rsi, r15
    rsi = v4295;

    // 0x140fc9936: shr rsi, 0x3c
    rsi = t67;

    // 0x140fc993a: mov r13, r15
    r13 = v4295;

    // 0x140fc993f: shr r13, cl
    r13 = t68;

    // 0x140fc9942: mov ecx, esi
    rcx = t69;

    // 0x140fc9944: shr r13, cl
    r13 = t70;

    // 0x140fc9947: xor r13, r15
    r13 = t71;

    // 0x140fc994a: imul r13, r11
    r13 = t72;

    // 0x140fc994e: xor r13, rdx
    r13 = t73;

    // 0x140fc995b: xor r15, r13
    r15 = t74;

    // 0x140fc9968: mov rsi, r14
    rsi = v3826;

    // 0x140fc996b: xor rsi, r11
    rsi = t75;

    // 0x140fc996e: imul rsi, r11
    rsi = t76;

    // 0x140fc9972: mov rax, rsi
    rax = v4367;

    // 0x140fc9975: shr rax, 0x3c
    rax = t77;

    // 0x140fc9979: mov r13, rsi
    r13 = v4367;

    // 0x140fc997e: shr r13, cl
    r13 = t78;

    // 0x140fc9981: mov ecx, eax
    rcx = t79;

    // 0x140fc9983: shr r13, cl
    r13 = t80;

    // 0x140fc9986: xor r13, rsi
    r13 = t81;

    // 0x140fc9989: imul r13, r11
    r13 = t82;

    // 0x140fc998d: xor r13, rdx
    r13 = t83;

    // 0x140fc999a: xor rax, r13
    rax = t84;

    // 0x140fc99bc: sub r10, rdi
    r10 = v4463;

    // 0x140fc99c3: or rax, r15
    rax = t85;

    // 0x140fc99c6: sete r15b
    r15 = t86;

    // 0x140fc99d4: mov rsi, r14
    rsi = v3826;

    // 0x140fc99d7: xor rsi, rax
    rsi = t87;

    // 0x140fc99da: imul rsi, rax
    rsi = t88;

    // 0x140fc99de: mov r11, rsi
    r11 = v4497;

    // 0x140fc99e1: shr r11, 0x3c
    r11 = t89;

    // 0x140fc99e5: mov r13, rsi
    r13 = v4497;

    // 0x140fc99ea: shr r13, cl
    r13 = t90;

    // 0x140fc99ed: mov ecx, r11d
    rcx = t91;

    // 0x140fc99f0: shr r13, cl
    r13 = t92;

    // 0x140fc99f3: xor r13, rsi
    r13 = t93;

    // 0x140fc99f6: imul r13, rax
    r13 = t94;

    // 0x140fc99fa: and r15b, r12b
    r15 = t95;

    // 0x140fc99fd: xor r13, rdx
    r13 = t96;

    // 0x140fc9a12: sete cl
    rcx = t97;

    // 0x140fc9a1b: mov r12, rcx
    r12 = v4572;

    // 0x140fc9a2f: xor r14, rax
    r14 = t98;

    // 0x140fc9a32: imul r14, rax
    r14 = t99;

    // 0x140fc9a36: mov rsi, r14
    rsi = v4601;

    // 0x140fc9a39: shr rsi, 0x3c
    rsi = t100;

    // 0x140fc9a3d: mov r11, r14
    r11 = v4601;

    // 0x140fc9a45: shr r11, cl
    r11 = t101;

    // 0x140fc9a48: mov ecx, esi
    rcx = t102;

    // 0x140fc9a4a: shr r11, cl
    r11 = t103;

    // 0x140fc9a4d: xor r11, r14
    r11 = t104;

    // 0x140fc9a50: imul r11, rax
    r11 = t105;

    // 0x140fc9a54: xor r11, rdx
    r11 = t106;

    // 0x140fc9a57: add r10, rdi
    r10 = v4428;

    // 0x140fc9a5a: sub r11, r10
    r11 = v4648;

    // 0x140fc9a67: add r14, r11
    r14 = t107;

    // 0x140fc9a7b: mov rdi, rax
    rdi = v4681;

    // 0x140fc9a7e: mov r11, rax
    r11 = v4681;

    // 0x140fc9a81: xor rdi, rdx
    rdi = v4683;

    // 0x140fc9a88: mov rsi, rdi
    rsi = v4696;

    // 0x140fc9a8f: mov rax, rdi
    rax = v4696;

    // 0x140fc9aad: mov rbx, r11
    rbx = v4687;

    // 0x140fc9ab0: mov rdi, r11
    rdi = v4687;

    // 0x140fc9ab3: xor rdi, rdx
    rdi = v4740;

    // 0x140fc9aba: mov rsi, rdi
    rsi = v4753;

    // 0x140fc9ac1: mov r11, rdi
    r11 = v4753;

    // 0x140fc9af0: mov r11, rbx
    r11 = v4742;

    // 0x140fc9af3: xor r11, rdi
    r11 = v4813;

    // 0x140fc9afa: mov rsi, r11
    rsi = v4824;

    // 0x140fc9b01: mov r15, r11
    r15 = v4824;

    // 0x140fc9b3a: mov r11, rbx
    r11 = v4742;

    // 0x140fc9b3d: mov r12, rbx
    r12 = v4742;

    // 0x140fc9b47: xor r11, rdi
    r11 = v4897;

    // 0x140fc9b4e: mov rsi, r11
    rsi = v4921;

    // 0x140fc9b55: mov r15, r11
    r15 = v4921;

    // 0x140fc9b74: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4118;

    // 0x140fc9b9c: mov r8, rsi
    r8 = v5017;

    // 0x140fc9ba9: mov r9, r12
    r9 = v4901;

    // 0x140fc9bac: xor r9, rdi
    r9 = v5021;

    // 0x140fc9bb3: mov rsi, r9
    rsi = v5032;

    // 0x140fc9bba: mov r11, r9
    r11 = v5032;

    // 0x140fc9bcd: mov r12, r8
    r12 = v5067;

    // 0x140fc9be5: add r14, r10
    r14 = v4655;

    // 0x140fc9be8: mov r8, r11
    r8 = v5098;

    // 0x140fc9beb: sub r8, r14
    r8 = v5124;

    // 0x140fc9bf8: mov r15, qword ptr [rbp - 0x98]
    r15 = v3813;

    // 0x140fc9bff: mov rdi, r15
    rdi = v5136;

    // 0x140fc9c09: mov rsi, rdi
    rsi = v5147;

    // 0x140fc9c10: mov rax, rdi
    rax = v5147;

    // 0x140fc9c1d: shr rax, cl
    rax = v5166;

    // 0x140fc9c37: mov r10, r15
    r10 = v5136;

    // 0x140fc9c41: mov rsi, r10
    rsi = v5203;

    // 0x140fc9c48: mov r8, r10
    r8 = v5203;

    // 0x140fc9c52: shr r8, cl
    r8 = v5220;

    // 0x140fc9c70: mov rdi, r15
    rdi = v5136;

    // 0x140fc9c7a: mov rsi, rdi
    rsi = v5276;

    // 0x140fc9c81: mov r9, rdi
    r9 = v5276;

    // 0x140fc9cb6: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2805;

    // 0x140fc9cba: mov r12, qword ptr [rbp - 0x10]
    r12 = v2835;

    // 0x140fc9ccf: sub r10, r8
    r10 = v5362;

    // 0x140fc9cef: mov r9, r15
    r9 = v5136;

    // 0x140fc9cf2: mov r13, r15
    r13 = v5136;

    // 0x140fc9cfc: mov rsi, r9
    rsi = v5411;

    // 0x140fc9d03: mov r15, r9
    r15 = v5411;

    // 0x140fc9d39: mov r15, r13
    r15 = v5402;

    // 0x140fc9d43: mov rsi, r15
    rsi = v5499;

    // 0x140fc9d4a: mov r13, r15
    r13 = v5499;

    // 0x140fc9d67: sub r13, r14
    r13 = v5552;

    // 0x140fc9d6a: sub r13, r11
    r13 = v5559;

    // 0x140fc9d6d: sub r13, r10
    r13 = v5567;

    // 0x140fc9d87: mov r13, qword ptr [rbp - 0xa0]
    r13 = v2803;

    // 0x140fc9d8e: mov rsi, r13
    rsi = v5595;

    // 0x140fc9d91: xor rsi, rdi
    rsi = t108;

    // 0x140fc9d94: imul rsi, rdi
    rsi = t109;

    // 0x140fc9d98: mov r15, rsi
    r15 = v5606;

    // 0x140fc9d9b: shr r15, 0x3c
    r15 = t110;

    // 0x140fc9d9f: mov r9, rsi
    r9 = v5606;

    // 0x140fc9da4: shr r9, cl
    r9 = t111;

    // 0x140fc9da7: mov ecx, r15d
    rcx = t112;

    // 0x140fc9daa: shr r9, cl
    r9 = t113;

    // 0x140fc9dad: mov r15, qword ptr [rbp - 0x28]
    r15 = v3255;

    // 0x140fc9db4: xor r9, rsi
    r9 = t114;

    // 0x140fc9db7: imul r9, rdi
    r9 = t115;

    // 0x140fc9dbb: xor r9, qword ptr [rbp - 0x68]
    r9 = t116;

    // 0x140fc9dc3: sub r9, r14
    r9 = v5660;

    // 0x140fc9dc6: sub r9, r11
    r9 = v5678;

    // 0x140fc9dcd: sub r9, r10
    r9 = v5686;

    // 0x140fc9dd0: sub r9, rax
    r9 = v5698;

    // 0x140fc9ddd: add rsi, r9
    rsi = t117;

    // 0x140fc9de0: add r8, qword ptr [rbp - 0xb0]
    r8 = v3787;

    // 0x140fc9de7: add r8, r10
    r8 = v5724;

    // 0x140fc9dea: add r8, rax
    r8 = v5732;

    // 0x140fc9e02: add rax, rsi
    rax = v5750;

    // 0x140fc9e05: mov r11, rax
    r11 = v5773;

    // 0x140fc9e16: imul rax, qword ptr [rbp - 0x50]
    rax = t118;

    // 0x140fc9e1b: add rax, qword ptr [rbp - 0x48]
    rax = t119;

    // 0x140fc9e1f: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4445;

    // 0x140fc9e2a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3702;

    // 0x140fc9e31: mov r9, qword ptr [rbp - 0x60]
    r9 = v3668;

    // 0x140fc9e35: sub r9, rsi
    r9 = v5816;

    // 0x140fc9e38: sub r9, rax
    r9 = v5818;

    // 0x140fc9e3b: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3738;

    // 0x140fc9e3f: sub rdi, rax
    rdi = v5834;

    // 0x140fc9e42: mov rcx, rsi
    rcx = v5814;

    // 0x140fc9e45: add rcx, r13
    rcx = v5595;

    // 0x140fc9e48: add rcx, rax
    rcx = v5846;

    // 0x140fc9e4b: mov r10, rcx
    r10 = v5854;

    // 0x140fc9e4e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5067;

    // 0x140fc9e52: mov r14, rbx
    r14 = v5864;

    // 0x140fc9e55: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4572;

    // 0x140fc9e5c: or r14, rsi
    r14 = v5868;

    // 0x140fc9e63: mov rcx, r9
    rcx = v5826;

    // 0x140fc9e66: mov rax, r9
    rax = v5826;

    // 0x140fc9e6d: sub rdi, rax
    rdi = v5836;

    // 0x140fc9e70: sub rcx, rax
    rcx = v5888;

    // 0x140fc9e73: add r10, rax
    r10 = v5862;

    // 0x140fc9e76: mov rax, rdi
    rax = v5896;

    // 0x140fc9e79: mov rdi, qword ptr [rbp - 0x38]
    rdi = v5372;

    // 0x140fc9e81: sub rcx, rax
    rcx = v5904;

    // 0x140fc9e84: add r10, rax
    r10 = v5912;

    // 0x140fc9e87: or r15, rdx
    r15 = v5534;

    // 0x140fc9e92: add r10, rcx
    r10 = v5936;

    // 0x140fc9e95: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x140fc9eaa: mov rax, qword ptr [rbp - 0x18]
    rax = v2805;

    // 0x140fc9ec6: mov r9, r13
    r9 = v5595;

    // 0x140fc9ec9: mov r10, r13
    r10 = v5595;

    // 0x140fc9ecc: and r10, 0xffffffffffffff00
    r10 = t120;

    // 0x140fc9eda: or rax, r10
    rax = t121;

    // 0x140fc9ee7: imul r13, rax
    r13 = t122;

    // 0x140fc9ef9: mov r14, qword ptr [rbp - 0x78]
    r14 = v3843;

    // 0x140fc9efd: imul r15, r14
    r15 = t123;

    // 0x140fc9f01: sub r14, rcx
    r14 = t124;

    // 0x140fc9f04: mov r10, rcx
    r10 = v6081;

    // 0x140fc9f15: add r14, rax
    r14 = t125;

    // 0x140fc9f18: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3614;

    // 0x140fc9f1f: mov r12, rcx
    r12 = v6128;

    // 0x140fc9f26: sub r15, r10
    r15 = t126;

    // 0x140fc9f29: sub r15, r12
    r15 = v6136;

    // 0x140fc9f2c: add r15, rax
    r15 = t127;

    // 0x140fc9f39: mov rax, rcx
    rax = v6128;

    // 0x140fc9f4a: add rcx, r10
    rcx = v6168;

    // 0x140fc9f55: sub r10, rcx
    r10 = v6164;

    // 0x140fc9f62: add rcx, r10
    rcx = v6201;

    // 0x140fc9f6d: sub r10, rcx
    r10 = v6193;

    // 0x140fc9f7a: add rcx, r10
    rcx = v6234;

    // 0x140fc9f85: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3800;

    // 0x140fc9f89: mov rbx, qword ptr [rbp - 0x98]
    rbx = v3813;

    // 0x140fc9f90: sub rsi, rbx
    rsi = t128;

    // 0x140fc9f93: sub r13, r9
    r13 = t129;

    // 0x140fc9f9e: mov r9, r8
    r9 = v5808;

    // 0x140fc9fa1: or r9, rax
    r9 = v6162;

    // 0x140fc9fa4: or r9, qword ptr [rbp - 0x10]
    r9 = v5870;

    // 0x140fc9fa8: or rdx, rdi
    rdx = v5922;

    // 0x140fc9fab: sub r10, rcx
    r10 = v6226;

    // 0x140fc9fb8: add rax, r10
    rax = v6318;

    // 0x140fc9fc3: mov r11, rdx
    r11 = v6303;

    // 0x140fc9fc6: or r11, qword ptr [rbp - 0x28]
    r11 = v5642;

    // 0x140fc9fca: mov rcx, r9
    rcx = v6296;

    // 0x140fc9fcd: or rcx, r11
    rcx = v6345;

    // 0x140fc9fd4: add rcx, rbx
    rcx = v6261;

    // 0x140fc9fd7: mov rax, qword ptr [rbp - 0x20]
    rax = v2673;

    // 0x140fc9fe9: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4742;

    // 0x140fc9ff0: mov rdx, rdi
    rdx = v6388;

    // 0x140fc9ff3: xor rdx, r8
    rdx = v6386;

    // 0x140fc9ffa: mov rax, rdx
    rax = v6399;

    // 0x140fca001: mov rsi, rdx
    rsi = v6399;

    // 0x140fca021: xor rdi, rax
    rdi = v6445;

    // 0x140fca028: mov rdx, rdi
    rdx = v6454;

    // 0x140fca02f: mov rsi, rdi
    rsi = v6454;

    // 0x140fca04b: add rax, qword ptr [rbp - 0x50]
    rax = t130;

    // 0x140fca04f: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3634;

    // 0x140fca056: sub rdx, r13
    rdx = v6530;

    // 0x140fca059: lea rcx, [rax + rdx]
    rcx = t131;

    // 0x140fca05d: mov rsi, rdx
    rsi = v6532;

    // 0x140fca072: imul rdx, rax
    rdx = t132;

    // 0x140fca076: add rdx, rsi
    rdx = t133;

    // 0x140fca079: sub rdx, rcx
    rdx = v6554;

    // 0x140fca07c: add rcx, r13
    rcx = v6279;

    // 0x140fca07f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5067;

    // 0x140fca087: add rcx, rdx
    rcx = v6580;

    // 0x140fca08a: mov rax, qword ptr [rbp - 0xa0]
    rax = v2803;

    // 0x140fca091: add rax, rcx
    rax = v6592;

    // 0x140fca09b: add rcx, rax
    rcx = v6594;

    // 0x140fca09e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2673;

    // 0x140fca0a9: mov rax, qword ptr [rbp - 0x10]
    rax = v5870;

    // 0x140fca0ad: or rax, r11
    rax = v6345;

    // 0x140fca0b0: sub r14, r12
    r14 = v6120;

    // 0x140fca0b3: sub r14, r15
    r14 = v6644;

    // 0x140fca0ba: add r12, qword ptr [rbp - 0x70]
    r12 = v6081;

    // 0x140fca0be: add r12, r15
    r12 = v6664;

    // 0x140fca0ce: add rax, r14
    rax = v6682;

    // 0x140fca0d8: mov r12, rdx
    r12 = v6622;

    // 0x140fca0ec: mov rax, rsi
    rax = v6578;

    // 0x140fca0f3: mov rdi, qword ptr [rbp - 0x88]
    rdi = v3279;

    // 0x140fca10c: add rdx, rdi
    rdx = v6727;

    // 0x140fca12b: add rdi, rsi
    rdi = v6749;

    // 0x140fca132: add rdi, rdx
    rdi = v6739;

    // 0x140fca147: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3856;

    // 0x140fca156: add rax, rdx
    rax = v6792;

    // 0x140fca16b: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3869;

    // 0x140fca17a: add rax, rdx
    rax = v6823;

    // 0x140fca185: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3882;

    // 0x140fca18c: mov rdi, qword ptr [rbp - 0x58]
    rdi = v6011;

    // 0x140fca190: sub rdx, rdi
    rdx = t134;

    // 0x140fca19d: add rdx, rax
    rdx = t135;

    // 0x140fca1a4: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3895;

    // 0x140fca1ab: sub rsi, r9
    rsi = v6878;

    // 0x140fca1b9: sub rdx, rsi
    rdx = v6866;

    // 0x140fca1bc: sub rdx, r9
    rdx = v6908;

    // 0x140fca1c4: add r9, rdi
    r9 = v6854;

    // 0x140fca1c7: add r9, rsi
    r9 = v6928;

    // 0x140fca1d7: add rax, rdx
    rax = v6946;

    // 0x140fca1e2: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5660;

    // 0x140fca1e6: sub rdx, rcx
    rdx = v6973;

    // 0x140fca1f3: add rax, rdx
    rax = t136;

    // 0x140fca1f6: add rcx, qword ptr [rbp - 0xb0]
    rcx = v3787;

    // 0x140fca20a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5642;

    // 0x140fca212: add rdx, rax
    rdx = v7003;

    // 0x140fca22f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6328;

    // 0x140fca233: sub r10, rdx
    r10 = v6310;

    // 0x140fca240: add rcx, r10
    rcx = v7052;

    // 0x140fca247: add rax, qword ptr [rbp - 0xe0]
    rax = v3830;

    // 0x140fca24e: add rax, qword ptr [rbp - 0x18]
    rax = v7066;

    // 0x140fca252: add rax, qword ptr [rbp - 0x78]
    rax = v7074;

    // 0x140fca256: add rax, qword ptr [rbp - 0x48]
    rax = v7082;

    // 0x140fca25a: add rax, rdx
    rax = v7090;

    // 0x140fca25d: add rax, rcx
    rax = v7098;

    // 0x140fca278: pop rbp
    rbp = v2057;

    // 0x140472e31: mov rsp, r12
    rsp = v6709;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5966;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6365;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6614;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6690;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6771;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v6802;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v6833;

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
    rdx = v6954;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14015feb3: mov r14, r8
    r14 = v7164;

    // 0x14015feb6: mov rsi, rdx
    rsi = v7214;

    // 0x14015feb9: mov rdi, rcx
    rdi = v7158;

    // 0x14015fec6: mov r12, r8
    r12 = v7164;

    // 0x14015fecd: mov rdx, r12
    rdx = v7338;

    // 0x14015fed4: mov rcx, r12
    rcx = v7338;

    // 0x14015fef4: mov rbx, r9
    rbx = v7188;

    // 0x14015fefe: xor r12, r14
    r12 = 0x31d37f35acaf3399;

    // 0x14015ff09: lea rax, [rcx + rsi]
    rax = v7330;

    // 0x14015ff3f: add r13, rsi
    r13 = v7330;

    // 0x14015ff45: imul rdx, r13
    rdx = 0x0;

    // 0x14015ff64: xor rcx, rax
    rcx = 0x1f08268d68e04ca1;

    // 0x14015ff71: imul rax, r12
    rax = 0x736346b2de900fa0;

    // 0x14015ff7c: sub r8, rax
    r8 = 0x1228f700cbf18f7e;

    // 0x14015ff7f: call r8
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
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
    *(uint8_t*)0x7fff001fee97 = t151;
    *(uint8_t*)0x7fff001fee96 = t152;
    *(uint8_t*)0x7fff001fee95 = t153;
    *(uint8_t*)0x7fff001fee94 = t154;
    *(uint8_t*)0x7fff001fee93 = t155;
    *(uint8_t*)0x7fff001fee92 = t156;
    *(uint8_t*)0x7fff001fee91 = t157;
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
    *(uint8_t*)0x7fff001feecf = t158;
    *(uint8_t*)0x7fff001feece = t159;
    *(uint8_t*)0x7fff001feecd = t160;
    *(uint8_t*)0x7fff001feecc = t161;
    *(uint8_t*)0x7fff001feecb = t162;
    *(uint8_t*)0x7fff001feeca = t163;
    *(uint8_t*)0x7fff001feec9 = t164;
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
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001fef2f = t172;
    *(uint8_t*)0x7fff001fef2e = t173;
    *(uint8_t*)0x7fff001fef2d = t174;
    *(uint8_t*)0x7fff001fef2c = t175;
    *(uint8_t*)0x7fff001fef2b = t176;
    *(uint8_t*)0x7fff001fef2a = t177;
    *(uint8_t*)0x7fff001fef29 = t178;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t207;
    *(uint8_t*)0x7fff001fef9e = t208;
    *(uint8_t*)0x7fff001fef9d = t209;
    *(uint8_t*)0x7fff001fef9c = t210;
    *(uint8_t*)0x7fff001fef9b = t211;
    *(uint8_t*)0x7fff001fef9a = t212;
    *(uint8_t*)0x7fff001fef99 = t213;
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
    *(uint8_t*)0x7fff001fefb7 = t214;
    *(uint8_t*)0x7fff001fefb6 = t215;
    *(uint8_t*)0x7fff001fefb5 = t216;
    *(uint8_t*)0x7fff001fefb4 = t217;
    *(uint8_t*)0x7fff001fefb3 = t218;
    *(uint8_t*)0x7fff001fefb2 = t219;
    *(uint8_t*)0x7fff001fefb1 = t220;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140428456: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401feab8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401feac9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fc9440: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fc944b: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xee;
    *(uint64_t*)0x7fff001fee10 = v2673;

    // 0x140fc946b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8216de82bb6c9f4c;

    // 0x140fc946e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2805;

    // 0x140fc9475: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2835;

    // 0x140fc9491: cmp rcx, 0x18
    *(bytes<0>*)<sym> = t221;

    // 0x140fc9495: adc edi, 0
    *(bytes<0>*)<sym> = t222;

    // 0x140fc94d1: mov ecx, eax
    *(bytes<0>*)<sym> = t223;

    // 0x140fc94fc: mov ecx, eax
    *(bytes<0>*)<sym> = t224;

    // 0x140fc9544: mov ecx, eax
    *(bytes<0>*)<sym> = t225;

    // 0x140fc9566: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = t226;
    *(uint8_t*)0x7fff001fedce = t227;
    *(uint8_t*)0x7fff001fedcd = t228;
    *(uint8_t*)0x7fff001fedcc = t229;
    *(uint8_t*)0x7fff001fedcb = t230;
    *(uint8_t*)0x7fff001fedca = t231;
    *(uint8_t*)0x7fff001fedc9 = t232;
    *(uint64_t*)0x7fff001fedc8 = v3037;

    // 0x140fc95a2: mov ecx, eax
    *(bytes<0>*)<sym> = t233;

    // 0x140fc95bb: cmp r9, rax
    *(bytes<0>*)<sym> = t234;

    // 0x140fc95d1: and eax, edx
    *(bytes<0>*)<sym> = t235;

    // 0x140fc95d6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t236;
    *(uint8_t*)0x7fff001fee0e = t237;
    *(uint8_t*)0x7fff001fee0d = t238;
    *(uint8_t*)0x7fff001fee0c = t239;
    *(uint8_t*)0x7fff001fee0b = t240;
    *(uint8_t*)0x7fff001fee0a = t241;
    *(uint8_t*)0x7fff001fee09 = t242;
    *(uint64_t*)0x7fff001fee08 = v3255;

    // 0x140fc966d: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3279;

    // 0x140fc96ef: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4e82e7957acde1b5;

    // 0x140fc96fc: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t243;
    *(uint8_t*)0x7fff001fed96 = t244;
    *(uint8_t*)0x7fff001fed95 = t245;
    *(uint8_t*)0x7fff001fed94 = t246;
    *(uint8_t*)0x7fff001fed93 = t247;
    *(uint8_t*)0x7fff001fed92 = t248;
    *(uint8_t*)0x7fff001fed91 = t249;
    *(uint64_t*)0x7fff001fed90 = v2803;

    // 0x140fc9709: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t250;
    *(uint8_t*)0x7fff001fed5e = t251;
    *(uint8_t*)0x7fff001fed5d = t252;
    *(uint8_t*)0x7fff001fed5c = t253;
    *(uint8_t*)0x7fff001fed5b = t254;
    *(uint8_t*)0x7fff001fed5a = t255;
    *(uint8_t*)0x7fff001fed59 = t256;
    *(uint64_t*)0x7fff001fed58 = v3634;

    // 0x140fc9718: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t257;
    *(uint8_t*)0x7fff001fede6 = t258;
    *(uint8_t*)0x7fff001fede5 = t259;
    *(uint8_t*)0x7fff001fede4 = t260;
    *(uint8_t*)0x7fff001fede3 = t261;
    *(uint8_t*)0x7fff001fede2 = t262;
    *(uint8_t*)0x7fff001fede1 = t263;
    *(uint64_t*)0x7fff001fede0 = v3655;

    // 0x140fc971f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t264;
    *(uint8_t*)0x7fff001fedd6 = t265;
    *(uint8_t*)0x7fff001fedd5 = t266;
    *(uint8_t*)0x7fff001fedd4 = t267;
    *(uint8_t*)0x7fff001fedd3 = t268;
    *(uint8_t*)0x7fff001fedd2 = t269;
    *(uint8_t*)0x7fff001fedd1 = t270;
    *(uint64_t*)0x7fff001fedd0 = v3668;

    // 0x140fc9729: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3614;

    // 0x140fc9734: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3702;

    // 0x140fc973e: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t271;
    *(uint8_t*)0x7fff001fedee = t272;
    *(uint8_t*)0x7fff001feded = t273;
    *(uint8_t*)0x7fff001fedec = t274;
    *(uint8_t*)0x7fff001fedeb = t275;
    *(uint8_t*)0x7fff001fedea = t276;
    *(uint8_t*)0x7fff001fede9 = t277;
    *(uint64_t*)0x7fff001fede8 = v3717;

    // 0x140fc974c: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t278;
    *(uint8_t*)0x7fff001fedde = t279;
    *(uint8_t*)0x7fff001feddd = t280;
    *(uint8_t*)0x7fff001feddc = t281;
    *(uint8_t*)0x7fff001feddb = t282;
    *(uint8_t*)0x7fff001fedda = t283;
    *(uint8_t*)0x7fff001fedd9 = t284;
    *(uint64_t*)0x7fff001fedd8 = v3738;

    // 0x140fc976d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xd914ebe4b135d506;

    // 0x140fc9776: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xd3;
    *(uint8_t*)0x7fff001fed86 = 0x73;
    *(uint8_t*)0x7fff001fed85 = 0x6f;
    *(uint8_t*)0x7fff001fed84 = 0xcb;
    *(uint8_t*)0x7fff001fed83 = 0xa;
    *(uint8_t*)0x7fff001fed82 = 0x5b;
    *(uint8_t*)0x7fff001fed81 = 0x66;
    *(uint64_t*)0x7fff001fed80 = v3787;

    // 0x140fc9781: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t285;
    *(uint8_t*)0x7fff001fedb6 = t286;
    *(uint8_t*)0x7fff001fedb5 = t287;
    *(uint8_t*)0x7fff001fedb4 = t288;
    *(uint8_t*)0x7fff001fedb3 = t289;
    *(uint8_t*)0x7fff001fedb2 = t290;
    *(uint8_t*)0x7fff001fedb1 = t291;
    *(uint64_t*)0x7fff001fedb0 = v3800;

    // 0x140fc9789: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x60;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x4;
    *(uint64_t*)0x7fff001fed98 = v3813;

    // 0x140fc97a2: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3830;

    // 0x140fc97b0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t292;
    *(uint8_t*)0x7fff001fedbe = t293;
    *(uint8_t*)0x7fff001fedbd = t294;
    *(uint8_t*)0x7fff001fedbc = t295;
    *(uint8_t*)0x7fff001fedbb = t296;
    *(uint8_t*)0x7fff001fedba = t297;
    *(uint8_t*)0x7fff001fedb9 = t298;
    *(uint64_t*)0x7fff001fedb8 = v3843;

    // 0x140fc97bb: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3856;

    // 0x140fc97c9: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3869;

    // 0x140fc97d7: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t299;
    *(uint8_t*)0x7fff001fed3e = t300;
    *(uint8_t*)0x7fff001fed3d = t301;
    *(uint8_t*)0x7fff001fed3c = t302;
    *(uint8_t*)0x7fff001fed3b = t303;
    *(uint8_t*)0x7fff001fed3a = t304;
    *(uint8_t*)0x7fff001fed39 = t305;
    *(uint64_t*)0x7fff001fed38 = v3882;

    // 0x140fc97e2: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3895;

    // 0x140fc9816: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3910;

    // 0x140fc989e: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4118;

    // 0x140fc9913: mov ecx, esi
    *(bytes<0>*)<sym> = t306;

    // 0x140fc9942: mov ecx, esi
    *(bytes<0>*)<sym> = t307;

    // 0x140fc9981: mov ecx, eax
    *(bytes<0>*)<sym> = t308;

    // 0x140fc99a4: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3990;

    // 0x140fc99ab: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4445;

    // 0x140fc99ed: mov ecx, r11d
    *(bytes<0>*)<sym> = t309;

    // 0x140fc9a0a: cmp r13, rax
    *(bytes<0>*)<sym> = t310;

    // 0x140fc9a1e: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4572;

    // 0x140fc9a48: mov ecx, esi
    *(bytes<0>*)<sym> = t311;

    // 0x140fc9b40: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4742;

    // 0x140fc9b5e: mov byte ptr [rbp - 1], r8b
    *(uint8_t*)0x7fff001fee2f = 0x1c;

    // 0x140fc9b78: mov qword ptr [rcx + r9], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x15;
    *(uint8_t*)0x7fff001ff009 = 0xfe;
    *(uint64_t*)0x7fff001ff008 = v4962;

    // 0x140fc9b95: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1fef8414b5bfdac3;

    // 0x140fc9bd0: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5067;

    // 0x140fc9bde: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x35;
    *(uint8_t*)0x7fff001fed66 = 0x98;
    *(uint8_t*)0x7fff001fed65 = 0x1;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xbc;
    *(uint8_t*)0x7fff001fed62 = 0xd9;
    *(uint8_t*)0x7fff001fed61 = 0x2f;
    *(uint64_t*)0x7fff001fed60 = v5098;

    // 0x140fc9cd6: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5372;

    // 0x140fc9d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9c7ba64be76a91fc;

    // 0x140fc9da7: mov ecx, r15d
    *(bytes<0>*)<sym> = t312;

    // 0x140fc9dbf: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t313;
    *(uint8_t*)0x7fff001fedce = t314;
    *(uint8_t*)0x7fff001fedcd = t315;
    *(uint8_t*)0x7fff001fedcc = t316;
    *(uint8_t*)0x7fff001fedcb = t317;
    *(uint8_t*)0x7fff001fedca = t318;
    *(uint8_t*)0x7fff001fedc9 = t319;
    *(uint64_t*)0x7fff001fedc8 = v5660;

    // 0x140fc9dfe: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5642;

    // 0x140fc9e08: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xef;
    *(uint8_t*)0x7fff001fedf6 = 0xe2;
    *(uint8_t*)0x7fff001fedf5 = 0xdc;
    *(uint8_t*)0x7fff001fedf4 = 0xca;
    *(uint8_t*)0x7fff001fedf3 = 0xc2;
    *(uint8_t*)0x7fff001fedf2 = 0xe2;
    *(uint8_t*)0x7fff001fedf1 = 0x44;
    *(uint64_t*)0x7fff001fedf0 = v5773;

    // 0x140fc9e5f: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5870;

    // 0x140fc9e8a: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5944;

    // 0x140fc9e99: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = 0xef;
    *(uint8_t*)0x7fff001fee46 = 0xe2;
    *(uint8_t*)0x7fff001fee45 = 0xdc;
    *(uint8_t*)0x7fff001fee44 = 0xca;
    *(uint8_t*)0x7fff001fee43 = 0xc2;
    *(uint8_t*)0x7fff001fee42 = 0xe2;
    *(uint8_t*)0x7fff001fee41 = 0x44;
    *(uint64_t*)0x7fff001fee40 = v5781;

    // 0x140fc9e9c: mov qword ptr [rax + 8], r10
    *(uint8_t*)0x7fff001fee4f = t320;
    *(uint8_t*)0x7fff001fee4e = t321;
    *(uint8_t*)0x7fff001fee4d = t322;
    *(uint8_t*)0x7fff001fee4c = t323;
    *(uint8_t*)0x7fff001fee4b = t324;
    *(uint8_t*)0x7fff001fee4a = t325;
    *(uint8_t*)0x7fff001fee49 = t326;
    *(uint64_t*)0x7fff001fee48 = v5966;

    // 0x140fc9ebe: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x96;
    *(uint8_t*)0x7fff001fedde = 0x47;
    *(uint8_t*)0x7fff001feddd = 0xa9;
    *(uint8_t*)0x7fff001feddc = 0xf0;
    *(uint8_t*)0x7fff001feddb = 0x30;
    *(uint8_t*)0x7fff001fedda = 0x93;
    *(uint8_t*)0x7fff001fedd9 = 0x44;
    *(uint64_t*)0x7fff001fedd8 = v6011;

    // 0x140fc9ed3: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t327;
    *(uint8_t*)0x7fff001fede6 = t328;
    *(uint8_t*)0x7fff001fede5 = t329;
    *(uint8_t*)0x7fff001fede4 = t330;
    *(uint8_t*)0x7fff001fede3 = t331;
    *(uint8_t*)0x7fff001fede2 = t332;
    *(uint8_t*)0x7fff001fede1 = t333;
    *(uint64_t*)0x7fff001fede0 = v6048;

    // 0x140fc9f07: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xa2;
    *(uint8_t*)0x7fff001fedc6 = 0x76;
    *(uint8_t*)0x7fff001fedc5 = 0x2b;
    *(uint8_t*)0x7fff001fedc4 = 0xef;
    *(uint8_t*)0x7fff001fedc3 = 0xf;
    *(uint8_t*)0x7fff001fedc2 = 0xe2;
    *(uint8_t*)0x7fff001fedc1 = 0xa;
    *(uint64_t*)0x7fff001fedc0 = v6081;

    // 0x140fc9f51: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6178;

    // 0x140fc9f69: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6211;

    // 0x140fc9f81: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6244;

    // 0x140fc9fbf: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6328;

    // 0x140fc9fdb: mov qword ptr [rax + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6365;

    // 0x140fca0a2: mov qword ptr [rdx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t334;
    *(uint8_t*)0x7fff001feece = t335;
    *(uint8_t*)0x7fff001feecd = t336;
    *(uint8_t*)0x7fff001feecc = t337;
    *(uint8_t*)0x7fff001feecb = t338;
    *(uint8_t*)0x7fff001feeca = t339;
    *(uint8_t*)0x7fff001feec9 = t340;
    *(uint64_t*)0x7fff001feec8 = v6614;

    // 0x140fca0d1: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x7f;
    *(uint8_t*)0x7fff001fef2c = 0xff;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x1f;
    *(uint8_t*)0x7fff001fef29 = 0xf0;
    *(uint64_t*)0x7fff001fef28 = v6690;

    // 0x140fca135: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6771;

    // 0x140fca159: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v6802;

    // 0x140fca17d: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v6833;

    // 0x140fca1da: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6954;

    // 0x140fca215: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7017;

    // 0x140472e34: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x2e;
    *(uint64_t*)0x7fff001fee38 = 0x140472e39;

    // 0x140472e41: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x2e;
    *(uint64_t*)0x7fff001feff8 = 0x140472e45;

    // 0x14015fea4: push r15
    *(uint8_t*)0x7fff001feff7 = t341;
    *(uint8_t*)0x7fff001feff6 = t342;
    *(uint8_t*)0x7fff001feff5 = t343;
    *(uint8_t*)0x7fff001feff4 = t344;
    *(uint8_t*)0x7fff001feff3 = t345;
    *(uint8_t*)0x7fff001feff2 = t346;
    *(uint8_t*)0x7fff001feff1 = t347;
    *(uint64_t*)0x7fff001feff0 = v7194;

    // 0x14015fea6: push r14
    *(uint8_t*)0x7fff001fefef = t348;
    *(uint8_t*)0x7fff001fefee = t349;
    *(uint8_t*)0x7fff001fefed = t350;
    *(uint8_t*)0x7fff001fefec = t351;
    *(uint8_t*)0x7fff001fefeb = t352;
    *(uint8_t*)0x7fff001fefea = t353;
    *(uint8_t*)0x7fff001fefe9 = t354;
    *(uint64_t*)0x7fff001fefe8 = v7170;

    // 0x14015fea8: push r13
    *(uint8_t*)0x7fff001fefe7 = t355;
    *(uint8_t*)0x7fff001fefe6 = t356;
    *(uint8_t*)0x7fff001fefe5 = t357;
    *(uint8_t*)0x7fff001fefe4 = t358;
    *(uint8_t*)0x7fff001fefe3 = t359;
    *(uint8_t*)0x7fff001fefe2 = t360;
    *(uint8_t*)0x7fff001fefe1 = t361;
    *(uint64_t*)0x7fff001fefe0 = v7192;

    // 0x14015feaa: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7168;

    // 0x14015feac: push rsi
    *(uint8_t*)0x7fff001fefd7 = t362;
    *(uint8_t*)0x7fff001fefd6 = t363;
    *(uint8_t*)0x7fff001fefd5 = t364;
    *(uint8_t*)0x7fff001fefd4 = t365;
    *(uint8_t*)0x7fff001fefd3 = t366;
    *(uint8_t*)0x7fff001fefd2 = t367;
    *(uint8_t*)0x7fff001fefd1 = t368;
    *(uint64_t*)0x7fff001fefd0 = v7178;

    // 0x14015fead: push rdi
    *(uint8_t*)0x7fff001fefcf = t369;
    *(uint8_t*)0x7fff001fefce = t370;
    *(uint8_t*)0x7fff001fefcd = t371;
    *(uint8_t*)0x7fff001fefcc = t372;
    *(uint8_t*)0x7fff001fefcb = t373;
    *(uint8_t*)0x7fff001fefca = t374;
    *(uint8_t*)0x7fff001fefc9 = t375;
    *(uint64_t*)0x7fff001fefc8 = v7210;

    // 0x14015feae: push rbx
    *(uint8_t*)0x7fff001fefc7 = t376;
    *(uint8_t*)0x7fff001fefc6 = t377;
    *(uint8_t*)0x7fff001fefc5 = t378;
    *(uint8_t*)0x7fff001fefc4 = t379;
    *(uint8_t*)0x7fff001fefc3 = t380;
    *(uint8_t*)0x7fff001fefc2 = t381;
    *(uint8_t*)0x7fff001fefc1 = t382;
    *(uint64_t*)0x7fff001fefc0 = v7208;

    // 0x14015fede: test r9, r9
    *(bytes<0>*)<sym> = v7188;

    // 0x14015fee4: test rsi, rsi
    *(bytes<0>*)<sym> = v7330;

    // 0x14015ff0d: cmp rax, r13
    *(bytes<0>*)<sym> = v7417;

    // 0x14015ff7f: call r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x15;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = 0x14015ff82;

    // 0x1228f700cbf1a6a8: add byte ptr [rax], al
    *(uint8_t*)0x736346b2de900fa0 = 0xc0;
```
