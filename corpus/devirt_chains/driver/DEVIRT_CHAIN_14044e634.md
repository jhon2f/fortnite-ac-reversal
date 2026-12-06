# Devirtualized pseudocode — chain driver_14044e634

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044e634` |
| seed | `0xd7820c10f7c12554` |
| insns_emulated | `4000` |
| expected_insns | `891` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25d96` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 890 |
| raw mem_writes | 7104 |
| stmts after lifting | 7994 |
| constant-only writes before fold | 7299 |
| constant-only writes after fold  | 7299 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 6667 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25d98
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v4589 ^ v4585)
    t3 = (v4591 * v4585)
    t4 = (v4602 >> 0x3c)
    t5 = (v4611 >> 0x20)
    t6 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
    t7 = (v4629 ^ v4627)
    t8 = (v4633 * v4627)
    t9 = (v4644 >> 0x3c)
   t10 = (v4653 >> 0x20)
   t11 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
   t12 = (v4620 ^ v4598)
   t13 = (v4669 * v4585)
   t14 = (v4662 ^ v4640)
   t15 = (v4680 * v4627)
   t16 = (v4676 ^ v4687)
   t17 = (v4698 ^ v4691)
   t18 = (v4709 ^ v4707)
   t19 = (v4711 * v4707)
   t20 = (v4722 >> 0x3c)
   t21 = (v4731 >> 0x20)
   t22 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t23 = (v4740 ^ v4718)
   t24 = (v4747 * v4707)
   t25 = (v4754 ^ v4687)
   t26 = (v4765 ^ v4758)
   t27 = (v4776 ^ v4774)
   t28 = (v4778 * v4774)
   t29 = (v4789 >> 0x3c)
   t30 = (v4798 >> 0x20)
   t31 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t32 = (v4767 | v4700)
   t33 = (v4807 ^ v4785)
   t34 = (v4821 * v4774)
   t35 = (v4828 ^ v4687)
   t36 = (v4839 ^ v4832)
   t37 = (v4841 | v4814)
   t38 = concat(0x0, ((v4893 == 1) ? 0x1 : 0x0))
   t39 = (v4921 ^ v4919)
   t40 = (v4923 * v4919)
   t41 = (v4934 >> 0x3c)
   t42 = (v4943 >> 0x20)
   t43 = (v4945 >> (zext<64>(extract<7:0>(v4936)) & 0x3f))
   t44 = (v4952 ^ v4930)
   t45 = (v4959 * v4919)
   t46 = (v4966 ^ v4687)
   t47 = (v5006 + v4998)
   t48 = (v5020 ^ v5016)
   t49 = (v5022 * v5016)
   t50 = (v5033 >> 0x3c)
   t51 = (v5042 >> 0x20)
   t52 = (v5044 >> (zext<64>(extract<7:0>(v5035)) & 0x3f))
   t53 = (v5051 ^ v5029)
   t54 = (v5070 * v5016)
   t55 = (v5083 ^ v5081)
   t56 = (v5085 * v5081)
   t57 = (v5096 >> 0x3c)
   t58 = (v5105 >> 0x20)
   t59 = (v5107 >> (zext<64>(extract<7:0>(v5098)) & 0x3f))
   t60 = (v5114 ^ v5092)
   t61 = (v5121 * v5081)
   t62 = (v5128 ^ v5077)
   t63 = (v5141 ^ v5139)
   t64 = (v5143 * v5139)
   t65 = (v5154 >> 0x3c)
   t66 = (v5163 >> 0x20)
   t67 = (v5165 >> (zext<64>(extract<7:0>(v5156)) & 0x3f))
   t68 = (v5179 ^ v5132)
   t69 = (v5172 ^ v5150)
   t70 = (v5188 * v5139)
   t71 = (v5195 ^ v5077)
   t72 = (v5206 ^ v5199)
   t73 = (v5208 | v5181)
   t74 = concat(extract<63:8>(v5255), ((v5260 == 1) ? 0x1 : 0x0))
   t75 = concat(extract<63:8>(v5255), 0x0)
   t76 = (v5273 ^ v5271)
   t77 = (v5275 * v5271)
   t78 = (v5286 >> 0x3c)
   t79 = (v5295 >> 0x20)
   t80 = (v5297 >> (zext<64>(extract<7:0>(v5288)) & 0x3f))
   t81 = (v5304 ^ v5282)
   t82 = (v5311 * v5271)
   t83 = (v5318 ^ v5077)
   t84 = concat(0x0, ((v5344 == 1) ? 0x1 : 0x0))
   t85 = (v5358 ^ v5356)
   t86 = (v5360 * v5356)
   t87 = (v5371 >> 0x3c)
   t88 = (v5380 >> 0x20)
   t89 = (v5382 >> (zext<64>(extract<7:0>(v5373)) & 0x3f))
   t90 = (v5389 ^ v5367)
   t91 = (v5418 * v5356)
   t92 = (v5425 ^ v5077)
   t93 = (v5465 + v5457)
   t94 = (v6113 * v6115)
   t95 = (v6321 - v6313)
   t96 = (v6331 + v6323)
   t97 = (v6577 - v6579)
   t98 = (v6441 - v6613)
   t99 = (v6623 + v6631)
  t100 = (v6651 - v6613)
  t101 = (v7421 * v7419)
  t102 = (v7427 >> 0x20)
  t103 = (v7436 >> 0x3c)
  t104 = (v7429 >> (zext<64>(extract<7:0>(v7438)) & 0x3f))
  t105 = (v7445 ^ v7423)
  t106 = (v7454 * v7419)
  t107 = (v7461 ^ v7415)
  t108 = (v7486 * v7465)
  t109 = -(v7488)
  t110 = (v7504 * v7465)
  t111 = (v7510 ^ v7415)
  t112 = (v7512 ^ v7506)
  t113 = (v7526 * v7465)
  t114 = (v7532 - v7528)
  t115 = extract<63:56>(v2048)
  t116 = extract<55:48>(v2048)
  t117 = extract<47:40>(v2048)
  t118 = extract<39:32>(v2048)
  t119 = extract<31:24>(v2048)
  t120 = extract<23:16>(v2048)
  t121 = extract<15:8>(v2048)
  t122 = extract<63:56>(v2050)
  t123 = extract<55:48>(v2050)
  t124 = extract<47:40>(v2050)
  t125 = extract<39:32>(v2050)
  t126 = extract<31:24>(v2050)
  t127 = extract<23:16>(v2050)
  t128 = extract<15:8>(v2050)
  t129 = extract<63:56>(v2054)
  t130 = extract<55:48>(v2054)
  t131 = extract<47:40>(v2054)
  t132 = extract<39:32>(v2054)
  t133 = extract<31:24>(v2054)
  t134 = extract<23:16>(v2054)
  t135 = extract<15:8>(v2054)
  t136 = extract<63:56>(v2058)
  t137 = extract<55:48>(v2058)
  t138 = extract<47:40>(v2058)
  t139 = extract<39:32>(v2058)
  t140 = extract<31:24>(v2058)
  t141 = extract<23:16>(v2058)
  t142 = extract<15:8>(v2058)
  t143 = extract<63:56>(v2056)
  t144 = extract<55:48>(v2056)
  t145 = extract<47:40>(v2056)
  t146 = extract<39:32>(v2056)
  t147 = extract<31:24>(v2056)
  t148 = extract<23:16>(v2056)
  t149 = extract<15:8>(v2056)
  t150 = extract<63:56>(v2051)
  t151 = extract<55:48>(v2051)
  t152 = extract<47:40>(v2051)
  t153 = extract<39:32>(v2051)
  t154 = extract<31:24>(v2051)
  t155 = extract<23:16>(v2051)
  t156 = extract<15:8>(v2051)
  t157 = extract<63:56>(v2053)
  t158 = extract<55:48>(v2053)
  t159 = extract<47:40>(v2053)
  t160 = extract<39:32>(v2053)
  t161 = extract<31:24>(v2053)
  t162 = extract<23:16>(v2053)
  t163 = extract<15:8>(v2053)
  t164 = extract<63:56>(v2055)
  t165 = extract<55:48>(v2055)
  t166 = extract<47:40>(v2055)
  t167 = extract<39:32>(v2055)
  t168 = extract<31:24>(v2055)
  t169 = extract<23:16>(v2055)
  t170 = extract<15:8>(v2055)
  t171 = extract<63:56>(v2057)
  t172 = extract<55:48>(v2057)
  t173 = extract<47:40>(v2057)
  t174 = extract<39:32>(v2057)
  t175 = extract<31:24>(v2057)
  t176 = extract<23:16>(v2057)
  t177 = extract<15:8>(v2057)
  t178 = extract<63:56>(v2403)
  t179 = extract<55:48>(v2403)
  t180 = extract<47:40>(v2403)
  t181 = extract<39:32>(v2403)
  t182 = extract<31:24>(v2403)
  t183 = extract<23:16>(v2403)
  t184 = extract<15:8>(v2403)
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2049)
  t193 = extract<55:48>(v2049)
  t194 = extract<47:40>(v2049)
  t195 = extract<39:32>(v2049)
  t196 = extract<31:24>(v2049)
  t197 = extract<23:16>(v2049)
  t198 = extract<15:8>(v2049)
  t199 = extract<63:56>(v2805)
  t200 = extract<55:48>(v2805)
  t201 = extract<47:40>(v2805)
  t202 = extract<39:32>(v2805)
  t203 = extract<31:24>(v2805)
  t204 = extract<23:16>(v2805)
  t205 = extract<15:8>(v2805)
  t206 = extract<63:56>(v2818)
  t207 = extract<55:48>(v2818)
  t208 = extract<47:40>(v2818)
  t209 = extract<39:32>(v2818)
  t210 = extract<31:24>(v2818)
  t211 = extract<23:16>(v2818)
  t212 = extract<15:8>(v2818)
  t213 = extract<63:56>(v2831)
  t214 = extract<55:48>(v2831)
  t215 = extract<47:40>(v2831)
  t216 = extract<39:32>(v2831)
  t217 = extract<31:24>(v2831)
  t218 = extract<23:16>(v2831)
  t219 = extract<15:8>(v2831)
  t220 = extract<63:56>(v2910)
  t221 = extract<55:48>(v2910)
  t222 = extract<47:40>(v2910)
  t223 = extract<39:32>(v2910)
  t224 = extract<31:24>(v2910)
  t225 = extract<23:16>(v2910)
  t226 = extract<15:8>(v2910)
  t227 = extract<63:56>(v2949)
  t228 = extract<55:48>(v2949)
  t229 = extract<47:40>(v2949)
  t230 = extract<39:32>(v2949)
  t231 = extract<31:24>(v2949)
  t232 = extract<23:16>(v2949)
  t233 = extract<15:8>(v2949)
  t234 = extract<63:56>(v2975)
  t235 = extract<55:48>(v2975)
  t236 = extract<47:40>(v2975)
  t237 = extract<39:32>(v2975)
  t238 = extract<31:24>(v2975)
  t239 = extract<23:16>(v2975)
  t240 = extract<15:8>(v2975)
  t241 = extract<63:56>(v2988)
  t242 = extract<55:48>(v2988)
  t243 = extract<47:40>(v2988)
  t244 = extract<39:32>(v2988)
  t245 = extract<31:24>(v2988)
  t246 = extract<23:16>(v2988)
  t247 = extract<15:8>(v2988)
  t248 = extract<63:56>(v4970)
  t249 = extract<55:48>(v4970)
  t250 = extract<47:40>(v4970)
  t251 = extract<39:32>(v4970)
  t252 = extract<31:24>(v4970)
  t253 = extract<23:16>(v4970)
  t254 = extract<15:8>(v4970)
  t255 = (v5322 - v5329)
  t256 = extract<63:56>(v6681)
  t257 = extract<55:48>(v6681)
  t258 = extract<47:40>(v6681)
  t259 = extract<39:32>(v6681)
  t260 = extract<31:24>(v6681)
  t261 = extract<23:16>(v6681)
  t262 = extract<15:8>(v6681)
  t263 = extract<63:56>(v7293)
  t264 = extract<55:48>(v7293)
  t265 = extract<47:40>(v7293)
  t266 = extract<39:32>(v7293)
  t267 = extract<31:24>(v7293)
  t268 = extract<23:16>(v7293)
  t269 = extract<15:8>(v7293)
  t270 = extract<63:56>(v7301)
  t271 = extract<55:48>(v7301)
  t272 = extract<47:40>(v7301)
  t273 = extract<39:32>(v7301)
  t274 = extract<31:24>(v7301)
  t275 = extract<23:16>(v7301)
  t276 = extract<15:8>(v7301)
  t277 = extract<63:56>(v7333)
  t278 = extract<55:48>(v7333)
  t279 = extract<47:40>(v7333)
  t280 = extract<39:32>(v7333)
  t281 = extract<31:24>(v7333)
  t282 = extract<23:16>(v7333)
  t283 = extract<15:8>(v7333)
  t284 = extract<63:56>(v7331)
  t285 = extract<55:48>(v7331)
  t286 = extract<47:40>(v7331)
  t287 = extract<39:32>(v7331)
  t288 = extract<31:24>(v7331)
  t289 = extract<23:16>(v7331)
  t290 = extract<15:8>(v7331)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401628a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429da259: mov rbp, rsp
    rbp = v2770;

    // 0x1429da263: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1429da26e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1429da277: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1429da283: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1429da28c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1429da2b3: mov r9, rcx
    r9 = v2872;

    // 0x1429da2b6: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1429da2c5: mov rcx, rax
    rcx = v2878;

    // 0x1429da2cb: mov rsi, rcx
    rsi = v2882;

    // 0x1429da2de: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1429da2ee: mov r13, r9
    r13 = v2874;

    // 0x1429da2f4: mov r9, r8
    r9 = v2876;

    // 0x1429da2f7: add rdx, rdi
    rdx = v2929;

    // 0x1429da2fa: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1429da302: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1429da311: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1429da31d: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1429da32c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1429da370: mov r14, rdi
    r14 = v3042;

    // 0x1429da386: mov r15, rdi
    r15 = v3063;

    // 0x1429da396: setb bl
    rbx = t1;

    // 0x1429da39c: mov rsi, rax
    rsi = v3079;

    // 0x1429da3af: or bl, r14b
    rbx = t1;

    // 0x1429da3b5: imul rdi, rsi
    rdi = v3099;

    // 0x1429da3b9: mov r10, r8
    r10 = v2947;

    // 0x1429da3cc: mov rbx, r11
    rbx = v2844;

    // 0x1429da3fd: mov rdx, rax
    rdx = v3079;

    // 0x1429da410: imul rdi, rsi
    rdi = v3201;

    // 0x1429da43f: mov rcx, r10
    rcx = v3120;

    // 0x1429da463: sub rsi, rdx
    rsi = v3320;

    // 0x1429da48b: sub rsi, rdx
    rsi = v3355;

    // 0x1429da48e: sub rsi, rdi
    rsi = v3378;

    // 0x1429da4a1: add r8, rdx
    r8 = v3404;

    // 0x1429da4a4: add r8, rdi
    r8 = v3412;

    // 0x1429da4af: add r8, rcx
    r8 = v3420;

    // 0x1429da4d7: add rdx, rcx
    rdx = v3464;

    // 0x1429da50b: sub rax, rcx
    rax = v3541;

    // 0x1429da51e: add rdx, rcx
    rdx = v3567;

    // 0x1429da521: mov r8, rdx
    r8 = v3575;

    // 0x1429da528: mov r9, qword ptr [rbp - 0x68]
    r9 = v2962;

    // 0x1429da52c: mov rcx, r9
    rcx = v3589;

    // 0x1429da53d: mov rax, rcx
    rax = v3593;

    // 0x1429da543: mov rsi, rax
    rsi = v3604;

    // 0x1429da546: add r8, rdi
    r8 = v3583;

    // 0x1429da571: mov rax, r9
    rax = v3589;

    // 0x1429da584: mov r9, rdx
    r9 = v3684;

    // 0x1429da594: add rax, rsi
    rax = v3609;

    // 0x1429da5bf: mov rdx, rax
    rdx = v3699;

    // 0x1429da5cd: mov r12, rax
    r12 = v3699;

    // 0x1429da60f: mov rdi, rax
    rdi = v3699;

    // 0x1429da690: mov rax, qword ptr [rbp - 0x80]
    rax = v2937;

    // 0x1429da6b1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3140;

    // 0x1429da6bb: mov r15, qword ptr [rbp - 0x38]
    r15 = v3065;

    // 0x1429da6c3: sub rcx, rsi
    rcx = v4136;

    // 0x1429da6d3: add rsi, rax
    rsi = v4099;

    // 0x1429da6e8: add rax, rdi
    rax = v4178;

    // 0x1429da6f9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2962;

    // 0x1429da6fd: mov rdi, rsi
    rdi = v4211;

    // 0x1429da700: xor rdi, rax
    rdi = v4209;

    // 0x1429da707: mov rcx, rdi
    rcx = v4222;

    // 0x1429da70e: mov r11, rdi
    r11 = v4222;

    // 0x1429da722: mov r9, rsi
    r9 = v4211;

    // 0x1429da725: mov r10, rsi
    r10 = v4211;

    // 0x1429da728: xor r9, r8
    r9 = v4251;

    // 0x1429da72f: mov rcx, r9
    rcx = v4264;

    // 0x1429da736: mov rsi, r9
    rsi = v4264;

    // 0x1429da758: mov r8, r10
    r8 = v4255;

    // 0x1429da75b: xor r8, rdi
    r8 = v4315;

    // 0x1429da762: mov rcx, r8
    rcx = v4326;

    // 0x1429da769: mov rax, r8
    rax = v4326;

    // 0x1429da787: mov r8, r10
    r8 = v4255;

    // 0x1429da78a: xor r8, rdi
    r8 = v4373;

    // 0x1429da791: mov rcx, r8
    rcx = v4384;

    // 0x1429da798: mov r9, r8
    r9 = v4384;

    // 0x1429da7ed: mov r9, r10
    r9 = v4255;

    // 0x1429da7f0: xor r9, r8
    r9 = v4493;

    // 0x1429da7f7: mov rcx, r9
    rcx = v4504;

    // 0x1429da7fe: mov r10, r9
    r10 = v4504;

    // 0x1429da829: mov r14, rcx
    r14 = v4565;

    // 0x1429da83a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2831;

    // 0x1429da83e: mov r9, rsi
    r9 = v4587;

    // 0x1429da841: xor r9, rdi
    r9 = t2;

    // 0x1429da844: imul r9, rdi
    r9 = t3;

    // 0x1429da848: mov rcx, r9
    rcx = v4598;

    // 0x1429da84b: shr rcx, 0x3c
    rcx = t4;

    // 0x1429da84f: mov r8, r9
    r8 = v4598;

    // 0x1429da852: shr r8, 0x20
    r8 = t5;

    // 0x1429da856: shr r8, cl
    r8 = t6;

    // 0x1429da863: mov r11, rsi
    r11 = v4587;

    // 0x1429da866: mov rbx, rsi
    rbx = v4587;

    // 0x1429da869: xor r11, r10
    r11 = t7;

    // 0x1429da86c: imul r11, r10
    r11 = t8;

    // 0x1429da870: mov rcx, r11
    rcx = v4640;

    // 0x1429da873: shr rcx, 0x3c
    rcx = t9;

    // 0x1429da877: mov rsi, r11
    rsi = v4640;

    // 0x1429da87a: shr rsi, 0x20
    rsi = t10;

    // 0x1429da87e: shr rsi, cl
    rsi = t11;

    // 0x1429da881: xor r8, r9
    r8 = t12;

    // 0x1429da884: imul r8, rdi
    r8 = t13;

    // 0x1429da888: xor rsi, r11
    rsi = t14;

    // 0x1429da88b: imul rsi, r10
    rsi = t15;

    // 0x1429da88f: xor r8, rsi
    r8 = t16;

    // 0x1429da89c: xor rdi, r8
    rdi = t17;

    // 0x1429da8a9: mov r9, rbx
    r9 = v4631;

    // 0x1429da8ac: xor r9, r8
    r9 = t18;

    // 0x1429da8af: imul r9, r8
    r9 = t19;

    // 0x1429da8b3: mov rcx, r9
    rcx = v4718;

    // 0x1429da8b6: shr rcx, 0x3c
    rcx = t20;

    // 0x1429da8ba: mov r10, r9
    r10 = v4718;

    // 0x1429da8bd: shr r10, 0x20
    r10 = t21;

    // 0x1429da8c1: shr r10, cl
    r10 = t22;

    // 0x1429da8c4: xor r10, r9
    r10 = t23;

    // 0x1429da8c7: imul r10, r8
    r10 = t24;

    // 0x1429da8cb: xor r10, rsi
    r10 = t25;

    // 0x1429da8d8: xor r8, r10
    r8 = t26;

    // 0x1429da8e5: mov r10, rbx
    r10 = v4631;

    // 0x1429da8e8: xor r10, r9
    r10 = t27;

    // 0x1429da8eb: imul r10, r9
    r10 = t28;

    // 0x1429da8ef: mov rcx, r10
    rcx = v4785;

    // 0x1429da8f2: shr rcx, 0x3c
    rcx = t29;

    // 0x1429da8f6: mov r11, r10
    r11 = v4785;

    // 0x1429da8f9: shr r11, 0x20
    r11 = t30;

    // 0x1429da8fd: shr r11, cl
    r11 = t31;

    // 0x1429da900: or r8, rdi
    r8 = t32;

    // 0x1429da903: xor r11, r10
    r11 = t33;

    // 0x1429da906: imul r11, r9
    r11 = t34;

    // 0x1429da90a: xor r11, rsi
    r11 = t35;

    // 0x1429da917: xor rcx, r11
    rcx = t36;

    // 0x1429da920: mov r9, qword ptr [rbp - 0x28]
    r9 = v2927;

    // 0x1429da935: sub r11, rax
    r11 = v4874;

    // 0x1429da93c: or rcx, r8
    rcx = t37;

    // 0x1429da944: sete cl
    rcx = t38;

    // 0x1429da94a: mov r9, rcx
    r9 = v4899;

    // 0x1429da95b: mov r8, rbx
    r8 = v4631;

    // 0x1429da95e: xor r8, rdi
    r8 = t39;

    // 0x1429da961: imul r8, rdi
    r8 = t40;

    // 0x1429da965: mov rcx, r8
    rcx = v4930;

    // 0x1429da968: shr rcx, 0x3c
    rcx = t41;

    // 0x1429da96c: mov r10, r8
    r10 = v4930;

    // 0x1429da96f: shr r10, 0x20
    r10 = t42;

    // 0x1429da973: shr r10, cl
    r10 = t43;

    // 0x1429da976: xor r10, r8
    r10 = t44;

    // 0x1429da979: imul r10, rdi
    r10 = t45;

    // 0x1429da97d: xor r10, rsi
    r10 = t46;

    // 0x1429da987: add r11, rax
    r11 = v4848;

    // 0x1429da98a: mov rcx, r10
    rcx = v4970;

    // 0x1429da98d: sub rcx, r11
    rcx = v4996;

    // 0x1429da99a: add r13, rcx
    r13 = t47;

    // 0x1429da9a7: mov r12, qword ptr [rbp - 0x48]
    r12 = v2910;

    // 0x1429da9ab: mov r8, r12
    r8 = v5018;

    // 0x1429da9ae: xor r8, rdi
    r8 = t48;

    // 0x1429da9b1: imul r8, rdi
    r8 = t49;

    // 0x1429da9b5: mov rcx, r8
    rcx = v5029;

    // 0x1429da9b8: shr rcx, 0x3c
    rcx = t50;

    // 0x1429da9bc: mov rsi, r8
    rsi = v5029;

    // 0x1429da9bf: shr rsi, 0x20
    rsi = t51;

    // 0x1429da9c3: shr rsi, cl
    rsi = t52;

    // 0x1429da9ca: add r13, r11
    r13 = v4988;

    // 0x1429da9cd: xor rsi, r8
    rsi = t53;

    // 0x1429da9d0: imul rsi, rdi
    rsi = t54;

    // 0x1429da9de: mov r9, r12
    r9 = v5018;

    // 0x1429da9e1: xor r9, r8
    r9 = t55;

    // 0x1429da9e4: imul r9, r8
    r9 = t56;

    // 0x1429da9e8: mov rcx, r9
    rcx = v5092;

    // 0x1429da9eb: shr rcx, 0x3c
    rcx = t57;

    // 0x1429da9ef: mov rdi, r9
    rdi = v5092;

    // 0x1429da9f2: shr rdi, 0x20
    rdi = t58;

    // 0x1429da9f6: shr rdi, cl
    rdi = t59;

    // 0x1429da9f9: xor rdi, r9
    rdi = t60;

    // 0x1429da9fc: imul rdi, r8
    rdi = t61;

    // 0x1429daa00: xor rdi, rsi
    rdi = t62;

    // 0x1429daa0d: mov r9, r12
    r9 = v5018;

    // 0x1429daa10: xor r9, r8
    r9 = t63;

    // 0x1429daa13: imul r9, r8
    r9 = t64;

    // 0x1429daa17: mov rcx, r9
    rcx = v5150;

    // 0x1429daa1a: shr rcx, 0x3c
    rcx = t65;

    // 0x1429daa1e: mov r10, r9
    r10 = v5150;

    // 0x1429daa21: shr r10, 0x20
    r10 = t66;

    // 0x1429daa25: shr r10, cl
    r10 = t67;

    // 0x1429daa32: xor rcx, rdi
    rcx = t68;

    // 0x1429daa35: xor r10, r9
    r10 = t69;

    // 0x1429daa38: imul r10, r8
    r10 = t70;

    // 0x1429daa3c: xor r10, rsi
    r10 = t71;

    // 0x1429daa49: xor rdi, r10
    rdi = t72;

    // 0x1429daa4c: mov r8, r15
    r8 = v4144;

    // 0x1429daa5e: sub rax, r13
    rax = v5226;

    // 0x1429daa70: mov r14, rax
    r14 = v5249;

    // 0x1429daa73: or rdi, rcx
    rdi = t73;

    // 0x1429daa76: sete dil
    rdi = t74;

    // 0x1429daa7a: and dil, r8b
    rdi = t75;

    // 0x1429daa87: mov r9, r12
    r9 = v5018;

    // 0x1429daa8a: xor r9, r8
    r9 = t76;

    // 0x1429daa8d: imul r9, r8
    r9 = t77;

    // 0x1429daa91: mov rcx, r9
    rcx = v5282;

    // 0x1429daa94: shr rcx, 0x3c
    rcx = t78;

    // 0x1429daa98: mov r11, r9
    r11 = v5282;

    // 0x1429daa9b: shr r11, 0x20
    r11 = t79;

    // 0x1429daa9f: shr r11, cl
    r11 = t80;

    // 0x1429daaa2: xor r11, r9
    r11 = t81;

    // 0x1429daaa5: imul r11, r8
    r11 = t82;

    // 0x1429daaa9: xor r11, rsi
    r11 = t83;

    // 0x1429daac6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3443;

    // 0x1429daace: sete r9b
    r9 = t84;

    // 0x1429daad2: mov rbx, r9
    rbx = v5352;

    // 0x1429daadf: mov r10, r12
    r10 = v5018;

    // 0x1429daae2: xor r10, r8
    r10 = t85;

    // 0x1429daae5: imul r10, r8
    r10 = t86;

    // 0x1429daae9: mov rcx, r10
    rcx = v5367;

    // 0x1429daaec: shr rcx, 0x3c
    rcx = t87;

    // 0x1429daaf0: mov r9, r10
    r9 = v5367;

    // 0x1429daaf3: shr r9, 0x20
    r9 = t88;

    // 0x1429daaf7: shr r9, cl
    r9 = t89;

    // 0x1429dab00: mov rax, rbx
    rax = v5398;

    // 0x1429dab07: xor r9, r10
    r9 = t90;

    // 0x1429dab0a: imul r9, r8
    r9 = t91;

    // 0x1429dab0e: xor r9, rsi
    r9 = t92;

    // 0x1429dab11: sub r9, r13
    r9 = v5429;

    // 0x1429dab14: mov r12, r14
    r12 = v5253;

    // 0x1429dab1b: sub r9, r14
    r9 = v5436;

    // 0x1429dab28: add rsi, r9
    rsi = t93;

    // 0x1429dab35: mov r10, r11
    r10 = v5350;

    // 0x1429dab38: mov r8, r11
    r8 = v5350;

    // 0x1429dab3b: xor r8, rdi
    r8 = v5475;

    // 0x1429dab42: mov rcx, r8
    rcx = v5488;

    // 0x1429dab49: mov r9, r8
    r9 = v5488;

    // 0x1429dab5d: mov rbx, r10
    rbx = v5477;

    // 0x1429dab60: xor rbx, r11
    rbx = v5517;

    // 0x1429dab67: mov rcx, rbx
    rcx = v5528;

    // 0x1429dab6e: mov r14, rbx
    r14 = v5528;

    // 0x1429daba0: mov r11, r10
    r11 = v5477;

    // 0x1429daba3: mov r15, r10
    r15 = v5477;

    // 0x1429daba6: xor r11, r8
    r11 = v5595;

    // 0x1429dabad: mov rcx, r11
    rcx = v5608;

    // 0x1429dabb4: mov rbx, r11
    rbx = v5608;

    // 0x1429dabdc: mov r10, qword ptr [rbp - 8]
    r10 = v3044;

    // 0x1429dabe7: add r11, r13
    r11 = v5062;

    // 0x1429dabf4: sub rbx, r11
    rbx = v5689;

    // 0x1429dac14: mov r14, r15
    r14 = v5599;

    // 0x1429dac17: mov rax, r15
    rax = v5599;

    // 0x1429dac1e: xor r14, r8
    r14 = v5725;

    // 0x1429dac25: mov rcx, r14
    rcx = v5749;

    // 0x1429dac2c: mov r12, r14
    r12 = v5749;

    // 0x1429dac40: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3611;

    // 0x1429dac44: mov r15, qword ptr [rbp - 0x40]
    r15 = v4190;

    // 0x1429dac74: mov rdi, rdx
    rdi = v5836;

    // 0x1429dac85: xor rax, rdx
    rax = v5856;

    // 0x1429dac8c: mov rcx, rax
    rcx = v5865;

    // 0x1429dac93: mov r14, rax
    r14 = v5865;

    // 0x1429daca7: mov rcx, r14
    rcx = v5905;

    // 0x1429dacaa: sub rcx, r13
    rcx = v5912;

    // 0x1429dacad: sub rcx, qword ptr [rbp - 0x30]
    rcx = v5914;

    // 0x1429dacb1: sub rcx, rsi
    rcx = v5922;

    // 0x1429dacb4: sub rcx, rbx
    rcx = v5930;

    // 0x1429dacc4: add r11, qword ptr [rbp - 0x90]
    r11 = v2792;

    // 0x1429daccb: add r11, rbx
    r11 = v5956;

    // 0x1429dacdf: add rcx, rax
    rcx = v5974;

    // 0x1429dacf0: mov rax, qword ptr [rbp - 0x10]
    rax = v3140;

    // 0x1429dad3f: mov rax, qword ptr [rbp - 0x88]
    rax = v3003;

    // 0x1429dad53: mov r12, qword ptr [rbp - 0x58]
    r12 = v2805;

    // 0x1429dad57: imul r8, r12
    r8 = t94;

    // 0x1429dad5b: sub r12, rax
    r12 = v6115;

    // 0x1429dad5e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4565;

    // 0x1429dad62: mov rcx, rdx
    rcx = v6129;

    // 0x1429dad65: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4856;

    // 0x1429dad69: or rcx, rsi
    rcx = v6133;

    // 0x1429dad74: add r12, rax
    r12 = v6106;

    // 0x1429dad8f: add rax, rcx
    rax = v6171;

    // 0x1429dad9a: sub rcx, rax
    rcx = v6167;

    // 0x1429dada7: add rax, rcx
    rax = v6204;

    // 0x1429dadaa: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4899;

    // 0x1429dadb6: sub rcx, rax
    rcx = v6196;

    // 0x1429dadc3: add r9, rcx
    r9 = v6239;

    // 0x1429dadc6: mov rax, qword ptr [rbp - 0xb8]
    rax = v5236;

    // 0x1429dadd8: sub rcx, r9
    rcx = v6231;

    // 0x1429dade5: add r13, rcx
    r13 = v6274;

    // 0x1429dade8: mov r11, qword ptr [rbp - 0x38]
    r11 = v5398;

    // 0x1429dadf0: or r11, rax
    r11 = v6249;

    // 0x1429dadfd: mov rax, qword ptr [rbp - 0x50]
    rax = v4449;

    // 0x1429dae08: add r9, rax
    r9 = v6299;

    // 0x1429dae0b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4970;

    // 0x1429dae12: sub rax, r9
    rax = t95;

    // 0x1429dae1f: add r10, rax
    r10 = t96;

    // 0x1429dae26: add r10, r9
    r10 = v6313;

    // 0x1429dae39: sub rcx, r13
    rcx = v6266;

    // 0x1429dae46: add rbx, rcx
    rbx = v6379;

    // 0x1429dae49: mov rax, qword ptr [rbp - 0x48]
    rax = v5699;

    // 0x1429dae51: sub rcx, rbx
    rcx = v6371;

    // 0x1429dae5e: add rdx, rcx
    rdx = v6403;

    // 0x1429dae61: mov r14, qword ptr [rbp - 0x40]
    r14 = v5836;

    // 0x1429dae71: or r14, rax
    r14 = v6389;

    // 0x1429dae74: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3120;

    // 0x1429dae7b: mov rax, rsi
    rax = v6441;

    // 0x1429dae7e: sub rax, r12
    rax = v6443;

    // 0x1429dae85: sub r8, r12
    r8 = v6117;

    // 0x1429dae88: mov r9, rdi
    r9 = v6214;

    // 0x1429dae8f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5599;

    // 0x1429dae93: sub rcx, r12
    rcx = v6475;

    // 0x1429dae96: sub rcx, r8
    rcx = v6477;

    // 0x1429dae9d: sub rax, r8
    rax = v6453;

    // 0x1429daea0: sub rax, rcx
    rax = v6497;

    // 0x1429daeb0: add r8, r12
    r8 = v6157;

    // 0x1429daeb3: add r8, rcx
    r8 = v6493;

    // 0x1429daeba: add r8, rdx
    r8 = v6539;

    // 0x1429daebd: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1429daec4: mov rax, qword ptr [rbp - 0x18]
    rax = v5986;

    // 0x1429daed1: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2818;

    // 0x1429daed8: mov rax, qword ptr [rbp - 0xe0]
    rax = v2975;

    // 0x1429daedf: sub rdx, rax
    rdx = t97;

    // 0x1429daee2: mov rdi, qword ptr [rbp - 8]
    rdi = v6135;

    // 0x1429daee6: or rdi, r9
    rdi = v6469;

    // 0x1429daef1: add rdx, rax
    rdx = v6579;

    // 0x1429daf05: sub rsi, rdx
    rsi = t98;

    // 0x1429daf08: add rax, rsi
    rax = t99;

    // 0x1429daf0f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x1429daf13: sub rcx, rdx
    rcx = t100;

    // 0x1429daf16: sub rcx, rax
    rcx = v6653;

    // 0x1429daf19: add rax, rdx
    rax = v6613;

    // 0x1429daf20: add rax, rcx
    rax = v6669;

    // 0x1429daf28: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3003;

    // 0x1429daf2f: mov rax, rsi
    rax = v6700;

    // 0x1429daf43: mov rcx, rsi
    rcx = v6700;

    // 0x1429daf57: or rcx, rax
    rcx = v6749;

    // 0x1429daf5a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2949;

    // 0x1429daf61: sub rsi, rcx
    rsi = v6763;

    // 0x1429daf64: mov rax, rsi
    rax = v6765;

    // 0x1429daf6b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6049;

    // 0x1429daf72: sub rdi, rcx
    rdi = v6779;

    // 0x1429daf75: mov rdx, rcx
    rdx = v6756;

    // 0x1429daf78: sub rdi, rax
    rdi = v6781;

    // 0x1429daf88: add rdx, rax
    rdx = v6775;

    // 0x1429daf8b: sub rsi, rax
    rsi = v6765;

    // 0x1429daf92: add rdx, rcx
    rdx = v6825;

    // 0x1429daf95: sub rsi, rcx
    rsi = v6817;

    // 0x1429daf9c: add rsi, rdx
    rsi = v6829;

    // 0x1429dafb1: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4565;

    // 0x1429dafc3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2962;

    // 0x1429dafcb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6069;

    // 0x1429dafe6: add r9, rdi
    r9 = v6884;

    // 0x1429dafec: add rcx, r8
    rcx = v6916;

    // 0x1429daff4: add rdi, rcx
    rdi = v6932;

    // 0x1429daff7: sub rdx, rdi
    rdx = v6896;

    // 0x1429daffa: mov rax, rdx
    rax = v6944;

    // 0x1429db002: sub r8, rcx
    r8 = v6916;

    // 0x1429db005: sub r8, rax
    r8 = v6958;

    // 0x1429db00f: add rcx, r9
    rcx = v6908;

    // 0x1429db012: sub rdx, rax
    rdx = v6944;

    // 0x1429db015: add rcx, rax
    rcx = v6982;

    // 0x1429db01c: sub rdx, r8
    rdx = v6990;

    // 0x1429db01f: add rcx, r8
    rcx = v6998;

    // 0x1429db033: add rax, rdx
    rax = v7028;

    // 0x1429db03e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2988;

    // 0x1429db045: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5599;

    // 0x1429db049: sub rcx, rdx
    rcx = v7059;

    // 0x1429db051: mov rax, qword ptr [rbp - 0x60]
    rax = v2831;

    // 0x1429db055: sub rax, rdx
    rax = v7075;

    // 0x1429db058: sub rax, rcx
    rax = v7077;

    // 0x1429db05f: add rax, rcx
    rax = v7071;

    // 0x1429db062: add rdx, rax
    rdx = v7097;

    // 0x1429db06c: add rax, rdx
    rax = v7105;

    // 0x1429db08b: add rax, r15
    rax = v7154;

    // 0x1429db096: add rsi, qword ptr [rbp - 0x80]
    rsi = v2937;

    // 0x1429db09a: add rsi, qword ptr [rbp - 0x10]
    rsi = v7181;

    // 0x1429db09e: add rsi, qword ptr [rbp - 0x58]
    rsi = v7189;

    // 0x1429db0a2: add rsi, qword ptr [rbp - 0x98]
    rsi = v7197;

    // 0x1429db0a9: add rsi, r13
    rsi = v7205;

    // 0x1429db0ac: add rsi, rbx
    rsi = v7213;

    // 0x1429db0af: add rsi, qword ptr [rbp - 0x50]
    rsi = v7221;

    // 0x1429db0cb: pop rbp
    rbp = v2057;

    // 0x1404345a4: mov rsp, r12
    rsp = v6551;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6543;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6681;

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
    r9 = v6849;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7040;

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
    rdx = v7125;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7287;

    // 0x14014ff7b: mov rax, rcx
    rax = v7281;

    // 0x14014ff88: mov r10, rsi
    r10 = v7415;

    // 0x14014ff8b: imul r10, r8
    r10 = t101;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7423;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t102;

    // 0x14014ff96: mov rcx, r10
    rcx = v7423;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t103;

    // 0x14014ff9d: shr rbx, cl
    rbx = t104;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7337;

    // 0x14014ffa3: xor rbx, r10
    rbx = t105;

    // 0x14014ffa6: imul rbx, r8
    rbx = t106;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t107;

    // 0x14014ffb1: or rax, r9
    rax = v7311;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t108;

    // 0x14014ffc9: neg rcx
    rcx = t109;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t110;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t111;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t112;

    // 0x14014fff8: imul rdx, rbx
    rdx = t113;

    // 0x140150003: sub r9, rdx
    r9 = t114;

    // 0x140150006: mov rdx, rax
    rdx = v7479;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t115;
    *(uint8_t*)0x7fff001fee4e = t116;
    *(uint8_t*)0x7fff001fee4d = t117;
    *(uint8_t*)0x7fff001fee4c = t118;
    *(uint8_t*)0x7fff001fee4b = t119;
    *(uint8_t*)0x7fff001fee4a = t120;
    *(uint8_t*)0x7fff001fee49 = t121;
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
    *(uint8_t*)0x7fff001fee77 = t122;
    *(uint8_t*)0x7fff001fee76 = t123;
    *(uint8_t*)0x7fff001fee75 = t124;
    *(uint8_t*)0x7fff001fee74 = t125;
    *(uint8_t*)0x7fff001fee73 = t126;
    *(uint8_t*)0x7fff001fee72 = t127;
    *(uint8_t*)0x7fff001fee71 = t128;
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
    *(uint8_t*)0x7fff001fee97 = t129;
    *(uint8_t*)0x7fff001fee96 = t130;
    *(uint8_t*)0x7fff001fee95 = t131;
    *(uint8_t*)0x7fff001fee94 = t132;
    *(uint8_t*)0x7fff001fee93 = t133;
    *(uint8_t*)0x7fff001fee92 = t134;
    *(uint8_t*)0x7fff001fee91 = t135;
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
    *(uint8_t*)0x7fff001feecf = t136;
    *(uint8_t*)0x7fff001feece = t137;
    *(uint8_t*)0x7fff001feecd = t138;
    *(uint8_t*)0x7fff001feecc = t139;
    *(uint8_t*)0x7fff001feecb = t140;
    *(uint8_t*)0x7fff001feeca = t141;
    *(uint8_t*)0x7fff001feec9 = t142;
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
    *(uint8_t*)0x7fff001fee27 = t143;
    *(uint8_t*)0x7fff001fee26 = t144;
    *(uint8_t*)0x7fff001fee25 = t145;
    *(uint8_t*)0x7fff001fee24 = t146;
    *(uint8_t*)0x7fff001fee23 = t147;
    *(uint8_t*)0x7fff001fee22 = t148;
    *(uint8_t*)0x7fff001fee21 = t149;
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
    *(uint8_t*)0x7fff001fef2f = t150;
    *(uint8_t*)0x7fff001fef2e = t151;
    *(uint8_t*)0x7fff001fef2d = t152;
    *(uint8_t*)0x7fff001fef2c = t153;
    *(uint8_t*)0x7fff001fef2b = t154;
    *(uint8_t*)0x7fff001fef2a = t155;
    *(uint8_t*)0x7fff001fef29 = t156;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t157;
    *(uint8_t*)0x7fff001fef3e = t158;
    *(uint8_t*)0x7fff001fef3d = t159;
    *(uint8_t*)0x7fff001fef3c = t160;
    *(uint8_t*)0x7fff001fef3b = t161;
    *(uint8_t*)0x7fff001fef3a = t162;
    *(uint8_t*)0x7fff001fef39 = t163;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t164;
    *(uint8_t*)0x7fff001fef46 = t165;
    *(uint8_t*)0x7fff001fef45 = t166;
    *(uint8_t*)0x7fff001fef44 = t167;
    *(uint8_t*)0x7fff001fef43 = t168;
    *(uint8_t*)0x7fff001fef42 = t169;
    *(uint8_t*)0x7fff001fef41 = t170;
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
    *(uint8_t*)0x7fff001fef67 = t171;
    *(uint8_t*)0x7fff001fef66 = t172;
    *(uint8_t*)0x7fff001fef65 = t173;
    *(uint8_t*)0x7fff001fef64 = t174;
    *(uint8_t*)0x7fff001fef63 = t175;
    *(uint8_t*)0x7fff001fef62 = t176;
    *(uint8_t*)0x7fff001fef61 = t177;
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
    *(uint8_t*)0x7fff001fef97 = t178;
    *(uint8_t*)0x7fff001fef96 = t179;
    *(uint8_t*)0x7fff001fef95 = t180;
    *(uint8_t*)0x7fff001fef94 = t181;
    *(uint8_t*)0x7fff001fef93 = t182;
    *(uint8_t*)0x7fff001fef92 = t183;
    *(uint8_t*)0x7fff001fef91 = t184;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t185;
    *(uint8_t*)0x7fff001fef9e = t186;
    *(uint8_t*)0x7fff001fef9d = t187;
    *(uint8_t*)0x7fff001fef9c = t188;
    *(uint8_t*)0x7fff001fef9b = t189;
    *(uint8_t*)0x7fff001fef9a = t190;
    *(uint8_t*)0x7fff001fef99 = t191;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t192;
    *(uint8_t*)0x7fff001fefb6 = t193;
    *(uint8_t*)0x7fff001fefb5 = t194;
    *(uint8_t*)0x7fff001fefb4 = t195;
    *(uint8_t*)0x7fff001fefb3 = t196;
    *(uint8_t*)0x7fff001fefb2 = t197;
    *(uint8_t*)0x7fff001fefb1 = t198;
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

    // 0x14044e64b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401628ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401628cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429da258: push rbp
    *(uint8_t*)0x7fff001fee37 = t171;
    *(uint8_t*)0x7fff001fee36 = t172;
    *(uint8_t*)0x7fff001fee35 = t173;
    *(uint8_t*)0x7fff001fee34 = t174;
    *(uint8_t*)0x7fff001fee33 = t175;
    *(uint8_t*)0x7fff001fee32 = t176;
    *(uint8_t*)0x7fff001fee31 = t177;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429da267: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x74;
    *(uint8_t*)0x7fff001feda6 = 0x95;
    *(uint8_t*)0x7fff001feda5 = 0x1;
    *(uint8_t*)0x7fff001feda4 = 0x7e;
    *(uint8_t*)0x7fff001feda3 = 0xd7;
    *(uint8_t*)0x7fff001feda2 = 0xc5;
    *(uint8_t*)0x7fff001feda1 = 0x1e;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1429da273: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t199;
    *(uint8_t*)0x7fff001fedde = t200;
    *(uint8_t*)0x7fff001feddd = t201;
    *(uint8_t*)0x7fff001feddc = t202;
    *(uint8_t*)0x7fff001feddb = t203;
    *(uint8_t*)0x7fff001fedda = t204;
    *(uint8_t*)0x7fff001fedd9 = t205;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1429da27c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t206;
    *(uint8_t*)0x7fff001fed46 = t207;
    *(uint8_t*)0x7fff001fed45 = t208;
    *(uint8_t*)0x7fff001fed44 = t209;
    *(uint8_t*)0x7fff001fed43 = t210;
    *(uint8_t*)0x7fff001fed42 = t211;
    *(uint8_t*)0x7fff001fed41 = t212;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x1429da288: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t213;
    *(uint8_t*)0x7fff001fedd6 = t214;
    *(uint8_t*)0x7fff001fedd5 = t215;
    *(uint8_t*)0x7fff001fedd4 = t216;
    *(uint8_t*)0x7fff001fedd3 = t217;
    *(uint8_t*)0x7fff001fedd2 = t218;
    *(uint8_t*)0x7fff001fedd1 = t219;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1429da2ad: cmp r11, rax
    *(bytes<0>*)<sym> = 0xe8bdc23418da9c24;

    // 0x1429da2e6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t220;
    *(uint8_t*)0x7fff001fedee = t221;
    *(uint8_t*)0x7fff001feded = t222;
    *(uint8_t*)0x7fff001fedec = t223;
    *(uint8_t*)0x7fff001fedeb = t224;
    *(uint8_t*)0x7fff001fedea = t225;
    *(uint8_t*)0x7fff001fede9 = t226;
    *(uint64_t*)0x7fff001fede8 = v2910;

    // 0x1429da30a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t227;
    *(uint8_t*)0x7fff001fed4e = t228;
    *(uint8_t*)0x7fff001fed4d = t229;
    *(uint8_t*)0x7fff001fed4c = t230;
    *(uint8_t*)0x7fff001fed4b = t231;
    *(uint8_t*)0x7fff001fed4a = t232;
    *(uint8_t*)0x7fff001fed49 = t233;
    *(uint64_t*)0x7fff001fed48 = v2949;

    // 0x1429da319: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2962;

    // 0x1429da325: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t234;
    *(uint8_t*)0x7fff001fed56 = t235;
    *(uint8_t*)0x7fff001fed55 = t236;
    *(uint8_t*)0x7fff001fed54 = t237;
    *(uint8_t*)0x7fff001fed53 = t238;
    *(uint8_t*)0x7fff001fed52 = t239;
    *(uint8_t*)0x7fff001fed51 = t240;
    *(uint64_t*)0x7fff001fed50 = v2975;

    // 0x1429da334: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t241;
    *(uint8_t*)0x7fff001fed3e = t242;
    *(uint8_t*)0x7fff001fed3d = t243;
    *(uint8_t*)0x7fff001fed3c = t244;
    *(uint8_t*)0x7fff001fed3b = t245;
    *(uint8_t*)0x7fff001fed3a = t246;
    *(uint8_t*)0x7fff001fed39 = t247;
    *(uint64_t*)0x7fff001fed38 = v2988;

    // 0x1429da349: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3003;

    // 0x1429da369: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x3b8c3a438add9c7a;

    // 0x1429da37f: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x81066eb41a0951dc;

    // 0x1429da393: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x81066eb41a0951db;

    // 0x1429da3ec: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fed37 = 0xbf;
    *(uint8_t*)0x7fff001fed36 = 0x71;
    *(uint8_t*)0x7fff001fed35 = 0x66;
    *(uint8_t*)0x7fff001fed34 = 0xa3;
    *(uint64_t*)0x7fff001fed30 = v3159;

    // 0x1429da43b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x1429da442: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v3120;

    // 0x1429da449: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2937;

    // 0x1429da483: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3065;

    // 0x1429da4a7: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3044;

    // 0x1429da4b2: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3443;

    // 0x1429da549: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3611;

    // 0x1429da552: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3140;

    // 0x1429da5c6: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1429da5dd: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da5e5: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da628: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da62e: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da643: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da64f: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da65f: mov dword ptr [rdi + r11], r14d
    *(uint8_t*)0x7fff001fed33 = 0xf3;
    *(uint8_t*)0x7fff001fed32 = 0x5;
    *(uint8_t*)0x7fff001fed31 = 0x1d;
    *(uint32_t*)0x7fff001fed30 = 0xf3051dec;

    // 0x1429da689: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xdc;
    *(uint8_t*)0x7fff001fed6e = 0xb2;
    *(uint8_t*)0x7fff001fed6d = 0xe7;
    *(uint8_t*)0x7fff001fed6c = 0xe6;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0xb9;
    *(uint8_t*)0x7fff001fed69 = 0x76;
    *(uint64_t*)0x7fff001fed68 = v4079;

    // 0x1429da6eb: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4190;

    // 0x1429da7c9: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4449;

    // 0x1429da81c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4eb787e48562d221;

    // 0x1429da82c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4565;

    // 0x1429da927: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4856;

    // 0x1429da94d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4899;

    // 0x1429da980: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t248;
    *(uint8_t*)0x7fff001fed76 = t249;
    *(uint8_t*)0x7fff001fed75 = t250;
    *(uint8_t*)0x7fff001fed74 = t251;
    *(uint8_t*)0x7fff001fed73 = t252;
    *(uint8_t*)0x7fff001fed72 = t253;
    *(uint8_t*)0x7fff001fed71 = t254;
    *(uint64_t*)0x7fff001fed70 = v4970;

    // 0x1429daa65: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5236;

    // 0x1429daab9: cmp r11, rcx
    *(bytes<0>*)<sym> = t255;

    // 0x1429dab03: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5398;

    // 0x1429dab17: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v5253;

    // 0x1429dabfb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5699;

    // 0x1429dac1a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5599;

    // 0x1429dac48: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5782;

    // 0x1429dac63: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5f36fd616d3c186f;

    // 0x1429dac77: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5836;

    // 0x1429dace2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xe6;
    *(uint8_t*)0x7fff001fee1e = 0x87;
    *(uint8_t*)0x7fff001fee1d = 0x4e;
    *(uint8_t*)0x7fff001fee1c = 0x8b;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x20;
    *(uint8_t*)0x7fff001fee19 = 0xc8;
    *(uint64_t*)0x7fff001fee18 = v5986;

    // 0x1429dacf7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xea;
    *(uint8_t*)0x7fff001fee06 = 0xe8;
    *(uint8_t*)0x7fff001fee05 = 0x18;
    *(uint8_t*)0x7fff001fee04 = 0xeb;
    *(uint8_t*)0x7fff001fee03 = 0x17;
    *(uint8_t*)0x7fff001fee02 = 0xdf;
    *(uint8_t*)0x7fff001fee01 = 0x8d;
    *(uint64_t*)0x7fff001fee00 = v6009;

    // 0x1429dad08: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x4a;
    *(uint8_t*)0x7fff001fed86 = 0x6c;
    *(uint8_t*)0x7fff001fed85 = 0x2b;
    *(uint8_t*)0x7fff001fed84 = 0xbe;
    *(uint8_t*)0x7fff001fed83 = 0xb2;
    *(uint8_t*)0x7fff001fed82 = 0xb2;
    *(uint8_t*)0x7fff001fed81 = 0xc5;
    *(uint64_t*)0x7fff001fed80 = v6029;

    // 0x1429dad1c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xda;
    *(uint8_t*)0x7fff001fed8e = 0x8c;
    *(uint8_t*)0x7fff001fed8d = 0x1;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x20;
    *(uint8_t*)0x7fff001fed8a = 0x43;
    *(uint8_t*)0x7fff001fed89 = 0x4d;
    *(uint64_t*)0x7fff001fed88 = v6049;

    // 0x1429dad30: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6c;
    *(uint8_t*)0x7fff001fed96 = 0x94;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x2a;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x98;
    *(uint8_t*)0x7fff001fed91 = 0x19;
    *(uint64_t*)0x7fff001fed90 = v6069;

    // 0x1429dad6c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6135;

    // 0x1429dad96: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6181;

    // 0x1429dadb2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6216;

    // 0x1429dadd1: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6251;

    // 0x1429dae6d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6419;

    // 0x1429daec8: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xe6;
    *(uint8_t*)0x7fff001fee46 = 0x87;
    *(uint8_t*)0x7fff001fee45 = 0x4e;
    *(uint8_t*)0x7fff001fee44 = 0x8b;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x20;
    *(uint8_t*)0x7fff001fee41 = 0xc8;
    *(uint64_t*)0x7fff001fee40 = v6553;

    // 0x1429daecc: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6543;

    // 0x1429daeed: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6591;

    // 0x1429daf23: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t256;
    *(uint8_t*)0x7fff001fee76 = t257;
    *(uint8_t*)0x7fff001fee75 = t258;
    *(uint8_t*)0x7fff001fee74 = t259;
    *(uint8_t*)0x7fff001fee73 = t260;
    *(uint8_t*)0x7fff001fee72 = t261;
    *(uint8_t*)0x7fff001fee71 = t262;
    *(uint64_t*)0x7fff001fee70 = v6681;

    // 0x1429daf9f: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6849;

    // 0x1429db036: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7040;

    // 0x1429db06f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7125;

    // 0x1429db08e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7162;

    // 0x1404345a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x1404345ac;

    // 0x1404345b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x1404345b8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t263;
    *(uint8_t*)0x7fff001feff6 = t264;
    *(uint8_t*)0x7fff001feff5 = t265;
    *(uint8_t*)0x7fff001feff4 = t266;
    *(uint8_t*)0x7fff001feff3 = t267;
    *(uint8_t*)0x7fff001feff2 = t268;
    *(uint8_t*)0x7fff001feff1 = t269;
    *(uint64_t*)0x7fff001feff0 = v7293;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t270;
    *(uint8_t*)0x7fff001fefee = t271;
    *(uint8_t*)0x7fff001fefed = t272;
    *(uint8_t*)0x7fff001fefec = t273;
    *(uint8_t*)0x7fff001fefeb = t274;
    *(uint8_t*)0x7fff001fefea = t275;
    *(uint8_t*)0x7fff001fefe9 = t276;
    *(uint64_t*)0x7fff001fefe8 = v7301;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t277;
    *(uint8_t*)0x7fff001fefe6 = t278;
    *(uint8_t*)0x7fff001fefe5 = t279;
    *(uint8_t*)0x7fff001fefe4 = t280;
    *(uint8_t*)0x7fff001fefe3 = t281;
    *(uint8_t*)0x7fff001fefe2 = t282;
    *(uint8_t*)0x7fff001fefe1 = t283;
    *(uint64_t*)0x7fff001fefe0 = v7333;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t284;
    *(uint8_t*)0x7fff001fefde = t285;
    *(uint8_t*)0x7fff001fefdd = t286;
    *(uint8_t*)0x7fff001fefdc = t287;
    *(uint8_t*)0x7fff001fefdb = t288;
    *(uint8_t*)0x7fff001fefda = t289;
    *(uint8_t*)0x7fff001fefd9 = t290;
    *(uint64_t*)0x7fff001fefd8 = v7331;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25d96: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
