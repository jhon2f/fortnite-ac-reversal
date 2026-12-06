# Devirtualized pseudocode — chain bdll_1803e5ca2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e5ca2` |
| seed | `0x7a84fe799a738c69` |
| insns_emulated | `733` |
| expected_insns | `6465` |
| halt_reason | `cpu_fault=3 (disasm='cvtsi2ss xmm0, rax' va=0x18040bdb1)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18040bdb1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 639 |
| raw mem_writes | 942 |
| stmts after lifting | 1581 |
| constant-only writes before fold | 964 |
| constant-only writes after fold  | 964 |
| byte-stores coalesced | 88 |
| stmts killed by DCE | 444 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.04 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x18040bda1
   rdx = 0x139dc1be52dde2e4
   r12 = 0x7fff001fee40
   r13 = 0x0
   rsp = 0x7fff001fee38
   rip = 0x18040bdb1
```

## CSE common sub-expressions

```
    t1 = (v3452 ^ v3450)
    t2 = (v3454 * v3450)
    t3 = (v3465 >> 0x3c)
    t4 = (v3474 >> 0x20)
    t5 = (v3476 >> (zext<64>(extract<7:0>(v3467)) & 0x3f))
    t6 = (v3483 ^ v3461)
    t7 = (v3502 * v3450)
    t8 = (v3515 ^ v3513)
    t9 = (v3517 * v3513)
   t10 = (v3528 >> 0x3c)
   t11 = (v3537 >> 0x20)
   t12 = (v3539 >> (zext<64>(extract<7:0>(v3530)) & 0x3f))
   t13 = (v3546 ^ v3524)
   t14 = (v3553 * v3513)
   t15 = (v3560 ^ v3509)
   t16 = (v3632 ^ v3630)
   t17 = (v3634 * v3630)
   t18 = (v3645 >> 0x3c)
   t19 = (v3654 >> 0x20)
   t20 = (v3656 >> (zext<64>(extract<7:0>(v3647)) & 0x3f))
   t21 = (v3663 ^ v3641)
   t22 = (v3670 * v3630)
   t23 = (v3677 ^ v3509)
   t24 = concat(0x0, ((v3696 == 1) ? 0x1 : 0x0))
   t25 = (v3706 ^ v3704)
   t26 = (v3708 * v3704)
   t27 = (v3719 >> 0x3c)
   t28 = (v3728 >> 0x20)
   t29 = (v3730 >> (zext<64>(extract<7:0>(v3721)) & 0x3f))
   t30 = (v3737 ^ v3715)
   t31 = (v3744 * v3704)
   t32 = (v3751 ^ v3509)
   t33 = concat(extract<63:8>(v3715), ((v3770 == 1) ? 0x1 : 0x0))
   t34 = (v3448 ^ v3925)
   t35 = (v3927 * v3925)
   t36 = (v3938 >> 0x3c)
   t37 = (v3947 >> 0x20)
   t38 = (v3949 >> (zext<64>(extract<7:0>(v3940)) & 0x3f))
   t39 = (v3956 ^ v3934)
   t40 = (v3963 * v3925)
   t41 = (v3970 ^ v3509)
   t42 = (v3994 - v3607)
   t43 = (v4021 + v4002)
   t44 = concat(0x0, (((v3696 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)))
   t45 = concat(0x0, ((((v3696 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)) & ((v3770 == 1) ? 0x1 : 0x0)))
   t46 = zext<?>(v4231)
   t47 = zext<?>(v4234)
   t48 = (v4023 * v4235)
   t49 = (v3607 + v4253)
   t50 = (v4274 - v4272)
   t51 = (v4471 - v4253)
   t52 = (v4479 - v4297)
   t53 = (v4495 + v4487)
   t54 = (v4272 + v4297)
   t55 = (v4599 - v4591)
   t56 = (v4609 + v4270)
   t57 = (v4617 + v4297)
   t58 = (v4641 + v4633)
   t59 = (v4732 - v4725)
   t60 = (v4742 + v4734)
   t61 = (v4762 | v3580)
   t62 = (v4786 | v4764)
   t63 = (v4744 * v4807)
   t64 = (v4754 + v4814)
   t65 = (v4828 - v4830)
   t66 = (v4854 + v4826)
   t67 = (v4858 * v4807)
   t68 = (v4872 + v4866)
   t69 = (v4983 * v4764)
   t70 = (v5029 - v4991)
   t71 = (v5248 - v4991)
   t72 = (v5263 - v5045)
   t73 = (v5293 + v4991)
   t74 = (v5301 + v5045)
   t75 = concat(0xffffffffd6bf2d, ((v3770 == 1) ? 0x1 : 0x0))
   t76 = concat(0xffffffffd6bf2d, (((v3770 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)))
   t77 = concat(0xffffffffd6bf2d, ((((v3770 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)) & ((v3696 == 1) ? 0x1 : 0x0)))
   t78 = zext<?>(v5390)
   t79 = zext<?>(v5393)
   t80 = (v5365 * v5423)
   t81 = (v5423 * v5359)
   t82 = (v5438 + v5344)
   t83 = (v5448 + zext<?>(v5442))
   t84 = (v5494 - v5434)
   t85 = (v5504 - (v5430 + zext<?>(v5527)))
   t86 = (v5552 + v5525)
   t87 = ((v5562 + v5533) + zext<?>(v5556))
   t88 = (v5576 + v5440)
   t89 = ((v5572 + v5450) + zext<?>(v5582))
   t90 = (v5704 * v5712)
   t91 = (v5730 - v5714)
   t92 = (v5746 + v5738)
   t93 = (v5764 + v5714)
   t94 = (v5748 - v5784)
   t95 = (v5772 + v5784)
   t96 = (v5804 + v5796)
   t97 = (v5788 + 0x1e709)
   t98 = (v5847 * v3863)
   t99 = (v5885 + v5618)
  t100 = (v5887 - v5869)
  t101 = (v5895 - v5881)
  t102 = (v5919 + v5911)
  t103 = (v5921 * v5712)
  t104 = (v6096 * v5712)
  t105 = (v6086 - v6104)
  t106 = (v6116 + v6108)
  t107 = (v6108 - v6126)
  t108 = (v6138 + v6130)
  t109 = (v6160 + v6152)
  t110 = (v6190 + v6104)
  t111 = (v6198 + v6126)
  t112 = (v6230 + v6222)
  t113 = (v6232 + v4704)
  t114 = extract<63:56>(v2059)
  t115 = extract<55:48>(v2059)
  t116 = extract<47:40>(v2059)
  t117 = extract<39:32>(v2059)
  t118 = extract<31:24>(v2059)
  t119 = extract<23:16>(v2059)
  t120 = extract<15:8>(v2059)
  t121 = extract<63:56>(v2050)
  t122 = extract<55:48>(v2050)
  t123 = extract<47:40>(v2050)
  t124 = extract<39:32>(v2050)
  t125 = extract<31:24>(v2050)
  t126 = extract<23:16>(v2050)
  t127 = extract<15:8>(v2050)
  t128 = extract<63:56>(v2056)
  t129 = extract<55:48>(v2056)
  t130 = extract<47:40>(v2056)
  t131 = extract<39:32>(v2056)
  t132 = extract<31:24>(v2056)
  t133 = extract<23:16>(v2056)
  t134 = extract<15:8>(v2056)
  t135 = extract<63:56>(v2048)
  t136 = extract<55:48>(v2048)
  t137 = extract<47:40>(v2048)
  t138 = extract<39:32>(v2048)
  t139 = extract<31:24>(v2048)
  t140 = extract<23:16>(v2048)
  t141 = extract<15:8>(v2048)
  t142 = extract<63:56>(v2049)
  t143 = extract<55:48>(v2049)
  t144 = extract<47:40>(v2049)
  t145 = extract<39:32>(v2049)
  t146 = extract<31:24>(v2049)
  t147 = extract<23:16>(v2049)
  t148 = extract<15:8>(v2049)
  t149 = extract<63:56>(v2055)
  t150 = extract<55:48>(v2055)
  t151 = extract<47:40>(v2055)
  t152 = extract<39:32>(v2055)
  t153 = extract<31:24>(v2055)
  t154 = extract<23:16>(v2055)
  t155 = extract<15:8>(v2055)
  t156 = extract<63:56>(v2054)
  t157 = extract<55:48>(v2054)
  t158 = extract<47:40>(v2054)
  t159 = extract<39:32>(v2054)
  t160 = extract<31:24>(v2054)
  t161 = extract<23:16>(v2054)
  t162 = extract<15:8>(v2054)
  t163 = extract<63:56>(v2051)
  t164 = extract<55:48>(v2051)
  t165 = extract<47:40>(v2051)
  t166 = extract<39:32>(v2051)
  t167 = extract<31:24>(v2051)
  t168 = extract<23:16>(v2051)
  t169 = extract<15:8>(v2051)
  t170 = extract<63:56>(v2247)
  t171 = extract<55:48>(v2247)
  t172 = extract<47:40>(v2247)
  t173 = extract<39:32>(v2247)
  t174 = extract<31:24>(v2247)
  t175 = extract<23:16>(v2247)
  t176 = extract<15:8>(v2247)
  t177 = extract<63:56>(v2058)
  t178 = extract<55:48>(v2058)
  t179 = extract<47:40>(v2058)
  t180 = extract<39:32>(v2058)
  t181 = extract<31:24>(v2058)
  t182 = extract<23:16>(v2058)
  t183 = extract<15:8>(v2058)
  t184 = extract<63:56>(v2053)
  t185 = extract<55:48>(v2053)
  t186 = extract<47:40>(v2053)
  t187 = extract<39:32>(v2053)
  t188 = extract<31:24>(v2053)
  t189 = extract<23:16>(v2053)
  t190 = extract<15:8>(v2053)
  t191 = extract<63:56>(v2057)
  t192 = extract<55:48>(v2057)
  t193 = extract<47:40>(v2057)
  t194 = extract<39:32>(v2057)
  t195 = extract<31:24>(v2057)
  t196 = extract<23:16>(v2057)
  t197 = extract<15:8>(v2057)
  t198 = (v3609 - v3616)
  t199 = ((v3624 == 1) ? 0x1 : 0x0)
  t200 = (v3681 - v3688)
  t201 = ((v3696 == 1) ? 0x1 : 0x0)
  t202 = (v3755 - v3762)
  t203 = extract<63:56>(v3785)
  t204 = extract<55:48>(v3785)
  t205 = extract<47:40>(v3785)
  t206 = extract<39:32>(v3785)
  t207 = extract<31:24>(v3785)
  t208 = extract<23:16>(v3785)
  t209 = extract<15:8>(v3785)
  t210 = extract<63:56>(v3811)
  t211 = extract<55:48>(v3811)
  t212 = extract<47:40>(v3811)
  t213 = extract<39:32>(v3811)
  t214 = extract<31:24>(v3811)
  t215 = extract<23:16>(v3811)
  t216 = extract<15:8>(v3811)
  t217 = ((v3770 == 1) ? 0x1 : 0x0)
  t218 = extract<63:56>(v3974)
  t219 = extract<55:48>(v3974)
  t220 = extract<47:40>(v3974)
  t221 = extract<39:32>(v3974)
  t222 = extract<31:24>(v3974)
  t223 = extract<23:16>(v3974)
  t224 = extract<15:8>(v3974)
  t225 = ((((v3696 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)) & ((v3770 == 1) ? 0x1 : 0x0))
  t226 = zext<?>(v4230)
  t227 = (v4231 & 0x1)
  t228 = extract<63:56>(v4235)
  t229 = extract<55:48>(v4235)
  t230 = extract<47:40>(v4235)
  t231 = extract<39:32>(v4235)
  t232 = extract<31:24>(v4234)
  t233 = extract<23:16>(v4234)
  t234 = extract<15:8>(v4234)
  t235 = extract<63:56>(v4704)
  t236 = extract<55:48>(v4704)
  t237 = extract<47:40>(v4704)
  t238 = extract<39:32>(v4704)
  t239 = extract<31:24>(v4704)
  t240 = extract<23:16>(v4704)
  t241 = extract<15:8>(v4704)
  t242 = extract<63:56>(v4876)
  t243 = extract<55:48>(v4876)
  t244 = extract<47:40>(v4876)
  t245 = extract<39:32>(v4876)
  t246 = extract<31:24>(v4876)
  t247 = extract<23:16>(v4876)
  t248 = extract<15:8>(v4876)
  t249 = extract<63:56>(v5168)
  t250 = extract<55:48>(v5168)
  t251 = extract<47:40>(v5168)
  t252 = extract<39:32>(v5168)
  t253 = extract<31:24>(v5168)
  t254 = extract<23:16>(v5168)
  t255 = extract<15:8>(v5168)
  t256 = extract<63:56>(v4818)
  t257 = extract<55:48>(v4818)
  t258 = extract<47:40>(v4818)
  t259 = extract<39:32>(v4818)
  t260 = extract<31:24>(v4818)
  t261 = extract<23:16>(v4818)
  t262 = extract<15:8>(v4818)
  t263 = ((((v3770 == 1) ? 0x1 : 0x0) & ((v3624 == 1) ? 0x1 : 0x0)) & ((v3696 == 1) ? 0x1 : 0x0))
  t264 = zext<?>(v5389)
  t265 = (v5390 & 0x1)
  t266 = extract<63:56>(v5512)
  t267 = extract<55:48>(v5512)
  t268 = extract<47:40>(v5512)
  t269 = extract<39:32>(v5512)
  t270 = extract<31:24>(v5512)
  t271 = extract<23:16>(v5512)
  t272 = extract<15:8>(v5512)
  t273 = extract<63:56>(v5321)
  t274 = extract<55:48>(v5321)
  t275 = extract<47:40>(v5321)
  t276 = extract<39:32>(v5321)
  t277 = extract<31:24>(v5321)
  t278 = extract<23:16>(v5321)
  t279 = extract<15:8>(v5321)
  t280 = extract<63:56>(v5580)
  t281 = extract<55:48>(v5580)
  t282 = extract<47:40>(v5580)
  t283 = extract<39:32>(v5580)
  t284 = extract<31:24>(v5580)
  t285 = extract<23:16>(v5580)
  t286 = extract<15:8>(v5580)
  t287 = extract<63:56>(v5588)
  t288 = extract<55:48>(v5588)
  t289 = extract<47:40>(v5588)
  t290 = extract<39:32>(v5588)
  t291 = extract<31:24>(v5588)
  t292 = extract<23:16>(v5588)
  t293 = extract<15:8>(v5588)
  t294 = extract<63:56>(v5828)
  t295 = extract<55:48>(v5828)
  t296 = extract<47:40>(v5828)
  t297 = extract<39:32>(v5828)
  t298 = extract<31:24>(v5828)
  t299 = extract<23:16>(v5828)
  t300 = extract<15:8>(v5828)
  t301 = extract<63:56>(v5854)
  t302 = extract<55:48>(v5854)
  t303 = extract<47:40>(v5854)
  t304 = extract<39:32>(v5854)
  t305 = extract<31:24>(v5854)
  t306 = extract<23:16>(v5854)
  t307 = extract<15:8>(v5854)
  t308 = extract<63:56>(v5933)
  t309 = extract<55:48>(v5933)
  t310 = extract<47:40>(v5933)
  t311 = extract<39:32>(v5933)
  t312 = extract<31:24>(v5933)
  t313 = extract<23:16>(v5933)
  t314 = extract<15:8>(v5933)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801de5b3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18091dada: mov rbp, rsp
    rbp = v2809;

    // 0x18091dae4: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18091daec: mov r8, qword ptr [r12 + 0x1b0]
    r8 = v2770;

    // 0x18091db0b: mov rsi, rdx
    rsi = v2852;

    // 0x18091db0e: mov r10, rdx
    r10 = v2852;

    // 0x18091db4a: mov r11, qword ptr [r12 + 0x1a8]
    r11 = v2755;

    // 0x18091db5f: mov rdx, r8
    rdx = v2833;

    // 0x18091db6b: mov r15, r9
    r15 = v2893;

    // 0x18091db75: imul rsi, rdi
    rsi = v2868;

    // 0x18091dbaa: mov r9, r11
    r9 = v2916;

    // 0x18091dbb4: mov rcx, r9
    rcx = v3027;

    // 0x18091dbbb: mov rax, r9
    rax = v3027;

    // 0x18091dbd2: mov r10, r11
    r10 = v2916;

    // 0x18091dbd5: mov r14, r11
    r14 = v2916;

    // 0x18091dbdf: mov rcx, r10
    rcx = v3076;

    // 0x18091dbe6: mov r11, r10
    r11 = v3076;

    // 0x18091dbfb: mov rbx, r11
    rbx = v3116;

    // 0x18091dc08: mov r9, r14
    r9 = v3067;

    // 0x18091dc12: mov rcx, r9
    rcx = v3133;

    // 0x18091dc19: mov r10, r9
    r10 = v3133;

    // 0x18091dc44: mov r10, r14
    r10 = v3067;

    // 0x18091dc4e: mov rcx, r10
    rcx = v3200;

    // 0x18091dc55: mov r11, r10
    r11 = v3200;

    // 0x18091dc76: imul rdi, r15
    rdi = v3008;

    // 0x18091dca3: mov r10, r14
    r10 = v3067;

    // 0x18091dcb4: mov rcx, r10
    rcx = v3326;

    // 0x18091dcbb: mov r11, r10
    r11 = v3326;

    // 0x18091dcf7: mov r14, rax
    r14 = v3418;

    // 0x18091dd08: sub rax, r8
    rax = v3438;

    // 0x18091dd0b: mov r10, qword ptr [r12 + 8]
    r10 = v2059;

    // 0x18091dd1a: mov rbx, r10
    rbx = v3448;

    // 0x18091dd1d: xor rbx, r9
    rbx = t1;

    // 0x18091dd20: imul rbx, r9
    rbx = t2;

    // 0x18091dd24: mov rcx, rbx
    rcx = v3461;

    // 0x18091dd27: shr rcx, 0x3c
    rcx = t3;

    // 0x18091dd2b: mov r11, rbx
    r11 = v3461;

    // 0x18091dd2e: shr r11, 0x20
    r11 = t4;

    // 0x18091dd32: shr r11, cl
    r11 = t5;

    // 0x18091dd39: add rax, r8
    rax = v3405;

    // 0x18091dd3c: xor r11, rbx
    r11 = t6;

    // 0x18091dd3f: imul r11, r9
    r11 = t7;

    // 0x18091dd4d: mov r9, r10
    r9 = v3448;

    // 0x18091dd50: xor r9, r8
    r9 = t8;

    // 0x18091dd53: imul r9, r8
    r9 = t9;

    // 0x18091dd57: mov rcx, r9
    rcx = v3524;

    // 0x18091dd5a: shr rcx, 0x3c
    rcx = t10;

    // 0x18091dd5e: mov rbx, r9
    rbx = v3524;

    // 0x18091dd61: shr rbx, 0x20
    rbx = t11;

    // 0x18091dd65: shr rbx, cl
    rbx = t12;

    // 0x18091dd68: xor rbx, r9
    rbx = t13;

    // 0x18091dd6b: imul rbx, r8
    rbx = t14;

    // 0x18091dd89: sub rdx, rax
    rdx = v3593;

    // 0x18091dd8c: imul rdx, rcx
    rdx = v3595;

    // 0x18091dd90: mov r14, rdx
    r14 = v3603;

    // 0x18091dd93: xor rbx, r11
    rbx = t15;

    // 0x18091ddb1: mov r9, r10
    r9 = v3448;

    // 0x18091ddb4: xor r9, r8
    r9 = t16;

    // 0x18091ddb7: imul r9, r8
    r9 = t17;

    // 0x18091ddbb: mov rcx, r9
    rcx = v3641;

    // 0x18091ddbe: shr rcx, 0x3c
    rcx = t18;

    // 0x18091ddc2: mov rbx, r9
    rbx = v3641;

    // 0x18091ddc5: shr rbx, 0x20
    rbx = t19;

    // 0x18091ddc9: shr rbx, cl
    rbx = t20;

    // 0x18091ddcc: xor rbx, r9
    rbx = t21;

    // 0x18091ddcf: imul rbx, r8
    rbx = t22;

    // 0x18091ddd3: xor rbx, r11
    rbx = t23;

    // 0x18091dde3: sete r15b
    r15 = t24;

    // 0x18091ddf5: mov r9, r10
    r9 = v3448;

    // 0x18091ddf8: xor r9, r8
    r9 = t25;

    // 0x18091ddfb: imul r9, r8
    r9 = t26;

    // 0x18091ddff: mov rcx, r9
    rcx = v3715;

    // 0x18091de02: shr rcx, 0x3c
    rcx = t27;

    // 0x18091de06: mov rbx, r9
    rbx = v3715;

    // 0x18091de09: shr rbx, 0x20
    rbx = t28;

    // 0x18091de0d: shr rbx, cl
    rbx = t29;

    // 0x18091de10: xor rbx, r9
    rbx = t30;

    // 0x18091de13: imul rbx, r8
    rbx = t31;

    // 0x18091de17: xor rbx, r11
    rbx = t32;

    // 0x18091de27: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x18091de2f: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x18091de3b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18091de47: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x18091de53: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x18091de80: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2742;

    // 0x18091de8c: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x18091debe: sete r9b
    r9 = t33;

    // 0x18091ded0: xor r10, rdx
    r10 = t34;

    // 0x18091ded3: imul r10, rdx
    r10 = t35;

    // 0x18091ded7: mov rcx, r10
    rcx = v3934;

    // 0x18091deda: shr rcx, 0x3c
    rcx = t36;

    // 0x18091dede: mov rsi, r10
    rsi = v3934;

    // 0x18091dee1: shr rsi, 0x20
    rsi = t37;

    // 0x18091dee5: shr rsi, cl
    rsi = t38;

    // 0x18091dee8: xor rsi, r10
    rsi = t39;

    // 0x18091deeb: imul rsi, rdx
    rsi = t40;

    // 0x18091deef: xor rsi, r11
    rsi = t41;

    // 0x18091def9: mov rcx, rsi
    rcx = v3974;

    // 0x18091defc: sub rcx, rax
    rcx = v3992;

    // 0x18091deff: sub rcx, r14
    rcx = t42;

    // 0x18091df10: add rsi, rcx
    rsi = t43;

    // 0x18091df1d: mov r8, r12
    r8 = v3917;

    // 0x18091df20: xor r8, rdx
    r8 = v4031;

    // 0x18091df27: mov rcx, r8
    rcx = v4042;

    // 0x18091df2e: mov rdi, r8
    rdi = v4042;

    // 0x18091df42: mov r11, r12
    r11 = v3917;

    // 0x18091df45: xor r11, r10
    r11 = v4071;

    // 0x18091df4c: mov rcx, r11
    rcx = v4082;

    // 0x18091df53: mov rbx, r11
    rbx = v4082;

    // 0x18091df85: mov r10, r12
    r10 = v3917;

    // 0x18091df88: xor r10, rdx
    r10 = v4149;

    // 0x18091df8f: mov rcx, r10
    rcx = v4160;

    // 0x18091df96: mov r11, r10
    r11 = v4160;

    // 0x18091dfb7: and r15b, byte ptr [rbp - 1]
    r15 = t44;

    // 0x18091dfbb: and r15b, r9b
    r15 = t45;

    // 0x18091dfbe: movzx edx, r15b
    rdx = t46;

    // 0x18091dfc2: and edx, r13d
    rdx = t47;

    // 0x18091dfc9: imul rsi, rdx
    rsi = t48;

    // 0x18091dfcd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2833;

    // 0x18091dfd4: mov r9, qword ptr [rbp - 0x58]
    r9 = v2893;

    // 0x18091dfdb: lea r13, [r14 + rsi]
    r13 = t49;

    // 0x18091dfdf: lea rbx, [rax + r13]
    rbx = v4270;

    // 0x18091dfed: sub r11, rbx
    r11 = t50;

    // 0x18091dff8: imul r11, rdx
    r11 = v4276;

    // 0x18091e00d: mov r15, r12
    r15 = v3917;

    // 0x18091e010: xor r15, r10
    r15 = v4310;

    // 0x18091e017: mov rcx, r15
    rcx = v4321;

    // 0x18091e01e: mov r14, r15
    r14 = v4321;

    // 0x18091e032: mov rdx, r9
    rdx = v4261;

    // 0x18091e056: mov r14, r12
    r14 = v3917;

    // 0x18091e059: xor r14, r10
    r14 = v4396;

    // 0x18091e060: mov rcx, r14
    rcx = v4407;

    // 0x18091e067: mov r15, r14
    r15 = v4407;

    // 0x18091e06e: shr r15, cl
    r15 = v4422;

    // 0x18091e082: sub r15, rax
    r15 = v4456;

    // 0x18091e089: sub r15, rsi
    r15 = t51;

    // 0x18091e08c: sub r15, r11
    r15 = t52;

    // 0x18091e099: add rcx, r15
    rcx = t53;

    // 0x18091e0a0: mov r15, r9
    r15 = v4438;

    // 0x18091e0a7: mov r14, r12
    r14 = v3917;

    // 0x18091e0b8: mov rsi, r12
    rsi = v3917;

    // 0x18091e0d2: add rbx, r11
    rbx = t54;

    // 0x18091e0d5: add rbx, rcx
    rbx = v4583;

    // 0x18091e0e2: sub rsi, rbx
    rsi = t55;

    // 0x18091e0e5: add rax, qword ptr [rbp - 0x78]
    rax = v3772;

    // 0x18091e0e9: add rax, r13
    rax = t56;

    // 0x18091e0ec: add rax, r11
    rax = t57;

    // 0x18091e0ef: add rax, rcx
    rax = v4625;

    // 0x18091e0fc: add rcx, rax
    rcx = t58;

    // 0x18091e11c: mov rbx, rax
    rbx = v4680;

    // 0x18091e123: add rcx, rsi
    rcx = v4643;

    // 0x18091e138: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3785;

    // 0x18091e13f: sub rdx, rcx
    rdx = t59;

    // 0x18091e14c: add rax, rdx
    rax = t60;

    // 0x18091e15c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4235;

    // 0x18091e160: or rdi, qword ptr [rbp - 0x80]
    rdi = t61;

    // 0x18091e164: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3418;

    // 0x18091e168: mov rcx, rdx
    rcx = v4771;

    // 0x18091e16b: mov r9, qword ptr [rbp - 0x40]
    r9 = v4284;

    // 0x18091e16f: or rcx, r9
    rcx = v4775;

    // 0x18091e172: mov r8, qword ptr [rbp - 0x70]
    r8 = v3387;

    // 0x18091e176: or rcx, r8
    rcx = v4777;

    // 0x18091e179: or rcx, rdi
    rcx = t62;

    // 0x18091e17c: or rcx, rbx
    rcx = v4793;

    // 0x18091e17f: or rcx, r15
    rcx = v4800;

    // 0x18091e182: imul rax, rcx
    rax = t63;

    // 0x18091e186: add r10, rax
    r10 = t64;

    // 0x18091e189: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3811;

    // 0x18091e18d: mov rax, rsi
    rax = v4826;

    // 0x18091e190: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3863;

    // 0x18091e194: sub rax, rbx
    rax = t65;

    // 0x18091e19b: add rax, rbx
    rax = v4830;

    // 0x18091e1ac: add rbx, rsi
    rbx = t66;

    // 0x18091e1af: imul rbx, rcx
    rbx = t67;

    // 0x18091e1c1: add rcx, rbx
    rcx = t68;

    // 0x18091e1c8: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3824;

    // 0x18091e1cf: mov rbx, r13
    rbx = v4895;

    // 0x18091e1d2: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3876;

    // 0x18091e1dd: mov rsi, rdx
    rsi = v4771;

    // 0x18091e1ea: mov rax, rcx
    rax = v4899;

    // 0x18091e1f5: add rdx, rax
    rdx = v4919;

    // 0x18091e1f8: add r13, rdx
    r13 = v4927;

    // 0x18091e1fb: mov r15, r8
    r15 = v4784;

    // 0x18091e202: add rbx, rcx
    rbx = v4899;

    // 0x18091e213: sub rcx, r15
    rcx = v4959;

    // 0x18091e21a: add rcx, r15
    rcx = v4945;

    // 0x18091e21d: sub r13, rcx
    r13 = v4935;

    // 0x18091e220: imul r13, rdi
    r13 = t69;

    // 0x18091e224: mov r15, qword ptr [rbp - 0x20]
    r15 = v4438;

    // 0x18091e228: or r15, r9
    r15 = v4775;

    // 0x18091e22b: mov rsi, r14
    rsi = v4575;

    // 0x18091e232: sub rdx, rcx
    rdx = v4927;

    // 0x18091e235: add rsi, r12
    rsi = v4560;

    // 0x18091e23b: sub rsi, r13
    rsi = t70;

    // 0x18091e23e: imul rsi, r15
    rsi = v5037;

    // 0x18091e249: or r14, r12
    r14 = v5049;

    // 0x18091e253: mov rdi, r15
    rdi = v5070;

    // 0x18091e264: mov r8, r14
    r8 = v5063;

    // 0x18091e267: lea rdi, [r12 + r14]
    rdi = v5091;

    // 0x18091e26e: mov rax, rdi
    rax = v5100;

    // 0x18091e271: sub rdi, r14
    rdi = v5100;

    // 0x18091e294: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x18091e29b: mov r15, qword ptr [rbp - 0x10]
    r15 = v4704;

    // 0x18091e2c8: sub rdi, r13
    rdi = t71;

    // 0x18091e2cb: sub rdi, rsi
    rdi = t72;

    // 0x18091e2ce: add rdi, r14
    rdi = v5271;

    // 0x18091e2df: add rdx, rcx
    rdx = v5289;

    // 0x18091e2e2: add rdx, r13
    rdx = t73;

    // 0x18091e2e5: add rdx, rsi
    rdx = t74;

    // 0x18091e2ed: add rdx, rdi
    rdx = v5309;

    // 0x18091e2fa: mov rax, qword ptr [rbp - 0xb8]
    rax = v3850;

    // 0x18091e304: mov r13, qword ptr [rbp - 0x60]
    r13 = v3876;

    // 0x18091e30b: or rsi, rcx
    rsi = v5342;

    // 0x18091e311: mov rbx, rax
    rbx = v5351;

    // 0x18091e314: mov r10, qword ptr [rbp - 0xc0]
    r10 = v3837;

    // 0x18091e31b: mov rdi, r10
    rdi = v5361;

    // 0x18091e321: mov al, byte ptr [rbp - 2]
    rax = t75;

    // 0x18091e324: and al, byte ptr [rbp - 1]
    rax = t76;

    // 0x18091e327: and al, byte ptr [rbp - 3]
    rax = t77;

    // 0x18091e32a: movzx r8d, al
    r8 = t78;

    // 0x18091e32e: and r8d, dword ptr [rbp - 0x34]
    r8 = t79;

    // 0x18091e332: mov r9, qword ptr [rbp - 0x28]
    r9 = v2833;

    // 0x18091e344: or r8, rax
    r8 = v5394;

    // 0x18091e347: imul rdi, r8
    rdi = t80;

    // 0x18091e34b: imul r8, rbx
    r8 = t81;

    // 0x18091e34f: mov rbx, r8
    rbx = v5434;

    // 0x18091e352: add rbx, rsi
    rbx = t82;

    // 0x18091e355: mov r14, rdi
    r14 = v5430;

    // 0x18091e358: adc r14, r10
    r14 = t83;

    // 0x18091e35b: mov r15, r10
    r15 = v5361;

    // 0x18091e35e: mov r11, qword ptr [rbp - 0x90]
    r11 = v4662;

    // 0x18091e368: mov r10, r9
    r10 = v5401;

    // 0x18091e38d: sbb rsi, r15
    rsi = v5502;

    // 0x18091e390: mov r10, qword ptr [rbp - 0x18]
    r10 = v4876;

    // 0x18091e39c: sub r9, r8
    r9 = t84;

    // 0x18091e39f: sbb rsi, rdi
    rsi = t85;

    // 0x18091e3b4: add rdx, r9
    rdx = t86;

    // 0x18091e3c1: adc rdi, rsi
    rdi = t87;

    // 0x18091e3c4: imul rdi, r11
    rdi = v5564;

    // 0x18091e3c8: imul rdx, r11
    rdx = v5554;

    // 0x18091e3cc: add rdx, rbx
    rdx = t88;

    // 0x18091e3cf: adc rdi, r14
    rdi = t89;

    // 0x18091e3e2: mov r10, qword ptr [rbp - 0x78]
    r10 = v3772;

    // 0x18091e3e6: mov rdx, r13
    rdx = v5340;

    // 0x18091e3fa: mov r8, rdx
    r8 = v5622;

    // 0x18091e3fd: mov r13, qword ptr [rbp - 0x70]
    r13 = v3387;

    // 0x18091e40f: sub rdx, rdi
    rdx = v5642;

    // 0x18091e417: add rdx, rdi
    rdx = v5638;

    // 0x18091e41a: sub rsi, rdx
    rsi = v5630;

    // 0x18091e41d: mov rdi, rsi
    rdi = v5664;

    // 0x18091e429: mov r9, qword ptr [rbp - 0x80]
    r9 = v3580;

    // 0x18091e42d: imul rdi, r9
    rdi = v5682;

    // 0x18091e434: mov r14, qword ptr [rbp - 0x68]
    r14 = v4235;

    // 0x18091e438: imul rsi, r14
    rsi = t90;

    // 0x18091e43c: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3798;

    // 0x18091e443: mov rcx, r11
    rcx = v5718;

    // 0x18091e446: sub rcx, rdx
    rcx = v5720;

    // 0x18091e44c: sub rcx, rsi
    rcx = t91;

    // 0x18091e459: add r8, rcx
    r8 = t92;

    // 0x18091e45c: add rdx, r10
    rdx = v5618;

    // 0x18091e462: add rdx, rsi
    rdx = t93;

    // 0x18091e465: mov rcx, r8
    rcx = v5748;

    // 0x18091e468: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4284;

    // 0x18091e46c: imul rcx, rbx
    rcx = v5780;

    // 0x18091e470: sub r8, rcx
    r8 = t94;

    // 0x18091e473: add rdx, rcx
    rdx = t95;

    // 0x18091e480: add rcx, rdx
    rcx = t96;

    // 0x18091e483: add r8, 0x1e709
    r8 = t97;

    // 0x18091e48a: mov r15, qword ptr [rbp - 0x48]
    r15 = v4680;

    // 0x18091e492: add rcx, r8
    rcx = v5806;

    // 0x18091e49d: or rax, r14
    rax = v5712;

    // 0x18091e4a0: imul rax, qword ptr [rbp - 0x50]
    rax = t98;

    // 0x18091e4ad: mov rax, qword ptr [rbp - 0xd8]
    rax = v3067;

    // 0x18091e4b4: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3891;

    // 0x18091e4be: imul rcx, r9
    rcx = v5873;

    // 0x18091e4c2: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3974;

    // 0x18091e4c9: add rdx, r10
    rdx = t99;

    // 0x18091e4cc: sub rdx, rax
    rdx = t100;

    // 0x18091e4d2: sub rdx, rcx
    rdx = t101;

    // 0x18091e4df: add rcx, rdx
    rcx = t102;

    // 0x18091e4e2: imul rcx, r14
    rcx = t103;

    // 0x18091e4e6: add rcx, rax
    rcx = v5929;

    // 0x18091e4f1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3260;

    // 0x18091e508: mov rdx, rcx
    rdx = v5954;

    // 0x18091e518: imul rax, r9
    rax = v5964;

    // 0x18091e527: mov rcx, r10
    rcx = v5618;

    // 0x18091e568: add rcx, rdx
    rcx = v6050;

    // 0x18091e570: sub rdx, rcx
    rdx = v6046;

    // 0x18091e57d: add rsi, rdx
    rsi = v6072;

    // 0x18091e580: imul rsi, r9
    rsi = v6074;

    // 0x18091e594: imul rdi, r14
    rdi = t104;

    // 0x18091e598: sub rdx, rdi
    rdx = t105;

    // 0x18091e5a5: add r8, rdx
    r8 = t106;

    // 0x18091e5a8: imul r8, rbx
    r8 = v6118;

    // 0x18091e5ac: sub rdx, r8
    rdx = t107;

    // 0x18091e5b9: add r9, rdx
    r9 = t108;

    // 0x18091e5bc: imul r9, qword ptr [rbp - 0x20]
    r9 = 0x0;

    // 0x18091e5c1: sub rdx, r9
    rdx = v6130;

    // 0x18091e5ce: add r10, rdx
    r10 = t109;

    // 0x18091e5d1: imul r10, r15
    r10 = 0x0;

    // 0x18091e5d5: add rax, r11
    rax = v5718;

    // 0x18091e5d8: add rax, rcx
    rax = v6174;

    // 0x18091e5de: add rax, rdi
    rax = t110;

    // 0x18091e5e1: add rax, r8
    rax = t111;

    // 0x18091e5e4: add rax, r9
    rax = v6206;

    // 0x18091e5e7: add rax, r10
    rax = v6214;

    // 0x18091e5f4: add rcx, rax
    rcx = t112;

    // 0x18091e5f7: add rcx, qword ptr [rbp - 0x10]
    rcx = t113;

    // 0x18091e602: pop rbp
    rbp = v2057;
    rsp = 0x7fff001fee38;

    // 0x18040bda1: mov rbp, qword ptr [r12 + 0x198]
    rbp = v5828;

    // 0x18040bda9: mov rax, qword ptr [r12 + 0x170]
    rax = v5321;

    // 0x1803e5caa: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x5c;
    *(uint64_t*)0x7fff001fee38 = 0x1803e5caf;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t114;
    *(uint8_t*)0x7fff001fee4e = t115;
    *(uint8_t*)0x7fff001fee4d = t116;
    *(uint8_t*)0x7fff001fee4c = t117;
    *(uint8_t*)0x7fff001fee4b = t118;
    *(uint8_t*)0x7fff001fee4a = t119;
    *(uint8_t*)0x7fff001fee49 = t120;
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
    *(uint8_t*)0x7fff001fee7f = t121;
    *(uint8_t*)0x7fff001fee7e = t122;
    *(uint8_t*)0x7fff001fee7d = t123;
    *(uint8_t*)0x7fff001fee7c = t124;
    *(uint8_t*)0x7fff001fee7b = t125;
    *(uint8_t*)0x7fff001fee7a = t126;
    *(uint8_t*)0x7fff001fee79 = t127;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t128;
    *(uint8_t*)0x7fff001fee26 = t129;
    *(uint8_t*)0x7fff001fee25 = t130;
    *(uint8_t*)0x7fff001fee24 = t131;
    *(uint8_t*)0x7fff001fee23 = t132;
    *(uint8_t*)0x7fff001fee22 = t133;
    *(uint8_t*)0x7fff001fee21 = t134;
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
    *(uint8_t*)0x7fff001feebf = t135;
    *(uint8_t*)0x7fff001feebe = t136;
    *(uint8_t*)0x7fff001feebd = t137;
    *(uint8_t*)0x7fff001feebc = t138;
    *(uint8_t*)0x7fff001feebb = t139;
    *(uint8_t*)0x7fff001feeba = t140;
    *(uint8_t*)0x7fff001feeb9 = t141;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t142;
    *(uint8_t*)0x7fff001feec6 = t143;
    *(uint8_t*)0x7fff001feec5 = t144;
    *(uint8_t*)0x7fff001feec4 = t145;
    *(uint8_t*)0x7fff001feec3 = t146;
    *(uint8_t*)0x7fff001feec2 = t147;
    *(uint8_t*)0x7fff001feec1 = t148;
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
    *(uint8_t*)0x7fff001feee7 = t149;
    *(uint8_t*)0x7fff001feee6 = t150;
    *(uint8_t*)0x7fff001feee5 = t151;
    *(uint8_t*)0x7fff001feee4 = t152;
    *(uint8_t*)0x7fff001feee3 = t153;
    *(uint8_t*)0x7fff001feee2 = t154;
    *(uint8_t*)0x7fff001feee1 = t155;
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
    *(uint8_t*)0x7fff001feeff = t156;
    *(uint8_t*)0x7fff001feefe = t157;
    *(uint8_t*)0x7fff001feefd = t158;
    *(uint8_t*)0x7fff001feefc = t159;
    *(uint8_t*)0x7fff001feefb = t160;
    *(uint8_t*)0x7fff001feefa = t161;
    *(uint8_t*)0x7fff001feef9 = t162;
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
    *(uint8_t*)0x7fff001fef0f = t163;
    *(uint8_t*)0x7fff001fef0e = t164;
    *(uint8_t*)0x7fff001fef0d = t165;
    *(uint8_t*)0x7fff001fef0c = t166;
    *(uint8_t*)0x7fff001fef0b = t167;
    *(uint8_t*)0x7fff001fef0a = t168;
    *(uint8_t*)0x7fff001fef09 = t169;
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
    *(uint8_t*)0x7fff001fef37 = t170;
    *(uint8_t*)0x7fff001fef36 = t171;
    *(uint8_t*)0x7fff001fef35 = t172;
    *(uint8_t*)0x7fff001fef34 = t173;
    *(uint8_t*)0x7fff001fef33 = t174;
    *(uint8_t*)0x7fff001fef32 = t175;
    *(uint8_t*)0x7fff001fef31 = t176;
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
    *(uint8_t*)0x7fff001fef67 = t177;
    *(uint8_t*)0x7fff001fef66 = t178;
    *(uint8_t*)0x7fff001fef65 = t179;
    *(uint8_t*)0x7fff001fef64 = t180;
    *(uint8_t*)0x7fff001fef63 = t181;
    *(uint8_t*)0x7fff001fef62 = t182;
    *(uint8_t*)0x7fff001fef61 = t183;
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
    *(uint8_t*)0x7fff001fef7f = t184;
    *(uint8_t*)0x7fff001fef7e = t185;
    *(uint8_t*)0x7fff001fef7d = t186;
    *(uint8_t*)0x7fff001fef7c = t187;
    *(uint8_t*)0x7fff001fef7b = t188;
    *(uint8_t*)0x7fff001fef7a = t189;
    *(uint8_t*)0x7fff001fef79 = t190;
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
    *(uint8_t*)0x7fff001fefbf = t191;
    *(uint8_t*)0x7fff001fefbe = t192;
    *(uint8_t*)0x7fff001fefbd = t193;
    *(uint8_t*)0x7fff001fefbc = t194;
    *(uint8_t*)0x7fff001fefbb = t195;
    *(uint8_t*)0x7fff001fefba = t196;
    *(uint8_t*)0x7fff001fefb9 = t197;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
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

    // 0x1803e5cb9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801de5c4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801de5d2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1801de5e4: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1801de5f6: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1801de60b: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18091dad9: push rbp
    *(uint8_t*)0x7fff001fee37 = t191;
    *(uint8_t*)0x7fff001fee36 = t192;
    *(uint8_t*)0x7fff001fee35 = t193;
    *(uint8_t*)0x7fff001fee34 = t194;
    *(uint8_t*)0x7fff001fee33 = t195;
    *(uint8_t*)0x7fff001fee32 = t196;
    *(uint8_t*)0x7fff001fee31 = t197;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18091db2e: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x2ef95d36669cd8c0;

    // 0x18091db41: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5aab3c0508152f02;

    // 0x18091db5c: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x5aab3c0508152f01;

    // 0x18091db65: mov byte ptr [rbp - 4], bl
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x18091db6e: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2893;

    // 0x18091db89: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0xea;
    *(uint8_t*)0x7fff001fee0e = 0x23;
    *(uint8_t*)0x7fff001fee0d = 0x5e;
    *(uint8_t*)0x7fff001fee0c = 0xc9;
    *(uint8_t*)0x7fff001fee0b = 0xbf;
    *(uint8_t*)0x7fff001fee0a = 0x9;
    *(uint8_t*)0x7fff001fee09 = 0x68;
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x18091dc7d: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x2d;
    *(uint8_t*)0x7fff001fed56 = 0x48;
    *(uint8_t*)0x7fff001fed55 = 0x56;
    *(uint8_t*)0x7fff001fed54 = 0x5c;
    *(uint8_t*)0x7fff001fed53 = 0xa5;
    *(uint8_t*)0x7fff001fed52 = 0x59;
    *(uint8_t*)0x7fff001fed51 = 0x5f;
    *(uint64_t*)0x7fff001fed50 = v3260;

    // 0x18091dca6: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0xb5;
    *(uint8_t*)0x7fff001fed5e = 0x1e;
    *(uint8_t*)0x7fff001fed5d = 0xa;
    *(uint8_t*)0x7fff001fed5c = 0xd5;
    *(uint8_t*)0x7fff001fed5b = 0x88;
    *(uint8_t*)0x7fff001fed5a = 0xac;
    *(uint8_t*)0x7fff001fed59 = 0xca;
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x18091dcd9: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc5009d6cfe2d11ee;

    // 0x18091dce6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3387;

    // 0x18091dcfa: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3418;

    // 0x18091dd71: mov dword ptr [rbp - 0x34], r13d
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint32_t*)0x7fff001fedfc = 0x1;

    // 0x18091dd7b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3580;

    // 0x18091dda0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t198;

    // 0x18091dda3: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t199;
    *(uint8_t*)0x7fff001fee2f = t199;

    // 0x18091dde0: cmp rbx, rcx
    *(bytes<0>*)<sym> = t200;

    // 0x18091dde7: mov byte ptr [rbp - 3], r15b
    *(uint8_t*)0x7fff001fee2d = t201;
    *(uint8_t*)0x7fff001fee2d = t201;

    // 0x18091de24: cmp rbx, rcx
    *(bytes<0>*)<sym> = t202;

    // 0x18091de2b: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xbf;
    *(uint8_t*)0x7fff001fedbe = 0x45;
    *(uint8_t*)0x7fff001fedbd = 0xfb;
    *(uint8_t*)0x7fff001fedbc = 0x25;
    *(uint8_t*)0x7fff001fedbb = 0xf9;
    *(uint8_t*)0x7fff001fedba = 0x9a;
    *(uint8_t*)0x7fff001fedb9 = 0x5c;
    *(uint64_t*)0x7fff001fedb8 = v3772;

    // 0x18091de34: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t203;
    *(uint8_t*)0x7fff001fed9e = t204;
    *(uint8_t*)0x7fff001fed9d = t205;
    *(uint8_t*)0x7fff001fed9c = t206;
    *(uint8_t*)0x7fff001fed9b = t207;
    *(uint8_t*)0x7fff001fed9a = t208;
    *(uint8_t*)0x7fff001fed99 = t209;
    *(uint64_t*)0x7fff001fed98 = v3785;

    // 0x18091de40: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v3798;

    // 0x18091de4f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t210;
    *(uint8_t*)0x7fff001fee1e = t211;
    *(uint8_t*)0x7fff001fee1d = t212;
    *(uint8_t*)0x7fff001fee1c = t213;
    *(uint8_t*)0x7fff001fee1b = t214;
    *(uint8_t*)0x7fff001fee1a = t215;
    *(uint8_t*)0x7fff001fee19 = t216;
    *(uint64_t*)0x7fff001fee18 = v3811;

    // 0x18091de5b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3824;

    // 0x18091de6a: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3837;

    // 0x18091de79: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3850;

    // 0x18091de88: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x14;
    *(uint8_t*)0x7fff001fede6 = 0x17;
    *(uint8_t*)0x7fff001fede5 = 0x82;
    *(uint8_t*)0x7fff001fede4 = 0xa7;
    *(uint8_t*)0x7fff001fede3 = 0x1a;
    *(uint8_t*)0x7fff001fede2 = 0xe9;
    *(uint8_t*)0x7fff001fede1 = 0xcd;
    *(uint64_t*)0x7fff001fede0 = v3863;

    // 0x18091de94: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x1e;
    *(uint8_t*)0x7fff001fedd6 = 0xbd;
    *(uint8_t*)0x7fff001fedd5 = 0xf6;
    *(uint8_t*)0x7fff001fedd4 = 0x3d;
    *(uint8_t*)0x7fff001fedd3 = 0x29;
    *(uint8_t*)0x7fff001fedd2 = 0x40;
    *(uint8_t*)0x7fff001fedd1 = 0xd2;
    *(uint64_t*)0x7fff001fedd0 = v3876;

    // 0x18091dea5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3891;

    // 0x18091deac: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18091dec2: mov byte ptr [rbp - 2], r9b
    *(uint8_t*)0x7fff001fee2e = t217;
    *(uint8_t*)0x7fff001fee2e = t217;

    // 0x18091def2: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t218;
    *(uint8_t*)0x7fff001fed86 = t219;
    *(uint8_t*)0x7fff001fed85 = t220;
    *(uint8_t*)0x7fff001fed84 = t221;
    *(uint8_t*)0x7fff001fed83 = t222;
    *(uint8_t*)0x7fff001fed82 = t223;
    *(uint8_t*)0x7fff001fed81 = t224;
    *(uint64_t*)0x7fff001fed80 = v3974;

    // 0x18091df02: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3607;

    // 0x18091dfbe: movzx edx, r15b
    *(bytes<0>*)<sym> = t225;
    *(bytes<0>*)<sym> = t226;

    // 0x18091dfc2: and edx, r13d
    *(bytes<0>*)<sym> = t227;

    // 0x18091dfc5: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t228;
    *(uint8_t*)0x7fff001fedce = t229;
    *(uint8_t*)0x7fff001fedcd = t230;
    *(uint8_t*)0x7fff001fedcc = t231;
    *(uint8_t*)0x7fff001fedcb = t232;
    *(uint8_t*)0x7fff001fedca = t233;
    *(uint8_t*)0x7fff001fedc9 = t234;
    *(uint64_t*)0x7fff001fedc8 = v4235;

    // 0x18091dff4: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4284;

    // 0x18091e045: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x61189660cd79f2a5;

    // 0x18091e0a3: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4438;

    // 0x18091e0c1: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4542;

    // 0x18091e0cb: cmp r12, rsi
    *(bytes<0>*)<sym> = v4560;

    // 0x18091e10f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v4662;

    // 0x18091e11f: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4680;

    // 0x18091e126: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t235;
    *(uint8_t*)0x7fff001fee26 = t236;
    *(uint8_t*)0x7fff001fee25 = t237;
    *(uint8_t*)0x7fff001fee24 = t238;
    *(uint8_t*)0x7fff001fee23 = t239;
    *(uint8_t*)0x7fff001fee22 = t240;
    *(uint8_t*)0x7fff001fee21 = t241;
    *(uint64_t*)0x7fff001fee20 = v4704;

    // 0x18091e1c4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t242;
    *(uint8_t*)0x7fff001fee1e = t243;
    *(uint8_t*)0x7fff001fee1d = t244;
    *(uint8_t*)0x7fff001fee1c = t245;
    *(uint8_t*)0x7fff001fee1b = t246;
    *(uint8_t*)0x7fff001fee1a = t247;
    *(uint8_t*)0x7fff001fee19 = t248;
    *(uint64_t*)0x7fff001fee18 = v4876;

    // 0x18091e291: cmp r15, r12
    *(bytes<0>*)<sym> = 0x1;

    // 0x18091e29f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t249;
    *(uint8_t*)0x7fff001fee46 = t250;
    *(uint8_t*)0x7fff001fee45 = t251;
    *(uint8_t*)0x7fff001fee44 = t252;
    *(uint8_t*)0x7fff001fee43 = t253;
    *(uint8_t*)0x7fff001fee42 = t254;
    *(uint8_t*)0x7fff001fee41 = t255;
    *(uint64_t*)0x7fff001fee40 = v5168;

    // 0x18091e2a7: mov qword ptr [r12 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t256;
    *(uint8_t*)0x7fff001fee7e = t257;
    *(uint8_t*)0x7fff001fee7d = t258;
    *(uint8_t*)0x7fff001fee7c = t259;
    *(uint8_t*)0x7fff001fee7b = t260;
    *(uint8_t*)0x7fff001fee7a = t261;
    *(uint8_t*)0x7fff001fee79 = t262;
    *(uint64_t*)0x7fff001fee78 = v4818;

    // 0x18091e2b2: cmp rax, r8
    *(bytes<0>*)<sym> = v5128;

    // 0x18091e2bb: cmp rax, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18091e32a: movzx r8d, al
    *(bytes<0>*)<sym> = t263;
    *(bytes<0>*)<sym> = t264;

    // 0x18091e32e: and r8d, dword ptr [rbp - 0x34]
    *(bytes<0>*)<sym> = t265;

    // 0x18091e394: mov qword ptr [r12 + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t266;
    *(uint8_t*)0x7fff001feec6 = t267;
    *(uint8_t*)0x7fff001feec5 = t268;
    *(uint8_t*)0x7fff001feec4 = t269;
    *(uint8_t*)0x7fff001feec3 = t270;
    *(uint8_t*)0x7fff001feec2 = t271;
    *(uint8_t*)0x7fff001feec1 = t272;
    *(uint64_t*)0x7fff001feec0 = v5512;

    // 0x18091e3a2: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
    *(uint64_t*)0x7fff001fefb0 = v5321;

    // 0x18091e3d2: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t280;
    *(uint8_t*)0x7fff001fefc6 = t281;
    *(uint8_t*)0x7fff001fefc5 = t282;
    *(uint8_t*)0x7fff001fefc4 = t283;
    *(uint8_t*)0x7fff001fefc3 = t284;
    *(uint8_t*)0x7fff001fefc2 = t285;
    *(uint8_t*)0x7fff001fefc1 = t286;
    *(uint64_t*)0x7fff001fefc0 = v5580;

    // 0x18091e3da: mov qword ptr [r12 + 0x188], rdi
    *(uint8_t*)0x7fff001fefcf = t287;
    *(uint8_t*)0x7fff001fefce = t288;
    *(uint8_t*)0x7fff001fefcd = t289;
    *(uint8_t*)0x7fff001fefcc = t290;
    *(uint8_t*)0x7fff001fefcb = t291;
    *(uint8_t*)0x7fff001fefca = t292;
    *(uint8_t*)0x7fff001fefc9 = t293;
    *(uint64_t*)0x7fff001fefc8 = v5588;

    // 0x18091e495: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t294;
    *(uint8_t*)0x7fff001fefde = t295;
    *(uint8_t*)0x7fff001fefdd = t296;
    *(uint8_t*)0x7fff001fefdc = t297;
    *(uint8_t*)0x7fff001fefdb = t298;
    *(uint8_t*)0x7fff001fefda = t299;
    *(uint8_t*)0x7fff001fefd9 = t300;
    *(uint64_t*)0x7fff001fefd8 = v5828;

    // 0x18091e4a5: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t301;
    *(uint8_t*)0x7fff001fefe6 = t302;
    *(uint8_t*)0x7fff001fefe5 = t303;
    *(uint8_t*)0x7fff001fefe4 = t304;
    *(uint8_t*)0x7fff001fefe3 = t305;
    *(uint8_t*)0x7fff001fefe2 = t306;
    *(uint8_t*)0x7fff001fefe1 = t307;
    *(uint64_t*)0x7fff001fefe0 = v5854;

    // 0x18091e4e9: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t308;
    *(uint8_t*)0x7fff001fefee = t309;
    *(uint8_t*)0x7fff001fefed = t310;
    *(uint8_t*)0x7fff001fefec = t311;
    *(uint8_t*)0x7fff001fefeb = t312;
    *(uint8_t*)0x7fff001fefea = t313;
    *(uint8_t*)0x7fff001fefe9 = t314;
    *(uint64_t*)0x7fff001fefe8 = v5933;

    // 0x18091e51f: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint64_t*)0x7fff001feff0 = v5988;

    // 0x18091e53a: mov qword ptr [r12 + 0x1b8], rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc9;
    *(uint64_t*)0x7fff001feff8 = v6019;
```
