# Devirtualized pseudocode — chain driver_14042d37b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042d37b` |
| seed | `0xb2f6e9725ae2f727` |
| insns_emulated | `4000` |
| expected_insns | `681` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1972` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 663 |
| raw mem_writes | 7379 |
| stmts after lifting | 8042 |
| constant-only writes before fold | 7464 |
| constant-only writes after fold  | 7464 |
| byte-stores coalesced | 80 |
| stmts killed by DCE | 6957 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1974
```

## CSE common sub-expressions

```
    t1 = (v3621 ^ v3619)
    t2 = (v3623 * v3619)
    t3 = (v3634 >> 0x3c)
    t4 = (v3643 >> 0x20)
    t5 = (v3645 >> (zext<64>(extract<7:0>(v3636)) & 0x3f))
    t6 = (v3661 ^ v3659)
    t7 = (v3663 * v3659)
    t8 = (v3674 >> 0x3c)
    t9 = (v3683 >> 0x20)
   t10 = (v3685 >> (zext<64>(extract<7:0>(v3676)) & 0x3f))
   t11 = (v3652 ^ v3630)
   t12 = (v3699 * v3619)
   t13 = (v3692 ^ v3670)
   t14 = (v3710 * v3659)
   t15 = (v3723 ^ v3721)
   t16 = (v3725 * v3721)
   t17 = (v3736 >> 0x3c)
   t18 = (v3745 >> 0x20)
   t19 = (v3747 >> (zext<64>(extract<7:0>(v3738)) & 0x3f))
   t20 = (v3754 ^ v3732)
   t21 = (v3761 * v3721)
   t22 = (v3768 ^ v3706)
   t23 = (v3781 ^ v3779)
   t24 = (v3783 * v3779)
   t25 = (v3794 >> 0x3c)
   t26 = (v3803 >> 0x20)
   t27 = (v3805 >> (zext<64>(extract<7:0>(v3796)) & 0x3f))
   t28 = (v3819 ^ v3772)
   t29 = (v3812 ^ v3790)
   t30 = (v3828 * v3779)
   t31 = (v3835 ^ v3706)
   t32 = (v3846 ^ v3839)
   t33 = (v3717 ^ v3706)
   t34 = (v3873 + v3855)
   t35 = (v3848 | v3821)
   t36 = concat(0x0, ((v3895 == 1) ? 0x1 : 0x0))
   t37 = (v2981 ^ v3899)
   t38 = (v3901 * v3899)
   t39 = (v3912 >> 0x3c)
   t40 = (v3921 >> 0x20)
   t41 = (v3923 >> (zext<64>(extract<7:0>(v3914)) & 0x3f))
   t42 = (v3930 ^ v3908)
   t43 = (v3950 * v3899)
   t44 = (v3957 ^ v3706)
   t45 = concat(0x0, ((v3983 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4029)
   t47 = (v3875 * v4030)
   t48 = (v4295 - v4267)
   t49 = (v4305 + v4267)
   t50 = (v4394 - v4401)
   t51 = (v4417 + v4409)
   t52 = (v4429 ^ v4427)
   t53 = (v4431 * v4427)
   t54 = (v4442 >> 0x3c)
   t55 = (v4451 >> 0x20)
   t56 = (v4453 >> (zext<64>(extract<7:0>(v4444)) & 0x3f))
   t57 = (v4460 ^ v4438)
   t58 = (v4479 * v4427)
   t59 = (v4492 ^ v4490)
   t60 = (v4494 * v4490)
   t61 = (v4505 >> 0x3c)
   t62 = (v4514 >> 0x20)
   t63 = (v4516 >> (zext<64>(extract<7:0>(v4507)) & 0x3f))
   t64 = (v4523 ^ v4501)
   t65 = (v4530 * v4490)
   t66 = (v4486 ^ v4537)
   t67 = (v4550 ^ v4548)
   t68 = (v4552 * v4548)
   t69 = (v4563 >> 0x3c)
   t70 = (v4572 >> 0x20)
   t71 = (v4574 >> (zext<64>(extract<7:0>(v4565)) & 0x3f))
   t72 = (v4588 ^ v4541)
   t73 = (v4581 ^ v4559)
   t74 = (v4597 * v4548)
   t75 = (v4604 ^ v4537)
   t76 = (v4615 ^ v4608)
   t77 = (v4635 - v4471)
   t78 = (v4617 | v4590)
   t79 = concat(0x0, ((v4667 == 1) ? 0x1 : 0x0))
   t80 = (v4691 ^ v4689)
   t81 = (v4693 * v4689)
   t82 = (v4704 >> 0x3c)
   t83 = (v4713 >> 0x20)
   t84 = (v4715 >> (zext<64>(extract<7:0>(v4706)) & 0x3f))
   t85 = (v4722 ^ v4700)
   t86 = (v4729 * v4689)
   t87 = (v4736 ^ v4537)
   t88 = (v4747 ^ v4740)
   t89 = concat(0x0, ((v4754 == 1) ? 0x1 : 0x0))
   t90 = (v3051 ^ v4793)
   t91 = (v4795 * v4793)
   t92 = (v4806 >> 0x3c)
   t93 = (v4815 >> 0x20)
   t94 = (v4817 >> (zext<64>(extract<7:0>(v4808)) & 0x3f))
   t95 = (v4824 ^ v4802)
   t96 = (v4831 * v4793)
   t97 = (v4838 ^ v4537)
   t98 = (v4842 - v4471)
   t99 = (v4907 + v4857)
  t100 = (v5163 - v5155)
  t101 = (v5269 - v4471)
  t102 = (v5303 + v5295)
  t103 = (v5155 + v2805)
  t104 = (v5329 + v5321)
  t105 = (v5373 - v5366)
  t106 = (v5383 + v5375)
  t107 = (v5448 - v5435)
  t108 = (v5464 + v5456)
  t109 = (v5385 - v5435)
  t110 = (v5435 + v5366)
  t111 = (v5512 + v5504)
  t112 = (v5626 - v5628)
  t113 = (v5651 | v4662)
  t114 = concat(0x0, ((v5658 == 0) ? 0x1 : 0x0))
  t115 = concat(0x0, (((v5658 == 0) ? 0x1 : 0x0) | 0x1))
  t116 = concat(0x0, ((((v5658 == 0) ? 0x1 : 0x0) | 0x1) & 0xe3))
  t117 = zext<?>(v5714)
  t118 = (v5717 * v5630)
  t119 = (v5724 + v5628)
  t120 = (v5758 - v5756)
  t121 = (v5760 - v5749)
  t122 = (v5776 + v5768)
  t123 = (v5807 + v5793)
  t124 = (v5262 - v5834)
  t125 = (v5844 + v5836)
  t126 = (v5834 + v2805)
  t127 = (v5864 + v5862)
  t128 = (v5897 * v5899)
  t129 = (v5905 * v5899)
  t130 = (v5911 + v5907)
  t131 = (v5907 - v5921)
  t132 = (v5933 + v5925)
  t133 = (v5955 + v5947)
  t134 = (v5977 + v5969)
  t135 = (v5999 + v5991)
  t136 = (v5901 + v3012)
  t137 = (v6013 + v5921)
  t138 = (v6061 + v6053)
  t139 = (v6063 + v5662)
  t140 = extract<63:56>(v2048)
  t141 = extract<55:48>(v2048)
  t142 = extract<47:40>(v2048)
  t143 = extract<39:32>(v2048)
  t144 = extract<31:24>(v2048)
  t145 = extract<23:16>(v2048)
  t146 = extract<15:8>(v2048)
  t147 = extract<63:56>(v2050)
  t148 = extract<55:48>(v2050)
  t149 = extract<47:40>(v2050)
  t150 = extract<39:32>(v2050)
  t151 = extract<31:24>(v2050)
  t152 = extract<23:16>(v2050)
  t153 = extract<15:8>(v2050)
  t154 = extract<63:56>(v2054)
  t155 = extract<55:48>(v2054)
  t156 = extract<47:40>(v2054)
  t157 = extract<39:32>(v2054)
  t158 = extract<31:24>(v2054)
  t159 = extract<23:16>(v2054)
  t160 = extract<15:8>(v2054)
  t161 = extract<63:56>(v2058)
  t162 = extract<55:48>(v2058)
  t163 = extract<47:40>(v2058)
  t164 = extract<39:32>(v2058)
  t165 = extract<31:24>(v2058)
  t166 = extract<23:16>(v2058)
  t167 = extract<15:8>(v2058)
  t168 = extract<63:56>(v2056)
  t169 = extract<55:48>(v2056)
  t170 = extract<47:40>(v2056)
  t171 = extract<39:32>(v2056)
  t172 = extract<31:24>(v2056)
  t173 = extract<23:16>(v2056)
  t174 = extract<15:8>(v2056)
  t175 = extract<63:56>(v2051)
  t176 = extract<55:48>(v2051)
  t177 = extract<47:40>(v2051)
  t178 = extract<39:32>(v2051)
  t179 = extract<31:24>(v2051)
  t180 = extract<23:16>(v2051)
  t181 = extract<15:8>(v2051)
  t182 = extract<63:56>(v2053)
  t183 = extract<55:48>(v2053)
  t184 = extract<47:40>(v2053)
  t185 = extract<39:32>(v2053)
  t186 = extract<31:24>(v2053)
  t187 = extract<23:16>(v2053)
  t188 = extract<15:8>(v2053)
  t189 = extract<63:56>(v2055)
  t190 = extract<55:48>(v2055)
  t191 = extract<47:40>(v2055)
  t192 = extract<39:32>(v2055)
  t193 = extract<31:24>(v2055)
  t194 = extract<23:16>(v2055)
  t195 = extract<15:8>(v2055)
  t196 = extract<63:56>(v2057)
  t197 = extract<55:48>(v2057)
  t198 = extract<47:40>(v2057)
  t199 = extract<39:32>(v2057)
  t200 = extract<31:24>(v2057)
  t201 = extract<23:16>(v2057)
  t202 = extract<15:8>(v2057)
  t203 = extract<63:56>(v2403)
  t204 = extract<55:48>(v2403)
  t205 = extract<47:40>(v2403)
  t206 = extract<39:32>(v2403)
  t207 = extract<31:24>(v2403)
  t208 = extract<23:16>(v2403)
  t209 = extract<15:8>(v2403)
  t210 = extract<63:56>(v2059)
  t211 = extract<55:48>(v2059)
  t212 = extract<47:40>(v2059)
  t213 = extract<39:32>(v2059)
  t214 = extract<31:24>(v2059)
  t215 = extract<23:16>(v2059)
  t216 = extract<15:8>(v2059)
  t217 = extract<63:56>(v2049)
  t218 = extract<55:48>(v2049)
  t219 = extract<47:40>(v2049)
  t220 = extract<39:32>(v2049)
  t221 = extract<31:24>(v2049)
  t222 = extract<23:16>(v2049)
  t223 = extract<15:8>(v2049)
  t224 = extract<63:56>(v2818)
  t225 = extract<55:48>(v2818)
  t226 = extract<47:40>(v2818)
  t227 = extract<39:32>(v2818)
  t228 = extract<31:24>(v2818)
  t229 = extract<23:16>(v2818)
  t230 = extract<15:8>(v2818)
  t231 = extract<63:56>(v3038)
  t232 = extract<55:48>(v3038)
  t233 = extract<47:40>(v3038)
  t234 = extract<39:32>(v3038)
  t235 = extract<31:24>(v3038)
  t236 = extract<23:16>(v3038)
  t237 = extract<15:8>(v3038)
  t238 = extract<63:56>(v3053)
  t239 = extract<55:48>(v3053)
  t240 = extract<47:40>(v3053)
  t241 = extract<39:32>(v3053)
  t242 = extract<31:24>(v3053)
  t243 = extract<23:16>(v3053)
  t244 = extract<15:8>(v3053)
  t245 = extract<63:56>(v3855)
  t246 = extract<55:48>(v3855)
  t247 = extract<47:40>(v3855)
  t248 = extract<39:32>(v3855)
  t249 = extract<31:24>(v3855)
  t250 = extract<23:16>(v3855)
  t251 = extract<15:8>(v3855)
  t252 = (v3961 - v3968)
  t253 = (extract<31:0>(v3987) & extract<31:0>(v3897))
  t254 = extract<63:56>(v4030)
  t255 = extract<55:48>(v4030)
  t256 = extract<47:40>(v4030)
  t257 = extract<39:32>(v4030)
  t258 = extract<31:24>(v4029)
  t259 = extract<23:16>(v4029)
  t260 = extract<15:8>(v4029)
  t261 = extract<63:56>(v4662)
  t262 = extract<55:48>(v4662)
  t263 = extract<47:40>(v4662)
  t264 = extract<39:32>(v4662)
  t265 = extract<31:24>(v4662)
  t266 = extract<23:16>(v4662)
  t267 = extract<15:8>(v4662)
  t268 = extract<63:56>(v4749)
  t269 = extract<55:48>(v4749)
  t270 = extract<47:40>(v4749)
  t271 = extract<39:32>(v4749)
  t272 = extract<31:24>(v4749)
  t273 = extract<23:16>(v4749)
  t274 = extract<15:8>(v4749)
  t275 = extract<63:56>(v5343)
  t276 = extract<55:48>(v5343)
  t277 = extract<47:40>(v5343)
  t278 = extract<39:32>(v5343)
  t279 = extract<31:24>(v5343)
  t280 = extract<23:16>(v5343)
  t281 = extract<15:8>(v5343)
  t282 = extract<63:56>(v5662)
  t283 = extract<55:48>(v5662)
  t284 = extract<47:40>(v5662)
  t285 = extract<39:32>(v5662)
  t286 = extract<31:24>(v5662)
  t287 = extract<23:16>(v5662)
  t288 = extract<15:8>(v5662)
  t289 = extract<63:56>(v5526)
  t290 = extract<55:48>(v5526)
  t291 = extract<47:40>(v5526)
  t292 = extract<39:32>(v5526)
  t293 = extract<31:24>(v5526)
  t294 = extract<23:16>(v5526)
  t295 = extract<15:8>(v5526)
  t296 = ((((v5658 == 0) ? 0x1 : 0x0) | 0x1) & 0xe3)
  t297 = zext<?>(v5713)
  t298 = extract<63:56>(v5728)
  t299 = extract<55:48>(v5728)
  t300 = extract<47:40>(v5728)
  t301 = extract<39:32>(v5728)
  t302 = extract<31:24>(v5728)
  t303 = extract<23:16>(v5728)
  t304 = extract<15:8>(v5728)
  t305 = extract<63:56>(v5815)
  t306 = extract<55:48>(v5815)
  t307 = extract<47:40>(v5815)
  t308 = extract<39:32>(v5815)
  t309 = extract<31:24>(v5815)
  t310 = extract<23:16>(v5815)
  t311 = extract<15:8>(v5815)
  t312 = extract<63:56>(v5878)
  t313 = extract<55:48>(v5878)
  t314 = extract<47:40>(v5878)
  t315 = extract<39:32>(v5878)
  t316 = extract<31:24>(v5878)
  t317 = extract<23:16>(v5878)
  t318 = extract<15:8>(v5878)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14213a272: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141940360: mov rbp, rsp
    rbp = v2783;

    // 0x14194036a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141940372: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14194037e: mov r9, r12
    r9 = v2673;

    // 0x141940386: mov r10, qword ptr [r9 + 0xa8]
    r10 = v2315;

    // 0x14194038d: mov r11, qword ptr [r9 + 0x1a0]
    r11 = v2744;

    // 0x1419403ab: mov rax, rdi
    rax = v2850;

    // 0x1419403e2: mov rbx, rsi
    rbx = v2909;

    // 0x14194040a: mov r13, rbx
    r13 = v2911;

    // 0x141940420: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x141940427: mov r14, r10
    r14 = v2835;

    // 0x141940431: add rcx, r8
    rcx = v2983;

    // 0x141940434: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2390;

    // 0x14194043f: mov rdx, qword ptr [r9 + 0xf0]
    rdx = v2406;

    // 0x14194044a: mov rdx, qword ptr [r9 + 0x100]
    rdx = v2055;

    // 0x141940458: mov r15, qword ptr [r9 + 0x120]
    r15 = v2057;

    // 0x14194045f: mov r8, qword ptr [r9 + 0x170]
    r8 = v2049;

    // 0x14194046d: mov r8, qword ptr [r9 + 0x198]
    r8 = v2729;

    // 0x141940493: mov rdx, r11
    rdx = v2837;

    // 0x1419404b6: imul r8, rsi
    r8 = v3113;

    // 0x1419404ba: mov rbx, rsi
    rbx = v2930;

    // 0x1419404fb: sub rdi, r9
    rdi = v3196;

    // 0x14194050e: add r8, r9
    r8 = v3222;

    // 0x141940519: add r8, r10
    r8 = v3230;

    // 0x141940574: mov r13, r14
    r13 = v3385;

    // 0x14194057b: or r9, r13
    r9 = v3395;

    // 0x1419405ba: or r11, rcx
    r11 = v3495;

    // 0x1419405c1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3012;

    // 0x1419405c8: mov r9, r11
    r9 = v3502;

    // 0x1419405eb: imul r10, rbx
    r10 = v3542;

    // 0x141940613: add r9, rdi
    r9 = v3607;

    // 0x141940620: mov r10, rax
    r10 = v2981;

    // 0x141940623: xor r10, rdi
    r10 = t1;

    // 0x141940626: imul r10, rdi
    r10 = t2;

    // 0x14194062a: mov rcx, r10
    rcx = v3630;

    // 0x14194062d: shr rcx, 0x3c
    rcx = t3;

    // 0x141940631: mov r11, r10
    r11 = v3630;

    // 0x141940634: shr r11, 0x20
    r11 = t4;

    // 0x141940638: shr r11, cl
    r11 = t5;

    // 0x141940645: mov r13, rax
    r13 = v2981;

    // 0x141940648: xor r13, r14
    r13 = t6;

    // 0x14194064b: imul r13, r14
    r13 = t7;

    // 0x14194064f: mov rcx, r13
    rcx = v3670;

    // 0x141940652: shr rcx, 0x3c
    rcx = t8;

    // 0x141940656: mov rbx, r13
    rbx = v3670;

    // 0x141940659: shr rbx, 0x20
    rbx = t9;

    // 0x14194065d: shr rbx, cl
    rbx = t10;

    // 0x141940660: xor r11, r10
    r11 = t11;

    // 0x141940663: imul r11, rdi
    r11 = t12;

    // 0x141940667: xor rbx, r13
    rbx = t13;

    // 0x14194066a: imul rbx, r14
    rbx = t14;

    // 0x141940678: mov r14, rax
    r14 = v2981;

    // 0x14194067b: xor r14, r10
    r14 = t15;

    // 0x14194067e: imul r14, r10
    r14 = t16;

    // 0x141940682: mov rcx, r14
    rcx = v3732;

    // 0x141940685: shr rcx, 0x3c
    rcx = t17;

    // 0x141940689: mov rdi, r14
    rdi = v3732;

    // 0x14194068c: shr rdi, 0x20
    rdi = t18;

    // 0x141940690: shr rdi, cl
    rdi = t19;

    // 0x141940693: xor rdi, r14
    rdi = t20;

    // 0x141940696: imul rdi, r10
    rdi = t21;

    // 0x14194069a: xor rdi, r11
    rdi = t22;

    // 0x1419406a7: mov r14, rax
    r14 = v2981;

    // 0x1419406aa: xor r14, r10
    r14 = t23;

    // 0x1419406ad: imul r14, r10
    r14 = t24;

    // 0x1419406b1: mov rcx, r14
    rcx = v3790;

    // 0x1419406b4: shr rcx, 0x3c
    rcx = t25;

    // 0x1419406b8: mov r13, r14
    r13 = v3790;

    // 0x1419406bb: shr r13, 0x20
    r13 = t26;

    // 0x1419406bf: shr r13, cl
    r13 = t27;

    // 0x1419406cc: xor rcx, rdi
    rcx = t28;

    // 0x1419406cf: xor r13, r14
    r13 = t29;

    // 0x1419406d2: imul r13, r10
    r13 = t30;

    // 0x1419406d6: xor r13, r11
    r13 = t31;

    // 0x1419406e3: xor r10, r13
    r10 = t32;

    // 0x1419406e6: xor rbx, r11
    rbx = t33;

    // 0x1419406f7: add rdi, rbx
    rdi = t34;

    // 0x1419406fd: or r10, rcx
    r10 = t35;

    // 0x141940700: sete r14b
    r14 = t36;

    // 0x14194070e: xor rax, r10
    rax = t37;

    // 0x141940711: imul rax, r10
    rax = t38;

    // 0x141940715: mov rcx, rax
    rcx = v3908;

    // 0x141940718: shr rcx, 0x3c
    rcx = t39;

    // 0x14194071c: mov r13, rax
    r13 = v3908;

    // 0x14194071f: shr r13, 0x20
    r13 = t40;

    // 0x141940723: shr r13, cl
    r13 = t41;

    // 0x141940734: xor r13, rax
    r13 = t42;

    // 0x141940737: imul r13, r10
    r13 = t43;

    // 0x14194073b: xor r13, r11
    r13 = t44;

    // 0x14194074d: sete cl
    rcx = t45;

    // 0x141940750: mov rdx, rcx
    rdx = v3985;

    // 0x14194075d: mov r8, r12
    r8 = v2833;

    // 0x141940767: mov rcx, r8
    rcx = v4000;

    // 0x14194076e: mov r9, r8
    r9 = v4000;

    // 0x141940778: and edx, r14d
    rdx = t46;

    // 0x141940790: mov r10, r12
    r10 = v2833;

    // 0x14194079a: mov rcx, r10
    rcx = v4070;

    // 0x1419407a1: mov rax, r10
    rax = v4070;

    // 0x1419407cc: mov r11, r12
    r11 = v2833;

    // 0x1419407d6: mov rcx, r11
    rcx = v4137;

    // 0x1419407dd: mov r9, r11
    r9 = v4137;

    // 0x1419407fb: mov r11, r12
    r11 = v2833;

    // 0x141940805: mov rcx, r11
    rcx = v4195;

    // 0x14194080c: mov r14, r11
    r14 = v4195;

    // 0x14194083d: imul rdi, rdx
    rdi = t47;

    // 0x141940841: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2837;

    // 0x141940847: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2930;

    // 0x14194085b: sub r8, rdi
    r8 = t48;

    // 0x14194085e: imul r8, rdx
    r8 = v4297;

    // 0x141940874: mov r10, r12
    r10 = v2833;

    // 0x14194087e: mov rcx, r10
    rcx = v4336;

    // 0x141940885: mov r11, r10
    r11 = v4336;

    // 0x14194089f: add r8, rdi
    r8 = t49;

    // 0x1419408a2: sub r11, r8
    r11 = t50;

    // 0x1419408af: add r10, r11
    r10 = t51;

    // 0x1419408bc: mov rdi, r15
    rdi = v3051;

    // 0x1419408bf: xor rdi, rax
    rdi = t52;

    // 0x1419408c2: imul rdi, rax
    rdi = t53;

    // 0x1419408c6: mov rcx, rdi
    rcx = v4438;

    // 0x1419408c9: shr rcx, 0x3c
    rcx = t54;

    // 0x1419408cd: mov rsi, rdi
    rsi = v4438;

    // 0x1419408d0: shr rsi, 0x20
    rsi = t55;

    // 0x1419408d4: shr rsi, cl
    rsi = t56;

    // 0x1419408db: add r10, r8
    r10 = v4401;

    // 0x1419408de: xor rsi, rdi
    rsi = t57;

    // 0x1419408e1: imul rsi, rax
    rsi = t58;

    // 0x1419408ef: mov r8, r15
    r8 = v3051;

    // 0x1419408f2: xor r8, rdi
    r8 = t59;

    // 0x1419408f5: imul r8, rdi
    r8 = t60;

    // 0x1419408f9: mov rcx, r8
    rcx = v4501;

    // 0x1419408fc: shr rcx, 0x3c
    rcx = t61;

    // 0x141940900: mov rax, r8
    rax = v4501;

    // 0x141940903: shr rax, 0x20
    rax = t62;

    // 0x141940907: shr rax, cl
    rax = t63;

    // 0x14194090a: xor rax, r8
    rax = t64;

    // 0x14194090d: imul rax, rdi
    rax = t65;

    // 0x141940911: xor rsi, rax
    rsi = t66;

    // 0x14194091e: mov r8, r15
    r8 = v3051;

    // 0x141940921: xor r8, rdi
    r8 = t67;

    // 0x141940924: imul r8, rdi
    r8 = t68;

    // 0x141940928: mov rcx, r8
    rcx = v4559;

    // 0x14194092b: shr rcx, 0x3c
    rcx = t69;

    // 0x14194092f: mov r9, r8
    r9 = v4559;

    // 0x141940932: shr r9, 0x20
    r9 = t70;

    // 0x141940936: shr r9, cl
    r9 = t71;

    // 0x141940943: xor rcx, rsi
    rcx = t72;

    // 0x141940946: xor r9, r8
    r9 = t73;

    // 0x141940949: imul r9, rdi
    r9 = t74;

    // 0x14194094d: xor r9, rax
    r9 = t75;

    // 0x14194095a: xor rdi, r9
    rdi = t76;

    // 0x14194095d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2911;

    // 0x141940970: sub r11, r10
    r11 = t77;

    // 0x14194097f: or rdi, rcx
    rdi = t78;

    // 0x141940986: sete sil
    rsi = t79;

    // 0x141940997: mov r9, r15
    r9 = v3051;

    // 0x14194099a: xor r9, rdi
    r9 = t80;

    // 0x14194099d: imul r9, rdi
    r9 = t81;

    // 0x1419409a1: mov rcx, r9
    rcx = v4700;

    // 0x1419409a4: shr rcx, 0x3c
    rcx = t82;

    // 0x1419409a8: mov r14, r9
    r14 = v4700;

    // 0x1419409ab: shr r14, 0x20
    r14 = t83;

    // 0x1419409af: shr r14, cl
    r14 = t84;

    // 0x1419409b2: xor r14, r9
    r14 = t85;

    // 0x1419409b5: imul r14, rdi
    r14 = t86;

    // 0x1419409b9: xor r14, rax
    r14 = t87;

    // 0x1419409c6: xor rcx, r14
    rcx = t88;

    // 0x1419409d2: sete dl
    rdx = t89;

    // 0x1419409db: mov r13, rdx
    r13 = v4773;

    // 0x1419409ec: xor r15, rsi
    r15 = t90;

    // 0x1419409ef: imul r15, rsi
    r15 = t91;

    // 0x1419409f3: mov rcx, r15
    rcx = v4802;

    // 0x1419409f6: shr rcx, 0x3c
    rcx = t92;

    // 0x1419409fa: mov r9, r15
    r9 = v4802;

    // 0x1419409fd: shr r9, 0x20
    r9 = t93;

    // 0x141940a01: shr r9, cl
    r9 = t94;

    // 0x141940a04: xor r9, r15
    r9 = t95;

    // 0x141940a07: imul r9, rsi
    r9 = t96;

    // 0x141940a0b: xor r9, rax
    r9 = t97;

    // 0x141940a0e: sub r9, r10
    r9 = t98;

    // 0x141940a11: sub r9, r11
    r9 = v4849;

    // 0x141940a1e: mov r8, r12
    r8 = v2833;

    // 0x141940a21: mov rdx, r12
    rdx = v2833;

    // 0x141940a2b: mov rcx, rdx
    rcx = v4878;

    // 0x141940a32: mov rsi, rdx
    rsi = v4878;

    // 0x141940a46: add rdi, r9
    rdi = t99;

    // 0x141940a5a: mov r9, r12
    r9 = v2833;

    // 0x141940a64: mov rcx, r9
    rcx = v4939;

    // 0x141940a6b: mov rax, r9
    rax = v4939;

    // 0x141940a89: mov r9, r12
    r9 = v2833;

    // 0x141940a93: mov rcx, r9
    rcx = v4997;

    // 0x141940a9a: mov r14, r9
    r14 = v4997;

    // 0x141940ad5: mov rdx, r12
    rdx = v2833;

    // 0x141940adf: mov rcx, rdx
    rcx = v5080;

    // 0x141940ae6: mov r9, rdx
    r9 = v5080;

    // 0x141940b0b: mov r14, qword ptr [rbp - 0x20]
    r14 = v3185;

    // 0x141940b15: mov r12, rbx
    r12 = v4271;

    // 0x141940b1c: add rax, r10
    rax = v4471;

    // 0x141940b29: sub rdx, rax
    rdx = t100;

    // 0x141940b54: mov rcx, r8
    rcx = v5222;

    // 0x141940b5b: mov r15, r8
    r15 = v5222;

    // 0x141940b6f: mov rcx, r15
    rcx = v5262;

    // 0x141940b72: sub rcx, r10
    rcx = t101;

    // 0x141940b75: sub rcx, r11
    rcx = v5271;

    // 0x141940b78: sub rcx, rdi
    rcx = v5279;

    // 0x141940b7b: sub rcx, rdx
    rcx = v5287;

    // 0x141940b88: add rsi, rcx
    rsi = t102;

    // 0x141940b8b: add rax, qword ptr [rbp - 0x40]
    rax = t103;

    // 0x141940b8f: add rax, rdx
    rax = v5313;

    // 0x141940b9c: add rcx, rax
    rcx = t104;

    // 0x141940ba3: add rcx, rsi
    rcx = v5331;

    // 0x141940bb4: mov r13, r12
    r13 = v5151;

    // 0x141940bba: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2818;

    // 0x141940bc1: sub rcx, rdx
    rcx = t105;

    // 0x141940bce: add rax, rcx
    rax = t106;

    // 0x141940bd1: mov r14, qword ptr [rbp - 0x10]
    r14 = v4773;

    // 0x141940bd5: or r14, qword ptr [rbp - 0x48]
    r14 = v4645;

    // 0x141940bd9: mov r11, r14
    r11 = v5395;

    // 0x141940be0: mov r9, qword ptr [rbp - 0x30]
    r9 = v4277;

    // 0x141940be4: or r11, r9
    r11 = v5415;

    // 0x141940be7: mov rsi, r11
    rsi = v5417;

    // 0x141940bea: mov r12, qword ptr [rbp - 0x18]
    r12 = v4365;

    // 0x141940bee: or rsi, r12
    rsi = v5424;

    // 0x141940bf1: imul rsi, rax
    rsi = v5385;

    // 0x141940c05: sub rdi, rsi
    rdi = t107;

    // 0x141940c12: add r10, rdi
    r10 = t108;

    // 0x141940c15: sub rax, rsi
    rax = t109;

    // 0x141940c18: add rsi, rdx
    rsi = t110;

    // 0x141940c1b: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5173;

    // 0x141940c23: sub rax, r10
    rax = v5474;

    // 0x141940c26: add rsi, r10
    rsi = v5482;

    // 0x141940c33: add r8, rsi
    r8 = t111;

    // 0x141940c3a: add r8, rax
    r8 = v5514;

    // 0x141940c47: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3025;

    // 0x141940c4b: mov rsi, rcx
    rsi = v5536;

    // 0x141940c52: add rsi, qword ptr [rbp - 0x78]
    rsi = v3502;

    // 0x141940c6f: add r10, rsi
    r10 = v5569;

    // 0x141940c72: sub rax, rsi
    rax = v5565;

    // 0x141940c75: mov rsi, rdx
    rsi = v5490;

    // 0x141940c78: or rsi, rbx
    rsi = v5206;

    // 0x141940c7b: mov rdi, rsi
    rdi = v5591;

    // 0x141940c7e: or rdi, r12
    rdi = v5426;

    // 0x141940c81: or r14, rdi
    r14 = v5600;

    // 0x141940c88: add rax, r10
    rax = v5573;

    // 0x141940c8b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3038;

    // 0x141940c92: mov r9, qword ptr [rbp - 0x98]
    r9 = v3066;

    // 0x141940c99: sub rdx, r9
    rdx = t112;

    // 0x141940ca8: mov r12, qword ptr [rbp - 0x58]
    r12 = v4749;

    // 0x141940cac: or r12, qword ptr [rbp - 0x60]
    r12 = t113;

    // 0x141940cb0: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2831;

    // 0x141940cb7: mov r14, qword ptr [rbp - 0x20]
    r14 = v5343;

    // 0x141940ccc: setne al
    rax = t114;

    // 0x141940ccf: or al, cl
    rax = t115;

    // 0x141940cd1: and al, r10b
    rax = t116;

    // 0x141940cd4: movzx eax, al
    rax = t117;

    // 0x141940cd7: or rax, rsi
    rax = v5715;

    // 0x141940cda: imul rax, rdx
    rax = t118;

    // 0x141940cde: add rax, r9
    rax = t119;

    // 0x141940cf6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v2835;

    // 0x141940cfd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3053;

    // 0x141940d04: sub rcx, rsi
    rcx = t120;

    // 0x141940d07: sub rcx, rax
    rcx = t121;

    // 0x141940d14: add rdx, rcx
    rdx = t122;

    // 0x141940d17: or rdi, r11
    rdi = v5417;

    // 0x141940d1a: imul rdi, rdx
    rdi = v5778;

    // 0x141940d2e: add rcx, rdi
    rcx = t123;

    // 0x141940d39: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3855;

    // 0x141940d3d: sub r15, rcx
    r15 = t124;

    // 0x141940d4a: add rax, r15
    rax = t125;

    // 0x141940d4d: add rcx, qword ptr [rbp - 0x40]
    rcx = t126;

    // 0x141940d51: mov rdx, rcx
    rdx = v5854;

    // 0x141940d5e: add rcx, rdx
    rcx = t127;

    // 0x141940d65: add rcx, rax
    rcx = v5866;

    // 0x141940d7a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4030;

    // 0x141940d7e: imul rax, rcx
    rax = t128;

    // 0x141940d8c: imul rdx, rcx
    rdx = t129;

    // 0x141940d9a: add rcx, rdx
    rcx = t130;

    // 0x141940d9d: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5913;

    // 0x141940da2: sub rdx, rcx
    rdx = t131;

    // 0x141940daf: add rsi, rdx
    rsi = t132;

    // 0x141940db7: sub rdx, rsi
    rdx = v5925;

    // 0x141940dc4: add rdi, rdx
    rdi = t133;

    // 0x141940dcc: sub rdx, rdi
    rdx = v5947;

    // 0x141940dd9: add r10, rdx
    r10 = t134;

    // 0x141940de1: sub rdx, r10
    rdx = v5969;

    // 0x141940dee: add r11, rdx
    r11 = t135;

    // 0x141940df5: add rax, qword ptr [rbp - 0x38]
    rax = t136;

    // 0x141940df9: add rax, rcx
    rax = t137;

    // 0x141940dfc: add rax, rsi
    rax = v6021;

    // 0x141940dff: add rax, rdi
    rax = v6029;

    // 0x141940e02: add rax, r10
    rax = v6037;

    // 0x141940e05: add rax, r11
    rax = v6045;

    // 0x141940e12: add rcx, rax
    rcx = t138;

    // 0x141940e15: add rcx, r14
    rcx = t139;

    // 0x141940e1f: pop rbp
    rbp = v2057;

    // 0x1403dab3a: mov rsp, r12
    rsp = v5660;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5526;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5618;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v5728;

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
    rdx = v5815;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dab4a: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t140;
    *(uint8_t*)0x7fff001fee4e = t141;
    *(uint8_t*)0x7fff001fee4d = t142;
    *(uint8_t*)0x7fff001fee4c = t143;
    *(uint8_t*)0x7fff001fee4b = t144;
    *(uint8_t*)0x7fff001fee4a = t145;
    *(uint8_t*)0x7fff001fee49 = t146;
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
    *(uint8_t*)0x7fff001fee77 = t147;
    *(uint8_t*)0x7fff001fee76 = t148;
    *(uint8_t*)0x7fff001fee75 = t149;
    *(uint8_t*)0x7fff001fee74 = t150;
    *(uint8_t*)0x7fff001fee73 = t151;
    *(uint8_t*)0x7fff001fee72 = t152;
    *(uint8_t*)0x7fff001fee71 = t153;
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
    *(uint8_t*)0x7fff001fee97 = t154;
    *(uint8_t*)0x7fff001fee96 = t155;
    *(uint8_t*)0x7fff001fee95 = t156;
    *(uint8_t*)0x7fff001fee94 = t157;
    *(uint8_t*)0x7fff001fee93 = t158;
    *(uint8_t*)0x7fff001fee92 = t159;
    *(uint8_t*)0x7fff001fee91 = t160;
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
    *(uint8_t*)0x7fff001feecf = t161;
    *(uint8_t*)0x7fff001feece = t162;
    *(uint8_t*)0x7fff001feecd = t163;
    *(uint8_t*)0x7fff001feecc = t164;
    *(uint8_t*)0x7fff001feecb = t165;
    *(uint8_t*)0x7fff001feeca = t166;
    *(uint8_t*)0x7fff001feec9 = t167;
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
    *(uint8_t*)0x7fff001fee27 = t168;
    *(uint8_t*)0x7fff001fee26 = t169;
    *(uint8_t*)0x7fff001fee25 = t170;
    *(uint8_t*)0x7fff001fee24 = t171;
    *(uint8_t*)0x7fff001fee23 = t172;
    *(uint8_t*)0x7fff001fee22 = t173;
    *(uint8_t*)0x7fff001fee21 = t174;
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
    *(uint8_t*)0x7fff001fef2f = t175;
    *(uint8_t*)0x7fff001fef2e = t176;
    *(uint8_t*)0x7fff001fef2d = t177;
    *(uint8_t*)0x7fff001fef2c = t178;
    *(uint8_t*)0x7fff001fef2b = t179;
    *(uint8_t*)0x7fff001fef2a = t180;
    *(uint8_t*)0x7fff001fef29 = t181;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t182;
    *(uint8_t*)0x7fff001fef3e = t183;
    *(uint8_t*)0x7fff001fef3d = t184;
    *(uint8_t*)0x7fff001fef3c = t185;
    *(uint8_t*)0x7fff001fef3b = t186;
    *(uint8_t*)0x7fff001fef3a = t187;
    *(uint8_t*)0x7fff001fef39 = t188;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t189;
    *(uint8_t*)0x7fff001fef46 = t190;
    *(uint8_t*)0x7fff001fef45 = t191;
    *(uint8_t*)0x7fff001fef44 = t192;
    *(uint8_t*)0x7fff001fef43 = t193;
    *(uint8_t*)0x7fff001fef42 = t194;
    *(uint8_t*)0x7fff001fef41 = t195;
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
    *(uint8_t*)0x7fff001fef67 = t196;
    *(uint8_t*)0x7fff001fef66 = t197;
    *(uint8_t*)0x7fff001fef65 = t198;
    *(uint8_t*)0x7fff001fef64 = t199;
    *(uint8_t*)0x7fff001fef63 = t200;
    *(uint8_t*)0x7fff001fef62 = t201;
    *(uint8_t*)0x7fff001fef61 = t202;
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
    *(uint8_t*)0x7fff001fef97 = t203;
    *(uint8_t*)0x7fff001fef96 = t204;
    *(uint8_t*)0x7fff001fef95 = t205;
    *(uint8_t*)0x7fff001fef94 = t206;
    *(uint8_t*)0x7fff001fef93 = t207;
    *(uint8_t*)0x7fff001fef92 = t208;
    *(uint8_t*)0x7fff001fef91 = t209;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t210;
    *(uint8_t*)0x7fff001fef9e = t211;
    *(uint8_t*)0x7fff001fef9d = t212;
    *(uint8_t*)0x7fff001fef9c = t213;
    *(uint8_t*)0x7fff001fef9b = t214;
    *(uint8_t*)0x7fff001fef9a = t215;
    *(uint8_t*)0x7fff001fef99 = t216;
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
    *(uint8_t*)0x7fff001fefb7 = t217;
    *(uint8_t*)0x7fff001fefb6 = t218;
    *(uint8_t*)0x7fff001fefb5 = t219;
    *(uint8_t*)0x7fff001fefb4 = t220;
    *(uint8_t*)0x7fff001fefb3 = t221;
    *(uint8_t*)0x7fff001fefb2 = t222;
    *(uint8_t*)0x7fff001fefb1 = t223;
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

    // 0x14042d392: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14213a283: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14213a291: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14213a2a6: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x8d;
    *(uint8_t*)0x7fff001fefe6 = 0x8f;
    *(uint8_t*)0x7fff001fefe5 = 0x46;
    *(uint8_t*)0x7fff001fefe4 = 0xfe;
    *(uint8_t*)0x7fff001fefe3 = 0xeb;
    *(uint8_t*)0x7fff001fefe2 = 0xf5;
    *(uint8_t*)0x7fff001fefe1 = 0xbe;
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14194035f: push rbp
    *(uint8_t*)0x7fff001fee37 = t196;
    *(uint8_t*)0x7fff001fee36 = t197;
    *(uint8_t*)0x7fff001fee35 = t198;
    *(uint8_t*)0x7fff001fee34 = t199;
    *(uint8_t*)0x7fff001fee33 = t200;
    *(uint8_t*)0x7fff001fee32 = t201;
    *(uint8_t*)0x7fff001fee31 = t202;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14194036e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0xd;
    *(uint8_t*)0x7fff001fedf6 = 0xbc;
    *(uint8_t*)0x7fff001fedf5 = 0xba;
    *(uint8_t*)0x7fff001fedf4 = 0xd8;
    *(uint8_t*)0x7fff001fedf3 = 0x4b;
    *(uint8_t*)0x7fff001fedf2 = 0x25;
    *(uint8_t*)0x7fff001fedf1 = 0xd4;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x141940377: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t224;
    *(uint8_t*)0x7fff001fedae = t225;
    *(uint8_t*)0x7fff001fedad = t226;
    *(uint8_t*)0x7fff001fedac = t227;
    *(uint8_t*)0x7fff001fedab = t228;
    *(uint8_t*)0x7fff001fedaa = t229;
    *(uint8_t*)0x7fff001feda9 = t230;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x1419403c8: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe64d3852e07786e3;

    // 0x1419403cb: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1419403db: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe64d3852e07786e4;

    // 0x1419403f1: cmp r11, rax
    *(bytes<0>*)<sym> = 0x461b561b2a1ab51e;

    // 0x141940402: cmp r11, rax
    *(bytes<0>*)<sym> = 0x461b561b2a1ab51d;

    // 0x14194040d: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2911;

    // 0x141940419: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x14194042a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v2835;

    // 0x14194043b: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x40;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x3d;
    *(uint64_t*)0x7fff001fedf8 = v3012;

    // 0x141940446: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3025;

    // 0x141940451: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t231;
    *(uint8_t*)0x7fff001fed96 = t232;
    *(uint8_t*)0x7fff001fed95 = t233;
    *(uint8_t*)0x7fff001fed94 = t234;
    *(uint8_t*)0x7fff001fed93 = t235;
    *(uint8_t*)0x7fff001fed92 = t236;
    *(uint8_t*)0x7fff001fed91 = t237;
    *(uint64_t*)0x7fff001fed90 = v3038;

    // 0x141940466: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t238;
    *(uint8_t*)0x7fff001fed86 = t239;
    *(uint8_t*)0x7fff001fed85 = t240;
    *(uint8_t*)0x7fff001fed84 = t241;
    *(uint8_t*)0x7fff001fed83 = t242;
    *(uint8_t*)0x7fff001fed82 = t243;
    *(uint8_t*)0x7fff001fed81 = t244;
    *(uint64_t*)0x7fff001fed80 = v3053;

    // 0x141940474: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0xde;
    *(uint8_t*)0x7fff001fed9e = 0x13;
    *(uint8_t*)0x7fff001fed9d = 0x2;
    *(uint8_t*)0x7fff001fed9c = 0xd2;
    *(uint8_t*)0x7fff001fed9b = 0xe3;
    *(uint8_t*)0x7fff001fed9a = 0x69;
    *(uint8_t*)0x7fff001fed99 = 0x45;
    *(uint64_t*)0x7fff001fed98 = v3066;

    // 0x1419404bd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2930;

    // 0x1419404e4: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xd834cb5b1de408f2;

    // 0x141940515: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3185;

    // 0x141940556: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x8d;
    *(uint8_t*)0x7fff001fede6 = 0x8f;
    *(uint8_t*)0x7fff001fede5 = 0x46;
    *(uint8_t*)0x7fff001fede4 = 0xfe;
    *(uint8_t*)0x7fff001fede3 = 0xeb;
    *(uint8_t*)0x7fff001fede2 = 0xf5;
    *(uint8_t*)0x7fff001fede1 = 0xbe;
    *(uint64_t*)0x7fff001fede0 = v2837;

    // 0x14194055d: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x141940567: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x141940584: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14194059b: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419405bd: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3502;

    // 0x1419406e9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t245;
    *(uint8_t*)0x7fff001fedc6 = t246;
    *(uint8_t*)0x7fff001fedc5 = t247;
    *(uint8_t*)0x7fff001fedc4 = t248;
    *(uint8_t*)0x7fff001fedc3 = t249;
    *(uint8_t*)0x7fff001fedc2 = t250;
    *(uint8_t*)0x7fff001fedc1 = t251;
    *(uint64_t*)0x7fff001fedc0 = v3855;

    // 0x141940730: mov qword ptr [rcx + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3611;

    // 0x14194074a: cmp r13, rax
    *(bytes<0>*)<sym> = t252;

    // 0x141940778: and edx, r14d
    *(bytes<0>*)<sym> = t253;

    // 0x14194077b: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t254;
    *(uint8_t*)0x7fff001fedce = t255;
    *(uint8_t*)0x7fff001fedcd = t256;
    *(uint8_t*)0x7fff001fedcc = t257;
    *(uint8_t*)0x7fff001fedcb = t258;
    *(uint8_t*)0x7fff001fedca = t259;
    *(uint8_t*)0x7fff001fedc9 = t260;
    *(uint64_t*)0x7fff001fedc8 = v4030;

    // 0x14194084d: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4277;

    // 0x141940891: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4365;

    // 0x141940977: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4645;

    // 0x141940982: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t261;
    *(uint8_t*)0x7fff001fedd6 = t262;
    *(uint8_t*)0x7fff001fedd5 = t263;
    *(uint8_t*)0x7fff001fedd4 = t264;
    *(uint8_t*)0x7fff001fedd3 = t265;
    *(uint8_t*)0x7fff001fedd2 = t266;
    *(uint8_t*)0x7fff001fedd1 = t267;
    *(uint64_t*)0x7fff001fedd0 = v4662;

    // 0x1419409c9: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t268;
    *(uint8_t*)0x7fff001fedde = t269;
    *(uint8_t*)0x7fff001feddd = t270;
    *(uint8_t*)0x7fff001feddc = t271;
    *(uint8_t*)0x7fff001feddb = t272;
    *(uint8_t*)0x7fff001fedda = t273;
    *(uint8_t*)0x7fff001fedd9 = t274;
    *(uint64_t*)0x7fff001fedd8 = v4749;

    // 0x1419409de: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4773;

    // 0x141940b30: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5173;

    // 0x141940ba6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t275;
    *(uint8_t*)0x7fff001fee16 = t276;
    *(uint8_t*)0x7fff001fee15 = t277;
    *(uint8_t*)0x7fff001fee14 = t278;
    *(uint8_t*)0x7fff001fee13 = t279;
    *(uint8_t*)0x7fff001fee12 = t280;
    *(uint8_t*)0x7fff001fee11 = t281;
    *(uint64_t*)0x7fff001fee10 = v5343;

    // 0x141940bdc: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5395;

    // 0x141940cbb: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t282;
    *(uint8_t*)0x7fff001fee46 = t283;
    *(uint8_t*)0x7fff001fee45 = t284;
    *(uint8_t*)0x7fff001fee44 = t285;
    *(uint8_t*)0x7fff001fee43 = t286;
    *(uint8_t*)0x7fff001fee42 = t287;
    *(uint8_t*)0x7fff001fee41 = t288;
    *(uint64_t*)0x7fff001fee40 = v5662;

    // 0x141940cbf: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t289;
    *(uint8_t*)0x7fff001fee4e = t290;
    *(uint8_t*)0x7fff001fee4d = t291;
    *(uint8_t*)0x7fff001fee4c = t292;
    *(uint8_t*)0x7fff001fee4b = t293;
    *(uint8_t*)0x7fff001fee4a = t294;
    *(uint8_t*)0x7fff001fee49 = t295;
    *(uint64_t*)0x7fff001fee48 = v5526;

    // 0x141940cc4: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v5618;

    // 0x141940cd4: movzx eax, al
    *(bytes<0>*)<sym> = t296;
    *(bytes<0>*)<sym> = t297;

    // 0x141940ce1: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t298;
    *(uint8_t*)0x7fff001fef46 = t299;
    *(uint8_t*)0x7fff001fef45 = t300;
    *(uint8_t*)0x7fff001fef44 = t301;
    *(uint8_t*)0x7fff001fef43 = t302;
    *(uint8_t*)0x7fff001fef42 = t303;
    *(uint8_t*)0x7fff001fef41 = t304;
    *(uint64_t*)0x7fff001fef40 = v5728;

    // 0x141940d31: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
    *(uint64_t*)0x7fff001fefb0 = v5815;

    // 0x141940d68: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t312;
    *(uint8_t*)0x7fff001fefde = t313;
    *(uint8_t*)0x7fff001fefdd = t314;
    *(uint8_t*)0x7fff001fefdc = t315;
    *(uint8_t*)0x7fff001fefdb = t316;
    *(uint8_t*)0x7fff001fefda = t317;
    *(uint8_t*)0x7fff001fefd9 = t318;
    *(uint64_t*)0x7fff001fefd8 = v5878;

    // 0x1403dab3d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xab;
    *(uint64_t*)0x7fff001fee38 = 0x1403dab42;

    // 0x1403dab4a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xab;
    *(uint64_t*)0x7fff001feff8 = 0x1403dab4e;

    // 0x1972: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
