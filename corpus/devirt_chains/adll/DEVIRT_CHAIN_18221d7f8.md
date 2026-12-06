# Devirtualized pseudocode — chain adll_18221d7f8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221d7f8` |
| seed | `0xf5dd35b85b1721a6` |
| insns_emulated | `1021` |
| expected_insns | `930` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 916 |
| raw mem_writes | 1118 |
| stmts after lifting | 2034 |
| constant-only writes before fold | 1270 |
| constant-only writes after fold  | 1270 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 592 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x357c3671d25da4e2
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2826 - v2820)
    t2 = (v3281 - v2805)
    t3 = (v2824 - v3736)
    t4 = (v3738 - v3754)
    t5 = (v3769 + v3761)
    t6 = (v3754 + v3736)
    t7 = (v5161 ^ v5157)
    t8 = (v5163 * v5157)
    t9 = (v5174 >> 0x3c)
   t10 = (v5183 >> 0x20)
   t11 = (v5185 >> (zext<64>(extract<7:0>(v5176)) & 0x3f))
   t12 = (v5192 ^ v5170)
   t13 = (v5209 * v5157)
   t14 = (v5222 ^ v5220)
   t15 = (v5226 * v5220)
   t16 = (v5237 >> 0x3c)
   t17 = (v5246 >> 0x20)
   t18 = (v5248 >> (zext<64>(extract<7:0>(v5239)) & 0x3f))
   t19 = (v5255 ^ v5233)
   t20 = (v5262 * v5220)
   t21 = (v5269 ^ v5216)
   t22 = (v5280 ^ v5273)
   t23 = (v5291 ^ v5289)
   t24 = (v5295 * v5289)
   t25 = (v5306 >> 0x3c)
   t26 = (v5315 >> 0x20)
   t27 = (v5317 >> (zext<64>(extract<7:0>(v5308)) & 0x3f))
   t28 = (v5324 ^ v5302)
   t29 = (v5331 * v5289)
   t30 = (v5338 ^ v5216)
   t31 = (v5349 ^ v5342)
   t32 = (v5351 | v5282)
   t33 = concat(0x0, ((v5415 == 1) ? 0x1 : 0x0))
   t34 = (v5421 ^ v5419)
   t35 = (v5425 * v5419)
   t36 = (v5436 >> 0x3c)
   t37 = (v5445 >> 0x20)
   t38 = (v5447 >> (zext<64>(extract<7:0>(v5438)) & 0x3f))
   t39 = (v5454 ^ v5432)
   t40 = (v5468 * v5419)
   t41 = (v5475 ^ v5216)
   t42 = concat(0x0, ((v5501 == 1) ? 0x1 : 0x0))
   t43 = (v5509 ^ v5507)
   t44 = (v5511 * v5507)
   t45 = (v5522 >> 0x3c)
   t46 = (v5531 >> 0x20)
   t47 = (v5533 >> (zext<64>(extract<7:0>(v5524)) & 0x3f))
   t48 = (v5540 ^ v5518)
   t49 = (v5558 * v5507)
   t50 = (v5565 ^ v5216)
   t51 = (v5587 - v4720)
   t52 = (v5621 + v5613)
   t53 = (v5749 - v5751)
   t54 = (v5789 - v5751)
   t55 = (v5799 * v5751)
   t56 = (v5903 * v5905)
   t57 = (v5905 - v5911)
   t58 = (v5972 - v5964)
   t59 = (v5907 - v5982)
   t60 = (v6165 - v6167)
   t61 = (v6181 - v6167)
   t62 = (v6191 * v6167)
   t63 = (v6183 + v5892)
   t64 = (v6255 * v6257)
   t65 = (v6257 - v6263)
   t66 = -(v6281)
   t67 = (v6265 - v6303)
   t68 = (v6157 - v6281)
   t69 = (v6325 - v6299)
   t70 = (v6281 + v6299)
   t71 = (v6016 - v6281)
   t72 = (v6373 + v5892)
   t73 = (v6259 - v6281)
   t74 = (v6381 - v6299)
   t75 = (v6389 - v6299)
   t76 = (v6505 * v6507)
   t77 = (v6515 - v6553)
   t78 = (v6633 - v6549)
   t79 = (v6749 * v6751)
   t80 = (v6751 - v6757)
   t81 = (v6781 - v6773)
   t82 = (v6759 - v6795)
   t83 = (v6817 - v6773)
   t84 = (v6819 - v6791)
   t85 = (v6773 + v6791)
   t86 = (v6753 - v6871)
   t87 = (v6903 - v6791)
   t88 = (v7308 - v7282)
   t89 = (v7326 + v7318)
   t90 = extract<63:0>(bvudiv(0x1c5f0f22357c3671d25da4e2, zext<?>(v7539)))
   t91 = extract<63:0>(bvurem(0x1c5f0f22357c3671d25da4e2, zext<?>(v7539)))
   t92 = extract<63:56>(v2056)
   t93 = extract<55:48>(v2056)
   t94 = extract<47:40>(v2056)
   t95 = extract<39:32>(v2056)
   t96 = extract<31:24>(v2056)
   t97 = extract<23:16>(v2056)
   t98 = extract<15:8>(v2056)
   t99 = extract<63:56>(v2055)
  t100 = extract<55:48>(v2055)
  t101 = extract<47:40>(v2055)
  t102 = extract<39:32>(v2055)
  t103 = extract<31:24>(v2055)
  t104 = extract<23:16>(v2055)
  t105 = extract<15:8>(v2055)
  t106 = extract<63:56>(v2049)
  t107 = extract<55:48>(v2049)
  t108 = extract<47:40>(v2049)
  t109 = extract<39:32>(v2049)
  t110 = extract<31:24>(v2049)
  t111 = extract<23:16>(v2049)
  t112 = extract<15:8>(v2049)
  t113 = extract<63:56>(v2053)
  t114 = extract<55:48>(v2053)
  t115 = extract<47:40>(v2053)
  t116 = extract<39:32>(v2053)
  t117 = extract<31:24>(v2053)
  t118 = extract<23:16>(v2053)
  t119 = extract<15:8>(v2053)
  t120 = extract<63:56>(v2054)
  t121 = extract<55:48>(v2054)
  t122 = extract<47:40>(v2054)
  t123 = extract<39:32>(v2054)
  t124 = extract<31:24>(v2054)
  t125 = extract<23:16>(v2054)
  t126 = extract<15:8>(v2054)
  t127 = extract<63:56>(v2050)
  t128 = extract<55:48>(v2050)
  t129 = extract<47:40>(v2050)
  t130 = extract<39:32>(v2050)
  t131 = extract<31:24>(v2050)
  t132 = extract<23:16>(v2050)
  t133 = extract<15:8>(v2050)
  t134 = extract<63:56>(v2059)
  t135 = extract<55:48>(v2059)
  t136 = extract<47:40>(v2059)
  t137 = extract<39:32>(v2059)
  t138 = extract<31:24>(v2059)
  t139 = extract<23:16>(v2059)
  t140 = extract<15:8>(v2059)
  t141 = extract<63:56>(v2058)
  t142 = extract<55:48>(v2058)
  t143 = extract<47:40>(v2058)
  t144 = extract<39:32>(v2058)
  t145 = extract<31:24>(v2058)
  t146 = extract<23:16>(v2058)
  t147 = extract<15:8>(v2058)
  t148 = extract<63:56>(v2057)
  t149 = extract<55:48>(v2057)
  t150 = extract<47:40>(v2057)
  t151 = extract<39:32>(v2057)
  t152 = extract<31:24>(v2057)
  t153 = extract<23:16>(v2057)
  t154 = extract<15:8>(v2057)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2820)
  t170 = extract<55:48>(v2820)
  t171 = extract<47:40>(v2820)
  t172 = extract<39:32>(v2820)
  t173 = extract<31:24>(v2820)
  t174 = extract<23:16>(v2820)
  t175 = extract<15:8>(v2820)
  t176 = extract<63:56>(v2885)
  t177 = extract<55:48>(v2885)
  t178 = extract<47:40>(v2885)
  t179 = extract<39:32>(v2885)
  t180 = extract<31:24>(v2885)
  t181 = extract<23:16>(v2885)
  t182 = extract<15:8>(v2885)
  t183 = extract<63:56>(v2940)
  t184 = extract<55:48>(v2940)
  t185 = extract<47:40>(v2940)
  t186 = extract<39:32>(v2940)
  t187 = extract<31:24>(v2940)
  t188 = extract<23:16>(v2940)
  t189 = extract<15:8>(v2940)
  t190 = extract<63:56>(v2953)
  t191 = extract<55:48>(v2953)
  t192 = extract<47:40>(v2953)
  t193 = extract<39:32>(v2953)
  t194 = extract<31:24>(v2953)
  t195 = extract<23:16>(v2953)
  t196 = extract<15:8>(v2953)
  t197 = extract<63:56>(v2966)
  t198 = extract<55:48>(v2966)
  t199 = extract<47:40>(v2966)
  t200 = extract<39:32>(v2966)
  t201 = extract<31:24>(v2966)
  t202 = extract<23:16>(v2966)
  t203 = extract<15:8>(v2966)
  t204 = extract<63:56>(v2979)
  t205 = extract<55:48>(v2979)
  t206 = extract<47:40>(v2979)
  t207 = extract<39:32>(v2979)
  t208 = extract<31:24>(v2979)
  t209 = extract<23:16>(v2979)
  t210 = extract<15:8>(v2979)
  t211 = extract<63:56>(v2992)
  t212 = extract<55:48>(v2992)
  t213 = extract<47:40>(v2992)
  t214 = extract<39:32>(v2992)
  t215 = extract<31:24>(v2992)
  t216 = extract<23:16>(v2992)
  t217 = extract<15:8>(v2992)
  t218 = extract<63:56>(v3005)
  t219 = extract<55:48>(v3005)
  t220 = extract<47:40>(v3005)
  t221 = extract<39:32>(v3005)
  t222 = extract<31:24>(v3005)
  t223 = extract<23:16>(v3005)
  t224 = extract<15:8>(v3005)
  t225 = extract<63:56>(v3031)
  t226 = extract<55:48>(v3031)
  t227 = extract<47:40>(v3031)
  t228 = extract<39:32>(v3031)
  t229 = extract<31:24>(v3031)
  t230 = extract<23:16>(v3031)
  t231 = extract<15:8>(v3031)
  t232 = extract<63:56>(v3044)
  t233 = extract<55:48>(v3044)
  t234 = extract<47:40>(v3044)
  t235 = extract<39:32>(v3044)
  t236 = extract<31:24>(v3044)
  t237 = extract<23:16>(v3044)
  t238 = extract<15:8>(v3044)
  t239 = extract<63:56>(v2805)
  t240 = extract<55:48>(v2805)
  t241 = extract<47:40>(v2805)
  t242 = extract<39:32>(v2805)
  t243 = extract<31:24>(v2805)
  t244 = extract<23:16>(v2805)
  t245 = extract<15:8>(v2805)
  t246 = (v5479 - v5486)
  t247 = extract<63:56>(v5569)
  t248 = extract<55:48>(v5569)
  t249 = extract<47:40>(v5569)
  t250 = extract<39:32>(v5569)
  t251 = extract<31:24>(v5569)
  t252 = extract<23:16>(v5569)
  t253 = extract<15:8>(v5569)
  t254 = extract<63:56>(v5853)
  t255 = extract<55:48>(v5853)
  t256 = extract<47:40>(v5853)
  t257 = extract<39:32>(v5853)
  t258 = extract<31:24>(v5853)
  t259 = extract<23:16>(v5853)
  t260 = extract<15:8>(v5853)
  t261 = extract<63:56>(v7010)
  t262 = extract<55:48>(v7010)
  t263 = extract<47:40>(v7010)
  t264 = extract<39:32>(v7010)
  t265 = extract<31:24>(v7010)
  t266 = extract<23:16>(v7010)
  t267 = extract<15:8>(v7010)
  t268 = extract<63:56>(v6247)
  t269 = extract<55:48>(v6247)
  t270 = extract<47:40>(v6247)
  t271 = extract<39:32>(v6247)
  t272 = extract<31:24>(v6247)
  t273 = extract<23:16>(v6247)
  t274 = extract<15:8>(v6247)
  t275 = extract<63:56>(v6497)
  t276 = extract<55:48>(v6497)
  t277 = extract<47:40>(v6497)
  t278 = extract<39:32>(v6497)
  t279 = extract<31:24>(v6497)
  t280 = extract<23:16>(v6497)
  t281 = extract<15:8>(v6497)
  t282 = extract<63:56>(v6971)
  t283 = extract<55:48>(v6971)
  t284 = extract<47:40>(v6971)
  t285 = extract<39:32>(v6971)
  t286 = extract<31:24>(v6971)
  t287 = extract<23:16>(v6971)
  t288 = extract<15:8>(v6971)
  t289 = extract<63:56>(v7565)
  t290 = extract<55:48>(v7565)
  t291 = extract<47:40>(v7565)
  t292 = extract<39:32>(v7565)
  t293 = extract<31:24>(v7565)
  t294 = extract<23:16>(v7565)
  t295 = extract<15:8>(v7565)
  t296 = extract<63:56>(v7555)
  t297 = extract<55:48>(v7555)
  t298 = extract<47:40>(v7555)
  t299 = extract<39:32>(v7555)
  t300 = extract<31:24>(v7555)
  t301 = extract<23:16>(v7555)
  t302 = extract<15:8>(v7555)
  t303 = extract<63:56>(v7521)
  t304 = extract<55:48>(v7521)
  t305 = extract<47:40>(v7521)
  t306 = extract<39:32>(v7521)
  t307 = extract<31:24>(v7521)
  t308 = extract<23:16>(v7521)
  t309 = extract<15:8>(v7521)
  t310 = (v7577 & v7696)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1822a5f64: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18222f54d: mov rbp, rsp
    rbp = v2770;

    // 0x18222f557: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18222f562: mov r8, qword ptr [r12 + 8]
    r8 = v2056;

    // 0x18222f570: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x18222f575: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18222f584: mov rax, rcx
    rax = v2824;

    // 0x18222f587: sub rax, rsi
    rax = t1;

    // 0x18222f5b8: mov rdx, qword ptr [r12 + 0x28]
    rdx = v2055;

    // 0x18222f5da: mov r15, rdi
    r15 = v2864;

    // 0x18222f5e9: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2049;

    // 0x18222f5f2: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2053;

    // 0x18222f5fb: mov rdx, qword ptr [r12 + 0x68]
    rdx = v2050;

    // 0x18222f607: mov rdx, qword ptr [r12 + 0xd8]
    rdx = v2059;

    // 0x18222f613: mov rdx, qword ptr [r12 + 0x118]
    rdx = v2058;

    // 0x18222f622: mov rdx, qword ptr [r12 + 0x130]
    rdx = v2057;

    // 0x18222f62e: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x18222f63d: mov rdx, qword ptr [r12 + 0x160]
    rdx = v2048;

    // 0x18222f64c: mov rdx, qword ptr [r12 + 0x168]
    rdx = v2051;

    // 0x18222f65b: mov rdx, r12
    rdx = v2673;

    // 0x18222f665: mov r12, qword ptr [r12 + 0x188]
    r12 = v2598;

    // 0x18222f671: mov rdi, qword ptr [rdx + 0x190]
    rdi = v2652;

    // 0x18222f68a: mov r10, rax
    r10 = v3085;

    // 0x18222f6a4: or rsi, r10
    rsi = v3100;

    // 0x18222f6c6: or rdx, rax
    rdx = v3187;

    // 0x18222f6e6: mov rax, rcx
    rax = v2824;

    // 0x18222f70e: mov rax, rcx
    rax = v2824;

    // 0x18222f715: sub rax, r8
    rax = t2;

    // 0x18222f72d: mov rax, rcx
    rax = v2824;

    // 0x18222f733: mov rsi, rax
    rsi = v3328;

    // 0x18222f74d: mov r8, rdi
    r8 = v3083;

    // 0x18222f750: add rdx, r10
    rdx = v3360;

    // 0x18222f7b0: imul rdi, r13
    rdi = v3449;

    // 0x18222f7ff: sub rdx, r10
    rdx = v3550;

    // 0x18222f819: add rdi, r10
    rdi = v3587;

    // 0x18222f820: add rdi, rbx
    rdi = v3595;

    // 0x18222f830: mov r10, r12
    r10 = v3070;

    // 0x18222f843: mov r15, rsi
    r15 = v3636;

    // 0x18222f882: imul rdx, r13
    rdx = v3708;

    // 0x18222f88c: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2953;

    // 0x18222f890: sub rcx, rdx
    rcx = t3;

    // 0x18222f893: mov r12, r9
    r12 = v2934;

    // 0x18222f8a7: sub rcx, r14
    rcx = t4;

    // 0x18222f8b4: add rax, rcx
    rax = t5;

    // 0x18222f8bf: add r14, rdx
    r14 = t6;

    // 0x18222f8c2: add r14, rax
    r14 = v3787;

    // 0x18222f8cf: mov rax, qword ptr [rbp - 0x70]
    rax = v2807;

    // 0x18222f8d3: mov r9, rax
    r9 = v3805;

    // 0x18222f8dd: mov rcx, r9
    rcx = v3816;

    // 0x18222f8e4: mov rdx, r9
    rdx = v3816;

    // 0x18222f8fb: mov r13, rax
    r13 = v3805;

    // 0x18222f905: mov rcx, r13
    rcx = v3863;

    // 0x18222f90c: mov r11, r13
    r11 = v3863;

    // 0x18222f92b: mov r9, rax
    r9 = v3805;

    // 0x18222f935: mov rcx, r9
    rcx = v3918;

    // 0x18222f93c: mov r13, r9
    r13 = v3918;

    // 0x18222f967: mov r9, rax
    r9 = v3805;

    // 0x18222f971: mov rcx, rax
    rcx = v3985;

    // 0x18222f978: mov r13, rax
    r13 = v3985;

    // 0x18222f97f: shr r13, cl
    r13 = v4000;

    // 0x18222f999: add r15, qword ptr [rbp - 0x80]
    r15 = v3659;

    // 0x18222f9cf: mov rcx, r9
    rcx = v4102;

    // 0x18222f9d6: mov rsi, r9
    rsi = v4102;

    // 0x18222fa1a: mov rax, qword ptr [rbp - 0x10]
    rax = v2953;

    // 0x18222fa1e: mov rax, qword ptr [r12 + rax]
    rax = v3273;

    // 0x18222fa42: mov r9, rax
    r9 = v4210;

    // 0x18222fa53: mov rdx, r11
    rdx = v4204;

    // 0x18222fa56: xor rdx, rax
    rdx = v4230;

    // 0x18222fa5d: mov rcx, rdx
    rcx = v4241;

    // 0x18222fa64: mov rsi, rdx
    rsi = v4241;

    // 0x18222fa7b: mov r8, r11
    r8 = v4204;

    // 0x18222fa7e: xor r8, rdi
    r8 = v4277;

    // 0x18222fa85: mov rcx, r8
    rcx = v4288;

    // 0x18222fa8c: mov rdx, r8
    rdx = v4288;

    // 0x18222faae: mov rdi, r11
    rdi = v4204;

    // 0x18222fab1: xor rdi, rax
    rdi = v4339;

    // 0x18222fab8: mov rcx, rdi
    rcx = v4350;

    // 0x18222fabf: mov r8, rdi
    r8 = v4350;

    // 0x18222fad6: mov rdx, rcx
    rdx = v4381;

    // 0x18222fb02: mov r13, qword ptr [rbp - 0x90]
    r13 = v2822;

    // 0x18222fb0c: mov r9, qword ptr [rbp - 0x28]
    r9 = v2883;

    // 0x18222fb21: sub rax, rbx
    rax = v4467;

    // 0x18222fb24: imul rax, rcx
    rax = v4469;

    // 0x18222fb28: mov rcx, rdx
    rcx = v4388;

    // 0x18222fb3b: mov r8, r11
    r8 = v4204;

    // 0x18222fb45: xor r8, rdi
    r8 = v4492;

    // 0x18222fb4c: mov rcx, r8
    rcx = v4514;

    // 0x18222fb53: mov r10, r8
    r10 = v4514;

    // 0x18222fb83: mov r8, rcx
    r8 = v4595;

    // 0x18222fb90: mov rdi, r11
    rdi = v4204;

    // 0x18222fb93: xor rdi, rdx
    rdi = v4599;

    // 0x18222fb9a: mov rcx, rdi
    rcx = v4610;

    // 0x18222fba1: mov r10, rdi
    r10 = v4610;

    // 0x18222fbc7: add rax, rbx
    rax = v4477;

    // 0x18222fbca: mov rcx, r10
    rcx = v4670;

    // 0x18222fbe1: add rdi, rax
    rdi = v4688;

    // 0x18222fbee: mov r11, qword ptr [rbp - 0x30]
    r11 = v3070;

    // 0x18222fbf2: mov rdx, r11
    rdx = v4730;

    // 0x18222fbf5: xor rdx, rax
    rdx = v4728;

    // 0x18222fbfc: mov rcx, rdx
    rcx = v4741;

    // 0x18222fc03: mov r8, rdx
    r8 = v4741;

    // 0x18222fc0a: shr r8, cl
    r8 = v4756;

    // 0x18222fc17: mov r9, r11
    r9 = v4730;

    // 0x18222fc1a: xor r9, rsi
    r9 = v4770;

    // 0x18222fc21: mov rcx, r9
    rcx = v4781;

    // 0x18222fc28: mov r10, r9
    r10 = v4781;

    // 0x18222fc5a: mov rsi, r11
    rsi = v4730;

    // 0x18222fc5d: xor rsi, rdx
    rsi = v4848;

    // 0x18222fc64: mov rcx, rsi
    rcx = v4859;

    // 0x18222fc6b: mov r9, rsi
    r9 = v4859;

    // 0x18222fc8f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2864;

    // 0x18222fcbd: mov r9, r11
    r9 = v4730;

    // 0x18222fcc0: xor r9, rdx
    r9 = v4962;

    // 0x18222fcc7: mov rcx, r9
    rcx = v4973;

    // 0x18222fcce: mov r10, r9
    r10 = v4973;

    // 0x18222fcf6: mov r9, rdx
    r9 = v5044;

    // 0x18222fd03: mov r10, r11
    r10 = v4730;

    // 0x18222fd06: xor r10, rdx
    r10 = v5048;

    // 0x18222fd0d: mov rcx, r10
    rcx = v5059;

    // 0x18222fd10: mov r11, r10
    r11 = v5059;

    // 0x18222fd24: mov r14, r9
    r14 = v5090;

    // 0x18222fd3c: mov rax, r10
    rax = v5121;

    // 0x18222fd42: sub rax, r15
    rax = v5141;

    // 0x18222fd4f: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3005;

    // 0x18222fd53: mov r10, rbx
    r10 = v5159;

    // 0x18222fd56: xor r10, r9
    r10 = t7;

    // 0x18222fd59: imul r10, r9
    r10 = t8;

    // 0x18222fd5d: mov rcx, r10
    rcx = v5170;

    // 0x18222fd60: shr rcx, 0x3c
    rcx = t9;

    // 0x18222fd64: mov r8, r10
    r8 = v5170;

    // 0x18222fd67: shr r8, 0x20
    r8 = t10;

    // 0x18222fd6b: shr r8, cl
    r8 = t11;

    // 0x18222fd7b: xor r8, r10
    r8 = t12;

    // 0x18222fd7e: imul r8, r9
    r8 = t13;

    // 0x18222fd8c: mov r9, rbx
    r9 = v5159;

    // 0x18222fd8f: mov rdx, rbx
    rdx = v5159;

    // 0x18222fd92: xor r9, rax
    r9 = t14;

    // 0x18222fd95: imul r9, rax
    r9 = t15;

    // 0x18222fd99: mov rcx, r9
    rcx = v5233;

    // 0x18222fd9c: shr rcx, 0x3c
    rcx = t16;

    // 0x18222fda0: mov rbx, r9
    rbx = v5233;

    // 0x18222fda3: shr rbx, 0x20
    rbx = t17;

    // 0x18222fda7: shr rbx, cl
    rbx = t18;

    // 0x18222fdaa: xor rbx, r9
    rbx = t19;

    // 0x18222fdad: imul rbx, rax
    rbx = t20;

    // 0x18222fdb1: xor rbx, r8
    rbx = t21;

    // 0x18222fdbe: xor r10, rbx
    r10 = t22;

    // 0x18222fdcb: mov r9, rdx
    r9 = v5224;

    // 0x18222fdce: mov r12, rdx
    r12 = v5224;

    // 0x18222fdd1: xor r9, rax
    r9 = t23;

    // 0x18222fdd4: imul r9, rax
    r9 = t24;

    // 0x18222fdd8: mov rcx, r9
    rcx = v5302;

    // 0x18222fddb: shr rcx, 0x3c
    rcx = t25;

    // 0x18222fddf: mov rbx, r9
    rbx = v5302;

    // 0x18222fde2: shr rbx, 0x20
    rbx = t26;

    // 0x18222fde6: shr rbx, cl
    rbx = t27;

    // 0x18222fde9: xor rbx, r9
    rbx = t28;

    // 0x18222fdec: imul rbx, rax
    rbx = t29;

    // 0x18222fdf0: xor rbx, r8
    rbx = t30;

    // 0x18222fdfd: xor rcx, rbx
    rcx = t31;

    // 0x18222fe04: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3528;

    // 0x18222fe11: add rax, rdi
    rax = v4720;

    // 0x18222fe2d: or rcx, r10
    rcx = t32;

    // 0x18222fe30: sete bl
    rbx = t33;

    // 0x18222fe3d: mov r14, r12
    r14 = v5293;

    // 0x18222fe40: mov r11, r12
    r11 = v5293;

    // 0x18222fe43: xor r14, r10
    r14 = t34;

    // 0x18222fe46: imul r14, r10
    r14 = t35;

    // 0x18222fe4a: mov rcx, r14
    rcx = v5432;

    // 0x18222fe4d: shr rcx, 0x3c
    rcx = t36;

    // 0x18222fe51: mov r12, r14
    r12 = v5432;

    // 0x18222fe54: shr r12, 0x20
    r12 = t37;

    // 0x18222fe58: shr r12, cl
    r12 = t38;

    // 0x18222fe5d: xor r12, r14
    r12 = t39;

    // 0x18222fe60: imul r12, r10
    r12 = t40;

    // 0x18222fe64: xor r12, r8
    r12 = t41;

    // 0x18222fe77: sete r10b
    r10 = t42;

    // 0x18222fe7b: mov rdx, r10
    rdx = v5503;

    // 0x18222fe88: mov r10, r11
    r10 = v5423;

    // 0x18222fe8b: xor r10, r12
    r10 = t43;

    // 0x18222fe8e: imul r10, r12
    r10 = t44;

    // 0x18222fe92: mov rcx, r10
    rcx = v5518;

    // 0x18222fe95: shr rcx, 0x3c
    rcx = t45;

    // 0x18222fe99: mov r14, r10
    r14 = v5518;

    // 0x18222fe9c: shr r14, 0x20
    r14 = t46;

    // 0x18222fea0: shr r14, cl
    r14 = t47;

    // 0x18222fea6: mov r11, rdx
    r11 = v5505;

    // 0x18222feac: xor r14, r10
    r14 = t48;

    // 0x18222feaf: imul r14, r12
    r14 = t49;

    // 0x18222feb3: xor r14, r8
    r14 = t50;

    // 0x18222febd: mov rcx, r14
    rcx = v5569;

    // 0x18222fec0: sub rcx, rdi
    rcx = t51;

    // 0x18222fec3: sub rcx, r15
    rcx = v5589;

    // 0x18222fec6: sub rcx, rsi
    rcx = v5597;

    // 0x18222fec9: sub rcx, r9
    rcx = v5605;

    // 0x18222fed6: add rdx, rcx
    rdx = t52;

    // 0x18222fee0: add rax, r9
    rax = v5631;

    // 0x18222fef8: add rcx, rdx
    rcx = v5649;

    // 0x18222ff16: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3018;

    // 0x18222ff30: mov rsi, r13
    rsi = v4443;

    // 0x18222ff43: mov rax, r9
    rax = v5712;

    // 0x18222ff46: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2805;

    // 0x18222ff4a: sub rax, rdx
    rax = t53;

    // 0x18222ff4d: mov r15, qword ptr [rbp - 0x10]
    r15 = v5090;

    // 0x18222ff51: mov rcx, r15
    rcx = v5761;

    // 0x18222ff54: mov r13, qword ptr [rbp - 0x38]
    r13 = v4936;

    // 0x18222ff58: or rcx, r13
    rcx = v5765;

    // 0x18222ff63: mov rcx, rdi
    rcx = v5741;

    // 0x18222ff66: sub rcx, rdx
    rcx = t54;

    // 0x18222ff73: imul r8, rdx
    r8 = t55;

    // 0x18222ff77: add rdx, rax
    rdx = v5751;

    // 0x18222ff7a: sub rcx, rax
    rcx = v5791;

    // 0x18222ff7d: sub r8, rax
    r8 = v5801;

    // 0x18222ff85: add rdx, rcx
    rdx = v5805;

    // 0x18222ff88: sub r8, rcx
    r8 = v5821;

    // 0x18222ff8f: add r8, rdx
    r8 = v5833;

    // 0x18222ffcb: mov r12, qword ptr [rbp - 0x50]
    r12 = v2940;

    // 0x18222ffcf: imul r11, r12
    r11 = t56;

    // 0x18222ffd3: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2807;

    // 0x18222ffd7: sub r12, rsi
    r12 = t57;

    // 0x18222ffe6: mov rax, qword ptr [rbp - 0x40]
    rax = v4210;

    // 0x18222fff3: add rsi, rax
    rsi = v5911;

    // 0x18222fff6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2979;

    // 0x18222fffa: sub rcx, rsi
    rcx = t58;

    // 0x18222fffd: mov r14, rsi
    r14 = v5964;

    // 0x182230004: add rax, rcx
    rax = v5984;

    // 0x182230007: sub r12, rax
    r12 = v5913;

    // 0x18223002e: sub r10, rcx
    r10 = v6032;

    // 0x182230031: sub r10, r12
    r10 = v6044;

    // 0x182230041: sub r11, r14
    r11 = t59;

    // 0x182230044: sub r11, rcx
    r11 = v6070;

    // 0x182230047: add rcx, r14
    rcx = v5982;

    // 0x18223004a: sub r11, r12
    r11 = v6078;

    // 0x18223004d: add rcx, r12
    rcx = v6086;

    // 0x182230050: mov r15, qword ptr [rbp - 0x18]
    r15 = v5393;

    // 0x182230058: sub r11, rdx
    r11 = v6094;

    // 0x18223005b: add rcx, rdx
    rcx = v6102;

    // 0x18223005e: mov r12, qword ptr [rbp - 0x20]
    r12 = v5551;

    // 0x182230066: add rcx, r11
    rcx = v6124;

    // 0x182230070: mov rdx, rsi
    rdx = v6157;

    // 0x182230073: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2820;

    // 0x18223007a: sub rdx, rcx
    rdx = t60;

    // 0x182230082: mov r10, rax
    r10 = v6016;

    // 0x182230085: sub r10, rcx
    r10 = t61;

    // 0x182230092: imul r14, rcx
    r14 = t62;

    // 0x182230096: lea r11, [rdx + rcx]
    r11 = v6167;

    // 0x18223009a: add r10, rbx
    r10 = t63;

    // 0x18223009d: sub r10, rdx
    r10 = v6199;

    // 0x1822300a0: sub r14, rdx
    r14 = v6193;

    // 0x1822300a7: add r11, r10
    r11 = v6197;

    // 0x1822300aa: sub r14, r10
    r14 = v6215;

    // 0x1822300b1: add r14, r11
    r14 = v6227;

    // 0x1822300be: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2966;

    // 0x1822300c5: imul r8, r11
    r8 = t64;

    // 0x1822300c9: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2992;

    // 0x1822300d0: sub r11, rdx
    r11 = t65;

    // 0x1822300d3: mov r13, qword ptr [rbp - 0x40]
    r13 = v4210;

    // 0x1822300d7: mov r10, r13
    r10 = v6273;

    // 0x1822300de: add rdx, r10
    rdx = v6263;

    // 0x1822300e1: mov r15, qword ptr [rbp - 0x98]
    r15 = v4204;

    // 0x1822300e8: sub r15, rdx
    r15 = t66;

    // 0x1822300eb: imul r15, qword ptr [rbp - 0x58]
    r15 = v6291;

    // 0x1822300f0: add r10, r15
    r10 = v6299;

    // 0x1822300f3: sub r11, r10
    r11 = t67;

    // 0x1822300f6: mov r10, qword ptr [rbp - 0x28]
    r10 = v4641;

    // 0x1822300fe: sub rsi, rdx
    rsi = t68;

    // 0x182230101: sub rsi, r15
    rsi = t69;

    // 0x182230104: sub rsi, r10
    rsi = v6333;

    // 0x18223010c: lea r12, [rdx + r15]
    r12 = t70;

    // 0x182230114: add r12, rcx
    r12 = v6353;

    // 0x182230117: sub r11, rcx
    r11 = v6311;

    // 0x18223011a: sub rax, rdx
    rax = t71;

    // 0x18223011d: add rax, rbx
    rax = t72;

    // 0x182230120: sub r8, rdx
    r8 = t73;

    // 0x182230123: sub rax, r15
    rax = t74;

    // 0x182230126: sub r8, r15
    r8 = t75;

    // 0x182230129: sub rax, r10
    rax = v6397;

    // 0x18223012c: sub r8, r10
    r8 = v6405;

    // 0x18223012f: sub rax, rsi
    rax = v6413;

    // 0x182230132: sub r8, rsi
    r8 = v6421;

    // 0x18223013a: add r12, r11
    r12 = v6357;

    // 0x18223013d: sub rax, r11
    rax = v6429;

    // 0x182230140: sub r8, r11
    r8 = v6437;

    // 0x182230148: add r12, rax
    r12 = v6449;

    // 0x18223014b: sub r8, rax
    r8 = v6465;

    // 0x182230153: add r8, r12
    r8 = v6477;

    // 0x182230160: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3031;

    // 0x182230167: imul rax, rcx
    rax = t76;

    // 0x18223016b: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v4174;

    // 0x182230172: sub rcx, rbx
    rcx = v6507;

    // 0x182230175: mov rsi, rcx
    rsi = v6515;

    // 0x18223017c: add rbx, rsi
    rbx = v6525;

    // 0x18223017f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3389;

    // 0x182230186: sub rdx, rbx
    rdx = v6537;

    // 0x182230189: mov r12, qword ptr [rbp - 0x58]
    r12 = v4449;

    // 0x18223018d: imul rdx, r12
    rdx = v6539;

    // 0x182230191: add rsi, rdx
    rsi = v6549;

    // 0x182230194: sub rcx, rsi
    rcx = t77;

    // 0x182230197: mov r15, qword ptr [rbp - 0x28]
    r15 = v4641;

    // 0x18223019b: mov rsi, r15
    rsi = v6569;

    // 0x1822301a2: sub r9, rbx
    r9 = v5712;

    // 0x1822301a8: sub r9, rsi
    r9 = v6585;

    // 0x1822301b0: lea r10, [rbx + rdx]
    r10 = v6549;

    // 0x1822301b8: add r10, r11
    r10 = v6605;

    // 0x1822301bb: sub rcx, r11
    rcx = v6561;

    // 0x1822301be: sub rdi, rbx
    rdi = v5741;

    // 0x1822301c1: sub rax, rbx
    rax = v6509;

    // 0x1822301c7: sub rax, rdx
    rax = t78;

    // 0x1822301ca: sub rdi, rsi
    rdi = v6641;

    // 0x1822301cd: sub rax, rsi
    rax = v6649;

    // 0x1822301d0: sub rdi, r9
    rdi = v6657;

    // 0x1822301d3: sub rax, r9
    rax = v6665;

    // 0x1822301db: add r10, rcx
    r10 = v6609;

    // 0x1822301de: sub rdi, rcx
    rdi = v6673;

    // 0x1822301e1: sub rax, rcx
    rax = v6681;

    // 0x1822301e9: add r10, rdi
    r10 = v6693;

    // 0x1822301ec: sub rax, rdi
    rax = v6709;

    // 0x1822301f4: add rax, r10
    rax = v6721;

    // 0x182230201: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3044;

    // 0x182230208: imul rcx, rsi
    rcx = t79;

    // 0x18223020c: mov r11, qword ptr [rbp - 0x130]
    r11 = v2885;

    // 0x182230213: sub rsi, r11
    rsi = t80;

    // 0x182230216: mov rdi, rsi
    rdi = v6759;

    // 0x18223021d: add r11, rdi
    r11 = v6757;

    // 0x182230220: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4189;

    // 0x182230227: sub rdx, r11
    rdx = t81;

    // 0x18223022a: imul rdx, r12
    rdx = v6783;

    // 0x18223022e: add rdi, rdx
    rdi = v6791;

    // 0x182230231: sub rsi, rdi
    rsi = t82;

    // 0x182230234: mov rdi, r15
    rdi = v6569;

    // 0x18223023b: mov r10, qword ptr [rbp - 0x78]
    r10 = v3005;

    // 0x18223023f: sub r10, r11
    r10 = t83;

    // 0x182230242: sub r10, rdx
    r10 = t84;

    // 0x182230245: sub r10, rdi
    r10 = v6827;

    // 0x182230248: mov r9, r10
    r9 = v6835;

    // 0x18223024b: mov r12, r10
    r12 = v6835;

    // 0x18223024e: mov r15, qword ptr [rbp - 0x38]
    r15 = v4936;

    // 0x182230256: sub rsi, rdi
    rsi = v6803;

    // 0x182230259: sub rsi, r9
    rsi = v6853;

    // 0x18223025c: lea r10, [r11 + rdx]
    r10 = t85;

    // 0x182230260: mov rbx, r11
    rbx = v6773;

    // 0x182230263: add r10, rdi
    r10 = v6869;

    // 0x18223026f: add r10, r11
    r10 = v6873;

    // 0x182230272: sub r12, r11
    r12 = v6845;

    // 0x182230275: sub rcx, rbx
    rcx = t86;

    // 0x182230278: sub rcx, rdx
    rcx = t87;

    // 0x18223027b: sub rcx, rdi
    rcx = v6911;

    // 0x18223027e: sub rcx, r9
    rcx = v6919;

    // 0x182230281: sub rcx, rsi
    rcx = v6927;

    // 0x182230284: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5393;

    // 0x18223028c: add r10, r12
    r10 = v6887;

    // 0x18223028f: sub rcx, r12
    rcx = v6935;

    // 0x182230292: mov r13, qword ptr [rbp - 0x20]
    r13 = v5551;

    // 0x18223029a: add rcx, r10
    rcx = v6949;

    // 0x18223029d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4577;

    // 0x1822302b2: mov r12, qword ptr [rbp - 0x138]
    r12 = v2673;

    // 0x1822302b9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5672;

    // 0x1822302c1: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5853;

    // 0x1822302ca: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6138;

    // 0x182230312: add rcx, rdx
    rcx = v7104;

    // 0x182230315: imul rcx, qword ptr [rbp - 0x58]
    rcx = v7106;

    // 0x18223032a: mov r11, qword ptr [rbp - 0x28]
    r11 = v4641;

    // 0x182230332: sub rdx, rsi
    rdx = v7118;

    // 0x182230346: sub rdx, rdi
    rdx = v7142;

    // 0x182230356: mov r14, qword ptr [rbp - 0x10]
    r14 = v5090;

    // 0x18223035e: sub rdx, r8
    rdx = v7164;

    // 0x18223036e: mov r10, rbx
    r10 = v6943;

    // 0x182230375: or r10, r13
    r10 = v6965;

    // 0x182230378: or r10, qword ptr [rbp - 0x68]
    r10 = v5767;

    // 0x18223037c: or r10, rax
    r10 = v7091;

    // 0x182230387: add r10, qword ptr [rbp - 0x80]
    r10 = v3659;

    // 0x182230393: mov rbx, qword ptr [rbp - 0x108]
    rbx = v4049;

    // 0x18223039a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v4670;

    // 0x1822303b5: lea r10, [rbx + rax]
    r10 = v7256;

    // 0x1822303b9: mov r15, qword ptr [rbp - 0xb0]
    r15 = v5121;

    // 0x1822303d4: mov r14, qword ptr [rbp - 0xa0]
    r14 = v5569;

    // 0x1822303db: sub r14, r10
    r14 = t88;

    // 0x1822303de: sub r14, r11
    r14 = v7310;

    // 0x1822303eb: add r10, r14
    r10 = t89;

    // 0x1822303f5: add rbx, rax
    rbx = v7336;

    // 0x1822303f8: add rbx, r11
    rbx = v7344;

    // 0x18223040c: add rax, r10
    rax = v7362;

    // 0x182230426: sub rdx, r9
    rdx = v7188;

    // 0x18223043a: add rax, qword ptr [rbp - 0x128]
    rax = v3368;

    // 0x182230444: add rax, rsi
    rax = v7429;

    // 0x182230447: add rax, rdi
    rax = v7437;

    // 0x18223044a: add rax, r8
    rax = v7445;

    // 0x18223044d: add rax, r9
    rax = v7453;

    // 0x182230450: add rax, r10
    rax = v7461;

    // 0x18223046b: pop rbp
    rbp = v2057;

    // 0x18221f2c5: mov rsp, r12
    rsp = v6995;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v7010;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7023;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6247;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6497;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6741;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6971;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7237;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7575;

    // 0x18005c632: mov rsi, rdx
    rsi = v7529;

    // 0x18005c639: mov rax, rsi
    rax = v7641;

    // 0x18005c640: mov rcx, rsi
    rcx = v7641;

    // 0x18005c66c: xor rcx, rdx
    rcx = 0x8b49c41cd1dd4635;

    // 0x18005c68c: xor rsi, rax
    rsi = 0xeb31db55338c69c6;

    // 0x18005c68f: mov r11, rcx
    r11 = v7696;

    // 0x18005c697: mov rax, r11
    rax = v7726;

    // 0x18005c69d: div r8
    rax = t90;
    rdx = t91;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t92;
    *(uint8_t*)0x7fff001fee4e = t93;
    *(uint8_t*)0x7fff001fee4d = t94;
    *(uint8_t*)0x7fff001fee4c = t95;
    *(uint8_t*)0x7fff001fee4b = t96;
    *(uint8_t*)0x7fff001fee4a = t97;
    *(uint8_t*)0x7fff001fee49 = t98;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t99;
    *(uint8_t*)0x7fff001fee6e = t100;
    *(uint8_t*)0x7fff001fee6d = t101;
    *(uint8_t*)0x7fff001fee6c = t102;
    *(uint8_t*)0x7fff001fee6b = t103;
    *(uint8_t*)0x7fff001fee6a = t104;
    *(uint8_t*)0x7fff001fee69 = t105;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t106;
    *(uint8_t*)0x7fff001fee76 = t107;
    *(uint8_t*)0x7fff001fee75 = t108;
    *(uint8_t*)0x7fff001fee74 = t109;
    *(uint8_t*)0x7fff001fee73 = t110;
    *(uint8_t*)0x7fff001fee72 = t111;
    *(uint8_t*)0x7fff001fee71 = t112;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t113;
    *(uint8_t*)0x7fff001fee7e = t114;
    *(uint8_t*)0x7fff001fee7d = t115;
    *(uint8_t*)0x7fff001fee7c = t116;
    *(uint8_t*)0x7fff001fee7b = t117;
    *(uint8_t*)0x7fff001fee7a = t118;
    *(uint8_t*)0x7fff001fee79 = t119;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t120;
    *(uint8_t*)0x7fff001fee96 = t121;
    *(uint8_t*)0x7fff001fee95 = t122;
    *(uint8_t*)0x7fff001fee94 = t123;
    *(uint8_t*)0x7fff001fee93 = t124;
    *(uint8_t*)0x7fff001fee92 = t125;
    *(uint8_t*)0x7fff001fee91 = t126;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t127;
    *(uint8_t*)0x7fff001feeae = t128;
    *(uint8_t*)0x7fff001feead = t129;
    *(uint8_t*)0x7fff001feeac = t130;
    *(uint8_t*)0x7fff001feeab = t131;
    *(uint8_t*)0x7fff001feeaa = t132;
    *(uint8_t*)0x7fff001feea9 = t133;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t134;
    *(uint8_t*)0x7fff001fef1e = t135;
    *(uint8_t*)0x7fff001fef1d = t136;
    *(uint8_t*)0x7fff001fef1c = t137;
    *(uint8_t*)0x7fff001fef1b = t138;
    *(uint8_t*)0x7fff001fef1a = t139;
    *(uint8_t*)0x7fff001fef19 = t140;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t141;
    *(uint8_t*)0x7fff001fef5e = t142;
    *(uint8_t*)0x7fff001fef5d = t143;
    *(uint8_t*)0x7fff001fef5c = t144;
    *(uint8_t*)0x7fff001fef5b = t145;
    *(uint8_t*)0x7fff001fef5a = t146;
    *(uint8_t*)0x7fff001fef59 = t147;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t148;
    *(uint8_t*)0x7fff001fef76 = t149;
    *(uint8_t*)0x7fff001fef75 = t150;
    *(uint8_t*)0x7fff001fef74 = t151;
    *(uint8_t*)0x7fff001fef73 = t152;
    *(uint8_t*)0x7fff001fef72 = t153;
    *(uint8_t*)0x7fff001fef71 = t154;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t155;
    *(uint8_t*)0x7fff001fefa6 = t156;
    *(uint8_t*)0x7fff001fefa5 = t157;
    *(uint8_t*)0x7fff001fefa4 = t158;
    *(uint8_t*)0x7fff001fefa3 = t159;
    *(uint8_t*)0x7fff001fefa2 = t160;
    *(uint8_t*)0x7fff001fefa1 = t161;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t162;
    *(uint8_t*)0x7fff001fefae = t163;
    *(uint8_t*)0x7fff001fefad = t164;
    *(uint8_t*)0x7fff001fefac = t165;
    *(uint8_t*)0x7fff001fefab = t166;
    *(uint8_t*)0x7fff001fefaa = t167;
    *(uint8_t*)0x7fff001fefa9 = t168;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t92;
    *(uint8_t*)0x7fff001fee26 = t93;
    *(uint8_t*)0x7fff001fee25 = t94;
    *(uint8_t*)0x7fff001fee24 = t95;
    *(uint8_t*)0x7fff001fee23 = t96;
    *(uint8_t*)0x7fff001fee22 = t97;
    *(uint8_t*)0x7fff001fee21 = t98;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221d80f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1822a5f75: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1822a5f86: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18222f54c: push rbp
    *(uint8_t*)0x7fff001fee37 = t148;
    *(uint8_t*)0x7fff001fee36 = t149;
    *(uint8_t*)0x7fff001fee35 = t150;
    *(uint8_t*)0x7fff001fee34 = t151;
    *(uint8_t*)0x7fff001fee33 = t152;
    *(uint8_t*)0x7fff001fee32 = t153;
    *(uint8_t*)0x7fff001fee31 = t154;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18222f55b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xf0;
    *(uint8_t*)0x7fff001fedae = 0xcf;
    *(uint8_t*)0x7fff001fedad = 0xfb;
    *(uint8_t*)0x7fff001fedac = 0x1c;
    *(uint8_t*)0x7fff001fedab = 0x6a;
    *(uint8_t*)0x7fff001fedaa = 0x74;
    *(uint8_t*)0x7fff001feda9 = 0x9e;
    *(uint64_t*)0x7fff001feda8 = v2792;

    // 0x18222f56c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x4;
    *(uint64_t*)0x7fff001fedc0 = v2807;

    // 0x18222f58a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t169;
    *(uint8_t*)0x7fff001fed4e = t170;
    *(uint8_t*)0x7fff001fed4d = t171;
    *(uint8_t*)0x7fff001fed4c = t172;
    *(uint8_t*)0x7fff001fed4b = t173;
    *(uint8_t*)0x7fff001fed4a = t174;
    *(uint8_t*)0x7fff001fed49 = t175;
    *(uint64_t*)0x7fff001fed48 = v2820;

    // 0x18222f59d: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xfb31b79e55424ffe;

    // 0x18222f5b1: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x21e3413237052f08;

    // 0x18222f5bd: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t176;
    *(uint8_t*)0x7fff001fed06 = t177;
    *(uint8_t*)0x7fff001fed05 = t178;
    *(uint8_t*)0x7fff001fed04 = t179;
    *(uint8_t*)0x7fff001fed03 = t180;
    *(uint8_t*)0x7fff001fed02 = t181;
    *(uint8_t*)0x7fff001fed01 = t182;
    *(uint64_t*)0x7fff001fed00 = v2885;

    // 0x18222f5ce: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x21e3413237052f07;

    // 0x18222f5d4: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x18222f5dd: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2864;

    // 0x18222f5ee: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t183;
    *(uint8_t*)0x7fff001fede6 = t184;
    *(uint8_t*)0x7fff001fede5 = t185;
    *(uint8_t*)0x7fff001fede4 = t186;
    *(uint8_t*)0x7fff001fede3 = t187;
    *(uint8_t*)0x7fff001fede2 = t188;
    *(uint8_t*)0x7fff001fede1 = t189;
    *(uint64_t*)0x7fff001fede0 = v2940;

    // 0x18222f5f7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t190;
    *(uint8_t*)0x7fff001fee26 = t191;
    *(uint8_t*)0x7fff001fee25 = t192;
    *(uint8_t*)0x7fff001fee24 = t193;
    *(uint8_t*)0x7fff001fee23 = t194;
    *(uint8_t*)0x7fff001fee22 = t195;
    *(uint8_t*)0x7fff001fee21 = t196;
    *(uint64_t*)0x7fff001fee20 = v2953;

    // 0x18222f600: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t197;
    *(uint8_t*)0x7fff001fed3e = t198;
    *(uint8_t*)0x7fff001fed3d = t199;
    *(uint8_t*)0x7fff001fed3c = t200;
    *(uint8_t*)0x7fff001fed3b = t201;
    *(uint8_t*)0x7fff001fed3a = t202;
    *(uint8_t*)0x7fff001fed39 = t203;
    *(uint64_t*)0x7fff001fed38 = v2966;

    // 0x18222f60f: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t204;
    *(uint8_t*)0x7fff001fedd6 = t205;
    *(uint8_t*)0x7fff001fedd5 = t206;
    *(uint8_t*)0x7fff001fedd4 = t207;
    *(uint8_t*)0x7fff001fedd3 = t208;
    *(uint8_t*)0x7fff001fedd2 = t209;
    *(uint8_t*)0x7fff001fedd1 = t210;
    *(uint64_t*)0x7fff001fedd0 = v2979;

    // 0x18222f61b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t211;
    *(uint8_t*)0x7fff001fed36 = t212;
    *(uint8_t*)0x7fff001fed35 = t213;
    *(uint8_t*)0x7fff001fed34 = t214;
    *(uint8_t*)0x7fff001fed33 = t215;
    *(uint8_t*)0x7fff001fed32 = t216;
    *(uint8_t*)0x7fff001fed31 = t217;
    *(uint64_t*)0x7fff001fed30 = v2992;

    // 0x18222f62a: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t218;
    *(uint8_t*)0x7fff001fedbe = t219;
    *(uint8_t*)0x7fff001fedbd = t220;
    *(uint8_t*)0x7fff001fedbc = t221;
    *(uint8_t*)0x7fff001fedbb = t222;
    *(uint8_t*)0x7fff001fedba = t223;
    *(uint8_t*)0x7fff001fedb9 = t224;
    *(uint64_t*)0x7fff001fedb8 = v3005;

    // 0x18222f636: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3018;

    // 0x18222f645: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t225;
    *(uint8_t*)0x7fff001fed26 = t226;
    *(uint8_t*)0x7fff001fed25 = t227;
    *(uint8_t*)0x7fff001fed24 = t228;
    *(uint8_t*)0x7fff001fed23 = t229;
    *(uint8_t*)0x7fff001fed22 = t230;
    *(uint8_t*)0x7fff001fed21 = t231;
    *(uint64_t*)0x7fff001fed20 = v3031;

    // 0x18222f654: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t232;
    *(uint8_t*)0x7fff001fed16 = t233;
    *(uint8_t*)0x7fff001fed15 = t234;
    *(uint8_t*)0x7fff001fed14 = t235;
    *(uint8_t*)0x7fff001fed13 = t236;
    *(uint8_t*)0x7fff001fed12 = t237;
    *(uint8_t*)0x7fff001fed11 = t238;
    *(uint64_t*)0x7fff001fed10 = v3044;

    // 0x18222f65e: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v2673;

    // 0x18222f66d: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v3070;

    // 0x18222f697: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x18;

    // 0x18222f6ab: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18222f6f0: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3a;
    *(uint64_t*)0x18 = v3229;

    // 0x18222f711: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t239;
    *(uint8_t*)0x7fff001fedee = t240;
    *(uint8_t*)0x7fff001feded = t241;
    *(uint8_t*)0x7fff001fedec = t242;
    *(uint8_t*)0x7fff001fedeb = t243;
    *(uint8_t*)0x7fff001fedea = t244;
    *(uint8_t*)0x7fff001fede9 = t245;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x18222f71c: mov qword ptr [rax + r8], rdx
    *(uint8_t*)0x7 = 0x34;
    *(uint8_t*)0x6 = 0xb4;
    *(uint8_t*)0x5 = 0xda;
    *(uint8_t*)0x4 = 0x94;
    *(uint8_t*)0x3 = 0xb9;
    *(uint8_t*)0x2 = 0x45;
    *(uint8_t*)0x1 = 0xa6;
    *(uint64_t*)0x0 = v3273;

    // 0x18222f76d: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x34;
    *(uint8_t*)0x7fff001fed42 = 0x24;
    *(uint8_t*)0x7fff001fed41 = 0xe5;
    *(uint64_t*)0x7fff001fed40 = v3389;

    // 0x18222f77e: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x1821d3b07 = 0x0;
    *(uint8_t*)0x1821d3b06 = 0x0;
    *(uint8_t*)0x1821d3b05 = 0x0;
    *(uint8_t*)0x1821d3b04 = 0x0;
    *(uint8_t*)0x1821d3b03 = 0x34;
    *(uint8_t*)0x1821d3b02 = 0x24;
    *(uint8_t*)0x1821d3b01 = 0xe5;
    *(uint64_t*)0x1821d3b00 = v3389;

    // 0x18222f7ac: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2883;

    // 0x18222f7e4: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x81cf62270be46566;

    // 0x18222f7eb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3528;

    // 0x18222f80f: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x7f;
    *(uint8_t*)0x7fff001fed0a = 0xff;
    *(uint8_t*)0x7fff001fed09 = 0xbd;
    *(uint64_t*)0x7fff001fed08 = v3368;

    // 0x18222f846: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xff;
    *(uint8_t*)0x7fff001fed1e = 0xff;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x5e;
    *(uint8_t*)0x7fff001fed1a = 0x1e;
    *(uint8_t*)0x7fff001fed19 = 0xae;
    *(uint64_t*)0x7fff001fed18 = v3636;

    // 0x18222f85a: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xa1;
    *(uint8_t*)0x7fff001fedb2 = 0xe1;
    *(uint8_t*)0x7fff001fedb1 = 0x51;
    *(uint64_t*)0x7fff001fedb0 = v3659;

    // 0x18222f86b: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x43;
    *(uint8_t*)0x7fff001feda6 = 0x92;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x49;
    *(uint8_t*)0x7fff001feda3 = 0x8f;
    *(uint8_t*)0x7fff001feda2 = 0xca;
    *(uint8_t*)0x7fff001feda1 = 0x1a;
    *(uint64_t*)0x7fff001feda0 = v2822;

    // 0x18222f9a0: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x37;
    *(uint8_t*)0x7fff001fed2e = 0x23;
    *(uint8_t*)0x7fff001fed2d = 0xab;
    *(uint8_t*)0x7fff001fed2c = 0xbf;
    *(uint8_t*)0x7fff001fed2b = 0xc3;
    *(uint8_t*)0x7fff001fed2a = 0xad;
    *(uint8_t*)0x7fff001fed29 = 0x9;
    *(uint64_t*)0x7fff001fed28 = v4049;

    // 0x18222f9ea: mov qword ptr [rcx + rdi], r15
    *(uint8_t*)0x1821d3b0f = 0x0;
    *(uint8_t*)0x1821d3b0e = 0x0;
    *(uint8_t*)0x1821d3b0d = 0x0;
    *(uint8_t*)0x1821d3b0c = 0x0;
    *(uint8_t*)0x1821d3b0b = 0xa1;
    *(uint8_t*)0x1821d3b0a = 0xe1;
    *(uint8_t*)0x1821d3b09 = 0x51;
    *(uint64_t*)0x1821d3b08 = v4041;

    // 0x18222fa02: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xc8a44005244a4a29;

    // 0x18222fa13: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4174;

    // 0x18222fa22: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x34;
    *(uint8_t*)0x7fff001fed56 = 0xb4;
    *(uint8_t*)0x7fff001fed55 = 0xda;
    *(uint8_t*)0x7fff001fed54 = 0x94;
    *(uint8_t*)0x7fff001fed53 = 0xb9;
    *(uint8_t*)0x7fff001fed52 = 0x45;
    *(uint8_t*)0x7fff001fed51 = 0xa6;
    *(uint64_t*)0x7fff001fed50 = v4189;

    // 0x18222fa45: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4210;

    // 0x18222fad9: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0xad;
    *(uint8_t*)0x7fff001fed66 = 0x22;
    *(uint8_t*)0x7fff001fed65 = 0xb4;
    *(uint8_t*)0x7fff001fed64 = 0x31;
    *(uint8_t*)0x7fff001fed63 = 0x4;
    *(uint8_t*)0x7fff001fed62 = 0x68;
    *(uint8_t*)0x7fff001fed61 = 0xe2;
    *(uint64_t*)0x7fff001fed60 = v4381;

    // 0x18222faf7: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0xd7;
    *(uint8_t*)0x7fff001fed6e = 0x60;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x90;
    *(uint8_t*)0x7fff001fed6b = 0xed;
    *(uint8_t*)0x7fff001fed6a = 0x55;
    *(uint8_t*)0x7fff001fed69 = 0x57;
    *(uint64_t*)0x7fff001fed68 = v4421;

    // 0x18222fb13: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4449;

    // 0x18222fb3e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4204;

    // 0x18222fb79: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x28;
    *(uint8_t*)0x7fff001fed76 = 0xc1;
    *(uint8_t*)0x7fff001fed75 = 0xed;
    *(uint8_t*)0x7fff001fed74 = 0xc9;
    *(uint8_t*)0x7fff001fed73 = 0xa2;
    *(uint8_t*)0x7fff001fed72 = 0x87;
    *(uint8_t*)0x7fff001fed71 = 0x3b;
    *(uint64_t*)0x7fff001fed70 = v4577;

    // 0x18222fbb2: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4641;

    // 0x18222fbc0: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xc1;
    *(uint8_t*)0x7fff001fed5e = 0x9b;
    *(uint8_t*)0x7fff001fed5d = 0xc5;
    *(uint8_t*)0x7fff001fed5c = 0x42;
    *(uint8_t*)0x7fff001fed5b = 0xfc;
    *(uint8_t*)0x7fff001fed5a = 0xf8;
    *(uint8_t*)0x7fff001fed59 = 0xa2;
    *(uint64_t*)0x7fff001fed58 = v4670;

    // 0x18222fca5: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4936;

    // 0x18222fcf0: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x11f3dec7d38182ec;

    // 0x18222fd27: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5090;

    // 0x18222fd35: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0xf2;
    *(uint8_t*)0x7fff001fed86 = 0x80;
    *(uint8_t*)0x7fff001fed85 = 0x3b;
    *(uint8_t*)0x7fff001fed84 = 0x82;
    *(uint8_t*)0x7fff001fed83 = 0x23;
    *(uint8_t*)0x7fff001fed82 = 0xf1;
    *(uint8_t*)0x7fff001fed81 = 0x37;
    *(uint64_t*)0x7fff001fed80 = v5121;

    // 0x18222fe25: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5393;

    // 0x18222fe74: cmp r12, rcx
    *(bytes<0>*)<sym> = t246;

    // 0x18222feb6: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t247;
    *(uint8_t*)0x7fff001fed96 = t248;
    *(uint8_t*)0x7fff001fed95 = t249;
    *(uint8_t*)0x7fff001fed94 = t250;
    *(uint8_t*)0x7fff001fed93 = t251;
    *(uint8_t*)0x7fff001fed92 = t252;
    *(uint8_t*)0x7fff001fed91 = t253;
    *(uint64_t*)0x7fff001fed90 = v5569;

    // 0x18222fef4: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5551;

    // 0x18222fefb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x6c;
    *(uint8_t*)0x7fff001fee06 = 0xfa;
    *(uint8_t*)0x7fff001fee05 = 0xc5;
    *(uint8_t*)0x7fff001fee04 = 0x30;
    *(uint8_t*)0x7fff001fee03 = 0x1f;
    *(uint8_t*)0x7fff001fee02 = 0x20;
    *(uint8_t*)0x7fff001fee01 = 0x8a;
    *(uint64_t*)0x7fff001fee00 = v5672;

    // 0x18222ff5b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5767;

    // 0x18222ff92: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t254;
    *(uint8_t*)0x7fff001fedee = t255;
    *(uint8_t*)0x7fff001feded = t256;
    *(uint8_t*)0x7fff001fedec = t257;
    *(uint8_t*)0x7fff001fedeb = t258;
    *(uint8_t*)0x7fff001fedea = t259;
    *(uint8_t*)0x7fff001fede9 = t260;
    *(uint64_t*)0x7fff001fede8 = v5853;

    // 0x18222ffe3: mov dword ptr [rbp - 0x50], ecx
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x182230069: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x60;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x4;
    *(uint64_t*)0x7fff001fedd0 = v6138;

    // 0x1822302bd: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x6c;
    *(uint8_t*)0x7fff001fee46 = 0xfa;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0x30;
    *(uint8_t*)0x7fff001fee43 = 0x1f;
    *(uint8_t*)0x7fff001fee42 = 0x20;
    *(uint8_t*)0x7fff001fee41 = 0x8a;
    *(uint64_t*)0x7fff001fee40 = v6997;

    // 0x1822302c5: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t261;
    *(uint8_t*)0x7fff001fee4e = t262;
    *(uint8_t*)0x7fff001fee4d = t263;
    *(uint8_t*)0x7fff001fee4c = t264;
    *(uint8_t*)0x7fff001fee4b = t265;
    *(uint8_t*)0x7fff001fee4a = t266;
    *(uint8_t*)0x7fff001fee49 = t267;
    *(uint64_t*)0x7fff001fee48 = v7010;

    // 0x1822302ce: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v7023;

    // 0x1822302d3: mov qword ptr [r12 + 0x50], r14
    *(uint8_t*)0x7fff001fee97 = t268;
    *(uint8_t*)0x7fff001fee96 = t269;
    *(uint8_t*)0x7fff001fee95 = t270;
    *(uint8_t*)0x7fff001fee94 = t271;
    *(uint8_t*)0x7fff001fee93 = t272;
    *(uint8_t*)0x7fff001fee92 = t273;
    *(uint8_t*)0x7fff001fee91 = t274;
    *(uint64_t*)0x7fff001fee90 = v6247;

    // 0x1822302d8: mov qword ptr [r12 + 0x68], r8
    *(uint8_t*)0x7fff001feeaf = t275;
    *(uint8_t*)0x7fff001feeae = t276;
    *(uint8_t*)0x7fff001feead = t277;
    *(uint8_t*)0x7fff001feeac = t278;
    *(uint8_t*)0x7fff001feeab = t279;
    *(uint8_t*)0x7fff001feeaa = t280;
    *(uint8_t*)0x7fff001feea9 = t281;
    *(uint64_t*)0x7fff001feea8 = v6497;

    // 0x1822302dd: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x34;
    *(uint8_t*)0x7fff001fefa2 = 0x24;
    *(uint8_t*)0x7fff001fefa1 = 0xe5;
    *(uint64_t*)0x7fff001fefa0 = v6741;

    // 0x1822302e5: mov qword ptr [r12 + 0x168], rcx
    *(uint8_t*)0x7fff001fefaf = t282;
    *(uint8_t*)0x7fff001fefae = t283;
    *(uint8_t*)0x7fff001fefad = t284;
    *(uint8_t*)0x7fff001fefac = t285;
    *(uint8_t*)0x7fff001fefab = t286;
    *(uint8_t*)0x7fff001fefaa = t287;
    *(uint8_t*)0x7fff001fefa9 = t288;
    *(uint64_t*)0x7fff001fefa8 = v6971;

    // 0x18223038b: mov qword ptr [r12 + 0x188], r10
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xa1;
    *(uint8_t*)0x7fff001fefca = 0xe1;
    *(uint8_t*)0x7fff001fefc9 = 0x51;
    *(uint64_t*)0x7fff001fefc8 = v7237;

    // 0x18223040f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x99;
    *(uint8_t*)0x7fff001fefde = 0xaf;
    *(uint8_t*)0x7fff001fefdd = 0x7a;
    *(uint8_t*)0x7fff001fefdc = 0x59;
    *(uint8_t*)0x7fff001fefdb = 0xd3;
    *(uint8_t*)0x7fff001fefda = 0x69;
    *(uint8_t*)0x7fff001fefd9 = 0x1f;
    *(uint64_t*)0x7fff001fefd8 = v7374;

    // 0x18221f2c8: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xf2;
    *(uint64_t*)0x7fff001fee38 = 0x18221f2cd;

    // 0x18221f2d5: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xf2;
    *(uint64_t*)0x7fff001feff8 = 0x18221f2da;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t289;
    *(uint8_t*)0x7fff001feff6 = t290;
    *(uint8_t*)0x7fff001feff5 = t291;
    *(uint8_t*)0x7fff001feff4 = t292;
    *(uint8_t*)0x7fff001feff3 = t293;
    *(uint8_t*)0x7fff001feff2 = t294;
    *(uint8_t*)0x7fff001feff1 = t295;
    *(uint64_t*)0x7fff001feff0 = v7565;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t296;
    *(uint8_t*)0x7fff001fefee = t297;
    *(uint8_t*)0x7fff001fefed = t298;
    *(uint8_t*)0x7fff001fefec = t299;
    *(uint8_t*)0x7fff001fefeb = t300;
    *(uint8_t*)0x7fff001fefea = t301;
    *(uint8_t*)0x7fff001fefe9 = t302;
    *(uint64_t*)0x7fff001fefe8 = v7555;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t303;
    *(uint8_t*)0x7fff001fefe6 = t304;
    *(uint8_t*)0x7fff001fefe5 = t305;
    *(uint8_t*)0x7fff001fefe4 = t306;
    *(uint8_t*)0x7fff001fefe3 = t307;
    *(uint8_t*)0x7fff001fefe2 = t308;
    *(uint8_t*)0x7fff001fefe1 = t309;
    *(uint64_t*)0x7fff001fefe0 = v7521;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7577;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t310;
```
