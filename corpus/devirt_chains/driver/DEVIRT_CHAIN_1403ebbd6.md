# Devirtualized pseudocode — chain driver_1403ebbd6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ebbd6` |
| seed | `0x1af895839d6b49be` |
| insns_emulated | `4000` |
| expected_insns | `616` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d487` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 597 |
| raw mem_writes | 7563 |
| stmts after lifting | 8160 |
| constant-only writes before fold | 7611 |
| constant-only writes after fold  | 7611 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 7066 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.28 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d489
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4270 ^ v4268)
    t3 = (v4274 * v4268)
    t4 = (v4285 >> 0x3c)
    t5 = (v4294 >> 0x20)
    t6 = (v4296 >> (zext<64>(extract<7:0>(v4287)) & 0x3f))
    t7 = (v4312 ^ v4310)
    t8 = (v4314 * v4310)
    t9 = (v4325 >> 0x3c)
   t10 = (v4334 >> 0x20)
   t11 = (v4336 >> (zext<64>(extract<7:0>(v4327)) & 0x3f))
   t12 = (v4303 ^ v4281)
   t13 = (v4350 * v4268)
   t14 = (v4343 ^ v4321)
   t15 = (v4361 * v4310)
   t16 = (v4374 ^ v4372)
   t17 = (v4376 * v4372)
   t18 = (v4387 >> 0x3c)
   t19 = (v4396 >> 0x20)
   t20 = (v4398 >> (zext<64>(extract<7:0>(v4389)) & 0x3f))
   t21 = (v4405 ^ v4383)
   t22 = (v4412 * v4372)
   t23 = (v4419 ^ v4368)
   t24 = (v4432 ^ v4430)
   t25 = (v4445 * v4430)
   t26 = (v4456 >> 0x3c)
   t27 = (v4465 >> 0x20)
   t28 = (v4467 >> (zext<64>(extract<7:0>(v4458)) & 0x3f))
   t29 = (v4481 ^ v4423)
   t30 = (v4474 ^ v4452)
   t31 = (v4490 * v4430)
   t32 = (v4497 ^ v4368)
   t33 = (v4508 ^ v4501)
   t34 = (v4357 ^ v4368)
   t35 = (v4535 + v4517)
   t36 = (v4510 | v4483)
   t37 = concat(0x0, ((v4557 == 1) ? 0x1 : 0x0))
   t38 = (v4563 ^ v4561)
   t39 = (v4565 * v4561)
   t40 = (v4576 >> 0x3c)
   t41 = (v4585 >> 0x20)
   t42 = (v4587 >> (zext<64>(extract<7:0>(v4578)) & 0x3f))
   t43 = (v4594 ^ v4572)
   t44 = (v4601 * v4561)
   t45 = (v4608 ^ v4368)
   t46 = concat(0x0, ((v4634 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4766)
   t48 = (v4537 * v4767)
   t49 = (v4807 - v4792)
   t50 = (v4817 + v4792)
   t51 = (v4785 - v4821)
   t52 = (v4837 + v4829)
   t53 = (v4853 - v4821)
   t54 = (v4922 - v4821)
   t55 = (v4957 + v4949)
   t56 = (v4821 + v4636)
   t57 = (v4991 + v4983)
   t58 = (v5026 & v4664)
   t59 = (v5028 + v5028)
   t60 = (v4664 + v5043)
   t61 = (v5045 - v5035)
   t62 = (v4649 - v5057)
   t63 = (v5067 * v5059)
   t64 = (v5057 + v5069)
   t65 = (v4715 - v5082)
   t66 = (v5047 & v5104)
   t67 = (v5113 >> 0x27)
   t68 = (v4664 >> 0x26)
   t69 = zext<?>(v5129)
   t70 = zext<?>(v5145)
   t71 = (v5049 & v5104)
   t72 = zext<?>(v5169)
   t73 = zext<?>(v5195)
   t74 = (v5196 << 0x27)
   t75 = (v5154 - v5098)
   t76 = (v5211 + v5204)
   t77 = (v5069 + v5100)
   t78 = (v5059 - v5227)
   t79 = (v5219 - v5100)
   t80 = (v5100 + v5098)
   t81 = (v5332 - v5330)
   t82 = (v5334 - v5323)
   t83 = (v5352 + v5350)
   t84 = (v5362 | v5364)
   t85 = (v5366 * v5354)
   t86 = (v5387 + v5373)
   t87 = (v5075 | v5364)
   t88 = (v5512 * v5504)
   t89 = (v5525 - v5519)
   t90 = (v5504 - v5519)
   t91 = (v5663 + v4517)
   t92 = (v5690 * v5364)
   t93 = (v5696 * v5364)
   t94 = (v5702 + v5698)
   t95 = (v5698 - v5712)
   t96 = (v5724 + v5716)
   t97 = (v5746 + v5738)
   t98 = (v5692 + v4145)
   t99 = (v5760 + v5712)
  t100 = (v5792 + v5784)
  t101 = (v5794 + v5295)
  t102 = extract<63:56>(v2048)
  t103 = extract<55:48>(v2048)
  t104 = extract<47:40>(v2048)
  t105 = extract<39:32>(v2048)
  t106 = extract<31:24>(v2048)
  t107 = extract<23:16>(v2048)
  t108 = extract<15:8>(v2048)
  t109 = extract<63:56>(v2050)
  t110 = extract<55:48>(v2050)
  t111 = extract<47:40>(v2050)
  t112 = extract<39:32>(v2050)
  t113 = extract<31:24>(v2050)
  t114 = extract<23:16>(v2050)
  t115 = extract<15:8>(v2050)
  t116 = extract<63:56>(v2054)
  t117 = extract<55:48>(v2054)
  t118 = extract<47:40>(v2054)
  t119 = extract<39:32>(v2054)
  t120 = extract<31:24>(v2054)
  t121 = extract<23:16>(v2054)
  t122 = extract<15:8>(v2054)
  t123 = extract<63:56>(v2058)
  t124 = extract<55:48>(v2058)
  t125 = extract<47:40>(v2058)
  t126 = extract<39:32>(v2058)
  t127 = extract<31:24>(v2058)
  t128 = extract<23:16>(v2058)
  t129 = extract<15:8>(v2058)
  t130 = extract<63:56>(v2056)
  t131 = extract<55:48>(v2056)
  t132 = extract<47:40>(v2056)
  t133 = extract<39:32>(v2056)
  t134 = extract<31:24>(v2056)
  t135 = extract<23:16>(v2056)
  t136 = extract<15:8>(v2056)
  t137 = extract<63:56>(v2051)
  t138 = extract<55:48>(v2051)
  t139 = extract<47:40>(v2051)
  t140 = extract<39:32>(v2051)
  t141 = extract<31:24>(v2051)
  t142 = extract<23:16>(v2051)
  t143 = extract<15:8>(v2051)
  t144 = extract<63:56>(v2053)
  t145 = extract<55:48>(v2053)
  t146 = extract<47:40>(v2053)
  t147 = extract<39:32>(v2053)
  t148 = extract<31:24>(v2053)
  t149 = extract<23:16>(v2053)
  t150 = extract<15:8>(v2053)
  t151 = extract<63:56>(v2055)
  t152 = extract<55:48>(v2055)
  t153 = extract<47:40>(v2055)
  t154 = extract<39:32>(v2055)
  t155 = extract<31:24>(v2055)
  t156 = extract<23:16>(v2055)
  t157 = extract<15:8>(v2055)
  t158 = extract<63:56>(v2057)
  t159 = extract<55:48>(v2057)
  t160 = extract<47:40>(v2057)
  t161 = extract<39:32>(v2057)
  t162 = extract<31:24>(v2057)
  t163 = extract<23:16>(v2057)
  t164 = extract<15:8>(v2057)
  t165 = extract<63:56>(v2403)
  t166 = extract<55:48>(v2403)
  t167 = extract<47:40>(v2403)
  t168 = extract<39:32>(v2403)
  t169 = extract<31:24>(v2403)
  t170 = extract<23:16>(v2403)
  t171 = extract<15:8>(v2403)
  t172 = extract<63:56>(v2059)
  t173 = extract<55:48>(v2059)
  t174 = extract<47:40>(v2059)
  t175 = extract<39:32>(v2059)
  t176 = extract<31:24>(v2059)
  t177 = extract<23:16>(v2059)
  t178 = extract<15:8>(v2059)
  t179 = extract<63:56>(v2049)
  t180 = extract<55:48>(v2049)
  t181 = extract<47:40>(v2049)
  t182 = extract<39:32>(v2049)
  t183 = extract<31:24>(v2049)
  t184 = extract<23:16>(v2049)
  t185 = extract<15:8>(v2049)
  t186 = extract<63:56>(v3919)
  t187 = extract<55:48>(v3919)
  t188 = extract<47:40>(v3919)
  t189 = extract<39:32>(v3919)
  t190 = extract<31:24>(v3919)
  t191 = extract<23:16>(v3919)
  t192 = extract<15:8>(v3919)
  t193 = extract<63:56>(v4272)
  t194 = extract<55:48>(v4272)
  t195 = extract<47:40>(v4272)
  t196 = extract<39:32>(v4272)
  t197 = extract<31:24>(v4272)
  t198 = extract<23:16>(v4272)
  t199 = extract<15:8>(v4272)
  t200 = extract<63:56>(v4517)
  t201 = extract<55:48>(v4517)
  t202 = extract<47:40>(v4517)
  t203 = extract<39:32>(v4517)
  t204 = extract<31:24>(v4517)
  t205 = extract<23:16>(v4517)
  t206 = extract<15:8>(v4517)
  t207 = (v4612 - v4619)
  t208 = extract<63:56>(v4651)
  t209 = extract<55:48>(v4651)
  t210 = extract<47:40>(v4651)
  t211 = extract<39:32>(v4651)
  t212 = extract<31:24>(v4651)
  t213 = extract<23:16>(v4651)
  t214 = extract<15:8>(v4651)
  t215 = extract<63:56>(v4679)
  t216 = extract<55:48>(v4679)
  t217 = extract<47:40>(v4679)
  t218 = extract<39:32>(v4679)
  t219 = extract<31:24>(v4679)
  t220 = extract<23:16>(v4679)
  t221 = extract<15:8>(v4679)
  t222 = (extract<31:0>(v4711) & extract<31:0>(v4559))
  t223 = extract<63:56>(v4767)
  t224 = extract<55:48>(v4767)
  t225 = extract<47:40>(v4767)
  t226 = extract<39:32>(v4767)
  t227 = extract<31:24>(v4766)
  t228 = extract<23:16>(v4766)
  t229 = extract<15:8>(v4766)
  t230 = extract<63:56>(v5007)
  t231 = extract<55:48>(v5007)
  t232 = extract<47:40>(v5007)
  t233 = extract<39:32>(v5007)
  t234 = extract<31:24>(v5007)
  t235 = extract<23:16>(v5007)
  t236 = extract<15:8>(v5007)
  t237 = (extract<31:0>(v5122) & 0x26abf3)
  t238 = (v5106 - v5043)
  t239 = (extract<31:0>(v5115) + zext<?>(v5139))
  t240 = (v5106 - v5154)
  t241 = (v5145 - (v5129 + zext<?>(v5163)))
  t242 = (v5169 + 0x11355f9)
  t243 = extract<63:56>(v5295)
  t244 = extract<55:48>(v5295)
  t245 = extract<47:40>(v5295)
  t246 = extract<39:32>(v5295)
  t247 = extract<31:24>(v5295)
  t248 = extract<23:16>(v5295)
  t249 = extract<15:8>(v5295)
  t250 = extract<63:56>(v5287)
  t251 = extract<55:48>(v5287)
  t252 = extract<47:40>(v5287)
  t253 = extract<39:32>(v5287)
  t254 = extract<31:24>(v5287)
  t255 = extract<23:16>(v5287)
  t256 = extract<15:8>(v5287)
  t257 = extract<63:56>(v5395)
  t258 = extract<55:48>(v5395)
  t259 = extract<47:40>(v5395)
  t260 = extract<39:32>(v5395)
  t261 = extract<31:24>(v5395)
  t262 = extract<23:16>(v5395)
  t263 = extract<15:8>(v5395)
  t264 = extract<63:56>(v5467)
  t265 = extract<55:48>(v5467)
  t266 = extract<47:40>(v5467)
  t267 = extract<39:32>(v5467)
  t268 = extract<31:24>(v5467)
  t269 = extract<23:16>(v5467)
  t270 = extract<15:8>(v5467)
  t271 = extract<63:56>(v5642)
  t272 = extract<55:48>(v5642)
  t273 = extract<47:40>(v5642)
  t274 = extract<39:32>(v5642)
  t275 = extract<31:24>(v5642)
  t276 = extract<23:16>(v5642)
  t277 = extract<15:8>(v5642)
  t278 = extract<63:56>(v5671)
  t279 = extract<55:48>(v5671)
  t280 = extract<47:40>(v5671)
  t281 = extract<39:32>(v5671)
  t282 = extract<31:24>(v5671)
  t283 = extract<23:16>(v5671)
  t284 = extract<15:8>(v5671)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141cde77a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142412eb6: mov rbp, rsp
    rbp = v2770;

    // 0x142412ec5: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x142412ed1: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142412f14: imul rcx, r15
    rcx = v2857;

    // 0x142412f40: mov rsi, r9
    rsi = v2792;

    // 0x142412f4a: mov rcx, rsi
    rcx = v2926;

    // 0x142412f51: mov rax, rsi
    rax = v2926;

    // 0x142412f68: mov rdi, r9
    rdi = v2792;

    // 0x142412f72: mov rcx, rdi
    rcx = v2973;

    // 0x142412f79: mov r10, rdi
    r10 = v2973;

    // 0x142412fa8: sete bl
    rbx = t1;

    // 0x142412fb5: mov rsi, r9
    rsi = v2792;

    // 0x142412fbf: mov rcx, rsi
    rcx = v3067;

    // 0x142412fc6: mov rdi, rsi
    rdi = v3067;

    // 0x142412fcd: shr rdi, cl
    rdi = v3082;

    // 0x142412ff8: mov rdi, r9
    rdi = v2792;

    // 0x142413002: mov rcx, rdi
    rcx = v3148;

    // 0x142413009: mov r8, rdi
    r8 = v3148;

    // 0x142413038: mov r10, r9
    r10 = v2792;

    // 0x14241303b: mov r8, r9
    r8 = v2792;

    // 0x142413045: mov rcx, r8
    rcx = v3220;

    // 0x14241304c: mov rax, r8
    rax = v3220;

    // 0x14241306e: mov rcx, r9
    rcx = v3269;

    // 0x142413075: mov rdi, r9
    rdi = v3269;

    // 0x142413089: mov r13, rax
    r13 = v3256;

    // 0x142413096: mov r9, r10
    r9 = v3209;

    // 0x142413099: mov rax, r10
    rax = v3209;

    // 0x1424130aa: mov rcx, r9
    rcx = v3342;

    // 0x1424130b1: mov r10, r9
    r10 = v3342;

    // 0x1424130f7: mov rcx, rax
    rcx = v3434;

    // 0x1424130fe: mov r10, rax
    r10 = v3434;

    // 0x14241312c: mov r9, rcx
    r9 = v3508;

    // 0x142413143: and bl, sil
    rbx = t1;

    // 0x142413146: and bl, dl
    rbx = t1;

    // 0x142413173: imul rsi, rax
    rsi = v3626;

    // 0x142413181: mul rdx
    rax = v3632;

    // 0x142413184: add rdx, rsi
    rdx = v3628;

    // 0x14241318e: mov rsi, rcx
    rsi = v3647;

    // 0x142413191: or rsi, qword ptr [rbp - 8]
    rsi = v3004;

    // 0x142413195: or rsi, r9
    rsi = v3662;

    // 0x142413198: or rsi, r10
    rsi = v3669;

    // 0x1424131af: mov r10, rax
    r10 = v3696;

    // 0x1424131d7: imul rax, rsi
    rax = v3738;

    // 0x1424131e8: mov r9, rcx
    r9 = v3746;

    // 0x142413215: imul rcx, r15
    rcx = v3784;

    // 0x142413244: mov rbx, r14
    rbx = v2913;

    // 0x142413247: add rsi, rdx
    rsi = v3839;

    // 0x142413251: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142413259: mov rcx, rax
    rcx = v3872;

    // 0x14241325c: mov r8, rax
    r8 = v3872;

    // 0x142413274: mov rax, rcx
    rax = v3889;

    // 0x14241327a: mov rsi, rax
    rsi = v3900;

    // 0x142413285: imul r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x1424132c6: mov rax, r8
    rax = v3876;

    // 0x1424132d9: mov r14, rdx
    r14 = v3985;

    // 0x1424132dc: add rax, rsi
    rax = v3905;

    // 0x1424132ef: add rsi, rsi
    rsi = v4009;

    // 0x1424132fc: lea rdx, [rax + rdi]
    rdx = v4024;

    // 0x142413300: mov r8, rdx
    r8 = v4026;

    // 0x142413303: sub rdx, rsi
    rdx = v4026;

    // 0x142413306: mov rsi, rax
    rsi = v3991;

    // 0x142413348: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14241335a: mov rdx, r14
    rdx = v4138;

    // 0x14241336d: imul rsi, r15
    rsi = v4178;

    // 0x1424133a5: add rax, rcx
    rax = v4239;

    // 0x1424133ac: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1424133be: mov rsi, rax
    rsi = v4266;

    // 0x1424133c1: mov r10, rax
    r10 = v4266;

    // 0x1424133c4: xor rsi, rdx
    rsi = t2;

    // 0x1424133c7: imul rsi, rdx
    rsi = t3;

    // 0x1424133cb: mov rcx, rsi
    rcx = v4281;

    // 0x1424133ce: shr rcx, 0x3c
    rcx = t4;

    // 0x1424133d2: mov r9, rsi
    r9 = v4281;

    // 0x1424133d5: shr r9, 0x20
    r9 = t5;

    // 0x1424133d9: shr r9, cl
    r9 = t6;

    // 0x1424133e6: mov r8, rax
    r8 = v4266;

    // 0x1424133e9: xor r8, rdi
    r8 = t7;

    // 0x1424133ec: imul r8, rdi
    r8 = t8;

    // 0x1424133f0: mov rcx, r8
    rcx = v4321;

    // 0x1424133f3: shr rcx, 0x3c
    rcx = t9;

    // 0x1424133f7: mov rax, r8
    rax = v4321;

    // 0x1424133fa: shr rax, 0x20
    rax = t10;

    // 0x1424133fe: shr rax, cl
    rax = t11;

    // 0x142413401: xor r9, rsi
    r9 = t12;

    // 0x142413404: imul r9, rdx
    r9 = t13;

    // 0x142413408: xor rax, r8
    rax = t14;

    // 0x14241340b: imul rax, rdi
    rax = t15;

    // 0x142413419: mov rsi, r10
    rsi = v4272;

    // 0x14241341c: xor rsi, rdx
    rsi = t16;

    // 0x14241341f: imul rsi, rdx
    rsi = t17;

    // 0x142413423: mov rcx, rsi
    rcx = v4383;

    // 0x142413426: shr rcx, 0x3c
    rcx = t18;

    // 0x14241342a: mov rdi, rsi
    rdi = v4383;

    // 0x14241342d: shr rdi, 0x20
    rdi = t19;

    // 0x142413431: shr rdi, cl
    rdi = t20;

    // 0x142413434: xor rdi, rsi
    rdi = t21;

    // 0x142413437: imul rdi, rdx
    rdi = t22;

    // 0x14241343b: xor rdi, rax
    rdi = t23;

    // 0x142413448: mov rsi, r10
    rsi = v4272;

    // 0x14241344f: xor rsi, rdx
    rsi = t24;

    // 0x142413452: imul rsi, rdx
    rsi = t25;

    // 0x142413456: mov rcx, rsi
    rcx = v4452;

    // 0x142413459: shr rcx, 0x3c
    rcx = t26;

    // 0x14241345d: mov r8, rsi
    r8 = v4452;

    // 0x142413460: shr r8, 0x20
    r8 = t27;

    // 0x142413464: shr r8, cl
    r8 = t28;

    // 0x142413471: xor rcx, rdi
    rcx = t29;

    // 0x142413474: xor r8, rsi
    r8 = t30;

    // 0x142413477: imul r8, rdx
    r8 = t31;

    // 0x14241347b: xor r8, rax
    r8 = t32;

    // 0x142413488: xor rsi, r8
    rsi = t33;

    // 0x14241348b: xor r9, rax
    r9 = t34;

    // 0x14241349c: add rdx, r9
    rdx = t35;

    // 0x1424134a1: or rsi, rcx
    rsi = t36;

    // 0x1424134a4: sete bl
    rbx = t37;

    // 0x1424134b1: mov r8, r10
    r8 = v4272;

    // 0x1424134b4: xor r8, rsi
    r8 = t38;

    // 0x1424134b7: imul r8, rsi
    r8 = t39;

    // 0x1424134bb: mov rcx, r8
    rcx = v4572;

    // 0x1424134be: shr rcx, 0x3c
    rcx = t40;

    // 0x1424134c2: mov r9, r8
    r9 = v4572;

    // 0x1424134c5: shr r9, 0x20
    r9 = t41;

    // 0x1424134c9: shr r9, cl
    r9 = t42;

    // 0x1424134cc: xor r9, r8
    r9 = t43;

    // 0x1424134cf: imul r9, rsi
    r9 = t44;

    // 0x1424134d3: xor r9, rax
    r9 = t45;

    // 0x1424134e6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424134ee: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1424134f3: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424134fc: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x142413510: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14241351c: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x14241352e: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2877;

    // 0x14241353a: sete r13b
    r13 = t46;

    // 0x142413548: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3209;

    // 0x14241354f: mov rax, r8
    rax = v4715;

    // 0x142413559: mov rcx, rax
    rcx = v4726;

    // 0x142413564: mov r12, rax
    r12 = v4726;

    // 0x14241356e: and r13d, ebx
    r13 = t47;

    // 0x14241357c: imul rdx, r13
    rdx = t48;

    // 0x14241358e: sub rdi, rdx
    rdi = t49;

    // 0x142413591: imul rdi, qword ptr [rbp - 8]
    rdi = v4809;

    // 0x142413596: add rdi, rdx
    rdi = t50;

    // 0x142413599: sub r12, rdi
    r12 = t51;

    // 0x1424135a6: add rdx, r12
    rdx = t52;

    // 0x1424135a9: mov r15, qword ptr [rbp - 0x28]
    r15 = v3508;

    // 0x1424135bb: sub rsi, rdi
    rsi = t53;

    // 0x1424135be: sub rsi, rdx
    rsi = v4855;

    // 0x1424135cb: mov rax, r8
    rax = v4715;

    // 0x1424135d5: mov rcx, rax
    rcx = v4882;

    // 0x1424135dc: mov r12, rax
    r12 = v4882;

    // 0x1424135f6: sub r12, rdi
    r12 = t54;

    // 0x1424135f9: sub r12, rdx
    r12 = v4933;

    // 0x1424135fc: sub r12, rsi
    r12 = v4941;

    // 0x142413609: add rax, r12
    rax = t55;

    // 0x14241360c: add rdi, qword ptr [rbp - 0x20]
    rdi = t56;

    // 0x142413610: add rdi, rdx
    rdi = v4967;

    // 0x142413613: add rdi, rsi
    rdi = v4975;

    // 0x142413620: add rcx, rdi
    rcx = t57;

    // 0x142413623: mov r12, qword ptr [rbp - 0x90]
    r12 = v3567;

    // 0x14241362e: add rcx, rax
    rcx = v4993;

    // 0x14241363f: and rax, r10
    rax = t58;

    // 0x142413642: add rax, rax
    rax = t59;

    // 0x14241364f: lea rdx, [r10 + rsi]
    rdx = t60;

    // 0x142413653: mov rbx, rdx
    rbx = v5045;

    // 0x142413656: sub rdx, rax
    rdx = t61;

    // 0x142413659: mov rax, qword ptr [rbp - 0x48]
    rax = v4679;

    // 0x14241365d: sub r9, rax
    r9 = t62;

    // 0x142413660: mov rdi, r13
    rdi = v4767;

    // 0x142413663: imul rdi, r9
    rdi = t63;

    // 0x142413667: mov r13, r15
    r13 = v4847;

    // 0x14241366a: or r13, qword ptr [rbp - 8]
    r13 = v3004;

    // 0x14241366e: add rax, rdi
    rax = t64;

    // 0x142413671: sub r8, rax
    r8 = t65;

    // 0x142413674: mov r15, rax
    r15 = v5082;

    // 0x142413677: imul r8, r13
    r8 = v5090;

    // 0x142413685: and rbx, rcx
    rbx = t66;

    // 0x142413688: mov rax, r10
    rax = v4664;

    // 0x14241368b: shr rax, 0x27
    rax = t67;

    // 0x14241368f: shr r10, 0x26
    r10 = t68;

    // 0x142413693: and r10d, 0x26abf3
    r10 = t69;

    // 0x14241369d: adc eax, 0
    rax = t70;

    // 0x1424136a0: and rdx, rcx
    rdx = t71;

    // 0x1424136a6: sbb eax, r10d
    rax = t72;

    // 0x1424136b3: mov r10, qword ptr [rbp - 0x98]
    r10 = v3853;

    // 0x1424136ba: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4247;

    // 0x1424136c2: add eax, 0x11355f9
    rax = t73;

    // 0x1424136c7: shl rax, 0x27
    rax = t74;

    // 0x1424136cb: sub rdx, r15
    rdx = t75;

    // 0x1424136ce: add rdx, rax
    rdx = t76;

    // 0x1424136d1: add rdi, r8
    rdi = t77;

    // 0x1424136d4: sub r9, rdi
    r9 = t78;

    // 0x1424136d7: sub rdx, r8
    rdx = t79;

    // 0x1424136da: add r8, r15
    r8 = t80;

    // 0x1424136dd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3647;

    // 0x1424136e5: sub r9, rdx
    r9 = v5235;

    // 0x1424136e8: add r8, rdx
    r8 = v5251;

    // 0x1424136eb: mov rdi, r12
    rdi = v5001;

    // 0x1424136f2: add r8, r9
    r8 = v5273;

    // 0x1424136f5: mov r15, qword ptr [rbp - 0x10]
    r15 = v5007;

    // 0x1424136f9: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x142413717: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2794;

    // 0x14241371b: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4651;

    // 0x14241371f: sub rdx, rsi
    rdx = t81;

    // 0x142413722: sub rdx, rax
    rdx = t82;

    // 0x142413725: mov r8, rdx
    r8 = v5342;

    // 0x142413732: add rdx, r8
    rdx = t83;

    // 0x142413735: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3676;

    // 0x14241373c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4767;

    // 0x142413740: or r8, rbx
    r8 = t84;

    // 0x142413743: imul r8, rdx
    r8 = t85;

    // 0x142413757: add rdx, r8
    rdx = t86;

    // 0x14241375f: mov rax, qword ptr [rbp - 0xa8]
    rax = v3696;

    // 0x142413766: mov r8, qword ptr [rbp - 0x68]
    r8 = v4666;

    // 0x14241376d: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3719;

    // 0x142413778: add rdx, rsi
    rdx = v5425;

    // 0x14241377b: add rdx, qword ptr [rbp - 0xb0]
    rdx = v3936;

    // 0x142413792: mov rax, qword ptr [rbp - 0xc0]
    rax = v3919;

    // 0x1424137ab: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3872;

    // 0x1424137b2: mov rdx, r8
    rdx = v5482;

    // 0x1424137b9: add rdx, r14
    rdx = v4138;

    // 0x1424137bc: imul rdx, r13
    rdx = v5490;

    // 0x1424137c0: mov r10, qword ptr [rbp - 0x18]
    r10 = v4698;

    // 0x1424137c4: sub r11, r10
    r11 = v4692;

    // 0x1424137c7: or r13, rbx
    r13 = t87;

    // 0x1424137ca: imul r13, r11
    r13 = t88;

    // 0x1424137ce: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4272;

    // 0x1424137d2: sub rsi, r10
    rsi = v5523;

    // 0x1424137d5: sub rsi, r13
    rsi = t89;

    // 0x1424137dc: sub r11, r13
    r11 = t90;

    // 0x1424137df: sub r11, rsi
    r11 = v5545;

    // 0x1424137e2: mov r9, rsi
    r9 = v5541;

    // 0x1424137e5: mov rsi, rdi
    rsi = v5281;

    // 0x1424137ec: or rsi, rcx
    rsi = v5259;

    // 0x142413804: add rdi, rdx
    rdi = v5498;

    // 0x14241380e: add rax, rdi
    rax = v5593;

    // 0x142413819: lea rax, [r10 + r13]
    rax = v5519;

    // 0x14241381d: add rax, r9
    rax = v5632;

    // 0x142413820: add r11, rax
    r11 = v5634;

    // 0x142413839: add rax, qword ptr [rbp - 0x80]
    rax = t91;

    // 0x14241384f: imul rax, rbx
    rax = t92;

    // 0x14241385d: imul rdx, rbx
    rdx = t93;

    // 0x14241386b: add rdi, rdx
    rdi = t94;

    // 0x14241386e: imul rdi, qword ptr [rbp - 8]
    rdi = v5704;

    // 0x142413873: sub rdx, rdi
    rdx = t95;

    // 0x142413880: add r8, rdx
    r8 = t96;

    // 0x142413888: sub rdx, r8
    rdx = v5716;

    // 0x142413895: add r9, rdx
    r9 = t97;

    // 0x14241389c: add rax, qword ptr [rbp - 0xc8]
    rax = t98;

    // 0x1424138a3: add rax, rdi
    rax = t99;

    // 0x1424138a6: add rax, r8
    rax = v5768;

    // 0x1424138a9: add rax, r9
    rax = v5776;

    // 0x1424138b6: add rdx, rax
    rdx = t100;

    // 0x1424138b9: add rdx, r15
    rdx = t101;

    // 0x1424138c3: pop rbp
    rbp = v2057;

    // 0x14043d630: mov rsp, r12
    rsp = v5297;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5287;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5395;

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
    r9 = v5467;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5613;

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
    rdx = v5642;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14043d640: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t102;
    *(uint8_t*)0x7fff001fee4e = t103;
    *(uint8_t*)0x7fff001fee4d = t104;
    *(uint8_t*)0x7fff001fee4c = t105;
    *(uint8_t*)0x7fff001fee4b = t106;
    *(uint8_t*)0x7fff001fee4a = t107;
    *(uint8_t*)0x7fff001fee49 = t108;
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
    *(uint8_t*)0x7fff001fee77 = t109;
    *(uint8_t*)0x7fff001fee76 = t110;
    *(uint8_t*)0x7fff001fee75 = t111;
    *(uint8_t*)0x7fff001fee74 = t112;
    *(uint8_t*)0x7fff001fee73 = t113;
    *(uint8_t*)0x7fff001fee72 = t114;
    *(uint8_t*)0x7fff001fee71 = t115;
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
    *(uint8_t*)0x7fff001fee97 = t116;
    *(uint8_t*)0x7fff001fee96 = t117;
    *(uint8_t*)0x7fff001fee95 = t118;
    *(uint8_t*)0x7fff001fee94 = t119;
    *(uint8_t*)0x7fff001fee93 = t120;
    *(uint8_t*)0x7fff001fee92 = t121;
    *(uint8_t*)0x7fff001fee91 = t122;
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
    *(uint8_t*)0x7fff001feecf = t123;
    *(uint8_t*)0x7fff001feece = t124;
    *(uint8_t*)0x7fff001feecd = t125;
    *(uint8_t*)0x7fff001feecc = t126;
    *(uint8_t*)0x7fff001feecb = t127;
    *(uint8_t*)0x7fff001feeca = t128;
    *(uint8_t*)0x7fff001feec9 = t129;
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
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t130;
    *(uint8_t*)0x7fff001fee26 = t131;
    *(uint8_t*)0x7fff001fee25 = t132;
    *(uint8_t*)0x7fff001fee24 = t133;
    *(uint8_t*)0x7fff001fee23 = t134;
    *(uint8_t*)0x7fff001fee22 = t135;
    *(uint8_t*)0x7fff001fee21 = t136;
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
    *(uint8_t*)0x7fff001fef2f = t137;
    *(uint8_t*)0x7fff001fef2e = t138;
    *(uint8_t*)0x7fff001fef2d = t139;
    *(uint8_t*)0x7fff001fef2c = t140;
    *(uint8_t*)0x7fff001fef2b = t141;
    *(uint8_t*)0x7fff001fef2a = t142;
    *(uint8_t*)0x7fff001fef29 = t143;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t144;
    *(uint8_t*)0x7fff001fef3e = t145;
    *(uint8_t*)0x7fff001fef3d = t146;
    *(uint8_t*)0x7fff001fef3c = t147;
    *(uint8_t*)0x7fff001fef3b = t148;
    *(uint8_t*)0x7fff001fef3a = t149;
    *(uint8_t*)0x7fff001fef39 = t150;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t151;
    *(uint8_t*)0x7fff001fef46 = t152;
    *(uint8_t*)0x7fff001fef45 = t153;
    *(uint8_t*)0x7fff001fef44 = t154;
    *(uint8_t*)0x7fff001fef43 = t155;
    *(uint8_t*)0x7fff001fef42 = t156;
    *(uint8_t*)0x7fff001fef41 = t157;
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
    *(uint8_t*)0x7fff001fef67 = t158;
    *(uint8_t*)0x7fff001fef66 = t159;
    *(uint8_t*)0x7fff001fef65 = t160;
    *(uint8_t*)0x7fff001fef64 = t161;
    *(uint8_t*)0x7fff001fef63 = t162;
    *(uint8_t*)0x7fff001fef62 = t163;
    *(uint8_t*)0x7fff001fef61 = t164;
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
    *(uint8_t*)0x7fff001fef97 = t165;
    *(uint8_t*)0x7fff001fef96 = t166;
    *(uint8_t*)0x7fff001fef95 = t167;
    *(uint8_t*)0x7fff001fef94 = t168;
    *(uint8_t*)0x7fff001fef93 = t169;
    *(uint8_t*)0x7fff001fef92 = t170;
    *(uint8_t*)0x7fff001fef91 = t171;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t172;
    *(uint8_t*)0x7fff001fef9e = t173;
    *(uint8_t*)0x7fff001fef9d = t174;
    *(uint8_t*)0x7fff001fef9c = t175;
    *(uint8_t*)0x7fff001fef9b = t176;
    *(uint8_t*)0x7fff001fef9a = t177;
    *(uint8_t*)0x7fff001fef99 = t178;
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
    *(uint8_t*)0x7fff001fefb7 = t179;
    *(uint8_t*)0x7fff001fefb6 = t180;
    *(uint8_t*)0x7fff001fefb5 = t181;
    *(uint8_t*)0x7fff001fefb4 = t182;
    *(uint8_t*)0x7fff001fefb3 = t183;
    *(uint8_t*)0x7fff001fefb2 = t184;
    *(uint8_t*)0x7fff001fefb1 = t185;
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

    // 0x1403ebbed: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141cde78b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141cde79c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142412eb5: push rbp
    *(uint8_t*)0x7fff001fee37 = t158;
    *(uint8_t*)0x7fff001fee36 = t159;
    *(uint8_t*)0x7fff001fee35 = t160;
    *(uint8_t*)0x7fff001fee34 = t161;
    *(uint8_t*)0x7fff001fee33 = t162;
    *(uint8_t*)0x7fff001fee32 = t163;
    *(uint8_t*)0x7fff001fee31 = t164;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142412ecd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v2794;

    // 0x142412ef3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x34160f0a7a91f6fc;

    // 0x142412f1e: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2877;

    // 0x142412f2f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xfcd73a9105519862;

    // 0x142412f89: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3004;

    // 0x142412fa5: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4095bf676dd7a8ab;

    // 0x142412fda: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3033;

    // 0x142412fe8: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x538215d2777e3fa2;

    // 0x142413027: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xbf0e50bceb3d1199;

    // 0x14241309c: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x60;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v3209;

    // 0x1424130d2: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xf6;
    *(uint8_t*)0x7fff001fede6 = 0xda;
    *(uint8_t*)0x7fff001fede5 = 0xa2;
    *(uint8_t*)0x7fff001fede4 = 0x1b;
    *(uint8_t*)0x7fff001fede3 = 0xfa;
    *(uint8_t*)0x7fff001fede2 = 0x44;
    *(uint8_t*)0x7fff001fede1 = 0xb1;
    *(uint64_t*)0x7fff001fede0 = v3316;

    // 0x14241312f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3508;

    // 0x14241315a: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3567;

    // 0x14241318a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3647;

    // 0x14241319b: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3676;

    // 0x1424131b2: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3696;

    // 0x1424131c6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3719;

    // 0x14241324a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x1b;
    *(uint8_t*)0x7fff001fed9e = 0x14;
    *(uint8_t*)0x7fff001fed9d = 0xaa;
    *(uint8_t*)0x7fff001fed9c = 0x38;
    *(uint8_t*)0x7fff001fed9b = 0x8;
    *(uint8_t*)0x7fff001fed9a = 0x86;
    *(uint8_t*)0x7fff001fed99 = 0x85;
    *(uint64_t*)0x7fff001fed98 = v3853;

    // 0x14241325f: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3872;

    // 0x14241328e: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t186;
    *(uint8_t*)0x7fff001fed76 = t187;
    *(uint8_t*)0x7fff001fed75 = t188;
    *(uint8_t*)0x7fff001fed74 = t189;
    *(uint8_t*)0x7fff001fed73 = t190;
    *(uint8_t*)0x7fff001fed72 = t191;
    *(uint8_t*)0x7fff001fed71 = t192;
    *(uint64_t*)0x7fff001fed70 = v3919;

    // 0x1424132a1: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3936;

    // 0x1424132b5: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = 0xd1;
    *(uint8_t*)0x7fff001fedae = 0x86;
    *(uint8_t*)0x7fff001fedad = 0x2e;
    *(uint8_t*)0x7fff001fedac = 0x36;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0x2a;
    *(uint8_t*)0x7fff001feda9 = 0x5b;
    *(uint64_t*)0x7fff001feda8 = v2807;

    // 0x14241332a: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142413334: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142413350: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4145;

    // 0x1424133a8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xb4;
    *(uint8_t*)0x7fff001fedc6 = 0x73;
    *(uint8_t*)0x7fff001fedc5 = 0xee;
    *(uint8_t*)0x7fff001fedc4 = 0x7a;
    *(uint8_t*)0x7fff001fedc3 = 0xc7;
    *(uint8_t*)0x7fff001fedc2 = 0xc8;
    *(uint8_t*)0x7fff001fedc1 = 0xba;
    *(uint64_t*)0x7fff001fedc0 = v4247;

    // 0x14241344b: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t193;
    *(uint8_t*)0x7fff001fedbe = t194;
    *(uint8_t*)0x7fff001fedbd = t195;
    *(uint8_t*)0x7fff001fedbc = t196;
    *(uint8_t*)0x7fff001fedbb = t197;
    *(uint8_t*)0x7fff001fedba = t198;
    *(uint8_t*)0x7fff001fedb9 = t199;
    *(uint64_t*)0x7fff001fedb8 = v4272;

    // 0x14241348e: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t200;
    *(uint8_t*)0x7fff001fedb6 = t201;
    *(uint8_t*)0x7fff001fedb5 = t202;
    *(uint8_t*)0x7fff001fedb4 = t203;
    *(uint8_t*)0x7fff001fedb3 = t204;
    *(uint8_t*)0x7fff001fedb2 = t205;
    *(uint8_t*)0x7fff001fedb1 = t206;
    *(uint64_t*)0x7fff001fedb0 = v4517;

    // 0x1424134e3: cmp r9, rax
    *(bytes<0>*)<sym> = t207;

    // 0x1424134ea: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x34;
    *(uint8_t*)0x7fff001fee16 = 0xdf;
    *(uint8_t*)0x7fff001fee15 = 0xd0;
    *(uint8_t*)0x7fff001fee14 = 0xde;
    *(uint8_t*)0x7fff001fee13 = 0x5b;
    *(uint8_t*)0x7fff001fee12 = 0x66;
    *(uint8_t*)0x7fff001fee11 = 0x5d;
    *(uint64_t*)0x7fff001fee10 = v4636;

    // 0x1424134f8: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t208;
    *(uint8_t*)0x7fff001fedd6 = t209;
    *(uint8_t*)0x7fff001fedd5 = t210;
    *(uint8_t*)0x7fff001fedd4 = t211;
    *(uint8_t*)0x7fff001fedd3 = t212;
    *(uint8_t*)0x7fff001fedd2 = t213;
    *(uint8_t*)0x7fff001fedd1 = t214;
    *(uint64_t*)0x7fff001fedd0 = v4651;

    // 0x14241350c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4666;

    // 0x142413518: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t215;
    *(uint8_t*)0x7fff001fedee = t216;
    *(uint8_t*)0x7fff001feded = t217;
    *(uint8_t*)0x7fff001fedec = t218;
    *(uint8_t*)0x7fff001fedeb = t219;
    *(uint8_t*)0x7fff001fedea = t220;
    *(uint8_t*)0x7fff001fede9 = t221;
    *(uint64_t*)0x7fff001fede8 = v4679;

    // 0x142413536: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4698;

    // 0x142413560: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x14241356e: and r13d, ebx
    *(bytes<0>*)<sym> = t222;

    // 0x142413580: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t223;
    *(uint8_t*)0x7fff001fedf6 = t224;
    *(uint8_t*)0x7fff001fedf5 = t225;
    *(uint8_t*)0x7fff001fedf4 = t226;
    *(uint8_t*)0x7fff001fedf3 = t227;
    *(uint8_t*)0x7fff001fedf2 = t228;
    *(uint8_t*)0x7fff001fedf1 = t229;
    *(uint64_t*)0x7fff001fedf0 = v4767;

    // 0x142413631: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
    *(uint64_t*)0x7fff001fee20 = v5007;

    // 0x142413693: and r10d, 0x26abf3
    *(bytes<0>*)<sym> = t237;

    // 0x14241369a: cmp rbx, rsi
    *(bytes<0>*)<sym> = t238;

    // 0x14241369d: adc eax, 0
    *(bytes<0>*)<sym> = t239;

    // 0x1424136a3: cmp rbx, rdx
    *(bytes<0>*)<sym> = t240;

    // 0x1424136a6: sbb eax, r10d
    *(bytes<0>*)<sym> = t241;

    // 0x1424136be: mov qword ptr [rsi + r10], rcx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5182;

    // 0x1424136c2: add eax, 0x11355f9
    *(bytes<0>*)<sym> = t242;

    // 0x1424136fd: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t243;
    *(uint8_t*)0x7fff001fee46 = t244;
    *(uint8_t*)0x7fff001fee45 = t245;
    *(uint8_t*)0x7fff001fee44 = t246;
    *(uint8_t*)0x7fff001fee43 = t247;
    *(uint8_t*)0x7fff001fee42 = t248;
    *(uint8_t*)0x7fff001fee41 = t249;
    *(uint64_t*)0x7fff001fee40 = v5295;

    // 0x142413701: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
    *(uint64_t*)0x7fff001fee48 = v5287;

    // 0x14241375a: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t257;
    *(uint8_t*)0x7fff001fee76 = t258;
    *(uint8_t*)0x7fff001fee75 = t259;
    *(uint8_t*)0x7fff001fee74 = t260;
    *(uint8_t*)0x7fff001fee73 = t261;
    *(uint8_t*)0x7fff001fee72 = t262;
    *(uint8_t*)0x7fff001fee71 = t263;
    *(uint64_t*)0x7fff001fee70 = v5395;

    // 0x142413782: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v5437;

    // 0x14241378a: mov qword ptr [r12 + 0xb0], rax
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v5418;

    // 0x142413799: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t264;
    *(uint8_t*)0x7fff001fef2e = t265;
    *(uint8_t*)0x7fff001fef2d = t266;
    *(uint8_t*)0x7fff001fef2c = t267;
    *(uint8_t*)0x7fff001fef2b = t268;
    *(uint8_t*)0x7fff001fef2a = t269;
    *(uint8_t*)0x7fff001fef29 = t270;
    *(uint64_t*)0x7fff001fef28 = v5467;

    // 0x142413811: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0xb4;
    *(uint8_t*)0x7fff001fef36 = 0x73;
    *(uint8_t*)0x7fff001fef35 = 0xee;
    *(uint8_t*)0x7fff001fef34 = 0x7a;
    *(uint8_t*)0x7fff001fef33 = 0xc7;
    *(uint8_t*)0x7fff001fef32 = 0xc8;
    *(uint8_t*)0x7fff001fef31 = 0xba;
    *(uint64_t*)0x7fff001fef30 = v5613;

    // 0x142413823: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t271;
    *(uint8_t*)0x7fff001fefb6 = t272;
    *(uint8_t*)0x7fff001fefb5 = t273;
    *(uint8_t*)0x7fff001fefb4 = t274;
    *(uint8_t*)0x7fff001fefb3 = t275;
    *(uint8_t*)0x7fff001fefb2 = t276;
    *(uint8_t*)0x7fff001fefb1 = t277;
    *(uint64_t*)0x7fff001fefb0 = v5642;

    // 0x14241383d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t278;
    *(uint8_t*)0x7fff001fefde = t279;
    *(uint8_t*)0x7fff001fefdd = t280;
    *(uint8_t*)0x7fff001fefdc = t281;
    *(uint8_t*)0x7fff001fefdb = t282;
    *(uint8_t*)0x7fff001fefda = t283;
    *(uint8_t*)0x7fff001fefd9 = t284;
    *(uint64_t*)0x7fff001fefd8 = v5671;

    // 0x14043d633: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0xd6;
    *(uint64_t*)0x7fff001fee38 = 0x14043d638;

    // 0x14043d640: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0xd6;
    *(uint64_t*)0x7fff001feff8 = 0x14043d644;

    // 0xb473ee7ac7c8d487: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = 0x21;
```
