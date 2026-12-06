# Devirtualized pseudocode — chain driver_140460d74

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140460d74` |
| seed | `0xe06a9af7b4cb468b` |
| insns_emulated | `3469` |
| expected_insns | `801` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4942c9ebb2af44a7` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 759 |
| raw mem_writes | 6205 |
| stmts after lifting | 1836 |
| constant-only writes before fold | 1174 |
| constant-only writes after fold  | 1174 |
| byte-stores coalesced | 95 |
| stmts killed by DCE | 629 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.42 |

## Final register state (meta.final_regs)

```
   rax = 0x4942c9ebb2af304b
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4942c9ebb2af44a9
```

## CSE common sub-expressions

```
    t1 = (v3282 + v3317)
    t2 = (v5622 ^ v5618)
    t3 = (v5624 * v5618)
    t4 = (v5635 >> 0x3c)
    t5 = (v5644 >> 0x20)
    t6 = (v5646 >> (zext<64>(extract<7:0>(v5637)) & 0x3f))
    t7 = (v5653 ^ v5631)
    t8 = (v5670 * v5618)
    t9 = (v5683 ^ v5681)
   t10 = (v5685 * v5681)
   t11 = (v5696 >> 0x3c)
   t12 = (v5705 >> 0x20)
   t13 = (v5707 >> (zext<64>(extract<7:0>(v5698)) & 0x3f))
   t14 = (v5714 ^ v5692)
   t15 = (v5721 * v5681)
   t16 = (v5728 ^ v5677)
   t17 = (v5739 ^ v5732)
   t18 = (v5750 ^ v5748)
   t19 = (v5752 * v5748)
   t20 = (v5763 >> 0x3c)
   t21 = (v5772 >> 0x20)
   t22 = (v5774 >> (zext<64>(extract<7:0>(v5765)) & 0x3f))
   t23 = (v5781 ^ v5759)
   t24 = (v5788 * v5748)
   t25 = (v5795 ^ v5677)
   t26 = (v5806 ^ v5799)
   t27 = (v5808 | v5741)
   t28 = concat(extract<63:8>(v5741), ((v5872 == 1) ? 0x1 : 0x0))
   t29 = (v5878 ^ v5876)
   t30 = (v5880 * v5876)
   t31 = (v5891 >> 0x3c)
   t32 = (v5900 >> 0x20)
   t33 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
   t34 = concat(extract<63:8>(v5741), (((v5872 == 1) ? 0x1 : 0x0) & 0x1))
   t35 = (v5909 ^ v5887)
   t36 = (v5923 * v5876)
   t37 = (v5930 ^ v5677)
   t38 = concat(0x0, ((v5956 == 1) ? 0x1 : 0x0))
   t39 = (v5620 ^ v5960)
   t40 = (v5962 * v5960)
   t41 = (v5973 >> 0x3c)
   t42 = (v5982 >> 0x20)
   t43 = (v5984 >> (zext<64>(extract<7:0>(v5975)) & 0x3f))
   t44 = zext<?>(v5999)
   t45 = zext<?>(v6002)
   t46 = (v5991 ^ v5969)
   t47 = (v6010 * v5960)
   t48 = (v6017 ^ v5677)
   t49 = (v6028 - v5272)
   t50 = (v6030 - v5459)
   t51 = (v6046 - v5863)
   t52 = (v6062 + v6054)
   t53 = (v6064 * v6003)
   t54 = (v6090 + v6098)
   t55 = (v6021 - v6221)
   t56 = (v6278 + v6270)
   t57 = (v6479 * v6003)
   t58 = (v6491 * v3230)
   t59 = (v6493 * v6003)
   t60 = (v6501 * v6503)
   t61 = (v6505 * v6003)
   t62 = (v6513 * v3256)
   t63 = (v6515 * v6003)
   t64 = (v6523 * v6003)
   t65 = (v6419 * v6003)
   t66 = (v6003 | v5830)
   t67 = (v6551 + v6503)
   t68 = (v6563 * v6544)
   t69 = (v6585 + v6571)
   t70 = (v6487 + v6639)
   t71 = (v6497 + v3230)
   t72 = (v6509 + v3243)
   t73 = (v6519 + v3256)
   t74 = (v6743 + v6525)
   t75 = (v6802 + v6540)
   t76 = (v6818 + v6810)
   t77 = (v6820 + v6102)
   t78 = extract<63:56>(v2048)
   t79 = extract<55:48>(v2048)
   t80 = extract<47:40>(v2048)
   t81 = extract<39:32>(v2048)
   t82 = extract<31:24>(v2048)
   t83 = extract<23:16>(v2048)
   t84 = extract<15:8>(v2048)
   t85 = extract<63:56>(v2050)
   t86 = extract<55:48>(v2050)
   t87 = extract<47:40>(v2050)
   t88 = extract<39:32>(v2050)
   t89 = extract<31:24>(v2050)
   t90 = extract<23:16>(v2050)
   t91 = extract<15:8>(v2050)
   t92 = extract<63:56>(v2054)
   t93 = extract<55:48>(v2054)
   t94 = extract<47:40>(v2054)
   t95 = extract<39:32>(v2054)
   t96 = extract<31:24>(v2054)
   t97 = extract<23:16>(v2054)
   t98 = extract<15:8>(v2054)
   t99 = extract<63:56>(v2058)
  t100 = extract<55:48>(v2058)
  t101 = extract<47:40>(v2058)
  t102 = extract<39:32>(v2058)
  t103 = extract<31:24>(v2058)
  t104 = extract<23:16>(v2058)
  t105 = extract<15:8>(v2058)
  t106 = extract<63:56>(v2056)
  t107 = extract<55:48>(v2056)
  t108 = extract<47:40>(v2056)
  t109 = extract<39:32>(v2056)
  t110 = extract<31:24>(v2056)
  t111 = extract<23:16>(v2056)
  t112 = extract<15:8>(v2056)
  t113 = extract<63:56>(v2051)
  t114 = extract<55:48>(v2051)
  t115 = extract<47:40>(v2051)
  t116 = extract<39:32>(v2051)
  t117 = extract<31:24>(v2051)
  t118 = extract<23:16>(v2051)
  t119 = extract<15:8>(v2051)
  t120 = extract<63:56>(v2053)
  t121 = extract<55:48>(v2053)
  t122 = extract<47:40>(v2053)
  t123 = extract<39:32>(v2053)
  t124 = extract<31:24>(v2053)
  t125 = extract<23:16>(v2053)
  t126 = extract<15:8>(v2053)
  t127 = extract<63:56>(v2055)
  t128 = extract<55:48>(v2055)
  t129 = extract<47:40>(v2055)
  t130 = extract<39:32>(v2055)
  t131 = extract<31:24>(v2055)
  t132 = extract<23:16>(v2055)
  t133 = extract<15:8>(v2055)
  t134 = extract<63:56>(v2057)
  t135 = extract<55:48>(v2057)
  t136 = extract<47:40>(v2057)
  t137 = extract<39:32>(v2057)
  t138 = extract<31:24>(v2057)
  t139 = extract<23:16>(v2057)
  t140 = extract<15:8>(v2057)
  t141 = extract<63:56>(v2403)
  t142 = extract<55:48>(v2403)
  t143 = extract<47:40>(v2403)
  t144 = extract<39:32>(v2403)
  t145 = extract<31:24>(v2403)
  t146 = extract<23:16>(v2403)
  t147 = extract<15:8>(v2403)
  t148 = extract<63:56>(v2059)
  t149 = extract<55:48>(v2059)
  t150 = extract<47:40>(v2059)
  t151 = extract<39:32>(v2059)
  t152 = extract<31:24>(v2059)
  t153 = extract<23:16>(v2059)
  t154 = extract<15:8>(v2059)
  t155 = extract<63:56>(v2049)
  t156 = extract<55:48>(v2049)
  t157 = extract<47:40>(v2049)
  t158 = extract<39:32>(v2049)
  t159 = extract<31:24>(v2049)
  t160 = extract<23:16>(v2049)
  t161 = extract<15:8>(v2049)
  t162 = extract<63:56>(v3230)
  t163 = extract<55:48>(v3230)
  t164 = extract<47:40>(v3230)
  t165 = extract<39:32>(v3230)
  t166 = extract<31:24>(v3230)
  t167 = extract<23:16>(v3230)
  t168 = extract<15:8>(v3230)
  t169 = extract<63:56>(v3243)
  t170 = extract<55:48>(v3243)
  t171 = extract<47:40>(v3243)
  t172 = extract<39:32>(v3243)
  t173 = extract<31:24>(v3243)
  t174 = extract<23:16>(v3243)
  t175 = extract<15:8>(v3243)
  t176 = extract<63:56>(v3256)
  t177 = extract<55:48>(v3256)
  t178 = extract<47:40>(v3256)
  t179 = extract<39:32>(v3256)
  t180 = extract<31:24>(v3256)
  t181 = extract<23:16>(v3256)
  t182 = extract<15:8>(v3256)
  t183 = extract<63:56>(v3269)
  t184 = extract<55:48>(v3269)
  t185 = extract<47:40>(v3269)
  t186 = extract<39:32>(v3269)
  t187 = extract<31:24>(v3269)
  t188 = extract<23:16>(v3269)
  t189 = extract<15:8>(v3269)
  t190 = extract<63:56>(v3336)
  t191 = extract<55:48>(v3336)
  t192 = extract<47:40>(v3336)
  t193 = extract<39:32>(v3336)
  t194 = extract<31:24>(v3336)
  t195 = extract<23:16>(v3336)
  t196 = extract<15:8>(v3336)
  t197 = (v5934 - v5941)
  t198 = (((v5872 == 1) ? 0x1 : 0x0) & 0x1)
  t199 = zext<?>(v5998)
  t200 = (extract<31:0>(v5958) & v5999)
  t201 = extract<63:56>(v6102)
  t202 = extract<55:48>(v6102)
  t203 = extract<47:40>(v6102)
  t204 = extract<39:32>(v6102)
  t205 = extract<31:24>(v6102)
  t206 = extract<23:16>(v6102)
  t207 = extract<15:8>(v6102)
  t208 = extract<63:56>(v6280)
  t209 = extract<55:48>(v6280)
  t210 = extract<47:40>(v6280)
  t211 = extract<39:32>(v6280)
  t212 = extract<31:24>(v6280)
  t213 = extract<23:16>(v6280)
  t214 = extract<15:8>(v6280)
  t215 = extract<63:56>(v6525)
  t216 = extract<55:48>(v6525)
  t217 = extract<47:40>(v6525)
  t218 = extract<39:32>(v6525)
  t219 = extract<31:24>(v6525)
  t220 = extract<23:16>(v6525)
  t221 = extract<15:8>(v6525)
  t222 = extract<63:56>(v6603)
  t223 = extract<55:48>(v6603)
  t224 = extract<47:40>(v6603)
  t225 = extract<39:32>(v6603)
  t226 = extract<31:24>(v6603)
  t227 = extract<23:16>(v6603)
  t228 = extract<15:8>(v6603)
  t229 = extract<63:56>(v6593)
  t230 = extract<55:48>(v6593)
  t231 = extract<47:40>(v6593)
  t232 = extract<39:32>(v6593)
  t233 = extract<31:24>(v6593)
  t234 = extract<23:16>(v6593)
  t235 = extract<15:8>(v6593)
  t236 = extract<63:56>(v6647)
  t237 = extract<55:48>(v6647)
  t238 = extract<47:40>(v6647)
  t239 = extract<39:32>(v6647)
  t240 = extract<31:24>(v6647)
  t241 = extract<23:16>(v6647)
  t242 = extract<15:8>(v6647)
  t243 = extract<63:56>(v6666)
  t244 = extract<55:48>(v6666)
  t245 = extract<47:40>(v6666)
  t246 = extract<39:32>(v6666)
  t247 = extract<31:24>(v6666)
  t248 = extract<23:16>(v6666)
  t249 = extract<15:8>(v6666)
  t250 = extract<63:56>(v6685)
  t251 = extract<55:48>(v6685)
  t252 = extract<47:40>(v6685)
  t253 = extract<39:32>(v6685)
  t254 = extract<31:24>(v6685)
  t255 = extract<23:16>(v6685)
  t256 = extract<15:8>(v6685)
  t257 = extract<63:56>(v6704)
  t258 = extract<55:48>(v6704)
  t259 = extract<47:40>(v6704)
  t260 = extract<39:32>(v6704)
  t261 = extract<31:24>(v6704)
  t262 = extract<23:16>(v6704)
  t263 = extract<15:8>(v6704)
  t264 = extract<63:56>(v6751)
  t265 = extract<55:48>(v6751)
  t266 = extract<47:40>(v6751)
  t267 = extract<39:32>(v6751)
  t268 = extract<31:24>(v6751)
  t269 = extract<23:16>(v6751)
  t270 = extract<15:8>(v6751)
  t271 = extract<7:0>(v6894)
  t272 = (0x2 * extract<7:0>(v6894))
  t273 = (0x3 * extract<7:0>(v6894))
  t274 = (0x4 * extract<7:0>(v6894))
  t275 = (0x5 * extract<7:0>(v6894))
  t276 = (0x6 * extract<7:0>(v6894))
  t277 = (0x7 * extract<7:0>(v6894))
  t278 = (0x8 * extract<7:0>(v6894))
  t279 = (0x9 * extract<7:0>(v6894))
  t280 = (0xa * extract<7:0>(v6894))
  t281 = (0xb * extract<7:0>(v6894))
  t282 = (0xc * extract<7:0>(v6894))
  t283 = (0xd * extract<7:0>(v6894))
  t284 = (0xe * extract<7:0>(v6894))
  t285 = (0xf * extract<7:0>(v6894))
  t286 = (0x10 * extract<7:0>(v6894))
  t287 = (0x11 * extract<7:0>(v6894))
  t288 = (0x12 * extract<7:0>(v6894))
  t289 = (0x13 * extract<7:0>(v6894))
  t290 = (0x14 * extract<7:0>(v6894))
  t291 = (0x15 * extract<7:0>(v6894))
  t292 = (0x16 * extract<7:0>(v6894))
  t293 = (0x17 * extract<7:0>(v6894))
  t294 = (0x18 * extract<7:0>(v6894))
  t295 = (0x19 * extract<7:0>(v6894))
  t296 = (0x1a * extract<7:0>(v6894))
  t297 = (0x1b * extract<7:0>(v6894))
  t298 = (0x1c * extract<7:0>(v6894))
  t299 = (0x1d * extract<7:0>(v6894))
  t300 = (0x1e * extract<7:0>(v6894))
  t301 = (0x1f * extract<7:0>(v6894))
  t302 = (0x20 * extract<7:0>(v6894))
  t303 = (0x21 * extract<7:0>(v6894))
  t304 = (0x22 * extract<7:0>(v6894))
  t305 = (0x23 * extract<7:0>(v6894))
  t306 = (0x24 * extract<7:0>(v6894))
  t307 = (0x25 * extract<7:0>(v6894))
  t308 = (0x26 * extract<7:0>(v6894))
  t309 = (0x27 * extract<7:0>(v6894))
  t310 = (0x28 * extract<7:0>(v6894))
  t311 = (0x29 * extract<7:0>(v6894))
  t312 = (0x2a * extract<7:0>(v6894))
  t313 = (0x2b * extract<7:0>(v6894))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14018186c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142980b5c: mov rbp, rsp
    rbp = v2770;

    // 0x142980b66: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142980b6e: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142980b88: mov r8, rdx
    r8 = v2813;

    // 0x142980b8b: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x142980bc4: mov rdi, r15
    rdi = v2817;

    // 0x142980bc7: xor rdi, rsi
    rdi = v2856;

    // 0x142980bce: mov rcx, rdi
    rcx = v2867;

    // 0x142980bd5: mov r9, rdi
    r9 = v2867;

    // 0x142980bdf: imul rdx, r8
    rdx = v2848;

    // 0x142980be3: mov r11, r8
    r11 = v2815;

    // 0x142980bfb: mov rdi, r15
    rdi = v2817;

    // 0x142980bfe: xor rdi, rsi
    rdi = v2924;

    // 0x142980c05: mov rcx, rdi
    rcx = v2935;

    // 0x142980c0c: mov r8, rdi
    r8 = v2935;

    // 0x142980c20: mov r14, r9
    r14 = v2920;

    // 0x142980c3a: mov r8, r15
    r8 = v2817;

    // 0x142980c3d: xor r8, rsi
    r8 = v2993;

    // 0x142980c44: mov rcx, r8
    rcx = v3004;

    // 0x142980c4b: mov r9, r8
    r9 = v3004;

    // 0x142980c83: mov r8, r15
    r8 = v2817;

    // 0x142980c86: xor r8, rdi
    r8 = v3087;

    // 0x142980c8d: mov rcx, r8
    rcx = v3098;

    // 0x142980c94: mov r9, r8
    r9 = v3098;

    // 0x142980ca9: mov rcx, r9
    rcx = v3134;

    // 0x142980cbc: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x142980cce: mov rsi, rcx
    rsi = v3185;

    // 0x142980ce3: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142980cf2: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142980cfe: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142980d0a: mov rsi, qword ptr [r12 + 0x150]
    rsi = v2403;

    // 0x142980d16: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x142980d22: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142980d53: add rsi, rcx
    rsi = t1;

    // 0x142980d7d: mov rsi, rdx
    rsi = v3386;

    // 0x142980db8: imul rdx, rsi
    rdx = v3431;

    // 0x142980dd3: mov rcx, rax
    rcx = v3489;

    // 0x142980ddb: mov rsi, r15
    rsi = v2817;

    // 0x142980de1: mov rdx, rsi
    rdx = v3501;

    // 0x142980de4: mov r9, rsi
    r9 = v3501;

    // 0x142980df2: imul rcx, r11
    rcx = v3497;

    // 0x142980e01: mov r8, r11
    r8 = v3554;

    // 0x142980e13: add r8, rax
    r8 = v3567;

    // 0x142980e24: mov rcx, r12
    rcx = v3601;

    // 0x142980e2b: add rcx, r8
    rcx = v3582;

    // 0x142980e74: mov rdi, rax
    rdi = v3631;

    // 0x142980f68: mov r13, qword ptr [rbp - 0x30]
    r13 = v3501;

    // 0x142980f6c: mov r14, r13
    r14 = v4132;

    // 0x142980f72: mov r12, r13
    r12 = v4132;

    // 0x142980f83: mov rcx, rdx
    rcx = v4159;

    // 0x142980f91: mov rax, r15
    rax = v4172;

    // 0x142980f9f: add rax, r8
    rax = v4185;

    // 0x142980fa2: mov rsi, rax
    rsi = v4189;

    // 0x142980fa5: add rax, rcx
    rax = v4165;

    // 0x142980ffe: mov r14, r13
    r14 = v4132;

    // 0x142981012: mov rdx, r9
    rdx = v4214;

    // 0x1429810a3: mov r8, rdx
    r8 = v4639;

    // 0x1429810b7: mov r11, r13
    r11 = v4132;

    // 0x1429810ba: mov rdx, r13
    rdx = v4132;

    // 0x1429810bd: xor rdx, rax
    rdx = v4659;

    // 0x1429810c4: mov rcx, rdx
    rcx = v4672;

    // 0x1429810cb: mov rsi, rdx
    rsi = v4672;

    // 0x1429810e7: mov r13, qword ptr [rbp - 0x10]
    r13 = v4112;

    // 0x1429810f2: imul r8, qword ptr [rbp - 8]
    r8 = v4732;

    // 0x142981118: mov r12, qword ptr [rbp - 0x90]
    r12 = v2794;

    // 0x142981130: mov r9, r11
    r9 = v4661;

    // 0x142981133: xor r9, rsi
    r9 = v4798;

    // 0x14298113a: mov rcx, r9
    rcx = v4809;

    // 0x142981141: mov rdx, r9
    rdx = v4809;

    // 0x14298115c: mov r10, r11
    r10 = v4661;

    // 0x14298115f: mov r13, r11
    r13 = v4661;

    // 0x142981162: xor r10, rsi
    r10 = v4849;

    // 0x142981169: mov rcx, r10
    rcx = v4862;

    // 0x142981170: mov r9, r10
    r9 = v4862;

    // 0x14298119b: mov r10, r11
    r10 = v4661;

    // 0x14298119e: xor r10, rdx
    r10 = v4918;

    // 0x1429811a5: mov rcx, r10
    rcx = v4929;

    // 0x1429811ac: mov r11, r10
    r11 = v4929;

    // 0x1429811e3: sub rbx, rax
    rbx = v5005;

    // 0x1429811e6: imul rbx, rdx
    rbx = v5007;

    // 0x1429811fa: mov r10, r13
    r10 = v4853;

    // 0x1429811fd: xor r10, rsi
    r10 = v5028;

    // 0x142981204: mov rcx, r10
    rcx = v5039;

    // 0x14298120b: mov r11, r10
    r11 = v5039;

    // 0x142981215: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3460;

    // 0x142981219: mov r15, qword ptr [rbp - 0x38]
    r15 = v3539;

    // 0x142981249: mov r8, rdx
    r8 = v5124;

    // 0x14298125a: mov rsi, r13
    rsi = v4853;

    // 0x14298125d: xor rsi, rdx
    rsi = v5144;

    // 0x142981264: mov rcx, rsi
    rcx = v5155;

    // 0x14298126b: mov rdi, rsi
    rdi = v5155;

    // 0x14298127f: add rbx, rax
    rbx = v5015;

    // 0x1429812a0: mov rsi, r13
    rsi = v4853;

    // 0x1429812a3: xor rsi, rax
    rsi = v5232;

    // 0x1429812aa: mov rcx, rsi
    rcx = v5243;

    // 0x1429812b1: mov rdx, rsi
    rdx = v5243;

    // 0x1429812b8: shr rdx, cl
    rdx = v5258;

    // 0x1429812bb: add r11, rbx
    r11 = v5202;

    // 0x1429812cf: mov rdi, r13
    rdi = v4853;

    // 0x1429812d2: xor rdi, rsi
    rdi = v5291;

    // 0x1429812d9: mov rcx, rdi
    rcx = v5302;

    // 0x1429812e0: mov rax, rdi
    rax = v5302;

    // 0x14298130b: mov rdi, r13
    rdi = v4853;

    // 0x14298130e: xor rdi, rdx
    rdi = v5358;

    // 0x142981315: mov rcx, rdi
    rcx = v5369;

    // 0x14298131c: mov r8, rdi
    r8 = v5369;

    // 0x142981340: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3386;

    // 0x14298135b: imul r14, rdx
    r14 = v5438;

    // 0x142981368: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3134;

    // 0x142981382: mov r8, rdi
    r8 = v5505;

    // 0x14298138f: mov rdi, r13
    rdi = v4853;

    // 0x142981392: xor rdi, rsi
    rdi = v5509;

    // 0x142981399: mov rcx, rdi
    rcx = v5520;

    // 0x1429813a0: mov r9, rdi
    r9 = v5520;

    // 0x1429813b0: mov r13, r8
    r13 = v5551;

    // 0x1429813c1: mov rdx, r9
    rdx = v5582;

    // 0x1429813db: mov r15, qword ptr [rbp - 0x20]
    r15 = v3269;

    // 0x1429813df: mov rdi, r15
    rdi = v5620;

    // 0x1429813e2: xor rdi, rsi
    rdi = t2;

    // 0x1429813e5: imul rdi, rsi
    rdi = t3;

    // 0x1429813e9: mov rcx, rdi
    rcx = v5631;

    // 0x1429813ec: shr rcx, 0x3c
    rcx = t4;

    // 0x1429813f0: mov r8, rdi
    r8 = v5631;

    // 0x1429813f3: shr r8, 0x20
    r8 = t5;

    // 0x1429813f7: shr r8, cl
    r8 = t6;

    // 0x142981407: xor r8, rdi
    r8 = t7;

    // 0x14298140a: imul r8, rsi
    r8 = t8;

    // 0x142981418: mov rsi, r15
    rsi = v5620;

    // 0x14298141b: xor rsi, rdx
    rsi = t9;

    // 0x14298141e: imul rsi, rdx
    rsi = t10;

    // 0x142981422: mov rcx, rsi
    rcx = v5692;

    // 0x142981425: shr rcx, 0x3c
    rcx = t11;

    // 0x142981429: mov rdi, rsi
    rdi = v5692;

    // 0x14298142c: shr rdi, 0x20
    rdi = t12;

    // 0x142981430: shr rdi, cl
    rdi = t13;

    // 0x142981433: xor rdi, rsi
    rdi = t14;

    // 0x142981436: imul rdi, rdx
    rdi = t15;

    // 0x14298143a: xor rdi, r8
    rdi = t16;

    // 0x142981447: xor rbx, rdi
    rbx = t17;

    // 0x142981454: mov rsi, r15
    rsi = v5620;

    // 0x142981457: xor rsi, rdx
    rsi = t18;

    // 0x14298145a: imul rsi, rdx
    rsi = t19;

    // 0x14298145e: mov rcx, rsi
    rcx = v5759;

    // 0x142981461: shr rcx, 0x3c
    rcx = t20;

    // 0x142981465: mov rdi, rsi
    rdi = v5759;

    // 0x142981468: shr rdi, 0x20
    rdi = t21;

    // 0x14298146c: shr rdi, cl
    rdi = t22;

    // 0x14298146f: xor rdi, rsi
    rdi = t23;

    // 0x142981472: imul rdi, rdx
    rdi = t24;

    // 0x142981476: xor rdi, r8
    rdi = t25;

    // 0x142981483: xor rcx, rdi
    rcx = t26;

    // 0x14298148d: mov r13, qword ptr [rbp - 8]
    r13 = v2815;

    // 0x14298149c: lea rdx, [r14 + r10]
    rdx = v5459;

    // 0x1429814b0: imul rsi, rax
    rsi = v5855;

    // 0x1429814b4: or rcx, rbx
    rcx = t27;

    // 0x1429814b7: sete bl
    rbx = t28;

    // 0x1429814c4: mov rax, r15
    rax = v5620;

    // 0x1429814c7: xor rax, r14
    rax = t29;

    // 0x1429814ca: imul rax, r14
    rax = t30;

    // 0x1429814ce: mov rcx, rax
    rcx = v5887;

    // 0x1429814d1: shr rcx, 0x3c
    rcx = t31;

    // 0x1429814d5: mov r12, rax
    r12 = v5887;

    // 0x1429814d8: shr r12, 0x20
    r12 = t32;

    // 0x1429814dc: shr r12, cl
    r12 = t33;

    // 0x1429814df: and bl, r13b
    rbx = t34;

    // 0x1429814e2: xor r12, rax
    r12 = t35;

    // 0x1429814e5: imul r12, r14
    r12 = t36;

    // 0x1429814e9: xor r12, r8
    r12 = t37;

    // 0x1429814fc: sete r13b
    r13 = t38;

    // 0x14298150a: xor r15, rax
    r15 = t39;

    // 0x14298150d: imul r15, rax
    r15 = t40;

    // 0x142981511: mov rcx, r15
    rcx = v5969;

    // 0x142981514: shr rcx, 0x3c
    rcx = t41;

    // 0x142981518: mov r14, r15
    r14 = v5969;

    // 0x14298151b: shr r14, 0x20
    r14 = t42;

    // 0x14298151f: shr r14, cl
    r14 = t43;

    // 0x142981522: movzx ecx, bl
    rcx = t44;

    // 0x142981525: and r13d, ecx
    r13 = t45;

    // 0x142981528: xor r14, r15
    r14 = t46;

    // 0x14298152b: imul r14, rax
    r14 = t47;

    // 0x14298152f: xor r14, r8
    r14 = t48;

    // 0x142981532: mov rax, r14
    rax = v6021;

    // 0x142981535: sub rax, r11
    rax = t49;

    // 0x142981538: sub rax, qword ptr [rbp - 0x88]
    rax = t50;

    // 0x14298153f: sub rax, r10
    rax = v6038;

    // 0x142981542: sub rax, rsi
    rax = t51;

    // 0x14298154f: add r8, rax
    r8 = t52;

    // 0x142981566: imul r8, r13
    r8 = t53;

    // 0x14298156a: add rax, r8
    rax = t54;

    // 0x14298157f: mov r15, qword ptr [rbp - 0x48]
    r15 = v5551;

    // 0x142981583: or rax, r15
    rax = v6139;

    // 0x142981586: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3336;

    // 0x142981592: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3501;

    // 0x142981596: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4112;

    // 0x1429815a1: mov r12, rcx
    r12 = v6177;

    // 0x1429815c7: mov rax, qword ptr [rbp - 0x60]
    rax = v3185;

    // 0x1429815d9: sub r8, rsi
    r8 = v6205;

    // 0x1429815dc: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4987;

    // 0x1429815e3: imul r8, rcx
    r8 = v6207;

    // 0x1429815e7: add r8, rsi
    r8 = v6217;

    // 0x142981602: sub r14, r8
    r14 = t55;

    // 0x142981605: sub r14, rsi
    r14 = v6262;

    // 0x142981612: add rsi, r14
    rsi = t56;

    // 0x142981631: add r9, rdi
    r9 = v6305;

    // 0x142981634: imul r9, rcx
    r9 = v6307;

    // 0x14298164d: sub rdi, rsi
    rdi = v6319;

    // 0x14298165d: imul r11, qword ptr [rbp - 0x38]
    r11 = v6351;

    // 0x142981676: sub rdi, rbx
    rdi = v6363;

    // 0x142981686: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5830;

    // 0x14298168a: imul r14, rcx
    r14 = v6395;

    // 0x14298169e: mov rax, qword ptr [rbp - 0x18]
    rax = v4732;

    // 0x1429816a6: sub rax, r12
    rax = v6427;

    // 0x1429816a9: imul rax, rcx
    rax = v6440;

    // 0x1429816b4: sub r10, r12
    r10 = v6463;

    // 0x1429816ba: imul r10, r13
    r10 = t57;

    // 0x1429816c8: imul rdi, qword ptr [rbp - 0x78]
    rdi = t58;

    // 0x1429816cd: imul rdi, r13
    rdi = t59;

    // 0x1429816db: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3243;

    // 0x1429816df: imul r12, rcx
    r12 = t60;

    // 0x1429816e3: imul r12, r13
    r12 = t61;

    // 0x1429816f1: imul rdx, qword ptr [rbp - 0x70]
    rdx = t62;

    // 0x1429816f6: imul rdx, r13
    rdx = t63;

    // 0x1429816fa: mov rax, qword ptr [rbp - 8]
    rax = v6280;

    // 0x1429816fe: imul rax, r13
    rax = t64;

    // 0x142981706: imul r15, r13
    r15 = t65;

    // 0x14298170a: or r13, qword ptr [rbp - 0x28]
    r13 = t66;

    // 0x14298170e: mov rax, qword ptr [rbp - 0xb8]
    rax = v3317;

    // 0x142981715: add rax, rcx
    rax = t67;

    // 0x142981718: mov rcx, qword ptr [rbp - 0x58]
    rcx = v6150;

    // 0x14298171c: sub rax, rcx
    rax = v6553;

    // 0x14298171f: imul rax, r13
    rax = t68;

    // 0x142981723: add rcx, qword ptr [rbp - 0xc0]
    rcx = v3297;

    // 0x142981737: add r13, rax
    r13 = t69;

    // 0x14298173a: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x142981741: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6102;

    // 0x14298174c: mov r13, qword ptr [rbp - 0x10]
    r13 = v4112;

    // 0x142981750: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6181;

    // 0x142981754: add r13, rcx
    r13 = v6627;

    // 0x14298175b: add r10, r13
    r10 = t70;

    // 0x142981765: add rdi, qword ptr [rbp - 0x78]
    rdi = t71;

    // 0x142981770: add r12, qword ptr [rbp - 0x68]
    r12 = t72;

    // 0x14298177b: add rdx, qword ptr [rbp - 0x70]
    rdx = t73;

    // 0x142981786: mov r12, rax
    r12 = v6601;

    // 0x14298178d: add r8, qword ptr [rbp - 0x50]
    r8 = v6725;

    // 0x14298179e: add rax, qword ptr [rbp - 8]
    rax = t74;

    // 0x1429817b1: add r9, rsi
    r9 = v6770;

    // 0x1429817b7: add r9, rbx
    r9 = v6786;

    // 0x1429817bd: add r9, r15
    r9 = t75;

    // 0x1429817ca: add rax, r9
    rax = t76;

    // 0x1429817cd: add rax, qword ptr [rbp - 0x20]
    rax = t77;

    // 0x1429817d8: pop rbp
    rbp = v2057;

    // 0x14047b515: mov rsp, r12
    rsp = v6723;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6593;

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
    rax = v6647;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6666;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6685;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6704;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047b525: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t78;
    *(uint8_t*)0x7fff001fee4e = t79;
    *(uint8_t*)0x7fff001fee4d = t80;
    *(uint8_t*)0x7fff001fee4c = t81;
    *(uint8_t*)0x7fff001fee4b = t82;
    *(uint8_t*)0x7fff001fee4a = t83;
    *(uint8_t*)0x7fff001fee49 = t84;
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
    *(uint8_t*)0x7fff001fee77 = t85;
    *(uint8_t*)0x7fff001fee76 = t86;
    *(uint8_t*)0x7fff001fee75 = t87;
    *(uint8_t*)0x7fff001fee74 = t88;
    *(uint8_t*)0x7fff001fee73 = t89;
    *(uint8_t*)0x7fff001fee72 = t90;
    *(uint8_t*)0x7fff001fee71 = t91;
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
    *(uint8_t*)0x7fff001fee97 = t92;
    *(uint8_t*)0x7fff001fee96 = t93;
    *(uint8_t*)0x7fff001fee95 = t94;
    *(uint8_t*)0x7fff001fee94 = t95;
    *(uint8_t*)0x7fff001fee93 = t96;
    *(uint8_t*)0x7fff001fee92 = t97;
    *(uint8_t*)0x7fff001fee91 = t98;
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
    *(uint8_t*)0x7fff001feecf = t99;
    *(uint8_t*)0x7fff001feece = t100;
    *(uint8_t*)0x7fff001feecd = t101;
    *(uint8_t*)0x7fff001feecc = t102;
    *(uint8_t*)0x7fff001feecb = t103;
    *(uint8_t*)0x7fff001feeca = t104;
    *(uint8_t*)0x7fff001feec9 = t105;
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
    *(uint8_t*)0x7fff001fee27 = t106;
    *(uint8_t*)0x7fff001fee26 = t107;
    *(uint8_t*)0x7fff001fee25 = t108;
    *(uint8_t*)0x7fff001fee24 = t109;
    *(uint8_t*)0x7fff001fee23 = t110;
    *(uint8_t*)0x7fff001fee22 = t111;
    *(uint8_t*)0x7fff001fee21 = t112;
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
    *(uint8_t*)0x7fff001fef2f = t113;
    *(uint8_t*)0x7fff001fef2e = t114;
    *(uint8_t*)0x7fff001fef2d = t115;
    *(uint8_t*)0x7fff001fef2c = t116;
    *(uint8_t*)0x7fff001fef2b = t117;
    *(uint8_t*)0x7fff001fef2a = t118;
    *(uint8_t*)0x7fff001fef29 = t119;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t120;
    *(uint8_t*)0x7fff001fef3e = t121;
    *(uint8_t*)0x7fff001fef3d = t122;
    *(uint8_t*)0x7fff001fef3c = t123;
    *(uint8_t*)0x7fff001fef3b = t124;
    *(uint8_t*)0x7fff001fef3a = t125;
    *(uint8_t*)0x7fff001fef39 = t126;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t127;
    *(uint8_t*)0x7fff001fef46 = t128;
    *(uint8_t*)0x7fff001fef45 = t129;
    *(uint8_t*)0x7fff001fef44 = t130;
    *(uint8_t*)0x7fff001fef43 = t131;
    *(uint8_t*)0x7fff001fef42 = t132;
    *(uint8_t*)0x7fff001fef41 = t133;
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
    *(uint8_t*)0x7fff001fef67 = t134;
    *(uint8_t*)0x7fff001fef66 = t135;
    *(uint8_t*)0x7fff001fef65 = t136;
    *(uint8_t*)0x7fff001fef64 = t137;
    *(uint8_t*)0x7fff001fef63 = t138;
    *(uint8_t*)0x7fff001fef62 = t139;
    *(uint8_t*)0x7fff001fef61 = t140;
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
    *(uint8_t*)0x7fff001fef97 = t141;
    *(uint8_t*)0x7fff001fef96 = t142;
    *(uint8_t*)0x7fff001fef95 = t143;
    *(uint8_t*)0x7fff001fef94 = t144;
    *(uint8_t*)0x7fff001fef93 = t145;
    *(uint8_t*)0x7fff001fef92 = t146;
    *(uint8_t*)0x7fff001fef91 = t147;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t148;
    *(uint8_t*)0x7fff001fef9e = t149;
    *(uint8_t*)0x7fff001fef9d = t150;
    *(uint8_t*)0x7fff001fef9c = t151;
    *(uint8_t*)0x7fff001fef9b = t152;
    *(uint8_t*)0x7fff001fef9a = t153;
    *(uint8_t*)0x7fff001fef99 = t154;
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
    *(uint8_t*)0x7fff001fefb7 = t155;
    *(uint8_t*)0x7fff001fefb6 = t156;
    *(uint8_t*)0x7fff001fefb5 = t157;
    *(uint8_t*)0x7fff001fefb4 = t158;
    *(uint8_t*)0x7fff001fefb3 = t159;
    *(uint8_t*)0x7fff001fefb2 = t160;
    *(uint8_t*)0x7fff001fefb1 = t161;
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

    // 0x140460d8b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14018187d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018188e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142980b5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t134;
    *(uint8_t*)0x7fff001fee36 = t135;
    *(uint8_t*)0x7fff001fee35 = t136;
    *(uint8_t*)0x7fff001fee34 = t137;
    *(uint8_t*)0x7fff001fee33 = t138;
    *(uint8_t*)0x7fff001fee32 = t139;
    *(uint8_t*)0x7fff001fee31 = t140;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142980b82: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x30a3d0d2afb2482;

    // 0x142980be6: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x142980c5f: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2982;

    // 0x142980ca5: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3134;

    // 0x142980cb9: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x3c50cd4ae41e70bb;

    // 0x142980cc0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x2e;
    *(uint8_t*)0x7fff001fedb6 = 0xee;
    *(uint8_t*)0x7fff001fedb5 = 0x96;
    *(uint8_t*)0x7fff001fedb4 = 0x21;
    *(uint8_t*)0x7fff001fedb3 = 0x11;
    *(uint8_t*)0x7fff001fedb2 = 0xe1;
    *(uint8_t*)0x7fff001fedb1 = 0xce;
    *(uint64_t*)0x7fff001fedb0 = v3168;

    // 0x142980cd1: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3185;

    // 0x142980ceb: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3211;

    // 0x142980cfa: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t162;
    *(uint8_t*)0x7fff001fedbe = t163;
    *(uint8_t*)0x7fff001fedbd = t164;
    *(uint8_t*)0x7fff001fedbc = t165;
    *(uint8_t*)0x7fff001fedbb = t166;
    *(uint8_t*)0x7fff001fedba = t167;
    *(uint8_t*)0x7fff001fedb9 = t168;
    *(uint64_t*)0x7fff001fedb8 = v3230;

    // 0x142980d06: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t169;
    *(uint8_t*)0x7fff001fedce = t170;
    *(uint8_t*)0x7fff001fedcd = t171;
    *(uint8_t*)0x7fff001fedcc = t172;
    *(uint8_t*)0x7fff001fedcb = t173;
    *(uint8_t*)0x7fff001fedca = t174;
    *(uint8_t*)0x7fff001fedc9 = t175;
    *(uint64_t*)0x7fff001fedc8 = v3243;

    // 0x142980d12: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t176;
    *(uint8_t*)0x7fff001fedc6 = t177;
    *(uint8_t*)0x7fff001fedc5 = t178;
    *(uint8_t*)0x7fff001fedc4 = t179;
    *(uint8_t*)0x7fff001fedc3 = t180;
    *(uint8_t*)0x7fff001fedc2 = t181;
    *(uint8_t*)0x7fff001fedc1 = t182;
    *(uint64_t*)0x7fff001fedc0 = v3256;

    // 0x142980d1e: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t183;
    *(uint8_t*)0x7fff001fee16 = t184;
    *(uint8_t*)0x7fff001fee15 = t185;
    *(uint8_t*)0x7fff001fee14 = t186;
    *(uint8_t*)0x7fff001fee13 = t187;
    *(uint8_t*)0x7fff001fee12 = t188;
    *(uint8_t*)0x7fff001fee11 = t189;
    *(uint64_t*)0x7fff001fee10 = v3269;

    // 0x142980d27: mov qword ptr [rdx + rbx], rcx
    *(uint8_t*)0x7fff001ff04f = t169;
    *(uint8_t*)0x7fff001ff04e = t170;
    *(uint8_t*)0x7fff001ff04d = t171;
    *(uint8_t*)0x7fff001ff04c = t172;
    *(uint8_t*)0x7fff001ff04b = t173;
    *(uint8_t*)0x7fff001ff04a = t174;
    *(uint8_t*)0x7fff001ff049 = t175;
    *(uint64_t*)0x7fff001ff048 = v3243;

    // 0x142980d38: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x3b;
    *(uint8_t*)0x7fff001fed76 = 0x74;
    *(uint8_t*)0x7fff001fed75 = 0x11;
    *(uint8_t*)0x7fff001fed74 = 0xce;
    *(uint8_t*)0x7fff001fed73 = 0x6b;
    *(uint8_t*)0x7fff001fed72 = 0x46;
    *(uint8_t*)0x7fff001fed71 = 0xb7;
    *(uint64_t*)0x7fff001fed70 = v3297;

    // 0x142980d4c: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x86;
    *(uint8_t*)0x7fff001fed7e = 0xe1;
    *(uint8_t*)0x7fff001fed7d = 0xbd;
    *(uint8_t*)0x7fff001fed7c = 0xb3;
    *(uint8_t*)0x7fff001fed7b = 0xa3;
    *(uint8_t*)0x7fff001fed7a = 0x1;
    *(uint8_t*)0x7fff001fed79 = 0x10;
    *(uint64_t*)0x7fff001fed78 = v3317;

    // 0x142980d56: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t190;
    *(uint8_t*)0x7fff001fedde = t191;
    *(uint8_t*)0x7fff001feddd = t192;
    *(uint8_t*)0x7fff001feddc = t193;
    *(uint8_t*)0x7fff001feddb = t194;
    *(uint8_t*)0x7fff001fedda = t195;
    *(uint8_t*)0x7fff001fedd9 = t196;
    *(uint64_t*)0x7fff001fedd8 = v3336;

    // 0x142980d64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x13c26f6c556e9e99;

    // 0x142980d77: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x13c26f6c556e9e9a;

    // 0x142980d80: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3386;

    // 0x142980d91: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xd5;
    *(uint8_t*)0x7fff001feda6 = 0x6d;
    *(uint8_t*)0x7fff001feda5 = 0x6;
    *(uint8_t*)0x7fff001feda4 = 0xb3;
    *(uint8_t*)0x7fff001feda3 = 0xa6;
    *(uint8_t*)0x7fff001feda2 = 0x24;
    *(uint8_t*)0x7fff001feda1 = 0x3c;
    *(uint64_t*)0x7fff001feda0 = v2794;

    // 0x142980dbf: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x142980de7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3501;

    // 0x142980df6: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3539;

    // 0x142980e0f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3567;

    // 0x142980e16: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x142980e6e: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980e9e: cmp qword ptr [rbp - 0x10], r8
    *(bytes<0>*)<sym> = v3567;

    // 0x142980ec8: cmp rax, r8
    *(bytes<0>*)<sym> = v3631;

    // 0x142980ef2: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0xed0d8f1;

    // 0x142980f22: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980f2b: test eax, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142980f3a: cmp edi, edx
    *(bytes<0>*)<sym> = 0x1f0516c4;

    // 0x142980f5f: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x5f;
    *(uint8_t*)0x7fff001fee26 = 0xe0;
    *(uint8_t*)0x7fff001fee25 = 0xa2;
    *(uint8_t*)0x7fff001fee24 = 0xd8;
    *(uint8_t*)0x7fff001fee23 = 0x8e;
    *(uint8_t*)0x7fff001fee22 = 0xd0;
    *(uint8_t*)0x7fff001fee21 = 0xd8;
    *(uint64_t*)0x7fff001fee20 = v4112;

    // 0x142980fdb: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14298101c: cmp r8, rsi
    *(bytes<0>*)<sym> = v4185;

    // 0x142981023: cmp r9, rsi
    *(bytes<0>*)<sym> = v4214;

    // 0x14298103e: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x32af304b;

    // 0x14298106c: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142981081: cmp edx, esi
    *(bytes<0>*)<sym> = 0x250b27ae;

    // 0x1429810a6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x49;
    *(uint8_t*)0x7fff001fed96 = 0x42;
    *(uint8_t*)0x7fff001fed95 = 0xc9;
    *(uint8_t*)0x7fff001fed94 = 0xeb;
    *(uint8_t*)0x7fff001fed93 = 0xb2;
    *(uint8_t*)0x7fff001fed92 = 0xaf;
    *(uint8_t*)0x7fff001fed91 = 0x30;
    *(uint64_t*)0x7fff001fed90 = v4639;

    // 0x1429810e0: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xa3;
    *(uint8_t*)0x7fff001fed8e = 0x56;
    *(uint8_t*)0x7fff001fed8d = 0x57;
    *(uint8_t*)0x7fff001fed8c = 0x2f;
    *(uint8_t*)0x7fff001fed8b = 0xf9;
    *(uint8_t*)0x7fff001fed8a = 0x44;
    *(uint8_t*)0x7fff001fed89 = 0x8a;
    *(uint64_t*)0x7fff001fed88 = v4712;

    // 0x1429810ee: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v4732;

    // 0x14298111f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6137682907a04f40;

    // 0x1429811d2: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4987;

    // 0x14298121d: mov qword ptr [r15 + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x49;
    *(uint8_t*)0x7fff001ff00e = 0x42;
    *(uint8_t*)0x7fff001ff00d = 0xc9;
    *(uint8_t*)0x7fff001ff00c = 0xeb;
    *(uint8_t*)0x7fff001ff00b = 0xb2;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0x30;
    *(uint64_t*)0x7fff001ff008 = v4755;

    // 0x142981238: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe97279c7554e84e8;

    // 0x14298124c: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5124;

    // 0x142981357: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5446;

    // 0x14298137b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc9a5d0b0c92f8889;

    // 0x1429813b3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5551;

    // 0x1429813ca: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x93;
    *(uint8_t*)0x7fff001fedae = 0xe2;
    *(uint8_t*)0x7fff001fedad = 0x8e;
    *(uint8_t*)0x7fff001fedac = 0xec;
    *(uint8_t*)0x7fff001fedab = 0x8b;
    *(uint8_t*)0x7fff001fedaa = 0x7d;
    *(uint8_t*)0x7fff001feda9 = 0x75;
    *(uint64_t*)0x7fff001feda8 = v5459;

    // 0x142981498: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5830;

    // 0x1429814f9: cmp r12, rax
    *(bytes<0>*)<sym> = t197;

    // 0x142981522: movzx ecx, bl
    *(bytes<0>*)<sym> = t198;
    *(bytes<0>*)<sym> = t199;

    // 0x142981525: and r13d, ecx
    *(bytes<0>*)<sym> = t200;

    // 0x14298156d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t201;
    *(uint8_t*)0x7fff001fee16 = t202;
    *(uint8_t*)0x7fff001fee15 = t203;
    *(uint8_t*)0x7fff001fee14 = t204;
    *(uint8_t*)0x7fff001fee13 = t205;
    *(uint8_t*)0x7fff001fee12 = t206;
    *(uint8_t*)0x7fff001fee11 = t207;
    *(uint64_t*)0x7fff001fee10 = v6102;

    // 0x14298158e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6150;

    // 0x1429815fe: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6247;

    // 0x142981615: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t208;
    *(uint8_t*)0x7fff001fee2e = t209;
    *(uint8_t*)0x7fff001fee2d = t210;
    *(uint8_t*)0x7fff001fee2c = t211;
    *(uint8_t*)0x7fff001fee2b = t212;
    *(uint8_t*)0x7fff001fee2a = t213;
    *(uint8_t*)0x7fff001fee29 = t214;
    *(uint64_t*)0x7fff001fee28 = v6280;

    // 0x1429816a2: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6181;

    // 0x1429816ad: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xe9;
    *(uint8_t*)0x7fff001fee1e = 0x62;
    *(uint8_t*)0x7fff001fee1d = 0x27;
    *(uint8_t*)0x7fff001fee1c = 0x13;
    *(uint8_t*)0x7fff001fee1b = 0x23;
    *(uint8_t*)0x7fff001fee1a = 0xde;
    *(uint8_t*)0x7fff001fee19 = 0x57;
    *(uint64_t*)0x7fff001fee18 = v6448;

    // 0x142981702: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t215;
    *(uint8_t*)0x7fff001fee2e = t216;
    *(uint8_t*)0x7fff001fee2d = t217;
    *(uint8_t*)0x7fff001fee2c = t218;
    *(uint8_t*)0x7fff001fee2b = t219;
    *(uint8_t*)0x7fff001fee2a = t220;
    *(uint8_t*)0x7fff001fee29 = t221;
    *(uint64_t*)0x7fff001fee28 = v6525;

    // 0x142981745: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t222;
    *(uint8_t*)0x7fff001fee46 = t223;
    *(uint8_t*)0x7fff001fee45 = t224;
    *(uint8_t*)0x7fff001fee44 = t225;
    *(uint8_t*)0x7fff001fee43 = t226;
    *(uint8_t*)0x7fff001fee42 = t227;
    *(uint8_t*)0x7fff001fee41 = t228;
    *(uint64_t*)0x7fff001fee40 = v6603;

    // 0x142981748: mov qword ptr [rax + 8], r13
    *(uint8_t*)0x7fff001fee4f = t229;
    *(uint8_t*)0x7fff001fee4e = t230;
    *(uint8_t*)0x7fff001fee4d = t231;
    *(uint8_t*)0x7fff001fee4c = t232;
    *(uint8_t*)0x7fff001fee4b = t233;
    *(uint8_t*)0x7fff001fee4a = t234;
    *(uint8_t*)0x7fff001fee49 = t235;
    *(uint64_t*)0x7fff001fee48 = v6593;

    // 0x14298175e: mov qword ptr [rax + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t236;
    *(uint8_t*)0x7fff001fef36 = t237;
    *(uint8_t*)0x7fff001fef35 = t238;
    *(uint8_t*)0x7fff001fef34 = t239;
    *(uint8_t*)0x7fff001fef33 = t240;
    *(uint8_t*)0x7fff001fef32 = t241;
    *(uint8_t*)0x7fff001fef31 = t242;
    *(uint64_t*)0x7fff001fef30 = v6647;

    // 0x142981769: mov qword ptr [rax + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t243;
    *(uint8_t*)0x7fff001fef46 = t244;
    *(uint8_t*)0x7fff001fef45 = t245;
    *(uint8_t*)0x7fff001fef44 = t246;
    *(uint8_t*)0x7fff001fef43 = t247;
    *(uint8_t*)0x7fff001fef42 = t248;
    *(uint8_t*)0x7fff001fef41 = t249;
    *(uint64_t*)0x7fff001fef40 = v6666;

    // 0x142981774: mov qword ptr [rax + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
    *(uint64_t*)0x7fff001fef60 = v6685;

    // 0x14298177f: mov qword ptr [rax + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t257;
    *(uint8_t*)0x7fff001fef96 = t258;
    *(uint8_t*)0x7fff001fef95 = t259;
    *(uint8_t*)0x7fff001fef94 = t260;
    *(uint8_t*)0x7fff001fef93 = t261;
    *(uint8_t*)0x7fff001fef92 = t262;
    *(uint8_t*)0x7fff001fef91 = t263;
    *(uint64_t*)0x7fff001fef90 = v6704;

    // 0x1429817a2: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t264;
    *(uint8_t*)0x7fff001fefde = t265;
    *(uint8_t*)0x7fff001fefdd = t266;
    *(uint8_t*)0x7fff001fefdc = t267;
    *(uint8_t*)0x7fff001fefdb = t268;
    *(uint8_t*)0x7fff001fefda = t269;
    *(uint8_t*)0x7fff001fefd9 = t270;
    *(uint64_t*)0x7fff001fefd8 = v6751;

    // 0x14047b518: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x14047b51d;

    // 0x14047b525: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x14047b529;

    // 0x4942c9ebb2af304b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t271;
    *(uint8_t*)0x4942c9ebb2af304b = t271;

    // 0x4942c9ebb2af304d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t272;
    *(uint8_t*)0x4942c9ebb2af304b = t272;

    // 0x4942c9ebb2af304f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t273;
    *(uint8_t*)0x4942c9ebb2af304b = t273;

    // 0x4942c9ebb2af3051: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t274;
    *(uint8_t*)0x4942c9ebb2af304b = t274;

    // 0x4942c9ebb2af3053: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t275;
    *(uint8_t*)0x4942c9ebb2af304b = t275;

    // 0x4942c9ebb2af3055: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t276;
    *(uint8_t*)0x4942c9ebb2af304b = t276;

    // 0x4942c9ebb2af3057: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t277;
    *(uint8_t*)0x4942c9ebb2af304b = t277;

    // 0x4942c9ebb2af3059: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t278;
    *(uint8_t*)0x4942c9ebb2af304b = t278;

    // 0x4942c9ebb2af305b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t279;
    *(uint8_t*)0x4942c9ebb2af304b = t279;

    // 0x4942c9ebb2af305d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t280;
    *(uint8_t*)0x4942c9ebb2af304b = t280;

    // 0x4942c9ebb2af305f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t281;
    *(uint8_t*)0x4942c9ebb2af304b = t281;

    // 0x4942c9ebb2af3061: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t282;
    *(uint8_t*)0x4942c9ebb2af304b = t282;

    // 0x4942c9ebb2af3063: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t283;
    *(uint8_t*)0x4942c9ebb2af304b = t283;

    // 0x4942c9ebb2af3065: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t284;
    *(uint8_t*)0x4942c9ebb2af304b = t284;

    // 0x4942c9ebb2af3067: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t285;
    *(uint8_t*)0x4942c9ebb2af304b = t285;

    // 0x4942c9ebb2af3069: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t286;
    *(uint8_t*)0x4942c9ebb2af304b = t286;

    // 0x4942c9ebb2af306b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t287;
    *(uint8_t*)0x4942c9ebb2af304b = t287;

    // 0x4942c9ebb2af306d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t288;
    *(uint8_t*)0x4942c9ebb2af304b = t288;

    // 0x4942c9ebb2af306f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t289;
    *(uint8_t*)0x4942c9ebb2af304b = t289;

    // 0x4942c9ebb2af3071: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t290;
    *(uint8_t*)0x4942c9ebb2af304b = t290;

    // 0x4942c9ebb2af3073: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t291;
    *(uint8_t*)0x4942c9ebb2af304b = t291;

    // 0x4942c9ebb2af3075: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t292;
    *(uint8_t*)0x4942c9ebb2af304b = t292;

    // 0x4942c9ebb2af3077: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t293;
    *(uint8_t*)0x4942c9ebb2af304b = t293;

    // 0x4942c9ebb2af3079: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t294;
    *(uint8_t*)0x4942c9ebb2af304b = t294;

    // 0x4942c9ebb2af307b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t295;
    *(uint8_t*)0x4942c9ebb2af304b = t295;

    // 0x4942c9ebb2af307d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t296;
    *(uint8_t*)0x4942c9ebb2af304b = t296;

    // 0x4942c9ebb2af307f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t297;
    *(uint8_t*)0x4942c9ebb2af304b = t297;

    // 0x4942c9ebb2af3081: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t298;
    *(uint8_t*)0x4942c9ebb2af304b = t298;

    // 0x4942c9ebb2af3083: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t299;
    *(uint8_t*)0x4942c9ebb2af304b = t299;

    // 0x4942c9ebb2af3085: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t300;
    *(uint8_t*)0x4942c9ebb2af304b = t300;

    // 0x4942c9ebb2af3087: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t301;
    *(uint8_t*)0x4942c9ebb2af304b = t301;

    // 0x4942c9ebb2af3089: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t302;
    *(uint8_t*)0x4942c9ebb2af304b = t302;

    // 0x4942c9ebb2af308b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t303;
    *(uint8_t*)0x4942c9ebb2af304b = t303;

    // 0x4942c9ebb2af308d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t304;
    *(uint8_t*)0x4942c9ebb2af304b = t304;

    // 0x4942c9ebb2af308f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t305;
    *(uint8_t*)0x4942c9ebb2af304b = t305;

    // 0x4942c9ebb2af3091: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t306;
    *(uint8_t*)0x4942c9ebb2af304b = t306;

    // 0x4942c9ebb2af3093: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t307;
    *(uint8_t*)0x4942c9ebb2af304b = t307;

    // 0x4942c9ebb2af3095: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t308;
    *(uint8_t*)0x4942c9ebb2af304b = t308;

    // 0x4942c9ebb2af3097: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t309;
    *(uint8_t*)0x4942c9ebb2af304b = t309;

    // 0x4942c9ebb2af3099: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t310;
    *(uint8_t*)0x4942c9ebb2af304b = t310;

    // 0x4942c9ebb2af309b: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t311;
    *(uint8_t*)0x4942c9ebb2af304b = t311;

    // 0x4942c9ebb2af309d: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t312;
    *(uint8_t*)0x4942c9ebb2af304b = t312;

    // 0x4942c9ebb2af309f: add byte ptr [rax], al
    *(uint8_t*)0x4942c9ebb2af304b = t313;
    *(uint8_t*)0x4942c9ebb2af304b = t313;
```
