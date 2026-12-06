# Devirtualized pseudocode — chain driver_1404961f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404961f3` |
| seed | `0x8a511ec83a6c9f46` |
| insns_emulated | `3656` |
| expected_insns | `770` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb473ee7ac7c8d0a3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 740 |
| raw mem_writes | 6583 |
| stmts after lifting | 1759 |
| constant-only writes before fold | 1099 |
| constant-only writes after fold  | 1099 |
| byte-stores coalesced | 87 |
| stmts killed by DCE | 537 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.20 |

## Final register state (meta.final_regs)

```
   rax = 0xb473ee7ac7c8ba93
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb473ee7ac7c8d0a5
```

## CSE common sub-expressions

```
    t1 = (v3529 + v2057)
    t2 = (v5086 ^ v5084)
    t3 = (v5088 * v5084)
    t4 = (v5099 >> 0x3c)
    t5 = (v5108 >> 0x20)
    t6 = (v5110 >> (zext<64>(extract<7:0>(v5101)) & 0x3f))
    t7 = (v5117 ^ v5095)
    t8 = (v5133 ^ v5131)
    t9 = (v5135 * v5131)
   t10 = (v5146 >> 0x3c)
   t11 = (v5155 >> 0x20)
   t12 = (v5157 >> (zext<64>(extract<7:0>(v5148)) & 0x3f))
   t13 = (v5124 * v5084)
   t14 = (v5164 ^ v5142)
   t15 = (v5175 * v5131)
   t16 = (v5171 ^ v5182)
   t17 = (v5195 ^ v5193)
   t18 = (v5197 * v5193)
   t19 = (v5208 >> 0x3c)
   t20 = (v5217 >> 0x20)
   t21 = (v5219 >> (zext<64>(extract<7:0>(v5210)) & 0x3f))
   t22 = (v5233 ^ v5186)
   t23 = (v5226 ^ v5204)
   t24 = (v5242 * v5193)
   t25 = (v5249 ^ v5182)
   t26 = (v5260 ^ v5253)
   t27 = (v5262 | v5235)
   t28 = concat(extract<63:8>(v5306), ((v5311 == 1) ? 0x1 : 0x0))
   t29 = (v5317 ^ v5315)
   t30 = (v5319 * v5315)
   t31 = (v5330 >> 0x3c)
   t32 = (v5339 >> 0x20)
   t33 = (v5341 >> (zext<64>(extract<7:0>(v5332)) & 0x3f))
   t34 = concat(extract<63:8>(v5306), (((v5311 == 1) ? 0x1 : 0x0) & 0x1))
   t35 = (v5348 ^ v5326)
   t36 = (v5457 * v5315)
   t37 = (v5464 ^ v5182)
   t38 = concat(0x0, ((v5490 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v5495)
   t40 = zext<?>(v5498)
   t41 = (v5506 * v5082)
   t42 = (v5508 * v5499)
   t43 = (v5512 + v5082)
   t44 = (v5082 ^ v5524)
   t45 = (v5526 * v5524)
   t46 = (v5537 >> 0x3c)
   t47 = (v5546 >> 0x20)
   t48 = (v5548 >> (zext<64>(extract<7:0>(v5539)) & 0x3f))
   t49 = (v5555 ^ v5533)
   t50 = (v5562 * v5524)
   t51 = (v5569 ^ v5182)
   t52 = (v5582 - v4378)
   t53 = (v5606 - v5614)
   t54 = (v5624 + v5616)
   t55 = (v5626 * v5499)
   t56 = (v5670 + v5678)
   t57 = (v5703 - v5705)
   t58 = concat(extract<63:8>(v5678), 0x0)
   t59 = concat(extract<63:8>(v5682), 0x7c)
   t60 = concat(extract<63:8>(v5678), 0x7c)
   t61 = (v5735 * v5707)
   t62 = (v5742 + v5705)
   t63 = (v5872 * v5499)
   t64 = (v5880 + v5864)
   t65 = (v5914 - v5916)
   t66 = (v5926 + v5918)
   t67 = (v5928 + v4061)
   t68 = (v5573 - v5966)
   t69 = (v5984 - v5990)
   t70 = (v6020 + v6012)
   t71 = (v6036 + v6032)
   t72 = (v6046 - v6038)
   t73 = (v6058 + v6048)
   t74 = (v5918 - v6068)
   t75 = (v6076 + v4959)
   t76 = (v6106 + v6098)
   t77 = (v6138 - v6130)
   t78 = (v6148 + v6130)
   t79 = (v6140 * v5499)
   t80 = (v6150 + v6158)
   t81 = (v6215 * v5499)
   t82 = (v6225 + v6233)
   t83 = (v6260 * v5499)
   t84 = (v6268 + v6258)
   t85 = (v6291 + v5968)
   t86 = (v6293 * v5499)
   t87 = (v6303 + v6311)
   t88 = (v6458 * v5499)
   t89 = (v6510 + v6466)
   t90 = (v6526 + v6518)
   t91 = (v6528 + v5682)
   t92 = extract<63:56>(v2048)
   t93 = extract<55:48>(v2048)
   t94 = extract<47:40>(v2048)
   t95 = extract<39:32>(v2048)
   t96 = extract<31:24>(v2048)
   t97 = extract<23:16>(v2048)
   t98 = extract<15:8>(v2048)
   t99 = extract<63:56>(v2050)
  t100 = extract<55:48>(v2050)
  t101 = extract<47:40>(v2050)
  t102 = extract<39:32>(v2050)
  t103 = extract<31:24>(v2050)
  t104 = extract<23:16>(v2050)
  t105 = extract<15:8>(v2050)
  t106 = extract<63:56>(v2054)
  t107 = extract<55:48>(v2054)
  t108 = extract<47:40>(v2054)
  t109 = extract<39:32>(v2054)
  t110 = extract<31:24>(v2054)
  t111 = extract<23:16>(v2054)
  t112 = extract<15:8>(v2054)
  t113 = extract<63:56>(v2058)
  t114 = extract<55:48>(v2058)
  t115 = extract<47:40>(v2058)
  t116 = extract<39:32>(v2058)
  t117 = extract<31:24>(v2058)
  t118 = extract<23:16>(v2058)
  t119 = extract<15:8>(v2058)
  t120 = extract<63:56>(v2056)
  t121 = extract<55:48>(v2056)
  t122 = extract<47:40>(v2056)
  t123 = extract<39:32>(v2056)
  t124 = extract<31:24>(v2056)
  t125 = extract<23:16>(v2056)
  t126 = extract<15:8>(v2056)
  t127 = extract<63:56>(v2051)
  t128 = extract<55:48>(v2051)
  t129 = extract<47:40>(v2051)
  t130 = extract<39:32>(v2051)
  t131 = extract<31:24>(v2051)
  t132 = extract<23:16>(v2051)
  t133 = extract<15:8>(v2051)
  t134 = extract<63:56>(v2053)
  t135 = extract<55:48>(v2053)
  t136 = extract<47:40>(v2053)
  t137 = extract<39:32>(v2053)
  t138 = extract<31:24>(v2053)
  t139 = extract<23:16>(v2053)
  t140 = extract<15:8>(v2053)
  t141 = extract<63:56>(v2055)
  t142 = extract<55:48>(v2055)
  t143 = extract<47:40>(v2055)
  t144 = extract<39:32>(v2055)
  t145 = extract<31:24>(v2055)
  t146 = extract<23:16>(v2055)
  t147 = extract<15:8>(v2055)
  t148 = extract<63:56>(v2057)
  t149 = extract<55:48>(v2057)
  t150 = extract<47:40>(v2057)
  t151 = extract<39:32>(v2057)
  t152 = extract<31:24>(v2057)
  t153 = extract<23:16>(v2057)
  t154 = extract<15:8>(v2057)
  t155 = extract<63:56>(v2403)
  t156 = extract<55:48>(v2403)
  t157 = extract<47:40>(v2403)
  t158 = extract<39:32>(v2403)
  t159 = extract<31:24>(v2403)
  t160 = extract<23:16>(v2403)
  t161 = extract<15:8>(v2403)
  t162 = extract<63:56>(v2059)
  t163 = extract<55:48>(v2059)
  t164 = extract<47:40>(v2059)
  t165 = extract<39:32>(v2059)
  t166 = extract<31:24>(v2059)
  t167 = extract<23:16>(v2059)
  t168 = extract<15:8>(v2059)
  t169 = extract<63:56>(v2049)
  t170 = extract<55:48>(v2049)
  t171 = extract<47:40>(v2049)
  t172 = extract<39:32>(v2049)
  t173 = extract<31:24>(v2049)
  t174 = extract<23:16>(v2049)
  t175 = extract<15:8>(v2049)
  t176 = extract<63:56>(v3536)
  t177 = extract<55:48>(v3536)
  t178 = extract<47:40>(v3536)
  t179 = extract<39:32>(v3536)
  t180 = extract<31:24>(v3536)
  t181 = extract<23:16>(v3536)
  t182 = extract<15:8>(v3536)
  t183 = extract<63:56>(v5368)
  t184 = extract<55:48>(v5368)
  t185 = extract<47:40>(v5368)
  t186 = extract<39:32>(v5368)
  t187 = extract<31:24>(v5368)
  t188 = extract<23:16>(v5368)
  t189 = extract<15:8>(v5368)
  t190 = extract<63:56>(v5394)
  t191 = extract<55:48>(v5394)
  t192 = extract<47:40>(v5394)
  t193 = extract<39:32>(v5394)
  t194 = extract<31:24>(v5394)
  t195 = extract<23:16>(v5394)
  t196 = extract<15:8>(v5394)
  t197 = (v5468 - v5475)
  t198 = (((v5311 == 1) ? 0x1 : 0x0) & 0x1)
  t199 = zext<?>(v5494)
  t200 = (extract<31:0>(v5492) & v5495)
  t201 = extract<63:56>(v5682)
  t202 = extract<55:48>(v5682)
  t203 = extract<47:40>(v5682)
  t204 = extract<39:32>(v5682)
  t205 = extract<31:24>(v5682)
  t206 = extract<23:16>(v5682)
  t207 = extract<15:8>(v5682)
  t208 = extract<63:56>(v5690)
  t209 = extract<55:48>(v5690)
  t210 = extract<47:40>(v5690)
  t211 = extract<39:32>(v5690)
  t212 = extract<31:24>(v5690)
  t213 = extract<23:16>(v5690)
  t214 = extract<15:8>(v5690)
  t215 = extract<63:56>(v5746)
  t216 = extract<55:48>(v5746)
  t217 = extract<47:40>(v5746)
  t218 = extract<39:32>(v5746)
  t219 = extract<31:24>(v5746)
  t220 = extract<23:16>(v5746)
  t221 = extract<15:8>(v5746)
  t222 = extract<63:56>(v5884)
  t223 = extract<55:48>(v5884)
  t224 = extract<47:40>(v5884)
  t225 = extract<39:32>(v5884)
  t226 = extract<31:24>(v5884)
  t227 = extract<23:16>(v5884)
  t228 = extract<15:8>(v5884)
  t229 = extract<63:56>(v5516)
  t230 = extract<55:48>(v5516)
  t231 = extract<47:40>(v5516)
  t232 = extract<39:32>(v5516)
  t233 = extract<31:24>(v5516)
  t234 = extract<23:16>(v5516)
  t235 = extract<15:8>(v5516)
  t236 = extract<63:56>(v6162)
  t237 = extract<55:48>(v6162)
  t238 = extract<47:40>(v6162)
  t239 = extract<39:32>(v6162)
  t240 = extract<31:24>(v6162)
  t241 = extract<23:16>(v6162)
  t242 = extract<15:8>(v6162)
  t243 = extract<63:56>(v6237)
  t244 = extract<55:48>(v6237)
  t245 = extract<47:40>(v6237)
  t246 = extract<39:32>(v6237)
  t247 = extract<31:24>(v6237)
  t248 = extract<23:16>(v6237)
  t249 = extract<15:8>(v6237)
  t250 = extract<63:56>(v6272)
  t251 = extract<55:48>(v6272)
  t252 = extract<47:40>(v6272)
  t253 = extract<39:32>(v6272)
  t254 = extract<31:24>(v6272)
  t255 = extract<23:16>(v6272)
  t256 = extract<15:8>(v6272)
  t257 = extract<63:56>(v6315)
  t258 = extract<55:48>(v6315)
  t259 = extract<47:40>(v6315)
  t260 = extract<39:32>(v6315)
  t261 = extract<31:24>(v6315)
  t262 = extract<23:16>(v6315)
  t263 = extract<15:8>(v6315)
  t264 = extract<7:0>(v6602)
  t265 = (0x2 * extract<7:0>(v6602))
  t266 = (0x3 * extract<7:0>(v6602))
  t267 = (0x4 * extract<7:0>(v6602))
  t268 = (0x5 * extract<7:0>(v6602))
  t269 = (0x6 * extract<7:0>(v6602))
  t270 = (0x7 * extract<7:0>(v6602))
  t271 = (0x8 * extract<7:0>(v6602))
  t272 = (0x9 * extract<7:0>(v6602))
  t273 = (0xa * extract<7:0>(v6602))
  t274 = (0xb * extract<7:0>(v6602))
  t275 = (0xc * extract<7:0>(v6602))
  t276 = (0xd * extract<7:0>(v6602))
  t277 = (0xe * extract<7:0>(v6602))
  t278 = (0xf * extract<7:0>(v6602))
  t279 = (0x10 * extract<7:0>(v6602))
  t280 = (0x11 * extract<7:0>(v6602))
  t281 = (0x12 * extract<7:0>(v6602))
  t282 = (0x13 * extract<7:0>(v6602))
  t283 = (0x14 * extract<7:0>(v6602))
  t284 = (0x15 * extract<7:0>(v6602))
  t285 = (0x16 * extract<7:0>(v6602))
  t286 = (0x17 * extract<7:0>(v6602))
  t287 = (0x18 * extract<7:0>(v6602))
  t288 = (0x19 * extract<7:0>(v6602))
  t289 = (0x1a * extract<7:0>(v6602))
  t290 = (0x1b * extract<7:0>(v6602))
  t291 = (0x1c * extract<7:0>(v6602))
  t292 = (0x1d * extract<7:0>(v6602))
  t293 = (0x1e * extract<7:0>(v6602))
  t294 = (0x1f * extract<7:0>(v6602))
  t295 = (0x20 * extract<7:0>(v6602))
  t296 = (0x21 * extract<7:0>(v6602))
  t297 = (0x22 * extract<7:0>(v6602))
  t298 = (0x23 * extract<7:0>(v6602))
  t299 = (0x24 * extract<7:0>(v6602))
  t300 = (0x25 * extract<7:0>(v6602))
  t301 = (0x26 * extract<7:0>(v6602))
  t302 = (0x27 * extract<7:0>(v6602))
  t303 = (0x28 * extract<7:0>(v6602))
  t304 = (0x29 * extract<7:0>(v6602))
  t305 = (0x2a * extract<7:0>(v6602))
  t306 = (0x2b * extract<7:0>(v6602))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429cc9c1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14260004a: mov rbp, rsp
    rbp = v2809;

    // 0x142600054: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14260005c: mov rsi, qword ptr [r12 + 0x1b0]
    rsi = v2770;

    // 0x142600094: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x1426000c3: mov r13, rcx
    r13 = v2921;

    // 0x1426000cb: mov r11, r15
    r11 = v2890;

    // 0x1426000d8: mov rcx, r9
    rcx = v2942;

    // 0x1426000df: mov rbx, r15
    rbx = v2890;

    // 0x1426000f0: mov rax, r10
    rax = v2971;

    // 0x1426000fe: add rax, rdx
    rax = v2984;

    // 0x142600101: mov rsi, rax
    rsi = v2988;

    // 0x142600104: add rax, rcx
    rax = v2948;

    // 0x142600114: add r14, r14
    r14 = v3008;

    // 0x142600121: add rcx, rax
    rcx = v3023;

    // 0x142600124: mov rdi, rcx
    rdi = v3025;

    // 0x142600127: sub rcx, r14
    rcx = v3025;

    // 0x14260013e: mov r11, r15
    r11 = v2890;

    // 0x142600152: imul r13, r8
    r13 = v2929;

    // 0x142600174: mov r14, rax
    r14 = v2998;

    // 0x14260017d: mov r13, r9
    r13 = v3130;

    // 0x142600184: mov rbx, r12
    rbx = v2673;

    // 0x1426001cf: mov rdx, r15
    rdx = v2890;

    // 0x1426001d2: xor rdx, rax
    rdx = v3292;

    // 0x1426001d9: mov rcx, rdx
    rcx = v3303;

    // 0x1426001e0: mov rsi, rdx
    rsi = v3303;

    // 0x1426001ed: mov r10, rsi
    r10 = v3332;

    // 0x1426001fa: mov rdi, r15
    rdi = v2890;

    // 0x1426001fd: xor rdi, rsi
    rdi = v3341;

    // 0x142600204: mov rcx, rdi
    rcx = v3352;

    // 0x14260020b: mov rdx, rdi
    rdx = v3352;

    // 0x14260022a: mov rsi, r15
    rsi = v2890;

    // 0x14260022d: xor rsi, rax
    rsi = v3396;

    // 0x142600234: mov rcx, rsi
    rcx = v3407;

    // 0x14260023b: mov rdi, rsi
    rdi = v3407;

    // 0x142600266: mov rdi, r15
    rdi = v2890;

    // 0x142600270: xor rdi, rax
    rdi = v3463;

    // 0x142600277: mov rcx, rdi
    rcx = v3485;

    // 0x14260027e: mov r9, rdi
    r9 = v3485;

    // 0x142600299: mov r12, qword ptr [rbp - 0x10]
    r12 = v2833;

    // 0x1426002a0: add rax, qword ptr [rbx + 0x120]
    rax = t1;

    // 0x1426002e8: mov r9, r15
    r9 = v2890;

    // 0x1426002eb: xor r9, rsi
    r9 = v3615;

    // 0x1426002f2: mov rcx, r9
    rcx = v3626;

    // 0x1426002f9: mov r10, r9
    r10 = v3626;

    // 0x142600324: mov r8, rcx
    r8 = v3687;

    // 0x14260032e: mov rcx, qword ptr [rbx + 0x1a8]
    rcx = v2755;

    // 0x14260033f: mov rdi, rcx
    rdi = v3707;

    // 0x142600342: mov r11, rcx
    r11 = v3707;

    // 0x14260034c: mov rcx, rdi
    rcx = v3722;

    // 0x142600353: mov rdx, rdi
    rdx = v3722;

    // 0x142600367: mov r10, r11
    r10 = v3713;

    // 0x14260036a: mov r14, r11
    r14 = v3713;

    // 0x142600374: mov rcx, r10
    rcx = v3764;

    // 0x14260037b: mov r11, r10
    r11 = v3764;

    // 0x1426003ad: mov r9, r14
    r9 = v3755;

    // 0x1426003b7: mov rcx, r9
    rcx = v3842;

    // 0x1426003be: mov r10, r9
    r10 = v3842;

    // 0x1426003f6: mov r9, r14
    r9 = v3755;

    // 0x142600400: mov rcx, r9
    rcx = v3929;

    // 0x142600407: mov r10, r9
    r10 = v3929;

    // 0x142600432: mov r9, rcx
    r9 = v3990;

    // 0x142600446: mov rdi, r14
    rdi = v3755;

    // 0x142600450: mov rcx, rdi
    rcx = v4021;

    // 0x142600457: mov r8, rdi
    r8 = v4021;

    // 0x142600472: mov rcx, r8
    rcx = v4061;

    // 0x142600475: sub rcx, rax
    rcx = v4079;

    // 0x142600493: mov r8, r12
    r8 = v3527;

    // 0x1426004b9: mov r10, r14
    r10 = v3755;

    // 0x1426004c3: mov rcx, r10
    rcx = v4149;

    // 0x1426004ca: mov rdi, r10
    rdi = v4149;

    // 0x1426004d4: add r15, rax
    r15 = v3898;

    // 0x1426004e8: mov r10, r14
    r10 = v3755;

    // 0x1426004f2: mov rcx, r10
    rcx = v4208;

    // 0x1426004f9: mov rax, r10
    rax = v4208;

    // 0x142600517: mov r10, r14
    r10 = v3755;

    // 0x142600521: mov rcx, r10
    rcx = v4266;

    // 0x142600528: mov r11, r10
    r11 = v4266;

    // 0x142600577: sub r9, r15
    r9 = v4364;

    // 0x14260057a: imul r9, rsi
    r9 = v4366;

    // 0x14260057e: mov r12, r9
    r12 = v4374;

    // 0x142600592: mov r10, r14
    r10 = v3755;

    // 0x14260059c: mov rcx, r10
    rcx = v4400;

    // 0x1426005a3: mov r11, r10
    r11 = v4400;

    // 0x1426005cd: mov r11, rsi
    r11 = v4471;

    // 0x1426005da: mov r10, r14
    r10 = v3755;

    // 0x1426005e4: mov rcx, r10
    rcx = v4486;

    // 0x1426005eb: mov rsi, r10
    rsi = v4486;

    // 0x142600611: mov rax, rsi
    rax = v4546;

    // 0x142600614: sub rax, r15
    rax = v4564;

    // 0x142600624: mov r10, r14
    r10 = v3755;

    // 0x14260062e: mov rcx, r10
    rcx = v4593;

    // 0x142600635: mov rdi, r10
    rdi = v4593;

    // 0x14260064c: mov r13, rcx
    r13 = v4624;

    // 0x142600660: mov r10, r14
    r10 = v3755;

    // 0x14260066a: mov rcx, r10
    rcx = v4656;

    // 0x142600671: mov rax, r10
    rax = v4656;

    // 0x14260069c: mov r10, r14
    r10 = v3755;

    // 0x14260069f: mov rsi, r14
    rsi = v3755;

    // 0x1426006a9: mov rcx, r10
    rcx = v4725;

    // 0x1426006b0: mov r14, r10
    r14 = v4725;

    // 0x1426006e6: mov r10, rsi
    r10 = v4716;

    // 0x1426006e9: mov r11, rsi
    r11 = v4716;

    // 0x1426006fa: mov rcx, r10
    rcx = v4818;

    // 0x142600701: mov r14, r10
    r14 = v4818;

    // 0x142600708: shr r14, cl
    r14 = v4833;

    // 0x142600733: mov rsi, rdx
    rsi = v4888;

    // 0x142600744: mov rdi, r11
    rdi = v4798;

    // 0x14260074e: mov rcx, rdi
    rcx = v4919;

    // 0x142600755: mov r9, rdi
    r9 = v4919;

    // 0x14260076d: mov rax, r9
    rax = v4959;

    // 0x142600770: sub rax, r15
    rax = v4977;

    // 0x14260077a: mov rcx, r13
    rcx = v4781;

    // 0x142600781: sub rax, r13
    rax = v4998;

    // 0x142600795: lea rax, [r12 + rcx]
    rax = v4378;

    // 0x14260079d: add rax, r15
    rax = v5041;

    // 0x1426007a0: add rax, r13
    rax = v5054;

    // 0x1426007b0: mov r9, rcx
    r9 = v5072;

    // 0x1426007b3: mov r10, qword ptr [rbx + 0x158]
    r10 = v2059;

    // 0x1426007c4: mov rdx, r10
    rdx = v5082;

    // 0x1426007c7: xor rdx, r14
    rdx = t2;

    // 0x1426007ca: imul rdx, r14
    rdx = t3;

    // 0x1426007ce: mov rcx, rdx
    rcx = v5095;

    // 0x1426007d1: shr rcx, 0x3c
    rcx = t4;

    // 0x1426007d5: mov rax, rdx
    rax = v5095;

    // 0x1426007d8: shr rax, 0x20
    rax = t5;

    // 0x1426007dc: shr rax, cl
    rax = t6;

    // 0x1426007df: xor rax, rdx
    rax = t7;

    // 0x1426007ec: mov rdi, r10
    rdi = v5082;

    // 0x1426007ef: xor rdi, r12
    rdi = t8;

    // 0x1426007f2: imul rdi, r12
    rdi = t9;

    // 0x1426007f6: mov rcx, rdi
    rcx = v5142;

    // 0x1426007f9: shr rcx, 0x3c
    rcx = t10;

    // 0x1426007fd: mov rdx, rdi
    rdx = v5142;

    // 0x142600800: shr rdx, 0x20
    rdx = t11;

    // 0x142600804: shr rdx, cl
    rdx = t12;

    // 0x142600807: imul rax, r14
    rax = t13;

    // 0x14260080b: xor rdx, rdi
    rdx = t14;

    // 0x14260080e: imul rdx, r12
    rdx = t15;

    // 0x142600812: xor rax, rdx
    rax = t16;

    // 0x14260081f: mov r14, r10
    r14 = v5082;

    // 0x142600822: xor r14, rdi
    r14 = t17;

    // 0x142600825: imul r14, rdi
    r14 = t18;

    // 0x142600829: mov rcx, r14
    rcx = v5204;

    // 0x14260082c: shr rcx, 0x3c
    rcx = t19;

    // 0x142600830: mov r12, r14
    r12 = v5204;

    // 0x142600833: shr r12, 0x20
    r12 = t20;

    // 0x142600837: shr r12, cl
    r12 = t21;

    // 0x142600844: xor rcx, rax
    rcx = t22;

    // 0x142600847: xor r12, r14
    r12 = t23;

    // 0x14260084a: imul r12, rdi
    r12 = t24;

    // 0x14260084e: xor r12, rdx
    r12 = t25;

    // 0x14260085b: xor rax, r12
    rax = t26;

    // 0x14260085e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2877;

    // 0x142600870: imul r9, rdi
    r9 = v5080;

    // 0x142600878: or rax, rcx
    rax = t27;

    // 0x14260087b: sete al
    rax = t28;

    // 0x142600888: mov r9, r10
    r9 = v5082;

    // 0x14260088b: xor r9, rdi
    r9 = t29;

    // 0x14260088e: imul r9, rdi
    r9 = t30;

    // 0x142600892: mov rcx, r9
    rcx = v5326;

    // 0x142600895: shr rcx, 0x3c
    rcx = t31;

    // 0x142600899: mov r8, r9
    r8 = v5326;

    // 0x14260089c: shr r8, 0x20
    r8 = t32;

    // 0x1426008a0: shr r8, cl
    r8 = t33;

    // 0x1426008a7: mov r12, qword ptr [rbx]
    r12 = v2710;

    // 0x1426008aa: mov rcx, qword ptr [rbx + 8]
    rcx = v2048;

    // 0x1426008b2: mov rcx, qword ptr [rbx + 0xc0]
    rcx = v2390;

    // 0x1426008bd: mov rcx, qword ptr [rbx + 0x150]
    rcx = v2403;

    // 0x1426008c8: mov rcx, qword ptr [rbx + 0x198]
    rcx = v2729;

    // 0x1426008d3: mov rcx, qword ptr [rbx + 0x1a0]
    rcx = v2742;

    // 0x1426008e1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3274;

    // 0x1426008ec: mov r14, qword ptr [rbp - 0x18]
    r14 = v3106;

    // 0x1426008f4: and al, sil
    rax = t34;

    // 0x1426008f7: xor r8, r9
    r8 = t35;

    // 0x1426008fa: imul r8, rdi
    r8 = t36;

    // 0x1426008fe: xor r8, rdx
    r8 = t37;

    // 0x142600910: sete bl
    rbx = t38;

    // 0x142600913: movzx eax, al
    rax = t39;

    // 0x142600916: and ebx, eax
    rbx = t40;

    // 0x142600922: imul rax, r10
    rax = t41;

    // 0x142600926: imul rax, rbx
    rax = t42;

    // 0x14260092a: add rax, r10
    rax = t43;

    // 0x142600937: xor r10, r8
    r10 = t44;

    // 0x14260093a: imul r10, r8
    r10 = t45;

    // 0x14260093e: mov rcx, r10
    rcx = v5533;

    // 0x142600941: shr rcx, 0x3c
    rcx = t46;

    // 0x142600945: mov r11, r10
    r11 = v5533;

    // 0x142600948: shr r11, 0x20
    r11 = t47;

    // 0x14260094c: shr r11, cl
    r11 = t48;

    // 0x14260094f: xor r11, r10
    r11 = t49;

    // 0x142600952: imul r11, r8
    r11 = t50;

    // 0x142600956: xor r11, rdx
    r11 = t51;

    // 0x142600959: mov rcx, r11
    rcx = v5573;

    // 0x14260095c: sub rcx, r15
    rcx = v5580;

    // 0x14260095f: sub rcx, qword ptr [rbp - 0x70]
    rcx = t52;

    // 0x142600963: sub rcx, qword ptr [rbp - 0x78]
    rcx = v5590;

    // 0x142600967: sub rcx, r13
    rcx = v5598;

    // 0x14260096a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5291;

    // 0x14260096e: sub rcx, rsi
    rcx = t53;

    // 0x14260097b: add rdx, rcx
    rdx = t54;

    // 0x14260097e: mov r14, r12
    r14 = v5366;

    // 0x142600981: add r15, r12
    r15 = v5366;

    // 0x142600988: add r15, r13
    r15 = v5644;

    // 0x14260099b: imul rdx, rbx
    rdx = t55;

    // 0x14260099f: add rcx, rdx
    rcx = t56;

    // 0x1426009a2: mov rsi, rcx
    rsi = v5682;

    // 0x1426009a9: mov r8, qword ptr [rbp - 0x58]
    r8 = v5368;

    // 0x1426009ad: mov r9, qword ptr [rbp - 0x50]
    r9 = v5394;

    // 0x1426009b1: sub r8, r9
    r8 = t57;

    // 0x1426009b4: mov dl, byte ptr [rbp - 3]
    rdx = t58;

    // 0x1426009b7: mov cl, byte ptr [rbp - 1]
    rcx = t59;

    // 0x1426009ba: or dl, cl
    rdx = t60;

    // 0x1426009c2: or rdx, rbx
    rdx = v5499;

    // 0x1426009c5: imul rdx, r8
    rdx = t61;

    // 0x1426009c9: add rdx, r9
    rdx = t62;

    // 0x1426009cc: mov r12, qword ptr [rbp - 0x60]
    r12 = v3164;

    // 0x1426009d9: or cl, byte ptr [rbp - 2]
    rcx = t59;

    // 0x1426009dc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2890;

    // 0x1426009e3: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5407;

    // 0x1426009ed: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3990;

    // 0x142600a01: mov r8, qword ptr [rbp - 0x40]
    r8 = v3274;

    // 0x142600a08: sub r8, rdx
    r8 = v5828;

    // 0x142600a0b: sub rsi, rdx
    rsi = v5789;

    // 0x142600a0e: add rdx, rdi
    rdx = v5787;

    // 0x142600a11: imul r8, qword ptr [rbp - 0x10]
    r8 = v5836;

    // 0x142600a1c: imul rsi, rbx
    rsi = t63;

    // 0x142600a20: add rsi, rdx
    rsi = t64;

    // 0x142600a33: mov rdi, r14
    rdi = v5634;

    // 0x142600a36: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3536;

    // 0x142600a3d: sub rdi, r10
    rdi = t65;

    // 0x142600a4a: add rdx, rdi
    rdx = t66;

    // 0x142600a4d: add rdx, qword ptr [rbp - 0xa8]
    rdx = t67;

    // 0x142600a54: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3571;

    // 0x142600a5b: mov rax, qword ptr [rbp - 0x28]
    rax = v5381;

    // 0x142600a6f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4546;

    // 0x142600a76: sub r11, rcx
    r11 = t68;

    // 0x142600a84: add r10, rdx
    r10 = v5916;

    // 0x142600a87: mov r13, qword ptr [rbp - 0xc8]
    r13 = v3687;

    // 0x142600a92: add r9, rsi
    r9 = v5984;

    // 0x142600a95: sub rsi, r10
    rsi = t69;

    // 0x142600aa2: add r8, rsi
    r8 = t70;

    // 0x142600aa5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v4346;

    // 0x142600aac: imul r8, r14
    r8 = v6022;

    // 0x142600ab0: mov rsi, r10
    rsi = v5990;

    // 0x142600ab3: add rsi, r8
    rsi = t71;

    // 0x142600ab6: mov rax, qword ptr [rbp - 0x20]
    rax = v5407;

    // 0x142600aba: sub rax, rsi
    rax = t72;

    // 0x142600abd: mov r10, rsi
    r10 = v6038;

    // 0x142600aca: add rsi, rax
    rsi = t73;

    // 0x142600acd: add r8, rdx
    r8 = v6032;

    // 0x142600ad0: sub rdi, r8
    rdi = t74;

    // 0x142600ad3: add rdi, qword ptr [rbp - 0x48]
    rdi = t75;

    // 0x142600ad7: mov r8, qword ptr [rbp - 0x38]
    r8 = v4517;

    // 0x142600adf: sub rdi, rsi
    rdi = v6084;

    // 0x142600aec: add rdx, rdi
    rdx = t76;

    // 0x142600aef: add rsi, r10
    rsi = v6056;

    // 0x142600af2: mov r10, qword ptr [rbp - 0x30]
    r10 = v4888;

    // 0x142600afa: add rsi, rdx
    rsi = v6116;

    // 0x142600b07: sub rax, rsi
    rax = t77;

    // 0x142600b14: add rdx, rsi
    rdx = t78;

    // 0x142600b17: imul rax, rbx
    rax = t79;

    // 0x142600b1b: add rdx, rax
    rdx = t80;

    // 0x142600b26: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5420;

    // 0x142600b41: add rax, r9
    rax = v6004;

    // 0x142600b5e: imul rdx, rbx
    rdx = t81;

    // 0x142600b62: add rsi, rdx
    rsi = t82;

    // 0x142600b77: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4716;

    // 0x142600b81: imul rax, rbx
    rax = t83;

    // 0x142600b85: add rax, rdx
    rax = t84;

    // 0x142600b9a: add rax, r11
    rax = t85;

    // 0x142600baa: imul rax, rbx
    rax = t86;

    // 0x142600bae: add rdx, rax
    rdx = t87;

    // 0x142600bdf: add rdx, rsi
    rdx = v6346;

    // 0x142600be6: sub rsi, rdx
    rsi = v6342;

    // 0x142600bf3: add rdi, rsi
    rdi = v6368;

    // 0x142600bf6: imul rdi, r14
    rdi = v6370;

    // 0x142600c0e: sub rsi, r9
    rsi = v6382;

    // 0x142600c22: sub rsi, r8
    rsi = v6404;

    // 0x142600c32: imul r10, qword ptr [rbp - 0x10]
    r10 = v6436;

    // 0x142600c47: imul r11, rbx
    r11 = t88;

    // 0x142600c4b: add rax, qword ptr [rbp - 0x28]
    rax = v5381;

    // 0x142600c4f: add rax, rdx
    rax = v6470;

    // 0x142600c55: add rax, r9
    rax = v6486;

    // 0x142600c58: add rax, r8
    rax = v6494;

    // 0x142600c5e: add rax, r11
    rax = t89;

    // 0x142600c6b: add rdx, rax
    rdx = t90;

    // 0x142600c6e: add rdx, qword ptr [rbp - 0x18]
    rdx = t91;

    // 0x142600c79: pop rbp
    rbp = v2057;

    // 0x14047b1ed: mov rsp, r12
    rsp = v5754;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5746;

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
    rax = v5884;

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
    rdi = v5516;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047b1fd: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t92;
    *(uint8_t*)0x7fff001fee4e = t93;
    *(uint8_t*)0x7fff001fee4d = t94;
    *(uint8_t*)0x7fff001fee4c = t95;
    *(uint8_t*)0x7fff001fee4b = t96;
    *(uint8_t*)0x7fff001fee4a = t97;
    *(uint8_t*)0x7fff001fee49 = t98;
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
    *(uint8_t*)0x7fff001fee77 = t99;
    *(uint8_t*)0x7fff001fee76 = t100;
    *(uint8_t*)0x7fff001fee75 = t101;
    *(uint8_t*)0x7fff001fee74 = t102;
    *(uint8_t*)0x7fff001fee73 = t103;
    *(uint8_t*)0x7fff001fee72 = t104;
    *(uint8_t*)0x7fff001fee71 = t105;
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
    *(uint8_t*)0x7fff001fee97 = t106;
    *(uint8_t*)0x7fff001fee96 = t107;
    *(uint8_t*)0x7fff001fee95 = t108;
    *(uint8_t*)0x7fff001fee94 = t109;
    *(uint8_t*)0x7fff001fee93 = t110;
    *(uint8_t*)0x7fff001fee92 = t111;
    *(uint8_t*)0x7fff001fee91 = t112;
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
    *(uint8_t*)0x7fff001feecf = t113;
    *(uint8_t*)0x7fff001feece = t114;
    *(uint8_t*)0x7fff001feecd = t115;
    *(uint8_t*)0x7fff001feecc = t116;
    *(uint8_t*)0x7fff001feecb = t117;
    *(uint8_t*)0x7fff001feeca = t118;
    *(uint8_t*)0x7fff001feec9 = t119;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t120;
    *(uint8_t*)0x7fff001fee26 = t121;
    *(uint8_t*)0x7fff001fee25 = t122;
    *(uint8_t*)0x7fff001fee24 = t123;
    *(uint8_t*)0x7fff001fee23 = t124;
    *(uint8_t*)0x7fff001fee22 = t125;
    *(uint8_t*)0x7fff001fee21 = t126;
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
    *(uint8_t*)0x7fff001fef2f = t127;
    *(uint8_t*)0x7fff001fef2e = t128;
    *(uint8_t*)0x7fff001fef2d = t129;
    *(uint8_t*)0x7fff001fef2c = t130;
    *(uint8_t*)0x7fff001fef2b = t131;
    *(uint8_t*)0x7fff001fef2a = t132;
    *(uint8_t*)0x7fff001fef29 = t133;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t134;
    *(uint8_t*)0x7fff001fef3e = t135;
    *(uint8_t*)0x7fff001fef3d = t136;
    *(uint8_t*)0x7fff001fef3c = t137;
    *(uint8_t*)0x7fff001fef3b = t138;
    *(uint8_t*)0x7fff001fef3a = t139;
    *(uint8_t*)0x7fff001fef39 = t140;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t141;
    *(uint8_t*)0x7fff001fef46 = t142;
    *(uint8_t*)0x7fff001fef45 = t143;
    *(uint8_t*)0x7fff001fef44 = t144;
    *(uint8_t*)0x7fff001fef43 = t145;
    *(uint8_t*)0x7fff001fef42 = t146;
    *(uint8_t*)0x7fff001fef41 = t147;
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
    *(uint8_t*)0x7fff001fef67 = t148;
    *(uint8_t*)0x7fff001fef66 = t149;
    *(uint8_t*)0x7fff001fef65 = t150;
    *(uint8_t*)0x7fff001fef64 = t151;
    *(uint8_t*)0x7fff001fef63 = t152;
    *(uint8_t*)0x7fff001fef62 = t153;
    *(uint8_t*)0x7fff001fef61 = t154;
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
    *(uint8_t*)0x7fff001fef97 = t155;
    *(uint8_t*)0x7fff001fef96 = t156;
    *(uint8_t*)0x7fff001fef95 = t157;
    *(uint8_t*)0x7fff001fef94 = t158;
    *(uint8_t*)0x7fff001fef93 = t159;
    *(uint8_t*)0x7fff001fef92 = t160;
    *(uint8_t*)0x7fff001fef91 = t161;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t162;
    *(uint8_t*)0x7fff001fef9e = t163;
    *(uint8_t*)0x7fff001fef9d = t164;
    *(uint8_t*)0x7fff001fef9c = t165;
    *(uint8_t*)0x7fff001fef9b = t166;
    *(uint8_t*)0x7fff001fef9a = t167;
    *(uint8_t*)0x7fff001fef99 = t168;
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
    *(uint8_t*)0x7fff001fefb7 = t169;
    *(uint8_t*)0x7fff001fefb6 = t170;
    *(uint8_t*)0x7fff001fefb5 = t171;
    *(uint8_t*)0x7fff001fefb4 = t172;
    *(uint8_t*)0x7fff001fefb3 = t173;
    *(uint8_t*)0x7fff001fefb2 = t174;
    *(uint8_t*)0x7fff001fefb1 = t175;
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

    // 0x14049620a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429cc9d2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429cc9e0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1429cc9f2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1429cca04: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1429cca19: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x142600049: push rbp
    *(uint8_t*)0x7fff001fee37 = t148;
    *(uint8_t*)0x7fff001fee36 = t149;
    *(uint8_t*)0x7fff001fee35 = t150;
    *(uint8_t*)0x7fff001fee34 = t151;
    *(uint8_t*)0x7fff001fee33 = t152;
    *(uint8_t*)0x7fff001fee32 = t153;
    *(uint8_t*)0x7fff001fee31 = t154;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142600064: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x142600072: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x350dad412350a7cf;

    // 0x142600075: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142600086: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x350dad412350a7d0;

    // 0x14260008d: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v2877;

    // 0x142600156: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v3106;

    // 0x14260018a: cmp rdx, rsi
    *(bytes<0>*)<sym> = v2984;

    // 0x142600191: cmp r9, rsi
    *(bytes<0>*)<sym> = v3130;

    // 0x1426001a4: cmp rdi, r14
    *(bytes<0>*)<sym> = v3148;

    // 0x1426001ad: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426001c1: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = 0xb4;
    *(uint8_t*)0x7fff001fedf6 = 0x73;
    *(uint8_t*)0x7fff001fedf5 = 0xee;
    *(uint8_t*)0x7fff001fedf4 = 0x7a;
    *(uint8_t*)0x7fff001fedf3 = 0xc7;
    *(uint8_t*)0x7fff001fedf2 = 0xc8;
    *(uint8_t*)0x7fff001fedf1 = 0xba;
    *(uint64_t*)0x7fff001fedf0 = v3274;

    // 0x142600269: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2890;

    // 0x1426002a7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t176;
    *(uint8_t*)0x7fff001fed66 = t177;
    *(uint8_t*)0x7fff001fed65 = t178;
    *(uint8_t*)0x7fff001fed64 = t179;
    *(uint8_t*)0x7fff001fed63 = t180;
    *(uint8_t*)0x7fff001fed62 = t181;
    *(uint8_t*)0x7fff001fed61 = t182;
    *(uint64_t*)0x7fff001fed60 = v3536;

    // 0x1426002c1: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x21;
    *(uint8_t*)0x7fff001fed5e = 0x1c;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xf3;
    *(uint8_t*)0x7fff001fed5a = 0xbb;
    *(uint8_t*)0x7fff001fed59 = 0x21;
    *(uint64_t*)0x7fff001fed58 = v3571;

    // 0x142600317: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x74ed1aa6d5718d29;

    // 0x142600327: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3687;

    // 0x142600425: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9914b06e2b346fb;

    // 0x142600435: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3990;

    // 0x14260046b: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xf6;
    *(uint8_t*)0x7fff001fed8e = 0xc1;
    *(uint8_t*)0x7fff001fed8d = 0x6;
    *(uint8_t*)0x7fff001fed8c = 0x31;
    *(uint8_t*)0x7fff001fed8b = 0x54;
    *(uint8_t*)0x7fff001fed8a = 0xbd;
    *(uint8_t*)0x7fff001fed89 = 0xe4;
    *(uint64_t*)0x7fff001fed88 = v4061;

    // 0x142600496: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcee2c9d3dc657529;

    // 0x142600499: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1426004a9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcee2c9d3dc65752a;

    // 0x14260055d: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0x7c;

    // 0x142600566: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4346;

    // 0x1426005c6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc990b1753b555656;

    // 0x1426005fc: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4517;

    // 0x14260060a: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xbc;
    *(uint8_t*)0x7fff001fed9e = 0x80;
    *(uint8_t*)0x7fff001fed9d = 0xa1;
    *(uint8_t*)0x7fff001fed9c = 0x45;
    *(uint8_t*)0x7fff001fed9b = 0xf5;
    *(uint8_t*)0x7fff001fed9a = 0x80;
    *(uint8_t*)0x7fff001fed99 = 0xfc;
    *(uint64_t*)0x7fff001fed98 = v4546;

    // 0x1426006ec: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0xb9;
    *(uint8_t*)0x7fff001feda6 = 0xdb;
    *(uint8_t*)0x7fff001feda5 = 0x31;
    *(uint8_t*)0x7fff001feda4 = 0x15;
    *(uint8_t*)0x7fff001feda3 = 0xf1;
    *(uint8_t*)0x7fff001feda2 = 0x3b;
    *(uint8_t*)0x7fff001feda1 = 0x48;
    *(uint64_t*)0x7fff001feda0 = v4716;

    // 0x142600722: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6c6ffcfe9f724f62;

    // 0x142600736: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4888;

    // 0x142600769: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x5;
    *(uint8_t*)0x7fff001fedee = 0xbe;
    *(uint8_t*)0x7fff001feded = 0xc;
    *(uint8_t*)0x7fff001fedec = 0xb7;
    *(uint8_t*)0x7fff001fedeb = 0x48;
    *(uint8_t*)0x7fff001fedea = 0x9f;
    *(uint8_t*)0x7fff001fede9 = 0x15;
    *(uint64_t*)0x7fff001fede8 = v4959;

    // 0x142600773: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0xda;
    *(uint8_t*)0x7fff001fedc6 = 0x61;
    *(uint8_t*)0x7fff001fedc5 = 0x9c;
    *(uint8_t*)0x7fff001fedc4 = 0xb;
    *(uint8_t*)0x7fff001fedc3 = 0x8c;
    *(uint8_t*)0x7fff001fedc2 = 0xf1;
    *(uint8_t*)0x7fff001fedc1 = 0x80;
    *(uint64_t*)0x7fff001fedc0 = v4378;

    // 0x14260077d: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4781;

    // 0x142600799: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xda;
    *(uint8_t*)0x7fff001fedb6 = 0x61;
    *(uint8_t*)0x7fff001fedb5 = 0x9c;
    *(uint8_t*)0x7fff001fedb4 = 0xb;
    *(uint8_t*)0x7fff001fedb3 = 0x8c;
    *(uint8_t*)0x7fff001fedb2 = 0xf1;
    *(uint8_t*)0x7fff001fedb1 = 0x80;
    *(uint64_t*)0x7fff001fedb0 = v5041;

    // 0x14260086c: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5278;

    // 0x142600874: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x64;
    *(uint8_t*)0x7fff001fedce = 0x25;
    *(uint8_t*)0x7fff001fedcd = 0x40;
    *(uint8_t*)0x7fff001fedcc = 0xb8;
    *(uint8_t*)0x7fff001fedcb = 0x7f;
    *(uint8_t*)0x7fff001fedca = 0x7b;
    *(uint8_t*)0x7fff001fedc9 = 0xd6;
    *(uint64_t*)0x7fff001fedc8 = v5291;

    // 0x1426008a3: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v3164;

    // 0x1426008ae: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t183;
    *(uint8_t*)0x7fff001fedde = t184;
    *(uint8_t*)0x7fff001feddd = t185;
    *(uint8_t*)0x7fff001feddc = t186;
    *(uint8_t*)0x7fff001feddb = t187;
    *(uint8_t*)0x7fff001fedda = t188;
    *(uint8_t*)0x7fff001fedd9 = t189;
    *(uint64_t*)0x7fff001fedd8 = v5368;

    // 0x1426008b9: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v5381;

    // 0x1426008c4: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t190;
    *(uint8_t*)0x7fff001fede6 = t191;
    *(uint8_t*)0x7fff001fede5 = t192;
    *(uint8_t*)0x7fff001fede4 = t193;
    *(uint8_t*)0x7fff001fede3 = t194;
    *(uint8_t*)0x7fff001fede2 = t195;
    *(uint8_t*)0x7fff001fede1 = t196;
    *(uint64_t*)0x7fff001fede0 = v5394;

    // 0x1426008cf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x67;
    *(uint8_t*)0x7fff001fee16 = 0x64;
    *(uint8_t*)0x7fff001fee15 = 0x19;
    *(uint8_t*)0x7fff001fee14 = 0xf8;
    *(uint8_t*)0x7fff001fee13 = 0xd6;
    *(uint8_t*)0x7fff001fee12 = 0x45;
    *(uint8_t*)0x7fff001fee11 = 0xac;
    *(uint64_t*)0x7fff001fee10 = v5407;

    // 0x1426008da: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xd5;
    *(uint8_t*)0x7fff001fedae = 0x53;
    *(uint8_t*)0x7fff001fedad = 0x31;
    *(uint8_t*)0x7fff001fedac = 0x90;
    *(uint8_t*)0x7fff001fedab = 0x9;
    *(uint8_t*)0x7fff001fedaa = 0xe0;
    *(uint8_t*)0x7fff001feda9 = 0x45;
    *(uint64_t*)0x7fff001feda8 = v5420;

    // 0x1426008f0: mov qword ptr [r14 + rbx], rcx
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x73;
    *(uint8_t*)0x7fff001ff00d = 0xee;
    *(uint8_t*)0x7fff001ff00c = 0x7a;
    *(uint8_t*)0x7fff001ff00b = 0xc7;
    *(uint8_t*)0x7fff001ff00a = 0xc8;
    *(uint8_t*)0x7fff001ff009 = 0xba;
    *(uint64_t*)0x7fff001ff008 = v5433;

    // 0x14260090d: cmp r8, rcx
    *(bytes<0>*)<sym> = t197;

    // 0x142600913: movzx eax, al
    *(bytes<0>*)<sym> = t198;
    *(bytes<0>*)<sym> = t199;

    // 0x142600916: and ebx, eax
    *(bytes<0>*)<sym> = t200;

    // 0x1426009a5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t201;
    *(uint8_t*)0x7fff001fee1e = t202;
    *(uint8_t*)0x7fff001fee1d = t203;
    *(uint8_t*)0x7fff001fee1c = t204;
    *(uint8_t*)0x7fff001fee1b = t205;
    *(uint8_t*)0x7fff001fee1a = t206;
    *(uint8_t*)0x7fff001fee19 = t207;
    *(uint64_t*)0x7fff001fee18 = v5682;

    // 0x1426009d0: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t208;
    *(uint8_t*)0x7fff001fee46 = t209;
    *(uint8_t*)0x7fff001fee45 = t210;
    *(uint8_t*)0x7fff001fee44 = t211;
    *(uint8_t*)0x7fff001fee43 = t212;
    *(uint8_t*)0x7fff001fee42 = t213;
    *(uint8_t*)0x7fff001fee41 = t214;
    *(uint64_t*)0x7fff001fee40 = v5690;

    // 0x1426009d4: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t215;
    *(uint8_t*)0x7fff001fee4e = t216;
    *(uint8_t*)0x7fff001fee4d = t217;
    *(uint8_t*)0x7fff001fee4c = t218;
    *(uint8_t*)0x7fff001fee4b = t219;
    *(uint8_t*)0x7fff001fee4a = t220;
    *(uint8_t*)0x7fff001fee49 = t221;
    *(uint64_t*)0x7fff001fee48 = v5746;

    // 0x142600a23: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t222;
    *(uint8_t*)0x7fff001fef36 = t223;
    *(uint8_t*)0x7fff001fef35 = t224;
    *(uint8_t*)0x7fff001fef34 = t225;
    *(uint8_t*)0x7fff001fef33 = t226;
    *(uint8_t*)0x7fff001fef32 = t227;
    *(uint8_t*)0x7fff001fef31 = t228;
    *(uint64_t*)0x7fff001fef30 = v5884;

    // 0x142600a2b: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t229;
    *(uint8_t*)0x7fff001fef9e = t230;
    *(uint8_t*)0x7fff001fef9d = t231;
    *(uint8_t*)0x7fff001fef9c = t232;
    *(uint8_t*)0x7fff001fef9b = t233;
    *(uint8_t*)0x7fff001fef9a = t234;
    *(uint8_t*)0x7fff001fef99 = t235;
    *(uint64_t*)0x7fff001fef98 = v5516;

    // 0x142600b1e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t236;
    *(uint8_t*)0x7fff001fefde = t237;
    *(uint8_t*)0x7fff001fefdd = t238;
    *(uint8_t*)0x7fff001fefdc = t239;
    *(uint8_t*)0x7fff001fefdb = t240;
    *(uint8_t*)0x7fff001fefda = t241;
    *(uint8_t*)0x7fff001fefd9 = t242;
    *(uint64_t*)0x7fff001fefd8 = v6162;

    // 0x142600b65: mov qword ptr [r12 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t243;
    *(uint8_t*)0x7fff001fefe6 = t244;
    *(uint8_t*)0x7fff001fefe5 = t245;
    *(uint8_t*)0x7fff001fefe4 = t246;
    *(uint8_t*)0x7fff001fefe3 = t247;
    *(uint8_t*)0x7fff001fefe2 = t248;
    *(uint8_t*)0x7fff001fefe1 = t249;
    *(uint64_t*)0x7fff001fefe0 = v6237;

    // 0x142600b88: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t250;
    *(uint8_t*)0x7fff001fefee = t251;
    *(uint8_t*)0x7fff001fefed = t252;
    *(uint8_t*)0x7fff001fefec = t253;
    *(uint8_t*)0x7fff001fefeb = t254;
    *(uint8_t*)0x7fff001fefea = t255;
    *(uint8_t*)0x7fff001fefe9 = t256;
    *(uint64_t*)0x7fff001fefe8 = v6272;

    // 0x142600bb1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint8_t*)0x7fff001feff7 = t257;
    *(uint8_t*)0x7fff001feff6 = t258;
    *(uint8_t*)0x7fff001feff5 = t259;
    *(uint8_t*)0x7fff001feff4 = t260;
    *(uint8_t*)0x7fff001feff3 = t261;
    *(uint8_t*)0x7fff001feff2 = t262;
    *(uint8_t*)0x7fff001feff1 = t263;
    *(uint64_t*)0x7fff001feff0 = v6315;

    // 0x14047b1f0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xb1;
    *(uint64_t*)0x7fff001fee38 = 0x14047b1f5;

    // 0x14047b1fd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb2;
    *(uint64_t*)0x7fff001feff8 = 0x14047b201;

    // 0xb473ee7ac7c8ba93: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t264;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t264;

    // 0xb473ee7ac7c8ba95: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t265;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t265;

    // 0xb473ee7ac7c8ba97: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t266;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t266;

    // 0xb473ee7ac7c8ba99: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t267;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t267;

    // 0xb473ee7ac7c8ba9b: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t268;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t268;

    // 0xb473ee7ac7c8ba9d: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t269;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t269;

    // 0xb473ee7ac7c8ba9f: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t270;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t270;

    // 0xb473ee7ac7c8baa1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t271;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t271;

    // 0xb473ee7ac7c8baa3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t272;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t272;

    // 0xb473ee7ac7c8baa5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t273;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t273;

    // 0xb473ee7ac7c8baa7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t274;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t274;

    // 0xb473ee7ac7c8baa9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t275;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t275;

    // 0xb473ee7ac7c8baab: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t276;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t276;

    // 0xb473ee7ac7c8baad: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t277;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t277;

    // 0xb473ee7ac7c8baaf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t278;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t278;

    // 0xb473ee7ac7c8bab1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t279;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t279;

    // 0xb473ee7ac7c8bab3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t280;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t280;

    // 0xb473ee7ac7c8bab5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t281;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t281;

    // 0xb473ee7ac7c8bab7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t282;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t282;

    // 0xb473ee7ac7c8bab9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t283;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t283;

    // 0xb473ee7ac7c8babb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t284;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t284;

    // 0xb473ee7ac7c8babd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t285;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t285;

    // 0xb473ee7ac7c8babf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t286;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t286;

    // 0xb473ee7ac7c8bac1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t287;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t287;

    // 0xb473ee7ac7c8bac3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t288;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t288;

    // 0xb473ee7ac7c8bac5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t289;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t289;

    // 0xb473ee7ac7c8bac7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t290;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t290;

    // 0xb473ee7ac7c8bac9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t291;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t291;

    // 0xb473ee7ac7c8bacb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t292;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t292;

    // 0xb473ee7ac7c8bacd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t293;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t293;

    // 0xb473ee7ac7c8bacf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t294;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t294;

    // 0xb473ee7ac7c8bad1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t295;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t295;

    // 0xb473ee7ac7c8bad3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t296;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t296;

    // 0xb473ee7ac7c8bad5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t297;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t297;

    // 0xb473ee7ac7c8bad7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t298;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t298;

    // 0xb473ee7ac7c8bad9: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t299;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t299;

    // 0xb473ee7ac7c8badb: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t300;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t300;

    // 0xb473ee7ac7c8badd: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t301;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t301;

    // 0xb473ee7ac7c8badf: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t302;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t302;

    // 0xb473ee7ac7c8bae1: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t303;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t303;

    // 0xb473ee7ac7c8bae3: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t304;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t304;

    // 0xb473ee7ac7c8bae5: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t305;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t305;

    // 0xb473ee7ac7c8bae7: add byte ptr [rax], al
    *(uint8_t*)0xb473ee7ac7c8ba93 = t306;
    *(uint8_t*)0xb473ee7ac7c8ba93 = t306;
```
