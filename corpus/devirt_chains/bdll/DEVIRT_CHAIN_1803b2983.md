# Devirtualized pseudocode — chain bdll_1803b2983

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b2983` |
| seed | `0xd808145ba9d16772` |
| insns_emulated | `10000` |
| expected_insns | `1325` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x434a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1234 |
| raw mem_writes | 18496 |
| stmts after lifting | 19730 |
| constant-only writes before fold | 18916 |
| constant-only writes after fold  | 18916 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 18146 |
| CSE duplicate RHS avoided | 17 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x434c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3060)
    t2 = (v3124 - v3087)
    t3 = (v3444 - v3087)
    t4 = (v3434 + v3126)
    t5 = (v3425 + v3087)
    t6 = (v3566 - v3582)
    t7 = (v3574 + v3582)
    t8 = (v3594 + v3602)
    t9 = (v4834 * v2805)
   t10 = (v4851 + v4844)
   t11 = (v4865 - v4855)
   t12 = (v4912 + v4904)
   t13 = (v4914 + v4922)
   t14 = (v4940 - v4855)
   t15 = (v4960 + v4958)
   t16 = (v4855 + v4872)
   t17 = (v6492 * v6515)
   t18 = (v6521 >> 0x34)
   t19 = (v6550 >> 0x1a)
   t20 = zext<?>(v6561)
   t21 = zext<?>(v6564)
   t22 = zext<?>(v6572)
   t23 = zext<?>(v6575)
   t24 = zext<?>(v6583)
   t25 = concat(0x0, (((~(v6600) & ~(v6604)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v6608)
   t27 = zext<?>(v6617)
   t28 = zext<?>(v6626)
   t29 = concat(0x0, (((~(v6643) & ~(v6647)) == 1) ? 0x1 : 0x0))
   t30 = concat(0x0, ((v6663 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v6667)
   t32 = zext<?>(v6675)
   t33 = zext<?>(v6683)
   t34 = concat(0x0, ((v6704 == 0) ? 0x1 : 0x0))
   t35 = zext<?>(v6708)
   t36 = concat(0x0, ((v6730 == 1) ? 0x1 : 0x0))
   t37 = concat(0x0, ((v6730 == 0) ? 0x1 : 0x0))
   t38 = zext<?>(v6736)
   t39 = zext<?>(v6744)
   t40 = (v6761 + v6515)
   t41 = (v6763 + v6754)
   t42 = zext<?>(v6779)
   t43 = zext<?>(v6782)
   t44 = zext<?>(v6790)
   t45 = zext<?>(v6798)
   t46 = (v6771 >> 0x3f)
   t47 = zext<?>(v6813)
   t48 = concat(extract<63:8>(v6814), (extract<7:0>(v6806) & extract<7:0>(v6798)))
   t49 = concat(extract<63:8>(v6814), ((extract<7:0>(v6806) & extract<7:0>(v6798)) ^ extract<7:0>(v6798)))
   t50 = (v6618 << 0x1a)
   t51 = (v6584 | v6830)
   t52 = (v6844 & v6837)
   t53 = (v6684 << 0x34)
   t54 = (v6846 | v6853)
   t55 = (v6869 ^ v6867)
   t56 = (v6871 * v6867)
   t57 = (v6882 >> 0x3c)
   t58 = (v6891 >> 0x20)
   t59 = (v6893 >> (zext<64>(extract<7:0>(v6884)) & 0x3f))
   t60 = (v6900 ^ v6878)
   t61 = (v6916 ^ v6914)
   t62 = (v6918 * v6914)
   t63 = (v6929 >> 0x3c)
   t64 = (v6938 >> 0x20)
   t65 = (v6940 >> (zext<64>(extract<7:0>(v6931)) & 0x3f))
   t66 = (v6907 * v6867)
   t67 = (v6947 ^ v6925)
   t68 = (v6958 * v6914)
   t69 = (v6965 ^ v6954)
   t70 = (v6978 ^ v6976)
   t71 = (v6980 * v6976)
   t72 = (v6991 >> 0x3c)
   t73 = (v7000 >> 0x20)
   t74 = (v7002 >> (zext<64>(extract<7:0>(v6993)) & 0x3f))
   t75 = (v7016 ^ v6969)
   t76 = (v7009 ^ v6987)
   t77 = (v7025 * v6976)
   t78 = (v7032 ^ v6954)
   t79 = (v7043 ^ v7036)
   t80 = (v7045 | v7018)
   t81 = (v6860 ^ v7059)
   t82 = (v7061 * v7059)
   t83 = (v7072 >> 0x3c)
   t84 = (v7081 >> 0x20)
   t85 = (v7083 >> (zext<64>(extract<7:0>(v7074)) & 0x3f))
   t86 = (v7090 ^ v7068)
   t87 = (v7097 * v7059)
   t88 = (v7104 ^ v6954)
   t89 = (v7115 ^ v7108)
   t90 = (v7117 | v7052)
   t91 = concat(extract<63:8>(v6814), ~(((extract<7:0>(v6806) & extract<7:0>(v6798)) ^ extract<7:0>(v6798))))
   t92 = concat(extract<63:8>(v7052), ((v7129 == 0) ? 0x1 : 0x0))
   t93 = concat(extract<63:8>(v7052), (((v7129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6806) & extract<7:0>(v6798)) ^ extract<7:0>(v6798)))))
   t94 = concat(extract<63:8>(v6806), (extract<7:0>(v6806) & (((v7129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6806) & extract<7:0>(v6798)) ^ extract<7:0>(v6798))))))
   t95 = concat(extract<63:8>(v6806), ((extract<7:0>(v6806) & (((v7129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6806) & extract<7:0>(v6798)) ^ extract<7:0>(v6798))))) ^ (((v7129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6806) & extract<7:0>(v6798)) ^ extract<7:0>(v6798))))))
   t96 = zext<?>(v7157)
   t97 = (v7277 * v6515)
   t98 = (v7281 + v7275)
   t99 = (v7279 * v7326)
  t100 = (v7328 - v7320)
  t101 = (v7332 + v7326)
  t102 = (v7324 * v7348)
  t103 = (v7320 + v7350)
  t104 = (v7354 + v7348)
  t105 = (v7382 - v7384)
  t106 = (v8080 - v8082)
  t107 = (v8266 - v8264)
  t108 = -(v8264)
  t109 = (v8372 * v8374)
  t110 = -(v8416)
  t111 = -(v8441)
  t112 = concat(extract<63:8>(v8882), 0x0)
  t113 = concat(extract<63:8>(v8408), 0x0)
  t114 = (v9129 * v9131)
  t115 = extract<63:56>(v2059)
  t116 = extract<55:48>(v2059)
  t117 = extract<47:40>(v2059)
  t118 = extract<39:32>(v2059)
  t119 = extract<31:24>(v2059)
  t120 = extract<23:16>(v2059)
  t121 = extract<15:8>(v2059)
  t122 = extract<63:56>(v2050)
  t123 = extract<55:48>(v2050)
  t124 = extract<47:40>(v2050)
  t125 = extract<39:32>(v2050)
  t126 = extract<31:24>(v2050)
  t127 = extract<23:16>(v2050)
  t128 = extract<15:8>(v2050)
  t129 = extract<63:56>(v2056)
  t130 = extract<55:48>(v2056)
  t131 = extract<47:40>(v2056)
  t132 = extract<39:32>(v2056)
  t133 = extract<31:24>(v2056)
  t134 = extract<23:16>(v2056)
  t135 = extract<15:8>(v2056)
  t136 = extract<63:56>(v2048)
  t137 = extract<55:48>(v2048)
  t138 = extract<47:40>(v2048)
  t139 = extract<39:32>(v2048)
  t140 = extract<31:24>(v2048)
  t141 = extract<23:16>(v2048)
  t142 = extract<15:8>(v2048)
  t143 = extract<63:56>(v2049)
  t144 = extract<55:48>(v2049)
  t145 = extract<47:40>(v2049)
  t146 = extract<39:32>(v2049)
  t147 = extract<31:24>(v2049)
  t148 = extract<23:16>(v2049)
  t149 = extract<15:8>(v2049)
  t150 = extract<63:56>(v2055)
  t151 = extract<55:48>(v2055)
  t152 = extract<47:40>(v2055)
  t153 = extract<39:32>(v2055)
  t154 = extract<31:24>(v2055)
  t155 = extract<23:16>(v2055)
  t156 = extract<15:8>(v2055)
  t157 = extract<63:56>(v2054)
  t158 = extract<55:48>(v2054)
  t159 = extract<47:40>(v2054)
  t160 = extract<39:32>(v2054)
  t161 = extract<31:24>(v2054)
  t162 = extract<23:16>(v2054)
  t163 = extract<15:8>(v2054)
  t164 = extract<63:56>(v2051)
  t165 = extract<55:48>(v2051)
  t166 = extract<47:40>(v2051)
  t167 = extract<39:32>(v2051)
  t168 = extract<31:24>(v2051)
  t169 = extract<23:16>(v2051)
  t170 = extract<15:8>(v2051)
  t171 = extract<63:56>(v2247)
  t172 = extract<55:48>(v2247)
  t173 = extract<47:40>(v2247)
  t174 = extract<39:32>(v2247)
  t175 = extract<31:24>(v2247)
  t176 = extract<23:16>(v2247)
  t177 = extract<15:8>(v2247)
  t178 = extract<63:56>(v2058)
  t179 = extract<55:48>(v2058)
  t180 = extract<47:40>(v2058)
  t181 = extract<39:32>(v2058)
  t182 = extract<31:24>(v2058)
  t183 = extract<23:16>(v2058)
  t184 = extract<15:8>(v2058)
  t185 = extract<63:56>(v2053)
  t186 = extract<55:48>(v2053)
  t187 = extract<47:40>(v2053)
  t188 = extract<39:32>(v2053)
  t189 = extract<31:24>(v2053)
  t190 = extract<23:16>(v2053)
  t191 = extract<15:8>(v2053)
  t192 = extract<63:56>(v2057)
  t193 = extract<55:48>(v2057)
  t194 = extract<47:40>(v2057)
  t195 = extract<39:32>(v2057)
  t196 = extract<31:24>(v2057)
  t197 = extract<23:16>(v2057)
  t198 = extract<15:8>(v2057)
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
  t213 = extract<63:56>(v3008)
  t214 = extract<55:48>(v3008)
  t215 = extract<47:40>(v3008)
  t216 = extract<39:32>(v3008)
  t217 = extract<31:24>(v3008)
  t218 = extract<23:16>(v3008)
  t219 = extract<15:8>(v3008)
  t220 = extract<63:56>(v3021)
  t221 = extract<55:48>(v3021)
  t222 = extract<47:40>(v3021)
  t223 = extract<39:32>(v3021)
  t224 = extract<31:24>(v3021)
  t225 = extract<23:16>(v3021)
  t226 = extract<15:8>(v3021)
  t227 = extract<63:56>(v3034)
  t228 = extract<55:48>(v3034)
  t229 = extract<47:40>(v3034)
  t230 = extract<39:32>(v3034)
  t231 = extract<31:24>(v3034)
  t232 = extract<23:16>(v3034)
  t233 = extract<15:8>(v3034)
  t234 = extract<63:56>(v3047)
  t235 = extract<55:48>(v3047)
  t236 = extract<47:40>(v3047)
  t237 = extract<39:32>(v3047)
  t238 = extract<31:24>(v3047)
  t239 = extract<23:16>(v3047)
  t240 = extract<15:8>(v3047)
  t241 = extract<31:0>(v2247)
  t242 = extract<63:56>(v3061)
  t243 = extract<55:48>(v3061)
  t244 = extract<47:40>(v3061)
  t245 = extract<39:32>(v3061)
  t246 = extract<63:56>(v3102)
  t247 = extract<55:48>(v3102)
  t248 = extract<47:40>(v3102)
  t249 = extract<39:32>(v3102)
  t250 = extract<31:24>(v3102)
  t251 = extract<23:16>(v3102)
  t252 = extract<15:8>(v3102)
  t253 = extract<31:0>(v6552)
  t254 = (v6561 & 0x3ffffff)
  t255 = extract<31:0>(v6517)
  t256 = (extract<31:0>(v6517) & 0x3ffffff)
  t257 = (v6572 & 0x3ffffff)
  t258 = (v6575 - v6583)
  t259 = extract<31:0>(v6606)
  t260 = (extract<31:0>(v6552) + v6608)
  t261 = (0x3ffffff & v6617)
  t262 = (v6564 - v6626)
  t263 = (extract<31:0>(v6665) & extract<31:0>(v6606))
  t264 = (v6667 | extract<31:0>(v6649))
  t265 = (v6675 + extract<31:0>(v6523))
  t266 = extract<31:0>((v6706 + v6618))
  t267 = (v6708 & 0x3ffffff)
  t268 = (extract<31:0>(v6732) & extract<31:0>(v6706))
  t269 = (extract<31:0>(v6734) | v6736)
  t270 = extract<31:0>((v6745 + v6684))
  t271 = (v6779 - 0x1)
  t272 = (v6782 >> 0xb)
  t273 = (v6790 & 0x1)
  t274 = extract<31:0>(v6806)
  t275 = ((extract<7:0>(v6806) & (((v7129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6806) & extract<7:0>(v6798)) ^ extract<7:0>(v6798))))) ^ (((v7129 == 0) ? 0x1 : 0x0) & ~(((extract<7:0>(v6806) & extract<7:0>(v6798)) ^ extract<7:0>(v6798)))))
  t276 = zext<?>(v7156)
  t277 = extract<63:56>(v7386)
  t278 = extract<55:48>(v7386)
  t279 = extract<47:40>(v7386)
  t280 = extract<39:32>(v7386)
  t281 = extract<31:24>(v7386)
  t282 = extract<23:16>(v7386)
  t283 = extract<15:8>(v7386)
  t284 = extract<63:56>(v8340)
  t285 = extract<55:48>(v8340)
  t286 = extract<47:40>(v8340)
  t287 = extract<39:32>(v8340)
  t288 = extract<63:56>(v7374)
  t289 = extract<55:48>(v7374)
  t290 = extract<47:40>(v7374)
  t291 = extract<39:32>(v7374)
  t292 = extract<31:24>(v7374)
  t293 = extract<23:16>(v7374)
  t294 = extract<15:8>(v7374)
  t295 = extract<63:56>(v8882)
  t296 = extract<55:48>(v8882)
  t297 = extract<47:40>(v8882)
  t298 = extract<39:32>(v8882)
  t299 = extract<63:56>(v8408)
  t300 = extract<55:48>(v8408)
  t301 = extract<47:40>(v8408)
  t302 = extract<39:32>(v8408)
  t303 = extract<31:24>(v8408)
  t304 = extract<23:16>(v8408)
  t305 = extract<15:8>(v8408)
  t306 = extract<63:56>(v8529)
  t307 = extract<55:48>(v8529)
  t308 = extract<47:40>(v8529)
  t309 = extract<39:32>(v8529)
  t310 = extract<31:24>(v8529)
  t311 = extract<23:16>(v8529)
  t312 = extract<15:8>(v8529)
  t313 = extract<63:56>(v9141)
  t314 = extract<55:48>(v9141)
  t315 = extract<47:40>(v9141)
  t316 = extract<39:32>(v9141)
  t317 = extract<31:24>(v9141)
  t318 = extract<23:16>(v9141)
  t319 = extract<15:8>(v9141)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181789bcc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b85b01: mov rbp, rsp
    rbp = v2770;

    // 0x180b85b0b: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b85b16: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b85b1f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b85b28: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180b85b37: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180b85b85: mov rdx, rcx
    rdx = v2913;

    // 0x180b85b88: mov r9, rcx
    r9 = v2913;

    // 0x180b85b92: mov rcx, rdx
    rcx = v2919;

    // 0x180b85ba5: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180b85bb8: add rax, rdx
    rax = v2975;

    // 0x180b85bca: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180b85bd6: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x180b85be5: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x180b85bf4: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180b85c03: mov edx, dword ptr [r12 + 0xf0]
    rdx = t1;

    // 0x180b85c1e: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180b85c26: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x180b85c35: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x180b85c51: mov r8, r9
    r8 = v2917;

    // 0x180b85c54: sub r8, rsi
    r8 = t2;

    // 0x180b85c77: mov rbx, r10
    rbx = v2844;

    // 0x180b85c8f: mov rax, rcx
    rax = v3200;

    // 0x180b85c92: mov r13, rcx
    r13 = v3200;

    // 0x180b85c99: imul rax, r8
    rax = v3126;

    // 0x180b85cab: mov rdi, r10
    rdi = v3221;

    // 0x180b85cae: xor rdi, rdx
    rdi = v3223;

    // 0x180b85cb5: mov rcx, rdi
    rcx = v3234;

    // 0x180b85cbc: mov rax, rdi
    rax = v3234;

    // 0x180b85cd7: mov rdi, r10
    rdi = v3221;

    // 0x180b85cda: xor rdi, rdx
    rdi = v3274;

    // 0x180b85ce1: mov rcx, rdi
    rcx = v3285;

    // 0x180b85ce8: mov r9, rdi
    r9 = v3285;

    // 0x180b85cfc: mov r11, r9
    r11 = v3321;

    // 0x180b85d09: mov rdi, r10
    rdi = v3221;

    // 0x180b85d0c: xor rdi, rdx
    rdi = v3334;

    // 0x180b85d13: mov rcx, rdi
    rcx = v3345;

    // 0x180b85d1a: mov r9, rdi
    r9 = v3345;

    // 0x180b85d3b: mov r15, r11
    r15 = v3332;

    // 0x180b85d73: sub rdi, rsi
    rdi = t3;

    // 0x180b85d78: or r11, rcx
    r11 = v3376;

    // 0x180b85d88: mov r11, r10
    r11 = v3221;

    // 0x180b85d8b: xor r11, r9
    r11 = v3476;

    // 0x180b85d92: mov rcx, r11
    rcx = v3487;

    // 0x180b85d99: mov r14, r11
    r14 = v3487;

    // 0x180b85dc8: add rdx, r8
    rdx = t4;

    // 0x180b85dcb: add rax, rsi
    rax = t5;

    // 0x180b85dce: imul rdi, rcx
    rdi = v3452;

    // 0x180b85dd2: sub rdx, rdi
    rdx = t6;

    // 0x180b85dd5: add rax, rdi
    rax = t7;

    // 0x180b85dd8: imul rdx, r13
    rdx = v3586;

    // 0x180b85ddc: add rax, rdx
    rax = t8;

    // 0x180b85e02: mov r9, r10
    r9 = v3221;

    // 0x180b85e28: mov r8, r10
    r8 = v3221;

    // 0x180b85e2b: mov rsi, r10
    rsi = v3221;

    // 0x180b85e76: mov r12, rdi
    r12 = v3616;

    // 0x180b85e7d: mov rax, rdi
    rax = v3616;

    // 0x180b85e86: mov r15, rax
    r15 = v3839;

    // 0x180b85f45: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3221;

    // 0x180b85f58: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3616;

    // 0x180b85f94: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3839;

    // 0x180b85ff8: or rbx, r13
    rbx = v4428;

    // 0x180b86010: or rbx, rcx
    rbx = v4444;

    // 0x180b8601d: mov rdx, rbx
    rdx = v4460;

    // 0x180b86020: xor rdx, rsi
    rdx = v4467;

    // 0x180b86027: mov rcx, rdx
    rcx = v4478;

    // 0x180b8602e: mov rdi, rdx
    rdi = v4478;

    // 0x180b86045: mov r10, rbx
    r10 = v4460;

    // 0x180b86048: xor r10, r8
    r10 = v4514;

    // 0x180b8604f: mov rcx, r10
    rcx = v4525;

    // 0x180b86056: mov rdx, r10
    rdx = v4525;

    // 0x180b86078: mov r8, rbx
    r8 = v4460;

    // 0x180b8607b: xor r8, rsi
    r8 = v4576;

    // 0x180b86082: mov rcx, r8
    rcx = v4587;

    // 0x180b86089: mov r10, r8
    r10 = v4587;

    // 0x180b860c4: xor rbx, rdi
    rbx = v4659;

    // 0x180b860cb: mov rcx, rbx
    rcx = v4668;

    // 0x180b860d2: mov r8, rbx
    r8 = v4668;

    // 0x180b8610b: mov r8, qword ptr [rbp - 0x18]
    r8 = v3548;

    // 0x180b86112: imul rax, qword ptr [rbp - 0x40]
    rax = v3787;

    // 0x180b8611e: mov rcx, r9
    rcx = v4782;

    // 0x180b8612b: imul rcx, qword ptr [rbp - 0x48]
    rcx = v4796;

    // 0x180b86142: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v2844;

    // 0x180b86166: imul rax, qword ptr [rbp - 0x20]
    rax = t9;

    // 0x180b8616b: add rax, rcx
    rax = t10;

    // 0x180b8617b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2831;

    // 0x180b8618f: mov rsi, rdx
    rsi = v4884;

    // 0x180b8619f: sub rcx, rax
    rcx = t11;

    // 0x180b861ac: add rsi, rcx
    rsi = t12;

    // 0x180b861af: imul rdx, r8
    rdx = v4896;

    // 0x180b861b3: add rsi, rdx
    rsi = t13;

    // 0x180b861b6: mov r11, qword ptr [rbp - 0x58]
    r11 = v2900;

    // 0x180b861be: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2919;

    // 0x180b861c2: sub rcx, rax
    rcx = t14;

    // 0x180b861c5: sub rcx, rsi
    rcx = v4942;

    // 0x180b861c8: mov rdx, rcx
    rdx = v4950;

    // 0x180b861d5: add rcx, rdx
    rcx = t15;

    // 0x180b861d8: add rax, rdi
    rax = t16;

    // 0x180b861db: add rax, rsi
    rax = v4970;

    // 0x180b861de: mov r12, qword ptr [rbp - 0x10]
    r12 = v3178;

    // 0x180b861e6: add rax, rcx
    rax = v4978;

    // 0x180b86204: mov rdx, rdi
    rdx = v4872;

    // 0x180b86217: mov rsi, rcx
    rsi = v5002;

    // 0x180b8621a: mov r10, rcx
    r10 = v5002;

    // 0x180b8621d: xor rsi, rax
    rsi = v5031;

    // 0x180b86224: mov rcx, rsi
    rcx = v5044;

    // 0x180b8622b: mov rdi, rsi
    rdi = v5044;

    // 0x180b86232: shr rdi, cl
    rdi = v5059;

    // 0x180b86242: mov r9, rcx
    r9 = v5075;

    // 0x180b8624c: mov r8, rdi
    r8 = v5092;

    // 0x180b86259: mov rsi, r10
    rsi = v5035;

    // 0x180b8625c: xor rsi, rdx
    rsi = v5098;

    // 0x180b86263: mov rcx, rsi
    rcx = v5109;

    // 0x180b8626a: mov rax, rsi
    rax = v5109;

    // 0x180b86281: mov rdi, r10
    rdi = v5035;

    // 0x180b86284: mov r14, r10
    r14 = v5035;

    // 0x180b86287: xor rdi, rsi
    rdi = v5145;

    // 0x180b8628e: mov rcx, rdi
    rcx = v5158;

    // 0x180b86295: mov r10, rdi
    r10 = v5158;

    // 0x180b862b2: mov rcx, r8
    rcx = v5096;

    // 0x180b862eb: mov rdi, r14
    rdi = v5149;

    // 0x180b862f5: xor rdi, rsi
    rdi = v5273;

    // 0x180b862fc: mov rcx, rdi
    rcx = v5295;

    // 0x180b86303: mov r10, rdi
    r10 = v5295;

    // 0x180b86341: mov rsi, r14
    rsi = v5149;

    // 0x180b86344: xor rsi, rdx
    rsi = v5372;

    // 0x180b8634b: mov rcx, rsi
    rcx = v5383;

    // 0x180b86352: mov rdi, rsi
    rdi = v5383;

    // 0x180b8638b: mov r15, qword ptr [rbp - 0x68]
    r15 = v3221;

    // 0x180b8638f: mov rax, r15
    rax = v5460;

    // 0x180b86392: xor rax, rdi
    rax = v5458;

    // 0x180b86399: mov rcx, rax
    rcx = v5471;

    // 0x180b863a0: mov rdx, rax
    rdx = v5471;

    // 0x180b863b7: mov r10, r15
    r10 = v5460;

    // 0x180b863ba: xor r10, rsi
    r10 = v5507;

    // 0x180b863c1: mov rcx, r10
    rcx = v5518;

    // 0x180b863c8: mov rax, r10
    rax = v5518;

    // 0x180b863ea: mov rdi, r15
    rdi = v5460;

    // 0x180b863ed: xor rdi, rsi
    rdi = v5569;

    // 0x180b863f4: mov rcx, rdi
    rcx = v5580;

    // 0x180b863fb: mov r10, rdi
    r10 = v5580;

    // 0x180b86412: mov r14, rcx
    r14 = v5611;

    // 0x180b86433: mov r10, rcx
    r10 = v5651;

    // 0x180b86447: mov rsi, r15
    rsi = v5460;

    // 0x180b8644a: xor rsi, rdx
    rsi = v5671;

    // 0x180b86451: mov rcx, rsi
    rcx = v5682;

    // 0x180b86458: mov rdi, rsi
    rdi = v5682;

    // 0x180b86479: mov rsi, rax
    rsi = v5731;

    // 0x180b8649b: sub rdi, r13
    rdi = v5775;

    // 0x180b8649e: mov r12, rbx
    r12 = v4823;

    // 0x180b864ad: mov rcx, r11
    rcx = v4934;

    // 0x180b864b2: mov r11, rdx
    r11 = v5804;

    // 0x180b864b9: mov rax, r10
    rax = v5658;

    // 0x180b864cd: mov r8, rax
    r8 = v5851;

    // 0x180b864d7: mov r10, rcx
    r10 = v5802;

    // 0x180b864e4: mov rdx, r15
    rdx = v5460;

    // 0x180b864e7: xor rdx, rax
    rdx = v5873;

    // 0x180b864ee: mov rcx, rdx
    rcx = v5884;

    // 0x180b864f5: mov rsi, rdx
    rsi = v5884;

    // 0x180b864ff: mov r9, qword ptr [rbp - 0x18]
    r9 = v3548;

    // 0x180b8651c: mov rax, r8
    rax = v5858;

    // 0x180b8651f: or rax, r11
    rax = v5811;

    // 0x180b86532: mov rax, rsi
    rax = v5944;

    // 0x180b86535: sub rax, r14
    rax = v5999;

    // 0x180b8654f: mov rax, qword ptr [rbp - 0x70]
    rax = v3074;

    // 0x180b86553: mov rsi, rax
    rsi = v6021;

    // 0x180b8655d: mov rcx, rsi
    rcx = v6032;

    // 0x180b86564: mov r10, rsi
    r10 = v6032;

    // 0x180b86578: mov rbx, rax
    rbx = v6021;

    // 0x180b8657b: mov r15, rax
    r15 = v6021;

    // 0x180b86585: mov rcx, rbx
    rcx = v6074;

    // 0x180b8658c: mov rax, rbx
    rax = v6074;

    // 0x180b865be: mov r10, r15
    r10 = v6065;

    // 0x180b865c8: mov rcx, r10
    rcx = v6152;

    // 0x180b865cf: mov r11, r10
    r11 = v6152;

    // 0x180b865f0: mov rsi, rdi
    rsi = v6011;

    // 0x180b86601: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3178;

    // 0x180b86608: add r14, rsi
    r14 = v6210;

    // 0x180b86615: sub r10, r14
    r10 = v6244;

    // 0x180b8663a: mov r11, r15
    r11 = v6065;

    // 0x180b86644: mov rcx, r11
    rcx = v6299;

    // 0x180b8664b: mov rbx, r11
    rbx = v6299;

    // 0x180b86676: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5202;

    // 0x180b8668c: mov rdi, rsi
    rdi = v6375;

    // 0x180b8669d: mov rsi, r15
    rsi = v6065;

    // 0x180b866a7: mov rcx, rsi
    rcx = v6406;

    // 0x180b866ae: mov r9, rsi
    r9 = v6406;

    // 0x180b866c2: add r14, r10
    r14 = v6275;

    // 0x180b866c5: sub r9, r14
    r9 = v6446;

    // 0x180b866e2: mov r8, r12
    r8 = v5785;

    // 0x180b866fd: mov r12, qword ptr [rbp - 0x20]
    r12 = v2805;

    // 0x180b86701: imul rcx, r12
    rcx = t17;

    // 0x180b86705: mov rdi, rcx
    rdi = v6517;

    // 0x180b86708: shr rdi, 0x34
    rdi = t18;

    // 0x180b8671a: mov rdx, rcx
    rdx = v6517;

    // 0x180b8671d: shr rdx, 0x1a
    rdx = t19;

    // 0x180b86726: mov ebx, edx
    rbx = t20;

    // 0x180b86728: and ebx, esi
    rbx = t21;

    // 0x180b8672a: lea r15d, [r11 + rcx]
    r15 = t22;

    // 0x180b8672e: and ecx, esi
    rcx = t23;

    // 0x180b86730: and r15d, esi
    r15 = t24;

    // 0x180b86739: seta r11b
    r11 = t25;

    // 0x180b8673d: add r9d, r11d
    r9 = t26;

    // 0x180b86740: add edx, r9d
    rdx = t27;

    // 0x180b86743: and esi, edx
    rsi = t28;

    // 0x180b86749: seta al
    rax = t29;

    // 0x180b86751: sete cl
    rcx = t30;

    // 0x180b86754: and ecx, r11d
    rcx = t31;

    // 0x180b86757: or ecx, eax
    rcx = t32;

    // 0x180b86759: add ecx, edi
    rcx = t33;

    // 0x180b86760: setne al
    rax = t34;

    // 0x180b86763: lea esi, [rax + rdx]
    rsi = t35;

    // 0x180b86771: sete dil
    rdi = t36;

    // 0x180b86775: setne r11b
    r11 = t37;

    // 0x180b86779: and edi, eax
    rdi = t38;

    // 0x180b8677b: or r11d, edi
    r11 = t39;

    // 0x180b86795: add r9, r12
    r9 = t40;

    // 0x180b86798: add r9, rax
    r9 = t41;

    // 0x180b8679b: lea eax, [r11 + rcx]
    rax = t42;

    // 0x180b8679f: dec eax
    rax = t43;

    // 0x180b867a1: shr eax, 0xb
    rax = t44;

    // 0x180b867a4: and eax, 1
    rax = t45;

    // 0x180b867a7: shr r9, 0x3f
    r9 = t46;

    // 0x180b867ab: mov ebx, r9d
    rbx = t47;

    // 0x180b867ae: and bl, al
    rbx = t48;

    // 0x180b867b0: xor bl, al
    rbx = t49;

    // 0x180b867b2: shl rdx, 0x1a
    rdx = t50;

    // 0x180b867b6: or r15, rdx
    r15 = t51;

    // 0x180b867c3: and rdx, r15
    rdx = t52;

    // 0x180b867c6: shl rcx, 0x34
    rcx = t53;

    // 0x180b867ca: or rdx, rcx
    rdx = t54;

    // 0x180b867d7: mov rax, rdx
    rax = v6860;

    // 0x180b867da: xor rax, rsi
    rax = t55;

    // 0x180b867dd: imul rax, rsi
    rax = t56;

    // 0x180b867e1: mov rcx, rax
    rcx = v6878;

    // 0x180b867e4: shr rcx, 0x3c
    rcx = t57;

    // 0x180b867e8: mov r15, rax
    r15 = v6878;

    // 0x180b867eb: shr r15, 0x20
    r15 = t58;

    // 0x180b867ef: shr r15, cl
    r15 = t59;

    // 0x180b867f2: xor r15, rax
    r15 = t60;

    // 0x180b867ff: mov r11, rdx
    r11 = v6860;

    // 0x180b86802: xor r11, rdi
    r11 = t61;

    // 0x180b86805: imul r11, rdi
    r11 = t62;

    // 0x180b86809: mov rcx, r11
    rcx = v6925;

    // 0x180b8680c: shr rcx, 0x3c
    rcx = t63;

    // 0x180b86810: mov rax, r11
    rax = v6925;

    // 0x180b86813: shr rax, 0x20
    rax = t64;

    // 0x180b86817: shr rax, cl
    rax = t65;

    // 0x180b8681a: imul r15, rsi
    r15 = t66;

    // 0x180b8681e: xor rax, r11
    rax = t67;

    // 0x180b86821: imul rax, rdi
    rax = t68;

    // 0x180b86825: xor rax, r15
    rax = t69;

    // 0x180b86832: mov rdi, rdx
    rdi = v6860;

    // 0x180b86835: xor rdi, rsi
    rdi = t70;

    // 0x180b86838: imul rdi, rsi
    rdi = t71;

    // 0x180b8683c: mov rcx, rdi
    rcx = v6987;

    // 0x180b8683f: shr rcx, 0x3c
    rcx = t72;

    // 0x180b86843: mov r11, rdi
    r11 = v6987;

    // 0x180b86846: shr r11, 0x20
    r11 = t73;

    // 0x180b8684a: shr r11, cl
    r11 = t74;

    // 0x180b86857: xor rcx, rax
    rcx = t75;

    // 0x180b8685a: xor r11, rdi
    r11 = t76;

    // 0x180b8685d: imul r11, rsi
    r11 = t77;

    // 0x180b86861: xor r11, r15
    r11 = t78;

    // 0x180b8686e: xor rax, r11
    rax = t79;

    // 0x180b86871: or rax, rcx
    rax = t80;

    // 0x180b8687e: xor rdx, rsi
    rdx = t81;

    // 0x180b86881: imul rdx, rsi
    rdx = t82;

    // 0x180b86885: mov rcx, rdx
    rcx = v7068;

    // 0x180b86888: shr rcx, 0x3c
    rcx = t83;

    // 0x180b8688c: mov rdi, rdx
    rdi = v7068;

    // 0x180b8688f: shr rdi, 0x20
    rdi = t84;

    // 0x180b86893: shr rdi, cl
    rdi = t85;

    // 0x180b86896: xor rdi, rdx
    rdi = t86;

    // 0x180b86899: imul rdi, rsi
    rdi = t87;

    // 0x180b8689d: xor rdi, r15
    rdi = t88;

    // 0x180b868aa: xor rcx, rdi
    rcx = t89;

    // 0x180b868ad: or rcx, rax
    rcx = t90;

    // 0x180b868b0: not bl
    rbx = t91;

    // 0x180b868b2: setne al
    rax = t92;

    // 0x180b868b5: and al, bl
    rax = t93;

    // 0x180b868b7: and r9b, al
    r9 = t94;

    // 0x180b868ba: xor r9b, al
    r9 = t95;

    // 0x180b868bd: movzx eax, r9b
    rax = t96;

    // 0x180b868c4: mov rdx, rax
    rdx = v7160;

    // 0x180b868c7: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6500;

    // 0x180b868ce: add r14, rcx
    r14 = v7169;

    // 0x180b868db: sub rax, r14
    rax = v7179;

    // 0x180b868de: add r13, qword ptr [rbp - 0xc8]
    r13 = v2792;

    // 0x180b868e5: add r13, qword ptr [rbp - 0x78]
    r13 = v7189;

    // 0x180b868e9: add r13, qword ptr [rbp - 0xe8]
    r13 = v7197;

    // 0x180b868f0: add r13, r10
    r13 = v7205;

    // 0x180b868f3: add r13, rcx
    r13 = v7213;

    // 0x180b86907: mov rdi, rdx
    rdi = v7167;

    // 0x180b8690e: add rcx, rax
    rcx = v7231;

    // 0x180b86923: mov rsi, r12
    rsi = v6515;

    // 0x180b86926: imul rcx, r12
    rcx = t97;

    // 0x180b8692a: add rcx, rax
    rcx = t98;

    // 0x180b8693b: mov r15, qword ptr [rbp - 0x38]
    r15 = v6375;

    // 0x180b8693f: or r12, r15
    r12 = v7304;

    // 0x180b86942: imul r12, rcx
    r12 = v7285;

    // 0x180b86946: mov rcx, rsi
    rcx = v7279;

    // 0x180b86953: imul rsi, rdx
    rsi = t99;

    // 0x180b86957: sub rsi, r12
    rsi = t100;

    // 0x180b8695a: add rsi, rdx
    rsi = t101;

    // 0x180b86967: imul rcx, rdx
    rcx = t102;

    // 0x180b8696b: add r12, rcx
    r12 = t103;

    // 0x180b8696e: add r12, rdx
    r12 = t104;

    // 0x180b86975: add r12, rsi
    r12 = v7362;

    // 0x180b86978: mov rax, qword ptr [rbp - 0x30]
    rax = v2818;

    // 0x180b8697c: mov r13, qword ptr [rbp - 0x70]
    r13 = v3074;

    // 0x180b86980: sub rax, r13
    rax = t105;

    // 0x180b86987: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5753;

    // 0x180b86994: mov rax, qword ptr [rbp - 0x48]
    rax = v4808;

    // 0x180b869cb: mov r10, r8
    r10 = v7502;

    // 0x180b869d2: or rdx, r10
    rdx = v7512;

    // 0x180b86a15: lea rsi, [rcx + r13]
    rsi = v7384;

    // 0x180b86a1c: add rdx, r8
    rdx = v7616;

    // 0x180b86a24: mov rax, qword ptr [rbp - 0x68]
    rax = v3221;

    // 0x180b86a62: mov r11, r10
    r11 = v7725;

    // 0x180b86a69: or r8, r11
    r8 = v7735;

    // 0x180b86a6c: mov rax, qword ptr [rbp - 0x128]
    rax = v3640;

    // 0x180b86aa3: mov r11, r9
    r11 = v7605;

    // 0x180b86aa6: or r8, rdi
    r8 = v7821;

    // 0x180b86aa9: mov rax, qword ptr [rbp - 0x30]
    rax = v7386;

    // 0x180b86aad: sub rax, rcx
    rax = v7844;

    // 0x180b86ab3: lea rdi, [rsi + rdx]
    rdi = v7614;

    // 0x180b86ab7: sub r8, rdx
    r8 = v7854;

    // 0x180b86aba: sub rax, rdx
    rax = v7846;

    // 0x180b86abd: mov r13, qword ptr [rbp - 0xf0]
    r13 = v5851;

    // 0x180b86ac8: add rdi, r8
    rdi = v7862;

    // 0x180b86acb: sub rax, r8
    rax = v7872;

    // 0x180b86ace: or r15, qword ptr [rbp - 0x58]
    r15 = v6262;

    // 0x180b86ad6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7167;

    // 0x180b86ada: or rcx, r15
    rcx = v7902;

    // 0x180b86ae1: or rcx, qword ptr [rbp - 0x18]
    rcx = v5915;

    // 0x180b86ae9: add rax, rdi
    rax = v7886;

    // 0x180b86af0: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5731;

    // 0x180b86afe: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3008;

    // 0x180b86b05: mov r8, qword ptr [rbp - 0x118]
    r8 = v5149;

    // 0x180b86b0c: sub rdx, r8
    rdx = v7979;

    // 0x180b86b29: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4756;

    // 0x180b86b4d: or r9, rcx
    r9 = v7940;

    // 0x180b86b54: add r9, r8
    r9 = v7981;

    // 0x180b86b57: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3021;

    // 0x180b86b5e: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3061;

    // 0x180b86b65: sub rdx, rsi
    rdx = t106;

    // 0x180b86b68: mov rdi, qword ptr [rbp - 0x28]
    rdi = v5753;

    // 0x180b86b70: add rsi, rdi
    rsi = v8082;

    // 0x180b86b73: mov r8, qword ptr [rbp - 0x88]
    r8 = v4193;

    // 0x180b86b87: mov r14, qword ptr [rbp - 0x138]
    r14 = v4212;

    // 0x180b86b91: mov rax, qword ptr [rbp - 0x130]
    rax = v4253;

    // 0x180b86ba4: or r8, rax
    r8 = v8118;

    // 0x180b86bc5: mov rax, r11
    rax = v7835;

    // 0x180b86bcb: or r8, r10
    r8 = v8199;

    // 0x180b86bce: mov r10, qword ptr [rbp - 0x140]
    r10 = v4282;

    // 0x180b86bd9: mov r11, r14
    r11 = v8125;

    // 0x180b86bdc: or r11, r10
    r11 = v8215;

    // 0x180b86bea: or r11, r10
    r11 = v8233;

    // 0x180b86bed: mov rax, rdx
    rax = v8084;

    // 0x180b86bf0: sub rax, rdi
    rax = v8254;

    // 0x180b86bf3: mov rdx, rsi
    rdx = v8098;

    // 0x180b86bf6: mov rsi, r8
    rsi = v8206;

    // 0x180b86bf9: sub rsi, rdx
    rsi = t107;

    // 0x180b86bfc: mov r8, qword ptr [rbp - 0x40]
    r8 = v5804;

    // 0x180b86c04: mov rdi, r11
    rdi = v8247;

    // 0x180b86c07: sub rdi, rdx
    rdi = t108;

    // 0x180b86c0a: add rdx, rsi
    rdx = v8264;

    // 0x180b86c0d: sub rdi, rsi
    rdi = v8284;

    // 0x180b86c10: sub rax, rsi
    rax = v8256;

    // 0x180b86c17: add rdx, rdi
    rdx = v8292;

    // 0x180b86c1a: sub rax, rdi
    rax = v8308;

    // 0x180b86c21: add rax, rdx
    rax = v8320;

    // 0x180b86c35: mov rax, qword ptr [rbp - 0xb0]
    rax = v2844;

    // 0x180b86c4b: mov rax, qword ptr [rbp - 0x168]
    rax = v3034;

    // 0x180b86c52: imul rbx, rax
    rbx = t109;

    // 0x180b86c5c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4808;

    // 0x180b86c68: add rbx, rax
    rbx = v8374;

    // 0x180b86c6b: mov rax, qword ptr [rbp - 0x170]
    rax = v3047;

    // 0x180b86c72: sub rdx, rax
    rdx = t110;

    // 0x180b86c75: mov r10, qword ptr [rbp - 0x68]
    r10 = v3221;

    // 0x180b86c79: mov r15, r10
    r15 = v8426;

    // 0x180b86c83: add rax, rdx
    rax = v8416;

    // 0x180b86c86: sub r15, rax
    r15 = t111;

    // 0x180b86c8d: mov rcx, r10
    rcx = v8426;

    // 0x180b86c90: mov rsi, r10
    rsi = v8426;

    // 0x180b86c93: sub rcx, rax
    rcx = t111;

    // 0x180b86c96: add rax, r15
    rax = v8441;

    // 0x180b86c99: sub rcx, r15
    rcx = v8465;

    // 0x180b86c9c: add r15, rdx
    r15 = v8437;

    // 0x180b86ca4: add rax, rcx
    rax = v8473;

    // 0x180b86ca7: add r15, rcx
    r15 = v8497;

    // 0x180b86cb2: add r15, rax
    r15 = v8501;

    // 0x180b86cb5: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2831;

    // 0x180b86cbc: mov rcx, r8
    rcx = v8537;

    // 0x180b86cdd: mov r14, r10
    r14 = v8426;

    // 0x180b86ce0: xor r14, rdi
    r14 = v8567;

    // 0x180b86ce7: mov rcx, r14
    rcx = v8578;

    // 0x180b86cee: mov r10, r14
    r10 = v8578;

    // 0x180b86d05: mov rax, rsi
    rax = v8463;

    // 0x180b86d08: xor rax, r14
    rax = v8614;

    // 0x180b86d0f: mov rcx, rax
    rcx = v8625;

    // 0x180b86d16: mov r13, rax
    r13 = v8625;

    // 0x180b86d63: mov r13, r8
    r13 = v8537;

    // 0x180b86d6a: mov rdi, rax
    rdi = v8687;

    // 0x180b86d9b: mov rsi, qword ptr [rbp - 0x160]
    rsi = v2673;

    // 0x180b86da2: mov r14, qword ptr [rbp - 0x78]
    r14 = v7256;

    // 0x180b86dad: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7951;

    // 0x180b86db9: mov rdx, qword ptr [rbp - 0x90]
    rdx = v8340;

    // 0x180b86dce: seta dl
    rdx = t112;

    // 0x180b86dd8: mov r9, rsi
    r9 = v8832;

    // 0x180b86de2: sete bl
    rbx = t113;

    // 0x180b86e03: or rcx, rax
    rcx = v8954;

    // 0x180b86e14: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3074;

    // 0x180b86e1b: sub rax, r11
    rax = v8985;

    // 0x180b86e1e: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5915;

    // 0x180b86e26: add rax, r11
    rax = v8695;

    // 0x180b86e37: add rdx, rax
    rdx = v8983;

    // 0x180b86e3a: sub rcx, rax
    rcx = v9017;

    // 0x180b86e45: add rdx, rax
    rdx = v9021;

    // 0x180b86e48: sub rcx, rax
    rcx = v9029;

    // 0x180b86e4b: mov r11, qword ptr [rbp - 0x10]
    r11 = v7167;

    // 0x180b86e53: add rcx, rdx
    rcx = v9049;

    // 0x180b86e6f: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3089;

    // 0x180b86e76: sub rax, rcx
    rax = v9092;

    // 0x180b86e7d: add rax, rcx
    rax = v9096;

    // 0x180b86e91: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3102;

    // 0x180b86e98: imul rax, rcx
    rax = t114;

    // 0x180b86ea1: add rax, rcx
    rax = v9131;

    // 0x180b86eab: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5219;

    // 0x180b86eb2: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5944;

    // 0x180b86ecd: add rax, rcx
    rax = v9160;

    // 0x180b86edd: mov r10, qword ptr [rbp - 0x58]
    r10 = v6262;

    // 0x180b86ee5: add rcx, rax
    rcx = v9186;

    // 0x180b86f0d: add rdx, rax
    rdx = v9238;

    // 0x180b86f21: mov r8, qword ptr [rbp - 0x28]
    r8 = v5753;

    // 0x180b86f25: mov rdx, r8
    rdx = v9271;

    // 0x180b86f2c: add rdx, qword ptr [rbp - 0x188]
    rdx = v2958;

    // 0x180b86f4b: add rax, r8
    rax = v9293;

    // 0x180b86f53: sub r8, rax
    r8 = v9289;

    // 0x180b86f60: add rsi, r8
    rsi = v9315;

    // 0x180b86f67: sub r8, rsi
    r8 = v9307;

    // 0x180b86f6a: add rcx, r8
    rcx = v9269;

    // 0x180b86f71: sub r8, rcx
    r8 = v9329;

    // 0x180b86f7e: add rdi, r8
    rdi = v9357;

    // 0x180b86f86: sub r8, rdi
    r8 = v9349;

    // 0x180b86f89: mov r10, r8
    r10 = v9371;

    // 0x180b86f96: add r8, r10
    r8 = v9381;

    // 0x180b86f9d: add rax, rdx
    rax = v9279;

    // 0x180b86fa0: add rax, rsi
    rax = v9395;

    // 0x180b86fa3: add rax, rcx
    rax = v9403;

    // 0x180b86fa6: add rax, rdi
    rax = v9411;

    // 0x180b86fa9: add rax, r8
    rax = v9419;

    // 0x180b86fbc: mov r12, r9
    r12 = v8919;

    // 0x180b86fc6: pop rbp
    rbp = v2057;

    // 0x1803ddf03: mov rsp, r12
    rsp = v9453;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7374;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8858;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8072;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8882;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8408;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v8529;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9071;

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
    rax = v9110;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9141;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803ddf13: call qword ptr [rip - 0xad0d1]
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t115;
    *(uint8_t*)0x7fff001fee4e = t116;
    *(uint8_t*)0x7fff001fee4d = t117;
    *(uint8_t*)0x7fff001fee4c = t118;
    *(uint8_t*)0x7fff001fee4b = t119;
    *(uint8_t*)0x7fff001fee4a = t120;
    *(uint8_t*)0x7fff001fee49 = t121;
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
    *(uint8_t*)0x7fff001fee7f = t122;
    *(uint8_t*)0x7fff001fee7e = t123;
    *(uint8_t*)0x7fff001fee7d = t124;
    *(uint8_t*)0x7fff001fee7c = t125;
    *(uint8_t*)0x7fff001fee7b = t126;
    *(uint8_t*)0x7fff001fee7a = t127;
    *(uint8_t*)0x7fff001fee79 = t128;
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
    *(uint8_t*)0x7fff001fee27 = t129;
    *(uint8_t*)0x7fff001fee26 = t130;
    *(uint8_t*)0x7fff001fee25 = t131;
    *(uint8_t*)0x7fff001fee24 = t132;
    *(uint8_t*)0x7fff001fee23 = t133;
    *(uint8_t*)0x7fff001fee22 = t134;
    *(uint8_t*)0x7fff001fee21 = t135;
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
    *(uint8_t*)0x7fff001feebf = t136;
    *(uint8_t*)0x7fff001feebe = t137;
    *(uint8_t*)0x7fff001feebd = t138;
    *(uint8_t*)0x7fff001feebc = t139;
    *(uint8_t*)0x7fff001feebb = t140;
    *(uint8_t*)0x7fff001feeba = t141;
    *(uint8_t*)0x7fff001feeb9 = t142;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t143;
    *(uint8_t*)0x7fff001feec6 = t144;
    *(uint8_t*)0x7fff001feec5 = t145;
    *(uint8_t*)0x7fff001feec4 = t146;
    *(uint8_t*)0x7fff001feec3 = t147;
    *(uint8_t*)0x7fff001feec2 = t148;
    *(uint8_t*)0x7fff001feec1 = t149;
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
    *(uint8_t*)0x7fff001feee7 = t150;
    *(uint8_t*)0x7fff001feee6 = t151;
    *(uint8_t*)0x7fff001feee5 = t152;
    *(uint8_t*)0x7fff001feee4 = t153;
    *(uint8_t*)0x7fff001feee3 = t154;
    *(uint8_t*)0x7fff001feee2 = t155;
    *(uint8_t*)0x7fff001feee1 = t156;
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
    *(uint8_t*)0x7fff001feeff = t157;
    *(uint8_t*)0x7fff001feefe = t158;
    *(uint8_t*)0x7fff001feefd = t159;
    *(uint8_t*)0x7fff001feefc = t160;
    *(uint8_t*)0x7fff001feefb = t161;
    *(uint8_t*)0x7fff001feefa = t162;
    *(uint8_t*)0x7fff001feef9 = t163;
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
    *(uint8_t*)0x7fff001fef0f = t164;
    *(uint8_t*)0x7fff001fef0e = t165;
    *(uint8_t*)0x7fff001fef0d = t166;
    *(uint8_t*)0x7fff001fef0c = t167;
    *(uint8_t*)0x7fff001fef0b = t168;
    *(uint8_t*)0x7fff001fef0a = t169;
    *(uint8_t*)0x7fff001fef09 = t170;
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
    *(uint8_t*)0x7fff001fef37 = t171;
    *(uint8_t*)0x7fff001fef36 = t172;
    *(uint8_t*)0x7fff001fef35 = t173;
    *(uint8_t*)0x7fff001fef34 = t174;
    *(uint8_t*)0x7fff001fef33 = t175;
    *(uint8_t*)0x7fff001fef32 = t176;
    *(uint8_t*)0x7fff001fef31 = t177;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t178;
    *(uint8_t*)0x7fff001fef66 = t179;
    *(uint8_t*)0x7fff001fef65 = t180;
    *(uint8_t*)0x7fff001fef64 = t181;
    *(uint8_t*)0x7fff001fef63 = t182;
    *(uint8_t*)0x7fff001fef62 = t183;
    *(uint8_t*)0x7fff001fef61 = t184;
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
    *(uint8_t*)0x7fff001fef7f = t185;
    *(uint8_t*)0x7fff001fef7e = t186;
    *(uint8_t*)0x7fff001fef7d = t187;
    *(uint8_t*)0x7fff001fef7c = t188;
    *(uint8_t*)0x7fff001fef7b = t189;
    *(uint8_t*)0x7fff001fef7a = t190;
    *(uint8_t*)0x7fff001fef79 = t191;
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
    *(uint8_t*)0x7fff001fefbf = t192;
    *(uint8_t*)0x7fff001fefbe = t193;
    *(uint8_t*)0x7fff001fefbd = t194;
    *(uint8_t*)0x7fff001fefbc = t195;
    *(uint8_t*)0x7fff001fefbb = t196;
    *(uint8_t*)0x7fff001fefba = t197;
    *(uint8_t*)0x7fff001fefb9 = t198;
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

    // 0x1803b299a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181789bdd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181789bee: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b85b00: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b85b0f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x85;
    *(uint8_t*)0x7fff001fed6e = 0xb2;
    *(uint8_t*)0x7fff001fed6d = 0x3e;
    *(uint8_t*)0x7fff001fed6c = 0x49;
    *(uint8_t*)0x7fff001fed6b = 0x6b;
    *(uint8_t*)0x7fff001fed6a = 0x55;
    *(uint8_t*)0x7fff001fed69 = 0x1e;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x180b85b1b: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t199;
    *(uint8_t*)0x7fff001fee16 = t200;
    *(uint8_t*)0x7fff001fee15 = t201;
    *(uint8_t*)0x7fff001fee14 = t202;
    *(uint8_t*)0x7fff001fee13 = t203;
    *(uint8_t*)0x7fff001fee12 = t204;
    *(uint8_t*)0x7fff001fee11 = t205;
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x180b85b24: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t206;
    *(uint8_t*)0x7fff001fee06 = t207;
    *(uint8_t*)0x7fff001fee05 = t208;
    *(uint8_t*)0x7fff001fee04 = t209;
    *(uint8_t*)0x7fff001fee03 = t210;
    *(uint8_t*)0x7fff001fee02 = t211;
    *(uint8_t*)0x7fff001fee01 = t212;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x180b85b30: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x180b85b58: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf1b1b33aa90db91;

    // 0x180b85b61: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x180b85b73: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcf1b1b33aa90db92;

    // 0x180b85b7a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v2900;

    // 0x180b85b8e: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2919;

    // 0x180b85baa: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x7f;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xb6;
    *(uint64_t*)0x7fff001feca8 = v2958;

    // 0x180b85bcf: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t213;
    *(uint8_t*)0x7fff001fece6 = t214;
    *(uint8_t*)0x7fff001fece5 = t215;
    *(uint8_t*)0x7fff001fece4 = t216;
    *(uint8_t*)0x7fff001fece3 = t217;
    *(uint8_t*)0x7fff001fece2 = t218;
    *(uint8_t*)0x7fff001fece1 = t219;
    *(uint64_t*)0x7fff001fece0 = v3008;

    // 0x180b85bde: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t220;
    *(uint8_t*)0x7fff001feda6 = t221;
    *(uint8_t*)0x7fff001feda5 = t222;
    *(uint8_t*)0x7fff001feda4 = t223;
    *(uint8_t*)0x7fff001feda3 = t224;
    *(uint8_t*)0x7fff001feda2 = t225;
    *(uint8_t*)0x7fff001feda1 = t226;
    *(uint64_t*)0x7fff001feda0 = v3021;

    // 0x180b85bed: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t227;
    *(uint8_t*)0x7fff001fecce = t228;
    *(uint8_t*)0x7fff001feccd = t229;
    *(uint8_t*)0x7fff001feccc = t230;
    *(uint8_t*)0x7fff001feccb = t231;
    *(uint8_t*)0x7fff001fecca = t232;
    *(uint8_t*)0x7fff001fecc9 = t233;
    *(uint64_t*)0x7fff001fecc8 = v3034;

    // 0x180b85bfc: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t234;
    *(uint8_t*)0x7fff001fecc6 = t235;
    *(uint8_t*)0x7fff001fecc5 = t236;
    *(uint8_t*)0x7fff001fecc4 = t237;
    *(uint8_t*)0x7fff001fecc3 = t238;
    *(uint8_t*)0x7fff001fecc2 = t239;
    *(uint8_t*)0x7fff001fecc1 = t240;
    *(uint64_t*)0x7fff001fecc0 = v3047;

    // 0x180b85c03: mov edx, dword ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t241;

    // 0x180b85c0b: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t242;
    *(uint8_t*)0x7fff001fecde = t243;
    *(uint8_t*)0x7fff001fecdd = t244;
    *(uint8_t*)0x7fff001fecdc = t245;
    *(uint8_t*)0x7fff001fecdb = t175;
    *(uint8_t*)0x7fff001fecda = t176;
    *(uint8_t*)0x7fff001fecd9 = t177;
    *(uint64_t*)0x7fff001fecd8 = v3061;

    // 0x180b85c1a: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v3074;

    // 0x180b85c2e: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3089;

    // 0x180b85c3d: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t246;
    *(uint8_t*)0x7fff001fecb6 = t247;
    *(uint8_t*)0x7fff001fecb5 = t248;
    *(uint8_t*)0x7fff001fecb4 = t249;
    *(uint8_t*)0x7fff001fecb3 = t250;
    *(uint8_t*)0x7fff001fecb2 = t251;
    *(uint8_t*)0x7fff001fecb1 = t252;
    *(uint64_t*)0x7fff001fecb0 = v3102;

    // 0x180b85c4e: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x3;
    *(uint8_t*)0x7fff001ff071 = 0x1;
    *(uint8_t*)0x7fff001ff070 = 0x10;
    *(uint32_t*)0x7fff001ff070 = 0x30110;

    // 0x180b85c61: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa22631766ec63fc3;

    // 0x180b85c74: cmp r10, rax
    *(bytes<0>*)<sym> = 0xa22631766ec63fc4;

    // 0x180b85c7a: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x57;
    *(uint8_t*)0x7fff001fed86 = 0xea;
    *(uint8_t*)0x7fff001fed85 = 0x9f;
    *(uint8_t*)0x7fff001fed84 = 0xcc;
    *(uint8_t*)0x7fff001fed83 = 0x4a;
    *(uint8_t*)0x7fff001fed82 = 0x98;
    *(uint8_t*)0x7fff001fed81 = 0x62;
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x180b85c84: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3178;

    // 0x180b85c95: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3200;

    // 0x180b85d3e: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v3332;

    // 0x180b85db7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85dc4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3548;

    // 0x180b85e11: cmp r13d, r11d
    *(bytes<0>*)<sym> = 0xe0000008;

    // 0x180b85e2e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3221;

    // 0x180b85e36: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xe0000001;

    // 0x180b85e64: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3787;

    // 0x180b85e68: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x180b85e6f: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v3616;

    // 0x180b85e89: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3839;

    // 0x180b85e97: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180b85e9e: mov dword ptr [rbp - 4], ecx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x180b85ead: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85eb6: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85ec9: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3640;

    // 0x180b85ee0: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85ee7: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85ef6: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85f22: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85f2c: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85f4f: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85f61: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4193;

    // 0x180b85f71: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4212;

    // 0x180b85f7b: cmp dword ptr [rbp - 4], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85f8b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4253;

    // 0x180b85f9d: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4282;

    // 0x180b85fa7: mov dword ptr [rbp - 0xa0], edx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180b85fad: cmp dword ptr [rbp - 0x50], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85fb3: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85fc6: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b85fd9: mov dword ptr [rbp - 0x9c], r8d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x180b86107: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4756;

    // 0x180b86134: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4808;

    // 0x180b862ae: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5202;

    // 0x180b862b8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xaa;
    *(uint8_t*)0x7fff001fecee = 0x3c;
    *(uint8_t*)0x7fff001feced = 0x92;
    *(uint8_t*)0x7fff001fecec = 0x6f;
    *(uint8_t*)0x7fff001feceb = 0x4f;
    *(uint8_t*)0x7fff001fecea = 0x6;
    *(uint8_t*)0x7fff001fece9 = 0x92;
    *(uint64_t*)0x7fff001fece8 = v5219;

    // 0x180b862db: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4a1acb9d7597df1a;

    // 0x180b862ee: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5149;

    // 0x180b86321: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5d5b7676bd1dcaf9;

    // 0x180b86331: mov dword ptr [rbp - 0x98], ecx
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed98 = 0x0;
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180b86372: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x41bfe05d822691a5;

    // 0x180b8637b: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x180b86415: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x8b;
    *(uint8_t*)0x7fff001fed36 = 0xd1;
    *(uint8_t*)0x7fff001fed35 = 0x88;
    *(uint8_t*)0x7fff001fed34 = 0xae;
    *(uint8_t*)0x7fff001fed33 = 0x6c;
    *(uint8_t*)0x7fff001fed32 = 0xf5;
    *(uint8_t*)0x7fff001fed31 = 0xad;
    *(uint64_t*)0x7fff001fed30 = v5611;

    // 0x180b86436: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x61;
    *(uint8_t*)0x7fff001fed2e = 0x45;
    *(uint8_t*)0x7fff001fed2d = 0xc7;
    *(uint8_t*)0x7fff001fed2c = 0xfb;
    *(uint8_t*)0x7fff001fed2b = 0x33;
    *(uint8_t*)0x7fff001fed2a = 0xd5;
    *(uint8_t*)0x7fff001fed29 = 0xe4;
    *(uint64_t*)0x7fff001fed28 = v5651;

    // 0x180b8647c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x14;
    *(uint8_t*)0x7fff001fed3e = 0x55;
    *(uint8_t*)0x7fff001fed3d = 0x77;
    *(uint8_t*)0x7fff001fed3c = 0xa8;
    *(uint8_t*)0x7fff001fed3b = 0x4a;
    *(uint8_t*)0x7fff001fed3a = 0xbb;
    *(uint8_t*)0x7fff001fed39 = 0x8e;
    *(uint64_t*)0x7fff001fed38 = v5731;

    // 0x180b86489: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5753;

    // 0x180b864a7: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee2c = 0x2a;

    // 0x180b864b5: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5804;

    // 0x180b864d0: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5851;

    // 0x180b86506: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5915;

    // 0x180b86515: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x86;
    *(uint8_t*)0x7fff001fed16 = 0xe6;
    *(uint8_t*)0x7fff001fed15 = 0xd0;
    *(uint8_t*)0x7fff001fed14 = 0xb0;
    *(uint8_t*)0x7fff001fed13 = 0x6b;
    *(uint8_t*)0x7fff001fed12 = 0x38;
    *(uint8_t*)0x7fff001fed11 = 0xb5;
    *(uint64_t*)0x7fff001fed10 = v5944;

    // 0x180b86522: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5964;

    // 0x180b8652a: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v5982;

    // 0x180b865f7: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6210;

    // 0x180b86622: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6262;

    // 0x180b8666c: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4e28e225f498bae;

    // 0x180b8668f: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6375;

    // 0x180b866f6: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6500;

    // 0x180b8670c: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6367;

    // 0x180b86726: mov ebx, edx
    *(bytes<0>*)<sym> = t253;

    // 0x180b86728: and ebx, esi
    *(bytes<0>*)<sym> = t254;

    // 0x180b8672a: lea r15d, [r11 + rcx]
    *(bytes<0>*)<sym> = t255;

    // 0x180b8672e: and ecx, esi
    *(bytes<0>*)<sym> = t256;

    // 0x180b86730: and r15d, esi
    *(bytes<0>*)<sym> = t257;

    // 0x180b86736: cmp ecx, r15d
    *(bytes<0>*)<sym> = t258;

    // 0x180b8673d: add r9d, r11d
    *(bytes<0>*)<sym> = t259;

    // 0x180b86740: add edx, r9d
    *(bytes<0>*)<sym> = t260;

    // 0x180b86743: and esi, edx
    *(bytes<0>*)<sym> = t261;

    // 0x180b86747: cmp ebx, esi
    *(bytes<0>*)<sym> = t262;

    // 0x180b8674e: test r9d, r9d
    *(bytes<0>*)<sym> = v6608;

    // 0x180b86754: and ecx, r11d
    *(bytes<0>*)<sym> = t263;

    // 0x180b86757: or ecx, eax
    *(bytes<0>*)<sym> = t264;

    // 0x180b86759: add ecx, edi
    *(bytes<0>*)<sym> = t265;

    // 0x180b8675d: test r15d, r15d
    *(bytes<0>*)<sym> = v6583;

    // 0x180b86763: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t266;

    // 0x180b8676b: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t267;

    // 0x180b86779: and edi, eax
    *(bytes<0>*)<sym> = t268;

    // 0x180b8677b: or r11d, edi
    *(bytes<0>*)<sym> = t269;

    // 0x180b8679b: lea eax, [r11 + rcx]
    *(bytes<0>*)<sym> = t270;

    // 0x180b8679f: dec eax
    *(bytes<0>*)<sym> = t271;

    // 0x180b867a1: shr eax, 0xb
    *(bytes<0>*)<sym> = t272;

    // 0x180b867a4: and eax, 1
    *(bytes<0>*)<sym> = t273;

    // 0x180b867ab: mov ebx, r9d
    *(bytes<0>*)<sym> = t274;

    // 0x180b868bd: movzx eax, r9b
    *(bytes<0>*)<sym> = t275;
    *(bytes<0>*)<sym> = t276;

    // 0x180b8690a: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7167;

    // 0x180b86911: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x8b;
    *(uint8_t*)0x7fff001fedbe = 0x84;
    *(uint8_t*)0x7fff001fedbd = 0x4b;
    *(uint8_t*)0x7fff001fedbc = 0xa6;
    *(uint8_t*)0x7fff001fedbb = 0x7d;
    *(uint8_t*)0x7fff001fedba = 0x7d;
    *(uint8_t*)0x7fff001fedb9 = 0xe7;
    *(uint64_t*)0x7fff001fedb8 = v7256;

    // 0x180b86983: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t277;
    *(uint8_t*)0x7fff001fee06 = t278;
    *(uint8_t*)0x7fff001fee05 = t279;
    *(uint8_t*)0x7fff001fee04 = t280;
    *(uint8_t*)0x7fff001fee03 = t281;
    *(uint8_t*)0x7fff001fee02 = t282;
    *(uint8_t*)0x7fff001fee01 = t283;
    *(uint64_t*)0x7fff001fee00 = v7386;

    // 0x180b869b6: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b869bf: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180b869e9: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b86a4d: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b86a55: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x180b86a83: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b86ad2: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v7902;

    // 0x180b86add: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7922;

    // 0x180b86aec: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x60;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x4;
    *(uint64_t*)0x7fff001fee00 = v7951;

    // 0x180b86b8e: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x27;

    // 0x180b86baa: cmp ebx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b86c24: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t284;
    *(uint8_t*)0x7fff001feda6 = t285;
    *(uint8_t*)0x7fff001feda5 = t286;
    *(uint8_t*)0x7fff001feda4 = t287;
    *(uint8_t*)0x7fff001feda3 = t175;
    *(uint8_t*)0x7fff001feda2 = t176;
    *(uint8_t*)0x7fff001feda1 = t177;
    *(uint64_t*)0x7fff001feda0 = v8340;

    // 0x180b86d78: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x180b86d99: cmp edx, esi
    *(bytes<0>*)<sym> = 0xfffc0008;

    // 0x180b86da6: mov qword ptr [rsi], r14
    *(uint8_t*)0x7fff001fee47 = 0x8b;
    *(uint8_t*)0x7fff001fee46 = 0x84;
    *(uint8_t*)0x7fff001fee45 = 0x4b;
    *(uint8_t*)0x7fff001fee44 = 0xa6;
    *(uint8_t*)0x7fff001fee43 = 0x7d;
    *(uint8_t*)0x7fff001fee42 = 0x7d;
    *(uint8_t*)0x7fff001fee41 = 0xe7;
    *(uint64_t*)0x7fff001fee40 = v8834;

    // 0x180b86da9: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t288;
    *(uint8_t*)0x7fff001fee4e = t289;
    *(uint8_t*)0x7fff001fee4d = t290;
    *(uint8_t*)0x7fff001fee4c = t291;
    *(uint8_t*)0x7fff001fee4b = t292;
    *(uint8_t*)0x7fff001fee4a = t293;
    *(uint8_t*)0x7fff001fee49 = t294;
    *(uint64_t*)0x7fff001fee48 = v7374;

    // 0x180b86db1: mov qword ptr [rsi + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x60;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x4;
    *(uint64_t*)0x7fff001fee78 = v8858;

    // 0x180b86db5: mov qword ptr [rsi + 0x78], r9
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v8072;

    // 0x180b86dc0: mov qword ptr [rsi + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t295;
    *(uint8_t*)0x7fff001feec6 = t296;
    *(uint8_t*)0x7fff001feec5 = t297;
    *(uint8_t*)0x7fff001feec4 = t298;
    *(uint8_t*)0x7fff001feec3 = t175;
    *(uint8_t*)0x7fff001feec2 = t176;
    *(uint8_t*)0x7fff001feec1 = t177;
    *(uint64_t*)0x7fff001feec0 = v8882;

    // 0x180b86dc7: mov qword ptr [rsi + 0xa0], rbx
    *(uint8_t*)0x7fff001feee7 = t299;
    *(uint8_t*)0x7fff001feee6 = t300;
    *(uint8_t*)0x7fff001feee5 = t301;
    *(uint8_t*)0x7fff001feee4 = t302;
    *(uint8_t*)0x7fff001feee3 = t303;
    *(uint8_t*)0x7fff001feee2 = t304;
    *(uint8_t*)0x7fff001feee1 = t305;
    *(uint64_t*)0x7fff001feee0 = v8408;

    // 0x180b86dd1: mov qword ptr [rsi + 0xc8], r15
    *(uint8_t*)0x7fff001fef0f = t306;
    *(uint8_t*)0x7fff001fef0e = t307;
    *(uint8_t*)0x7fff001fef0d = t308;
    *(uint8_t*)0x7fff001fef0c = t309;
    *(uint8_t*)0x7fff001fef0b = t310;
    *(uint8_t*)0x7fff001fef0a = t311;
    *(uint8_t*)0x7fff001fef09 = t312;
    *(uint64_t*)0x7fff001fef08 = v8529;

    // 0x180b86ddb: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x3fff8;

    // 0x180b86e56: mov qword ptr [rsi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9071;

    // 0x180b86e80: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v9110;

    // 0x180b86ea4: mov qword ptr [rsi + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t313;
    *(uint8_t*)0x7fff001fefbe = t314;
    *(uint8_t*)0x7fff001fefbd = t315;
    *(uint8_t*)0x7fff001fefbc = t316;
    *(uint8_t*)0x7fff001fefbb = t317;
    *(uint8_t*)0x7fff001fefba = t318;
    *(uint8_t*)0x7fff001fefb9 = t319;
    *(uint64_t*)0x7fff001fefb8 = v9141;

    // 0x180b86f10: mov qword ptr [rsi + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xeb;
    *(uint8_t*)0x7fff001fefde = 0x21;
    *(uint8_t*)0x7fff001fefdd = 0xb9;
    *(uint8_t*)0x7fff001fefdc = 0x63;
    *(uint8_t*)0x7fff001fefdb = 0x79;
    *(uint8_t*)0x7fff001fefda = 0x67;
    *(uint8_t*)0x7fff001fefd9 = 0xae;
    *(uint64_t*)0x7fff001fefd8 = v9250;

    // 0x1803ddf06: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x1803ddf0b;

    // 0x1803ddf13: call qword ptr [rip - 0xad0d1]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x1803ddf19;

    // 0x434a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
