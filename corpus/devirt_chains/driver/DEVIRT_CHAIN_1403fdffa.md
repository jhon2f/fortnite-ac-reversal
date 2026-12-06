# Devirtualized pseudocode — chain driver_1403fdffa

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fdffa` |
| seed | `0xe53ac91efc00eda` |
| insns_emulated | `1223` |
| expected_insns | `1079` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1085 |
| raw mem_writes | 1581 |
| stmts after lifting | 2666 |
| constant-only writes before fold | 1759 |
| constant-only writes after fold  | 1759 |
| byte-stores coalesced | 177 |
| stmts killed by DCE | 1052 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v3769 ^ v3767)
    t3 = (v3771 * v3767)
    t4 = (v3782 >> 0x3c)
    t5 = (v3791 >> 0x20)
    t6 = (v3793 >> (zext<64>(extract<7:0>(v3784)) & 0x3f))
    t7 = (v3800 ^ v3778)
    t8 = (v3807 * v3767)
    t9 = (v3820 ^ v3818)
   t10 = (v3822 * v3818)
   t11 = (v3833 >> 0x3c)
   t12 = (v3853 >> 0x20)
   t13 = (v3855 >> (zext<64>(extract<7:0>(v3835)) & 0x3f))
   t14 = (v3862 ^ v3829)
   t15 = (v3869 * v3818)
   t16 = (v3876 ^ v3814)
   t17 = concat(0xe35fb19c74cca7, ((v3944 == 1) ? 0x1 : 0x0))
   t18 = (v3965 ^ v3952)
   t19 = (v3967 * v3952)
   t20 = (v3978 >> 0x3c)
   t21 = (v3987 >> 0x20)
   t22 = (v3989 >> (zext<64>(extract<7:0>(v3980)) & 0x3f))
   t23 = (v3996 ^ v3974)
   t24 = (v4003 * v3952)
   t25 = (v4010 ^ v3934)
   t26 = concat(0x98e5bcc1b326e6, ((v4040 == 1) ? 0x1 : 0x0))
   t27 = (v4050 ^ v4048)
   t28 = (v4052 * v4048)
   t29 = (v4063 >> 0x3c)
   t30 = (v4072 >> 0x20)
   t31 = (v4074 >> (zext<64>(extract<7:0>(v4065)) & 0x3f))
   t32 = (v4081 ^ v4059)
   t33 = (v4088 * v4048)
   t34 = (v4095 ^ v3934)
   t35 = concat(extract<63:8>(v3765), ((v4114 == 1) ? 0x1 : 0x0))
   t36 = concat(0x98e5bcc1b326e6, (((v4040 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)))
   t37 = concat(0x98e5bcc1b326e6, ((((v4040 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4114 == 1) ? 0x1 : 0x0)))
   t38 = zext<?>(v4213)
   t39 = concat(extract<63:8>(v3765), (((v4114 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)))
   t40 = concat(extract<63:8>(v3765), ((((v4114 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4040 == 1) ? 0x1 : 0x0)))
   t41 = zext<?>(v4404)
   t42 = zext<?>(v4409)
   t43 = (v5537 ^ v5535)
   t44 = (v5539 * v5535)
   t45 = (v5550 >> 0x3c)
   t46 = (v5559 >> 0x20)
   t47 = (v5561 >> (zext<64>(extract<7:0>(v5552)) & 0x3f))
   t48 = (v5568 ^ v5546)
   t49 = (v5575 * v5535)
   t50 = (v5582 ^ v3934)
   t51 = (v5604 - v5415)
   t52 = (v5606 - v5473)
   t53 = (v5638 + v5630)
   t54 = (v5726 * v5724)
   t55 = (v5728 & 0xffffffffffffff00)
   t56 = (v5732 | v5722)
   t57 = (v5746 * v5739)
   t58 = (v5752 * v5739)
   t59 = (v5748 - v5724)
   t60 = (v5777 + v5724)
   t61 = (v5754 - v5781)
   t62 = -(v5803)
   t63 = (v5846 - v5724)
   t64 = (v5830 + v5848)
   t65 = (v5864 * v5724)
   t66 = (v5795 + v5870)
   t67 = (v5838 - v5870)
   t68 = (v5866 + v5882)
   t69 = (v6489 * v6491)
   t70 = (v6530 * v6491)
   t71 = (v6532 * v6510)
   t72 = (v6534 + v6542)
   t73 = (v6518 + v6570)
   t74 = (v6560 - v6570)
   t75 = (v7142 * v7138)
   t76 = (v7144 + v7136)
   t77 = -(v7136)
   t78 = (v7166 * v7138)
   t79 = (v7158 + v7168)
   t80 = (v7148 + v7180)
   t81 = (v7168 - v7180)
   t82 = (v7871 + v5586)
   t83 = (v8200 * v8415)
   t84 = (v8421 >> 0x20)
   t85 = (v8430 >> 0x3c)
   t86 = (v8423 >> (zext<64>(extract<7:0>(v8432)) & 0x3f))
   t87 = (v8439 ^ v8417)
   t88 = (v8448 * v8415)
   t89 = (v8455 ^ v8411)
   t90 = (v8466 * v8459)
   t91 = (v8472 ^ v8468)
   t92 = concat(extract<63:8>(v8474), 0x0)
   t93 = concat(extract<63:8>(v8474), 0x8)
   t94 = extract<63:56>(v2048)
   t95 = extract<55:48>(v2048)
   t96 = extract<47:40>(v2048)
   t97 = extract<39:32>(v2048)
   t98 = extract<31:24>(v2048)
   t99 = extract<23:16>(v2048)
  t100 = extract<15:8>(v2048)
  t101 = extract<63:56>(v2050)
  t102 = extract<55:48>(v2050)
  t103 = extract<47:40>(v2050)
  t104 = extract<39:32>(v2050)
  t105 = extract<31:24>(v2050)
  t106 = extract<23:16>(v2050)
  t107 = extract<15:8>(v2050)
  t108 = extract<63:56>(v2054)
  t109 = extract<55:48>(v2054)
  t110 = extract<47:40>(v2054)
  t111 = extract<39:32>(v2054)
  t112 = extract<31:24>(v2054)
  t113 = extract<23:16>(v2054)
  t114 = extract<15:8>(v2054)
  t115 = extract<63:56>(v2058)
  t116 = extract<55:48>(v2058)
  t117 = extract<47:40>(v2058)
  t118 = extract<39:32>(v2058)
  t119 = extract<31:24>(v2058)
  t120 = extract<23:16>(v2058)
  t121 = extract<15:8>(v2058)
  t122 = extract<63:56>(v2056)
  t123 = extract<55:48>(v2056)
  t124 = extract<47:40>(v2056)
  t125 = extract<39:32>(v2056)
  t126 = extract<31:24>(v2056)
  t127 = extract<23:16>(v2056)
  t128 = extract<15:8>(v2056)
  t129 = extract<63:56>(v2051)
  t130 = extract<55:48>(v2051)
  t131 = extract<47:40>(v2051)
  t132 = extract<39:32>(v2051)
  t133 = extract<31:24>(v2051)
  t134 = extract<23:16>(v2051)
  t135 = extract<15:8>(v2051)
  t136 = extract<63:56>(v2053)
  t137 = extract<55:48>(v2053)
  t138 = extract<47:40>(v2053)
  t139 = extract<39:32>(v2053)
  t140 = extract<31:24>(v2053)
  t141 = extract<23:16>(v2053)
  t142 = extract<15:8>(v2053)
  t143 = extract<63:56>(v2055)
  t144 = extract<55:48>(v2055)
  t145 = extract<47:40>(v2055)
  t146 = extract<39:32>(v2055)
  t147 = extract<31:24>(v2055)
  t148 = extract<23:16>(v2055)
  t149 = extract<15:8>(v2055)
  t150 = extract<63:56>(v2057)
  t151 = extract<55:48>(v2057)
  t152 = extract<47:40>(v2057)
  t153 = extract<39:32>(v2057)
  t154 = extract<31:24>(v2057)
  t155 = extract<23:16>(v2057)
  t156 = extract<15:8>(v2057)
  t157 = extract<63:56>(v2403)
  t158 = extract<55:48>(v2403)
  t159 = extract<47:40>(v2403)
  t160 = extract<39:32>(v2403)
  t161 = extract<31:24>(v2403)
  t162 = extract<23:16>(v2403)
  t163 = extract<15:8>(v2403)
  t164 = extract<63:56>(v2059)
  t165 = extract<55:48>(v2059)
  t166 = extract<47:40>(v2059)
  t167 = extract<39:32>(v2059)
  t168 = extract<31:24>(v2059)
  t169 = extract<23:16>(v2059)
  t170 = extract<15:8>(v2059)
  t171 = extract<63:56>(v2049)
  t172 = extract<55:48>(v2049)
  t173 = extract<47:40>(v2049)
  t174 = extract<39:32>(v2049)
  t175 = extract<31:24>(v2049)
  t176 = extract<23:16>(v2049)
  t177 = extract<15:8>(v2049)
  t178 = (v3927 - v3936)
  t179 = extract<63:56>(v3765)
  t180 = extract<55:48>(v3765)
  t181 = extract<47:40>(v3765)
  t182 = extract<39:32>(v3765)
  t183 = extract<31:24>(v3765)
  t184 = extract<23:16>(v3765)
  t185 = extract<15:8>(v3765)
  t186 = extract<63:56>(v3934)
  t187 = extract<55:48>(v3934)
  t188 = extract<47:40>(v3934)
  t189 = extract<39:32>(v3934)
  t190 = extract<31:24>(v3934)
  t191 = extract<23:16>(v3934)
  t192 = extract<15:8>(v3934)
  t193 = (v4014 - v4032)
  t194 = (v4099 - v4106)
  t195 = ((((v4040 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4114 == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v4212)
  t197 = ((((v4114 == 1) ? 0x1 : 0x0) & ((v3944 == 1) ? 0x1 : 0x0)) & ((v4040 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v4403)
  t199 = (v4404 | 0xb326e65f)
  t200 = extract<63:56>(v4528)
  t201 = extract<55:48>(v4528)
  t202 = extract<47:40>(v4528)
  t203 = extract<39:32>(v4528)
  t204 = extract<31:24>(v4528)
  t205 = extract<23:16>(v4528)
  t206 = extract<15:8>(v4528)
  t207 = extract<63:56>(v5079)
  t208 = extract<55:48>(v5079)
  t209 = extract<47:40>(v5079)
  t210 = extract<39:32>(v5079)
  t211 = extract<31:24>(v5079)
  t212 = extract<23:16>(v5079)
  t213 = extract<15:8>(v5079)
  t214 = extract<63:56>(v5094)
  t215 = extract<55:48>(v5094)
  t216 = extract<47:40>(v5094)
  t217 = extract<39:32>(v5094)
  t218 = extract<31:24>(v5094)
  t219 = extract<23:16>(v5094)
  t220 = extract<15:8>(v5094)
  t221 = extract<63:56>(v5586)
  t222 = extract<55:48>(v5586)
  t223 = extract<47:40>(v5586)
  t224 = extract<39:32>(v5586)
  t225 = extract<31:24>(v5586)
  t226 = extract<23:16>(v5586)
  t227 = extract<15:8>(v5586)
  t228 = extract<63:56>(v6178)
  t229 = extract<55:48>(v6178)
  t230 = extract<47:40>(v6178)
  t231 = extract<39:32>(v6178)
  t232 = extract<31:24>(v6178)
  t233 = extract<23:16>(v6178)
  t234 = extract<15:8>(v6178)
  t235 = extract<63:56>(v6217)
  t236 = extract<55:48>(v6217)
  t237 = extract<47:40>(v6217)
  t238 = extract<39:32>(v6217)
  t239 = extract<31:24>(v6217)
  t240 = extract<23:16>(v6217)
  t241 = extract<15:8>(v6217)
  t242 = extract<63:56>(v5922)
  t243 = extract<55:48>(v5922)
  t244 = extract<47:40>(v5922)
  t245 = extract<39:32>(v5922)
  t246 = extract<31:24>(v5922)
  t247 = extract<23:16>(v5922)
  t248 = extract<15:8>(v5922)
  t249 = extract<63:56>(v6594)
  t250 = extract<55:48>(v6594)
  t251 = extract<47:40>(v6594)
  t252 = extract<39:32>(v6594)
  t253 = extract<31:24>(v6594)
  t254 = extract<23:16>(v6594)
  t255 = extract<15:8>(v6594)
  t256 = extract<63:56>(v6613)
  t257 = extract<55:48>(v6613)
  t258 = extract<47:40>(v6613)
  t259 = extract<39:32>(v6613)
  t260 = extract<31:24>(v6613)
  t261 = extract<23:16>(v6613)
  t262 = extract<15:8>(v6613)
  t263 = extract<63:56>(v6681)
  t264 = extract<55:48>(v6681)
  t265 = extract<47:40>(v6681)
  t266 = extract<39:32>(v6681)
  t267 = extract<31:24>(v6681)
  t268 = extract<23:16>(v6681)
  t269 = extract<15:8>(v6681)
  t270 = extract<63:56>(v6694)
  t271 = extract<55:48>(v6694)
  t272 = extract<47:40>(v6694)
  t273 = extract<39:32>(v6694)
  t274 = extract<31:24>(v6694)
  t275 = extract<23:16>(v6694)
  t276 = extract<15:8>(v6694)
  t277 = extract<63:56>(v6897)
  t278 = extract<55:48>(v6897)
  t279 = extract<47:40>(v6897)
  t280 = extract<39:32>(v6897)
  t281 = extract<31:24>(v6897)
  t282 = extract<23:16>(v6897)
  t283 = extract<15:8>(v6897)
  t284 = extract<63:56>(v7204)
  t285 = extract<55:48>(v7204)
  t286 = extract<47:40>(v7204)
  t287 = extract<39:32>(v7204)
  t288 = extract<31:24>(v7204)
  t289 = extract<23:16>(v7204)
  t290 = extract<15:8>(v7204)
  t291 = extract<63:56>(v8180)
  t292 = extract<55:48>(v8180)
  t293 = extract<47:40>(v8180)
  t294 = extract<39:32>(v8180)
  t295 = extract<31:24>(v8180)
  t296 = extract<23:16>(v8180)
  t297 = extract<15:8>(v8180)
  t298 = extract<63:56>(v8156)
  t299 = extract<55:48>(v8156)
  t300 = extract<47:40>(v8156)
  t301 = extract<39:32>(v8156)
  t302 = extract<31:24>(v8156)
  t303 = extract<23:16>(v8156)
  t304 = extract<15:8>(v8156)
  t305 = extract<63:56>(v8178)
  t306 = extract<55:48>(v8178)
  t307 = extract<47:40>(v8178)
  t308 = extract<39:32>(v8178)
  t309 = extract<31:24>(v8178)
  t310 = extract<23:16>(v8178)
  t311 = extract<15:8>(v8178)
  t312 = extract<63:56>(v8164)
  t313 = extract<55:48>(v8164)
  t314 = extract<47:40>(v8164)
  t315 = extract<39:32>(v8164)
  t316 = extract<31:24>(v8164)
  t317 = extract<23:16>(v8164)
  t318 = extract<15:8>(v8164)
  t319 = extract<63:56>(v8196)
  t320 = extract<55:48>(v8196)
  t321 = extract<47:40>(v8196)
  t322 = extract<39:32>(v8196)
  t323 = extract<31:24>(v8196)
  t324 = extract<23:16>(v8196)
  t325 = extract<15:8>(v8196)
  t326 = extract<63:56>(v8194)
  t327 = extract<55:48>(v8194)
  t328 = extract<47:40>(v8194)
  t329 = extract<39:32>(v8194)
  t330 = extract<31:24>(v8194)
  t331 = extract<23:16>(v8194)
  t332 = extract<15:8>(v8194)
  t333 = (v8474 - 0x40)
  t334 = (v8474 - 0x320)
  t335 = extract<63:56>(v8413)
  t336 = extract<55:48>(v8413)
  t337 = extract<47:40>(v8413)
  t338 = extract<39:32>(v8413)
  t339 = extract<31:24>(v8413)
  t340 = extract<23:16>(v8413)
  t341 = extract<15:8>(v8413)
  t342 = extract<63:56>(v8474)
  t343 = extract<55:48>(v8474)
  t344 = extract<47:40>(v8474)
  t345 = extract<39:32>(v8474)
  t346 = extract<31:24>(v8474)
  t347 = extract<23:16>(v8474)
  t348 = extract<15:8>(v8474)
  t349 = extract<63:56>(v8411)
  t350 = extract<55:48>(v8411)
  t351 = extract<47:40>(v8411)
  t352 = extract<39:32>(v8411)
  t353 = extract<31:24>(v8411)
  t354 = extract<23:16>(v8411)
  t355 = extract<15:8>(v8411)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020e08e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428e6ab3: mov rbp, rsp
    rbp = v2770;

    // 0x1428e6abd: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1428e6ac9: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1428e6ad1: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1428e6b04: mov r8, rdx
    r8 = v2856;

    // 0x1428e6b0e: mov rax, rcx
    rax = v2792;

    // 0x1428e6b31: imul rdx, r8
    rdx = v2891;

    // 0x1428e6b35: mov r10, r8
    r10 = v2858;

    // 0x1428e6b64: mov r9, r8
    r9 = v2947;

    // 0x1428e6b87: imul r8, r9
    r8 = v2978;

    // 0x1428e6b8b: mov r14, r9
    r14 = v2949;

    // 0x1428e6ba3: mov r15, rcx
    r15 = v3017;

    // 0x1428e6bb4: mov rsi, rdi
    rsi = v2805;

    // 0x1428e6bb7: mov rdx, rdi
    rdx = v2805;

    // 0x1428e6bba: xor rdx, rax
    rdx = v3032;

    // 0x1428e6bc1: mov rcx, rdx
    rcx = v3045;

    // 0x1428e6bc8: mov rdi, rdx
    rdi = v3045;

    // 0x1428e6bcf: shr rdi, cl
    rdi = v3060;

    // 0x1428e6bd9: mov r9, rdi
    r9 = v3081;

    // 0x1428e6be6: mov rdx, rsi
    rdx = v3034;

    // 0x1428e6be9: xor rdx, rax
    rdx = v3087;

    // 0x1428e6bf0: mov rcx, rdx
    rcx = v3098;

    // 0x1428e6bf7: mov rdi, rdx
    rdi = v3098;

    // 0x1428e6c18: mov r11, rax
    r11 = v3147;

    // 0x1428e6c2c: mov rdx, rsi
    rdx = v3034;

    // 0x1428e6c36: xor rdx, rax
    rdx = v3167;

    // 0x1428e6c3d: mov rcx, rdx
    rcx = v3189;

    // 0x1428e6c44: mov rdi, rdx
    rdi = v3189;

    // 0x1428e6c74: mov r8, r9
    r8 = v3085;

    // 0x1428e6ca4: mov rdi, rsi
    rdi = v3034;

    // 0x1428e6ca7: xor rdi, rdx
    rdi = v3331;

    // 0x1428e6cae: mov rcx, rdi
    rcx = v3342;

    // 0x1428e6cb5: mov r9, rdi
    r9 = v3342;

    // 0x1428e6cfd: mov rdi, rax
    rdi = v3442;

    // 0x1428e6d00: mov rsi, rax
    rsi = v3442;

    // 0x1428e6d0a: mov rcx, rdi
    rcx = v3457;

    // 0x1428e6d11: mov rax, rdi
    rax = v3457;

    // 0x1428e6d2c: mov rdi, rsi
    rdi = v3448;

    // 0x1428e6d2f: mov r8, rsi
    r8 = v3448;

    // 0x1428e6d39: mov rcx, rdi
    rcx = v3510;

    // 0x1428e6d40: mov rsi, rdi
    rsi = v3510;

    // 0x1428e6d58: mov r15, rbx
    r15 = v2807;

    // 0x1428e6d81: mov rdx, r8
    rdx = v3501;

    // 0x1428e6d92: mov rcx, rdx
    rcx = v3621;

    // 0x1428e6d99: mov rdi, rdx
    rdi = v3621;

    // 0x1428e6dd3: mov rdx, r8
    rdx = v3501;

    // 0x1428e6ddd: mov rcx, rdx
    rcx = v3706;

    // 0x1428e6de4: mov r11, rdx
    r11 = v3706;

    // 0x1428e6e05: sete r13b
    r13 = t1;

    // 0x1428e6e09: mov r8, qword ptr [r12 + 0x30]
    r8 = v2050;

    // 0x1428e6e18: mov rdx, r8
    rdx = v3765;

    // 0x1428e6e1b: xor rdx, rax
    rdx = t2;

    // 0x1428e6e1e: imul rdx, rax
    rdx = t3;

    // 0x1428e6e22: mov rcx, rdx
    rcx = v3778;

    // 0x1428e6e25: shr rcx, 0x3c
    rcx = t4;

    // 0x1428e6e29: mov rsi, rdx
    rsi = v3778;

    // 0x1428e6e2c: shr rsi, 0x20
    rsi = t5;

    // 0x1428e6e30: shr rsi, cl
    rsi = t6;

    // 0x1428e6e33: xor rsi, rdx
    rsi = t7;

    // 0x1428e6e36: imul rsi, rax
    rsi = t8;

    // 0x1428e6e44: mov rdx, r8
    rdx = v3765;

    // 0x1428e6e47: xor rdx, rax
    rdx = t9;

    // 0x1428e6e4a: imul rdx, rax
    rdx = t10;

    // 0x1428e6e4e: mov rcx, rdx
    rcx = v3829;

    // 0x1428e6e51: shr rcx, 0x3c
    rcx = t11;

    // 0x1428e6e59: mov r12, rdx
    r12 = v3829;

    // 0x1428e6e5c: shr r12, 0x20
    r12 = t12;

    // 0x1428e6e60: shr r12, cl
    r12 = t13;

    // 0x1428e6e63: xor r12, rdx
    r12 = t14;

    // 0x1428e6e66: imul r12, rax
    r12 = t15;

    // 0x1428e6e7e: mov r10, qword ptr [rbp - 0x80]
    r10 = v3017;

    // 0x1428e6e85: xor r12, rsi
    r12 = t16;

    // 0x1428e6e88: mov r9, rsi
    r9 = v3814;

    // 0x1428e6e98: sete r11b
    r11 = t17;

    // 0x1428e6eb4: mov rdx, r8
    rdx = v3765;

    // 0x1428e6eb7: xor rdx, rsi
    rdx = t18;

    // 0x1428e6eba: imul rdx, rsi
    rdx = t19;

    // 0x1428e6ebe: mov rcx, rdx
    rcx = v3974;

    // 0x1428e6ec1: shr rcx, 0x3c
    rcx = t20;

    // 0x1428e6ec5: mov rax, rdx
    rax = v3974;

    // 0x1428e6ec8: shr rax, 0x20
    rax = t21;

    // 0x1428e6ecc: shr rax, cl
    rax = t22;

    // 0x1428e6ecf: xor rax, rdx
    rax = t23;

    // 0x1428e6ed2: imul rax, rsi
    rax = t24;

    // 0x1428e6ed6: xor rax, r9
    rax = t25;

    // 0x1428e6eed: sete bl
    rbx = t26;

    // 0x1428e6efd: mov rax, r8
    rax = v3765;

    // 0x1428e6f00: xor rax, rdx
    rax = t27;

    // 0x1428e6f03: imul rax, rdx
    rax = t28;

    // 0x1428e6f07: mov rcx, rax
    rcx = v4059;

    // 0x1428e6f0a: shr rcx, 0x3c
    rcx = t29;

    // 0x1428e6f0e: mov rsi, rax
    rsi = v4059;

    // 0x1428e6f11: shr rsi, 0x20
    rsi = t30;

    // 0x1428e6f15: shr rsi, cl
    rsi = t31;

    // 0x1428e6f18: xor rsi, rax
    rsi = t32;

    // 0x1428e6f1b: imul rsi, rdx
    rsi = t33;

    // 0x1428e6f1f: xor rsi, r9
    rsi = t34;

    // 0x1428e6f33: sete r8b
    r8 = t35;

    // 0x1428e6f37: mov rdi, qword ptr [rbp - 8]
    rdi = v3429;

    // 0x1428e6f3d: and r13b, byte ptr [rbp - 0x20]
    r13 = t1;

    // 0x1428e6f41: and r13b, byte ptr [rbp - 0x28]
    r13 = t1;

    // 0x1428e6f45: mov rcx, r15
    rcx = v3563;

    // 0x1428e6f52: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2990;

    // 0x1428e6f68: and bl, r11b
    rbx = t36;

    // 0x1428e6f6b: and bl, r8b
    rbx = t37;

    // 0x1428e6f6e: movzx edx, bl
    rdx = t38;

    // 0x1428e6f74: mov r11, r10
    r11 = v3918;

    // 0x1428e6f8a: mov rcx, rdx
    rcx = v4216;

    // 0x1428e6f8d: or rcx, rsi
    rcx = v4245;

    // 0x1428e6f90: mov rdx, rcx
    rdx = v4260;

    // 0x1428e6fa1: mov rsi, rax
    rsi = v4289;

    // 0x1428e6fa4: mov r13, rax
    r13 = v4289;

    // 0x1428e6fa7: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2826;

    // 0x1428e6fae: or rsi, rbx
    rsi = v4291;

    // 0x1428e6fb8: mov r9, rcx
    r9 = v4282;

    // 0x1428e6fbb: or rcx, rsi
    rcx = v4297;

    // 0x1428e6fbe: mov r10, qword ptr [rbp - 0x68]
    r10 = v3898;

    // 0x1428e6fc2: or rcx, r10
    rcx = v4317;

    // 0x1428e6fc5: or rcx, rdx
    rcx = v4326;

    // 0x1428e6fc8: mov r14, rdx
    r14 = v4267;

    // 0x1428e6fcf: mov rdx, rdi
    rdx = v4122;

    // 0x1428e6fd6: or rcx, rdi
    rcx = v4333;

    // 0x1428e6fe3: imul rax, rcx
    rax = v4373;

    // 0x1428e6ff4: and r8b, byte ptr [rbp - 0x88]
    r8 = t39;

    // 0x1428e6ffb: and r8b, byte ptr [rbp - 0x40]
    r8 = t40;

    // 0x1428e6fff: movzx eax, r8b
    rax = t41;

    // 0x1428e7003: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3563;

    // 0x1428e700a: or eax, r8d
    rax = t42;

    // 0x1428e7010: mov rsi, rax
    rsi = v4417;

    // 0x1428e7017: or r9, rbx
    r9 = v4295;

    // 0x1428e701a: mov rax, r9
    rax = v4437;

    // 0x1428e7024: or rax, r12
    rax = v4160;

    // 0x1428e7027: or rax, r15
    rax = v4457;

    // 0x1428e702a: or rax, rsi
    rax = v4464;

    // 0x1428e702d: or rax, rdx
    rax = v4471;

    // 0x1428e703a: imul rsi, rax
    rsi = v4485;

    // 0x1428e7048: mul rdx
    rax = v4491;

    // 0x1428e704b: add rdx, rsi
    rdx = v4487;

    // 0x1428e704e: mov rsi, r14
    rsi = v4340;

    // 0x1428e7051: or rsi, r10
    rsi = v4324;

    // 0x1428e7058: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x1428e705c: imul rdi, qword ptr [r14 + 0x50]
    rdi = v2054;

    // 0x1428e70a1: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3411;

    // 0x1428e70c6: or rdx, r13
    rdx = v4293;

    // 0x1428e70c9: or rdx, rsi
    rdx = v4656;

    // 0x1428e70dd: imul rax, rdx
    rax = v4681;

    // 0x1428e70ee: mov r9, rdx
    r9 = v4689;

    // 0x1428e70fb: imul rax, rcx
    rax = v4699;

    // 0x1428e710c: mov r10, rcx
    r10 = v4707;

    // 0x1428e7122: mov r12, r8
    r12 = v4407;

    // 0x1428e714a: add rsi, rax
    rsi = v4737;

    // 0x1428e715e: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x1428e718d: mov r15, qword ptr [rbp - 0x98]
    r15 = v3501;

    // 0x1428e7194: mov rsi, r15
    rsi = v4843;

    // 0x1428e719e: mov rcx, rsi
    rcx = v4854;

    // 0x1428e71a5: mov rbx, rsi
    rbx = v4854;

    // 0x1428e71b9: mov r8, r15
    r8 = v4843;

    // 0x1428e71c3: mov rcx, r8
    rcx = v4894;

    // 0x1428e71ca: mov rax, r8
    rax = v4894;

    // 0x1428e71ec: mov rsi, r15
    rsi = v4843;

    // 0x1428e71f6: mov rcx, rsi
    rcx = v4956;

    // 0x1428e71fd: mov rdi, rsi
    rdi = v4956;

    // 0x1428e721b: mov rsi, r15
    rsi = v4843;

    // 0x1428e7225: mov rcx, rsi
    rcx = v5014;

    // 0x1428e722c: mov r8, rsi
    r8 = v5014;

    // 0x1428e725a: imul r9, qword ptr [r14 + 0x88]
    r9 = v2058;

    // 0x1428e7269: imul r10, qword ptr [r14 + 0xe8]
    r10 = v2051;

    // 0x1428e72a2: mov r8, r15
    r8 = v4843;

    // 0x1428e72ac: mov rcx, r8
    rcx = v5164;

    // 0x1428e72b3: mov rbx, r8
    rbx = v5164;

    // 0x1428e72de: mov rdi, rax
    rdi = v5225;

    // 0x1428e72f2: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3034;

    // 0x1428e72f9: xor rsi, rax
    rsi = v5245;

    // 0x1428e7300: mov rcx, rsi
    rcx = v5256;

    // 0x1428e7307: mov r8, rsi
    r8 = v5256;

    // 0x1428e731c: mov rcx, r8
    rcx = v5296;

    // 0x1428e732a: mov r14, qword ptr [rbp - 0x60]
    r14 = v2858;

    // 0x1428e733b: sub rsi, rdx
    rsi = v5329;

    // 0x1428e733e: imul rsi, r14
    rsi = v5331;

    // 0x1428e7342: add rsi, rdx
    rsi = v5339;

    // 0x1428e735f: mov r8, r15
    r8 = v4843;

    // 0x1428e7369: mov rcx, r8
    rcx = v5380;

    // 0x1428e7370: mov rdi, r8
    rdi = v5380;

    // 0x1428e737a: mov r11, qword ptr [rbp - 8]
    r11 = v4122;

    // 0x1428e7382: add rax, rsi
    rax = v5343;

    // 0x1428e73ab: imul rdx, r13
    rdx = v5454;

    // 0x1428e73af: mov rcx, rdi
    rcx = v5434;

    // 0x1428e73c5: mov r10, qword ptr [rbp - 0x68]
    r10 = v3898;

    // 0x1428e73cd: lea rbx, [rdx + rdi]
    rbx = v5473;

    // 0x1428e73f0: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3765;

    // 0x1428e73f7: xor r9, r8
    r9 = t43;

    // 0x1428e73fa: imul r9, r8
    r9 = t44;

    // 0x1428e73fe: mov rcx, r9
    rcx = v5546;

    // 0x1428e7401: shr rcx, 0x3c
    rcx = t45;

    // 0x1428e7405: mov r15, r9
    r15 = v5546;

    // 0x1428e7408: shr r15, 0x20
    r15 = t46;

    // 0x1428e740c: shr r15, cl
    r15 = t47;

    // 0x1428e740f: xor r15, r9
    r15 = t48;

    // 0x1428e7412: imul r15, r8
    r15 = t49;

    // 0x1428e7416: xor r15, qword ptr [rbp - 0x90]
    r15 = t50;

    // 0x1428e7424: mov rcx, r15
    rcx = v5586;

    // 0x1428e7427: sub rcx, rax
    rcx = t51;

    // 0x1428e742a: sub rcx, rdx
    rcx = t52;

    // 0x1428e742d: sub rcx, rdi
    rcx = v5614;

    // 0x1428e7430: sub rcx, rsi
    rcx = v5622;

    // 0x1428e743d: add rax, rcx
    rax = t53;

    // 0x1428e7440: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2673;

    // 0x1428e7444: mov rcx, qword ptr [rdi]
    rcx = v2710;

    // 0x1428e7451: add rbx, rsi
    rbx = v5663;

    // 0x1428e7469: add rbx, rax
    rbx = v5685;

    // 0x1428e7470: mov rax, qword ptr [rbp - 0x78]
    rax = v4269;

    // 0x1428e7479: mov rax, qword ptr [rdi + 8]
    rax = v2048;

    // 0x1428e7487: imul rdx, rax
    rdx = t54;

    // 0x1428e748b: and rdx, 0xffffffffffffff00
    rdx = t55;

    // 0x1428e7492: or rdx, rcx
    rdx = t56;

    // 0x1428e749f: imul rsi, rdx
    rsi = t57;

    // 0x1428e74ad: imul r9, rdx
    r9 = t58;

    // 0x1428e74b1: sub rsi, rax
    rsi = t59;

    // 0x1428e74b8: imul rsi, r14
    rsi = v5758;

    // 0x1428e74bc: lea rcx, [rsi + rax]
    rcx = t60;

    // 0x1428e74c0: sub r9, rcx
    r9 = t61;

    // 0x1428e74c7: add rcx, r9
    rcx = v5781;

    // 0x1428e74ca: add r9, rsi
    r9 = v5777;

    // 0x1428e74eb: neg r9
    r9 = t62;

    // 0x1428e74ee: mov rdx, r9
    rdx = v5838;

    // 0x1428e74f1: sub rdx, rax
    rdx = t63;

    // 0x1428e74f4: add rsi, rdx
    rsi = t64;

    // 0x1428e7501: imul rdx, rax
    rdx = t65;

    // 0x1428e7505: imul rsi, r13
    rsi = v5856;

    // 0x1428e7509: add rcx, rsi
    rcx = t66;

    // 0x1428e750c: sub r9, rsi
    r9 = t67;

    // 0x1428e750f: add rdx, r9
    rdx = t68;

    // 0x1428e7516: add rcx, rdx
    rcx = v5874;

    // 0x1428e7519: sub r9, rdx
    r9 = v5882;

    // 0x1428e7521: add r9, rcx
    r9 = v5902;

    // 0x1428e7524: mov r10, rdi
    r10 = v5648;

    // 0x1428e752b: mov rcx, r14
    rcx = v5322;

    // 0x1428e754a: mov rax, rcx
    rax = v5936;

    // 0x1428e7550: mov r8, rax
    r8 = v5950;

    // 0x1428e7553: add rdx, rdi
    rdx = v5942;

    // 0x1428e755a: mov r11, r14
    r11 = v5322;

    // 0x1428e7565: add rsi, rdx
    rsi = v5957;

    // 0x1428e7568: add r8, r13
    r8 = v5932;

    // 0x1428e7586: mov rax, r13
    rax = v5932;

    // 0x1428e758c: mov rdi, rax
    rdi = v6011;

    // 0x1428e758f: add rdx, r10
    rdx = v6003;

    // 0x1428e7596: add r14, rdx
    r14 = v6018;

    // 0x1428e75b1: mov rax, rcx
    rax = v5936;

    // 0x1428e75b7: mov r10, rax
    r10 = v6048;

    // 0x1428e75ba: add rdx, r12
    rdx = v6040;

    // 0x1428e75c1: add r11, rdx
    r11 = v6055;

    // 0x1428e75c4: add rdi, rax
    rdi = v6048;

    // 0x1428e75ca: mov rax, qword ptr [rbp - 8]
    rax = v4122;

    // 0x1428e75d6: add r8, rdi
    r8 = v6097;

    // 0x1428e75dc: sub r10, rdi
    r10 = v6053;

    // 0x1428e75df: sbb r11, r14
    r11 = v6067;

    // 0x1428e75e2: mov rcx, r11
    rcx = v6125;

    // 0x1428e75e5: mov rax, qword ptr [rbp - 0x20]
    rax = v4160;

    // 0x1428e75ed: mov r14, r10
    r14 = v6117;

    // 0x1428e75f4: add r8, r14
    r8 = v6143;

    // 0x1428e75fa: mov r12, qword ptr [rbp - 0x58]
    r12 = v2673;

    // 0x1428e760a: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1428e7637: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1428e765b: mov rax, qword ptr [rbp - 0xc0]
    rax = v3231;

    // 0x1428e7662: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3258;

    // 0x1428e768c: mov rax, r13
    rax = v5932;

    // 0x1428e7692: add rdx, r15
    rdx = v6275;

    // 0x1428e7699: add rbx, rdx
    rbx = v6288;

    // 0x1428e769c: add rax, r10
    rax = v6117;

    // 0x1428e76a2: sub rax, r14
    rax = v6308;

    // 0x1428e76a5: sbb rbx, rcx
    rbx = v6316;

    // 0x1428e76a8: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4180;

    // 0x1428e76b4: add r8, rax
    r8 = v6346;

    // 0x1428e76c4: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4771;

    // 0x1428e76c8: mov r15, qword ptr [rbp - 0x128]
    r15 = v4822;

    // 0x1428e76d3: sub r10, r14
    r10 = v6117;

    // 0x1428e76d6: sbb r11, rcx
    r11 = v6125;

    // 0x1428e76d9: sub r10, rax
    r10 = v6383;

    // 0x1428e76dc: sbb r11, rbx
    r11 = v6391;

    // 0x1428e76df: mov rax, qword ptr [rbp - 0x48]
    rax = v5693;

    // 0x1428e76ec: mov rax, qword ptr [rbp - 0x30]
    rax = v4417;

    // 0x1428e76f8: add r10, r8
    r10 = v6350;

    // 0x1428e7716: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3765;

    // 0x1428e771d: imul rdx, rdi
    rdx = t69;

    // 0x1428e7721: mov r8, qword ptr [rbp - 0x130]
    r8 = v4437;

    // 0x1428e7728: or r8, qword ptr [rbp - 8]
    r8 = v4122;

    // 0x1428e773a: mov rax, r8
    rax = v6506;

    // 0x1428e7741: add rax, rdx
    rax = v6493;

    // 0x1428e774c: mov rdx, rdi
    rdx = v6491;

    // 0x1428e774f: imul rcx, rdi
    rcx = t70;

    // 0x1428e7753: imul rdx, rsi
    rdx = t71;

    // 0x1428e7757: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6178;

    // 0x1428e775e: add rcx, r14
    rcx = t72;

    // 0x1428e7761: add rcx, r8
    rcx = v6544;

    // 0x1428e7764: add rdx, r8
    rdx = v6538;

    // 0x1428e7767: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4293;

    // 0x1428e776b: imul rcx, rsi
    rcx = v6552;

    // 0x1428e776f: add rax, rcx
    rax = t73;

    // 0x1428e7772: sub rdx, rcx
    rdx = t74;

    // 0x1428e777a: add rdx, rax
    rdx = v6574;

    // 0x1428e7782: mov rax, qword ptr [rbp - 0x148]
    rax = v4528;

    // 0x1428e778e: mov rcx, qword ptr [rbp - 0x140]
    rcx = v4566;

    // 0x1428e7795: mov rdx, qword ptr [rbp - 0x100]
    rdx = v6165;

    // 0x1428e77a0: mov rax, qword ptr [rbp - 0x138]
    rax = v4545;

    // 0x1428e77aa: add rdx, rcx
    rdx = v6630;

    // 0x1428e77ad: add rdx, qword ptr [rbp - 0x150]
    rdx = v4587;

    // 0x1428e77b4: mov r15, r12
    r15 = v6163;

    // 0x1428e77c1: mov rax, qword ptr [rbp - 0x120]
    rax = v5079;

    // 0x1428e77d0: mov rax, qword ptr [rbp - 0x118]
    rax = v5094;

    // 0x1428e77df: mov r8, qword ptr [rbp - 0x50]
    r8 = v3309;

    // 0x1428e77ea: or r8, qword ptr [rbp - 0x158]
    r8 = v6709;

    // 0x1428e77ff: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3034;

    // 0x1428e7818: mov rax, r8
    rax = v6733;

    // 0x1428e781f: add rax, rdx
    rax = v6729;

    // 0x1428e7830: mov rdx, rdi
    rdx = v6727;

    // 0x1428e783b: add rcx, r8
    rcx = v6753;

    // 0x1428e783e: add rdx, r8
    rdx = v6753;

    // 0x1428e7846: add rax, rcx
    rax = v6785;

    // 0x1428e7849: sub rdx, rcx
    rdx = v6777;

    // 0x1428e7851: add rdx, rax
    rdx = v6789;

    // 0x1428e785c: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6260;

    // 0x1428e7863: sub r14, r12
    r14 = v6542;

    // 0x1428e7866: imul r14, qword ptr [rbp - 0x88]
    r14 = v6830;

    // 0x1428e786e: mov r13, qword ptr [rbp - 0x60]
    r13 = v5322;

    // 0x1428e7872: mov rsi, r13
    rsi = v6842;

    // 0x1428e7875: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6191;

    // 0x1428e7898: mov rax, rsi
    rax = v6848;

    // 0x1428e789e: mov r9, rax
    r9 = v6862;

    // 0x1428e78a1: add rdx, rcx
    rdx = v6854;

    // 0x1428e78a4: mov r11, r13
    r11 = v6842;

    // 0x1428e78a7: mov rbx, qword ptr [rbp - 0x110]
    rbx = v6204;

    // 0x1428e78b6: add r10, rdx
    r10 = v6869;

    // 0x1428e78b9: add r14, r12
    r14 = v6838;

    // 0x1428e78bc: mov rax, rdi
    rax = v6846;

    // 0x1428e78bf: add r9, rdi
    r9 = v6846;

    // 0x1428e78e0: mov rdi, rax
    rdi = v6931;

    // 0x1428e78e3: add rdx, rcx
    rdx = v6925;

    // 0x1428e78e6: mov rax, rbx
    rax = v6879;

    // 0x1428e78ed: add rax, rdx
    rax = v6938;

    // 0x1428e78f0: mov r8, rax
    r8 = v6952;

    // 0x1428e790b: mov rax, rsi
    rax = v6848;

    // 0x1428e7911: add rdx, rcx
    rdx = v6964;

    // 0x1428e7918: add r11, rdx
    r11 = v6977;

    // 0x1428e791b: add rdi, rax
    rdi = v6972;

    // 0x1428e7921: mov rsi, qword ptr [rbp - 8]
    rsi = v4122;

    // 0x1428e792d: add r9, rdi
    r9 = v7019;

    // 0x1428e7933: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4160;

    // 0x1428e7937: or rcx, qword ptr [rbp - 0x28]
    rcx = v7039;

    // 0x1428e793b: or rcx, qword ptr [rbp - 0x30]
    rcx = v7041;

    // 0x1428e793f: sub rax, rdi
    rax = v6972;

    // 0x1428e7942: sbb r11, r8
    r11 = v6989;

    // 0x1428e794c: mov r8, rdx
    r8 = v7076;

    // 0x1428e794f: or r8, r11
    r8 = v7071;

    // 0x1428e7952: add rax, r9
    rax = v7023;

    // 0x1428e7963: mov rax, rsi
    rax = v7013;

    // 0x1428e7966: or rax, r13
    rax = v6842;

    // 0x1428e7969: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6217;

    // 0x1428e796d: imul rax, rcx
    rax = v7136;

    // 0x1428e797b: imul rdx, rax
    rdx = t75;

    // 0x1428e797f: add rdx, rcx
    rdx = t76;

    // 0x1428e7982: mov rsi, r12
    rsi = v6828;

    // 0x1428e7985: sub rsi, rcx
    rsi = t77;

    // 0x1428e7992: imul rcx, rax
    rcx = t78;

    // 0x1428e7996: add rsi, rcx
    rsi = t79;

    // 0x1428e7999: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7172;

    // 0x1428e799e: add rdx, rsi
    rdx = t80;

    // 0x1428e79a1: sub rcx, rsi
    rcx = t81;

    // 0x1428e79a9: add rcx, rdx
    rcx = v7184;

    // 0x1428e79ac: mov r9, r13
    r9 = v6842;

    // 0x1428e79af: mov rbx, r13
    rbx = v6842;

    // 0x1428e79b2: mov r13, qword ptr [rbp - 0x78]
    r13 = v6230;

    // 0x1428e79d2: mov rax, r9
    rax = v7218;

    // 0x1428e79d8: mov rdi, rax
    rdi = v7232;

    // 0x1428e79db: add rdx, r10
    rdx = v7224;

    // 0x1428e79de: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6243;

    // 0x1428e79ea: add r11, rdx
    r11 = v7239;

    // 0x1428e79ed: add rdi, r13
    rdi = v7216;

    // 0x1428e7a0b: mov rax, r13
    rax = v7216;

    // 0x1428e7a11: mov r10, rax
    r10 = v7291;

    // 0x1428e7a14: add rdx, r15
    rdx = v7283;

    // 0x1428e7a1b: add r14, rdx
    r14 = v7298;

    // 0x1428e7a36: mov rax, r9
    rax = v7218;

    // 0x1428e7a3c: mov r9, rax
    r9 = v7328;

    // 0x1428e7a3f: add rdx, r15
    rdx = v7320;

    // 0x1428e7a46: add rbx, rdx
    rbx = v7335;

    // 0x1428e7a49: add r10, rax
    r10 = v7328;

    // 0x1428e7a4f: mov r15, qword ptr [rbp - 8]
    r15 = v4122;

    // 0x1428e7a5b: add rdi, r10
    rdi = v7377;

    // 0x1428e7a61: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2673;

    // 0x1428e7a6c: sub r9, r10
    r9 = v7333;

    // 0x1428e7a6f: sbb rbx, r14
    rbx = v7347;

    // 0x1428e7a72: mov r8, rbx
    r8 = v7418;

    // 0x1428e7a75: mov r12, qword ptr [rbp - 0x20]
    r12 = v4160;

    // 0x1428e7a81: add rdi, r12
    rdi = v7434;

    // 0x1428e7a9f: mov rax, r13
    rax = v7216;

    // 0x1428e7aa5: add rdx, r10
    rdx = v7456;

    // 0x1428e7aa8: mov r10, qword ptr [rbp - 0x10]
    r10 = v6243;

    // 0x1428e7ab0: add r10, rdx
    r10 = v7469;

    // 0x1428e7ab3: add rax, r9
    rax = v7410;

    // 0x1428e7ab9: sub rax, r12
    rax = v7491;

    // 0x1428e7abc: sbb r10, r8
    r10 = v7499;

    // 0x1428e7abf: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4180;

    // 0x1428e7acb: add rdi, rax
    rdi = v7529;

    // 0x1428e7ad1: mov rdx, rsi
    rdx = v7397;

    // 0x1428e7ad4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7089;

    // 0x1428e7adf: sub r9, r12
    r9 = v7410;

    // 0x1428e7ae2: sbb rbx, r8
    rbx = v7418;

    // 0x1428e7ae5: sub r9, rax
    r9 = v7564;

    // 0x1428e7ae8: sbb rbx, r10
    rbx = v7572;

    // 0x1428e7aeb: mov rax, qword ptr [rbp - 0x30]
    rax = v4417;

    // 0x1428e7af7: add r9, rdi
    r9 = v7533;

    // 0x1428e7afd: mov r12, rdx
    r12 = v7549;

    // 0x1428e7b26: mov r11, qword ptr [rbp - 0xa8]
    r11 = v5225;

    // 0x1428e7b3b: sub rax, rcx
    rax = v7673;

    // 0x1428e7b3e: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5322;

    // 0x1428e7b42: imul rax, rbx
    rax = v7675;

    // 0x1428e7b46: add rax, rcx
    rax = v7685;

    // 0x1428e7b49: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5296;

    // 0x1428e7b64: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5434;

    // 0x1428e7b6e: sub rdx, rcx
    rdx = v7723;

    // 0x1428e7b71: mov rsi, rdx
    rsi = v7731;

    // 0x1428e7b92: mov r8, qword ptr [rbp - 0x68]
    r8 = v3898;

    // 0x1428e7b9d: sub rsi, rcx
    rsi = v7766;

    // 0x1428e7ba0: mov r9, qword ptr [rbp - 0x90]
    r9 = v5650;

    // 0x1428e7ba7: sub rsi, rdx
    rsi = v7774;

    // 0x1428e7bbd: mov rsi, r9
    rsi = v7782;

    // 0x1428e7bc0: add rax, rcx
    rax = v7810;

    // 0x1428e7bc3: add rax, rdx
    rax = v7820;

    // 0x1428e7bd3: mov r9, qword ptr [rbp - 0x38]
    r9 = v4267;

    // 0x1428e7bdb: add rcx, rdi
    rcx = v7838;

    // 0x1428e7bf0: add rax, qword ptr [rbp - 0xa0]
    rax = t82;

    // 0x1428e7bff: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4799;

    // 0x1428e7c16: add rcx, rax
    rcx = v7897;

    // 0x1428e7c32: mov rax, r11
    rax = v7667;

    // 0x1428e7c39: mov r11, rcx
    r11 = v7936;

    // 0x1428e7c54: add rax, rcx
    rax = v7948;

    // 0x1428e7c57: imul rax, rbx
    rax = v7950;

    // 0x1428e7c6f: sub rcx, rdx
    rcx = v7962;

    // 0x1428e7c7f: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7994;

    // 0x1428e7c98: sub rcx, rdi
    rcx = v8006;

    // 0x1428e7cac: mov rcx, r11
    rcx = v7940;

    // 0x1428e7caf: add rcx, r10
    rcx = v7885;

    // 0x1428e7cb5: add rcx, rdx
    rcx = v8060;

    // 0x1428e7cbb: add rcx, rdi
    rcx = v8076;

    // 0x1428e7cbe: add rcx, r8
    rcx = v8084;

    // 0x1428e7cd9: pop rbp
    rbp = v2057;

    // 0x140402837: mov rsp, r12
    rsp = v7622;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5922;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6594;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6613;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6681;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6694;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6809;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6897;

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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7204;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v8150;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v8200;

    // 0x14001ac30: mov rdi, rcx
    rdi = v8144;

    // 0x14001ac3d: imul rdx, rax
    rdx = t83;

    // 0x14001ac41: mov r15, rdx
    r15 = v8417;

    // 0x14001ac44: shr r15, 0x20
    r15 = t84;

    // 0x14001ac48: mov rcx, rdx
    rcx = v8417;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t85;

    // 0x14001ac4f: shr r15, cl
    r15 = t86;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t87;

    // 0x14001ac5f: imul r15, rax
    r15 = t88;

    // 0x14001ac63: xor r15, rbx
    r15 = t89;

    // 0x14001ac70: imul rax, r15
    rax = t90;

    // 0x14001ac7e: xor r8, rax
    r8 = t91;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v8488;

    // 0x14027c200: mov rax, rcx
    rax = v8490;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t92;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t93;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t94;
    *(uint8_t*)0x7fff001fee4e = t95;
    *(uint8_t*)0x7fff001fee4d = t96;
    *(uint8_t*)0x7fff001fee4c = t97;
    *(uint8_t*)0x7fff001fee4b = t98;
    *(uint8_t*)0x7fff001fee4a = t99;
    *(uint8_t*)0x7fff001fee49 = t100;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t101;
    *(uint8_t*)0x7fff001fee76 = t102;
    *(uint8_t*)0x7fff001fee75 = t103;
    *(uint8_t*)0x7fff001fee74 = t104;
    *(uint8_t*)0x7fff001fee73 = t105;
    *(uint8_t*)0x7fff001fee72 = t106;
    *(uint8_t*)0x7fff001fee71 = t107;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t108;
    *(uint8_t*)0x7fff001fee96 = t109;
    *(uint8_t*)0x7fff001fee95 = t110;
    *(uint8_t*)0x7fff001fee94 = t111;
    *(uint8_t*)0x7fff001fee93 = t112;
    *(uint8_t*)0x7fff001fee92 = t113;
    *(uint8_t*)0x7fff001fee91 = t114;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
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
    *(uint8_t*)0x7fff001feecf = t115;
    *(uint8_t*)0x7fff001feece = t116;
    *(uint8_t*)0x7fff001feecd = t117;
    *(uint8_t*)0x7fff001feecc = t118;
    *(uint8_t*)0x7fff001feecb = t119;
    *(uint8_t*)0x7fff001feeca = t120;
    *(uint8_t*)0x7fff001feec9 = t121;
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
    *(uint8_t*)0x7fff001fee27 = t122;
    *(uint8_t*)0x7fff001fee26 = t123;
    *(uint8_t*)0x7fff001fee25 = t124;
    *(uint8_t*)0x7fff001fee24 = t125;
    *(uint8_t*)0x7fff001fee23 = t126;
    *(uint8_t*)0x7fff001fee22 = t127;
    *(uint8_t*)0x7fff001fee21 = t128;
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
    *(uint8_t*)0x7fff001fef2f = t129;
    *(uint8_t*)0x7fff001fef2e = t130;
    *(uint8_t*)0x7fff001fef2d = t131;
    *(uint8_t*)0x7fff001fef2c = t132;
    *(uint8_t*)0x7fff001fef2b = t133;
    *(uint8_t*)0x7fff001fef2a = t134;
    *(uint8_t*)0x7fff001fef29 = t135;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t136;
    *(uint8_t*)0x7fff001fef3e = t137;
    *(uint8_t*)0x7fff001fef3d = t138;
    *(uint8_t*)0x7fff001fef3c = t139;
    *(uint8_t*)0x7fff001fef3b = t140;
    *(uint8_t*)0x7fff001fef3a = t141;
    *(uint8_t*)0x7fff001fef39 = t142;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t143;
    *(uint8_t*)0x7fff001fef46 = t144;
    *(uint8_t*)0x7fff001fef45 = t145;
    *(uint8_t*)0x7fff001fef44 = t146;
    *(uint8_t*)0x7fff001fef43 = t147;
    *(uint8_t*)0x7fff001fef42 = t148;
    *(uint8_t*)0x7fff001fef41 = t149;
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
    *(uint8_t*)0x7fff001fef67 = t150;
    *(uint8_t*)0x7fff001fef66 = t151;
    *(uint8_t*)0x7fff001fef65 = t152;
    *(uint8_t*)0x7fff001fef64 = t153;
    *(uint8_t*)0x7fff001fef63 = t154;
    *(uint8_t*)0x7fff001fef62 = t155;
    *(uint8_t*)0x7fff001fef61 = t156;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t157;
    *(uint8_t*)0x7fff001fef96 = t158;
    *(uint8_t*)0x7fff001fef95 = t159;
    *(uint8_t*)0x7fff001fef94 = t160;
    *(uint8_t*)0x7fff001fef93 = t161;
    *(uint8_t*)0x7fff001fef92 = t162;
    *(uint8_t*)0x7fff001fef91 = t163;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t164;
    *(uint8_t*)0x7fff001fef9e = t165;
    *(uint8_t*)0x7fff001fef9d = t166;
    *(uint8_t*)0x7fff001fef9c = t167;
    *(uint8_t*)0x7fff001fef9b = t168;
    *(uint8_t*)0x7fff001fef9a = t169;
    *(uint8_t*)0x7fff001fef99 = t170;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t171;
    *(uint8_t*)0x7fff001fefb6 = t172;
    *(uint8_t*)0x7fff001fefb5 = t173;
    *(uint8_t*)0x7fff001fefb4 = t174;
    *(uint8_t*)0x7fff001fefb3 = t175;
    *(uint8_t*)0x7fff001fefb2 = t176;
    *(uint8_t*)0x7fff001fefb1 = t177;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403fe011: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020e09f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020e0b0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428e6ab2: push rbp
    *(uint8_t*)0x7fff001fee37 = t150;
    *(uint8_t*)0x7fff001fee36 = t151;
    *(uint8_t*)0x7fff001fee35 = t152;
    *(uint8_t*)0x7fff001fee34 = t153;
    *(uint8_t*)0x7fff001fee33 = t154;
    *(uint8_t*)0x7fff001fee32 = t155;
    *(uint8_t*)0x7fff001fee31 = t156;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428e6ac5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x1428e6ae5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x45924f9091dc4db3;

    // 0x1428e6aeb: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v2826;

    // 0x1428e6afe: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x45924f9091dc4db4;

    // 0x1428e6b38: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2858;

    // 0x1428e6b46: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x66eedfb1eafa791;

    // 0x1428e6b5d: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x66eedfb1eafa792;

    // 0x1428e6b9d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xebfd7b72f5f2110a;

    // 0x1428e6ba6: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3017;

    // 0x1428e6c1b: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3147;

    // 0x1428e6c2f: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3034;

    // 0x1428e6c5f: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3231;

    // 0x1428e6c6d: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3258;

    // 0x1428e6c77: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3085;

    // 0x1428e6c90: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3309;

    // 0x1428e6ce0: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3411;

    // 0x1428e6cea: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3429;

    // 0x1428e6d51: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v2990;

    // 0x1428e6d6e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x47ac2723c3488a64;

    // 0x1428e6d84: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3501;

    // 0x1428e6dad: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3546;

    // 0x1428e6dbe: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xc131d1719ca2ff64;

    // 0x1428e6e02: cmp r11, rax
    *(bytes<0>*)<sym> = 0x49b189c1c8a15756;

    // 0x1428e6e55: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1428e6e77: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3898;

    // 0x1428e6e95: cmp r12, rcx
    *(bytes<0>*)<sym> = t178;

    // 0x1428e6ead: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t179;
    *(uint8_t*)0x7fff001fed5e = t180;
    *(uint8_t*)0x7fff001fed5d = t181;
    *(uint8_t*)0x7fff001fed5c = t182;
    *(uint8_t*)0x7fff001fed5b = t183;
    *(uint8_t*)0x7fff001fed5a = t184;
    *(uint8_t*)0x7fff001fed59 = t185;
    *(uint64_t*)0x7fff001fed58 = v3765;

    // 0x1428e6ed9: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t186;
    *(uint8_t*)0x7fff001feda6 = t187;
    *(uint8_t*)0x7fff001feda5 = t188;
    *(uint8_t*)0x7fff001feda4 = t189;
    *(uint8_t*)0x7fff001feda3 = t190;
    *(uint8_t*)0x7fff001feda2 = t191;
    *(uint8_t*)0x7fff001feda1 = t192;
    *(uint64_t*)0x7fff001feda0 = v3934;

    // 0x1428e6eea: cmp rax, rcx
    *(bytes<0>*)<sym> = t193;

    // 0x1428e6f2c: cmp rsi, rax
    *(bytes<0>*)<sym> = t194;

    // 0x1428e6f48: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = 0x98;
    *(uint8_t*)0x7fff001fed66 = 0xe5;
    *(uint8_t*)0x7fff001fed65 = 0xbc;
    *(uint8_t*)0x7fff001fed64 = 0xc1;
    *(uint8_t*)0x7fff001fed63 = 0xb3;
    *(uint8_t*)0x7fff001fed62 = 0x26;
    *(uint8_t*)0x7fff001fed61 = 0xe6;
    *(uint64_t*)0x7fff001fed60 = v3563;

    // 0x1428e6f59: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4160;

    // 0x1428e6f64: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4180;

    // 0x1428e6f6e: movzx edx, bl
    *(bytes<0>*)<sym> = t195;
    *(bytes<0>*)<sym> = t196;

    // 0x1428e6f77: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4216;

    // 0x1428e6f86: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4245;

    // 0x1428e6f96: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4269;

    // 0x1428e6fb1: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4297;

    // 0x1428e6fcb: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4267;

    // 0x1428e6fd2: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v4122;

    // 0x1428e6fff: movzx eax, r8b
    *(bytes<0>*)<sym> = t197;
    *(bytes<0>*)<sym> = t198;

    // 0x1428e700a: or eax, r8d
    *(bytes<0>*)<sym> = t199;

    // 0x1428e7013: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4417;

    // 0x1428e701d: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4437;

    // 0x1428e7054: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4508;

    // 0x1428e7061: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t200;
    *(uint8_t*)0x7fff001fecee = t201;
    *(uint8_t*)0x7fff001feced = t202;
    *(uint8_t*)0x7fff001fecec = t203;
    *(uint8_t*)0x7fff001feceb = t204;
    *(uint8_t*)0x7fff001fecea = t205;
    *(uint8_t*)0x7fff001fece9 = t206;
    *(uint64_t*)0x7fff001fece8 = v4528;

    // 0x1428e7075: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4545;

    // 0x1428e7089: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4566;

    // 0x1428e7098: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4587;

    // 0x1428e70b2: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4618;

    // 0x1428e70cc: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4663;

    // 0x1428e714d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x26;
    *(uint8_t*)0x7fff001fedb6 = 0x9;
    *(uint8_t*)0x7fff001fedb5 = 0x81;
    *(uint8_t*)0x7fff001fedb4 = 0x73;
    *(uint8_t*)0x7fff001fedb3 = 0xe9;
    *(uint8_t*)0x7fff001fedb2 = 0x6a;
    *(uint8_t*)0x7fff001fedb1 = 0x5;
    *(uint64_t*)0x7fff001fedb0 = v4771;

    // 0x1428e7165: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v4799;

    // 0x1428e717c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x1;
    *(uint8_t*)0x7fff001fed09 = 0xab;
    *(uint64_t*)0x7fff001fed08 = v4822;

    // 0x1428e7262: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t207;
    *(uint8_t*)0x7fff001fed16 = t208;
    *(uint8_t*)0x7fff001fed15 = t209;
    *(uint8_t*)0x7fff001fed14 = t210;
    *(uint8_t*)0x7fff001fed13 = t211;
    *(uint8_t*)0x7fff001fed12 = t212;
    *(uint8_t*)0x7fff001fed11 = t213;
    *(uint64_t*)0x7fff001fed10 = v5079;

    // 0x1428e7271: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t214;
    *(uint8_t*)0x7fff001fed1e = t215;
    *(uint8_t*)0x7fff001fed1d = t216;
    *(uint8_t*)0x7fff001fed1c = t217;
    *(uint8_t*)0x7fff001fed1b = t218;
    *(uint8_t*)0x7fff001fed1a = t219;
    *(uint8_t*)0x7fff001fed19 = t220;
    *(uint64_t*)0x7fff001fed18 = v5094;

    // 0x1428e727b: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = 0x72;
    *(uint8_t*)0x7fff001fed7e = 0x5b;
    *(uint8_t*)0x7fff001fed7d = 0xe0;
    *(uint8_t*)0x7fff001fed7c = 0xad;
    *(uint8_t*)0x7fff001fed7b = 0x19;
    *(uint8_t*)0x7fff001fed7a = 0x3a;
    *(uint8_t*)0x7fff001fed79 = 0x59;
    *(uint64_t*)0x7fff001fed78 = v5109;

    // 0x1428e72d1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x8dca32657d12ad88;

    // 0x1428e72e1: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5225;

    // 0x1428e731f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x80;
    *(uint8_t*)0x7fff001fed86 = 0x67;
    *(uint8_t*)0x7fff001fed85 = 0xe6;
    *(uint8_t*)0x7fff001fed84 = 0x9;
    *(uint8_t*)0x7fff001fed83 = 0x48;
    *(uint8_t*)0x7fff001fed82 = 0x8d;
    *(uint8_t*)0x7fff001fed81 = 0x84;
    *(uint64_t*)0x7fff001fed80 = v5296;

    // 0x1428e7393: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x60;
    *(uint8_t*)0x7fff001fed9e = 0x9b;
    *(uint8_t*)0x7fff001fed9d = 0x26;
    *(uint8_t*)0x7fff001fed9c = 0x4c;
    *(uint8_t*)0x7fff001fed9b = 0xe6;
    *(uint8_t*)0x7fff001fed9a = 0x6b;
    *(uint8_t*)0x7fff001fed99 = 0xc8;
    *(uint64_t*)0x7fff001fed98 = v5434;

    // 0x1428e73a7: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v4293;

    // 0x1428e741d: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t221;
    *(uint8_t*)0x7fff001fed96 = t222;
    *(uint8_t*)0x7fff001fed95 = t223;
    *(uint8_t*)0x7fff001fed94 = t224;
    *(uint8_t*)0x7fff001fed93 = t225;
    *(uint8_t*)0x7fff001fed92 = t226;
    *(uint8_t*)0x7fff001fed91 = t227;
    *(uint64_t*)0x7fff001fed90 = v5586;

    // 0x1428e7447: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x4b;
    *(uint8_t*)0x7fff001feda6 = 0x97;
    *(uint8_t*)0x7fff001feda5 = 0xac;
    *(uint8_t*)0x7fff001feda4 = 0xfd;
    *(uint8_t*)0x7fff001feda3 = 0x50;
    *(uint8_t*)0x7fff001feda2 = 0xec;
    *(uint8_t*)0x7fff001feda1 = 0xd8;
    *(uint64_t*)0x7fff001feda0 = v5650;

    // 0x1428e746c: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x26;
    *(uint8_t*)0x7fff001fedee = 0xee;
    *(uint8_t*)0x7fff001feded = 0x1b;
    *(uint8_t*)0x7fff001fedec = 0x47;
    *(uint8_t*)0x7fff001fedeb = 0x95;
    *(uint8_t*)0x7fff001fedea = 0x20;
    *(uint8_t*)0x7fff001fede9 = 0x8;
    *(uint64_t*)0x7fff001fede8 = v5693;

    // 0x1428e74b4: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5322;

    // 0x1428e7603: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6165;

    // 0x1428e7612: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t228;
    *(uint8_t*)0x7fff001fed3e = t229;
    *(uint8_t*)0x7fff001fed3d = t230;
    *(uint8_t*)0x7fff001fed3c = t231;
    *(uint8_t*)0x7fff001fed3b = t232;
    *(uint8_t*)0x7fff001fed3a = t233;
    *(uint8_t*)0x7fff001fed39 = t234;
    *(uint64_t*)0x7fff001fed38 = v6178;

    // 0x1428e7621: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6191;

    // 0x1428e7630: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6204;

    // 0x1428e763f: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t235;
    *(uint8_t*)0x7fff001fedc6 = t236;
    *(uint8_t*)0x7fff001fedc5 = t237;
    *(uint8_t*)0x7fff001fedc4 = t238;
    *(uint8_t*)0x7fff001fedc3 = t239;
    *(uint8_t*)0x7fff001fedc2 = t240;
    *(uint8_t*)0x7fff001fedc1 = t241;
    *(uint64_t*)0x7fff001fedc0 = v6217;

    // 0x1428e764b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6230;

    // 0x1428e7657: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6243;

    // 0x1428e766d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6260;

    // 0x1428e76cf: mov qword ptr [rdx + rdi], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
    *(uint64_t*)0x7fff001ff008 = v6370;

    // 0x1428e76e3: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x26;
    *(uint8_t*)0x7fff001fee46 = 0xee;
    *(uint8_t*)0x7fff001fee45 = 0x1b;
    *(uint8_t*)0x7fff001fee44 = 0x47;
    *(uint8_t*)0x7fff001fee43 = 0x95;
    *(uint8_t*)0x7fff001fee42 = 0x20;
    *(uint8_t*)0x7fff001fee41 = 0x8;
    *(uint64_t*)0x7fff001fee40 = v6415;

    // 0x1428e76e7: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t242;
    *(uint8_t*)0x7fff001fee4e = t243;
    *(uint8_t*)0x7fff001fee4d = t244;
    *(uint8_t*)0x7fff001fee4c = t245;
    *(uint8_t*)0x7fff001fee4b = t246;
    *(uint8_t*)0x7fff001fee4a = t247;
    *(uint8_t*)0x7fff001fee49 = t248;
    *(uint64_t*)0x7fff001fee48 = v5922;

    // 0x1428e76fe: mov qword ptr [r12 + 0x10], r10
    *(uint64_t*)0x7fff001fee50 = v6449;

    // 0x1428e7703: mov qword ptr [r12 + 0x18], r11
    *(uint64_t*)0x7fff001fee58 = v6457;

    // 0x1428e777d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t249;
    *(uint8_t*)0x7fff001fee76 = t250;
    *(uint8_t*)0x7fff001fee75 = t251;
    *(uint8_t*)0x7fff001fee74 = t252;
    *(uint8_t*)0x7fff001fee73 = t253;
    *(uint8_t*)0x7fff001fee72 = t254;
    *(uint8_t*)0x7fff001fee71 = t255;
    *(uint64_t*)0x7fff001fee70 = v6594;

    // 0x1428e7789: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t256;
    *(uint8_t*)0x7fff001fee96 = t257;
    *(uint8_t*)0x7fff001fee95 = t258;
    *(uint8_t*)0x7fff001fee94 = t259;
    *(uint8_t*)0x7fff001fee93 = t260;
    *(uint8_t*)0x7fff001fee92 = t261;
    *(uint8_t*)0x7fff001fee91 = t262;
    *(uint64_t*)0x7fff001fee90 = v6613;

    // 0x1428e77b7: mov qword ptr [r12 + 0x60], rdx
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v6649;

    // 0x1428e77bc: mov qword ptr [r12 + 0x58], rax
    *(uint64_t*)0x7fff001fee98 = v6636;

    // 0x1428e77c8: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t263;
    *(uint8_t*)0x7fff001feece = t264;
    *(uint8_t*)0x7fff001feecd = t265;
    *(uint8_t*)0x7fff001feecc = t266;
    *(uint8_t*)0x7fff001feecb = t267;
    *(uint8_t*)0x7fff001feeca = t268;
    *(uint8_t*)0x7fff001feec9 = t269;
    *(uint64_t*)0x7fff001feec8 = v6681;

    // 0x1428e77d7: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t270;
    *(uint8_t*)0x7fff001fef2e = t271;
    *(uint8_t*)0x7fff001fef2d = t272;
    *(uint8_t*)0x7fff001fef2c = t273;
    *(uint8_t*)0x7fff001fef2b = t274;
    *(uint8_t*)0x7fff001fef2a = t275;
    *(uint8_t*)0x7fff001fef29 = t276;
    *(uint64_t*)0x7fff001fef28 = v6694;

    // 0x1428e7854: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6809;

    // 0x1428e7955: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v7089;

    // 0x1428e795c: mov qword ptr [r15 + 0xf8], r14
    *(uint8_t*)0x7fff001fef3f = t277;
    *(uint8_t*)0x7fff001fef3e = t278;
    *(uint8_t*)0x7fff001fef3d = t279;
    *(uint8_t*)0x7fff001fef3c = t280;
    *(uint8_t*)0x7fff001fef3b = t281;
    *(uint8_t*)0x7fff001fef3a = t282;
    *(uint8_t*)0x7fff001fef39 = t283;
    *(uint64_t*)0x7fff001fef38 = v6897;

    // 0x1428e7a65: mov qword ptr [rsi + 0x168], r8
    *(uint64_t*)0x7fff001fefa8 = v7108;

    // 0x1428e7ad8: mov qword ptr [rdx + 0x160], rsi
    *(uint64_t*)0x7fff001fefa0 = v7551;

    // 0x1428e7b00: mov qword ptr [rdx + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t284;
    *(uint8_t*)0x7fff001fefb6 = t285;
    *(uint8_t*)0x7fff001fefb5 = t286;
    *(uint8_t*)0x7fff001fefb4 = t287;
    *(uint8_t*)0x7fff001fefb3 = t288;
    *(uint8_t*)0x7fff001fefb2 = t289;
    *(uint8_t*)0x7fff001fefb1 = t290;
    *(uint64_t*)0x7fff001fefb0 = v7204;

    // 0x1428e7b07: mov qword ptr [rdx + 0x180], rbx
    *(uint64_t*)0x7fff001fefc0 = v7614;

    // 0x1428e7b0e: mov qword ptr [rdx + 0x178], r9
    *(uint64_t*)0x7fff001fefb8 = v7606;

    // 0x1428e7bde: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7852;

    // 0x1428e7c19: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7905;

    // 0x14040283a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x14040283f;

    // 0x140402847: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x14040284b;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t291;
    *(uint8_t*)0x7fff001feff6 = t292;
    *(uint8_t*)0x7fff001feff5 = t293;
    *(uint8_t*)0x7fff001feff4 = t294;
    *(uint8_t*)0x7fff001feff3 = t295;
    *(uint8_t*)0x7fff001feff2 = t296;
    *(uint8_t*)0x7fff001feff1 = t297;
    *(uint64_t*)0x7fff001feff0 = v8180;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t298;
    *(uint8_t*)0x7fff001fefee = t299;
    *(uint8_t*)0x7fff001fefed = t300;
    *(uint8_t*)0x7fff001fefec = t301;
    *(uint8_t*)0x7fff001fefeb = t302;
    *(uint8_t*)0x7fff001fefea = t303;
    *(uint8_t*)0x7fff001fefe9 = t304;
    *(uint64_t*)0x7fff001fefe8 = v8156;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t305;
    *(uint8_t*)0x7fff001fefe6 = t306;
    *(uint8_t*)0x7fff001fefe5 = t307;
    *(uint8_t*)0x7fff001fefe4 = t308;
    *(uint8_t*)0x7fff001fefe3 = t309;
    *(uint8_t*)0x7fff001fefe2 = t310;
    *(uint8_t*)0x7fff001fefe1 = t311;
    *(uint64_t*)0x7fff001fefe0 = v8178;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8154;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t312;
    *(uint8_t*)0x7fff001fefd6 = t313;
    *(uint8_t*)0x7fff001fefd5 = t314;
    *(uint8_t*)0x7fff001fefd4 = t315;
    *(uint8_t*)0x7fff001fefd3 = t316;
    *(uint8_t*)0x7fff001fefd2 = t317;
    *(uint8_t*)0x7fff001fefd1 = t318;
    *(uint64_t*)0x7fff001fefd0 = v8164;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t319;
    *(uint8_t*)0x7fff001fefce = t320;
    *(uint8_t*)0x7fff001fefcd = t321;
    *(uint8_t*)0x7fff001fefcc = t322;
    *(uint8_t*)0x7fff001fefcb = t323;
    *(uint8_t*)0x7fff001fefca = t324;
    *(uint8_t*)0x7fff001fefc9 = t325;
    *(uint64_t*)0x7fff001fefc8 = v8196;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t326;
    *(uint8_t*)0x7fff001fefc6 = t327;
    *(uint8_t*)0x7fff001fefc5 = t328;
    *(uint8_t*)0x7fff001fefc4 = t329;
    *(uint8_t*)0x7fff001fefc3 = t330;
    *(uint8_t*)0x7fff001fefc2 = t331;
    *(uint8_t*)0x7fff001fefc1 = t332;
    *(uint64_t*)0x7fff001fefc0 = v8194;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t333;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t334;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t335;
    *(uint8_t*)0x7fff001fee96 = t336;
    *(uint8_t*)0x7fff001fee95 = t337;
    *(uint8_t*)0x7fff001fee94 = t338;
    *(uint8_t*)0x7fff001fee93 = t339;
    *(uint8_t*)0x7fff001fee92 = t340;
    *(uint8_t*)0x7fff001fee91 = t341;
    *(uint64_t*)0x7fff001fee90 = v8413;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v8515;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t342;
    *(uint8_t*)0x7fff001fee7e = t343;
    *(uint8_t*)0x7fff001fee7d = t344;
    *(uint8_t*)0x7fff001fee7c = t345;
    *(uint8_t*)0x7fff001fee7b = t346;
    *(uint8_t*)0x7fff001fee7a = t347;
    *(uint8_t*)0x7fff001fee79 = t348;
    *(uint64_t*)0x7fff001fee78 = v8474;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8517;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v8490;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v8511;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t349;
    *(uint8_t*)0x7fff001fee26 = t350;
    *(uint8_t*)0x7fff001fee25 = t351;
    *(uint8_t*)0x7fff001fee24 = t352;
    *(uint8_t*)0x7fff001fee23 = t353;
    *(uint8_t*)0x7fff001fee22 = t354;
    *(uint8_t*)0x7fff001fee21 = t355;
    *(uint64_t*)0x7fff001fee20 = v8411;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
