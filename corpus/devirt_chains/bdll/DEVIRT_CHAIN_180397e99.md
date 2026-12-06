# Devirtualized pseudocode — chain bdll_180397e99

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180397e99` |
| seed | `0xe9bdec8d207e6421` |
| insns_emulated | `3164` |
| expected_insns | `730` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x371f807e272d02c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 736 |
| raw mem_writes | 5702 |
| stmts after lifting | 1850 |
| constant-only writes before fold | 1111 |
| constant-only writes after fold  | 1111 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 518 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x738e89063da4688c
   rcx = 0x8e55b5839fe5d653
   rdx = 0xb00c82fe580f14f8
   r12 = 0xb52c1478db32e88e
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x371f807e272d02c2
```

## CSE common sub-expressions

```
    t1 = (v2805 - v2846)
    t2 = (v2980 - v2846)
    t3 = (v2932 + v2846)
    t4 = (v2990 - v2932)
    t5 = (v3052 - v2846)
    t6 = (v3054 - v2932)
    t7 = (v4540 ^ v4538)
    t8 = (v4542 * v4538)
    t9 = (v4553 >> 0x3c)
   t10 = (v4562 >> 0x20)
   t11 = (v4564 >> (zext<64>(extract<7:0>(v4555)) & 0x3f))
   t12 = (v4571 ^ v4549)
   t13 = (v4588 * v4538)
   t14 = (v4601 ^ v4599)
   t15 = (v4603 * v4599)
   t16 = (v4614 >> 0x3c)
   t17 = (v4623 >> 0x20)
   t18 = (v4625 >> (zext<64>(extract<7:0>(v4616)) & 0x3f))
   t19 = (v4632 ^ v4610)
   t20 = (v4639 * v4599)
   t21 = (v4646 ^ v4595)
   t22 = (v4659 ^ v4657)
   t23 = (v4661 * v4657)
   t24 = (v4672 >> 0x3c)
   t25 = (v4681 >> 0x20)
   t26 = (v4683 >> (zext<64>(extract<7:0>(v4674)) & 0x3f))
   t27 = (v4697 ^ v4650)
   t28 = (v4690 ^ v4668)
   t29 = (v4706 * v4657)
   t30 = (v4713 ^ v4595)
   t31 = (v4724 ^ v4717)
   t32 = (v4726 | v4699)
   t33 = (v4742 ^ v4740)
   t34 = (v4755 * v4740)
   t35 = (v4766 >> 0x3c)
   t36 = (v4775 >> 0x20)
   t37 = (v4777 >> (zext<64>(extract<7:0>(v4768)) & 0x3f))
   t38 = (v4784 ^ v4762)
   t39 = (v4791 * v4740)
   t40 = (v4798 ^ v4595)
   t41 = (v4809 ^ v4802)
   t42 = (v4811 | v4733)
   t43 = concat(0x0, ((v4862 == 1) ? 0x1 : 0x0))
   t44 = (v3050 ^ v4875)
   t45 = (v4877 * v4875)
   t46 = (v4888 >> 0x3c)
   t47 = (v4897 >> 0x20)
   t48 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t49 = (v4906 ^ v4884)
   t50 = (v4913 * v4875)
   t51 = (v4920 ^ v4595)
   t52 = (v4973 + v4965)
   t53 = (v5076 - v5078)
   t54 = (v5080 - v5069)
   t55 = (v5096 + v5088)
   t56 = (v5203 & v5205)
   t57 = (v5207 + v5207)
   t58 = (v5205 + v5222)
   t59 = (v5224 - v5214)
   t60 = (v5226 & v5236)
   t61 = (v5245 >> 0x24)
   t62 = (v5205 >> 0x23)
   t63 = zext<?>(v5261)
   t64 = zext<?>(v5277)
   t65 = (v5228 & v5236)
   t66 = zext<?>(v5301)
   t67 = zext<?>(v5310)
   t68 = (v5311 << 0x24)
   t69 = (v5319 | v5286)
   t70 = (v5333 - v5326)
   t71 = (v5357 - v5349)
   t72 = (v5395 - v5349)
   t73 = -(v5349)
   t74 = (v4924 - v5998)
   t75 = (v6133 + v6125)
   t76 = (v6582 * v6580)
   t77 = (v6588 >> 0x20)
   t78 = (v6597 >> 0x3c)
   t79 = (v6590 >> (zext<64>(extract<7:0>(v6599)) & 0x3f))
   t80 = (v6606 ^ v6584)
   t81 = (v6613 * v6580)
   t82 = (v6620 ^ v6578)
   t83 = (v6631 * v6624)
   t84 = (v6637 ^ v6578)
   t85 = (v6639 ^ v6633)
   t86 = (v6653 * v6624)
   t87 = (v6659 ^ v6655)
   t88 = (v6668 * v6624)
   t89 = (v6674 - v6670)
   t90 = extract<63:56>(v2059)
   t91 = extract<55:48>(v2059)
   t92 = extract<47:40>(v2059)
   t93 = extract<39:32>(v2059)
   t94 = extract<31:24>(v2059)
   t95 = extract<23:16>(v2059)
   t96 = extract<15:8>(v2059)
   t97 = extract<63:56>(v2050)
   t98 = extract<55:48>(v2050)
   t99 = extract<47:40>(v2050)
  t100 = extract<39:32>(v2050)
  t101 = extract<31:24>(v2050)
  t102 = extract<23:16>(v2050)
  t103 = extract<15:8>(v2050)
  t104 = extract<63:56>(v2056)
  t105 = extract<55:48>(v2056)
  t106 = extract<47:40>(v2056)
  t107 = extract<39:32>(v2056)
  t108 = extract<31:24>(v2056)
  t109 = extract<23:16>(v2056)
  t110 = extract<15:8>(v2056)
  t111 = extract<63:56>(v2048)
  t112 = extract<55:48>(v2048)
  t113 = extract<47:40>(v2048)
  t114 = extract<39:32>(v2048)
  t115 = extract<31:24>(v2048)
  t116 = extract<23:16>(v2048)
  t117 = extract<15:8>(v2048)
  t118 = extract<63:56>(v2049)
  t119 = extract<55:48>(v2049)
  t120 = extract<47:40>(v2049)
  t121 = extract<39:32>(v2049)
  t122 = extract<31:24>(v2049)
  t123 = extract<23:16>(v2049)
  t124 = extract<15:8>(v2049)
  t125 = extract<63:56>(v2055)
  t126 = extract<55:48>(v2055)
  t127 = extract<47:40>(v2055)
  t128 = extract<39:32>(v2055)
  t129 = extract<31:24>(v2055)
  t130 = extract<23:16>(v2055)
  t131 = extract<15:8>(v2055)
  t132 = extract<63:56>(v2054)
  t133 = extract<55:48>(v2054)
  t134 = extract<47:40>(v2054)
  t135 = extract<39:32>(v2054)
  t136 = extract<31:24>(v2054)
  t137 = extract<23:16>(v2054)
  t138 = extract<15:8>(v2054)
  t139 = extract<63:56>(v2051)
  t140 = extract<55:48>(v2051)
  t141 = extract<47:40>(v2051)
  t142 = extract<39:32>(v2051)
  t143 = extract<31:24>(v2051)
  t144 = extract<23:16>(v2051)
  t145 = extract<15:8>(v2051)
  t146 = extract<63:56>(v2247)
  t147 = extract<55:48>(v2247)
  t148 = extract<47:40>(v2247)
  t149 = extract<39:32>(v2247)
  t150 = extract<31:24>(v2247)
  t151 = extract<23:16>(v2247)
  t152 = extract<15:8>(v2247)
  t153 = extract<63:56>(v2058)
  t154 = extract<55:48>(v2058)
  t155 = extract<47:40>(v2058)
  t156 = extract<39:32>(v2058)
  t157 = extract<31:24>(v2058)
  t158 = extract<23:16>(v2058)
  t159 = extract<15:8>(v2058)
  t160 = extract<63:56>(v2053)
  t161 = extract<55:48>(v2053)
  t162 = extract<47:40>(v2053)
  t163 = extract<39:32>(v2053)
  t164 = extract<31:24>(v2053)
  t165 = extract<23:16>(v2053)
  t166 = extract<15:8>(v2053)
  t167 = extract<63:56>(v2057)
  t168 = extract<55:48>(v2057)
  t169 = extract<47:40>(v2057)
  t170 = extract<39:32>(v2057)
  t171 = extract<31:24>(v2057)
  t172 = extract<23:16>(v2057)
  t173 = extract<15:8>(v2057)
  t174 = extract<63:56>(v2805)
  t175 = extract<55:48>(v2805)
  t176 = extract<47:40>(v2805)
  t177 = extract<39:32>(v2805)
  t178 = extract<31:24>(v2805)
  t179 = extract<23:16>(v2805)
  t180 = extract<15:8>(v2805)
  t181 = extract<63:56>(v2818)
  t182 = extract<55:48>(v2818)
  t183 = extract<47:40>(v2818)
  t184 = extract<39:32>(v2818)
  t185 = extract<31:24>(v2818)
  t186 = extract<23:16>(v2818)
  t187 = extract<15:8>(v2818)
  t188 = extract<63:56>(v3095)
  t189 = extract<55:48>(v3095)
  t190 = extract<47:40>(v3095)
  t191 = extract<39:32>(v3095)
  t192 = extract<31:24>(v3095)
  t193 = extract<23:16>(v3095)
  t194 = extract<15:8>(v3095)
  t195 = extract<63:56>(v3108)
  t196 = extract<55:48>(v3108)
  t197 = extract<47:40>(v3108)
  t198 = extract<39:32>(v3108)
  t199 = extract<31:24>(v3108)
  t200 = extract<23:16>(v3108)
  t201 = extract<15:8>(v3108)
  t202 = extract<63:56>(v3134)
  t203 = extract<55:48>(v3134)
  t204 = extract<47:40>(v3134)
  t205 = extract<39:32>(v3134)
  t206 = extract<31:24>(v3134)
  t207 = extract<23:16>(v3134)
  t208 = extract<15:8>(v3134)
  t209 = extract<63:56>(v3164)
  t210 = extract<55:48>(v3164)
  t211 = extract<47:40>(v3164)
  t212 = extract<39:32>(v3164)
  t213 = extract<31:24>(v3164)
  t214 = extract<23:16>(v3164)
  t215 = extract<15:8>(v3164)
  t216 = extract<63:56>(v3147)
  t217 = extract<55:48>(v3147)
  t218 = extract<47:40>(v3147)
  t219 = extract<39:32>(v3147)
  t220 = extract<31:24>(v3147)
  t221 = extract<23:16>(v3147)
  t222 = extract<15:8>(v3147)
  t223 = extract<63:56>(v3149)
  t224 = extract<55:48>(v3149)
  t225 = extract<47:40>(v3149)
  t226 = extract<39:32>(v3149)
  t227 = extract<31:24>(v3149)
  t228 = extract<23:16>(v3149)
  t229 = extract<15:8>(v3149)
  t230 = extract<63:56>(v3050)
  t231 = extract<55:48>(v3050)
  t232 = extract<47:40>(v3050)
  t233 = extract<39:32>(v3050)
  t234 = extract<31:24>(v3050)
  t235 = extract<23:16>(v3050)
  t236 = extract<15:8>(v3050)
  t237 = (extract<31:0>(v5254) & 0x57f49bb)
  t238 = (v5238 - v5222)
  t239 = (extract<31:0>(v5247) + zext<?>(v5271))
  t240 = (v5238 - v5286)
  t241 = (v5277 - (v5261 + zext<?>(v5295)))
  t242 = (v5301 + 0x2bfa4dd)
  t243 = extract<63:56>(v5527)
  t244 = extract<55:48>(v5527)
  t245 = extract<47:40>(v5527)
  t246 = extract<39:32>(v5527)
  t247 = extract<31:24>(v5527)
  t248 = extract<23:16>(v5527)
  t249 = extract<15:8>(v5527)
  t250 = extract<63:56>(v6436)
  t251 = extract<55:48>(v6436)
  t252 = extract<47:40>(v6436)
  t253 = extract<39:32>(v6436)
  t254 = extract<31:24>(v6436)
  t255 = extract<23:16>(v6436)
  t256 = extract<15:8>(v6436)
  t257 = extract<63:56>(v6440)
  t258 = extract<55:48>(v6440)
  t259 = extract<47:40>(v6440)
  t260 = extract<39:32>(v6440)
  t261 = extract<31:24>(v6440)
  t262 = extract<23:16>(v6440)
  t263 = extract<15:8>(v6440)
  t264 = extract<63:56>(v6456)
  t265 = extract<55:48>(v6456)
  t266 = extract<47:40>(v6456)
  t267 = extract<39:32>(v6456)
  t268 = extract<31:24>(v6456)
  t269 = extract<23:16>(v6456)
  t270 = extract<15:8>(v6456)
  t271 = extract<63:56>(v6414)
  t272 = extract<55:48>(v6414)
  t273 = extract<47:40>(v6414)
  t274 = extract<39:32>(v6414)
  t275 = extract<31:24>(v6414)
  t276 = extract<23:16>(v6414)
  t277 = extract<15:8>(v6414)
  t278 = extract<63:56>(v6448)
  t279 = extract<55:48>(v6448)
  t280 = extract<47:40>(v6448)
  t281 = extract<39:32>(v6448)
  t282 = extract<31:24>(v6448)
  t283 = extract<23:16>(v6448)
  t284 = extract<15:8>(v6448)
  t285 = extract<7:0>(v6670)
  t286 = (0x2 * extract<7:0>(v6670))
  t287 = (0x3 * extract<7:0>(v6670))
  t288 = (0x4 * extract<7:0>(v6670))
  t289 = (0x5 * extract<7:0>(v6670))
  t290 = (0x6 * extract<7:0>(v6670))
  t291 = (0x7 * extract<7:0>(v6670))
  t292 = (0x8 * extract<7:0>(v6670))
  t293 = (0x9 * extract<7:0>(v6670))
  t294 = (0xa * extract<7:0>(v6670))
  t295 = (0xb * extract<7:0>(v6670))
  t296 = (0xc * extract<7:0>(v6670))
  t297 = (0xd * extract<7:0>(v6670))
  t298 = (0xe * extract<7:0>(v6670))
  t299 = (0xf * extract<7:0>(v6670))
  t300 = (0x10 * extract<7:0>(v6670))
  t301 = (0x11 * extract<7:0>(v6670))
  t302 = (0x12 * extract<7:0>(v6670))
  t303 = (0x13 * extract<7:0>(v6670))
  t304 = (0x14 * extract<7:0>(v6670))
  t305 = (0x15 * extract<7:0>(v6670))
  t306 = (0x16 * extract<7:0>(v6670))
  t307 = (0x17 * extract<7:0>(v6670))
  t308 = (0x18 * extract<7:0>(v6670))
  t309 = (0x19 * extract<7:0>(v6670))
  t310 = (0x1a * extract<7:0>(v6670))
  t311 = (0x1b * extract<7:0>(v6670))
  t312 = (0x1c * extract<7:0>(v6670))
  t313 = (0x1d * extract<7:0>(v6670))
  t314 = (0x1e * extract<7:0>(v6670))
  t315 = (0x1f * extract<7:0>(v6670))
  t316 = (0x20 * extract<7:0>(v6670))
  t317 = (0x21 * extract<7:0>(v6670))
  t318 = (0x22 * extract<7:0>(v6670))
  t319 = (0x23 * extract<7:0>(v6670))
  t320 = (0x24 * extract<7:0>(v6670))
  t321 = (0x25 * extract<7:0>(v6670))
  t322 = (0x26 * extract<7:0>(v6670))
  t323 = (0x27 * extract<7:0>(v6670))
  t324 = (0x28 * extract<7:0>(v6670))
  t325 = (0x29 * extract<7:0>(v6670))
  t326 = (0x2a * extract<7:0>(v6670))
  t327 = (0x2b * extract<7:0>(v6670))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f20d3a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180db8984: mov rbp, rsp
    rbp = v2783;

    // 0x180db898e: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180db899d: mov r11, qword ptr [r12 + 0x138]
    r11 = v2053;

    // 0x180db89ac: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x180db89bb: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x180db89ca: sub rax, rcx
    rax = t1;

    // 0x180db8a08: imul rdx, rax
    rdx = v2848;

    // 0x180db8a33: mov r8, r11
    r8 = v2818;

    // 0x180db8a36: sub r8, rcx
    r8 = t2;

    // 0x180db8a39: imul r8, rsi
    r8 = v2982;

    // 0x180db8a3d: lea rsi, [rdx + rcx]
    rsi = t3;

    // 0x180db8a41: sub r8, rdx
    r8 = t4;

    // 0x180db8a48: add rsi, r8
    rsi = v2994;

    // 0x180db8a5f: mov rbx, r11
    rbx = v3033;

    // 0x180db8a66: mov r11, r12
    r11 = v2673;

    // 0x180db8a69: mov r12, qword ptr [r12 + 0x78]
    r12 = v2048;

    // 0x180db8a6e: mov r9, r12
    r9 = v3050;

    // 0x180db8a71: sub r9, rcx
    r9 = t5;

    // 0x180db8a74: sub r9, rdx
    r9 = t6;

    // 0x180db8a77: sub r9, r8
    r9 = v3062;

    // 0x180db8a7e: mov rcx, qword ptr [r11]
    rcx = v2710;

    // 0x180db8a85: mov rcx, qword ptr [r11 + 8]
    rcx = v2059;

    // 0x180db8a90: mov rcx, qword ptr [r11 + 0x38]
    rcx = v2050;

    // 0x180db8a98: mov rcx, qword ptr [r11 + 0x50]
    rcx = v2234;

    // 0x180db8aa3: mov rcx, qword ptr [r11 + 0x80]
    rcx = v2049;

    // 0x180db8ab1: mov rdx, qword ptr [r11 + 0xa0]
    rdx = v2055;

    // 0x180db8ab8: mov rcx, qword ptr [r11 + 0xb8]
    rcx = v2054;

    // 0x180db8abf: mov r15, qword ptr [r11 + 0xc0]
    r15 = v2398;

    // 0x180db8acd: mov r8, qword ptr [r11 + 0xc8]
    r8 = v2051;

    // 0x180db8adb: mov rax, qword ptr [r11 + 0x170]
    rax = v2411;

    // 0x180db8b01: mov r9, r8
    r9 = v3203;

    // 0x180db8b1f: add rsi, r10
    rsi = v3235;

    // 0x180db8b54: add rdx, rsi
    rdx = v3306;

    // 0x180db8b6f: mov r10, r11
    r10 = v3190;

    // 0x180db8b72: mov rdx, r11
    rdx = v3190;

    // 0x180db8b75: xor rdx, rsi
    rdx = v3335;

    // 0x180db8b7c: mov rcx, rdx
    rcx = v3348;

    // 0x180db8b83: mov r8, rdx
    r8 = v3348;

    // 0x180db8b90: mov r11, r8
    r11 = v3377;

    // 0x180db8b9d: mov r9, r10
    r9 = v3337;

    // 0x180db8ba0: xor r9, r8
    r9 = v3386;

    // 0x180db8ba7: mov rcx, r9
    rcx = v3397;

    // 0x180db8bae: mov rdx, r9
    rdx = v3397;

    // 0x180db8bcd: mov r8, r10
    r8 = v3337;

    // 0x180db8bd0: xor r8, rsi
    r8 = v3441;

    // 0x180db8bd7: mov rcx, r8
    rcx = v3452;

    // 0x180db8bde: mov r9, r8
    r9 = v3452;

    // 0x180db8c09: mov r9, r10
    r9 = v3337;

    // 0x180db8c0c: mov r15, r10
    r15 = v3337;

    // 0x180db8c0f: xor r9, rsi
    r9 = v3508;

    // 0x180db8c16: mov rcx, r9
    rcx = v3521;

    // 0x180db8c1d: mov r10, r9
    r10 = v3521;

    // 0x180db8c67: mov r9, r15
    r9 = v3512;

    // 0x180db8c6a: xor r9, r8
    r9 = v3621;

    // 0x180db8c71: mov rcx, r9
    rcx = v3632;

    // 0x180db8c78: mov r10, r9
    r10 = v3632;

    // 0x180db8ca3: mov r11, rcx
    r11 = v3693;

    // 0x180db8cb7: mov r9, r15
    r9 = v3512;

    // 0x180db8cba: xor r9, r8
    r9 = v3713;

    // 0x180db8cc1: mov rcx, r9
    rcx = v3724;

    // 0x180db8cc8: mov rdx, r9
    rdx = v3724;

    // 0x180db8cdf: mov rbx, r15
    rbx = v3512;

    // 0x180db8ce2: xor rbx, r10
    rbx = v3760;

    // 0x180db8ce9: mov rcx, rbx
    rcx = v3771;

    // 0x180db8cf0: mov r9, rbx
    r9 = v3771;

    // 0x180db8d12: mov r10, r15
    r10 = v3512;

    // 0x180db8d15: mov r13, r15
    r13 = v3512;

    // 0x180db8d1f: xor r10, r8
    r10 = v3822;

    // 0x180db8d26: mov rcx, r10
    rcx = v3846;

    // 0x180db8d2d: mov rbx, r10
    rbx = v3846;

    // 0x180db8d44: mov r15, rcx
    r15 = v3877;

    // 0x180db8d65: mov rbx, rcx
    rbx = v3917;

    // 0x180db8d79: mov r9, r13
    r9 = v3826;

    // 0x180db8d7c: xor r9, r8
    r9 = v3937;

    // 0x180db8d83: mov rcx, r9
    rcx = v3948;

    // 0x180db8d8a: mov r10, r9
    r10 = v3948;

    // 0x180db8dab: mov rdx, rcx
    rdx = v3997;

    // 0x180db8db9: mov r13, r14
    r13 = v2844;

    // 0x180db8dcf: sub r11, rsi
    r11 = v4043;

    // 0x180db8ddd: mov rcx, rbx
    rcx = v3924;

    // 0x180db8df5: add r11, rsi
    r11 = v4017;

    // 0x180db8e02: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3177;

    // 0x180db8e06: mov rsi, rdx
    rsi = v4121;

    // 0x180db8e09: xor rsi, r8
    rsi = v4119;

    // 0x180db8e10: mov rcx, rsi
    rcx = v4132;

    // 0x180db8e17: mov rdi, rsi
    rdi = v4132;

    // 0x180db8e2e: mov r10, rdx
    r10 = v4121;

    // 0x180db8e31: xor r10, r9
    r10 = v4168;

    // 0x180db8e38: mov rcx, r10
    rcx = v4179;

    // 0x180db8e3f: mov rsi, r10
    rsi = v4179;

    // 0x180db8e61: mov r9, rdx
    r9 = v4121;

    // 0x180db8e64: xor r9, r8
    r9 = v4230;

    // 0x180db8e6b: mov rcx, r9
    rcx = v4241;

    // 0x180db8e72: mov r10, r9
    r10 = v4241;

    // 0x180db8ea3: mov r9, rdi
    r9 = v4306;

    // 0x180db8eb7: mov r8, rdx
    r8 = v4121;

    // 0x180db8eba: xor r8, rdi
    r8 = v4326;

    // 0x180db8ec1: mov rcx, r8
    rcx = v4337;

    // 0x180db8ec8: mov rbx, r8
    rbx = v4337;

    // 0x180db8ee6: sub r15, r11
    r15 = v4384;

    // 0x180db8ef0: mov r8, r13
    r8 = v4021;

    // 0x180db8ef3: mov rax, qword ptr [rbp - 0x10]
    rax = v2967;

    // 0x180db8f07: sub r10, rdi
    r10 = v4413;

    // 0x180db8f3f: add rdi, r10
    rdi = v4436;

    // 0x180db8f4c: sub r9, rdi
    r9 = v4516;

    // 0x180db8f53: add rdi, r9
    rdi = v4526;

    // 0x180db8f60: mov rax, r12
    rax = v3050;

    // 0x180db8f63: xor rax, rbx
    rax = t7;

    // 0x180db8f66: imul rax, rbx
    rax = t8;

    // 0x180db8f6a: mov rcx, rax
    rcx = v4549;

    // 0x180db8f6d: shr rcx, 0x3c
    rcx = t9;

    // 0x180db8f71: mov rdx, rax
    rdx = v4549;

    // 0x180db8f74: shr rdx, 0x20
    rdx = t10;

    // 0x180db8f78: shr rdx, cl
    rdx = t11;

    // 0x180db8f85: sub rsi, rdi
    rsi = v4578;

    // 0x180db8f88: xor rdx, rax
    rdx = t12;

    // 0x180db8f8b: imul rdx, rbx
    rdx = t13;

    // 0x180db8f99: mov rbx, r12
    rbx = v3050;

    // 0x180db8f9c: xor rbx, rax
    rbx = t14;

    // 0x180db8f9f: imul rbx, rax
    rbx = t15;

    // 0x180db8fa3: mov rcx, rbx
    rcx = v4610;

    // 0x180db8fa6: shr rcx, 0x3c
    rcx = t16;

    // 0x180db8faa: mov rdi, rbx
    rdi = v4610;

    // 0x180db8fad: shr rdi, 0x20
    rdi = t17;

    // 0x180db8fb1: shr rdi, cl
    rdi = t18;

    // 0x180db8fb4: xor rdi, rbx
    rdi = t19;

    // 0x180db8fb7: imul rdi, rax
    rdi = t20;

    // 0x180db8fbb: xor rdi, rdx
    rdi = t21;

    // 0x180db8fc8: mov r14, r12
    r14 = v3050;

    // 0x180db8fcb: xor r14, rax
    r14 = t22;

    // 0x180db8fce: imul r14, rax
    r14 = t23;

    // 0x180db8fd2: mov rcx, r14
    rcx = v4668;

    // 0x180db8fd5: shr rcx, 0x3c
    rcx = t24;

    // 0x180db8fd9: mov rbx, r14
    rbx = v4668;

    // 0x180db8fdc: shr rbx, 0x20
    rbx = t25;

    // 0x180db8fe0: shr rbx, cl
    rbx = t26;

    // 0x180db8fed: xor rcx, rdi
    rcx = t27;

    // 0x180db8ff0: xor rbx, r14
    rbx = t28;

    // 0x180db8ff3: imul rbx, rax
    rbx = t29;

    // 0x180db8ff7: xor rbx, rdx
    rbx = t30;

    // 0x180db9004: xor rdi, rbx
    rdi = t31;

    // 0x180db9007: or rdi, rcx
    rdi = t32;

    // 0x180db9014: mov rbx, r12
    rbx = v3050;

    // 0x180db901b: xor rbx, rax
    rbx = t33;

    // 0x180db901e: imul rbx, rax
    rbx = t34;

    // 0x180db9022: mov rcx, rbx
    rcx = v4762;

    // 0x180db9025: shr rcx, 0x3c
    rcx = t35;

    // 0x180db9029: mov r14, rbx
    r14 = v4762;

    // 0x180db902c: shr r14, 0x20
    r14 = t36;

    // 0x180db9030: shr r14, cl
    r14 = t37;

    // 0x180db9033: xor r14, rbx
    r14 = t38;

    // 0x180db9036: imul r14, rax
    r14 = t39;

    // 0x180db903a: xor r14, rdx
    r14 = t40;

    // 0x180db9047: xor rax, r14
    rax = t41;

    // 0x180db904a: mov r14, qword ptr [rbp - 0x20]
    r14 = v3033;

    // 0x180db9064: or rax, rdi
    rax = t42;

    // 0x180db906c: sete bl
    rbx = t43;

    // 0x180db907c: xor r12, rax
    r12 = t44;

    // 0x180db907f: imul r12, rax
    r12 = t45;

    // 0x180db9083: mov rcx, r12
    rcx = v4884;

    // 0x180db9086: shr rcx, 0x3c
    rcx = t46;

    // 0x180db908a: mov rdi, r12
    rdi = v4884;

    // 0x180db908d: shr rdi, 0x20
    rdi = t47;

    // 0x180db9091: shr rdi, cl
    rdi = t48;

    // 0x180db9094: xor rdi, r12
    rdi = t49;

    // 0x180db9097: imul rdi, rax
    rdi = t50;

    // 0x180db909b: xor rdi, rdx
    rdi = t51;

    // 0x180db909e: mov rax, rdi
    rax = v4924;

    // 0x180db90a1: sub rax, r11
    rax = v4931;

    // 0x180db90a4: sub rax, r15
    rax = v4933;

    // 0x180db90a7: sub rax, r10
    rax = v4941;

    // 0x180db90aa: sub rax, r9
    rax = v4949;

    // 0x180db90ad: sub rax, rsi
    rax = v4957;

    // 0x180db90ba: add rdx, rax
    rdx = t52;

    // 0x180db90bd: add r11, qword ptr [rbp - 0x68]
    r11 = v3082;

    // 0x180db90c1: add r11, r15
    r11 = v4983;

    // 0x180db90c4: add r11, r10
    r11 = v4991;

    // 0x180db90c7: add r11, r9
    r11 = v4999;

    // 0x180db90ca: add r11, rsi
    r11 = v5007;

    // 0x180db90e2: add rax, rdx
    rax = v5025;

    // 0x180db90f6: mov rax, qword ptr [rbp - 0x30]
    rax = v3108;

    // 0x180db90fa: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3151;

    // 0x180db90fe: sub rax, rcx
    rax = t53;

    // 0x180db9101: sub rax, rdx
    rax = t54;

    // 0x180db910e: add r8, rax
    r8 = t55;

    // 0x180db9121: or rbx, r13
    rbx = v4840;

    // 0x180db9128: mov r14, qword ptr [rbp - 0x58]
    r14 = v4025;

    // 0x180db912c: mov rsi, r14
    rsi = v5142;

    // 0x180db912f: mov r12, qword ptr [rbp - 0x80]
    r12 = v4423;

    // 0x180db9133: or rsi, r12
    rsi = v5146;

    // 0x180db9136: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4490;

    // 0x180db913a: or rsi, rcx
    rsi = v5155;

    // 0x180db913d: or rsi, rbx
    rsi = v5124;

    // 0x180db9140: mov rax, qword ptr [rbp - 0x40]
    rax = v4093;

    // 0x180db9144: or rsi, rax
    rsi = v5171;

    // 0x180db914b: add r9, r8
    r9 = v5116;

    // 0x180db915c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3095;

    // 0x180db9163: and r8, r15
    r8 = t56;

    // 0x180db9166: add r8, r8
    r8 = t57;

    // 0x180db9173: lea r9, [r15 + r10]
    r9 = t58;

    // 0x180db9177: mov r11, r9
    r11 = v5224;

    // 0x180db917a: sub r9, r8
    r9 = t59;

    // 0x180db9187: and r11, r13
    r11 = t60;

    // 0x180db918a: mov r8, r15
    r8 = v5205;

    // 0x180db918d: shr r8, 0x24
    r8 = t61;

    // 0x180db9191: shr r15, 0x23
    r15 = t62;

    // 0x180db9195: and r15d, 0x57f49bb
    r15 = t63;

    // 0x180db919f: adc r8d, 0
    r8 = t64;

    // 0x180db91a3: and r9, r13
    r9 = t65;

    // 0x180db91a9: sbb r8d, r15d
    r8 = t66;

    // 0x180db91ac: add r8d, 0x2bfa4dd
    r8 = t67;

    // 0x180db91b3: shl r8, 0x24
    r8 = t68;

    // 0x180db91b7: or r8, r9
    r8 = t69;

    // 0x180db91ba: mov r10, qword ptr [rbp - 0x70]
    r10 = v3050;

    // 0x180db91be: sub r10, r8
    r10 = t70;

    // 0x180db91c1: mov r9, r14
    r9 = v5142;

    // 0x180db91c8: add r8, r9
    r8 = v5326;

    // 0x180db91cb: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2805;

    // 0x180db91d2: sub r13, r8
    r13 = t71;

    // 0x180db91d9: add r9, r13
    r9 = v5367;

    // 0x180db91dc: sub r10, r9
    r10 = v5335;

    // 0x180db91df: mov r9, r10
    r9 = v5379;

    // 0x180db91e2: mov rbx, r10
    rbx = v5379;

    // 0x180db91e9: mov r10, qword ptr [rbp - 0xd0]
    r10 = v2818;

    // 0x180db91f0: sub r10, r8
    r10 = t72;

    // 0x180db91f3: sub r10, r9
    r10 = v5397;

    // 0x180db91f6: sub r10, r13
    r10 = v5405;

    // 0x180db91fd: mov r11, r10
    r11 = v5421;

    // 0x180db9200: add r10, r9
    r10 = v5391;

    // 0x180db9203: sub rbx, r10
    rbx = v5389;

    // 0x180db9206: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3512;

    // 0x180db920d: mov r10, rdx
    r10 = v5443;

    // 0x180db9210: sub r10, r8
    r10 = t73;

    // 0x180db9213: sub r10, r9
    r10 = v5447;

    // 0x180db9216: sub r10, r13
    r10 = v5455;

    // 0x180db9219: add r13, r8
    r13 = v5349;

    // 0x180db921c: add r13, r9
    r13 = v5471;

    // 0x180db921f: sub r10, r11
    r10 = v5463;

    // 0x180db9222: add r13, r11
    r13 = v5479;

    // 0x180db922a: sub rbx, r10
    rbx = v5435;

    // 0x180db922d: add r13, r10
    r13 = v5495;

    // 0x180db9235: add r13, rbx
    r13 = v5515;

    // 0x180db9238: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3177;

    // 0x180db923f: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3134;

    // 0x180db9246: sub r15, r9
    r15 = v5539;

    // 0x180db9249: mov r10, r14
    r10 = v5142;

    // 0x180db9250: add r9, r10
    r9 = v5551;

    // 0x180db925d: mov r14, qword ptr [rbp - 0x78]
    r14 = v4021;

    // 0x180db9264: sub r11, r9
    r11 = v5567;

    // 0x180db9278: add r10, r8
    r10 = v5592;

    // 0x180db927b: sub r15, r10
    r15 = v5541;

    // 0x180db928b: mov r11, r15
    r11 = v5604;

    // 0x180db9292: sub r10, r9
    r10 = v5614;

    // 0x180db9295: sub r10, r11
    r10 = v5627;

    // 0x180db9298: sub r10, r8
    r10 = v5635;

    // 0x180db92a8: add r8, r9
    r8 = v5555;

    // 0x180db92ab: mov r9, r15
    r9 = v5604;

    // 0x180db92ae: sub r9, r11
    r9 = v5669;

    // 0x180db92b1: add r8, r11
    r8 = v5623;

    // 0x180db92b9: sub r9, r14
    r9 = v5671;

    // 0x180db92bc: add r8, r14
    r8 = v5687;

    // 0x180db92bf: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5124;

    // 0x180db92c7: add r8, r9
    r8 = v5709;

    // 0x180db92ca: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3164;

    // 0x180db92d1: sub r14, rdx
    r14 = v5721;

    // 0x180db92d8: add r14, rdx
    r14 = v5443;

    // 0x180db92db: sub rcx, rdx
    rcx = v5535;

    // 0x180db930f: mov r15, r12
    r15 = v5146;

    // 0x180db9318: mov rax, qword ptr [rbp - 0x98]
    rax = v3997;

    // 0x180db932d: mov r12, qword ptr [rbp - 0xc8]
    r12 = v3048;

    // 0x180db9334: mov rax, qword ptr [rbp - 0x20]
    rax = v5048;

    // 0x180db933c: mov rax, qword ptr [rbp - 0x30]
    rax = v5184;

    // 0x180db9365: or rax, rbx
    rax = v5919;

    // 0x180db936c: add rax, rdx
    rax = v5443;

    // 0x180db9381: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3082;

    // 0x180db9388: mov r11, qword ptr [rbp - 0x58]
    r11 = v4025;

    // 0x180db939a: sub rax, rdx
    rax = v5974;

    // 0x180db93a1: add rax, rdx
    rax = v5970;

    // 0x180db93ae: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3577;

    // 0x180db93b8: sub rdi, r10
    rdi = t74;

    // 0x180db93be: sub rsi, rax
    rsi = v5958;

    // 0x180db93ce: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4840;

    // 0x180db93d6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v2831;

    // 0x180db93dd: sub rsi, rax
    rsi = v6048;

    // 0x180db93e0: sub rsi, r8
    rsi = v6050;

    // 0x180db93e3: mov r9, rsi
    r9 = v6058;

    // 0x180db93f3: add r8, rax
    r8 = v5988;

    // 0x180db9400: add rax, r8
    rax = v6086;

    // 0x180db9403: mov r14, qword ptr [rbp - 0x50]
    r14 = v4868;

    // 0x180db940b: add rax, rsi
    rax = v6088;

    // 0x180db941a: sub rdi, rdx
    rdi = v6008;

    // 0x180db9427: add rax, rdi
    rax = t75;

    // 0x180db942a: add r10, rdx
    r10 = v6016;

    // 0x180db943e: add rdx, rax
    rdx = v6153;

    // 0x180db9453: mov rax, qword ptr [rbp - 0xb8]
    rax = v3693;

    // 0x180db945e: add rsi, qword ptr [rbp - 0xf0]
    rsi = v3121;

    // 0x180db947d: add rax, rdx
    rax = v6206;

    // 0x180db9484: sub rdx, rax
    rdx = v6202;

    // 0x180db9491: add rdi, rdx
    rdi = v6228;

    // 0x180db9499: sub rdx, rdi
    rdx = v6220;

    // 0x180db94a6: lea r9, [rdx + r8]
    r9 = v6250;

    // 0x180db94ae: sub rdx, r9
    rdx = v6242;

    // 0x180db94bb: add r10, rdx
    r10 = v6266;

    // 0x180db94c3: sub rdx, r10
    rdx = v6258;

    // 0x180db94d0: add r11, rdx
    r11 = v6288;

    // 0x180db94d7: sub rdx, r11
    rdx = v6280;

    // 0x180db94da: add rdx, r8
    rdx = v6250;

    // 0x180db94e1: add rax, rsi
    rax = v6192;

    // 0x180db94e4: add rax, rdi
    rax = v6322;

    // 0x180db94e7: add rax, r9
    rax = v6330;

    // 0x180db94ea: add rax, r10
    rax = v6338;

    // 0x180db94ed: add rax, r11
    rax = v6346;

    // 0x180db94f0: add rax, rdx
    rax = v6354;

    // 0x180db950b: pop rbp
    rbp = v2057;

    // 0x1803a4020: mov rsp, r12
    rsp = v5847;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5862;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5527;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5713;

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
    r9 = v5735;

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
    rax = v5937;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1800cb4dc: mov rbx, r9
    rbx = v6442;

    // 0x1800cb4df: mov rsi, r8
    rsi = v6420;

    // 0x1800cb4e2: mov edi, edx
    rdi = 0x0;

    // 0x1800cb4e4: mov r14, rcx
    r14 = v6428;

    // 0x1800cb4f1: mov rdx, rcx
    rdx = v6428;

    // 0x1800cb4f4: imul rdx, rax
    rdx = t76;

    // 0x1800cb4f8: mov r12, rdx
    r12 = v6584;

    // 0x1800cb4fb: shr r12, 0x20
    r12 = t77;

    // 0x1800cb4ff: mov rcx, rdx
    rcx = v6584;

    // 0x1800cb502: shr rcx, 0x3c
    rcx = t78;

    // 0x1800cb506: shr r12, cl
    r12 = t79;

    // 0x1800cb509: xor r12, rdx
    r12 = t80;

    // 0x1800cb50c: imul r12, rax
    r12 = t81;

    // 0x1800cb510: xor r12, r14
    r12 = t82;

    // 0x1800cb51d: imul rax, r12
    rax = t83;

    // 0x1800cb52b: xor rcx, r14
    rcx = t84;

    // 0x1800cb52e: xor rcx, rax
    rcx = t85;

    // 0x1800cb53b: imul rax, r12
    rax = t86;

    // 0x1800cb549: xor rdx, rax
    rdx = t87;

    // 0x1800cb556: imul rax, r12
    rax = t88;

    // 0x1800cb561: sub r8, rax
    r8 = t89;

    // 0x1800cb564: call r8
    rsp = 0x7fff001fef88;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t90;
    *(uint8_t*)0x7fff001fee4e = t91;
    *(uint8_t*)0x7fff001fee4d = t92;
    *(uint8_t*)0x7fff001fee4c = t93;
    *(uint8_t*)0x7fff001fee4b = t94;
    *(uint8_t*)0x7fff001fee4a = t95;
    *(uint8_t*)0x7fff001fee49 = t96;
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
    *(uint8_t*)0x7fff001fee7f = t97;
    *(uint8_t*)0x7fff001fee7e = t98;
    *(uint8_t*)0x7fff001fee7d = t99;
    *(uint8_t*)0x7fff001fee7c = t100;
    *(uint8_t*)0x7fff001fee7b = t101;
    *(uint8_t*)0x7fff001fee7a = t102;
    *(uint8_t*)0x7fff001fee79 = t103;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t104;
    *(uint8_t*)0x7fff001fee26 = t105;
    *(uint8_t*)0x7fff001fee25 = t106;
    *(uint8_t*)0x7fff001fee24 = t107;
    *(uint8_t*)0x7fff001fee23 = t108;
    *(uint8_t*)0x7fff001fee22 = t109;
    *(uint8_t*)0x7fff001fee21 = t110;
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
    *(uint8_t*)0x7fff001feebf = t111;
    *(uint8_t*)0x7fff001feebe = t112;
    *(uint8_t*)0x7fff001feebd = t113;
    *(uint8_t*)0x7fff001feebc = t114;
    *(uint8_t*)0x7fff001feebb = t115;
    *(uint8_t*)0x7fff001feeba = t116;
    *(uint8_t*)0x7fff001feeb9 = t117;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t118;
    *(uint8_t*)0x7fff001feec6 = t119;
    *(uint8_t*)0x7fff001feec5 = t120;
    *(uint8_t*)0x7fff001feec4 = t121;
    *(uint8_t*)0x7fff001feec3 = t122;
    *(uint8_t*)0x7fff001feec2 = t123;
    *(uint8_t*)0x7fff001feec1 = t124;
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
    *(uint8_t*)0x7fff001feee7 = t125;
    *(uint8_t*)0x7fff001feee6 = t126;
    *(uint8_t*)0x7fff001feee5 = t127;
    *(uint8_t*)0x7fff001feee4 = t128;
    *(uint8_t*)0x7fff001feee3 = t129;
    *(uint8_t*)0x7fff001feee2 = t130;
    *(uint8_t*)0x7fff001feee1 = t131;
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
    *(uint8_t*)0x7fff001feeff = t132;
    *(uint8_t*)0x7fff001feefe = t133;
    *(uint8_t*)0x7fff001feefd = t134;
    *(uint8_t*)0x7fff001feefc = t135;
    *(uint8_t*)0x7fff001feefb = t136;
    *(uint8_t*)0x7fff001feefa = t137;
    *(uint8_t*)0x7fff001feef9 = t138;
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
    *(uint8_t*)0x7fff001fef0f = t139;
    *(uint8_t*)0x7fff001fef0e = t140;
    *(uint8_t*)0x7fff001fef0d = t141;
    *(uint8_t*)0x7fff001fef0c = t142;
    *(uint8_t*)0x7fff001fef0b = t143;
    *(uint8_t*)0x7fff001fef0a = t144;
    *(uint8_t*)0x7fff001fef09 = t145;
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
    *(uint8_t*)0x7fff001fef37 = t146;
    *(uint8_t*)0x7fff001fef36 = t147;
    *(uint8_t*)0x7fff001fef35 = t148;
    *(uint8_t*)0x7fff001fef34 = t149;
    *(uint8_t*)0x7fff001fef33 = t150;
    *(uint8_t*)0x7fff001fef32 = t151;
    *(uint8_t*)0x7fff001fef31 = t152;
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
    *(uint8_t*)0x7fff001fef67 = t153;
    *(uint8_t*)0x7fff001fef66 = t154;
    *(uint8_t*)0x7fff001fef65 = t155;
    *(uint8_t*)0x7fff001fef64 = t156;
    *(uint8_t*)0x7fff001fef63 = t157;
    *(uint8_t*)0x7fff001fef62 = t158;
    *(uint8_t*)0x7fff001fef61 = t159;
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
    *(uint8_t*)0x7fff001fef7f = t160;
    *(uint8_t*)0x7fff001fef7e = t161;
    *(uint8_t*)0x7fff001fef7d = t162;
    *(uint8_t*)0x7fff001fef7c = t163;
    *(uint8_t*)0x7fff001fef7b = t164;
    *(uint8_t*)0x7fff001fef7a = t165;
    *(uint8_t*)0x7fff001fef79 = t166;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint8_t*)0x7fff001fefbf = t167;
    *(uint8_t*)0x7fff001fefbe = t168;
    *(uint8_t*)0x7fff001fefbd = t169;
    *(uint8_t*)0x7fff001fefbc = t170;
    *(uint8_t*)0x7fff001fefbb = t171;
    *(uint8_t*)0x7fff001fefba = t172;
    *(uint8_t*)0x7fff001fefb9 = t173;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180397eb0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f20d4b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f20d59: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180f20d6e: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180db8983: push rbp
    *(uint8_t*)0x7fff001fee37 = t167;
    *(uint8_t*)0x7fff001fee36 = t168;
    *(uint8_t*)0x7fff001fee35 = t169;
    *(uint8_t*)0x7fff001fee34 = t170;
    *(uint8_t*)0x7fff001fee33 = t171;
    *(uint8_t*)0x7fff001fee32 = t172;
    *(uint8_t*)0x7fff001fee31 = t173;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180db8996: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t174;
    *(uint8_t*)0x7fff001fed76 = t175;
    *(uint8_t*)0x7fff001fed75 = t176;
    *(uint8_t*)0x7fff001fed74 = t177;
    *(uint8_t*)0x7fff001fed73 = t178;
    *(uint8_t*)0x7fff001fed72 = t179;
    *(uint8_t*)0x7fff001fed71 = t180;
    *(uint64_t*)0x7fff001fed70 = v2805;

    // 0x180db89a5: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t181;
    *(uint8_t*)0x7fff001fed66 = t182;
    *(uint8_t*)0x7fff001fed65 = t183;
    *(uint8_t*)0x7fff001fed64 = t184;
    *(uint8_t*)0x7fff001fed63 = t185;
    *(uint8_t*)0x7fff001fed62 = t186;
    *(uint8_t*)0x7fff001fed61 = t187;
    *(uint64_t*)0x7fff001fed60 = v2818;

    // 0x180db89b4: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x88;
    *(uint8_t*)0x7fff001fed3e = 0x98;
    *(uint8_t*)0x7fff001fed3d = 0x8;
    *(uint8_t*)0x7fff001fed3c = 0x42;
    *(uint8_t*)0x7fff001fed3b = 0x24;
    *(uint8_t*)0x7fff001fed3a = 0x72;
    *(uint8_t*)0x7fff001fed39 = 0xa0;
    *(uint64_t*)0x7fff001fed38 = v2831;

    // 0x180db89d4: mov dword ptr [rbp - 0x14], edx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x91;
    *(uint8_t*)0x7fff001fee1d = 0xca;
    *(uint8_t*)0x7fff001fee1c = 0x81;
    *(uint32_t*)0x7fff001fee1c = 0x91ca81;

    // 0x180db89e6: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd2cdb680723f3ff0;

    // 0x180db89f7: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xd2cdb680723f3fef;

    // 0x180db89fd: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180db8a16: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcab96c43cf87f095;

    // 0x180db8a19: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180db8a29: cmp r14, r8
    *(bytes<0>*)<sym> = 0xcab96c43cf87f096;

    // 0x180db8a2f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x180db8a58: cmp r14, r9
    *(bytes<0>*)<sym> = 0x8920f91526814b8e;

    // 0x180db8a62: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3033;

    // 0x180db8a81: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xb;
    *(uint8_t*)0x7fff001fedce = 0x3e;
    *(uint8_t*)0x7fff001fedcd = 0x57;
    *(uint8_t*)0x7fff001fedcc = 0x6;
    *(uint8_t*)0x7fff001fedcb = 0x97;
    *(uint8_t*)0x7fff001fedca = 0x88;
    *(uint8_t*)0x7fff001fedc9 = 0x1a;
    *(uint64_t*)0x7fff001fedc8 = v3082;

    // 0x180db8a89: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t188;
    *(uint8_t*)0x7fff001fed86 = t189;
    *(uint8_t*)0x7fff001fed85 = t190;
    *(uint8_t*)0x7fff001fed84 = t191;
    *(uint8_t*)0x7fff001fed83 = t192;
    *(uint8_t*)0x7fff001fed82 = t193;
    *(uint8_t*)0x7fff001fed81 = t194;
    *(uint64_t*)0x7fff001fed80 = v3095;

    // 0x180db8a94: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t195;
    *(uint8_t*)0x7fff001fee06 = t196;
    *(uint8_t*)0x7fff001fee05 = t197;
    *(uint8_t*)0x7fff001fee04 = t198;
    *(uint8_t*)0x7fff001fee03 = t199;
    *(uint8_t*)0x7fff001fee02 = t200;
    *(uint8_t*)0x7fff001fee01 = t201;
    *(uint64_t*)0x7fff001fee00 = v3108;

    // 0x180db8a9c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v3121;

    // 0x180db8aaa: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t202;
    *(uint8_t*)0x7fff001fed5e = t203;
    *(uint8_t*)0x7fff001fed5d = t204;
    *(uint8_t*)0x7fff001fed5c = t205;
    *(uint8_t*)0x7fff001fed5b = t206;
    *(uint8_t*)0x7fff001fed5a = t207;
    *(uint8_t*)0x7fff001fed59 = t208;
    *(uint64_t*)0x7fff001fed58 = v3134;

    // 0x180db8ac6: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v3048;

    // 0x180db8ad4: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t209;
    *(uint8_t*)0x7fff001fed4e = t210;
    *(uint8_t*)0x7fff001fed4d = t211;
    *(uint8_t*)0x7fff001fed4c = t212;
    *(uint8_t*)0x7fff001fed4b = t213;
    *(uint8_t*)0x7fff001fed4a = t214;
    *(uint8_t*)0x7fff001fed49 = t215;
    *(uint64_t*)0x7fff001fed48 = v3164;

    // 0x180db8ae2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3177;

    // 0x180db8b1b: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3151;

    // 0x180db8b2c: mov qword ptr [r9 + rsi], rdx
    *(uint8_t*)0x7fff001ff02f = t216;
    *(uint8_t*)0x7fff001ff02e = t217;
    *(uint8_t*)0x7fff001ff02d = t218;
    *(uint8_t*)0x7fff001ff02c = t219;
    *(uint8_t*)0x7fff001ff02b = t220;
    *(uint8_t*)0x7fff001ff02a = t221;
    *(uint8_t*)0x7fff001ff029 = t222;
    *(uint64_t*)0x7fff001ff028 = v3147;

    // 0x180db8b61: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001ff027 = t223;
    *(uint8_t*)0x7fff001ff026 = t224;
    *(uint8_t*)0x7fff001ff025 = t225;
    *(uint8_t*)0x7fff001ff024 = t226;
    *(uint8_t*)0x7fff001ff023 = t227;
    *(uint8_t*)0x7fff001ff022 = t228;
    *(uint8_t*)0x7fff001ff021 = t229;
    *(uint64_t*)0x7fff001ff020 = v3149;

    // 0x180db8c41: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x50;
    *(uint8_t*)0x7fff001fed56 = 0x5e;
    *(uint8_t*)0x7fff001fed55 = 0x2f;
    *(uint8_t*)0x7fff001fed54 = 0xf9;
    *(uint8_t*)0x7fff001fed53 = 0x9b;
    *(uint8_t*)0x7fff001fed52 = 0xa8;
    *(uint8_t*)0x7fff001fed51 = 0xfc;
    *(uint64_t*)0x7fff001fed50 = v3577;

    // 0x180db8c96: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa1f972224b6ce848;

    // 0x180db8ca6: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3693;

    // 0x180db8d18: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3512;

    // 0x180db8d47: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x5b;
    *(uint8_t*)0x7fff001fed8e = 0x49;
    *(uint8_t*)0x7fff001fed8d = 0x33;
    *(uint8_t*)0x7fff001fed8c = 0x66;
    *(uint8_t*)0x7fff001fed8b = 0xed;
    *(uint8_t*)0x7fff001fed8a = 0x7c;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v3877;

    // 0x180db8d68: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x7c;
    *(uint8_t*)0x7fff001fed96 = 0x6f;
    *(uint8_t*)0x7fff001fed95 = 0xdc;
    *(uint8_t*)0x7fff001fed94 = 0x33;
    *(uint8_t*)0x7fff001fed93 = 0x35;
    *(uint8_t*)0x7fff001fed92 = 0x53;
    *(uint8_t*)0x7fff001fed91 = 0xc2;
    *(uint64_t*)0x7fff001fed90 = v3917;

    // 0x180db8dae: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x7c;
    *(uint8_t*)0x7fff001fed9e = 0x59;
    *(uint8_t*)0x7fff001fed9d = 0xa1;
    *(uint8_t*)0x7fff001fed9c = 0x59;
    *(uint8_t*)0x7fff001fed9b = 0x3a;
    *(uint8_t*)0x7fff001fed9a = 0xae;
    *(uint8_t*)0x7fff001fed99 = 0x13;
    *(uint64_t*)0x7fff001fed98 = v3997;

    // 0x180db8dc1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4025;

    // 0x180db8df1: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4093;

    // 0x180db8ea6: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0xdf;
    *(uint8_t*)0x7fff001fedae = 0xe4;
    *(uint8_t*)0x7fff001fedad = 0x79;
    *(uint8_t*)0x7fff001fedac = 0xd7;
    *(uint8_t*)0x7fff001fedab = 0xe7;
    *(uint8_t*)0x7fff001fedaa = 0xfd;
    *(uint8_t*)0x7fff001feda9 = 0xdf;
    *(uint64_t*)0x7fff001feda8 = v4306;

    // 0x180db8f0d: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4423;

    // 0x180db8f2a: mov dword ptr [rbp - 0x34], edx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint32_t*)0x7fff001fedfc = 0x0;

    // 0x180db8f3b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4490;

    // 0x180db9017: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t230;
    *(uint8_t*)0x7fff001fedc6 = t231;
    *(uint8_t*)0x7fff001fedc5 = t232;
    *(uint8_t*)0x7fff001fedc4 = t233;
    *(uint8_t*)0x7fff001fedc3 = t234;
    *(uint8_t*)0x7fff001fedc2 = t235;
    *(uint8_t*)0x7fff001fedc1 = t236;
    *(uint64_t*)0x7fff001fedc0 = v3050;

    // 0x180db9051: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0xb;
    *(uint8_t*)0x7fff001fedbe = 0xe2;
    *(uint8_t*)0x7fff001fedbd = 0x5e;
    *(uint8_t*)0x7fff001fedbc = 0x9f;
    *(uint8_t*)0x7fff001fedbb = 0xc;
    *(uint8_t*)0x7fff001fedba = 0x34;
    *(uint8_t*)0x7fff001fedb9 = 0x9;
    *(uint64_t*)0x7fff001fedb8 = v4021;

    // 0x180db9060: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4840;

    // 0x180db90da: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4868;

    // 0x180db90e5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xf5;
    *(uint8_t*)0x7fff001fee16 = 0x98;
    *(uint8_t*)0x7fff001fee15 = 0x29;
    *(uint8_t*)0x7fff001fee14 = 0x2d;
    *(uint8_t*)0x7fff001fee13 = 0xa1;
    *(uint8_t*)0x7fff001fee12 = 0x72;
    *(uint8_t*)0x7fff001fee11 = 0x56;
    *(uint64_t*)0x7fff001fee10 = v5048;

    // 0x180db9124: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5124;

    // 0x180db914e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v5184;

    // 0x180db9195: and r15d, 0x57f49bb
    *(bytes<0>*)<sym> = t237;

    // 0x180db919c: cmp r11, r10
    *(bytes<0>*)<sym> = t238;

    // 0x180db919f: adc r8d, 0
    *(bytes<0>*)<sym> = t239;

    // 0x180db91a6: cmp r11, r9
    *(bytes<0>*)<sym> = t240;

    // 0x180db91a9: sbb r8d, r15d
    *(bytes<0>*)<sym> = t241;

    // 0x180db91ac: add r8d, 0x2bfa4dd
    *(bytes<0>*)<sym> = t242;

    // 0x180db92f1: cmp qword ptr [rbp - 0x88], 0
    *(bytes<0>*)<sym> = v4306;

    // 0x180db9338: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0xf5;
    *(uint8_t*)0x7fff001fee46 = 0x98;
    *(uint8_t*)0x7fff001fee45 = 0x29;
    *(uint8_t*)0x7fff001fee44 = 0x2d;
    *(uint8_t*)0x7fff001fee43 = 0xa1;
    *(uint8_t*)0x7fff001fee42 = 0x72;
    *(uint8_t*)0x7fff001fee41 = 0x56;
    *(uint64_t*)0x7fff001fee40 = v5849;

    // 0x180db9340: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x7f;
    *(uint8_t*)0x7fff001fee7c = 0xff;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x1f;
    *(uint8_t*)0x7fff001fee79 = 0xf0;
    *(uint64_t*)0x7fff001fee78 = v5862;

    // 0x180db9345: mov qword ptr [r12 + 0x78], r13
    *(uint8_t*)0x7fff001feebf = t243;
    *(uint8_t*)0x7fff001feebe = t244;
    *(uint8_t*)0x7fff001feebd = t245;
    *(uint8_t*)0x7fff001feebc = t246;
    *(uint8_t*)0x7fff001feebb = t247;
    *(uint8_t*)0x7fff001feeba = t248;
    *(uint8_t*)0x7fff001feeb9 = t249;
    *(uint64_t*)0x7fff001feeb8 = v5527;

    // 0x180db934a: mov qword ptr [r12 + 0x80], r8
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v5713;

    // 0x180db9352: mov qword ptr [r12 + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v5735;

    // 0x180db936f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v5937;

    // 0x180db940e: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v6102;

    // 0x180db9441: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v6165;

    // 0x1803a4023: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x40;
    *(uint64_t*)0x7fff001fee38 = 0x1803a4028;

    // 0x1803a4030: call 0x1800cb4cf
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1803a4035;

    // 0x1800cb4cf: push r15
    *(uint8_t*)0x7fff001feff7 = t250;
    *(uint8_t*)0x7fff001feff6 = t251;
    *(uint8_t*)0x7fff001feff5 = t252;
    *(uint8_t*)0x7fff001feff4 = t253;
    *(uint8_t*)0x7fff001feff3 = t254;
    *(uint8_t*)0x7fff001feff2 = t255;
    *(uint8_t*)0x7fff001feff1 = t256;
    *(uint64_t*)0x7fff001feff0 = v6436;

    // 0x1800cb4d1: push r14
    *(uint8_t*)0x7fff001fefef = t257;
    *(uint8_t*)0x7fff001fefee = t258;
    *(uint8_t*)0x7fff001fefed = t259;
    *(uint8_t*)0x7fff001fefec = t260;
    *(uint8_t*)0x7fff001fefeb = t261;
    *(uint8_t*)0x7fff001fefea = t262;
    *(uint8_t*)0x7fff001fefe9 = t263;
    *(uint64_t*)0x7fff001fefe8 = v6440;

    // 0x1800cb4d3: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v6450;

    // 0x1800cb4d5: push rsi
    *(uint8_t*)0x7fff001fefdf = t264;
    *(uint8_t*)0x7fff001fefde = t265;
    *(uint8_t*)0x7fff001fefdd = t266;
    *(uint8_t*)0x7fff001fefdc = t267;
    *(uint8_t*)0x7fff001fefdb = t268;
    *(uint8_t*)0x7fff001fefda = t269;
    *(uint8_t*)0x7fff001fefd9 = t270;
    *(uint64_t*)0x7fff001fefd8 = v6456;

    // 0x1800cb4d6: push rdi
    *(uint8_t*)0x7fff001fefd7 = t271;
    *(uint8_t*)0x7fff001fefd6 = t272;
    *(uint8_t*)0x7fff001fefd5 = t273;
    *(uint8_t*)0x7fff001fefd4 = t274;
    *(uint8_t*)0x7fff001fefd3 = t275;
    *(uint8_t*)0x7fff001fefd2 = t276;
    *(uint8_t*)0x7fff001fefd1 = t277;
    *(uint64_t*)0x7fff001fefd0 = v6414;

    // 0x1800cb4d7: push rbx
    *(uint8_t*)0x7fff001fefcf = t278;
    *(uint8_t*)0x7fff001fefce = t279;
    *(uint8_t*)0x7fff001fefcd = t280;
    *(uint8_t*)0x7fff001fefcc = t281;
    *(uint8_t*)0x7fff001fefcb = t282;
    *(uint8_t*)0x7fff001fefca = t283;
    *(uint8_t*)0x7fff001fefc9 = t284;
    *(uint64_t*)0x7fff001fefc8 = v6448;

    // 0x1800cb564: call r8
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x80;
    *(uint8_t*)0x7fff001fef8a = 0xc;
    *(uint8_t*)0x7fff001fef89 = 0xb5;
    *(uint64_t*)0x7fff001fef88 = 0x1800cb567;

    // 0x371f807e272cf080: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t285;
    *(uint8_t*)0x738e89063da4688c = t285;

    // 0x371f807e272cf082: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t286;
    *(uint8_t*)0x738e89063da4688c = t286;

    // 0x371f807e272cf084: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t287;
    *(uint8_t*)0x738e89063da4688c = t287;

    // 0x371f807e272cf086: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t288;
    *(uint8_t*)0x738e89063da4688c = t288;

    // 0x371f807e272cf088: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t289;
    *(uint8_t*)0x738e89063da4688c = t289;

    // 0x371f807e272cf08a: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t290;
    *(uint8_t*)0x738e89063da4688c = t290;

    // 0x371f807e272cf08c: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t291;
    *(uint8_t*)0x738e89063da4688c = t291;

    // 0x371f807e272cf08e: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t292;
    *(uint8_t*)0x738e89063da4688c = t292;

    // 0x371f807e272cf090: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t293;
    *(uint8_t*)0x738e89063da4688c = t293;

    // 0x371f807e272cf092: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t294;
    *(uint8_t*)0x738e89063da4688c = t294;

    // 0x371f807e272cf094: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t295;
    *(uint8_t*)0x738e89063da4688c = t295;

    // 0x371f807e272cf096: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t296;
    *(uint8_t*)0x738e89063da4688c = t296;

    // 0x371f807e272cf098: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t297;
    *(uint8_t*)0x738e89063da4688c = t297;

    // 0x371f807e272cf09a: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t298;
    *(uint8_t*)0x738e89063da4688c = t298;

    // 0x371f807e272cf09c: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t299;
    *(uint8_t*)0x738e89063da4688c = t299;

    // 0x371f807e272cf09e: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t300;
    *(uint8_t*)0x738e89063da4688c = t300;

    // 0x371f807e272cf0a0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t301;
    *(uint8_t*)0x738e89063da4688c = t301;

    // 0x371f807e272cf0a2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t302;
    *(uint8_t*)0x738e89063da4688c = t302;

    // 0x371f807e272cf0a4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t303;
    *(uint8_t*)0x738e89063da4688c = t303;

    // 0x371f807e272cf0a6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t304;
    *(uint8_t*)0x738e89063da4688c = t304;

    // 0x371f807e272cf0a8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t305;
    *(uint8_t*)0x738e89063da4688c = t305;

    // 0x371f807e272cf0aa: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t306;
    *(uint8_t*)0x738e89063da4688c = t306;

    // 0x371f807e272cf0ac: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t307;
    *(uint8_t*)0x738e89063da4688c = t307;

    // 0x371f807e272cf0ae: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t308;
    *(uint8_t*)0x738e89063da4688c = t308;

    // 0x371f807e272cf0b0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t309;
    *(uint8_t*)0x738e89063da4688c = t309;

    // 0x371f807e272cf0b2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t310;
    *(uint8_t*)0x738e89063da4688c = t310;

    // 0x371f807e272cf0b4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t311;
    *(uint8_t*)0x738e89063da4688c = t311;

    // 0x371f807e272cf0b6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t312;
    *(uint8_t*)0x738e89063da4688c = t312;

    // 0x371f807e272cf0b8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t313;
    *(uint8_t*)0x738e89063da4688c = t313;

    // 0x371f807e272cf0ba: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t314;
    *(uint8_t*)0x738e89063da4688c = t314;

    // 0x371f807e272cf0bc: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t315;
    *(uint8_t*)0x738e89063da4688c = t315;

    // 0x371f807e272cf0be: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t316;
    *(uint8_t*)0x738e89063da4688c = t316;

    // 0x371f807e272cf0c0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t317;
    *(uint8_t*)0x738e89063da4688c = t317;

    // 0x371f807e272cf0c2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t318;
    *(uint8_t*)0x738e89063da4688c = t318;

    // 0x371f807e272cf0c4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t319;
    *(uint8_t*)0x738e89063da4688c = t319;

    // 0x371f807e272cf0c6: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t320;
    *(uint8_t*)0x738e89063da4688c = t320;

    // 0x371f807e272cf0c8: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t321;
    *(uint8_t*)0x738e89063da4688c = t321;

    // 0x371f807e272cf0ca: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t322;
    *(uint8_t*)0x738e89063da4688c = t322;

    // 0x371f807e272cf0cc: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t323;
    *(uint8_t*)0x738e89063da4688c = t323;

    // 0x371f807e272cf0ce: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t324;
    *(uint8_t*)0x738e89063da4688c = t324;

    // 0x371f807e272cf0d0: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t325;
    *(uint8_t*)0x738e89063da4688c = t325;

    // 0x371f807e272cf0d2: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t326;
    *(uint8_t*)0x738e89063da4688c = t326;

    // 0x371f807e272cf0d4: add byte ptr [rax], al
    *(uint8_t*)0x738e89063da4688c = t327;
    *(uint8_t*)0x738e89063da4688c = t327;
```
