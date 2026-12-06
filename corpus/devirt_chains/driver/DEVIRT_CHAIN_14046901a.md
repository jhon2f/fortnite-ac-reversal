# Devirtualized pseudocode — chain driver_14046901a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14046901a` |
| seed | `0xcfde6b53012c56d8` |
| insns_emulated | `4000` |
| expected_insns | `1045` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x169a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 991 |
| raw mem_writes | 6922 |
| stmts after lifting | 7913 |
| constant-only writes before fold | 7110 |
| constant-only writes after fold  | 7110 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6510 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x2d8
   rdx = 0x80100080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x169c
```

## CSE common sub-expressions

```
    t1 = (v3459 - v3249)
    t2 = (v3947 ^ v3945)
    t3 = (v3949 * v3945)
    t4 = (v3960 >> 0x3c)
    t5 = (v3969 >> 0x3c)
    t6 = zext<?>(v3980)
    t7 = (v3973 >> (zext<64>(extract<7:0>(v3962)) & 0x3f))
    t8 = (v3983 ^ v3956)
    t9 = (v3990 * v3945)
   t10 = (v4003 ^ v4001)
   t11 = (v4005 * v4001)
   t12 = (v4016 >> 0x3c)
   t13 = (v4025 >> 0x3c)
   t14 = zext<?>(v4036)
   t15 = (v4029 >> (zext<64>(extract<7:0>(v4018)) & 0x3f))
   t16 = (v4039 ^ v4012)
   t17 = (v4046 * v4001)
   t18 = (v4053 ^ v3997)
   t19 = (v4064 ^ v4057)
   t20 = (v4075 ^ v4073)
   t21 = (v4077 * v4073)
   t22 = (v4088 >> 0x3c)
   t23 = (v4097 >> 0x3c)
   t24 = zext<?>(v4108)
   t25 = (v4101 >> (zext<64>(extract<7:0>(v4090)) & 0x3f))
   t26 = (v4111 ^ v4084)
   t27 = (v4118 * v4073)
   t28 = (v4125 ^ v3997)
   t29 = (v4136 ^ v4129)
   t30 = (v4138 | v4066)
   t31 = concat(0x0, ((v4161 == 1) ? 0x1 : 0x0))
   t32 = (v4167 ^ v4165)
   t33 = (v4169 * v4165)
   t34 = (v4180 >> 0x3c)
   t35 = (v4189 >> 0x3c)
   t36 = zext<?>(v4200)
   t37 = (v4193 >> (zext<64>(extract<7:0>(v4182)) & 0x3f))
   t38 = (v4203 ^ v4176)
   t39 = (v4210 * v4165)
   t40 = (v4217 ^ v3997)
   t41 = concat(0x0, ((v4236 == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v4242)
   t43 = (v4276 ^ v4263)
   t44 = (v4278 * v4263)
   t45 = (v4289 >> 0x3c)
   t46 = (v4298 >> 0x3c)
   t47 = zext<?>(v4309)
   t48 = (v4302 >> (zext<64>(extract<7:0>(v4291)) & 0x3f))
   t49 = (v4312 ^ v4285)
   t50 = (v4319 * v4263)
   t51 = (v4326 ^ v3997)
   t52 = (v4358 + v4350)
   t53 = (v4360 * v4250)
   t54 = (v4622 - v4372)
   t55 = (v4825 - v4372)
   t56 = (v4832 - v4636)
   t57 = (v4861 + v4853)
   t58 = (v4888 - v4875)
   t59 = (v4890 - v4372)
   t60 = (v5359 - v4372)
   t61 = (v5361 - v4636)
   t62 = (v5393 + v5385)
   t63 = (v5793 - v4372)
   t64 = (v5795 - v4636)
   t65 = (v5835 + v5827)
   t66 = (v4372 + v3210)
   t67 = (v5845 + v4875)
   t68 = (v5877 + v5869)
   t69 = (v5974 + v3277)
   t70 = (v5989 - v5981)
   t71 = (v5991 + v5999)
   t72 = (v6304 - v5981)
   t73 = (v6322 + v6330)
   t74 = (v6410 + v6402)
   t75 = (v6434 - v6436)
   t76 = (v6499 - v6497)
   t77 = (v6523 | v4243)
   t78 = (v6501 * v6546)
   t79 = (v6497 + v6553)
   t80 = (v6578 - v6570)
   t81 = (v6538 + v6580)
   t82 = (v6553 + v6626)
   t83 = (v6617 - v6570)
   t84 = (v6638 - v6626)
   t85 = (v6626 + v6570)
   t86 = -(v6630)
   t87 = concat(extract<63:8>(v6426), 0x1)
   t88 = (v6901 - v6903)
   t89 = (v6905 * v6557)
   t90 = (v6921 - v6903)
   t91 = (v6928 - v6913)
   t92 = (v6944 + v6936)
   t93 = (v6954 + v6913)
   t94 = (v7034 * v7067)
   t95 = (v7059 - v7069)
   t96 = (v7092 + v7073)
   t97 = (v7137 - v7069)
   t98 = (v7161 + v7153)
   t99 = (v7210 - v7182)
  t100 = (v7228 + v7220)
  t101 = (v7230 * v7067)
  t102 = (v7250 - v7242)
  t103 = (v7277 - v7242)
  t104 = (v7295 + v7287)
  t105 = (v7336 * v7318)
  t106 = (v7342 + v7338)
  t107 = (v7338 - v7352)
  t108 = (v7364 + v7356)
  t109 = (v7388 + v7380)
  t110 = (v7410 + v7402)
  t111 = (v7434 + v7426)
  t112 = (v7529 + v6958)
  t113 = -(v6958)
  t114 = (v7572 + v7069)
  t115 = (v7604 + v7596)
  t116 = (v7656 * v6546)
  t117 = (v7670 - v7664)
  t118 = (v7685 + v7677)
  t119 = (v7699 + v7664)
  t120 = (v7730 + v7242)
  t121 = (v7756 + v7754)
  t122 = (v7787 * v7318)
  t123 = (v7789 + v7646)
  t124 = (v7793 + v7352)
  t125 = (v7841 + v7833)
  t126 = (v7843 + v5891)
  t127 = extract<63:56>(v2048)
  t128 = extract<55:48>(v2048)
  t129 = extract<47:40>(v2048)
  t130 = extract<39:32>(v2048)
  t131 = extract<31:24>(v2048)
  t132 = extract<23:16>(v2048)
  t133 = extract<15:8>(v2048)
  t134 = extract<63:56>(v2050)
  t135 = extract<55:48>(v2050)
  t136 = extract<47:40>(v2050)
  t137 = extract<39:32>(v2050)
  t138 = extract<31:24>(v2050)
  t139 = extract<23:16>(v2050)
  t140 = extract<15:8>(v2050)
  t141 = extract<63:56>(v2054)
  t142 = extract<55:48>(v2054)
  t143 = extract<47:40>(v2054)
  t144 = extract<39:32>(v2054)
  t145 = extract<31:24>(v2054)
  t146 = extract<23:16>(v2054)
  t147 = extract<15:8>(v2054)
  t148 = extract<63:56>(v2058)
  t149 = extract<55:48>(v2058)
  t150 = extract<47:40>(v2058)
  t151 = extract<39:32>(v2058)
  t152 = extract<31:24>(v2058)
  t153 = extract<23:16>(v2058)
  t154 = extract<15:8>(v2058)
  t155 = extract<63:56>(v2056)
  t156 = extract<55:48>(v2056)
  t157 = extract<47:40>(v2056)
  t158 = extract<39:32>(v2056)
  t159 = extract<31:24>(v2056)
  t160 = extract<23:16>(v2056)
  t161 = extract<15:8>(v2056)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2053)
  t170 = extract<55:48>(v2053)
  t171 = extract<47:40>(v2053)
  t172 = extract<39:32>(v2053)
  t173 = extract<31:24>(v2053)
  t174 = extract<23:16>(v2053)
  t175 = extract<15:8>(v2053)
  t176 = extract<63:56>(v2055)
  t177 = extract<55:48>(v2055)
  t178 = extract<47:40>(v2055)
  t179 = extract<39:32>(v2055)
  t180 = extract<31:24>(v2055)
  t181 = extract<23:16>(v2055)
  t182 = extract<15:8>(v2055)
  t183 = extract<63:56>(v2057)
  t184 = extract<55:48>(v2057)
  t185 = extract<47:40>(v2057)
  t186 = extract<39:32>(v2057)
  t187 = extract<31:24>(v2057)
  t188 = extract<23:16>(v2057)
  t189 = extract<15:8>(v2057)
  t190 = extract<63:56>(v2403)
  t191 = extract<55:48>(v2403)
  t192 = extract<47:40>(v2403)
  t193 = extract<39:32>(v2403)
  t194 = extract<31:24>(v2403)
  t195 = extract<23:16>(v2403)
  t196 = extract<15:8>(v2403)
  t197 = extract<63:56>(v2059)
  t198 = extract<55:48>(v2059)
  t199 = extract<47:40>(v2059)
  t200 = extract<39:32>(v2059)
  t201 = extract<31:24>(v2059)
  t202 = extract<23:16>(v2059)
  t203 = extract<15:8>(v2059)
  t204 = extract<63:56>(v2049)
  t205 = extract<55:48>(v2049)
  t206 = extract<47:40>(v2049)
  t207 = extract<39:32>(v2049)
  t208 = extract<31:24>(v2049)
  t209 = extract<23:16>(v2049)
  t210 = extract<15:8>(v2049)
  t211 = extract<63:56>(v3223)
  t212 = extract<55:48>(v3223)
  t213 = extract<47:40>(v3223)
  t214 = extract<39:32>(v3223)
  t215 = extract<31:24>(v3223)
  t216 = extract<23:16>(v3223)
  t217 = extract<15:8>(v3223)
  t218 = extract<63:56>(v3236)
  t219 = extract<55:48>(v3236)
  t220 = extract<47:40>(v3236)
  t221 = extract<39:32>(v3236)
  t222 = extract<31:24>(v3236)
  t223 = extract<23:16>(v3236)
  t224 = extract<15:8>(v3236)
  t225 = extract<63:56>(v3264)
  t226 = extract<55:48>(v3264)
  t227 = extract<47:40>(v3264)
  t228 = extract<39:32>(v3264)
  t229 = extract<31:24>(v3264)
  t230 = extract<23:16>(v3264)
  t231 = extract<15:8>(v3264)
  t232 = extract<63:56>(v3277)
  t233 = extract<55:48>(v3277)
  t234 = extract<47:40>(v3277)
  t235 = extract<39:32>(v3277)
  t236 = extract<31:24>(v3277)
  t237 = extract<23:16>(v3277)
  t238 = extract<15:8>(v3277)
  t239 = extract<63:56>(v3290)
  t240 = extract<55:48>(v3290)
  t241 = extract<47:40>(v3290)
  t242 = extract<39:32>(v3290)
  t243 = extract<31:24>(v3290)
  t244 = extract<23:16>(v3290)
  t245 = extract<15:8>(v3290)
  t246 = extract<63:56>(v3303)
  t247 = extract<55:48>(v3303)
  t248 = extract<47:40>(v3303)
  t249 = extract<39:32>(v3303)
  t250 = extract<31:24>(v3303)
  t251 = extract<23:16>(v3303)
  t252 = extract<15:8>(v3303)
  t253 = extract<31:0>(v3962)
  t254 = extract<31:0>(v4018)
  t255 = extract<31:0>(v4090)
  t256 = extract<31:0>(v4182)
  t257 = (v4221 - v4228)
  t258 = (extract<31:0>(v4240) & extract<31:0>(v4163))
  t259 = extract<63:56>(v4243)
  t260 = extract<55:48>(v4243)
  t261 = extract<47:40>(v4243)
  t262 = extract<39:32>(v4243)
  t263 = extract<31:24>(v4242)
  t264 = extract<23:16>(v4242)
  t265 = extract<15:8>(v4242)
  t266 = extract<63:56>(v3249)
  t267 = extract<55:48>(v3249)
  t268 = extract<47:40>(v3249)
  t269 = extract<39:32>(v3249)
  t270 = extract<31:24>(v3249)
  t271 = extract<23:16>(v3249)
  t272 = extract<15:8>(v3249)
  t273 = extract<31:0>(v4291)
  t274 = extract<63:56>(v4330)
  t275 = extract<55:48>(v4330)
  t276 = extract<47:40>(v4330)
  t277 = extract<39:32>(v4330)
  t278 = extract<31:24>(v4330)
  t279 = extract<23:16>(v4330)
  t280 = extract<15:8>(v4330)
  t281 = extract<63:56>(v4636)
  t282 = extract<55:48>(v4636)
  t283 = extract<47:40>(v4636)
  t284 = extract<39:32>(v4636)
  t285 = extract<31:24>(v4636)
  t286 = extract<23:16>(v4636)
  t287 = extract<15:8>(v4636)
  t288 = extract<63:56>(v4875)
  t289 = extract<55:48>(v4875)
  t290 = extract<47:40>(v4875)
  t291 = extract<39:32>(v4875)
  t292 = extract<31:24>(v4875)
  t293 = extract<23:16>(v4875)
  t294 = extract<15:8>(v4875)
  t295 = extract<63:56>(v5891)
  t296 = extract<55:48>(v5891)
  t297 = extract<47:40>(v5891)
  t298 = extract<39:32>(v5891)
  t299 = extract<31:24>(v5891)
  t300 = extract<23:16>(v5891)
  t301 = extract<15:8>(v5891)
  t302 = extract<63:56>(v6546)
  t303 = extract<55:48>(v6546)
  t304 = extract<47:40>(v6546)
  t305 = extract<39:32>(v6546)
  t306 = extract<31:24>(v6546)
  t307 = extract<23:16>(v6546)
  t308 = extract<15:8>(v6546)
  t309 = extract<63:56>(v6802)
  t310 = extract<55:48>(v6802)
  t311 = extract<47:40>(v6802)
  t312 = extract<39:32>(v6802)
  t313 = extract<31:24>(v6802)
  t314 = extract<23:16>(v6802)
  t315 = extract<15:8>(v6802)
  t316 = extract<63:56>(v6426)
  t317 = extract<55:48>(v6426)
  t318 = extract<47:40>(v6426)
  t319 = extract<39:32>(v6426)
  t320 = extract<31:24>(v6426)
  t321 = extract<23:16>(v6426)
  t322 = extract<15:8>(v6426)
  t323 = extract<63:56>(v6480)
  t324 = extract<55:48>(v6480)
  t325 = extract<47:40>(v6480)
  t326 = extract<39:32>(v6480)
  t327 = extract<31:24>(v6480)
  t328 = extract<23:16>(v6480)
  t329 = extract<15:8>(v6480)
  t330 = extract<63:56>(v6760)
  t331 = extract<55:48>(v6760)
  t332 = extract<47:40>(v6760)
  t333 = extract<39:32>(v6760)
  t334 = extract<31:24>(v6760)
  t335 = extract<23:16>(v6760)
  t336 = extract<15:8>(v6760)
  t337 = extract<63:56>(v7069)
  t338 = extract<55:48>(v7069)
  t339 = extract<47:40>(v7069)
  t340 = extract<39:32>(v7069)
  t341 = extract<31:24>(v7069)
  t342 = extract<23:16>(v7069)
  t343 = extract<15:8>(v7069)
  t344 = extract<63:56>(v7163)
  t345 = extract<55:48>(v7163)
  t346 = extract<47:40>(v7163)
  t347 = extract<39:32>(v7163)
  t348 = extract<31:24>(v7163)
  t349 = extract<23:16>(v7163)
  t350 = extract<15:8>(v7163)
  t351 = extract<63:56>(v7297)
  t352 = extract<55:48>(v7297)
  t353 = extract<47:40>(v7297)
  t354 = extract<39:32>(v7297)
  t355 = extract<31:24>(v7297)
  t356 = extract<23:16>(v7297)
  t357 = extract<15:8>(v7297)
  t358 = extract<63:56>(v7318)
  t359 = extract<55:48>(v7318)
  t360 = extract<47:40>(v7318)
  t361 = extract<39:32>(v7318)
  t362 = extract<63:56>(v7551)
  t363 = extract<55:48>(v7551)
  t364 = extract<47:40>(v7551)
  t365 = extract<39:32>(v7551)
  t366 = extract<31:24>(v7551)
  t367 = extract<23:16>(v7551)
  t368 = extract<15:8>(v7551)
  t369 = extract<63:56>(v7614)
  t370 = extract<55:48>(v7614)
  t371 = extract<47:40>(v7614)
  t372 = extract<39:32>(v7614)
  t373 = extract<31:24>(v7614)
  t374 = extract<23:16>(v7614)
  t375 = extract<15:8>(v7614)
  t376 = extract<63:56>(v7709)
  t377 = extract<55:48>(v7709)
  t378 = extract<47:40>(v7709)
  t379 = extract<39:32>(v7709)
  t380 = extract<31:24>(v7709)
  t381 = extract<23:16>(v7709)
  t382 = extract<15:8>(v7709)
  t383 = extract<63:56>(v7766)
  t384 = extract<55:48>(v7766)
  t385 = extract<47:40>(v7766)
  t386 = extract<39:32>(v7766)
  t387 = extract<31:24>(v7766)
  t388 = extract<23:16>(v7766)
  t389 = extract<15:8>(v7766)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141263c08: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141578902: mov rbp, rsp
    rbp = v2809;

    // 0x14157890c: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141578914: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x14157894d: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2742;

    // 0x141578992: mov rax, rdi
    rax = v2940;

    // 0x1415789ac: add r8, rcx
    r8 = v2972;

    // 0x1415789c4: mov rbx, r15
    rbx = v2874;

    // 0x1415789ce: mov rdx, rbx
    rdx = v3027;

    // 0x1415789d5: mov r11, rbx
    r11 = v3027;

    // 0x1415789f9: mov rdx, r15
    rdx = v3080;

    // 0x141578a00: mov r13, r12
    r13 = v2673;

    // 0x141578a03: mov r12, r15
    r12 = v3080;

    // 0x141578a4c: add rdx, qword ptr [r13 + 0xf0]
    rdx = v3168;

    // 0x141578a5c: mov rcx, qword ptr [r13]
    rcx = v2710;

    // 0x141578a64: mov rcx, qword ptr [r13 + 8]
    rcx = v2048;

    // 0x141578a6f: mov rcx, qword ptr [r13 + 0x30]
    rcx = v2050;

    // 0x141578a77: mov r14, qword ptr [r13 + 0x50]
    r14 = v2054;

    // 0x141578a7b: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x141578a89: mov rcx, qword ptr [r13 + 0xe8]
    rcx = v2051;

    // 0x141578a97: mov rcx, qword ptr [r13 + 0x120]
    rcx = v2057;

    // 0x141578aa2: mov rcx, qword ptr [r13 + 0x150]
    rcx = v2403;

    // 0x141578ab0: mov rcx, qword ptr [r13 + 0x170]
    rcx = v2049;

    // 0x141578abe: mov rcx, qword ptr [r13 + 0x198]
    rcx = v2729;

    // 0x141578ac9: mov rbx, qword ptr [r13 + 0x1a8]
    rbx = v2755;

    // 0x141578ae8: mov rsi, r9
    rsi = v2833;

    // 0x141578aee: mov rcx, rdi
    rcx = v2940;

    // 0x141578b05: mov r9, qword ptr [rbp - 0x40]
    r9 = v2831;

    // 0x141578b0c: add rax, rdx
    rax = v3377;

    // 0x141578b34: mov rcx, rsi
    rcx = v3342;

    // 0x141578b55: sub rdx, r14
    rdx = t1;

    // 0x141578b67: add r11, rax
    r11 = v3488;

    // 0x141578b74: mov rax, rbx
    rax = v3329;

    // 0x141578b7e: mov rsi, rax
    rsi = v3515;

    // 0x141578b8d: mov rdi, rax
    rdi = v3515;

    // 0x141578b9a: xor rdi, rax
    rdi = v3515;

    // 0x141578b9d: mov r9, rdi
    r9 = v3565;

    // 0x141578baa: mov r15, rbx
    r15 = v3329;

    // 0x141578bb4: mov rsi, r15
    rsi = v3585;

    // 0x141578bbb: mov r8, r15
    r8 = v3585;

    // 0x141578bd6: mov r13, rbx
    r13 = v3329;

    // 0x141578be0: mov rsi, r13
    rsi = v3633;

    // 0x141578be7: mov r12, r13
    r12 = v3633;

    // 0x141578bf4: xor r8, r15
    r8 = v3585;

    // 0x141578bfb: xor r12, r13
    r12 = v3633;

    // 0x141578c0f: mov rdi, rbx
    rdi = v3329;

    // 0x141578c19: mov rsi, rdi
    rsi = v3706;

    // 0x141578c20: mov r15, rdi
    r15 = v3706;

    // 0x141578c41: xor r15, rdi
    r15 = v3706;

    // 0x141578c91: mov rsi, rbx
    rsi = v3850;

    // 0x141578c98: mov r12, rbx
    r12 = v3850;

    // 0x141578ca5: xor r12, rbx
    r12 = v3850;

    // 0x141578cce: mov r9, rax
    r9 = v3925;

    // 0x141578cdf: mov rbx, r14
    rbx = v3249;

    // 0x141578ce2: xor rbx, rax
    rbx = t2;

    // 0x141578ce5: imul rbx, rax
    rbx = t3;

    // 0x141578ce9: mov rsi, rbx
    rsi = v3956;

    // 0x141578cec: shr rsi, 0x3c
    rsi = t4;

    // 0x141578cf0: mov r8, rbx
    r8 = v3956;

    // 0x141578cf5: shr r8, cl
    r8 = t5;

    // 0x141578cf8: mov ecx, esi
    rcx = t6;

    // 0x141578cfa: shr r8, cl
    r8 = t7;

    // 0x141578cfd: xor r8, rbx
    r8 = t8;

    // 0x141578d00: imul r8, rax
    r8 = t9;

    // 0x141578d0e: mov rbx, r14
    rbx = v3249;

    // 0x141578d11: xor rbx, rax
    rbx = t10;

    // 0x141578d14: imul rbx, rax
    rbx = t11;

    // 0x141578d18: mov rsi, rbx
    rsi = v4012;

    // 0x141578d1b: shr rsi, 0x3c
    rsi = t12;

    // 0x141578d1f: mov r15, rbx
    r15 = v4012;

    // 0x141578d24: shr r15, cl
    r15 = t13;

    // 0x141578d27: mov ecx, esi
    rcx = t14;

    // 0x141578d29: shr r15, cl
    r15 = t15;

    // 0x141578d2c: xor r15, rbx
    r15 = t16;

    // 0x141578d2f: imul r15, rax
    r15 = t17;

    // 0x141578d33: xor r15, r8
    r15 = t18;

    // 0x141578d40: xor rax, r15
    rax = t19;

    // 0x141578d4d: mov r15, r14
    r15 = v3249;

    // 0x141578d50: xor r15, rbx
    r15 = t20;

    // 0x141578d53: imul r15, rbx
    r15 = t21;

    // 0x141578d57: mov rsi, r15
    rsi = v4084;

    // 0x141578d5a: shr rsi, 0x3c
    rsi = t22;

    // 0x141578d5e: mov r12, r15
    r12 = v4084;

    // 0x141578d63: shr r12, cl
    r12 = t23;

    // 0x141578d66: mov ecx, esi
    rcx = t24;

    // 0x141578d68: shr r12, cl
    r12 = t25;

    // 0x141578d6b: xor r12, r15
    r12 = t26;

    // 0x141578d6e: imul r12, rbx
    r12 = t27;

    // 0x141578d72: xor r12, r8
    r12 = t28;

    // 0x141578d7f: xor rcx, r12
    rcx = t29;

    // 0x141578d88: or rcx, rax
    rcx = t30;

    // 0x141578d8b: sete bl
    rbx = t31;

    // 0x141578d98: mov r15, r14
    r15 = v3249;

    // 0x141578d9b: xor r15, rax
    r15 = t32;

    // 0x141578d9e: imul r15, rax
    r15 = t33;

    // 0x141578da2: mov rsi, r15
    rsi = v4176;

    // 0x141578da5: shr rsi, 0x3c
    rsi = t34;

    // 0x141578da9: mov r12, r15
    r12 = v4176;

    // 0x141578dae: shr r12, cl
    r12 = t35;

    // 0x141578db1: mov ecx, esi
    rcx = t36;

    // 0x141578db3: shr r12, cl
    r12 = t37;

    // 0x141578db6: xor r12, r15
    r12 = t38;

    // 0x141578db9: imul r12, rax
    r12 = t39;

    // 0x141578dbd: xor r12, r8
    r12 = t40;

    // 0x141578dd2: sete al
    rax = t41;

    // 0x141578dd5: and eax, ebx
    rax = t42;

    // 0x141578dd7: mov r9, rax
    r9 = v4243;

    // 0x141578df2: mov rbx, r14
    rbx = v3249;

    // 0x141578df5: xor rbx, rax
    rbx = t43;

    // 0x141578df8: imul rbx, rax
    rbx = t44;

    // 0x141578dfc: mov rsi, rbx
    rsi = v4285;

    // 0x141578dff: shr rsi, 0x3c
    rsi = t45;

    // 0x141578e03: mov r15, rbx
    r15 = v4285;

    // 0x141578e08: shr r15, cl
    r15 = t46;

    // 0x141578e0b: mov ecx, esi
    rcx = t47;

    // 0x141578e0d: shr r15, cl
    r15 = t48;

    // 0x141578e10: xor r15, rbx
    r15 = t49;

    // 0x141578e13: imul r15, rax
    r15 = t50;

    // 0x141578e17: xor r15, r8
    r15 = t51;

    // 0x141578e21: mov rax, r15
    rax = v4330;

    // 0x141578e24: sub rax, rdi
    rax = v4348;

    // 0x141578e31: add r15, rax
    r15 = t52;

    // 0x141578e34: imul r15, r9
    r15 = t53;

    // 0x141578e38: add r15, rdi
    r15 = v4368;

    // 0x141578e3b: mov rax, qword ptr [rbp - 0x10]
    rax = v3469;

    // 0x141578e4d: mov r8, rdi
    r8 = v4382;

    // 0x141578e50: xor r8, rax
    r8 = v4384;

    // 0x141578e57: mov rsi, r8
    rsi = v4395;

    // 0x141578e5e: mov r14, qword ptr [rbp - 0x38]
    r14 = v3342;

    // 0x141578e6b: mov r9, r8
    r9 = v4395;

    // 0x141578e89: mov rbx, rdi
    rbx = v4382;

    // 0x141578e8c: xor rbx, rax
    rbx = v4458;

    // 0x141578e93: mov rsi, rbx
    rsi = v4469;

    // 0x141578e9a: mov r8, rbx
    r8 = v4469;

    // 0x141578ec8: mov rbx, rdi
    rbx = v4382;

    // 0x141578ecb: xor rbx, r9
    rbx = v4529;

    // 0x141578ed2: mov rsi, rbx
    rsi = v4540;

    // 0x141578ed9: mov r12, rbx
    r12 = v4540;

    // 0x141578f18: sub r9, r15
    r9 = t54;

    // 0x141578f1b: imul r9, rsi
    r9 = v4624;

    // 0x141578f1f: mov r14, r9
    r14 = v4632;

    // 0x141578f32: mov rbx, rdi
    rbx = v4382;

    // 0x141578f35: xor rbx, r9
    rbx = v4647;

    // 0x141578f3c: mov rsi, rbx
    rsi = v4658;

    // 0x141578f43: mov r12, rbx
    r12 = v4658;

    // 0x141578f80: mov r11, rcx
    r11 = v4748;

    // 0x141578f91: xor rdi, r9
    rdi = v4754;

    // 0x141578f98: mov rsi, rdi
    rsi = v4763;

    // 0x141578f9f: mov r10, rdi
    r10 = v4763;

    // 0x141578fbd: sub r10, r15
    r10 = t55;

    // 0x141578fc0: mov rax, r14
    rax = v4636;

    // 0x141578fc7: sub r10, r14
    r10 = t56;

    // 0x141578fd4: add r14, r10
    r14 = t57;

    // 0x141578fdb: lea rcx, [rax + r14]
    rcx = v4840;

    // 0x141578ff0: sub r13, rcx
    r13 = t58;

    // 0x141578ff3: sub r13, r15
    r13 = t59;

    // 0x141579000: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2874;

    // 0x141579004: mov rax, rdi
    rax = v4908;

    // 0x14157900e: mov rdx, rax
    rdx = v4919;

    // 0x141579015: mov r8, rax
    r8 = v4919;

    // 0x141579032: mov r10, rdi
    r10 = v4908;

    // 0x14157903c: mov rdx, r10
    rdx = v4972;

    // 0x141579043: mov rax, r10
    rax = v4972;

    // 0x14157904d: shr rax, cl
    rax = v4989;

    // 0x141579068: mov r9, rdi
    r9 = v4908;

    // 0x141579072: mov rdx, r9
    rdx = v5038;

    // 0x141579079: mov r10, r9
    r10 = v5038;

    // 0x1415790b8: mov rax, qword ptr [rbp - 0x38]
    rax = v3342;

    // 0x1415790d1: mov rax, rcx
    rax = v5073;

    // 0x1415790e5: mov r9, rdi
    r9 = v4908;

    // 0x1415790ef: mov rdx, r9
    rdx = v5179;

    // 0x1415790f6: mov r10, r9
    r10 = v5179;

    // 0x141579135: mov r9, rdi
    r9 = v4908;

    // 0x14157913f: mov rdx, r9
    rdx = v5277;

    // 0x141579146: mov r10, r9
    r10 = v5277;

    // 0x14157916f: mov rax, r10
    rax = v5341;

    // 0x141579172: sub rax, r15
    rax = t60;

    // 0x141579175: sub rax, qword ptr [rbp - 0x10]
    rax = t61;

    // 0x141579179: sub rax, r14
    rax = v5369;

    // 0x14157917c: sub rax, r13
    rax = v5377;

    // 0x141579189: add r8, rax
    r8 = t62;

    // 0x141579196: mov rsi, rdi
    rsi = v4908;

    // 0x1415791a0: mov rdx, rsi
    rdx = v5414;

    // 0x1415791a7: mov r12, rsi
    r12 = v5414;

    // 0x1415791c5: mov rsi, rdi
    rsi = v4908;

    // 0x1415791cf: mov rdx, rsi
    rdx = v5469;

    // 0x1415791d6: mov r9, rsi
    r9 = v5469;

    // 0x141579204: mov r9, rdi
    r9 = v4908;

    // 0x14157920e: mov rdx, r9
    rdx = v5540;

    // 0x141579215: mov r10, r9
    r10 = v5540;

    // 0x14157924d: mov r9, rdi
    r9 = v4908;

    // 0x141579257: mov rdx, r9
    rdx = v5624;

    // 0x14157925e: mov r10, r9
    r10 = v5624;

    // 0x141579292: mov r9, rcx
    r9 = v5698;

    // 0x1415792a3: mov rcx, rdi
    rcx = v4908;

    // 0x1415792ad: mov rdx, rcx
    rdx = v5729;

    // 0x1415792b4: mov rdi, rcx
    rdi = v5729;

    // 0x1415792b7: mov rsi, rcx
    rsi = v5729;

    // 0x1415792d2: mov rax, rdi
    rax = v5775;

    // 0x1415792d5: sub rax, r15
    rax = t63;

    // 0x1415792d8: sub rax, qword ptr [rbp - 0x10]
    rax = t64;

    // 0x1415792dc: sub rax, r14
    rax = v5803;

    // 0x1415792df: sub rax, r13
    rax = v5811;

    // 0x1415792e2: sub rax, r8
    rax = v5819;

    // 0x1415792ef: add rcx, rax
    rcx = t65;

    // 0x1415792f2: add r15, qword ptr [rbp - 0x78]
    r15 = t66;

    // 0x1415792f6: add r15, qword ptr [rbp - 0xb0]
    r15 = t67;

    // 0x1415792fd: add r15, r13
    r15 = v5853;

    // 0x141579300: add r15, r8
    r15 = v5861;

    // 0x14157930d: add rax, r15
    rax = t68;

    // 0x141579314: add rax, rcx
    rax = v5879;

    // 0x141579320: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3316;

    // 0x141579342: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3342;

    // 0x14157935a: add r12, qword ptr [rbp - 0x20]
    r12 = t69;

    // 0x14157935e: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3223;

    // 0x141579365: sub r9, r12
    r9 = t70;

    // 0x141579372: add r9, rsi
    r9 = t71;

    // 0x14157937b: mov rcx, rbx
    rcx = v6011;

    // 0x14157937e: or rcx, qword ptr [rbp - 0x30]
    rcx = v4796;

    // 0x14157939f: mov rdx, rax
    rdx = v6067;

    // 0x1415793a6: or r8, rdx
    r8 = v5952;

    // 0x1415793f0: mov r8, rdi
    r8 = v6184;

    // 0x1415793f7: or rdx, r8
    rdx = v6194;

    // 0x14157942b: btr rdx, 0x3f
    rdx = v6210;

    // 0x141579430: sub rdx, r12
    rdx = t72;

    // 0x141579433: add rdx, rax
    rdx = v6306;

    // 0x141579436: sub rdx, rcx
    rdx = v6314;

    // 0x141579443: add rdx, rax
    rdx = t73;

    // 0x141579446: sub r9, rcx
    r9 = v6001;

    // 0x141579449: add rcx, r12
    rcx = v5981;

    // 0x14157944c: mov rax, rdx
    rax = v6332;

    // 0x14157944f: mov r15, qword ptr [rbp - 0x88]
    r15 = v5140;

    // 0x14157945a: sub r9, rax
    r9 = v6340;

    // 0x14157945d: sub rdx, rax
    rdx = v6332;

    // 0x141579460: add rcx, rax
    rcx = v6348;

    // 0x141579463: mov r13, qword ptr [rbp - 0x80]
    r13 = v5312;

    // 0x14157946b: sub rdx, r9
    rdx = v6372;

    // 0x14157946e: add rcx, r9
    rcx = v6380;

    // 0x14157947b: add rax, rcx
    rax = t74;

    // 0x14157947e: mov r8, qword ptr [rbp - 0x28]
    r8 = v5698;

    // 0x141579486: add rax, rdx
    rax = v6412;

    // 0x141579489: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3236;

    // 0x14157948d: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3290;

    // 0x141579494: sub rcx, rdx
    rcx = t75;

    // 0x141579497: or rbx, r15
    rbx = v6358;

    // 0x14157949a: or rbx, r8
    rbx = v6420;

    // 0x14157949d: or rbx, r13
    rbx = v6388;

    // 0x1415794a0: mov r10, qword ptr [rbp - 0x30]
    r10 = v4796;

    // 0x1415794a4: or rbx, r10
    rbx = v6467;

    // 0x1415794ab: add rbx, rdx
    rbx = v6436;

    // 0x1415794ae: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3903;

    // 0x1415794bc: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3264;

    // 0x1415794c3: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3249;

    // 0x1415794ca: sub rsi, rdi
    rsi = t76;

    // 0x1415794e5: mov r11, qword ptr [rbp - 0x38]
    r11 = v3342;

    // 0x1415794f9: or r9, qword ptr [rbp - 0x90]
    r9 = t77;

    // 0x141579500: imul rsi, r9
    rsi = t78;

    // 0x141579504: mov r12, r9
    r12 = v6546;

    // 0x14157950b: add rdi, rsi
    rdi = t79;

    // 0x14157950e: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3277;

    // 0x141579512: sub rcx, rdi
    rcx = t80;

    // 0x141579515: add r14, rcx
    r14 = t81;

    // 0x141579521: mov r8, qword ptr [rbp - 0x18]
    r8 = v3316;

    // 0x141579525: mov rdx, r8
    rdx = v6613;

    // 0x14157952b: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4604;

    // 0x141579532: imul r14, r9
    r14 = v6588;

    // 0x141579536: add rsi, r14
    rsi = t82;

    // 0x141579539: sub rdx, rdi
    rdx = t83;

    // 0x14157953c: sub rdx, r14
    rdx = t84;

    // 0x14157953f: add r14, rdi
    r14 = t85;

    // 0x141579542: neg rsi
    rsi = t86;

    // 0x141579545: mov rcx, rsi
    rcx = v6662;

    // 0x14157954c: sub rdx, rcx
    rdx = v6646;

    // 0x14157954f: sub rsi, rcx
    rsi = v6662;

    // 0x141579552: add r14, rcx
    r14 = v6654;

    // 0x141579555: mov rcx, rdx
    rcx = v6676;

    // 0x141579558: mov r10, r15
    r10 = v6358;

    // 0x14157955f: sub rsi, rcx
    rsi = v6684;

    // 0x141579562: sub rdx, rcx
    rdx = v6676;

    // 0x141579565: add r14, rcx
    r14 = v6692;

    // 0x141579568: mov rcx, rsi
    rcx = v6708;

    // 0x14157956f: sub rdx, rcx
    rdx = v6716;

    // 0x141579572: add r14, rcx
    r14 = v6724;

    // 0x141579575: mov r15, qword ptr [rbp - 0x28]
    r15 = v5698;

    // 0x14157957d: add r14, rdx
    r14 = v6746;

    // 0x14157959d: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5246;

    // 0x1415795b2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3093;

    // 0x1415795b9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5891;

    // 0x1415795cf: setne al
    rax = t87;

    // 0x1415795d2: or al, byte ptr [rbp - 0x68]
    rax = t87;

    // 0x1415795d8: or rax, r15
    rax = v6857;

    // 0x1415795db: imul rax, rdx
    rax = v6776;

    // 0x1415795f6: mov rbx, r8
    rbx = v6613;

    // 0x1415795f9: mov rax, r8
    rax = v6613;

    // 0x1415795fc: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3303;

    // 0x141579603: sub rax, rdx
    rax = t88;

    // 0x141579606: imul rax, r12
    rax = t89;

    // 0x141579614: mov rsi, r11
    rsi = v6527;

    // 0x14157961a: sub rcx, rdx
    rcx = t90;

    // 0x14157961d: sub rcx, rax
    rcx = t91;

    // 0x14157962a: add r11, rcx
    r11 = t92;

    // 0x14157962d: imul r11, r9
    r11 = v6946;

    // 0x141579631: add r11, rax
    r11 = t93;

    // 0x141579641: mov r8, rsi
    r8 = v6919;

    // 0x141579644: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2831;

    // 0x141579658: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3925;

    // 0x141579660: mov rdx, rbx
    rdx = v6899;

    // 0x14157966a: sub rdx, rsi
    rdx = v7005;

    // 0x141579687: add rax, rsi
    rax = v6968;

    // 0x14157968d: mov r8, qword ptr [rbp - 0x90]
    r8 = v4243;

    // 0x141579694: imul rbx, r8
    rbx = t94;

    // 0x141579698: sub rdx, rbx
    rdx = t95;

    // 0x1415796a9: add r12, rdx
    r12 = t96;

    // 0x1415796ac: mov rax, qword ptr [rbp - 0x78]
    rax = v3210;

    // 0x1415796ba: mov rcx, r12
    rcx = v7094;

    // 0x1415796c5: sub rax, rsi
    rax = v7112;

    // 0x1415796c8: sub rax, rbx
    rax = t97;

    // 0x1415796cb: sub rax, rcx
    rax = v7145;

    // 0x1415796d8: add rcx, rax
    rcx = t98;

    // 0x1415796df: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3251;

    // 0x1415796e6: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3797;

    // 0x1415796fd: mov rdx, rdi
    rdx = v6997;

    // 0x141579704: mov rdi, qword ptr [rbp - 0x108]
    rdi = v4330;

    // 0x14157970b: sub rdi, rcx
    rdi = t99;

    // 0x14157970e: sub rdi, rax
    rdi = v7212;

    // 0x14157971b: add r15, rdi
    r15 = t100;

    // 0x14157971e: imul r15, r8
    r15 = t101;

    // 0x141579722: add r15, rax
    r15 = v7238;

    // 0x14157972c: sub rcx, r15
    rcx = t102;

    // 0x141579737: mov r13, r10
    r13 = v6702;

    // 0x14157973a: mov rax, qword ptr [rbp - 0x48]
    rax = v5775;

    // 0x14157973e: sub rax, r15
    rax = t103;

    // 0x141579741: sub rax, rcx
    rax = v7279;

    // 0x14157974e: add rcx, rax
    rcx = t104;

    // 0x141579755: mov rcx, rdx
    rcx = v7204;

    // 0x141579758: or rcx, r8
    rcx = v7067;

    // 0x141579769: imul rax, rcx
    rax = t105;

    // 0x141579777: add rbx, rax
    rbx = t106;

    // 0x14157977a: imul rbx, r9
    rbx = v7344;

    // 0x14157977e: sub rax, rbx
    rax = t107;

    // 0x14157978b: add r10, rax
    r10 = t108;

    // 0x14157978e: mov r14, qword ptr [rbp - 0x30]
    r14 = v4796;

    // 0x141579796: sub rax, r10
    rax = v7356;

    // 0x1415797a3: add rdi, rax
    rdi = t109;

    // 0x1415797aa: sub rax, rdi
    rax = v7380;

    // 0x1415797b7: add rdx, rax
    rdx = t110;

    // 0x1415797ba: mov r8, qword ptr [rbp - 0x80]
    r8 = v5312;

    // 0x1415797c2: sub rax, rdx
    rax = v7402;

    // 0x1415797cf: add r9, rax
    r9 = t111;

    // 0x1415797d2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7163;

    // 0x1415797de: mov rax, r8
    rax = v7420;

    // 0x1415797e1: mov r8, qword ptr [rbp - 0x60]
    r8 = v7122;

    // 0x1415797e5: sub r12, r8
    r12 = v7094;

    // 0x1415797e8: sub r12, rcx
    r12 = v7465;

    // 0x1415797eb: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5698;

    // 0x1415797f3: mov r13, qword ptr [rbp - 0x18]
    r13 = v7297;

    // 0x141579803: or rcx, qword ptr [rbp - 0x88]
    rcx = v5140;

    // 0x14157980a: or rax, rcx
    rax = v7508;

    // 0x14157980d: or rax, r14
    rax = v7374;

    // 0x141579810: mov r14, qword ptr [rbp - 0xa0]
    r14 = v3303;

    // 0x141579817: add r14, r11
    r14 = t112;

    // 0x14157981a: neg r11
    r11 = t113;

    // 0x141579821: add r11, r14
    r11 = v7531;

    // 0x141579824: mov r14, qword ptr [rbp - 0x98]
    r14 = v3093;

    // 0x141579832: add rsi, qword ptr [rbp - 0x40]
    rsi = v6979;

    // 0x141579836: add rsi, qword ptr [rbp - 0x68]
    rsi = t114;

    // 0x14157983a: add rsi, r8
    rsi = v7580;

    // 0x14157983d: add rsi, qword ptr [rbp - 0x20]
    rsi = v7588;

    // 0x14157984b: add rax, rsi
    rax = t115;

    // 0x14157984e: add rax, r12
    rax = v7606;

    // 0x141579862: mov r11, qword ptr [rbp - 0x38]
    r11 = v3342;

    // 0x141579873: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3251;

    // 0x141579880: imul rsi, qword ptr [rbp - 0x50]
    rsi = t116;

    // 0x141579892: sub rax, rsi
    rax = t117;

    // 0x14157989f: add r11, rax
    r11 = t118;

    // 0x1415798b0: add rax, rsi
    rax = t119;

    // 0x1415798b3: add rax, r11
    rax = v7701;

    // 0x1415798bd: mov rax, qword ptr [rbp - 0x78]
    rax = v3210;

    // 0x1415798c4: add rax, r15
    rax = t120;

    // 0x1415798c7: add rax, qword ptr [rbp - 0x58]
    rax = v7738;

    // 0x1415798cb: mov rcx, rax
    rcx = v7746;

    // 0x1415798d8: add rax, rcx
    rax = t121;

    // 0x1415798db: add rax, qword ptr [rbp - 0x18]
    rax = v7758;

    // 0x1415798e6: mov r12, r14
    r12 = v7559;

    // 0x1415798f3: imul rax, qword ptr [rbp - 0x70]
    rax = t122;

    // 0x1415798f8: add rax, r8
    rax = t123;

    // 0x1415798fb: add rax, rbx
    rax = t124;

    // 0x1415798fe: add rax, r10
    rax = v7801;

    // 0x141579901: add rax, rdi
    rax = v7809;

    // 0x141579904: add rax, rdx
    rax = v7817;

    // 0x141579907: add rax, r9
    rax = v7825;

    // 0x141579914: add rcx, rax
    rcx = t125;

    // 0x141579917: add rcx, qword ptr [rbp - 0x10]
    rcx = t126;

    // 0x141579922: pop rbp
    rbp = v2057;

    // 0x14040d9ad: mov rsp, r12
    rsp = v7785;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6426;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6480;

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
    r9 = v6760;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6880;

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
    rdx = v7551;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14040d9bd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t127;
    *(uint8_t*)0x7fff001fee4e = t128;
    *(uint8_t*)0x7fff001fee4d = t129;
    *(uint8_t*)0x7fff001fee4c = t130;
    *(uint8_t*)0x7fff001fee4b = t131;
    *(uint8_t*)0x7fff001fee4a = t132;
    *(uint8_t*)0x7fff001fee49 = t133;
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
    *(uint8_t*)0x7fff001fee77 = t134;
    *(uint8_t*)0x7fff001fee76 = t135;
    *(uint8_t*)0x7fff001fee75 = t136;
    *(uint8_t*)0x7fff001fee74 = t137;
    *(uint8_t*)0x7fff001fee73 = t138;
    *(uint8_t*)0x7fff001fee72 = t139;
    *(uint8_t*)0x7fff001fee71 = t140;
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
    *(uint8_t*)0x7fff001fee97 = t141;
    *(uint8_t*)0x7fff001fee96 = t142;
    *(uint8_t*)0x7fff001fee95 = t143;
    *(uint8_t*)0x7fff001fee94 = t144;
    *(uint8_t*)0x7fff001fee93 = t145;
    *(uint8_t*)0x7fff001fee92 = t146;
    *(uint8_t*)0x7fff001fee91 = t147;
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
    *(uint8_t*)0x7fff001feecf = t148;
    *(uint8_t*)0x7fff001feece = t149;
    *(uint8_t*)0x7fff001feecd = t150;
    *(uint8_t*)0x7fff001feecc = t151;
    *(uint8_t*)0x7fff001feecb = t152;
    *(uint8_t*)0x7fff001feeca = t153;
    *(uint8_t*)0x7fff001feec9 = t154;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t155;
    *(uint8_t*)0x7fff001fee26 = t156;
    *(uint8_t*)0x7fff001fee25 = t157;
    *(uint8_t*)0x7fff001fee24 = t158;
    *(uint8_t*)0x7fff001fee23 = t159;
    *(uint8_t*)0x7fff001fee22 = t160;
    *(uint8_t*)0x7fff001fee21 = t161;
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
    *(uint8_t*)0x7fff001fef2f = t162;
    *(uint8_t*)0x7fff001fef2e = t163;
    *(uint8_t*)0x7fff001fef2d = t164;
    *(uint8_t*)0x7fff001fef2c = t165;
    *(uint8_t*)0x7fff001fef2b = t166;
    *(uint8_t*)0x7fff001fef2a = t167;
    *(uint8_t*)0x7fff001fef29 = t168;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t169;
    *(uint8_t*)0x7fff001fef3e = t170;
    *(uint8_t*)0x7fff001fef3d = t171;
    *(uint8_t*)0x7fff001fef3c = t172;
    *(uint8_t*)0x7fff001fef3b = t173;
    *(uint8_t*)0x7fff001fef3a = t174;
    *(uint8_t*)0x7fff001fef39 = t175;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t176;
    *(uint8_t*)0x7fff001fef46 = t177;
    *(uint8_t*)0x7fff001fef45 = t178;
    *(uint8_t*)0x7fff001fef44 = t179;
    *(uint8_t*)0x7fff001fef43 = t180;
    *(uint8_t*)0x7fff001fef42 = t181;
    *(uint8_t*)0x7fff001fef41 = t182;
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
    *(uint8_t*)0x7fff001fef67 = t183;
    *(uint8_t*)0x7fff001fef66 = t184;
    *(uint8_t*)0x7fff001fef65 = t185;
    *(uint8_t*)0x7fff001fef64 = t186;
    *(uint8_t*)0x7fff001fef63 = t187;
    *(uint8_t*)0x7fff001fef62 = t188;
    *(uint8_t*)0x7fff001fef61 = t189;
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
    *(uint8_t*)0x7fff001fef97 = t190;
    *(uint8_t*)0x7fff001fef96 = t191;
    *(uint8_t*)0x7fff001fef95 = t192;
    *(uint8_t*)0x7fff001fef94 = t193;
    *(uint8_t*)0x7fff001fef93 = t194;
    *(uint8_t*)0x7fff001fef92 = t195;
    *(uint8_t*)0x7fff001fef91 = t196;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t197;
    *(uint8_t*)0x7fff001fef9e = t198;
    *(uint8_t*)0x7fff001fef9d = t199;
    *(uint8_t*)0x7fff001fef9c = t200;
    *(uint8_t*)0x7fff001fef9b = t201;
    *(uint8_t*)0x7fff001fef9a = t202;
    *(uint8_t*)0x7fff001fef99 = t203;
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
    *(uint8_t*)0x7fff001fefb7 = t204;
    *(uint8_t*)0x7fff001fefb6 = t205;
    *(uint8_t*)0x7fff001fefb5 = t206;
    *(uint8_t*)0x7fff001fefb4 = t207;
    *(uint8_t*)0x7fff001fefb3 = t208;
    *(uint8_t*)0x7fff001fefb2 = t209;
    *(uint8_t*)0x7fff001fefb1 = t210;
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

    // 0x140469031: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141263c19: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141263c27: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141263c39: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141263c4b: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141263c60: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = 0xab;
    *(uint8_t*)0x7fff001feff6 = 0x84;
    *(uint8_t*)0x7fff001feff5 = 0x44;
    *(uint8_t*)0x7fff001feff4 = 0xbe;
    *(uint8_t*)0x7fff001feff3 = 0xff;
    *(uint8_t*)0x7fff001feff2 = 0x50;
    *(uint8_t*)0x7fff001feff1 = 0xa8;
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141578901: push rbp
    *(uint8_t*)0x7fff001fee37 = t183;
    *(uint8_t*)0x7fff001fee36 = t184;
    *(uint8_t*)0x7fff001fee35 = t185;
    *(uint8_t*)0x7fff001fee34 = t186;
    *(uint8_t*)0x7fff001fee33 = t187;
    *(uint8_t*)0x7fff001fee32 = t188;
    *(uint8_t*)0x7fff001fee31 = t189;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141578933: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf91a44f7c1e3c0c1;

    // 0x141578944: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf91a44f7c1e3c0c2;

    // 0x141578961: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8f8e09e604fab1a;

    // 0x141578968: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x141578975: cmp r9, rax
    *(bytes<0>*)<sym> = 0x8f8e09e604fab19;

    // 0x14157898b: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v2831;

    // 0x1415789c0: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v2874;

    // 0x1415789da: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x44;

    // 0x141578a2b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3139;

    // 0x141578a45: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v3093;

    // 0x141578a53: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3183;

    // 0x141578a60: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x7d;
    *(uint8_t*)0x7fff001fedbe = 0x8b;
    *(uint8_t*)0x7fff001fedbd = 0xf8;
    *(uint8_t*)0x7fff001fedbc = 0x6b;
    *(uint8_t*)0x7fff001fedbb = 0xeb;
    *(uint8_t*)0x7fff001fedba = 0xb4;
    *(uint8_t*)0x7fff001fedb9 = 0x34;
    *(uint64_t*)0x7fff001fedb8 = v3210;

    // 0x141578a68: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t211;
    *(uint8_t*)0x7fff001fed3e = t212;
    *(uint8_t*)0x7fff001fed3d = t213;
    *(uint8_t*)0x7fff001fed3c = t214;
    *(uint8_t*)0x7fff001fed3b = t215;
    *(uint8_t*)0x7fff001fed3a = t216;
    *(uint8_t*)0x7fff001fed39 = t217;
    *(uint64_t*)0x7fff001fed38 = v3223;

    // 0x141578a73: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t218;
    *(uint8_t*)0x7fff001fede6 = t219;
    *(uint8_t*)0x7fff001fede5 = t220;
    *(uint8_t*)0x7fff001fede4 = t221;
    *(uint8_t*)0x7fff001fede3 = t222;
    *(uint8_t*)0x7fff001fede2 = t223;
    *(uint8_t*)0x7fff001fede1 = t224;
    *(uint64_t*)0x7fff001fede0 = v3236;

    // 0x141578a82: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3251;

    // 0x141578a90: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t225;
    *(uint8_t*)0x7fff001fed1e = t226;
    *(uint8_t*)0x7fff001fed1d = t227;
    *(uint8_t*)0x7fff001fed1c = t228;
    *(uint8_t*)0x7fff001fed1b = t229;
    *(uint8_t*)0x7fff001fed1a = t230;
    *(uint8_t*)0x7fff001fed19 = t231;
    *(uint64_t*)0x7fff001fed18 = v3264;

    // 0x141578a9e: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t232;
    *(uint8_t*)0x7fff001fee16 = t233;
    *(uint8_t*)0x7fff001fee15 = t234;
    *(uint8_t*)0x7fff001fee14 = t235;
    *(uint8_t*)0x7fff001fee13 = t236;
    *(uint8_t*)0x7fff001fee12 = t237;
    *(uint8_t*)0x7fff001fee11 = t238;
    *(uint64_t*)0x7fff001fee10 = v3277;

    // 0x141578aa9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t239;
    *(uint8_t*)0x7fff001fed26 = t240;
    *(uint8_t*)0x7fff001fed25 = t241;
    *(uint8_t*)0x7fff001fed24 = t242;
    *(uint8_t*)0x7fff001fed23 = t243;
    *(uint8_t*)0x7fff001fed22 = t244;
    *(uint8_t*)0x7fff001fed21 = t245;
    *(uint64_t*)0x7fff001fed20 = v3290;

    // 0x141578ab7: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t246;
    *(uint8_t*)0x7fff001fed96 = t247;
    *(uint8_t*)0x7fff001fed95 = t248;
    *(uint8_t*)0x7fff001fed94 = t249;
    *(uint8_t*)0x7fff001fed93 = t250;
    *(uint8_t*)0x7fff001fed92 = t251;
    *(uint8_t*)0x7fff001fed91 = t252;
    *(uint64_t*)0x7fff001fed90 = v3303;

    // 0x141578ac5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3316;

    // 0x141578ada: mov dword ptr [rcx + r8], eax
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x60;
    *(uint32_t*)0x7fff001ff028 = 0x60;

    // 0x141578b27: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x3;
    *(uint32_t*)0x7fff001ff020 = 0x3;

    // 0x141578b37: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xab;
    *(uint8_t*)0x7fff001fedfe = 0x84;
    *(uint8_t*)0x7fff001fedfd = 0x44;
    *(uint8_t*)0x7fff001fedfc = 0xbe;
    *(uint8_t*)0x7fff001fedfb = 0xff;
    *(uint8_t*)0x7fff001fedfa = 0x50;
    *(uint8_t*)0x7fff001fedf9 = 0xa8;
    *(uint64_t*)0x7fff001fedf8 = v3342;

    // 0x141578b5c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3469;

    // 0x141578c3a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0xa1;
    *(uint8_t*)0x7fff001fed46 = 0x20;
    *(uint8_t*)0x7fff001fed45 = 0xe8;
    *(uint8_t*)0x7fff001fed44 = 0xed;
    *(uint8_t*)0x7fff001fed43 = 0x23;
    *(uint8_t*)0x7fff001fed42 = 0x4b;
    *(uint8_t*)0x7fff001fed41 = 0xc9;
    *(uint64_t*)0x7fff001fed40 = v3741;

    // 0x141578c58: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x3e;
    *(uint8_t*)0x7fff001fed36 = 0xa1;
    *(uint8_t*)0x7fff001fed35 = 0x2e;
    *(uint8_t*)0x7fff001fed34 = 0x8b;
    *(uint8_t*)0x7fff001fed33 = 0x46;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0x85;
    *(uint64_t*)0x7fff001fed30 = v3779;

    // 0x141578c62: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0xf3;
    *(uint8_t*)0x7fff001fed16 = 0xb4;
    *(uint8_t*)0x7fff001fed15 = 0x68;
    *(uint8_t*)0x7fff001fed14 = 0xbb;
    *(uint8_t*)0x7fff001fed13 = 0x83;
    *(uint8_t*)0x7fff001fed12 = 0xfe;
    *(uint8_t*)0x7fff001fed11 = 0x43;
    *(uint64_t*)0x7fff001fed10 = v3797;

    // 0x141578cbc: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x41;
    *(uint8_t*)0x7fff001fed4e = 0x92;
    *(uint8_t*)0x7fff001fed4d = 0x59;
    *(uint8_t*)0x7fff001fed4c = 0x1e;
    *(uint8_t*)0x7fff001fed4b = 0xc0;
    *(uint8_t*)0x7fff001fed4a = 0xba;
    *(uint8_t*)0x7fff001fed49 = 0x40;
    *(uint64_t*)0x7fff001fed48 = v3903;

    // 0x141578cd1: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3925;

    // 0x141578cf8: mov ecx, esi
    *(bytes<0>*)<sym> = t253;

    // 0x141578d27: mov ecx, esi
    *(bytes<0>*)<sym> = t254;

    // 0x141578d66: mov ecx, esi
    *(bytes<0>*)<sym> = t255;

    // 0x141578db1: mov ecx, esi
    *(bytes<0>*)<sym> = t256;

    // 0x141578dca: cmp r12, rax
    *(bytes<0>*)<sym> = t257;

    // 0x141578dd5: and eax, ebx
    *(bytes<0>*)<sym> = t258;

    // 0x141578dda: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t259;
    *(uint8_t*)0x7fff001feda6 = t260;
    *(uint8_t*)0x7fff001feda5 = t261;
    *(uint8_t*)0x7fff001feda4 = t262;
    *(uint8_t*)0x7fff001feda3 = t263;
    *(uint8_t*)0x7fff001feda2 = t264;
    *(uint8_t*)0x7fff001feda1 = t265;
    *(uint64_t*)0x7fff001feda0 = v4243;

    // 0x141578deb: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t266;
    *(uint8_t*)0x7fff001fed56 = t267;
    *(uint8_t*)0x7fff001fed55 = t268;
    *(uint8_t*)0x7fff001fed54 = t269;
    *(uint8_t*)0x7fff001fed53 = t270;
    *(uint8_t*)0x7fff001fed52 = t271;
    *(uint8_t*)0x7fff001fed51 = t272;
    *(uint64_t*)0x7fff001fed50 = v3249;

    // 0x141578e0b: mov ecx, esi
    *(bytes<0>*)<sym> = t273;

    // 0x141578e1a: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t274;
    *(uint8_t*)0x7fff001fed2e = t275;
    *(uint8_t*)0x7fff001fed2d = t276;
    *(uint8_t*)0x7fff001fed2c = t277;
    *(uint8_t*)0x7fff001fed2b = t278;
    *(uint8_t*)0x7fff001fed2a = t279;
    *(uint8_t*)0x7fff001fed29 = t280;
    *(uint64_t*)0x7fff001fed28 = v4330;

    // 0x141578f07: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4604;

    // 0x141578f5a: mov qword ptr [rcx + r11], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v4382;

    // 0x141578f7a: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcd1b2c25a74188b9;

    // 0x141578faf: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4796;

    // 0x141578fc3: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = t281;
    *(uint8_t*)0x7fff001fee26 = t282;
    *(uint8_t*)0x7fff001fee25 = t283;
    *(uint8_t*)0x7fff001fee24 = t284;
    *(uint8_t*)0x7fff001fee23 = t285;
    *(uint8_t*)0x7fff001fee22 = t286;
    *(uint8_t*)0x7fff001fee21 = t287;
    *(uint64_t*)0x7fff001fee20 = v4636;

    // 0x141578fdf: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t288;
    *(uint8_t*)0x7fff001fed86 = t289;
    *(uint8_t*)0x7fff001fed85 = t290;
    *(uint8_t*)0x7fff001fed84 = t291;
    *(uint8_t*)0x7fff001fed83 = t292;
    *(uint8_t*)0x7fff001fed82 = t293;
    *(uint8_t*)0x7fff001fed81 = t294;
    *(uint64_t*)0x7fff001fed80 = v4875;

    // 0x141579093: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0xb6;
    *(uint8_t*)0x7fff001fed76 = 0xf3;
    *(uint8_t*)0x7fff001fed75 = 0x6a;
    *(uint8_t*)0x7fff001fed74 = 0xb;
    *(uint8_t*)0x7fff001fed73 = 0x14;
    *(uint8_t*)0x7fff001fed72 = 0x74;
    *(uint8_t*)0x7fff001fed71 = 0x1b;
    *(uint64_t*)0x7fff001fed70 = v5073;

    // 0x1415790b1: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x51;
    *(uint8_t*)0x7fff001fed6e = 0x82;
    *(uint8_t*)0x7fff001fed6d = 0xfd;
    *(uint8_t*)0x7fff001fed6c = 0xb0;
    *(uint8_t*)0x7fff001fed6b = 0xb7;
    *(uint8_t*)0x7fff001fed6a = 0x25;
    *(uint8_t*)0x7fff001fed69 = 0xaa;
    *(uint64_t*)0x7fff001fed68 = v5111;

    // 0x1415790c6: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5140;

    // 0x141579120: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x9f;
    *(uint8_t*)0x7fff001fed7e = 0xb0;
    *(uint8_t*)0x7fff001fed7d = 0x40;
    *(uint8_t*)0x7fff001fed7c = 0x3f;
    *(uint8_t*)0x7fff001fed7b = 0x2a;
    *(uint8_t*)0x7fff001fed7a = 0xd8;
    *(uint8_t*)0x7fff001fed79 = 0x62;
    *(uint64_t*)0x7fff001fed78 = v5246;

    // 0x14157915a: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5312;

    // 0x141579168: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = 0x1b;
    *(uint8_t*)0x7fff001fed66 = 0x17;
    *(uint8_t*)0x7fff001fed65 = 0x64;
    *(uint8_t*)0x7fff001fed64 = 0x1a;
    *(uint8_t*)0x7fff001fed63 = 0x53;
    *(uint8_t*)0x7fff001fed62 = 0xbf;
    *(uint8_t*)0x7fff001fed61 = 0x6a;
    *(uint64_t*)0x7fff001fed60 = v5341;

    // 0x141579282: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe9171733a6b759c7;

    // 0x141579295: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5698;

    // 0x1415792ce: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x72;
    *(uint8_t*)0x7fff001fedee = 0xd1;
    *(uint8_t*)0x7fff001feded = 0xc9;
    *(uint8_t*)0x7fff001fedec = 0x8a;
    *(uint8_t*)0x7fff001fedeb = 0x65;
    *(uint8_t*)0x7fff001fedea = 0x69;
    *(uint8_t*)0x7fff001fede9 = 0xc3;
    *(uint64_t*)0x7fff001fede8 = v5775;

    // 0x141579317: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t295;
    *(uint8_t*)0x7fff001fee26 = t296;
    *(uint8_t*)0x7fff001fee25 = t297;
    *(uint8_t*)0x7fff001fee24 = t298;
    *(uint8_t*)0x7fff001fee23 = t299;
    *(uint8_t*)0x7fff001fee22 = t300;
    *(uint8_t*)0x7fff001fee21 = t301;
    *(uint64_t*)0x7fff001fee20 = v5891;

    // 0x141579389: cmp eax, edx
    *(bytes<0>*)<sym> = 0x13e528;

    // 0x141579392: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xffe80001;

    // 0x1415793c1: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xfffffe1d;

    // 0x1415793c8: setbe byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x14157940e: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141579416: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141579507: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t302;
    *(uint8_t*)0x7fff001fede6 = t303;
    *(uint8_t*)0x7fff001fede5 = t304;
    *(uint8_t*)0x7fff001fede4 = t305;
    *(uint8_t*)0x7fff001fede3 = t306;
    *(uint8_t*)0x7fff001fede2 = t307;
    *(uint8_t*)0x7fff001fede1 = t308;
    *(uint64_t*)0x7fff001fede0 = v6546;

    // 0x1415795bd: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t309;
    *(uint8_t*)0x7fff001fee46 = t310;
    *(uint8_t*)0x7fff001fee45 = t311;
    *(uint8_t*)0x7fff001fee44 = t312;
    *(uint8_t*)0x7fff001fee43 = t313;
    *(uint8_t*)0x7fff001fee42 = t314;
    *(uint8_t*)0x7fff001fee41 = t315;
    *(uint64_t*)0x7fff001fee40 = v6802;

    // 0x1415795c0: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
    *(uint64_t*)0x7fff001fee48 = v6426;

    // 0x1415795c4: mov qword ptr [rsi + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t323;
    *(uint8_t*)0x7fff001fee76 = t324;
    *(uint8_t*)0x7fff001fee75 = t325;
    *(uint8_t*)0x7fff001fee74 = t326;
    *(uint8_t*)0x7fff001fee73 = t327;
    *(uint8_t*)0x7fff001fee72 = t328;
    *(uint8_t*)0x7fff001fee71 = t329;
    *(uint64_t*)0x7fff001fee70 = v6480;

    // 0x1415795c8: mov qword ptr [rsi + 0xe8], r14
    *(uint8_t*)0x7fff001fef2f = t330;
    *(uint8_t*)0x7fff001fef2e = t331;
    *(uint8_t*)0x7fff001fef2d = t332;
    *(uint8_t*)0x7fff001fef2c = t333;
    *(uint8_t*)0x7fff001fef2b = t334;
    *(uint8_t*)0x7fff001fef2a = t335;
    *(uint8_t*)0x7fff001fef29 = t336;
    *(uint64_t*)0x7fff001fef28 = v6760;

    // 0x1415795ef: mov qword ptr [rsi + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6880;

    // 0x141579666: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x2b;
    *(uint8_t*)0x7fff001fedf6 = 0x3b;
    *(uint8_t*)0x7fff001fedf5 = 0xd;
    *(uint8_t*)0x7fff001fedf4 = 0xc1;
    *(uint8_t*)0x7fff001fedf3 = 0x8;
    *(uint8_t*)0x7fff001fedf2 = 0xf5;
    *(uint8_t*)0x7fff001fedf1 = 0x5;
    *(uint64_t*)0x7fff001fedf0 = v6979;

    // 0x14157969b: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = t337;
    *(uint8_t*)0x7fff001fedce = t338;
    *(uint8_t*)0x7fff001fedcd = t339;
    *(uint8_t*)0x7fff001fedcc = t340;
    *(uint8_t*)0x7fff001fedcb = t341;
    *(uint8_t*)0x7fff001fedca = t342;
    *(uint8_t*)0x7fff001fedc9 = t343;
    *(uint64_t*)0x7fff001fedc8 = v7069;

    // 0x1415796c1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7122;

    // 0x1415796db: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t344;
    *(uint8_t*)0x7fff001fee16 = t345;
    *(uint8_t*)0x7fff001fee15 = t346;
    *(uint8_t*)0x7fff001fee14 = t347;
    *(uint8_t*)0x7fff001fee13 = t348;
    *(uint8_t*)0x7fff001fee12 = t349;
    *(uint8_t*)0x7fff001fee11 = t350;
    *(uint64_t*)0x7fff001fee10 = v7163;

    // 0x141579733: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7260;

    // 0x141579751: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t351;
    *(uint8_t*)0x7fff001fee1e = t352;
    *(uint8_t*)0x7fff001fee1d = t353;
    *(uint8_t*)0x7fff001fee1c = t354;
    *(uint8_t*)0x7fff001fee1b = t355;
    *(uint8_t*)0x7fff001fee1a = t356;
    *(uint8_t*)0x7fff001fee19 = t357;
    *(uint64_t*)0x7fff001fee18 = v7297;

    // 0x14157975b: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t358;
    *(uint8_t*)0x7fff001fedc6 = t359;
    *(uint8_t*)0x7fff001fedc5 = t360;
    *(uint8_t*)0x7fff001fedc4 = t361;
    *(uint8_t*)0x7fff001fedc3 = t263;
    *(uint8_t*)0x7fff001fedc2 = t264;
    *(uint8_t*)0x7fff001fedc1 = t265;
    *(uint64_t*)0x7fff001fedc0 = v7318;

    // 0x1415797da: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7446;

    // 0x1415797fb: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7489;

    // 0x14157982b: mov qword ptr [r14 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t362;
    *(uint8_t*)0x7fff001fefb6 = t363;
    *(uint8_t*)0x7fff001fefb5 = t364;
    *(uint8_t*)0x7fff001fefb4 = t365;
    *(uint8_t*)0x7fff001fefb3 = t366;
    *(uint8_t*)0x7fff001fefb2 = t367;
    *(uint8_t*)0x7fff001fefb1 = t368;
    *(uint64_t*)0x7fff001fefb0 = v7551;

    // 0x141579851: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t369;
    *(uint8_t*)0x7fff001fefde = t370;
    *(uint8_t*)0x7fff001fefdd = t371;
    *(uint8_t*)0x7fff001fefdc = t372;
    *(uint8_t*)0x7fff001fefdb = t373;
    *(uint8_t*)0x7fff001fefda = t374;
    *(uint8_t*)0x7fff001fefd9 = t375;
    *(uint64_t*)0x7fff001fefd8 = v7614;

    // 0x1415798b6: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t376;
    *(uint8_t*)0x7fff001fefe6 = t377;
    *(uint8_t*)0x7fff001fefe5 = t378;
    *(uint8_t*)0x7fff001fefe4 = t379;
    *(uint8_t*)0x7fff001fefe3 = t380;
    *(uint8_t*)0x7fff001fefe2 = t381;
    *(uint8_t*)0x7fff001fefe1 = t382;
    *(uint64_t*)0x7fff001fefe0 = v7709;

    // 0x1415798df: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t383;
    *(uint8_t*)0x7fff001fefee = t384;
    *(uint8_t*)0x7fff001fefed = t385;
    *(uint8_t*)0x7fff001fefec = t386;
    *(uint8_t*)0x7fff001fefeb = t387;
    *(uint8_t*)0x7fff001fefea = t388;
    *(uint8_t*)0x7fff001fefe9 = t389;
    *(uint64_t*)0x7fff001fefe8 = v7766;

    // 0x14040d9b0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xd9;
    *(uint64_t*)0x7fff001fee38 = 0x14040d9b5;

    // 0x14040d9bd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xd9;
    *(uint64_t*)0x7fff001feff8 = 0x14040d9c1;

    // 0x169a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
