# Devirtualized pseudocode — chain bdll_18039dd2d

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039dd2d` |
| seed | `0xb949336185a377c7` |
| insns_emulated | `2957` |
| expected_insns | `543` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc3e0cf4d8d6d3874` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 585 |
| raw mem_writes | 5527 |
| stmts after lifting | 1604 |
| constant-only writes before fold | 960 |
| constant-only writes after fold  | 960 |
| byte-stores coalesced | 92 |
| stmts killed by DCE | 500 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xc3e0cf4d8d6d2684
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x5b280e2829ca7b16
   rsp = 0x7fff001fef18
   rip = 0xc3e0cf4d8d6d3876
```

## CSE common sub-expressions

```
    t1 = (v3979 ^ v3977)
    t2 = (v3983 * v3977)
    t3 = (v3994 >> 0x3c)
    t4 = (v4003 >> 0x20)
    t5 = (v4005 >> (zext<64>(extract<7:0>(v3996)) & 0x3f))
    t6 = (v4012 ^ v3990)
    t7 = (v4031 * v3977)
    t8 = (v4044 ^ v4042)
    t9 = (v4048 * v4042)
   t10 = (v4059 >> 0x3c)
   t11 = (v4068 >> 0x20)
   t12 = (v4070 >> (zext<64>(extract<7:0>(v4061)) & 0x3f))
   t13 = (v4077 ^ v4055)
   t14 = (v4084 * v4042)
   t15 = (v4038 ^ v4091)
   t16 = (v4104 ^ v4102)
   t17 = (v4106 * v4102)
   t18 = (v4117 >> 0x3c)
   t19 = (v4126 >> 0x20)
   t20 = (v4128 >> (zext<64>(extract<7:0>(v4119)) & 0x3f))
   t21 = (v4142 + v4095)
   t22 = (v4135 ^ v4113)
   t23 = (v4152 * v4102)
   t24 = (v4159 ^ v4091)
   t25 = (v4172 ^ v4170)
   t26 = (v4185 * v4170)
   t27 = (v4196 >> 0x3c)
   t28 = (v4205 >> 0x20)
   t29 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t30 = (v4221 ^ v4163)
   t31 = (v4214 ^ v4192)
   t32 = (v4230 * v4170)
   t33 = (v4237 ^ v4091)
   t34 = (v4263 ^ v4256)
   t35 = (v4265 | v4223)
   t36 = concat(0x0, ((v4284 == 1) ? 0x1 : 0x0))
   t37 = (v4290 ^ v4288)
   t38 = (v4292 * v4288)
   t39 = (v4303 >> 0x3c)
   t40 = (v4312 >> 0x20)
   t41 = (v4314 >> (zext<64>(extract<7:0>(v4305)) & 0x3f))
   t42 = (v4321 ^ v4299)
   t43 = (v4328 * v4288)
   t44 = (v4335 ^ v4091)
   t45 = concat(0x0, ((v4361 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4365)
   t47 = (v4366 * v4144)
   t48 = (v4401 - v4373)
   t49 = (v4411 + v4373)
   t50 = (v4568 - v4560)
   t51 = (v4578 + v4570)
   t52 = (v4646 + v4560)
   t53 = (v4639 - v4650)
   t54 = (v4666 + v4658)
   t55 = (v4783 - v4650)
   t56 = (v4803 - v4793)
   t57 = (v4795 - v4813)
   t58 = (v4825 + v4817)
   t59 = (v4793 + v4424)
   t60 = (v4835 + v4813)
   t61 = (v4851 + v4843)
   t62 = -(v4873)
   t63 = (v4885 + v4873)
   t64 = (v4695 ^ v4450)
   t65 = (v4928 - v4930)
   t66 = (v4940 + v4930)
   t67 = (v4450 - v5052)
   t68 = (v4921 - v5052)
   t69 = (v5052 + v5062)
   t70 = (v5066 - v5062)
   t71 = (v5054 - v5062)
   t72 = (v5074 + v5100)
   t73 = (v5090 - v5100)
   t74 = (v5301 + v4865)
   t75 = (v5535 * v5533)
   t76 = (v5541 >> 0x20)
   t77 = (v5550 >> 0x3c)
   t78 = (v5543 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
   t79 = (v5559 ^ v5537)
   t80 = (v5570 * v5533)
   t81 = (v5577 ^ v5527)
   t82 = (v5614 * v5581)
   t83 = -(v5616)
   t84 = (v5632 * v5581)
   t85 = -(v5634)
   t86 = (v5531 * v5581)
   t87 = -(v5667)
   t88 = (v5679 * v5581)
   t89 = (v5685 ^ v5527)
   t90 = (v5687 ^ v5681)
   t91 = (v5566 * v5581)
   t92 = (v5705 - v5701)
   t93 = extract<63:56>(v2059)
   t94 = extract<55:48>(v2059)
   t95 = extract<47:40>(v2059)
   t96 = extract<39:32>(v2059)
   t97 = extract<31:24>(v2059)
   t98 = extract<23:16>(v2059)
   t99 = extract<15:8>(v2059)
  t100 = extract<63:56>(v2050)
  t101 = extract<55:48>(v2050)
  t102 = extract<47:40>(v2050)
  t103 = extract<39:32>(v2050)
  t104 = extract<31:24>(v2050)
  t105 = extract<23:16>(v2050)
  t106 = extract<15:8>(v2050)
  t107 = extract<63:56>(v2056)
  t108 = extract<55:48>(v2056)
  t109 = extract<47:40>(v2056)
  t110 = extract<39:32>(v2056)
  t111 = extract<31:24>(v2056)
  t112 = extract<23:16>(v2056)
  t113 = extract<15:8>(v2056)
  t114 = extract<63:56>(v2048)
  t115 = extract<55:48>(v2048)
  t116 = extract<47:40>(v2048)
  t117 = extract<39:32>(v2048)
  t118 = extract<31:24>(v2048)
  t119 = extract<23:16>(v2048)
  t120 = extract<15:8>(v2048)
  t121 = extract<63:56>(v2049)
  t122 = extract<55:48>(v2049)
  t123 = extract<47:40>(v2049)
  t124 = extract<39:32>(v2049)
  t125 = extract<31:24>(v2049)
  t126 = extract<23:16>(v2049)
  t127 = extract<15:8>(v2049)
  t128 = extract<63:56>(v2055)
  t129 = extract<55:48>(v2055)
  t130 = extract<47:40>(v2055)
  t131 = extract<39:32>(v2055)
  t132 = extract<31:24>(v2055)
  t133 = extract<23:16>(v2055)
  t134 = extract<15:8>(v2055)
  t135 = extract<63:56>(v2054)
  t136 = extract<55:48>(v2054)
  t137 = extract<47:40>(v2054)
  t138 = extract<39:32>(v2054)
  t139 = extract<31:24>(v2054)
  t140 = extract<23:16>(v2054)
  t141 = extract<15:8>(v2054)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2247)
  t150 = extract<55:48>(v2247)
  t151 = extract<47:40>(v2247)
  t152 = extract<39:32>(v2247)
  t153 = extract<31:24>(v2247)
  t154 = extract<23:16>(v2247)
  t155 = extract<15:8>(v2247)
  t156 = extract<63:56>(v2058)
  t157 = extract<55:48>(v2058)
  t158 = extract<47:40>(v2058)
  t159 = extract<39:32>(v2058)
  t160 = extract<31:24>(v2058)
  t161 = extract<23:16>(v2058)
  t162 = extract<15:8>(v2058)
  t163 = extract<63:56>(v2053)
  t164 = extract<55:48>(v2053)
  t165 = extract<47:40>(v2053)
  t166 = extract<39:32>(v2053)
  t167 = extract<31:24>(v2053)
  t168 = extract<23:16>(v2053)
  t169 = extract<15:8>(v2053)
  t170 = extract<63:56>(v2057)
  t171 = extract<55:48>(v2057)
  t172 = extract<47:40>(v2057)
  t173 = extract<39:32>(v2057)
  t174 = extract<31:24>(v2057)
  t175 = extract<23:16>(v2057)
  t176 = extract<15:8>(v2057)
  t177 = extract<63:56>(v4046)
  t178 = extract<55:48>(v4046)
  t179 = extract<47:40>(v4046)
  t180 = extract<39:32>(v4046)
  t181 = extract<31:24>(v4046)
  t182 = extract<23:16>(v4046)
  t183 = extract<15:8>(v4046)
  t184 = (v4339 - v4346)
  t185 = (extract<31:0>(v4363) & extract<31:0>(v4286))
  t186 = extract<63:56>(v4437)
  t187 = extract<55:48>(v4437)
  t188 = extract<47:40>(v4437)
  t189 = extract<39:32>(v4437)
  t190 = extract<31:24>(v4437)
  t191 = extract<23:16>(v4437)
  t192 = extract<15:8>(v4437)
  t193 = extract<63:56>(v4865)
  t194 = extract<55:48>(v4865)
  t195 = extract<47:40>(v4865)
  t196 = extract<39:32>(v4865)
  t197 = extract<31:24>(v4865)
  t198 = extract<23:16>(v4865)
  t199 = extract<15:8>(v4865)
  t200 = extract<63:56>(v4889)
  t201 = extract<55:48>(v4889)
  t202 = extract<47:40>(v4889)
  t203 = extract<39:32>(v4889)
  t204 = extract<31:24>(v4889)
  t205 = extract<23:16>(v4889)
  t206 = extract<15:8>(v4889)
  t207 = extract<63:56>(v4944)
  t208 = extract<55:48>(v4944)
  t209 = extract<47:40>(v4944)
  t210 = extract<39:32>(v4944)
  t211 = extract<31:24>(v4944)
  t212 = extract<23:16>(v4944)
  t213 = extract<15:8>(v4944)
  t214 = extract<63:56>(v5126)
  t215 = extract<55:48>(v5126)
  t216 = extract<47:40>(v5126)
  t217 = extract<39:32>(v5126)
  t218 = extract<31:24>(v5126)
  t219 = extract<23:16>(v5126)
  t220 = extract<15:8>(v5126)
  t221 = extract<63:56>(v5367)
  t222 = extract<55:48>(v5367)
  t223 = extract<47:40>(v5367)
  t224 = extract<39:32>(v5367)
  t225 = extract<31:24>(v5367)
  t226 = extract<23:16>(v5367)
  t227 = extract<15:8>(v5367)
  t228 = extract<63:56>(v5371)
  t229 = extract<55:48>(v5371)
  t230 = extract<47:40>(v5371)
  t231 = extract<39:32>(v5371)
  t232 = extract<31:24>(v5371)
  t233 = extract<23:16>(v5371)
  t234 = extract<15:8>(v5371)
  t235 = extract<63:56>(v5391)
  t236 = extract<55:48>(v5391)
  t237 = extract<47:40>(v5391)
  t238 = extract<39:32>(v5391)
  t239 = extract<31:24>(v5391)
  t240 = extract<23:16>(v5391)
  t241 = extract<15:8>(v5391)
  t242 = extract<63:56>(v5387)
  t243 = extract<55:48>(v5387)
  t244 = extract<47:40>(v5387)
  t245 = extract<39:32>(v5387)
  t246 = extract<31:24>(v5387)
  t247 = extract<23:16>(v5387)
  t248 = extract<15:8>(v5387)
  t249 = extract<63:56>(v5345)
  t250 = extract<55:48>(v5345)
  t251 = extract<47:40>(v5345)
  t252 = extract<39:32>(v5345)
  t253 = extract<31:24>(v5345)
  t254 = extract<23:16>(v5345)
  t255 = extract<15:8>(v5345)
  t256 = extract<63:56>(v5401)
  t257 = extract<55:48>(v5401)
  t258 = extract<47:40>(v5401)
  t259 = extract<39:32>(v5401)
  t260 = extract<31:24>(v5401)
  t261 = extract<23:16>(v5401)
  t262 = extract<15:8>(v5401)
  t263 = extract<63:56>(v5379)
  t264 = extract<55:48>(v5379)
  t265 = extract<47:40>(v5379)
  t266 = extract<39:32>(v5379)
  t267 = extract<31:24>(v5379)
  t268 = extract<23:16>(v5379)
  t269 = extract<15:8>(v5379)
  t270 = extract<63:56>(v5529)
  t271 = extract<55:48>(v5529)
  t272 = extract<47:40>(v5529)
  t273 = extract<39:32>(v5529)
  t274 = extract<31:24>(v5529)
  t275 = extract<23:16>(v5529)
  t276 = extract<15:8>(v5529)
  t277 = extract<63:56>(v5650)
  t278 = extract<55:48>(v5650)
  t279 = extract<47:40>(v5650)
  t280 = extract<39:32>(v5650)
  t281 = extract<31:24>(v5650)
  t282 = extract<23:16>(v5650)
  t283 = extract<15:8>(v5650)
  t284 = extract<63:56>(v5701)
  t285 = extract<55:48>(v5701)
  t286 = extract<47:40>(v5701)
  t287 = extract<39:32>(v5701)
  t288 = extract<31:24>(v5701)
  t289 = extract<23:16>(v5701)
  t290 = extract<15:8>(v5701)
  t291 = extract<7:0>(v5718)
  t292 = (0x2 * extract<7:0>(v5718))
  t293 = (0x3 * extract<7:0>(v5718))
  t294 = (0x4 * extract<7:0>(v5718))
  t295 = (0x5 * extract<7:0>(v5718))
  t296 = (0x6 * extract<7:0>(v5718))
  t297 = (0x7 * extract<7:0>(v5718))
  t298 = (0x8 * extract<7:0>(v5718))
  t299 = (0x9 * extract<7:0>(v5718))
  t300 = (0xa * extract<7:0>(v5718))
  t301 = (0xb * extract<7:0>(v5718))
  t302 = (0xc * extract<7:0>(v5718))
  t303 = (0xd * extract<7:0>(v5718))
  t304 = (0xe * extract<7:0>(v5718))
  t305 = (0xf * extract<7:0>(v5718))
  t306 = (0x10 * extract<7:0>(v5718))
  t307 = (0x11 * extract<7:0>(v5718))
  t308 = (0x12 * extract<7:0>(v5718))
  t309 = (0x13 * extract<7:0>(v5718))
  t310 = (0x14 * extract<7:0>(v5718))
  t311 = (0x15 * extract<7:0>(v5718))
  t312 = (0x16 * extract<7:0>(v5718))
  t313 = (0x17 * extract<7:0>(v5718))
  t314 = (0x18 * extract<7:0>(v5718))
  t315 = (0x19 * extract<7:0>(v5718))
  t316 = (0x1a * extract<7:0>(v5718))
  t317 = (0x1b * extract<7:0>(v5718))
  t318 = (0x1c * extract<7:0>(v5718))
  t319 = (0x1d * extract<7:0>(v5718))
  t320 = (0x1e * extract<7:0>(v5718))
  t321 = (0x1f * extract<7:0>(v5718))
  t322 = (0x20 * extract<7:0>(v5718))
  t323 = (0x21 * extract<7:0>(v5718))
  t324 = (0x22 * extract<7:0>(v5718))
  t325 = (0x23 * extract<7:0>(v5718))
  t326 = (0x24 * extract<7:0>(v5718))
  t327 = (0x25 * extract<7:0>(v5718))
  t328 = (0x26 * extract<7:0>(v5718))
  t329 = (0x27 * extract<7:0>(v5718))
  t330 = (0x28 * extract<7:0>(v5718))
  t331 = (0x29 * extract<7:0>(v5718))
  t332 = (0x2a * extract<7:0>(v5718))
  t333 = (0x2b * extract<7:0>(v5718))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180021d23: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181695809: mov rbp, rsp
    rbp = v2783;

    // 0x181695813: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18169581f: mov r13, qword ptr [r12 + 0x170]
    r13 = v2411;

    // 0x181695827: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x181695868: imul rax, rdx
    rax = v2870;

    // 0x1816958ad: mov r8, r11
    r8 = v2960;

    // 0x1816958b0: xor r8, rsi
    r8 = v2962;

    // 0x1816958b7: mov rcx, r8
    rcx = v2973;

    // 0x1816958be: mov rdi, r8
    rdi = v2973;

    // 0x1816958d5: mov r9, r11
    r9 = v2960;

    // 0x1816958d8: xor r9, r8
    r9 = v3009;

    // 0x1816958df: mov rcx, r9
    rcx = v3020;

    // 0x1816958e6: mov r14, r9
    r14 = v3020;

    // 0x18169591f: mov r8, r11
    r8 = v2960;

    // 0x181695922: xor r8, rdi
    r8 = v3100;

    // 0x181695929: mov rcx, r8
    rcx = v3111;

    // 0x181695930: mov r9, r8
    r9 = v3111;

    // 0x181695966: mov r8, r11
    r8 = v2960;

    // 0x181695969: xor r8, rdi
    r8 = v3187;

    // 0x181695970: mov rcx, r8
    rcx = v3198;

    // 0x181695977: mov rbx, r8
    rbx = v3198;

    // 0x1816959b2: mov rax, r13
    rax = v2818;

    // 0x1816959b5: mov rbx, r13
    rbx = v2818;

    // 0x1816959b8: xor rbx, r8
    rbx = v3284;

    // 0x1816959bf: mov rcx, rbx
    rcx = v3297;

    // 0x1816959c6: mov rdi, rbx
    rdi = v3297;

    // 0x1816959e1: mov r15, r13
    r15 = v2818;

    // 0x1816959e4: xor r15, rbx
    r15 = v3337;

    // 0x1816959eb: mov rcx, r15
    rcx = v3348;

    // 0x1816959f2: mov r8, r15
    r8 = v3348;

    // 0x181695a10: mov r15, r13
    r15 = v2818;

    // 0x181695a13: xor r15, rbx
    r15 = v3395;

    // 0x181695a1a: mov rcx, r15
    rcx = v3406;

    // 0x181695a21: mov r13, r15
    r13 = v3406;

    // 0x181695a5f: mov r15, rax
    r15 = v3286;

    // 0x181695a62: xor r15, r8
    r15 = v3480;

    // 0x181695a69: mov rcx, r15
    rcx = v3491;

    // 0x181695a70: mov r13, r15
    r13 = v3491;

    // 0x181695ab2: mov r15, rax
    r15 = v3286;

    // 0x181695ab5: xor r15, rbx
    r15 = v3579;

    // 0x181695abc: mov rcx, r15
    rcx = v3590;

    // 0x181695ac3: mov r8, r15
    r8 = v3590;

    // 0x181695ada: mov r13, rax
    r13 = v3286;

    // 0x181695add: xor r13, r15
    r13 = v3626;

    // 0x181695ae4: mov rcx, r13
    rcx = v3637;

    // 0x181695aef: mov r12, r13
    r12 = v3637;

    // 0x181695b11: mov r15, rax
    r15 = v3286;

    // 0x181695b18: xor r15, rbx
    r15 = v3699;

    // 0x181695b1f: mov rcx, r15
    rcx = v3721;

    // 0x181695b26: mov r13, r15
    r13 = v3721;

    // 0x181695b54: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2820;

    // 0x181695b6e: xor rax, rdx
    rax = v3811;

    // 0x181695b75: mov rcx, rax
    rcx = v3820;

    // 0x181695b7c: mov r13, rax
    r13 = v3820;

    // 0x181695baf: or r9, qword ptr [rbp - 0x18]
    r9 = v2921;

    // 0x181695bb3: or rsi, r9
    rsi = v3901;

    // 0x181695bb6: or r10, rsi
    r10 = v3908;

    // 0x181695bc0: or rax, rcx
    rax = v3922;

    // 0x181695bc7: or r10, rax
    r10 = v3935;

    // 0x181695bca: or r10, qword ptr [rbp - 0x50]
    r10 = v3953;

    // 0x181695bd8: imul rax, r10
    rax = v3967;

    // 0x181695bdc: mov r13, qword ptr [rbp - 0x38]
    r13 = v2673;

    // 0x181695be0: mov rcx, qword ptr [r13 + 0x80]
    rcx = v2049;

    // 0x181695bf1: mov r8, rcx
    r8 = v3975;

    // 0x181695bf4: mov r9, rcx
    r9 = v3975;

    // 0x181695bf7: xor r8, rdx
    r8 = t1;

    // 0x181695bfa: imul r8, rdx
    r8 = t2;

    // 0x181695bfe: mov rcx, r8
    rcx = v3990;

    // 0x181695c01: shr rcx, 0x3c
    rcx = t3;

    // 0x181695c05: mov rsi, r8
    rsi = v3990;

    // 0x181695c08: shr rsi, 0x20
    rsi = t4;

    // 0x181695c0c: shr rsi, cl
    rsi = t5;

    // 0x181695c1c: mov rbx, rcx
    rbx = v4021;

    // 0x181695c1f: xor rsi, r8
    rsi = t6;

    // 0x181695c22: imul rsi, rdx
    rsi = t7;

    // 0x181695c30: mov r8, r9
    r8 = v3981;

    // 0x181695c33: mov r15, r9
    r15 = v3981;

    // 0x181695c36: xor r8, rdx
    r8 = t8;

    // 0x181695c39: imul r8, rdx
    r8 = t9;

    // 0x181695c3d: mov rcx, r8
    rcx = v4055;

    // 0x181695c40: shr rcx, 0x3c
    rcx = t10;

    // 0x181695c44: mov rax, r8
    rax = v4055;

    // 0x181695c47: shr rax, 0x20
    rax = t11;

    // 0x181695c4b: shr rax, cl
    rax = t12;

    // 0x181695c4e: xor rax, r8
    rax = t13;

    // 0x181695c51: imul rax, rdx
    rax = t14;

    // 0x181695c55: xor rsi, rax
    rsi = t15;

    // 0x181695c62: mov r10, r15
    r10 = v4046;

    // 0x181695c65: xor r10, r9
    r10 = t16;

    // 0x181695c68: imul r10, r9
    r10 = t17;

    // 0x181695c6c: mov rcx, r10
    rcx = v4113;

    // 0x181695c6f: shr rcx, 0x3c
    rcx = t18;

    // 0x181695c73: mov r8, r10
    r8 = v4113;

    // 0x181695c76: shr r8, 0x20
    r8 = t19;

    // 0x181695c7a: shr r8, cl
    r8 = t20;

    // 0x181695c87: add rdx, rsi
    rdx = t21;

    // 0x181695c8a: xor r8, r10
    r8 = t22;

    // 0x181695c8d: imul r8, r9
    r8 = t23;

    // 0x181695c91: xor r8, rax
    r8 = t24;

    // 0x181695c9e: mov r9, r15
    r9 = v4046;

    // 0x181695ca5: xor r9, rsi
    r9 = t25;

    // 0x181695ca8: imul r9, rsi
    r9 = t26;

    // 0x181695cac: mov rcx, r9
    rcx = v4192;

    // 0x181695caf: shr rcx, 0x3c
    rcx = t27;

    // 0x181695cb3: mov r10, r9
    r10 = v4192;

    // 0x181695cb6: shr r10, 0x20
    r10 = t28;

    // 0x181695cba: shr r10, cl
    r10 = t29;

    // 0x181695cc7: xor rcx, r8
    rcx = t30;

    // 0x181695cca: xor r10, r9
    r10 = t31;

    // 0x181695ccd: imul r10, rsi
    r10 = t32;

    // 0x181695cd1: imul rbx, qword ptr [r13 + 0xc0]
    rbx = v2398;

    // 0x181695cdd: xor r10, rax
    r10 = t33;

    // 0x181695cea: xor r8, r10
    r8 = t34;

    // 0x181695cef: or r8, rcx
    r8 = t35;

    // 0x181695cf2: sete sil
    rsi = t36;

    // 0x181695d00: mov r9, r15
    r9 = v4046;

    // 0x181695d03: xor r9, r8
    r9 = t37;

    // 0x181695d06: imul r9, r8
    r9 = t38;

    // 0x181695d0a: mov rcx, r9
    rcx = v4299;

    // 0x181695d0d: shr rcx, 0x3c
    rcx = t39;

    // 0x181695d11: mov r10, r9
    r10 = v4299;

    // 0x181695d14: shr r10, 0x20
    r10 = t40;

    // 0x181695d18: shr r10, cl
    r10 = t41;

    // 0x181695d1b: xor r10, r9
    r10 = t42;

    // 0x181695d1e: imul r10, r8
    r10 = t43;

    // 0x181695d22: xor r10, rax
    r10 = t44;

    // 0x181695d35: sete r8b
    r8 = t45;

    // 0x181695d39: and r8d, esi
    r8 = t46;

    // 0x181695d3c: imul r8, rdx
    r8 = t47;

    // 0x181695d40: mov r15, qword ptr [rbp - 0x30]
    r15 = v2820;

    // 0x181695d59: mov rax, rdx
    rax = v4399;

    // 0x181695d5c: sub rax, r8
    rax = t48;

    // 0x181695d5f: imul rax, r15
    rax = v4403;

    // 0x181695d63: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3167;

    // 0x181695d67: or rcx, qword ptr [rbp - 0x10]
    rcx = v3080;

    // 0x181695d6b: mov rsi, qword ptr [r13]
    rsi = v2710;

    // 0x181695d73: mov rsi, qword ptr [r13 + 0x78]
    rsi = v2048;

    // 0x181695d7b: mov rbx, qword ptr [r13 + 0x120]
    rbx = v2058;

    // 0x181695d82: mov rsi, qword ptr [r13 + 0x198]
    rsi = v2729;

    // 0x181695d94: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2878;

    // 0x181695da9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3269;

    // 0x181695dbd: xor r11, r13
    r11 = v4504;

    // 0x181695dc4: mov rcx, r11
    rcx = v4513;

    // 0x181695dcb: mov r9, r11
    r9 = v4513;

    // 0x181695ddf: add rax, r8
    rax = t49;

    // 0x181695de2: mov rcx, r9
    rcx = v4553;

    // 0x181695de5: sub rcx, rax
    rcx = t50;

    // 0x181695df2: add r11, rcx
    r11 = t51;

    // 0x181695dff: mov r14, qword ptr [rbp - 0x40]
    r14 = v3286;

    // 0x181695e03: xor r14, r8
    r14 = v4588;

    // 0x181695e0a: mov rcx, r14
    rcx = v4599;

    // 0x181695e11: mov r13, r14
    r13 = v4599;

    // 0x181695e25: imul r11, rsi
    r11 = v4580;

    // 0x181695e29: add r11, rax
    r11 = t52;

    // 0x181695e2c: sub r13, r11
    r13 = t53;

    // 0x181695e39: add r8, r13
    r8 = t54;

    // 0x181695e57: mov r14, rdi
    r14 = v4687;

    // 0x181695e5a: mov r13, qword ptr [rbp - 0x40]
    r13 = v3286;

    // 0x181695e5e: sub rdi, r13
    rdi = v4687;

    // 0x181695e61: mov r10, qword ptr [rbp - 0x78]
    r10 = v3935;

    // 0x181695e65: imul rdi, r10
    rdi = v4699;

    // 0x181695e69: add rdi, r13
    rdi = v4709;

    // 0x181695e76: xor r13, rsi
    r13 = v4721;

    // 0x181695e7d: mov rcx, r13
    rcx = v4730;

    // 0x181695e84: mov rax, r13
    rax = v4730;

    // 0x181695e98: mov r12, qword ptr [rbp - 0x50]
    r12 = v3561;

    // 0x181695ea0: mov rcx, rax
    rcx = v4770;

    // 0x181695ea3: sub rcx, r11
    rcx = t55;

    // 0x181695ea6: lea rsi, [r11 + r8]
    rsi = v4650;

    // 0x181695eaa: sub rcx, r8
    rcx = v4785;

    // 0x181695eb7: sub r8, rsi
    r8 = t56;

    // 0x181695eba: imul r8, qword ptr [rbp - 0x18]
    r8 = v4805;

    // 0x181695ebf: sub rcx, r8
    rcx = t57;

    // 0x181695ecc: add r11, rcx
    r11 = t58;

    // 0x181695ecf: add rsi, qword ptr [rbp - 0x10]
    rsi = t59;

    // 0x181695ed3: add rsi, r8
    rsi = t60;

    // 0x181695ee0: add rcx, rsi
    rcx = t61;

    // 0x181695ee8: add rcx, r11
    rcx = v4853;

    // 0x181695eeb: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4437;

    // 0x181695eef: sub r15, rsi
    r15 = t62;

    // 0x181695ef2: mov r8, r10
    r8 = v4707;

    // 0x181695ef5: imul r15, r10
    r15 = v4875;

    // 0x181695ef9: add r15, rsi
    r15 = t63;

    // 0x181695efc: mov r11, qword ptr [rbp - 0x38]
    r11 = v2673;

    // 0x181695f07: xor r14, rbx
    r14 = t64;

    // 0x181695f0a: mov rsi, r14
    rsi = v4921;

    // 0x181695f0d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4046;

    // 0x181695f11: sub rsi, r10
    rsi = t65;

    // 0x181695f14: imul rsi, r8
    rsi = v4932;

    // 0x181695f18: add rsi, r10
    rsi = t66;

    // 0x181695f22: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4241;

    // 0x181695f2d: mov rsi, r11
    rsi = v4897;

    // 0x181695f3a: mov r11, qword ptr [rbp - 0x60]
    r11 = v4381;

    // 0x181695f3e: mov r8, r11
    r8 = v4980;

    // 0x181695f41: imul r8, r10
    r8 = v4978;

    // 0x181695f4c: imul rdx, r11
    rdx = v4988;

    // 0x181695f50: mov r15, r11
    r15 = v4980;

    // 0x181695f60: mov r13, qword ptr [rbp - 0x28]
    r13 = v4486;

    // 0x181695f64: imul r11, r13
    r11 = v5004;

    // 0x181695f72: or r12, r15
    r12 = v5000;

    // 0x181695f78: mov r15, qword ptr [rbp - 0x20]
    r15 = v4452;

    // 0x181695f7c: sub rbx, r15
    rbx = t67;

    // 0x181695f7f: imul r12, rbx
    r12 = v5054;

    // 0x181695f83: sub r14, r15
    r14 = t68;

    // 0x181695f86: add r15, r12
    r15 = t69;

    // 0x181695f89: sub r14, r12
    r14 = t70;

    // 0x181695f8c: sub rbx, r12
    rbx = t71;

    // 0x181695f8f: mov r12, qword ptr [rbp - 0x18]
    r12 = v3922;

    // 0x181695f93: imul r14, r12
    r14 = v5082;

    // 0x181695f97: add r15, r14
    r15 = t72;

    // 0x181695f9a: sub rbx, r14
    rbx = t73;

    // 0x181695f9d: mov r14, qword ptr [rbp - 0x48]
    r14 = v3883;

    // 0x181695fa5: add rbx, r15
    rbx = v5104;

    // 0x181695fdb: add rax, rdi
    rax = v5184;

    // 0x181695fe5: sub rdx, r10
    rdx = v5018;

    // 0x181695ff5: imul rax, r12
    rax = v5225;

    // 0x181696017: add r8, r10
    r8 = v5267;

    // 0x18169601d: add r8, rdx
    r8 = v5283;

    // 0x18169602d: add rax, rcx
    rax = t74;

    // 0x181696030: mov r12, rsi
    r12 = v4976;

    // 0x18169603a: pop rbp
    rbp = v2057;

    // 0x1803b2861: mov rsp, r12
    rsp = v5317;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v4889;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v4944;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v5126;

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
    rax = v4713;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v5361;

    // 0x1801a268a: mov rax, rcx
    rax = v5359;

    // 0x1801a26a1: mov r8, rbx
    r8 = v5527;

    // 0x1801a26a4: imul r8, rdx
    r8 = t75;

    // 0x1801a26a8: mov r13, r8
    r13 = v5537;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t76;

    // 0x1801a26af: mov rcx, r8
    rcx = v5537;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t77;

    // 0x1801a26b6: shr r13, cl
    r13 = t78;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t79;

    // 0x1801a26d0: imul r13, rdx
    r13 = t80;

    // 0x1801a26d4: xor r13, rbx
    r13 = t81;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t82;

    // 0x1801a2706: neg rax
    rax = t83;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t84;

    // 0x1801a2722: neg rax
    rax = t85;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t86;

    // 0x1801a2739: mov rdx, r9
    rdx = v5650;

    // 0x1801a273c: neg rdx
    rdx = t87;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t88;

    // 0x1801a275b: xor rsi, rbx
    rsi = t89;

    // 0x1801a275e: xor rsi, rax
    rsi = t90;

    // 0x1801a2761: imul r10, r13
    r10 = t91;

    // 0x1801a2774: sub rax, r10
    rax = t92;

    // 0x1801a2777: mov r8, rsi
    r8 = v5694;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t93;
    *(uint8_t*)0x7fff001fee4e = t94;
    *(uint8_t*)0x7fff001fee4d = t95;
    *(uint8_t*)0x7fff001fee4c = t96;
    *(uint8_t*)0x7fff001fee4b = t97;
    *(uint8_t*)0x7fff001fee4a = t98;
    *(uint8_t*)0x7fff001fee49 = t99;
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
    *(uint8_t*)0x7fff001fee7f = t100;
    *(uint8_t*)0x7fff001fee7e = t101;
    *(uint8_t*)0x7fff001fee7d = t102;
    *(uint8_t*)0x7fff001fee7c = t103;
    *(uint8_t*)0x7fff001fee7b = t104;
    *(uint8_t*)0x7fff001fee7a = t105;
    *(uint8_t*)0x7fff001fee79 = t106;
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
    *(uint8_t*)0x7fff001fee27 = t107;
    *(uint8_t*)0x7fff001fee26 = t108;
    *(uint8_t*)0x7fff001fee25 = t109;
    *(uint8_t*)0x7fff001fee24 = t110;
    *(uint8_t*)0x7fff001fee23 = t111;
    *(uint8_t*)0x7fff001fee22 = t112;
    *(uint8_t*)0x7fff001fee21 = t113;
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
    *(uint8_t*)0x7fff001feebf = t114;
    *(uint8_t*)0x7fff001feebe = t115;
    *(uint8_t*)0x7fff001feebd = t116;
    *(uint8_t*)0x7fff001feebc = t117;
    *(uint8_t*)0x7fff001feebb = t118;
    *(uint8_t*)0x7fff001feeba = t119;
    *(uint8_t*)0x7fff001feeb9 = t120;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t121;
    *(uint8_t*)0x7fff001feec6 = t122;
    *(uint8_t*)0x7fff001feec5 = t123;
    *(uint8_t*)0x7fff001feec4 = t124;
    *(uint8_t*)0x7fff001feec3 = t125;
    *(uint8_t*)0x7fff001feec2 = t126;
    *(uint8_t*)0x7fff001feec1 = t127;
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
    *(uint8_t*)0x7fff001feee7 = t128;
    *(uint8_t*)0x7fff001feee6 = t129;
    *(uint8_t*)0x7fff001feee5 = t130;
    *(uint8_t*)0x7fff001feee4 = t131;
    *(uint8_t*)0x7fff001feee3 = t132;
    *(uint8_t*)0x7fff001feee2 = t133;
    *(uint8_t*)0x7fff001feee1 = t134;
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
    *(uint8_t*)0x7fff001feeff = t135;
    *(uint8_t*)0x7fff001feefe = t136;
    *(uint8_t*)0x7fff001feefd = t137;
    *(uint8_t*)0x7fff001feefc = t138;
    *(uint8_t*)0x7fff001feefb = t139;
    *(uint8_t*)0x7fff001feefa = t140;
    *(uint8_t*)0x7fff001feef9 = t141;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t142;
    *(uint8_t*)0x7fff001fef0e = t143;
    *(uint8_t*)0x7fff001fef0d = t144;
    *(uint8_t*)0x7fff001fef0c = t145;
    *(uint8_t*)0x7fff001fef0b = t146;
    *(uint8_t*)0x7fff001fef0a = t147;
    *(uint8_t*)0x7fff001fef09 = t148;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t149;
    *(uint8_t*)0x7fff001fef36 = t150;
    *(uint8_t*)0x7fff001fef35 = t151;
    *(uint8_t*)0x7fff001fef34 = t152;
    *(uint8_t*)0x7fff001fef33 = t153;
    *(uint8_t*)0x7fff001fef32 = t154;
    *(uint8_t*)0x7fff001fef31 = t155;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t156;
    *(uint8_t*)0x7fff001fef66 = t157;
    *(uint8_t*)0x7fff001fef65 = t158;
    *(uint8_t*)0x7fff001fef64 = t159;
    *(uint8_t*)0x7fff001fef63 = t160;
    *(uint8_t*)0x7fff001fef62 = t161;
    *(uint8_t*)0x7fff001fef61 = t162;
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
    *(uint8_t*)0x7fff001fef7f = t163;
    *(uint8_t*)0x7fff001fef7e = t164;
    *(uint8_t*)0x7fff001fef7d = t165;
    *(uint8_t*)0x7fff001fef7c = t166;
    *(uint8_t*)0x7fff001fef7b = t167;
    *(uint8_t*)0x7fff001fef7a = t168;
    *(uint8_t*)0x7fff001fef79 = t169;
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
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t170;
    *(uint8_t*)0x7fff001fefbe = t171;
    *(uint8_t*)0x7fff001fefbd = t172;
    *(uint8_t*)0x7fff001fefbc = t173;
    *(uint8_t*)0x7fff001fefbb = t174;
    *(uint8_t*)0x7fff001fefba = t175;
    *(uint8_t*)0x7fff001fefb9 = t176;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x18039dd44: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180021d34: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180021d42: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180021d57: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x181695808: push rbp
    *(uint8_t*)0x7fff001fee37 = t170;
    *(uint8_t*)0x7fff001fee36 = t171;
    *(uint8_t*)0x7fff001fee35 = t172;
    *(uint8_t*)0x7fff001fee34 = t173;
    *(uint8_t*)0x7fff001fee33 = t174;
    *(uint8_t*)0x7fff001fee32 = t175;
    *(uint8_t*)0x7fff001fee31 = t176;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181695818: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x7f;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x18169583b: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x19f4c38dd51e7476;

    // 0x18169586c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xff;
    *(uint8_t*)0x7fff001fedb6 = 0xff;
    *(uint8_t*)0x7fff001fedb5 = 0x80;
    *(uint8_t*)0x7fff001fedb4 = 0x2;
    *(uint8_t*)0x7fff001fedb3 = 0x80;
    *(uint8_t*)0x7fff001fedb2 = 0x12;
    *(uint8_t*)0x7fff001fedb1 = 0x11;
    *(uint64_t*)0x7fff001fedb0 = v2878;

    // 0x18169587c: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x8d;
    *(uint8_t*)0x7fff001fee06 = 0x3f;
    *(uint8_t*)0x7fff001fee05 = 0x33;
    *(uint8_t*)0x7fff001fee04 = 0x8e;
    *(uint8_t*)0x7fff001fee03 = 0xef;
    *(uint8_t*)0x7fff001fee02 = 0xb0;
    *(uint8_t*)0x7fff001fee01 = 0xda;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x181695880: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x262917533de54d7f;

    // 0x181695886: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2921;

    // 0x181695896: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x262917533de54d80;

    // 0x18169589c: mov dword ptr [rbp - 4], eax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint32_t*)0x7fff001fee2c = 0x1;

    // 0x18169590d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3080;

    // 0x181695954: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3167;

    // 0x18169599a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816959a0: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3269;

    // 0x181695a91: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5e5bcb7b55fd917b;

    // 0x181695aa4: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3561;

    // 0x181695aeb: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xee;
    *(uint64_t*)0x7fff001fedf8 = v2673;

    // 0x181695b14: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3286;

    // 0x181695b9a: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x14a6c32c99beb9f6;

    // 0x181695bab: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3883;

    // 0x181695bbc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3922;

    // 0x181695bc3: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3935;

    // 0x181695ca1: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t177;
    *(uint8_t*)0x7fff001fedce = t178;
    *(uint8_t*)0x7fff001fedcd = t179;
    *(uint8_t*)0x7fff001fedcc = t180;
    *(uint8_t*)0x7fff001fedcb = t181;
    *(uint8_t*)0x7fff001fedca = t182;
    *(uint8_t*)0x7fff001fedc9 = t183;
    *(uint64_t*)0x7fff001fedc8 = v4046;

    // 0x181695cd9: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v4241;

    // 0x181695d32: cmp r10, rax
    *(bytes<0>*)<sym> = t184;

    // 0x181695d39: and r8d, esi
    *(bytes<0>*)<sym> = t185;

    // 0x181695d4b: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4381;

    // 0x181695d6f: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x78;
    *(uint8_t*)0x7fff001fee26 = 0x61;
    *(uint8_t*)0x7fff001fee25 = 0xa4;
    *(uint8_t*)0x7fff001fee24 = 0x5f;
    *(uint8_t*)0x7fff001fee23 = 0xea;
    *(uint8_t*)0x7fff001fee22 = 0xfd;
    *(uint8_t*)0x7fff001fee21 = 0x24;
    *(uint64_t*)0x7fff001fee20 = v4424;

    // 0x181695d77: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t186;
    *(uint8_t*)0x7fff001fedde = t187;
    *(uint8_t*)0x7fff001feddd = t188;
    *(uint8_t*)0x7fff001feddc = t189;
    *(uint8_t*)0x7fff001feddb = t190;
    *(uint8_t*)0x7fff001fedda = t191;
    *(uint8_t*)0x7fff001fedd9 = t192;
    *(uint64_t*)0x7fff001fedd8 = v4437;

    // 0x181695d89: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0xb;
    *(uint8_t*)0x7fff001fee16 = 0x9f;
    *(uint8_t*)0x7fff001fee15 = 0x38;
    *(uint8_t*)0x7fff001fee14 = 0x5c;
    *(uint8_t*)0x7fff001fee13 = 0x39;
    *(uint8_t*)0x7fff001fee12 = 0xbe;
    *(uint8_t*)0x7fff001fee11 = 0x6a;
    *(uint64_t*)0x7fff001fee10 = v4452;

    // 0x181695daf: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4486;

    // 0x181695f00: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t193;
    *(uint8_t*)0x7fff001fee46 = t194;
    *(uint8_t*)0x7fff001fee45 = t195;
    *(uint8_t*)0x7fff001fee44 = t196;
    *(uint8_t*)0x7fff001fee43 = t197;
    *(uint8_t*)0x7fff001fee42 = t198;
    *(uint8_t*)0x7fff001fee41 = t199;
    *(uint64_t*)0x7fff001fee40 = v4865;

    // 0x181695f03: mov qword ptr [r11 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t200;
    *(uint8_t*)0x7fff001feebe = t201;
    *(uint8_t*)0x7fff001feebd = t202;
    *(uint8_t*)0x7fff001feebc = t203;
    *(uint8_t*)0x7fff001feebb = t204;
    *(uint8_t*)0x7fff001feeba = t205;
    *(uint8_t*)0x7fff001feeb9 = t206;
    *(uint64_t*)0x7fff001feeb8 = v4889;

    // 0x181695f1b: mov qword ptr [r11 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t207;
    *(uint8_t*)0x7fff001feec6 = t208;
    *(uint8_t*)0x7fff001feec5 = t209;
    *(uint8_t*)0x7fff001feec4 = t210;
    *(uint8_t*)0x7fff001feec3 = t211;
    *(uint8_t*)0x7fff001feec2 = t212;
    *(uint8_t*)0x7fff001feec1 = t213;
    *(uint64_t*)0x7fff001feec0 = v4944;

    // 0x181695f26: mov qword ptr [r11 + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v4963;

    // 0x181695fa8: mov qword ptr [rsi + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
    *(uint64_t*)0x7fff001fef60 = v5126;

    // 0x181695faf: mov qword ptr [rsi + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v4713;

    // 0x181695fde: mov qword ptr [rsi + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5196;

    // 0x1803b2864: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1803b2869;

    // 0x1803b2871: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1803b2876;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t221;
    *(uint8_t*)0x7fff001feff6 = t222;
    *(uint8_t*)0x7fff001feff5 = t223;
    *(uint8_t*)0x7fff001feff4 = t224;
    *(uint8_t*)0x7fff001feff3 = t225;
    *(uint8_t*)0x7fff001feff2 = t226;
    *(uint8_t*)0x7fff001feff1 = t227;
    *(uint64_t*)0x7fff001feff0 = v5367;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t228;
    *(uint8_t*)0x7fff001fefee = t229;
    *(uint8_t*)0x7fff001fefed = t230;
    *(uint8_t*)0x7fff001fefec = t231;
    *(uint8_t*)0x7fff001fefeb = t232;
    *(uint8_t*)0x7fff001fefea = t233;
    *(uint8_t*)0x7fff001fefe9 = t234;
    *(uint64_t*)0x7fff001fefe8 = v5371;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t235;
    *(uint8_t*)0x7fff001fefe6 = t236;
    *(uint8_t*)0x7fff001fefe5 = t237;
    *(uint8_t*)0x7fff001fefe4 = t238;
    *(uint8_t*)0x7fff001fefe3 = t239;
    *(uint8_t*)0x7fff001fefe2 = t240;
    *(uint8_t*)0x7fff001fefe1 = t241;
    *(uint64_t*)0x7fff001fefe0 = v5391;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v5381;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t242;
    *(uint8_t*)0x7fff001fefd6 = t243;
    *(uint8_t*)0x7fff001fefd5 = t244;
    *(uint8_t*)0x7fff001fefd4 = t245;
    *(uint8_t*)0x7fff001fefd3 = t246;
    *(uint8_t*)0x7fff001fefd2 = t247;
    *(uint8_t*)0x7fff001fefd1 = t248;
    *(uint64_t*)0x7fff001fefd0 = v5387;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t249;
    *(uint8_t*)0x7fff001fefce = t250;
    *(uint8_t*)0x7fff001fefcd = t251;
    *(uint8_t*)0x7fff001fefcc = t252;
    *(uint8_t*)0x7fff001fefcb = t253;
    *(uint8_t*)0x7fff001fefca = t254;
    *(uint8_t*)0x7fff001fefc9 = t255;
    *(uint64_t*)0x7fff001fefc8 = v5345;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t256;
    *(uint8_t*)0x7fff001fefc6 = t257;
    *(uint8_t*)0x7fff001fefc5 = t258;
    *(uint8_t*)0x7fff001fefc4 = t259;
    *(uint8_t*)0x7fff001fefc3 = t260;
    *(uint8_t*)0x7fff001fefc2 = t261;
    *(uint8_t*)0x7fff001fefc1 = t262;
    *(uint64_t*)0x7fff001fefc0 = v5401;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t263;
    *(uint8_t*)0x7fff001fefbe = t264;
    *(uint8_t*)0x7fff001fefbd = t265;
    *(uint8_t*)0x7fff001fefbc = t266;
    *(uint8_t*)0x7fff001fefbb = t267;
    *(uint8_t*)0x7fff001fefba = t268;
    *(uint8_t*)0x7fff001fefb9 = t269;
    *(uint64_t*)0x7fff001fefb8 = v5379;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
    *(uint64_t*)0x7fff001fefb0 = v5529;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t277;
    *(uint8_t*)0x7fff001fef5e = t278;
    *(uint8_t*)0x7fff001fef5d = t279;
    *(uint8_t*)0x7fff001fef5c = t280;
    *(uint8_t*)0x7fff001fef5b = t281;
    *(uint8_t*)0x7fff001fef5a = t282;
    *(uint8_t*)0x7fff001fef59 = t283;
    *(uint64_t*)0x7fff001fef58 = v5650;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t284;
    *(uint8_t*)0x7fff001fefa6 = t285;
    *(uint8_t*)0x7fff001fefa5 = t286;
    *(uint8_t*)0x7fff001fefa4 = t287;
    *(uint8_t*)0x7fff001fefa3 = t288;
    *(uint8_t*)0x7fff001fefa2 = t289;
    *(uint8_t*)0x7fff001fefa1 = t290;
    *(uint64_t*)0x7fff001fefa0 = v5701;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0xc3e0cf4d8d6d2684: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t291;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t291;

    // 0xc3e0cf4d8d6d2686: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t292;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t292;

    // 0xc3e0cf4d8d6d2688: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t293;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t293;

    // 0xc3e0cf4d8d6d268a: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t294;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t294;

    // 0xc3e0cf4d8d6d268c: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t295;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t295;

    // 0xc3e0cf4d8d6d268e: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t296;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t296;

    // 0xc3e0cf4d8d6d2690: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t297;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t297;

    // 0xc3e0cf4d8d6d2692: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t298;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t298;

    // 0xc3e0cf4d8d6d2694: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t299;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t299;

    // 0xc3e0cf4d8d6d2696: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t300;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t300;

    // 0xc3e0cf4d8d6d2698: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t301;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t301;

    // 0xc3e0cf4d8d6d269a: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t302;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t302;

    // 0xc3e0cf4d8d6d269c: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t303;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t303;

    // 0xc3e0cf4d8d6d269e: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t304;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t304;

    // 0xc3e0cf4d8d6d26a0: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t305;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t305;

    // 0xc3e0cf4d8d6d26a2: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t306;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t306;

    // 0xc3e0cf4d8d6d26a4: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t307;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t307;

    // 0xc3e0cf4d8d6d26a6: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t308;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t308;

    // 0xc3e0cf4d8d6d26a8: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t309;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t309;

    // 0xc3e0cf4d8d6d26aa: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t310;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t310;

    // 0xc3e0cf4d8d6d26ac: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t311;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t311;

    // 0xc3e0cf4d8d6d26ae: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t312;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t312;

    // 0xc3e0cf4d8d6d26b0: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t313;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t313;

    // 0xc3e0cf4d8d6d26b2: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t314;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t314;

    // 0xc3e0cf4d8d6d26b4: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t315;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t315;

    // 0xc3e0cf4d8d6d26b6: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t316;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t316;

    // 0xc3e0cf4d8d6d26b8: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t317;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t317;

    // 0xc3e0cf4d8d6d26ba: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t318;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t318;

    // 0xc3e0cf4d8d6d26bc: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t319;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t319;

    // 0xc3e0cf4d8d6d26be: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t320;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t320;

    // 0xc3e0cf4d8d6d26c0: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t321;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t321;

    // 0xc3e0cf4d8d6d26c2: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t322;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t322;

    // 0xc3e0cf4d8d6d26c4: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t323;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t323;

    // 0xc3e0cf4d8d6d26c6: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t324;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t324;

    // 0xc3e0cf4d8d6d26c8: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t325;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t325;

    // 0xc3e0cf4d8d6d26ca: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t326;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t326;

    // 0xc3e0cf4d8d6d26cc: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t327;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t327;

    // 0xc3e0cf4d8d6d26ce: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t328;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t328;

    // 0xc3e0cf4d8d6d26d0: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t329;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t329;

    // 0xc3e0cf4d8d6d26d2: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t330;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t330;

    // 0xc3e0cf4d8d6d26d4: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t331;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t331;

    // 0xc3e0cf4d8d6d26d6: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t332;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t332;

    // 0xc3e0cf4d8d6d26d8: add byte ptr [rax], al
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t333;
    *(uint8_t*)0xc3e0cf4d8d6d2684 = t333;
```
