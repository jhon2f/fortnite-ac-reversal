# Devirtualized pseudocode — chain driver_14049cd1c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049cd1c` |
| seed | `0xb2a7f9f2f77f667c` |
| insns_emulated | `4000` |
| expected_insns | `1012` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef692` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 950 |
| raw mem_writes | 7091 |
| stmts after lifting | 8041 |
| constant-only writes before fold | 7288 |
| constant-only writes after fold  | 7288 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 6583 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x458b65c3046edfb6
   rcx = 0x0
   rdx = 0x1000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x458b65c3046ef694
```

## CSE common sub-expressions

```
    t1 = (v2833 - v2818)
    t2 = (v2843 - v2824)
    t3 = (v2853 + v2845)
    t4 = (v2824 + v2818)
    t5 = (v2959 + v2955)
    t6 = (v2995 - v2988)
    t7 = (v3005 + v2997)
    t8 = (v2988 + v2818)
    t9 = (v3019 + v3015)
   t10 = (v3055 - v3048)
   t11 = (v3065 + v3057)
   t12 = (v3048 + v2818)
   t13 = (v3079 + v3075)
   t14 = (v2835 - v3119)
   t15 = (v3153 + v3145)
   t16 = (v3119 + v2818)
   t17 = (v5457 ^ v5455)
   t18 = (v5461 * v5455)
   t19 = (v5472 >> 0x3c)
   t20 = (v5481 >> 0x20)
   t21 = (v5483 >> (zext<64>(extract<7:0>(v5474)) & 0x3f))
   t22 = (v5499 ^ v5497)
   t23 = (v5503 * v5497)
   t24 = (v5514 >> 0x3c)
   t25 = (v5523 >> 0x20)
   t26 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
   t27 = (v5490 ^ v5468)
   t28 = (v5539 * v5455)
   t29 = (v5532 ^ v5510)
   t30 = (v5550 * v5497)
   t31 = (v5557 ^ v5546)
   t32 = (v5568 ^ v5561)
   t33 = (v5579 ^ v5577)
   t34 = (v5581 * v5577)
   t35 = (v5592 >> 0x3c)
   t36 = (v5601 >> 0x20)
   t37 = (v5603 >> (zext<64>(extract<7:0>(v5594)) & 0x3f))
   t38 = (v5610 ^ v5588)
   t39 = (v5617 * v5577)
   t40 = (v5624 ^ v5546)
   t41 = (v5635 ^ v5628)
   t42 = (v5637 | v5570)
   t43 = concat(extract<63:8>(v5570), ((v5689 == 1) ? 0x1 : 0x0))
   t44 = (v5706 ^ v5693)
   t45 = (v5708 * v5693)
   t46 = (v5719 >> 0x3c)
   t47 = (v5728 >> 0x20)
   t48 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
   t49 = concat(extract<63:8>(v5570), 0x0)
   t50 = (v5737 ^ v5715)
   t51 = (v5751 * v5693)
   t52 = (v5758 ^ v5546)
   t53 = concat(0x0, ((v5777 == 1) ? 0x1 : 0x0))
   t54 = (v5807 ^ v5805)
   t55 = (v5809 * v5805)
   t56 = (v5820 >> 0x3c)
   t57 = (v5829 >> 0x20)
   t58 = (v5831 >> (zext<64>(extract<7:0>(v5822)) & 0x3f))
   t59 = (v5838 ^ v5816)
   t60 = (v5845 * v5805)
   t61 = (v5852 ^ v5546)
   t62 = (v5905 + v5884)
   t63 = (v5921 ^ v5919)
   t64 = (v5923 * v5919)
   t65 = (v5934 >> 0x3c)
   t66 = (v5943 >> 0x20)
   t67 = (v5945 >> (zext<64>(extract<7:0>(v5936)) & 0x3f))
   t68 = (v5961 ^ v5959)
   t69 = (v5963 * v5959)
   t70 = (v5974 >> 0x3c)
   t71 = (v5983 >> 0x20)
   t72 = (v5985 >> (zext<64>(extract<7:0>(v5976)) & 0x3f))
   t73 = (v5952 ^ v5930)
   t74 = (v5999 * v5919)
   t75 = (v5992 ^ v5970)
   t76 = (v6010 * v5959)
   t77 = (v6017 ^ v6006)
   t78 = (v6028 ^ v6021)
   t79 = (v6039 ^ v6037)
   t80 = (v6041 * v6037)
   t81 = (v6052 >> 0x3c)
   t82 = (v6061 >> 0x20)
   t83 = (v6063 >> (zext<64>(extract<7:0>(v6054)) & 0x3f))
   t84 = (v6070 ^ v6048)
   t85 = (v6077 * v6037)
   t86 = (v6084 ^ v6006)
   t87 = (v6095 ^ v6088)
   t88 = (v6097 | v6030)
   t89 = concat(0x0, ((v6161 == 1) ? 0x1 : 0x0))
   t90 = (v6341 ^ v6339)
   t91 = (v6343 * v6339)
   t92 = (v6354 >> 0x3c)
   t93 = (v6363 >> 0x20)
   t94 = (v6365 >> (zext<64>(extract<7:0>(v6356)) & 0x3f))
   t95 = (v6372 ^ v6350)
   t96 = (v6403 * v6339)
   t97 = (v6410 ^ v6006)
   t98 = concat(0x0, ((v6436 == 1) ? 0x1 : 0x0))
   t99 = (v5917 ^ v6440)
  t100 = (v6442 * v6440)
  t101 = (v6453 >> 0x3c)
  t102 = (v6462 >> 0x20)
  t103 = (v6464 >> (zext<64>(extract<7:0>(v6455)) & 0x3f))
  t104 = (v6471 ^ v6449)
  t105 = (v6489 * v6440)
  t106 = (v6496 ^ v6006)
  t107 = (v6552 + v6544)
  t108 = (v6836 + v2818)
  t109 = (v6958 + v6950)
  t110 = (v7188 + v5856)
  t111 = (v7224 + v7216)
  t112 = (v7234 - v6635)
  t113 = (v7274 + v7266)
  t114 = (v7707 - v7421)
  t115 = (v7717 + v7709)
  t116 = extract<63:56>(v2048)
  t117 = extract<55:48>(v2048)
  t118 = extract<47:40>(v2048)
  t119 = extract<39:32>(v2048)
  t120 = extract<31:24>(v2048)
  t121 = extract<23:16>(v2048)
  t122 = extract<15:8>(v2048)
  t123 = extract<63:56>(v2050)
  t124 = extract<55:48>(v2050)
  t125 = extract<47:40>(v2050)
  t126 = extract<39:32>(v2050)
  t127 = extract<31:24>(v2050)
  t128 = extract<23:16>(v2050)
  t129 = extract<15:8>(v2050)
  t130 = extract<63:56>(v2054)
  t131 = extract<55:48>(v2054)
  t132 = extract<47:40>(v2054)
  t133 = extract<39:32>(v2054)
  t134 = extract<31:24>(v2054)
  t135 = extract<23:16>(v2054)
  t136 = extract<15:8>(v2054)
  t137 = extract<63:56>(v2058)
  t138 = extract<55:48>(v2058)
  t139 = extract<47:40>(v2058)
  t140 = extract<39:32>(v2058)
  t141 = extract<31:24>(v2058)
  t142 = extract<23:16>(v2058)
  t143 = extract<15:8>(v2058)
  t144 = extract<63:56>(v2056)
  t145 = extract<55:48>(v2056)
  t146 = extract<47:40>(v2056)
  t147 = extract<39:32>(v2056)
  t148 = extract<31:24>(v2056)
  t149 = extract<23:16>(v2056)
  t150 = extract<15:8>(v2056)
  t151 = extract<63:56>(v2051)
  t152 = extract<55:48>(v2051)
  t153 = extract<47:40>(v2051)
  t154 = extract<39:32>(v2051)
  t155 = extract<31:24>(v2051)
  t156 = extract<23:16>(v2051)
  t157 = extract<15:8>(v2051)
  t158 = extract<63:56>(v2053)
  t159 = extract<55:48>(v2053)
  t160 = extract<47:40>(v2053)
  t161 = extract<39:32>(v2053)
  t162 = extract<31:24>(v2053)
  t163 = extract<23:16>(v2053)
  t164 = extract<15:8>(v2053)
  t165 = extract<63:56>(v2055)
  t166 = extract<55:48>(v2055)
  t167 = extract<47:40>(v2055)
  t168 = extract<39:32>(v2055)
  t169 = extract<31:24>(v2055)
  t170 = extract<23:16>(v2055)
  t171 = extract<15:8>(v2055)
  t172 = extract<63:56>(v2057)
  t173 = extract<55:48>(v2057)
  t174 = extract<47:40>(v2057)
  t175 = extract<39:32>(v2057)
  t176 = extract<31:24>(v2057)
  t177 = extract<23:16>(v2057)
  t178 = extract<15:8>(v2057)
  t179 = extract<63:56>(v2403)
  t180 = extract<55:48>(v2403)
  t181 = extract<47:40>(v2403)
  t182 = extract<39:32>(v2403)
  t183 = extract<31:24>(v2403)
  t184 = extract<23:16>(v2403)
  t185 = extract<15:8>(v2403)
  t186 = extract<63:56>(v2059)
  t187 = extract<55:48>(v2059)
  t188 = extract<47:40>(v2059)
  t189 = extract<39:32>(v2059)
  t190 = extract<31:24>(v2059)
  t191 = extract<23:16>(v2059)
  t192 = extract<15:8>(v2059)
  t193 = extract<63:56>(v2049)
  t194 = extract<55:48>(v2049)
  t195 = extract<47:40>(v2049)
  t196 = extract<39:32>(v2049)
  t197 = extract<31:24>(v2049)
  t198 = extract<23:16>(v2049)
  t199 = extract<15:8>(v2049)
  t200 = extract<63:56>(v2967)
  t201 = extract<55:48>(v2967)
  t202 = extract<47:40>(v2967)
  t203 = extract<39:32>(v2967)
  t204 = extract<31:24>(v2967)
  t205 = extract<23:16>(v2967)
  t206 = extract<15:8>(v2967)
  t207 = extract<63:56>(v3027)
  t208 = extract<55:48>(v3027)
  t209 = extract<47:40>(v3027)
  t210 = extract<39:32>(v3027)
  t211 = extract<31:24>(v3027)
  t212 = extract<23:16>(v3027)
  t213 = extract<15:8>(v3027)
  t214 = extract<63:56>(v2818)
  t215 = extract<55:48>(v2818)
  t216 = extract<47:40>(v2818)
  t217 = extract<39:32>(v2818)
  t218 = extract<31:24>(v2818)
  t219 = extract<23:16>(v2818)
  t220 = extract<15:8>(v2818)
  t221 = extract<63:56>(v3098)
  t222 = extract<55:48>(v3098)
  t223 = extract<47:40>(v3098)
  t224 = extract<39:32>(v3098)
  t225 = extract<31:24>(v3098)
  t226 = extract<23:16>(v3098)
  t227 = extract<15:8>(v3098)
  t228 = extract<63:56>(v3276)
  t229 = extract<55:48>(v3276)
  t230 = extract<47:40>(v3276)
  t231 = extract<39:32>(v3276)
  t232 = extract<31:24>(v3276)
  t233 = extract<23:16>(v3276)
  t234 = extract<15:8>(v3276)
  t235 = extract<63:56>(v5501)
  t236 = extract<55:48>(v5501)
  t237 = extract<47:40>(v5501)
  t238 = extract<39:32>(v5501)
  t239 = extract<31:24>(v5501)
  t240 = extract<23:16>(v5501)
  t241 = extract<15:8>(v5501)
  t242 = (v5762 - v5769)
  t243 = extract<63:56>(v5856)
  t244 = extract<55:48>(v5856)
  t245 = extract<47:40>(v5856)
  t246 = extract<39:32>(v5856)
  t247 = extract<31:24>(v5856)
  t248 = extract<23:16>(v5856)
  t249 = extract<15:8>(v5856)
  t250 = extract<63:56>(v6178)
  t251 = extract<55:48>(v6178)
  t252 = extract<47:40>(v6178)
  t253 = extract<39:32>(v6178)
  t254 = extract<31:24>(v6178)
  t255 = extract<23:16>(v6178)
  t256 = extract<15:8>(v6178)
  t257 = extract<63:56>(v6191)
  t258 = extract<55:48>(v6191)
  t259 = extract<47:40>(v6191)
  t260 = extract<39:32>(v6191)
  t261 = extract<31:24>(v6191)
  t262 = extract<23:16>(v6191)
  t263 = extract<15:8>(v6191)
  t264 = extract<63:56>(v6204)
  t265 = extract<55:48>(v6204)
  t266 = extract<47:40>(v6204)
  t267 = extract<39:32>(v6204)
  t268 = extract<31:24>(v6204)
  t269 = extract<23:16>(v6204)
  t270 = extract<15:8>(v6204)
  t271 = extract<63:56>(v6256)
  t272 = extract<55:48>(v6256)
  t273 = extract<47:40>(v6256)
  t274 = extract<39:32>(v6256)
  t275 = extract<31:24>(v6256)
  t276 = extract<23:16>(v6256)
  t277 = extract<15:8>(v6256)
  t278 = (v6414 - v6421)
  t279 = extract<63:56>(v6500)
  t280 = extract<55:48>(v6500)
  t281 = extract<47:40>(v6500)
  t282 = extract<39:32>(v6500)
  t283 = extract<31:24>(v6500)
  t284 = extract<23:16>(v6500)
  t285 = extract<15:8>(v6500)
  t286 = extract<63:56>(v7464)
  t287 = extract<55:48>(v7464)
  t288 = extract<47:40>(v7464)
  t289 = extract<39:32>(v7464)
  t290 = extract<31:24>(v7464)
  t291 = extract<23:16>(v7464)
  t292 = extract<15:8>(v7464)
  t293 = extract<63:56>(v7509)
  t294 = extract<55:48>(v7509)
  t295 = extract<47:40>(v7509)
  t296 = extract<39:32>(v7509)
  t297 = extract<31:24>(v7509)
  t298 = extract<23:16>(v7509)
  t299 = extract<15:8>(v7509)
  t300 = extract<63:56>(v7602)
  t301 = extract<55:48>(v7602)
  t302 = extract<47:40>(v7602)
  t303 = extract<39:32>(v7602)
  t304 = extract<31:24>(v7602)
  t305 = extract<23:16>(v7602)
  t306 = extract<15:8>(v7602)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421c86e8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142803c7b: mov rbp, rsp
    rbp = v2796;

    // 0x142803c85: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142803c8d: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2757;

    // 0x142803ca9: mov rcx, rax
    rcx = v2831;

    // 0x142803cac: sub rcx, r9
    rcx = t1;

    // 0x142803caf: mov rdx, rcx
    rdx = v2835;

    // 0x142803cb2: sub rdx, r11
    rdx = t2;

    // 0x142803cbf: add rsi, rdx
    rsi = t3;

    // 0x142803cd5: mov r10, rdi
    r10 = v2880;

    // 0x142803ceb: mov rbx, rdi
    rbx = v2901;

    // 0x142803d0c: mov rdx, rdi
    rdx = v2933;

    // 0x142803d0f: or rdx, r10
    rdx = v2946;

    // 0x142803d12: imul rsi, rdx
    rsi = v2855;

    // 0x142803d16: add r11, r9
    r11 = t4;

    // 0x142803d19: add r11, rsi
    r11 = t5;

    // 0x142803d2d: mov rsi, rcx
    rsi = v2835;

    // 0x142803d30: sub rsi, r11
    rsi = t6;

    // 0x142803d3d: add rdi, rsi
    rdi = t7;

    // 0x142803d40: imul rdi, rdx
    rdi = v3007;

    // 0x142803d44: add r11, r9
    r11 = t8;

    // 0x142803d47: add r11, rdi
    r11 = t9;

    // 0x142803d5b: mov rsi, rcx
    rsi = v2835;

    // 0x142803d5e: sub rsi, r11
    rsi = t10;

    // 0x142803d6b: add rdi, rsi
    rdi = t11;

    // 0x142803d6e: imul rdi, rdx
    rdi = v3067;

    // 0x142803d72: add r11, r9
    r11 = t12;

    // 0x142803d7c: add r11, rdi
    r11 = t13;

    // 0x142803da3: sub rcx, r11
    rcx = t14;

    // 0x142803db0: add rdx, rcx
    rdx = t15;

    // 0x142803db3: mov rcx, rdx
    rcx = v3155;

    // 0x142803dba: mov r14, rsi
    r14 = v3143;

    // 0x142803dd1: sub rsi, rcx
    rsi = v3191;

    // 0x142803de1: sub rdx, rcx
    rdx = v3155;

    // 0x142803de4: add r11, r9
    r11 = t16;

    // 0x142803de7: add r11, rcx
    r11 = v3225;

    // 0x142803dee: sub rdx, rdi
    rdx = v3217;

    // 0x142803df1: add r11, rdi
    r11 = v3233;

    // 0x142803dfc: add r11, rdx
    r11 = v3253;

    // 0x142803e14: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142803e4a: sub rax, rcx
    rax = v3367;

    // 0x142803e5d: add rsi, rcx
    rsi = v3393;

    // 0x142803e60: mov r9, rsi
    r9 = v3401;

    // 0x142803e67: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x142803e6f: mov rcx, r8
    rcx = v3415;

    // 0x142803e80: mov rax, rcx
    rax = v3419;

    // 0x142803e86: mov rsi, rax
    rsi = v3430;

    // 0x142803e89: add r9, rdi
    r9 = v3409;

    // 0x142803eb2: add rax, rsi
    rax = v3435;

    // 0x142803ec1: lea rcx, [rax + rsi]
    rcx = v3500;

    // 0x142803ec8: add rsi, rsi
    rsi = v3504;

    // 0x142803ecb: mov r9, rcx
    r9 = v3502;

    // 0x142803ece: sub rcx, rsi
    rcx = v3502;

    // 0x142803ed1: mov rsi, rax
    rsi = v3484;

    // 0x142803ee7: mov rdi, rax
    rdi = v3484;

    // 0x142803f25: mov r13, r8
    r13 = v3415;

    // 0x142803f2f: mov r11, r8
    r11 = v3415;

    // 0x142803f43: mov r9, rsi
    r9 = v3710;

    // 0x142803f55: add r9, rax
    r9 = v3723;

    // 0x142803f66: mov rax, r12
    rax = v3757;

    // 0x142803f6d: add rax, r9
    rax = v3738;

    // 0x142803fac: mov rcx, rax
    rcx = v3770;

    // 0x142803fbd: mov r14, rax
    r14 = v3770;

    // 0x142804014: mov r12, qword ptr [rbp - 0xa0]
    r12 = v3415;

    // 0x14280401b: mov rdx, r12
    rdx = v4037;

    // 0x142804024: mov r11, r10
    r11 = v3787;

    // 0x14280407e: mov r8, rax
    r8 = v4224;

    // 0x142804092: mov rsi, r12
    rsi = v4037;

    // 0x142804095: xor rsi, rax
    rsi = v4241;

    // 0x14280409c: mov rcx, rsi
    rcx = v4252;

    // 0x1428040a3: mov rdx, rsi
    rdx = v4252;

    // 0x1428040b4: mov r10, r8
    r10 = v4288;

    // 0x1428040cc: mov rsi, r12
    rsi = v4037;

    // 0x1428040cf: mov r14, r12
    r14 = v4037;

    // 0x1428040d2: xor rsi, rax
    rsi = v4319;

    // 0x1428040d9: mov rcx, rsi
    rcx = v4332;

    // 0x1428040e0: mov r11, rsi
    r11 = v4332;

    // 0x1428040f4: mov r8, r12
    r8 = v4037;

    // 0x1428040f7: xor r8, rdi
    r8 = v4361;

    // 0x1428040fe: mov rcx, r8
    rcx = v4372;

    // 0x142804105: mov r9, r8
    r9 = v4372;

    // 0x14280411d: mov rax, qword ptr [rbp - 0x40]
    rax = v3654;

    // 0x142804129: add r10, rax
    r10 = v4423;

    // 0x14280416a: mov r8, r12
    r8 = v4037;

    // 0x14280416d: xor r8, rsi
    r8 = v4520;

    // 0x142804174: mov rcx, r8
    rcx = v4531;

    // 0x14280417b: mov r9, r8
    r9 = v4531;

    // 0x1428041bc: mov r8, r12
    r8 = v4037;

    // 0x1428041bf: xor r8, rdi
    r8 = v4623;

    // 0x1428041c6: mov rcx, r8
    rcx = v4634;

    // 0x1428041cd: mov r9, r8
    r9 = v4634;

    // 0x142804201: mov rbx, rcx
    rbx = v4715;

    // 0x14280420b: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x142804212: mov rdx, qword ptr [rcx + 0x1a0]
    rdx = v2742;

    // 0x142804223: mov r8, rdx
    r8 = v4737;

    // 0x14280422d: mov rcx, r8
    rcx = v4750;

    // 0x142804234: mov rdi, r8
    rdi = v4750;

    // 0x142804248: mov r10, rdx
    r10 = v4737;

    // 0x142804252: mov rcx, r10
    rcx = v4790;

    // 0x142804259: mov r11, r10
    r11 = v4790;

    // 0x14280428b: mov r9, rdx
    r9 = v4737;

    // 0x142804295: mov rcx, r9
    rcx = v4868;

    // 0x14280429c: mov r10, r9
    r10 = v4868;

    // 0x1428042c7: mov r10, rdx
    r10 = v4737;

    // 0x1428042d1: mov rcx, r10
    rcx = v4935;

    // 0x1428042d8: mov r11, r10
    r11 = v4935;

    // 0x142804300: mov r15, qword ptr [rbp - 0x38]
    r15 = v3143;

    // 0x142804307: mov r13, qword ptr [rbp - 0x48]
    r13 = v2820;

    // 0x142804318: sub r8, rax
    r8 = v5015;

    // 0x14280433a: mov r11, r12
    r11 = v4037;

    // 0x14280433d: xor r11, r10
    r11 = v5051;

    // 0x142804344: mov rcx, r11
    rcx = v5062;

    // 0x14280434b: mov r9, r11
    r9 = v5062;

    // 0x142804362: xor r12, rbx
    r12 = v5098;

    // 0x142804369: mov rcx, r12
    rcx = v5107;

    // 0x142804370: mov r11, r12
    r11 = v5107;

    // 0x142804392: mov rbx, r14
    rbx = v4323;

    // 0x142804395: xor rbx, r10
    rbx = v5158;

    // 0x14280439c: mov rcx, rbx
    rcx = v5169;

    // 0x1428043a3: mov r12, rbx
    r12 = v5169;

    // 0x1428043de: mov rbx, r14
    rbx = v4323;

    // 0x1428043e1: xor rbx, r11
    rbx = v5241;

    // 0x1428043e8: mov rcx, rbx
    rcx = v5252;

    // 0x1428043ef: mov r12, rbx
    r12 = v5252;

    // 0x14280442a: mov rcx, rdx
    rcx = v5333;

    // 0x142804431: mov r9, rdx
    r9 = v5333;

    // 0x142804456: add r8, rax
    r8 = v4998;

    // 0x142804459: mov rax, r9
    rax = v5393;

    // 0x14280445c: sub rax, r8
    rax = v5419;

    // 0x142804470: add r11, r8
    r11 = v5411;

    // 0x142804473: mov r15, qword ptr [rbp - 0x90]
    r15 = v2673;

    // 0x14280447a: mov rcx, qword ptr [r15 + 0xf8]
    rcx = v2053;

    // 0x14280448b: mov rsi, rcx
    rsi = v5453;

    // 0x14280448e: mov rdx, rcx
    rdx = v5453;

    // 0x142804491: xor rsi, rax
    rsi = t17;

    // 0x142804494: imul rsi, rax
    rsi = t18;

    // 0x142804498: mov rcx, rsi
    rcx = v5468;

    // 0x14280449b: shr rcx, 0x3c
    rcx = t19;

    // 0x14280449f: mov rdi, rsi
    rdi = v5468;

    // 0x1428044a2: shr rdi, 0x20
    rdi = t20;

    // 0x1428044a6: shr rdi, cl
    rdi = t21;

    // 0x1428044b3: mov r9, rdx
    r9 = v5459;

    // 0x1428044b6: mov r12, rdx
    r12 = v5459;

    // 0x1428044b9: xor r9, r8
    r9 = t22;

    // 0x1428044bc: imul r9, r8
    r9 = t23;

    // 0x1428044c0: mov rcx, r9
    rcx = v5510;

    // 0x1428044c3: shr rcx, 0x3c
    rcx = t24;

    // 0x1428044c7: mov r10, r9
    r10 = v5510;

    // 0x1428044ca: shr r10, 0x20
    r10 = t25;

    // 0x1428044ce: shr r10, cl
    r10 = t26;

    // 0x1428044d1: xor rdi, rsi
    rdi = t27;

    // 0x1428044d4: imul rdi, rax
    rdi = t28;

    // 0x1428044d8: xor r10, r9
    r10 = t29;

    // 0x1428044db: imul r10, r8
    r10 = t30;

    // 0x1428044df: xor r10, rdi
    r10 = t31;

    // 0x1428044ec: xor rax, r10
    rax = t32;

    // 0x1428044f9: mov r8, rdx
    r8 = v5459;

    // 0x1428044fc: xor r8, rsi
    r8 = t33;

    // 0x1428044ff: imul r8, rsi
    r8 = t34;

    // 0x142804503: mov rcx, r8
    rcx = v5588;

    // 0x142804506: shr rcx, 0x3c
    rcx = t35;

    // 0x14280450a: mov r9, r8
    r9 = v5588;

    // 0x14280450d: shr r9, 0x20
    r9 = t36;

    // 0x142804511: shr r9, cl
    r9 = t37;

    // 0x142804514: xor r9, r8
    r9 = t38;

    // 0x142804517: imul r9, rsi
    r9 = t39;

    // 0x14280451b: xor r9, rdi
    r9 = t40;

    // 0x142804528: xor rcx, r9
    rcx = t41;

    // 0x14280452e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2901;

    // 0x14280453e: sub r8, r11
    r8 = v5655;

    // 0x14280454f: mov rbx, r8
    rbx = v5678;

    // 0x142804552: or rcx, rax
    rcx = t42;

    // 0x142804555: sete al
    rax = t43;

    // 0x142804569: mov r9, r12
    r9 = v5501;

    // 0x14280456c: xor r9, r8
    r9 = t44;

    // 0x14280456f: imul r9, r8
    r9 = t45;

    // 0x142804573: mov rcx, r9
    rcx = v5715;

    // 0x142804576: shr rcx, 0x3c
    rcx = t46;

    // 0x14280457a: mov r10, r9
    r10 = v5715;

    // 0x14280457d: shr r10, 0x20
    r10 = t47;

    // 0x142804581: shr r10, cl
    r10 = t48;

    // 0x142804584: and al, dl
    rax = t49;

    // 0x142804586: xor r10, r9
    r10 = t50;

    // 0x142804589: imul r10, r8
    r10 = t51;

    // 0x14280458d: xor r10, rdi
    r10 = t52;

    // 0x1428045a2: sete cl
    rcx = t53;

    // 0x1428045aa: mov rdx, rcx
    rdx = v5785;

    // 0x1428045bb: mov r8, r12
    r8 = v5501;

    // 0x1428045be: xor r8, rax
    r8 = t54;

    // 0x1428045c1: imul r8, rax
    r8 = t55;

    // 0x1428045c5: mov rcx, r8
    rcx = v5816;

    // 0x1428045c8: shr rcx, 0x3c
    rcx = t56;

    // 0x1428045cc: mov rsi, r8
    rsi = v5816;

    // 0x1428045cf: shr rsi, 0x20
    rsi = t57;

    // 0x1428045d3: shr rsi, cl
    rsi = t58;

    // 0x1428045d6: xor rsi, r8
    rsi = t59;

    // 0x1428045d9: imul rsi, rax
    rsi = t60;

    // 0x1428045dd: xor rsi, rdi
    rsi = t61;

    // 0x1428045e7: mov rax, rsi
    rax = v5856;

    // 0x1428045ea: sub rax, r11
    rax = v5874;

    // 0x1428045ed: sub rax, rbx
    rax = v5876;

    // 0x1428045f0: mov r8, rbx
    r8 = v5682;

    // 0x142804601: add rsi, rax
    rsi = t62;

    // 0x142804604: mov rdi, r15
    rdi = v5451;

    // 0x142804607: mov r15, qword ptr [r15 + 0x158]
    r15 = v2059;

    // 0x142804618: mov r10, r15
    r10 = v5917;

    // 0x14280461b: xor r10, rax
    r10 = t63;

    // 0x14280461e: imul r10, rax
    r10 = t64;

    // 0x142804622: mov rcx, r10
    rcx = v5930;

    // 0x142804625: shr rcx, 0x3c
    rcx = t65;

    // 0x142804629: mov r9, r10
    r9 = v5930;

    // 0x14280462c: shr r9, 0x20
    r9 = t66;

    // 0x142804630: shr r9, cl
    r9 = t67;

    // 0x14280463d: mov r12, r15
    r12 = v5917;

    // 0x142804640: xor r12, rbx
    r12 = t68;

    // 0x142804643: imul r12, rbx
    r12 = t69;

    // 0x142804647: mov rcx, r12
    rcx = v5970;

    // 0x14280464a: shr rcx, 0x3c
    rcx = t70;

    // 0x14280464e: mov r13, r12
    r13 = v5970;

    // 0x142804651: shr r13, 0x20
    r13 = t71;

    // 0x142804655: shr r13, cl
    r13 = t72;

    // 0x142804658: xor r9, r10
    r9 = t73;

    // 0x14280465b: imul r9, rax
    r9 = t74;

    // 0x14280465f: xor r13, r12
    r13 = t75;

    // 0x142804662: imul r13, rbx
    r13 = t76;

    // 0x142804666: xor r13, r9
    r13 = t77;

    // 0x142804673: xor r10, r13
    r10 = t78;

    // 0x142804680: mov rbx, r15
    rbx = v5917;

    // 0x142804683: xor rbx, rax
    rbx = t79;

    // 0x142804686: imul rbx, rax
    rbx = t80;

    // 0x14280468a: mov rcx, rbx
    rcx = v6048;

    // 0x14280468d: shr rcx, 0x3c
    rcx = t81;

    // 0x142804691: mov r12, rbx
    r12 = v6048;

    // 0x142804694: shr r12, 0x20
    r12 = t82;

    // 0x142804698: shr r12, cl
    r12 = t83;

    // 0x14280469b: xor r12, rbx
    r12 = t84;

    // 0x14280469e: imul r12, rax
    r12 = t85;

    // 0x1428046a2: xor r12, r9
    r12 = t86;

    // 0x1428046af: xor rcx, r12
    rcx = t87;

    // 0x1428046b6: mov rdx, qword ptr [rbp - 8]
    rdx = v2882;

    // 0x1428046c3: add r13, r11
    r13 = v5443;

    // 0x1428046d0: sub rax, r13
    rax = v6129;

    // 0x1428046df: or rcx, r10
    rcx = t88;

    // 0x1428046e2: mov rcx, rdi
    rcx = v5915;

    // 0x1428046e5: mov rdi, qword ptr [rdi]
    rdi = v2710;

    // 0x1428046ef: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x1428046fa: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x142804705: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x142804710: mov rdi, qword ptr [rcx + 0xc0]
    rdi = v2390;

    // 0x14280473a: mov rdi, qword ptr [rcx + 0x170]
    rdi = v2049;

    // 0x142804752: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2967;

    // 0x14280476b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3027;

    // 0x142804784: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3098;

    // 0x14280479a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3276;

    // 0x1428047a6: sete bl
    rbx = t89;

    // 0x1428047b3: mov r8, r15
    r8 = v5917;

    // 0x1428047b6: xor r8, r12
    r8 = t90;

    // 0x1428047b9: imul r8, r12
    r8 = t91;

    // 0x1428047bd: mov rcx, r8
    rcx = v6350;

    // 0x1428047c0: shr rcx, 0x3c
    rcx = t92;

    // 0x1428047c4: mov rdi, r8
    rdi = v6350;

    // 0x1428047c7: shr rdi, 0x20
    rdi = t93;

    // 0x1428047cb: shr rdi, cl
    rdi = t94;

    // 0x1428047d8: mov r10, qword ptr [rbp - 0x70]
    r10 = v3437;

    // 0x1428047dc: mov r14, qword ptr [rbp - 0x60]
    r14 = v4437;

    // 0x1428047e6: xor rdi, r8
    rdi = t95;

    // 0x1428047e9: imul rdi, r12
    rdi = t96;

    // 0x1428047ed: xor rdi, r9
    rdi = t97;

    // 0x1428047ff: sete dl
    rdx = t98;

    // 0x14280480c: xor r15, r8
    r15 = t99;

    // 0x14280480f: imul r15, r8
    r15 = t100;

    // 0x142804813: mov rcx, r15
    rcx = v6449;

    // 0x142804816: shr rcx, 0x3c
    rcx = t101;

    // 0x14280481a: mov rdi, r15
    rdi = v6449;

    // 0x14280481d: shr rdi, 0x20
    rdi = t102;

    // 0x142804821: shr rdi, cl
    rdi = t103;

    // 0x142804827: mov r10, rdx
    r10 = v6438;

    // 0x14280482d: xor rdi, r15
    rdi = t104;

    // 0x142804830: imul rdi, r8
    rdi = t105;

    // 0x142804834: xor rdi, r9
    rdi = t106;

    // 0x14280483b: mov rcx, rdi
    rcx = v6500;

    // 0x14280483e: sub rcx, r11
    rcx = v6518;

    // 0x142804841: sub rcx, qword ptr [rbp - 0x50]
    rcx = v6520;

    // 0x142804845: sub rcx, rsi
    rcx = v6528;

    // 0x142804848: sub rcx, rax
    rcx = v6536;

    // 0x142804855: add rdx, rcx
    rdx = t107;

    // 0x142804858: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6165;

    // 0x14280485f: add r13, rdi
    r13 = v6562;

    // 0x142804862: add r13, rax
    r13 = v6564;

    // 0x142804876: mov r14, r10
    r14 = v6482;

    // 0x142804879: add rax, rdx
    rax = v6582;

    // 0x14280487c: mov r13, rax
    r13 = v6596;

    // 0x14280488d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4456;

    // 0x142804894: mov rsi, qword ptr [rbp - 0x120]
    rsi = v5025;

    // 0x14280489f: add r12, rcx
    r12 = v6619;

    // 0x1428048a2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5393;

    // 0x1428048b6: mov r9, qword ptr [rbp - 0x108]
    r9 = v5364;

    // 0x1428048c9: add rax, rdx
    rax = v6680;

    // 0x1428048dd: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5665;

    // 0x1428048f6: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4715;

    // 0x14280490b: add rax, rbx
    rax = v6736;

    // 0x142804916: sub rbx, rax
    rbx = v6732;

    // 0x142804923: add rax, rbx
    rax = v6769;

    // 0x14280492e: sub rbx, rax
    rbx = v6761;

    // 0x14280493b: add rax, rbx
    rax = v6802;

    // 0x142804946: or r8, rsi
    r8 = v6629;

    // 0x142804957: add rcx, qword ptr [rbp - 0x88]
    rcx = t108;

    // 0x14280495e: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4594;

    // 0x14280496c: mov r10, qword ptr [rbp - 0x18]
    r10 = v4698;

    // 0x142804973: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6324;

    // 0x142804977: mov rax, qword ptr [rbp - 0xb8]
    rax = v6178;

    // 0x14280497e: sub rax, rsi
    rax = v6871;

    // 0x142804981: or r9, qword ptr [rbp - 0x38]
    r9 = v5785;

    // 0x142804985: mov r11, r9
    r11 = v6881;

    // 0x142804988: or r11, rdx
    r11 = v6730;

    // 0x14280498b: mov r15, r8
    r15 = v6827;

    // 0x14280498e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6139;

    // 0x142804992: or r15, rdi
    r15 = v6899;

    // 0x142804995: or r10, r15
    r10 = v6862;

    // 0x142804998: mov rdx, r14
    rdx = v6594;

    // 0x14280499b: or r15, r14
    r15 = v6594;

    // 0x14280499e: or r15, r11
    r15 = v6890;

    // 0x1428049a1: or r11, r8
    r11 = v6827;

    // 0x1428049a8: sub rcx, rsi
    rcx = v6843;

    // 0x1428049ab: sub rcx, r11
    rcx = v6942;

    // 0x1428049b8: add r14, rcx
    r14 = t109;

    // 0x1428049bb: sub rax, r11
    rax = v6873;

    // 0x1428049c6: add rcx, r14
    rcx = v6978;

    // 0x1428049c9: sub rax, r14
    rax = v6968;

    // 0x1428049d7: add rax, rcx
    rax = v6982;

    // 0x1428049da: mov r14, qword ptr [rbp - 0x90]
    r14 = v2673;

    // 0x1428049f2: mov rax, qword ptr [rbp - 0x80]
    rax = v6307;

    // 0x142804a0f: add rsi, qword ptr [rbp - 0xc0]
    rsi = v6191;

    // 0x142804a20: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3415;

    // 0x142804a2b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3654;

    // 0x142804a32: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4715;

    // 0x142804a3d: add r13, rcx
    r13 = v7086;

    // 0x142804a40: or r10, rdx
    r10 = v6908;

    // 0x142804a43: or r10, r9
    r10 = v7110;

    // 0x142804a4a: or r9, r8
    r9 = v6827;

    // 0x142804a54: add r13, r9
    r13 = v7102;

    // 0x142804a57: sub rdi, r9
    rdi = v7142;

    // 0x142804a5a: mov r10, r11
    r10 = v7096;

    // 0x142804a6b: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6217;

    // 0x142804a72: add r10, r8
    r10 = v7178;

    // 0x142804a78: add r8, qword ptr [rbp - 0x110]
    r8 = t110;

    // 0x142804a7f: mov rax, qword ptr [rbp - 0x58]
    rax = v6665;

    // 0x142804a83: sub r8, rax
    r8 = v7196;

    // 0x142804a86: mov rdx, qword ptr [rbp - 0x28]
    rdx = v6713;

    // 0x142804a8a: sub r8, rdx
    r8 = v7206;

    // 0x142804a97: add r11, r8
    r11 = t111;

    // 0x142804a9a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6500;

    // 0x142804a9e: sub rcx, r12
    rcx = t112;

    // 0x142804aa1: sub rcx, rax
    rcx = v7236;

    // 0x142804aa4: mov rax, qword ptr [rbp - 0x38]
    rax = v5785;

    // 0x142804aac: sub rcx, rdx
    rcx = v7244;

    // 0x142804aaf: sub rcx, r11
    rcx = v7258;

    // 0x142804abc: add rdx, rcx
    rdx = t113;

    // 0x142804abf: mov r8, rdx
    r8 = v7276;

    // 0x142804ac2: sub rbx, qword ptr [rbp - 8]
    rbx = v6794;

    // 0x142804ad0: add r9, rbx
    r9 = v7294;

    // 0x142804ad7: mov rdx, rax
    rdx = v7252;

    // 0x142804ada: sub rbx, r9
    rbx = v7286;

    // 0x142804ae7: add r12, rbx
    r12 = v7318;

    // 0x142804aea: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6139;

    // 0x142804af2: sub rbx, r12
    rbx = v7310;

    // 0x142804aff: add rbx, rax
    rbx = v7342;

    // 0x142804b02: mov rax, qword ptr [rbp - 0x20]
    rax = v4288;

    // 0x142804b11: sub rdi, rax
    rdi = v7162;

    // 0x142804b14: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6915;

    // 0x142804b2b: or rcx, rdx
    rcx = v7308;

    // 0x142804b38: mov rax, qword ptr [rbp - 0x48]
    rax = v2820;

    // 0x142804b47: or rax, qword ptr [rbp - 0x140]
    rax = v2933;

    // 0x142804b4e: or rax, qword ptr [rbp - 0x10]
    rax = v7439;

    // 0x142804b52: or rax, rcx
    rax = v7446;

    // 0x142804b55: imul rsi, rax
    rsi = v7070;

    // 0x142804b59: add rsi, qword ptr [rbp - 0x88]
    rsi = v7460;

    // 0x142804b6e: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6273;

    // 0x142804b87: add rsi, qword ptr [rbp - 0xe0]
    rsi = v6204;

    // 0x142804b8e: imul rsi, rax
    rsi = v7497;

    // 0x142804b92: add rsi, rcx
    rsi = v7505;

    // 0x142804ba3: imul rcx, qword ptr [rbp - 0x18]
    rcx = v7528;

    // 0x142804bb5: imul rsi, qword ptr [rbp - 0x138]
    rsi = v3315;

    // 0x142804bc4: add r13, qword ptr [rbp - 0x20]
    r13 = v7154;

    // 0x142804bc8: add rdi, r13
    rdi = v7559;

    // 0x142804bdc: imul rcx, rax
    rcx = v7586;

    // 0x142804bed: imul rsi, qword ptr [rbp - 0x118]
    rsi = v5501;

    // 0x142804c06: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6324;

    // 0x142804c1c: add rsi, qword ptr [rbp - 0xf0]
    rsi = v6230;

    // 0x142804c27: add rsi, rcx
    rsi = v7621;

    // 0x142804c3b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6290;

    // 0x142804c54: add rsi, qword ptr [rbp - 0xf8]
    rsi = v6243;

    // 0x142804c5f: add rsi, rcx
    rsi = v7666;

    // 0x142804c69: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6256;

    // 0x142804c70: sub rcx, r8
    rcx = t114;

    // 0x142804c7d: add rax, rcx
    rax = t115;

    // 0x142804c91: add rax, r15
    rax = v7733;

    // 0x142804c9b: mov rax, qword ptr [rbp - 0x28]
    rax = v6713;

    // 0x142804c9f: add rax, qword ptr [rbp - 0x70]
    rax = v6682;

    // 0x142804ca3: add rax, r11
    rax = v7762;

    // 0x142804ca6: mov rdx, rax
    rdx = v7770;

    // 0x142804cb6: add rax, qword ptr [rbp - 0x40]
    rax = v7782;

    // 0x142804cfb: add r10, qword ptr [rbp - 0x68]
    r10 = v7180;

    // 0x142804cff: add r10, qword ptr [rbp - 0x60]
    r10 = v7856;

    // 0x142804d03: add r10, qword ptr [rbp - 8]
    r10 = v7864;

    // 0x142804d07: add r10, r9
    r10 = v7872;

    // 0x142804d0a: add r10, r12
    r10 = v7880;

    // 0x142804d0d: add r10, rbx
    r10 = v7888;

    // 0x142804d21: mov r12, r14
    r12 = v7021;

    // 0x142804d2b: pop rbp
    rbp = v2057;

    // 0x140414b13: mov rsp, r12
    rsp = v7922;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7013;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7464;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7509;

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
    rax = v7567;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7602;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7643;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7688;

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
    rdx = v7741;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140414b23: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t116;
    *(uint8_t*)0x7fff001fee4e = t117;
    *(uint8_t*)0x7fff001fee4d = t118;
    *(uint8_t*)0x7fff001fee4c = t119;
    *(uint8_t*)0x7fff001fee4b = t120;
    *(uint8_t*)0x7fff001fee4a = t121;
    *(uint8_t*)0x7fff001fee49 = t122;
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
    *(uint8_t*)0x7fff001fee77 = t123;
    *(uint8_t*)0x7fff001fee76 = t124;
    *(uint8_t*)0x7fff001fee75 = t125;
    *(uint8_t*)0x7fff001fee74 = t126;
    *(uint8_t*)0x7fff001fee73 = t127;
    *(uint8_t*)0x7fff001fee72 = t128;
    *(uint8_t*)0x7fff001fee71 = t129;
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
    *(uint8_t*)0x7fff001fee97 = t130;
    *(uint8_t*)0x7fff001fee96 = t131;
    *(uint8_t*)0x7fff001fee95 = t132;
    *(uint8_t*)0x7fff001fee94 = t133;
    *(uint8_t*)0x7fff001fee93 = t134;
    *(uint8_t*)0x7fff001fee92 = t135;
    *(uint8_t*)0x7fff001fee91 = t136;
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
    *(uint8_t*)0x7fff001feecf = t137;
    *(uint8_t*)0x7fff001feece = t138;
    *(uint8_t*)0x7fff001feecd = t139;
    *(uint8_t*)0x7fff001feecc = t140;
    *(uint8_t*)0x7fff001feecb = t141;
    *(uint8_t*)0x7fff001feeca = t142;
    *(uint8_t*)0x7fff001feec9 = t143;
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
    *(uint8_t*)0x7fff001fee27 = t144;
    *(uint8_t*)0x7fff001fee26 = t145;
    *(uint8_t*)0x7fff001fee25 = t146;
    *(uint8_t*)0x7fff001fee24 = t147;
    *(uint8_t*)0x7fff001fee23 = t148;
    *(uint8_t*)0x7fff001fee22 = t149;
    *(uint8_t*)0x7fff001fee21 = t150;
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
    *(uint8_t*)0x7fff001fef2f = t151;
    *(uint8_t*)0x7fff001fef2e = t152;
    *(uint8_t*)0x7fff001fef2d = t153;
    *(uint8_t*)0x7fff001fef2c = t154;
    *(uint8_t*)0x7fff001fef2b = t155;
    *(uint8_t*)0x7fff001fef2a = t156;
    *(uint8_t*)0x7fff001fef29 = t157;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t158;
    *(uint8_t*)0x7fff001fef3e = t159;
    *(uint8_t*)0x7fff001fef3d = t160;
    *(uint8_t*)0x7fff001fef3c = t161;
    *(uint8_t*)0x7fff001fef3b = t162;
    *(uint8_t*)0x7fff001fef3a = t163;
    *(uint8_t*)0x7fff001fef39 = t164;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t165;
    *(uint8_t*)0x7fff001fef46 = t166;
    *(uint8_t*)0x7fff001fef45 = t167;
    *(uint8_t*)0x7fff001fef44 = t168;
    *(uint8_t*)0x7fff001fef43 = t169;
    *(uint8_t*)0x7fff001fef42 = t170;
    *(uint8_t*)0x7fff001fef41 = t171;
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
    *(uint8_t*)0x7fff001fef67 = t172;
    *(uint8_t*)0x7fff001fef66 = t173;
    *(uint8_t*)0x7fff001fef65 = t174;
    *(uint8_t*)0x7fff001fef64 = t175;
    *(uint8_t*)0x7fff001fef63 = t176;
    *(uint8_t*)0x7fff001fef62 = t177;
    *(uint8_t*)0x7fff001fef61 = t178;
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
    *(uint8_t*)0x7fff001fef97 = t179;
    *(uint8_t*)0x7fff001fef96 = t180;
    *(uint8_t*)0x7fff001fef95 = t181;
    *(uint8_t*)0x7fff001fef94 = t182;
    *(uint8_t*)0x7fff001fef93 = t183;
    *(uint8_t*)0x7fff001fef92 = t184;
    *(uint8_t*)0x7fff001fef91 = t185;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t186;
    *(uint8_t*)0x7fff001fef9e = t187;
    *(uint8_t*)0x7fff001fef9d = t188;
    *(uint8_t*)0x7fff001fef9c = t189;
    *(uint8_t*)0x7fff001fef9b = t190;
    *(uint8_t*)0x7fff001fef9a = t191;
    *(uint8_t*)0x7fff001fef99 = t192;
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
    *(uint8_t*)0x7fff001fefb7 = t193;
    *(uint8_t*)0x7fff001fefb6 = t194;
    *(uint8_t*)0x7fff001fefb5 = t195;
    *(uint8_t*)0x7fff001fefb4 = t196;
    *(uint8_t*)0x7fff001fefb3 = t197;
    *(uint8_t*)0x7fff001fefb2 = t198;
    *(uint8_t*)0x7fff001fefb1 = t199;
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

    // 0x14049cd33: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421c86f9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421c8707: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1421c8719: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1421c872e: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2757;

    // 0x142803c7a: push rbp
    *(uint8_t*)0x7fff001fee37 = t172;
    *(uint8_t*)0x7fff001fee36 = t173;
    *(uint8_t*)0x7fff001fee35 = t174;
    *(uint8_t*)0x7fff001fee34 = t175;
    *(uint8_t*)0x7fff001fee33 = t176;
    *(uint8_t*)0x7fff001fee32 = t177;
    *(uint8_t*)0x7fff001fee31 = t178;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142803cce: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x667713b9e3e9c6a6;

    // 0x142803ce4: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x70152c6affb40c12;

    // 0x142803cee: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2901;

    // 0x142803cfe: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x70152c6affb40c11;

    // 0x142803d05: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v2933;

    // 0x142803d1c: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t200;
    *(uint8_t*)0x7fff001fee06 = t201;
    *(uint8_t*)0x7fff001fee05 = t202;
    *(uint8_t*)0x7fff001fee04 = t203;
    *(uint8_t*)0x7fff001fee03 = t204;
    *(uint8_t*)0x7fff001fee02 = t205;
    *(uint8_t*)0x7fff001fee01 = t206;
    *(uint64_t*)0x7fff001fee00 = v2967;

    // 0x142803d4a: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t207;
    *(uint8_t*)0x7fff001fee0e = t208;
    *(uint8_t*)0x7fff001fee0d = t209;
    *(uint8_t*)0x7fff001fee0c = t210;
    *(uint8_t*)0x7fff001fee0b = t211;
    *(uint8_t*)0x7fff001fee0a = t212;
    *(uint8_t*)0x7fff001fee09 = t213;
    *(uint64_t*)0x7fff001fee08 = v3027;

    // 0x142803d75: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t214;
    *(uint8_t*)0x7fff001fedae = t215;
    *(uint8_t*)0x7fff001fedad = t216;
    *(uint8_t*)0x7fff001fedac = t217;
    *(uint8_t*)0x7fff001fedab = t218;
    *(uint8_t*)0x7fff001fedaa = t219;
    *(uint8_t*)0x7fff001feda9 = t220;
    *(uint64_t*)0x7fff001feda8 = v2818;

    // 0x142803d7f: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t221;
    *(uint8_t*)0x7fff001fedb6 = t222;
    *(uint8_t*)0x7fff001fedb5 = t223;
    *(uint8_t*)0x7fff001fedb4 = t224;
    *(uint8_t*)0x7fff001fedb3 = t225;
    *(uint8_t*)0x7fff001fedb2 = t226;
    *(uint8_t*)0x7fff001fedb1 = t227;
    *(uint64_t*)0x7fff001fedb0 = v3098;

    // 0x142803d9c: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xf65a03f2336e6528;

    // 0x142803dbd: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3143;

    // 0x142803df4: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2882;

    // 0x142803dff: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t228;
    *(uint8_t*)0x7fff001fedbe = t229;
    *(uint8_t*)0x7fff001fedbd = t230;
    *(uint8_t*)0x7fff001fedbc = t231;
    *(uint8_t*)0x7fff001fedbb = t232;
    *(uint8_t*)0x7fff001fedba = t233;
    *(uint8_t*)0x7fff001fedb9 = t234;
    *(uint64_t*)0x7fff001fedb8 = v3276;

    // 0x142803e0d: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x33;
    *(uint8_t*)0x7fff001fedee = 0x88;
    *(uint8_t*)0x7fff001feded = 0x76;
    *(uint8_t*)0x7fff001fedec = 0x86;
    *(uint8_t*)0x7fff001fedeb = 0xc4;
    *(uint8_t*)0x7fff001fedea = 0x15;
    *(uint8_t*)0x7fff001fede9 = 0x5a;
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x142803e1f: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf0;
    *(uint64_t*)0x7fff001fecf8 = v3315;

    // 0x142803e8c: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3437;

    // 0x142803efe: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142803f07: cmp r9, rdi
    *(bytes<0>*)<sym> = v3563;

    // 0x142803f1c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3654;

    // 0x142803f28: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3415;

    // 0x142803f51: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3723;

    // 0x142803f58: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x142803fb9: mov dword ptr [rbp - 0x20], r14d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x142803fce: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142803fd4: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x9d537c;

    // 0x14280402d: cmp qword ptr [rbp - 0x18], r9
    *(bytes<0>*)<sym> = v3723;

    // 0x142804038: cmp r9, r10
    *(bytes<0>*)<sym> = v3780;

    // 0x14280404f: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142804066: cmp ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0x1b73c4;

    // 0x1428040b7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4288;

    // 0x14280412c: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v4437;

    // 0x142804133: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4456;

    // 0x142804159: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4507;

    // 0x1428041a2: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4594;

    // 0x1428041ed: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6a80609ef5b8162f;

    // 0x1428041f3: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4698;

    // 0x142804204: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4715;

    // 0x14280431e: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5025;

    // 0x142804441: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5364;

    // 0x142804452: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5393;

    // 0x142804544: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5665;

    // 0x142804562: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t235;
    *(uint8_t*)0x7fff001fed1e = t236;
    *(uint8_t*)0x7fff001fed1d = t237;
    *(uint8_t*)0x7fff001fed1c = t238;
    *(uint8_t*)0x7fff001fed1b = t239;
    *(uint8_t*)0x7fff001fed1a = t240;
    *(uint8_t*)0x7fff001fed19 = t241;
    *(uint64_t*)0x7fff001fed18 = v5501;

    // 0x14280459a: cmp r10, rcx
    *(bytes<0>*)<sym> = t242;

    // 0x1428045ad: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5785;

    // 0x1428045e0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t243;
    *(uint8_t*)0x7fff001fed26 = t244;
    *(uint8_t*)0x7fff001fed25 = t245;
    *(uint8_t*)0x7fff001fed24 = t246;
    *(uint8_t*)0x7fff001fed23 = t247;
    *(uint8_t*)0x7fff001fed22 = t248;
    *(uint8_t*)0x7fff001fed21 = t249;
    *(uint64_t*)0x7fff001fed20 = v5856;

    // 0x1428045f3: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v5682;

    // 0x1428046d7: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6139;

    // 0x1428046e8: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x46;
    *(uint8_t*)0x7fff001fed9e = 0x62;
    *(uint8_t*)0x7fff001fed9d = 0xfe;
    *(uint8_t*)0x7fff001fed9c = 0xc9;
    *(uint8_t*)0x7fff001fed9b = 0x4a;
    *(uint8_t*)0x7fff001fed9a = 0x18;
    *(uint8_t*)0x7fff001fed99 = 0xba;
    *(uint64_t*)0x7fff001fed98 = v6165;

    // 0x1428046f3: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t250;
    *(uint8_t*)0x7fff001fed7e = t251;
    *(uint8_t*)0x7fff001fed7d = t252;
    *(uint8_t*)0x7fff001fed7c = t253;
    *(uint8_t*)0x7fff001fed7b = t254;
    *(uint8_t*)0x7fff001fed7a = t255;
    *(uint8_t*)0x7fff001fed79 = t256;
    *(uint64_t*)0x7fff001fed78 = v6178;

    // 0x1428046fe: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t257;
    *(uint8_t*)0x7fff001fed76 = t258;
    *(uint8_t*)0x7fff001fed75 = t259;
    *(uint8_t*)0x7fff001fed74 = t260;
    *(uint8_t*)0x7fff001fed73 = t261;
    *(uint8_t*)0x7fff001fed72 = t262;
    *(uint8_t*)0x7fff001fed71 = t263;
    *(uint64_t*)0x7fff001fed70 = v6191;

    // 0x142804709: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t264;
    *(uint8_t*)0x7fff001fed56 = t265;
    *(uint8_t*)0x7fff001fed55 = t266;
    *(uint8_t*)0x7fff001fed54 = t267;
    *(uint8_t*)0x7fff001fed53 = t268;
    *(uint8_t*)0x7fff001fed52 = t269;
    *(uint8_t*)0x7fff001fed51 = t270;
    *(uint64_t*)0x7fff001fed50 = v6204;

    // 0x142804717: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v6217;

    // 0x142804725: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6230;

    // 0x142804733: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6243;

    // 0x142804741: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t271;
    *(uint8_t*)0x7fff001fed36 = t272;
    *(uint8_t*)0x7fff001fed35 = t273;
    *(uint8_t*)0x7fff001fed34 = t274;
    *(uint8_t*)0x7fff001fed33 = t275;
    *(uint8_t*)0x7fff001fed32 = t276;
    *(uint8_t*)0x7fff001fed31 = t277;
    *(uint64_t*)0x7fff001fed30 = v6256;

    // 0x14280475a: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6273;

    // 0x142804773: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6290;

    // 0x14280478c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6307;

    // 0x1428047a2: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6324;

    // 0x1428047e0: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v6383;

    // 0x1428047fc: cmp rdi, rcx
    *(bytes<0>*)<sym> = t278;

    // 0x142804837: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t279;
    *(uint8_t*)0x7fff001fedbe = t280;
    *(uint8_t*)0x7fff001fedbd = t281;
    *(uint8_t*)0x7fff001fedbc = t282;
    *(uint8_t*)0x7fff001fedbb = t283;
    *(uint8_t*)0x7fff001fedba = t284;
    *(uint8_t*)0x7fff001fedb9 = t285;
    *(uint64_t*)0x7fff001fedb8 = v6500;

    // 0x14280487f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0xe9;
    *(uint8_t*)0x7fff001fede6 = 0xb5;
    *(uint8_t*)0x7fff001fede5 = 0x61;
    *(uint8_t*)0x7fff001fede4 = 0x25;
    *(uint8_t*)0x7fff001fede3 = 0x67;
    *(uint8_t*)0x7fff001fede2 = 0x31;
    *(uint8_t*)0x7fff001fede1 = 0x49;
    *(uint64_t*)0x7fff001fede0 = v6596;

    // 0x1428048c1: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6665;

    // 0x1428048cc: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x47;
    *(uint8_t*)0x7fff001fedc6 = 0x2f;
    *(uint8_t*)0x7fff001fedc5 = 0x8f;
    *(uint8_t*)0x7fff001fedc4 = 0x79;
    *(uint8_t*)0x7fff001fedc3 = 0x5;
    *(uint8_t*)0x7fff001fedc2 = 0x38;
    *(uint8_t*)0x7fff001fedc1 = 0xe9;
    *(uint64_t*)0x7fff001fedc0 = v6682;

    // 0x1428048e8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6713;

    // 0x142804912: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6746;

    // 0x14280492a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6779;

    // 0x142804942: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6812;

    // 0x1428049d0: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6915;

    // 0x1428049e1: mov qword ptr [r14], r13
    *(uint8_t*)0x7fff001fee47 = 0xe9;
    *(uint8_t*)0x7fff001fee46 = 0xb5;
    *(uint8_t*)0x7fff001fee45 = 0x61;
    *(uint8_t*)0x7fff001fee44 = 0x25;
    *(uint8_t*)0x7fff001fee43 = 0x67;
    *(uint8_t*)0x7fff001fee42 = 0x31;
    *(uint8_t*)0x7fff001fee41 = 0x49;
    *(uint64_t*)0x7fff001fee40 = v6604;

    // 0x1428049e4: mov qword ptr [r14 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7013;

    // 0x1428049fa: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7049;

    // 0x142804a46: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7117;

    // 0x142804b0d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7362;

    // 0x142804b23: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7391;

    // 0x142804b60: mov qword ptr [r14 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t286;
    *(uint8_t*)0x7fff001fee76 = t287;
    *(uint8_t*)0x7fff001fee75 = t288;
    *(uint8_t*)0x7fff001fee74 = t289;
    *(uint8_t*)0x7fff001fee73 = t290;
    *(uint8_t*)0x7fff001fee72 = t291;
    *(uint8_t*)0x7fff001fee71 = t292;
    *(uint64_t*)0x7fff001fee70 = v7464;

    // 0x142804b95: mov qword ptr [r14 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t293;
    *(uint8_t*)0x7fff001fee96 = t294;
    *(uint8_t*)0x7fff001fee95 = t295;
    *(uint8_t*)0x7fff001fee94 = t296;
    *(uint8_t*)0x7fff001fee93 = t297;
    *(uint8_t*)0x7fff001fee92 = t298;
    *(uint8_t*)0x7fff001fee91 = t299;
    *(uint64_t*)0x7fff001fee90 = v7509;

    // 0x142804bbd: mov qword ptr [r14 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7544;

    // 0x142804bcb: mov qword ptr [r14 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v7567;

    // 0x142804bf5: mov qword ptr [r14 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t300;
    *(uint8_t*)0x7fff001fef3e = t301;
    *(uint8_t*)0x7fff001fef3d = t302;
    *(uint8_t*)0x7fff001fef3c = t303;
    *(uint8_t*)0x7fff001fef3b = t304;
    *(uint8_t*)0x7fff001fef3a = t305;
    *(uint8_t*)0x7fff001fef39 = t306;
    *(uint64_t*)0x7fff001fef38 = v7602;

    // 0x142804c2a: mov qword ptr [r14 + 0x108], rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7643;

    // 0x142804c62: mov qword ptr [r14 + 0x128], rsi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7688;

    // 0x142804c94: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v7741;

    // 0x142804cba: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x3a;
    *(uint8_t*)0x7fff001fefde = 0x4a;
    *(uint8_t*)0x7fff001fefdd = 0x40;
    *(uint8_t*)0x7fff001fefdc = 0x9;
    *(uint8_t*)0x7fff001fefdb = 0x6a;
    *(uint8_t*)0x7fff001fefda = 0x31;
    *(uint8_t*)0x7fff001fefd9 = 0x54;
    *(uint64_t*)0x7fff001fefd8 = v7790;

    // 0x142804ccb: mov qword ptr [r14 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x3f;
    *(uint8_t*)0x7fff001fefe6 = 0xf0;
    *(uint8_t*)0x7fff001fefe5 = 0xe2;
    *(uint8_t*)0x7fff001fefe4 = 0xc4;
    *(uint8_t*)0x7fff001fefe3 = 0x7a;
    *(uint8_t*)0x7fff001fefe2 = 0x85;
    *(uint8_t*)0x7fff001fefe1 = 0x79;
    *(uint64_t*)0x7fff001fefe0 = v7809;

    // 0x142804cdc: mov qword ptr [r14 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x17;
    *(uint8_t*)0x7fff001fefee = 0x7c;
    *(uint8_t*)0x7fff001fefed = 0xaa;
    *(uint8_t*)0x7fff001fefec = 0xd8;
    *(uint8_t*)0x7fff001fefeb = 0xc4;
    *(uint8_t*)0x7fff001fefea = 0x78;
    *(uint8_t*)0x7fff001fefe9 = 0x7a;
    *(uint64_t*)0x7fff001fefe8 = v7822;

    // 0x142804cf4: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x62;
    *(uint8_t*)0x7fff001feff6 = 0xd7;
    *(uint8_t*)0x7fff001feff5 = 0x9f;
    *(uint8_t*)0x7fff001feff4 = 0x18;
    *(uint8_t*)0x7fff001feff3 = 0x84;
    *(uint8_t*)0x7fff001feff2 = 0xc8;
    *(uint8_t*)0x7fff001feff1 = 0x49;
    *(uint64_t*)0x7fff001feff0 = v7837;

    // 0x140414b16: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x140414b1b;

    // 0x140414b23: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x140414b27;

    // 0x458b65c3046ef692: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0xea;
```
