# Devirtualized pseudocode — chain bdll_1803bd078

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bd078` |
| seed | `0x9033b5c168dc25f4` |
| insns_emulated | `4000` |
| expected_insns | `1054` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dd8fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1039 |
| raw mem_writes | 6876 |
| stmts after lifting | 7915 |
| constant-only writes before fold | 7100 |
| constant-only writes after fold  | 7100 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 6457 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dd900
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4826)
    t2 = zext<?>(v4831)
    t3 = (v4839 >> 0x1c)
    t4 = concat(0x0, ((v4857 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v4865)
    t6 = (v4868 << 0x1c)
    t7 = (v4832 | v4870)
    t8 = (v4884 >> 0x38)
    t9 = concat(extract<63:8>(v4866), ((v4898 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v4857 == 1) ? 0x1 : 0x0) & ((v4898 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v4857 == 1) ? 0x1 : 0x0) & ((v4898 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4886)))
   t12 = zext<?>(v4918)
   t13 = (v4919 << 0x38)
   t14 = (v4877 & v4928)
   t15 = (v4930 | v4921)
   t16 = concat(extract<63:8>(v4921), 0x1)
   t17 = (v4955 - v4937)
   t18 = zext<?>(v4971)
   t19 = zext<?>(v4974)
   t20 = concat(0x0, ((v4991 == 1) ? 0x1 : 0x0))
   t21 = zext<?>(v4999)
   t22 = (v5002 << 0x1c)
   t23 = (v4975 | v5004)
   t24 = concat(extract<63:8>(v5000), ((v5023 == 1) ? 0x1 : 0x0))
   t25 = concat(0x0, (((v4991 == 1) ? 0x1 : 0x0) & ((v5023 == 1) ? 0x1 : 0x0)))
   t26 = concat(0x0, ((((v4991 == 1) ? 0x1 : 0x0) & ((v5023 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4886)))
   t27 = zext<?>(v5043)
   t28 = (v5044 << 0x38)
   t29 = (v5011 & v4928)
   t30 = (v5053 | v5046)
   t31 = zext<?>(v5067)
   t32 = (v5070 - v5060)
   t33 = zext<?>(v5084)
   t34 = concat(0x0, ((v5101 == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v5109)
   t36 = (v5118 << 0x1c)
   t37 = (v5085 | v5120)
   t38 = concat(extract<63:8>(v5110), ((v5139 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, (((v5101 == 1) ? 0x1 : 0x0) & ((v5139 == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, ((((v5101 == 1) ? 0x1 : 0x0) & ((v5139 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4886)))
   t41 = zext<?>(v5159)
   t42 = (v5160 << 0x38)
   t43 = (v5127 & v4928)
   t44 = (v5169 | v5162)
   t45 = (v4953 - v5176)
   t46 = (v6047 ^ v6043)
   t47 = (v6049 * v6043)
   t48 = (v6060 >> 0x3c)
   t49 = (v6069 >> 0x20)
   t50 = (v6071 >> (zext<64>(extract<7:0>(v6062)) & 0x3f))
   t51 = (v6078 ^ v6056)
   t52 = (v6095 * v6043)
   t53 = (v6108 ^ v6106)
   t54 = (v6110 * v6106)
   t55 = (v6121 >> 0x3c)
   t56 = (v6130 >> 0x20)
   t57 = (v6132 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
   t58 = (v6139 ^ v6117)
   t59 = (v6146 * v6106)
   t60 = (v6102 ^ v6153)
   t61 = (v6166 ^ v6164)
   t62 = (v6168 * v6164)
   t63 = (v6179 >> 0x3c)
   t64 = (v6188 >> 0x20)
   t65 = (v6190 >> (zext<64>(extract<7:0>(v6181)) & 0x3f))
   t66 = (v6204 ^ v6157)
   t67 = (v6197 ^ v6175)
   t68 = (v6213 * v6164)
   t69 = (v6220 ^ v6153)
   t70 = (v6231 ^ v6224)
   t71 = (v6233 | v6206)
   t72 = (v6249 ^ v6247)
   t73 = (v6251 * v6247)
   t74 = (v6262 >> 0x3c)
   t75 = (v6271 >> 0x20)
   t76 = (v6273 >> (zext<64>(extract<7:0>(v6264)) & 0x3f))
   t77 = (v6280 ^ v6258)
   t78 = (v6287 * v6247)
   t79 = (v6294 ^ v6153)
   t80 = (v6305 ^ v6298)
   t81 = (v6307 | v6240)
   t82 = concat(0x0, ((v6330 == 1) ? 0x1 : 0x0))
   t83 = (v6336 ^ v6334)
   t84 = (v6338 * v6334)
   t85 = (v6349 >> 0x3c)
   t86 = (v6358 >> 0x20)
   t87 = (v6360 >> (zext<64>(extract<7:0>(v6351)) & 0x3f))
   t88 = (v6367 ^ v6345)
   t89 = (v6392 * v6334)
   t90 = (v6399 ^ v6153)
   t91 = (v6428 + v6420)
   t92 = -(v6717)
   t93 = (v6937 & v6939)
   t94 = (v6941 + v6941)
   t95 = (v6956 + v6939)
   t96 = (v6958 - v6948)
   t97 = (v6991 & v6993)
   t98 = (v6966 & v6993)
   t99 = (v7009 >> 0x24)
  t100 = (v6939 >> 0x23)
  t101 = zext<?>(v7025)
  t102 = zext<?>(v7041)
  t103 = (v6968 & v6993)
  t104 = zext<?>(v7065)
  t105 = zext<?>(v7074)
  t106 = (v7075 << 0x24)
  t107 = (v7090 + v7083)
  t108 = (v7207 - v7200)
  t109 = (v7209 + v7217)
  t110 = (v7302 + v7209)
  t111 = -(v7467)
  t112 = -(v7541)
  t113 = (v7936 + v6403)
  t114 = (v7938 + v7928)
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
  t199 = extract<63:56>(v2988)
  t200 = extract<55:48>(v2988)
  t201 = extract<47:40>(v2988)
  t202 = extract<39:32>(v2988)
  t203 = extract<31:24>(v2988)
  t204 = extract<23:16>(v2988)
  t205 = extract<15:8>(v2988)
  t206 = extract<63:56>(v3001)
  t207 = extract<55:48>(v3001)
  t208 = extract<47:40>(v3001)
  t209 = extract<39:32>(v3001)
  t210 = extract<31:24>(v3001)
  t211 = extract<23:16>(v3001)
  t212 = extract<15:8>(v3001)
  t213 = extract<63:56>(v3027)
  t214 = extract<55:48>(v3027)
  t215 = extract<47:40>(v3027)
  t216 = extract<39:32>(v3027)
  t217 = extract<31:24>(v3027)
  t218 = extract<23:16>(v3027)
  t219 = extract<15:8>(v3027)
  t220 = extract<63:56>(v3040)
  t221 = extract<55:48>(v3040)
  t222 = extract<47:40>(v3040)
  t223 = extract<39:32>(v3040)
  t224 = extract<31:24>(v3040)
  t225 = extract<23:16>(v3040)
  t226 = extract<15:8>(v3040)
  t227 = extract<63:56>(v3053)
  t228 = extract<55:48>(v3053)
  t229 = extract<47:40>(v3053)
  t230 = extract<39:32>(v3053)
  t231 = extract<31:24>(v3053)
  t232 = extract<23:16>(v3053)
  t233 = extract<15:8>(v3053)
  t234 = extract<63:56>(v3079)
  t235 = extract<55:48>(v3079)
  t236 = extract<47:40>(v3079)
  t237 = extract<39:32>(v3079)
  t238 = extract<31:24>(v3079)
  t239 = extract<23:16>(v3079)
  t240 = extract<15:8>(v3079)
  t241 = extract<63:56>(v3092)
  t242 = extract<55:48>(v3092)
  t243 = extract<47:40>(v3092)
  t244 = extract<39:32>(v3092)
  t245 = extract<31:24>(v3092)
  t246 = extract<23:16>(v3092)
  t247 = extract<15:8>(v3092)
  t248 = extract<63:56>(v3118)
  t249 = extract<55:48>(v3118)
  t250 = extract<47:40>(v3118)
  t251 = extract<39:32>(v3118)
  t252 = extract<31:24>(v3118)
  t253 = extract<23:16>(v3118)
  t254 = extract<15:8>(v3118)
  t255 = extract<31:0>((0x30 + v4824))
  t256 = (v4826 & 0xfffffff)
  t257 = (v4831 - 0x30)
  t258 = extract<31:0>((v4863 + v4841))
  t259 = (v4865 & 0xfffffff)
  t260 = ((((v4857 == 1) ? 0x1 : 0x0) & ((v4898 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4886))
  t261 = zext<?>(v4917)
  t262 = extract<31:0>((0x38 + v4824))
  t263 = (v4971 & 0xfffffff)
  t264 = (v4974 - 0x38)
  t265 = extract<31:0>((v4997 + v4841))
  t266 = (v4999 & 0xfffffff)
  t267 = ((((v4991 == 1) ? 0x1 : 0x0) & ((v5023 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4886))
  t268 = zext<?>(v5042)
  t269 = extract<31:0>((0x40 + v4824))
  t270 = (v5067 & 0xfffffff)
  t271 = (v5084 - 0x40)
  t272 = (extract<31:0>(v4841) + extract<31:0>(v5107))
  t273 = (v5109 & 0xfffffff)
  t274 = ((((v5101 == 1) ? 0x1 : 0x0) & ((v5139 == 1) ? 0x1 : 0x0)) + extract<7:0>(v4886))
  t275 = zext<?>(v5158)
  t276 = extract<63:56>(v5466)
  t277 = extract<55:48>(v5466)
  t278 = extract<47:40>(v5466)
  t279 = extract<39:32>(v5466)
  t280 = extract<31:24>(v5466)
  t281 = extract<23:16>(v5466)
  t282 = extract<15:8>(v5466)
  t283 = extract<63:56>(v5521)
  t284 = extract<55:48>(v5521)
  t285 = extract<47:40>(v5521)
  t286 = extract<39:32>(v5521)
  t287 = extract<31:24>(v5521)
  t288 = extract<23:16>(v5521)
  t289 = extract<15:8>(v5521)
  t290 = (extract<31:0>(v7018) & 0x8a58f1d)
  t291 = (v7002 - v6995)
  t292 = (extract<31:0>(v7011) + zext<?>(v7035))
  t293 = (v7002 - v7050)
  t294 = (v7041 - (v7025 + zext<?>(v7059)))
  t295 = (v7065 + 0x452c78e)
  t296 = extract<63:56>(v6881)
  t297 = extract<55:48>(v6881)
  t298 = extract<47:40>(v6881)
  t299 = extract<39:32>(v6881)
  t300 = extract<31:24>(v6881)
  t301 = extract<23:16>(v6881)
  t302 = extract<15:8>(v6881)
  t303 = extract<63:56>(v7539)
  t304 = extract<55:48>(v7539)
  t305 = extract<47:40>(v7539)
  t306 = extract<39:32>(v7539)
  t307 = extract<31:24>(v7539)
  t308 = extract<23:16>(v7539)
  t309 = extract<15:8>(v7539)
  t310 = extract<63:56>(v7566)
  t311 = extract<55:48>(v7566)
  t312 = extract<47:40>(v7566)
  t313 = extract<39:32>(v7566)
  t314 = extract<31:24>(v7566)
  t315 = extract<23:16>(v7566)
  t316 = extract<15:8>(v7566)
  t317 = extract<63:56>(v8256)
  t318 = extract<55:48>(v8256)
  t319 = extract<47:40>(v8256)
  t320 = extract<39:32>(v8256)
  t321 = extract<31:24>(v8256)
  t322 = extract<23:16>(v8256)
  t323 = extract<15:8>(v8256)
  t324 = extract<63:56>(v8260)
  t325 = extract<55:48>(v8260)
  t326 = extract<47:40>(v8260)
  t327 = extract<39:32>(v8260)
  t328 = extract<31:24>(v8260)
  t329 = extract<23:16>(v8260)
  t330 = extract<15:8>(v8260)
  t331 = extract<63:56>(v8276)
  t332 = extract<55:48>(v8276)
  t333 = extract<47:40>(v8276)
  t334 = extract<39:32>(v8276)
  t335 = extract<31:24>(v8276)
  t336 = extract<23:16>(v8276)
  t337 = extract<15:8>(v8276)
  t338 = extract<63:56>(v8234)
  t339 = extract<55:48>(v8234)
  t340 = extract<47:40>(v8234)
  t341 = extract<39:32>(v8234)
  t342 = extract<31:24>(v8234)
  t343 = extract<23:16>(v8234)
  t344 = extract<15:8>(v8234)
  t345 = extract<63:56>(v8268)
  t346 = extract<55:48>(v8268)
  t347 = extract<47:40>(v8268)
  t348 = extract<39:32>(v8268)
  t349 = extract<31:24>(v8268)
  t350 = extract<23:16>(v8268)
  t351 = extract<15:8>(v8268)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180ed04ec: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f97566: mov rbp, rsp
    rbp = v2770;

    // 0x180f97570: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x180f97578: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180f975a3: mov r10, rcx
    r10 = v2827;

    // 0x180f975ad: mov rsi, rdx
    rsi = v2792;

    // 0x180f97620: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x180f97638: mov rdx, r10
    rdx = v2829;

    // 0x180f9763b: mov r8, qword ptr [r12 + 8]
    r8 = v2059;

    // 0x180f97647: mov r8, qword ptr [r12 + 0x38]
    r8 = v2050;

    // 0x180f97653: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180f9765f: mov r8, qword ptr [r12 + 0x78]
    r8 = v2048;

    // 0x180f9766b: mov r8, qword ptr [r12 + 0x80]
    r8 = v2049;

    // 0x180f9767a: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x180f97698: mov r8, qword ptr [r12 + 0x120]
    r8 = v2058;

    // 0x180f976a7: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180f976b3: mov r8, qword ptr [r12 + 0x170]
    r8 = v2411;

    // 0x180f976c2: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180f976dc: mov r10, rax
    r10 = v3131;

    // 0x180f976df: xor r10, r8
    r10 = v3133;

    // 0x180f976e6: mov rcx, r10
    rcx = v3144;

    // 0x180f976ed: mov rbx, r10
    rbx = v3144;

    // 0x180f97701: mov r14, rax
    r14 = v3131;

    // 0x180f97704: xor r14, r11
    r14 = v3173;

    // 0x180f9770b: mov rcx, r14
    rcx = v3184;

    // 0x180f97712: mov r15, r14
    r15 = v3184;

    // 0x180f97744: mov r11, rax
    r11 = v3131;

    // 0x180f97747: xor r11, r10
    r11 = v3251;

    // 0x180f9774e: mov rcx, r11
    rcx = v3262;

    // 0x180f97755: mov r14, r11
    r14 = v3262;

    // 0x180f97780: mov r14, rax
    r14 = v3131;

    // 0x180f97783: xor r14, r11
    r14 = v3318;

    // 0x180f9778a: mov rcx, r14
    rcx = v3329;

    // 0x180f97791: mov r15, r14
    r15 = v3329;

    // 0x180f977b9: mov r15, qword ptr [rbp - 0x10]
    r15 = v2900;

    // 0x180f977c7: mov rcx, rax
    rcx = v3131;

    // 0x180f977ce: mov r14, rcx
    r14 = v3420;

    // 0x180f977e6: mov rcx, rax
    rcx = v3131;

    // 0x180f977f0: mov rcx, rax
    rcx = v3131;

    // 0x180f977ff: sub r8, rax
    r8 = v3490;

    // 0x180f97802: mov r12, rax
    r12 = v3131;

    // 0x180f97821: mov r8, rax
    r8 = v3131;

    // 0x180f97856: imul rdi, rsi
    rdi = v2959;

    // 0x180f9789d: mov rsi, rdx
    rsi = v3678;

    // 0x180f978db: mov rax, r14
    rax = v3765;

    // 0x180f978eb: add rcx, r14
    rcx = v3814;

    // 0x180f97907: mov rsi, r12
    rsi = v3500;

    // 0x180f97916: mov rax, rbx
    rax = v3894;

    // 0x180f9791d: mov r10, rax
    r10 = v3903;

    // 0x180f97920: sub r10, rbx
    r10 = v3910;

    // 0x180f97923: sub r10, rbx
    r10 = v3912;

    // 0x180f97926: mov r12, qword ptr [rbp - 0x28]
    r12 = v3455;

    // 0x180f9793b: mov rcx, rdx
    rcx = v3939;

    // 0x180f9793e: sub rcx, r12
    rcx = v3946;

    // 0x180f97941: sub rcx, r12
    rcx = v3948;

    // 0x180f97948: sub rax, rbx
    rax = v3903;

    // 0x180f9794b: mov rsi, rax
    rsi = v3981;

    // 0x180f97952: mov r8, rcx
    r8 = v3956;

    // 0x180f97959: add r8, r10
    r8 = v3920;

    // 0x180f9797e: sub rdx, r12
    rdx = v3939;

    // 0x180f97981: mov r9, qword ptr [rbp - 0x70]
    r9 = v3420;

    // 0x180f97990: mov rsi, rdx
    rsi = v4050;

    // 0x180f97997: add rdx, rax
    rdx = v3981;

    // 0x180f979ae: add rdx, r11
    rdx = v4098;

    // 0x180f979b1: add rdx, rcx
    rdx = v4067;

    // 0x180f979b4: add rax, rsi
    rax = v4076;

    // 0x180f979b7: add rax, rdx
    rax = v4127;

    // 0x180f979ba: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3500;

    // 0x180f979c8: sub rax, rcx
    rax = v4143;

    // 0x180f979cb: mov rsi, rcx
    rsi = v4160;

    // 0x180f979d2: sub rax, rcx
    rax = v4167;

    // 0x180f979e3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3455;

    // 0x180f97a55: or rax, r13
    rax = v4036;

    // 0x180f97a70: mov r8, rax
    r8 = v4411;

    // 0x180f97a73: xor r8, rsi
    r8 = v4443;

    // 0x180f97a7a: mov rcx, r8
    rcx = v4454;

    // 0x180f97a81: mov rdi, r8
    rdi = v4454;

    // 0x180f97a9f: mov r8, rax
    r8 = v4411;

    // 0x180f97aa2: xor r8, rsi
    r8 = v4501;

    // 0x180f97aa9: mov rcx, r8
    rcx = v4512;

    // 0x180f97ab0: mov rdx, r8
    rdx = v4512;

    // 0x180f97adb: mov r8, rax
    r8 = v4411;

    // 0x180f97ade: xor r8, rdi
    r8 = v4568;

    // 0x180f97ae5: mov rcx, r8
    rcx = v4579;

    // 0x180f97aec: mov r9, r8
    r9 = v4579;

    // 0x180f97b17: xor rax, r8
    rax = v4635;

    // 0x180f97b1e: mov rcx, rax
    rcx = v4644;

    // 0x180f97b25: mov r9, rax
    r9 = v4644;

    // 0x180f97b69: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3790;

    // 0x180f97b6d: sub r15, rcx
    r15 = v3780;

    // 0x180f97b77: add rcx, qword ptr [rbp - 0x30]
    rcx = v3731;

    // 0x180f97b7b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2986;

    // 0x180f97b83: add rcx, r15
    rcx = v4787;

    // 0x180f97b98: mov r12, qword ptr [rbp - 0x38]
    r12 = v3118;

    // 0x180f97b9c: lea r15d, [r12 + 0x30]
    r15 = t1;

    // 0x180f97ba6: and r15d, ebx
    r15 = t2;

    // 0x180f97ba9: mov rax, r12
    rax = v4824;

    // 0x180f97bac: shr rax, 0x1c
    rax = t3;

    // 0x180f97bb6: setb dl
    rdx = t4;

    // 0x180f97bb9: lea esi, [rdx + rax]
    rsi = t5;

    // 0x180f97bbc: mov rcx, rsi
    rcx = v4866;

    // 0x180f97bbf: shl rcx, 0x1c
    rcx = t6;

    // 0x180f97bc3: or r15, rcx
    r15 = t7;

    // 0x180f97bc6: mov rcx, r12
    rcx = v4824;

    // 0x180f97bc9: shr rcx, 0x38
    rcx = t8;

    // 0x180f97bd3: sete sil
    rsi = t9;

    // 0x180f97bd7: and dl, sil
    rdx = t10;

    // 0x180f97bda: add dl, cl
    rdx = t11;

    // 0x180f97bdc: movzx edx, dl
    rdx = t12;

    // 0x180f97bdf: shl rdx, 0x38
    rdx = t13;

    // 0x180f97bed: and r15, r14
    r15 = t14;

    // 0x180f97bf0: or r15, rdx
    r15 = t15;

    // 0x180f97bf3: mov dl, byte ptr [rbp - 0x68]
    rdx = t16;

    // 0x180f97bf6: or dl, dil
    rdx = t16;

    // 0x180f97c00: mov r9, r8
    r9 = v4953;

    // 0x180f97c03: sub r9, r15
    r9 = t17;

    // 0x180f97c0a: imul r9, r13
    r9 = v4957;

    // 0x180f97c0e: lea edi, [r12 + 0x38]
    rdi = t18;

    // 0x180f97c13: and edi, ebx
    rdi = t19;

    // 0x180f97c1a: setb dl
    rdx = t20;

    // 0x180f97c1d: lea esi, [rdx + rax]
    rsi = t21;

    // 0x180f97c20: mov r10, rsi
    r10 = v5000;

    // 0x180f97c23: shl r10, 0x1c
    r10 = t22;

    // 0x180f97c27: or rdi, r10
    rdi = t23;

    // 0x180f97c30: sete sil
    rsi = t24;

    // 0x180f97c34: and dl, sil
    rdx = t25;

    // 0x180f97c37: add dl, cl
    rdx = t26;

    // 0x180f97c39: movzx edx, dl
    rdx = t27;

    // 0x180f97c3c: shl rdx, 0x38
    rdx = t28;

    // 0x180f97c40: and rdi, r14
    rdi = t29;

    // 0x180f97c43: or rdi, rdx
    rdi = t30;

    // 0x180f97c46: lea esi, [r12 + 0x40]
    rsi = t31;

    // 0x180f97c4b: mov r10, r8
    r10 = v4953;

    // 0x180f97c4e: sub r10, rdi
    r10 = t32;

    // 0x180f97c51: imul r10, r13
    r10 = v5072;

    // 0x180f97c55: and esi, ebx
    rsi = t33;

    // 0x180f97c5c: setb dl
    rdx = t34;

    // 0x180f97c5f: add eax, edx
    rax = t35;

    // 0x180f97c61: mov r11, rax
    r11 = v5110;

    // 0x180f97c64: shl r11, 0x1c
    r11 = t36;

    // 0x180f97c68: or rsi, r11
    rsi = t37;

    // 0x180f97c70: sete al
    rax = t38;

    // 0x180f97c73: and dl, al
    rdx = t39;

    // 0x180f97c75: add dl, cl
    rdx = t40;

    // 0x180f97c77: movzx eax, dl
    rax = t41;

    // 0x180f97c7a: shl rax, 0x38
    rax = t42;

    // 0x180f97c7e: and rsi, r14
    rsi = t43;

    // 0x180f97c81: or rsi, rax
    rsi = t44;

    // 0x180f97c84: sub r8, rsi
    r8 = t45;

    // 0x180f97c87: imul r8, r13
    r8 = v5183;

    // 0x180f97c95: mov r11, qword ptr [rbp - 0x30]
    r11 = v4811;

    // 0x180f97c99: mov rdx, r11
    rdx = v5197;

    // 0x180f97c9c: xor rdx, rax
    rdx = v5195;

    // 0x180f97ca3: mov rcx, rdx
    rcx = v5208;

    // 0x180f97caa: mov r13, rdx
    r13 = v5208;

    // 0x180f97cc1: mov r14, r11
    r14 = v5197;

    // 0x180f97cc4: mov rbx, r11
    rbx = v5197;

    // 0x180f97cc7: xor r14, rdx
    r14 = v5244;

    // 0x180f97cce: mov rcx, r14
    rcx = v5257;

    // 0x180f97cd5: mov r11, r14
    r11 = v5257;

    // 0x180f97cf7: mov r14, rbx
    r14 = v5248;

    // 0x180f97cfa: xor r14, rax
    r14 = v5308;

    // 0x180f97d01: mov rcx, r14
    rcx = v5319;

    // 0x180f97d08: mov r12, r14
    r12 = v5319;

    // 0x180f97d40: mov r14, rbx
    r14 = v5248;

    // 0x180f97d43: xor r14, rax
    r14 = v5385;

    // 0x180f97d4a: mov rcx, r14
    rcx = v5396;

    // 0x180f97d51: mov r12, r14
    r12 = v5396;

    // 0x180f97d77: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3027;

    // 0x180f97d8f: mov r11, rbx
    r11 = v5248;

    // 0x180f97d92: xor r11, r9
    r11 = v5481;

    // 0x180f97d99: mov rcx, r11
    rcx = v5492;

    // 0x180f97da0: mov r14, r11
    r14 = v5492;

    // 0x180f97daa: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3092;

    // 0x180f97dcf: mov r14, rdi
    r14 = v5569;

    // 0x180f97ddc: mov r11, qword ptr [rbp - 0x90]
    r11 = v3066;

    // 0x180f97de3: mov r10, r11
    r10 = v5575;

    // 0x180f97ded: mov rcx, r10
    rcx = v5586;

    // 0x180f97df4: mov rdi, r10
    rdi = v5586;

    // 0x180f97e1b: mov r9, r11
    r9 = v5575;

    // 0x180f97e25: mov rcx, r9
    rcx = v5674;

    // 0x180f97e2c: mov rsi, r9
    rsi = v5674;

    // 0x180f97e4a: mov r9, r11
    r9 = v5575;

    // 0x180f97e54: mov rcx, r9
    rcx = v5732;

    // 0x180f97e5b: mov r10, r9
    r10 = v5732;

    // 0x180f97e8d: mov r10, qword ptr [rbp - 0x20]
    r10 = v3716;

    // 0x180f97e94: mov r8, qword ptr [rbp - 0x88]
    r8 = v2794;

    // 0x180f97ea8: sub r9, rdx
    r9 = v5814;

    // 0x180f97ec7: mov r12, r11
    r12 = v5575;

    // 0x180f97ed1: mov rcx, r11
    rcx = v5861;

    // 0x180f97ed8: mov r14, r11
    r14 = v5861;

    // 0x180f97f0c: mov r14, r12
    r14 = v5852;

    // 0x180f97f16: mov rcx, r14
    rcx = v5945;

    // 0x180f97f1d: mov r10, r14
    r10 = v5945;

    // 0x180f97f2c: mov r12, rdi
    r12 = v5976;

    // 0x180f97f41: add r9, rdx
    r9 = v5797;

    // 0x180f97f44: mov rsi, r10
    rsi = v6007;

    // 0x180f97f47: sub rsi, r9
    rsi = v6033;

    // 0x180f97f54: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2988;

    // 0x180f97f5b: mov r14, rdi
    r14 = v6045;

    // 0x180f97f5e: xor r14, r11
    r14 = t46;

    // 0x180f97f61: imul r14, r11
    r14 = t47;

    // 0x180f97f65: mov rcx, r14
    rcx = v6056;

    // 0x180f97f68: shr rcx, 0x3c
    rcx = t48;

    // 0x180f97f6c: mov rdx, r14
    rdx = v6056;

    // 0x180f97f6f: shr rdx, 0x20
    rdx = t49;

    // 0x180f97f73: shr rdx, cl
    rdx = t50;

    // 0x180f97f83: xor rdx, r14
    rdx = t51;

    // 0x180f97f86: imul rdx, r11
    rdx = t52;

    // 0x180f97f94: mov r11, rdi
    r11 = v6045;

    // 0x180f97f97: xor r11, rsi
    r11 = t53;

    // 0x180f97f9a: imul r11, rsi
    r11 = t54;

    // 0x180f97f9e: mov rcx, r11
    rcx = v6117;

    // 0x180f97fa1: shr rcx, 0x3c
    rcx = t55;

    // 0x180f97fa5: mov r13, r11
    r13 = v6117;

    // 0x180f97fa8: shr r13, 0x20
    r13 = t56;

    // 0x180f97fac: shr r13, cl
    r13 = t57;

    // 0x180f97faf: xor r13, r11
    r13 = t58;

    // 0x180f97fb2: imul r13, rsi
    r13 = t59;

    // 0x180f97fb6: xor rdx, r13
    rdx = t60;

    // 0x180f97fc3: mov r11, rdi
    r11 = v6045;

    // 0x180f97fc6: xor r11, rsi
    r11 = t61;

    // 0x180f97fc9: imul r11, rsi
    r11 = t62;

    // 0x180f97fcd: mov rcx, r11
    rcx = v6175;

    // 0x180f97fd0: shr rcx, 0x3c
    rcx = t63;

    // 0x180f97fd4: mov r14, r11
    r14 = v6175;

    // 0x180f97fd7: shr r14, 0x20
    r14 = t64;

    // 0x180f97fdb: shr r14, cl
    r14 = t65;

    // 0x180f97fe8: xor rcx, rdx
    rcx = t66;

    // 0x180f97feb: xor r14, r11
    r14 = t67;

    // 0x180f97fee: imul r14, rsi
    r14 = t68;

    // 0x180f97ff2: xor r14, r13
    r14 = t69;

    // 0x180f97fff: xor rdx, r14
    rdx = t70;

    // 0x180f98002: or rdx, rcx
    rdx = t71;

    // 0x180f9800f: mov r11, rdi
    r11 = v6045;

    // 0x180f98012: xor r11, rsi
    r11 = t72;

    // 0x180f98015: imul r11, rsi
    r11 = t73;

    // 0x180f98019: mov rcx, r11
    rcx = v6258;

    // 0x180f9801c: shr rcx, 0x3c
    rcx = t74;

    // 0x180f98020: mov r14, r11
    r14 = v6258;

    // 0x180f98023: shr r14, 0x20
    r14 = t75;

    // 0x180f98027: shr r14, cl
    r14 = t76;

    // 0x180f9802a: xor r14, r11
    r14 = t77;

    // 0x180f9802d: imul r14, rsi
    r14 = t78;

    // 0x180f98031: xor r14, r13
    r14 = t79;

    // 0x180f9803e: xor rcx, r14
    rcx = t80;

    // 0x180f98047: or rcx, rdx
    rcx = t81;

    // 0x180f9804a: sete sil
    rsi = t82;

    // 0x180f98058: mov r11, rdi
    r11 = v6045;

    // 0x180f9805b: xor r11, rdx
    r11 = t83;

    // 0x180f9805e: imul r11, rdx
    r11 = t84;

    // 0x180f98062: mov rcx, r11
    rcx = v6345;

    // 0x180f98065: shr rcx, 0x3c
    rcx = t85;

    // 0x180f98069: mov r12, r11
    r12 = v6345;

    // 0x180f9806c: shr r12, 0x20
    r12 = t86;

    // 0x180f98070: shr r12, cl
    r12 = t87;

    // 0x180f9807a: xor r12, r11
    r12 = t88;

    // 0x180f9807d: imul r12, rdx
    r12 = t89;

    // 0x180f98081: xor r12, r13
    r12 = t90;

    // 0x180f98084: add rax, r9
    rax = v6025;

    // 0x180f98087: mov rdx, r12
    rdx = v6403;

    // 0x180f9808a: sub rdx, rax
    rdx = v6418;

    // 0x180f98097: add rcx, rdx
    rcx = t91;

    // 0x180f9809e: add rcx, rax
    rcx = v6410;

    // 0x180f980a4: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2986;

    // 0x180f980aa: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3636;

    // 0x180f980bb: sub r9, rcx
    r9 = v6470;

    // 0x180f980c8: mov rax, rdi
    rax = v6489;

    // 0x180f980cf: or rax, r8
    rax = v6487;

    // 0x180f980d6: mov r14, r8
    r14 = v6487;

    // 0x180f980eb: sub rdx, rcx
    rdx = v6539;

    // 0x180f980ee: sub rdx, r9
    rdx = v6541;

    // 0x180f980f1: add rcx, qword ptr [rbp - 0xa8]
    rcx = v2967;

    // 0x180f980f8: add rcx, r9
    rcx = v6557;

    // 0x180f98110: mov r13, rcx
    r13 = v6583;

    // 0x180f9811a: add rax, rdx
    rax = v6575;

    // 0x180f98121: mov r10, rbx
    r10 = v5248;

    // 0x180f9812c: mov rax, rdx
    rax = v6623;

    // 0x180f9812f: or rax, rcx
    rax = v6625;

    // 0x180f98135: add rax, rdx
    rax = v6636;

    // 0x180f9813e: add rdx, rcx
    rdx = v6625;

    // 0x180f98163: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3001;

    // 0x180f9816a: sub rax, rsi
    rax = t92;

    // 0x180f9816d: add rax, r11
    rax = v6719;

    // 0x180f98177: mov r11, rdx
    r11 = v6739;

    // 0x180f9817a: or r11, rcx
    r11 = v6625;

    // 0x180f9817d: add rcx, rdx
    rcx = v6625;

    // 0x180f9818d: lea r9, [rdx + r11]
    r9 = v6758;

    // 0x180f981a6: mov rcx, rsi
    rcx = v6717;

    // 0x180f981a9: sub r9, rsi
    r9 = t92;

    // 0x180f981ac: add r9, r14
    r9 = v6825;

    // 0x180f981af: sub r9, rax
    r9 = v6833;

    // 0x180f981b6: add r9, rax
    r9 = v6735;

    // 0x180f981b9: add rcx, r9
    rcx = v6823;

    // 0x180f981c3: add r9, rcx
    r9 = v6861;

    // 0x180f981c6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3027;

    // 0x180f981cd: sub r8, rbx
    r8 = v6889;

    // 0x180f981d0: mov rax, qword ptr [rbp - 0x40]
    rax = v5634;

    // 0x180f981dc: sub r15, r13
    r15 = v4937;

    // 0x180f981df: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5824;

    // 0x180f981e7: add rax, r15
    rax = v6917;

    // 0x180f981ea: sub r8, rax
    r8 = v6891;

    // 0x180f981f7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2988;

    // 0x180f981fe: and rcx, rsi
    rcx = t93;

    // 0x180f98201: add rcx, rcx
    rcx = t94;

    // 0x180f9820e: add rax, rsi
    rax = t95;

    // 0x180f98211: mov r14, rax
    r14 = v6958;

    // 0x180f98214: sub rax, rcx
    rax = t96;

    // 0x180f98217: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5976;

    // 0x180f9821b: or rdx, qword ptr [rbp - 0x20]
    rdx = v6374;

    // 0x180f9821f: mov r11, r8
    r11 = v6929;

    // 0x180f98226: mov rdi, rsi
    rdi = v6939;

    // 0x180f98233: and rdi, r10
    rdi = t97;

    // 0x180f98236: and r14, r10
    r14 = t98;

    // 0x180f98239: mov rcx, rsi
    rcx = v6939;

    // 0x180f9823c: shr rcx, 0x24
    rcx = t99;

    // 0x180f98240: shr rsi, 0x23
    rsi = t100;

    // 0x180f98244: and esi, 0x8a58f1d
    rsi = t101;

    // 0x180f9824d: adc ecx, 0
    rcx = t102;

    // 0x180f98250: and rax, r10
    rax = t103;

    // 0x180f98256: sbb ecx, esi
    rcx = t104;

    // 0x180f98258: add ecx, 0x452c78e
    rcx = t105;

    // 0x180f9825e: shl rcx, 0x24
    rcx = t106;

    // 0x180f98262: sub rax, r13
    rax = v7050;

    // 0x180f98265: add rax, rcx
    rax = t107;

    // 0x180f98268: sub rax, r15
    rax = v7098;

    // 0x180f9826b: add r15, r13
    r15 = v6905;

    // 0x180f9826e: sub rax, r11
    rax = v7106;

    // 0x180f98271: sub r8, r11
    r8 = v6929;

    // 0x180f98274: add r15, r11
    r15 = v6987;

    // 0x180f98277: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6504;

    // 0x180f9827f: sub r8, rax
    r8 = v7130;

    // 0x180f98282: add r15, rax
    r15 = v7148;

    // 0x180f98285: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6583;

    // 0x180f98290: add r15, r8
    r15 = v7170;

    // 0x180f98293: or rdx, rbx
    rdx = v6915;

    // 0x180f98296: or rdx, qword ptr [rbp - 0x40]
    rdx = v5634;

    // 0x180f982a4: mov rdi, qword ptr [rbp - 0x88]
    rdi = v2794;

    // 0x180f982ae: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3040;

    // 0x180f982b5: sub rsi, rax
    rsi = t108;

    // 0x180f982c2: lea rcx, [rsi + r13]
    rcx = t109;

    // 0x180f982ca: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4283;

    // 0x180f982d1: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4264;

    // 0x180f982d8: add rcx, r8
    rcx = v7227;

    // 0x180f982e9: mov r8, qword ptr [rbp - 0x78]
    r8 = v4232;

    // 0x180f982f5: add r8, rcx
    r8 = v7245;

    // 0x180f982f8: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4385;

    // 0x180f98303: add r11, qword ptr [rbp - 0x70]
    r11 = v4357;

    // 0x180f98307: sub r13, rdx
    r13 = v7217;

    // 0x180f9830a: mov rcx, r13
    rcx = v7302;

    // 0x180f98316: mov rcx, r11
    rcx = v7328;

    // 0x180f98319: add r13, rsi
    r13 = t110;

    // 0x180f9831c: add rdx, rax
    rdx = v7200;

    // 0x180f9831f: mov rax, r8
    rax = v7320;

    // 0x180f98322: mov r10, qword ptr [rbp - 0x60]
    r10 = v6487;

    // 0x180f9832a: sub rcx, rax
    rcx = v7336;

    // 0x180f9832d: sub r13, rax
    r13 = v7338;

    // 0x180f98330: add rdx, rax
    rdx = v7346;

    // 0x180f98333: mov r8, qword ptr [rbp - 0x58]
    r8 = v6489;

    // 0x180f9833b: sub r13, rcx
    r13 = v7370;

    // 0x180f9833e: add rdx, rcx
    rdx = v7378;

    // 0x180f98352: add r11, r13
    r11 = v7410;

    // 0x180f98355: mov rsi, rdi
    rsi = v7198;

    // 0x180f98360: mov rdi, qword ptr [rbp - 0x30]
    rdi = v4811;

    // 0x180f98367: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3765;

    // 0x180f9836e: mov rax, qword ptr [rbp - 0xf8]
    rax = v3053;

    // 0x180f98375: mov rcx, rdi
    rcx = v7451;

    // 0x180f98378: sub rcx, rax
    rcx = t111;

    // 0x180f9837f: sub rdx, rax
    rdx = t111;

    // 0x180f98382: sub rdx, rcx
    rdx = v7483;

    // 0x180f98389: add rdx, rcx
    rdx = v7479;

    // 0x180f9838c: add rax, rdx
    rax = v7467;

    // 0x180f98396: add rdx, rax
    rdx = v7511;

    // 0x180f98399: mov r10, rdx
    r10 = v7531;

    // 0x180f9839c: mov rax, qword ptr [rbp - 0x100]
    rax = v3079;

    // 0x180f983a3: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3752;

    // 0x180f983aa: sub rcx, rax
    rcx = t112;

    // 0x180f983ad: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6504;

    // 0x180f983b1: or rbx, r14
    rbx = v7168;

    // 0x180f983b8: add rbx, rax
    rbx = v7541;

    // 0x180f983c8: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3105;

    // 0x180f983fb: or rdx, r14
    rdx = v7634;

    // 0x180f983fe: mov r8, r14
    r8 = v7168;

    // 0x180f98401: imul rdx, rax
    rdx = v7595;

    // 0x180f98415: mov r14, qword ptr [rbp - 0x90]
    r14 = v3066;

    // 0x180f9842c: mov rsi, r14
    rsi = v7672;

    // 0x180f9842f: mov r13, r14
    r13 = v7672;

    // 0x180f98451: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2673;

    // 0x180f98458: mov r14, qword ptr [rbp - 0x48]
    r14 = v6602;

    // 0x180f98487: mov r11, rdx
    r11 = v7766;

    // 0x180f9849f: or rcx, rax
    rcx = v7859;

    // 0x180f984a2: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2967;

    // 0x180f984a9: mov rax, rsi
    rax = v7882;

    // 0x180f984af: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6007;

    // 0x180f984c3: mov r9, qword ptr [rbp - 0x18]
    r9 = v5976;

    // 0x180f984cb: add rcx, rdx
    rcx = v7875;

    // 0x180f984ce: sub rax, rdx
    rax = v7886;

    // 0x180f984db: add rdx, r12
    rdx = t113;

    // 0x180f984de: add rdx, rax
    rdx = t114;

    // 0x180f984e1: mov r10, qword ptr [rbp - 0x20]
    r10 = v6374;

    // 0x180f984e9: add rcx, rdx
    rcx = v7920;

    // 0x180f984ec: sub rax, rdx
    rax = v7928;

    // 0x180f984fc: mov rbx, r8
    rbx = v7648;

    // 0x180f98503: add rdx, rcx
    rdx = v7960;

    // 0x180f9850d: mov r8, qword ptr [rbp - 0x110]
    r8 = v3014;

    // 0x180f98514: mov rcx, rsi
    rcx = v7882;

    // 0x180f98538: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5824;

    // 0x180f9855f: add rcx, rdi
    rcx = v8066;

    // 0x180f98566: sub rdi, rcx
    rdi = v8062;

    // 0x180f98573: add rdx, rdi
    rdx = v8088;

    // 0x180f9857a: sub rdi, rdx
    rdi = v8080;

    // 0x180f98587: add rsi, rdi
    rsi = v8110;

    // 0x180f9858f: sub rdi, rsi
    rdi = v8102;

    // 0x180f98592: mov r9, rdi
    r9 = v8124;

    // 0x180f9859f: add rdi, r9
    rdi = v8134;

    // 0x180f985a6: add rax, r8
    rax = v8011;

    // 0x180f985a9: add rax, rcx
    rax = v8148;

    // 0x180f985ac: add rax, rdx
    rax = v8156;

    // 0x180f985af: add rax, rsi
    rax = v8164;

    // 0x180f985b2: add rax, rdi
    rax = v8172;

    // 0x180f985c5: mov r12, r11
    r12 = v7855;

    // 0x180f985cf: pop rbp
    rbp = v2057;

    // 0x1803f04b2: mov rsp, r12
    rsp = v8206;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6881;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7174;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7422;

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
    r9 = v7539;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7566;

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
    rax = v7664;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v8250;

    // 0x180185aa0: mov rbx, rcx
    rbx = v8248;

    // 0x180185aad: mov rdx, rcx
    rdx = v8248;

    // 0x180185ab4: mov r15, rdx
    r15 = v8400;

    // 0x180185abb: mov rcx, rdx
    rcx = v8400;

    // 0x180185ac5: xor r15, rdx
    r15 = v8422;

    // 0x180185acc: xor r15, rbx
    r15 = v8436;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b57: xor r8, rbx
    r8 = v8525;

    // 0x180185b5a: xor r8, rax
    r8 = v8527;

    // 0x180185b67: imul rax, r15
    rax = 0x0;

    // 0x180185b72: sub r9, rax
    r9 = v8547;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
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
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bd08f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180ed04fd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180ed050e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f97565: push rbp
    *(uint8_t*)0x7fff001fee37 = t192;
    *(uint8_t*)0x7fff001fee36 = t193;
    *(uint8_t*)0x7fff001fee35 = t194;
    *(uint8_t*)0x7fff001fee34 = t195;
    *(uint8_t*)0x7fff001fee33 = t196;
    *(uint8_t*)0x7fff001fee32 = t197;
    *(uint8_t*)0x7fff001fee31 = t198;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f9758a: cmp r13, rax
    *(bytes<0>*)<sym> = 0xba27603c5220ff53;

    // 0x180f9758d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180f9759d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xba27603c5220ff54;

    // 0x180f975b0: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x180f975f1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2900;

    // 0x180f97609: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2928;

    // 0x180f97624: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x2f;
    *(uint8_t*)0x7fff001fed8e = 0x3;
    *(uint8_t*)0x7fff001fed8d = 0xa1;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0xe;
    *(uint8_t*)0x7fff001fed8a = 0x24;
    *(uint8_t*)0x7fff001fed89 = 0x58;
    *(uint64_t*)0x7fff001fed88 = v2967;

    // 0x180f97640: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t199;
    *(uint8_t*)0x7fff001fed9e = t200;
    *(uint8_t*)0x7fff001fed9d = t201;
    *(uint8_t*)0x7fff001fed9c = t202;
    *(uint8_t*)0x7fff001fed9b = t203;
    *(uint8_t*)0x7fff001fed9a = t204;
    *(uint8_t*)0x7fff001fed99 = t205;
    *(uint64_t*)0x7fff001fed98 = v2988;

    // 0x180f9764c: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t206;
    *(uint8_t*)0x7fff001fed5e = t207;
    *(uint8_t*)0x7fff001fed5d = t208;
    *(uint8_t*)0x7fff001fed5c = t209;
    *(uint8_t*)0x7fff001fed5b = t210;
    *(uint8_t*)0x7fff001fed5a = t211;
    *(uint8_t*)0x7fff001fed59 = t212;
    *(uint64_t*)0x7fff001fed58 = v3001;

    // 0x180f97658: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x7f;
    *(uint8_t*)0x7fff001fed22 = 0xff;
    *(uint8_t*)0x7fff001fed21 = 0xb6;
    *(uint64_t*)0x7fff001fed20 = v3014;

    // 0x180f97664: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t213;
    *(uint8_t*)0x7fff001fed96 = t214;
    *(uint8_t*)0x7fff001fed95 = t215;
    *(uint8_t*)0x7fff001fed94 = t216;
    *(uint8_t*)0x7fff001fed93 = t217;
    *(uint8_t*)0x7fff001fed92 = t218;
    *(uint8_t*)0x7fff001fed91 = t219;
    *(uint64_t*)0x7fff001fed90 = v3027;

    // 0x180f97673: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t220;
    *(uint8_t*)0x7fff001fed4e = t221;
    *(uint8_t*)0x7fff001fed4d = t222;
    *(uint8_t*)0x7fff001fed4c = t223;
    *(uint8_t*)0x7fff001fed4b = t224;
    *(uint8_t*)0x7fff001fed4a = t225;
    *(uint8_t*)0x7fff001fed49 = t226;
    *(uint64_t*)0x7fff001fed48 = v3040;

    // 0x180f97682: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t227;
    *(uint8_t*)0x7fff001fed3e = t228;
    *(uint8_t*)0x7fff001fed3d = t229;
    *(uint8_t*)0x7fff001fed3c = t230;
    *(uint8_t*)0x7fff001fed3b = t231;
    *(uint8_t*)0x7fff001fed3a = t232;
    *(uint8_t*)0x7fff001fed39 = t233;
    *(uint64_t*)0x7fff001fed38 = v3053;

    // 0x180f97691: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v3066;

    // 0x180f976a0: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t234;
    *(uint8_t*)0x7fff001fed36 = t235;
    *(uint8_t*)0x7fff001fed35 = t236;
    *(uint8_t*)0x7fff001fed34 = t237;
    *(uint8_t*)0x7fff001fed33 = t238;
    *(uint8_t*)0x7fff001fed32 = t239;
    *(uint8_t*)0x7fff001fed31 = t240;
    *(uint64_t*)0x7fff001fed30 = v3079;

    // 0x180f976af: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t241;
    *(uint8_t*)0x7fff001fedf6 = t242;
    *(uint8_t*)0x7fff001fedf5 = t243;
    *(uint8_t*)0x7fff001fedf4 = t244;
    *(uint8_t*)0x7fff001fedf3 = t245;
    *(uint8_t*)0x7fff001fedf2 = t246;
    *(uint8_t*)0x7fff001fedf1 = t247;
    *(uint64_t*)0x7fff001fedf0 = v3092;

    // 0x180f976bb: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3105;

    // 0x180f976ca: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t248;
    *(uint8_t*)0x7fff001fedfe = t249;
    *(uint8_t*)0x7fff001fedfd = t250;
    *(uint8_t*)0x7fff001fedfc = t251;
    *(uint8_t*)0x7fff001fedfb = t252;
    *(uint8_t*)0x7fff001fedfa = t253;
    *(uint8_t*)0x7fff001fedf9 = t254;
    *(uint64_t*)0x7fff001fedf8 = v3118;

    // 0x180f977b5: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2986;

    // 0x180f977d1: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3420;

    // 0x180f977df: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x180f977ec: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v3455;

    // 0x180f97808: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f97812: cmp r8, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f97852: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3636;

    // 0x180f9786b: mov qword ptr [rbp - 0x88], r13
    *(uint8_t*)0x7fff001fedaf = 0x4b;
    *(uint8_t*)0x7fff001fedae = 0x17;
    *(uint8_t*)0x7fff001fedad = 0xdf;
    *(uint8_t*)0x7fff001fedac = 0x72;
    *(uint8_t*)0x7fff001fedab = 0xb0;
    *(uint8_t*)0x7fff001fedaa = 0x8d;
    *(uint8_t*)0x7fff001feda9 = 0xc7;
    *(uint64_t*)0x7fff001feda8 = v2794;

    // 0x180f9787f: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc5ba4a8e0e83cecf;

    // 0x180f97892: cmp r13, rsi
    *(bytes<0>*)<sym> = 0xc5ba4a8e0e83ced0;

    // 0x180f97899: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3716;

    // 0x180f978a4: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3731;

    // 0x180f978b3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3752;

    // 0x180f978be: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3765;

    // 0x180f978d7: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3790;

    // 0x180f978f5: cmp rcx, rax
    *(bytes<0>*)<sym> = v3824;

    // 0x180f97903: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3861;

    // 0x180f9790a: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v3500;

    // 0x180f979a7: cmp r10, r8
    *(bytes<0>*)<sym> = v3920;

    // 0x180f979d5: cmp r13, r8
    *(bytes<0>*)<sym> = v4036;

    // 0x180f979db: cmp r14, r13
    *(bytes<0>*)<sym> = v4043;

    // 0x180f979f1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4232;

    // 0x180f979fd: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4264;

    // 0x180f97a08: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4283;

    // 0x180f97a20: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4305;

    // 0x180f97a29: cmp rbx, rcx
    *(bytes<0>*)<sym> = v4264;

    // 0x180f97a30: mov dword ptr [rbp - 0x7c], edi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint32_t*)0x7fff001fedb4 = 0x0;

    // 0x180f97a3e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4357;

    // 0x180f97a42: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f97a4a: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4385;

    // 0x180f97b59: mov dword ptr [rbp - 0x28], ebx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x180f97b94: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4811;

    // 0x180f97b9c: lea r15d, [r12 + 0x30]
    *(bytes<0>*)<sym> = t255;

    // 0x180f97ba6: and r15d, ebx
    *(bytes<0>*)<sym> = t256;

    // 0x180f97bb2: cmp r15d, 0x30
    *(bytes<0>*)<sym> = t257;

    // 0x180f97bb9: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t258;

    // 0x180f97bcd: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t259;

    // 0x180f97bdc: movzx edx, dl
    *(bytes<0>*)<sym> = t260;
    *(bytes<0>*)<sym> = t261;

    // 0x180f97c0e: lea edi, [r12 + 0x38]
    *(bytes<0>*)<sym> = t262;

    // 0x180f97c13: and edi, ebx
    *(bytes<0>*)<sym> = t263;

    // 0x180f97c17: cmp edi, 0x38
    *(bytes<0>*)<sym> = t264;

    // 0x180f97c1d: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t265;

    // 0x180f97c2a: test esi, 0xfffffff
    *(bytes<0>*)<sym> = t266;

    // 0x180f97c39: movzx edx, dl
    *(bytes<0>*)<sym> = t267;
    *(bytes<0>*)<sym> = t268;

    // 0x180f97c46: lea esi, [r12 + 0x40]
    *(bytes<0>*)<sym> = t269;

    // 0x180f97c55: and esi, ebx
    *(bytes<0>*)<sym> = t270;

    // 0x180f97c59: cmp esi, 0x40
    *(bytes<0>*)<sym> = t271;

    // 0x180f97c5f: add eax, edx
    *(bytes<0>*)<sym> = t272;

    // 0x180f97c6b: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t273;

    // 0x180f97c77: movzx eax, dl
    *(bytes<0>*)<sym> = t274;
    *(bytes<0>*)<sym> = t275;

    // 0x180f97d7e: mov qword ptr [r9 + r15], rcx
    *(uint8_t*)0x7fff001fed17 = t276;
    *(uint8_t*)0x7fff001fed16 = t277;
    *(uint8_t*)0x7fff001fed15 = t278;
    *(uint8_t*)0x7fff001fed14 = t279;
    *(uint8_t*)0x7fff001fed13 = t280;
    *(uint8_t*)0x7fff001fed12 = t281;
    *(uint8_t*)0x7fff001fed11 = t282;
    *(uint64_t*)0x7fff001fed10 = v5466;

    // 0x180f97dae: mov qword ptr [r10 + rdi], rcx
    *(uint8_t*)0x7fff001fed17 = t283;
    *(uint8_t*)0x7fff001fed16 = t284;
    *(uint8_t*)0x7fff001fed15 = t285;
    *(uint8_t*)0x7fff001fed14 = t286;
    *(uint8_t*)0x7fff001fed13 = t287;
    *(uint8_t*)0x7fff001fed12 = t288;
    *(uint8_t*)0x7fff001fed11 = t289;
    *(uint64_t*)0x7fff001fed10 = v5521;

    // 0x180f97dc8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7ae0afec2f2faeed;

    // 0x180f97dfe: movups xmmword ptr [r8 + rsi], xmm0
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint8_t*)0x7fff001fed18 = 0x0;
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint128_t*)0x7fff001fed10 = 0x0;

    // 0x180f97e06: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5634;

    // 0x180f97eaf: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5824;

    // 0x180f97efb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x4d072ba38c4ac700;

    // 0x180f97f2f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5976;

    // 0x180f97f3d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x28;
    *(uint8_t*)0x7fff001fedce = 0xbd;
    *(uint8_t*)0x7fff001fedcd = 0x60;
    *(uint8_t*)0x7fff001fedcc = 0xea;
    *(uint8_t*)0x7fff001fedcb = 0xc6;
    *(uint8_t*)0x7fff001fedca = 0x33;
    *(uint8_t*)0x7fff001fedc9 = 0x96;
    *(uint64_t*)0x7fff001fedc8 = v6007;

    // 0x180f98076: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6374;

    // 0x180f980cb: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6489;

    // 0x180f980d2: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6504;

    // 0x180f980d9: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6487;

    // 0x180f98113: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6583;

    // 0x180f9811d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0xf4;
    *(uint8_t*)0x7fff001fedee = 0x24;
    *(uint8_t*)0x7fff001feded = 0x7a;
    *(uint8_t*)0x7fff001fedec = 0x35;
    *(uint8_t*)0x7fff001fedeb = 0xad;
    *(uint8_t*)0x7fff001fedea = 0xa;
    *(uint8_t*)0x7fff001fede9 = 0xb5;
    *(uint64_t*)0x7fff001fede8 = v6602;

    // 0x180f98144: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9814b: cmp rdx, rax
    *(bytes<0>*)<sym> = v6660;

    // 0x180f98186: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180f98198: cmp rcx, r9
    *(bytes<0>*)<sym> = v6750;

    // 0x180f98244: and esi, 0x8a58f1d
    *(bytes<0>*)<sym> = t290;

    // 0x180f9824a: cmp r14, rdi
    *(bytes<0>*)<sym> = t291;

    // 0x180f9824d: adc ecx, 0
    *(bytes<0>*)<sym> = t292;

    // 0x180f98253: cmp r14, rax
    *(bytes<0>*)<sym> = t293;

    // 0x180f98256: sbb ecx, esi
    *(bytes<0>*)<sym> = t294;

    // 0x180f98258: add ecx, 0x452c78e
    *(bytes<0>*)<sym> = t295;

    // 0x180f982e2: cmp rcx, qword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = v7245;

    // 0x180f9843c: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x8;

    // 0x180f9844e: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f9845c: mov qword ptr [rdx], r14
    *(uint8_t*)0x7fff001fee47 = 0xf4;
    *(uint8_t*)0x7fff001fee46 = 0x24;
    *(uint8_t*)0x7fff001fee45 = 0x7a;
    *(uint8_t*)0x7fff001fee44 = 0x35;
    *(uint8_t*)0x7fff001fee43 = 0xad;
    *(uint8_t*)0x7fff001fee42 = 0xa;
    *(uint8_t*)0x7fff001fee41 = 0xb5;
    *(uint64_t*)0x7fff001fee40 = v7768;

    // 0x180f9845f: mov qword ptr [rdx + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t296;
    *(uint8_t*)0x7fff001fee7e = t297;
    *(uint8_t*)0x7fff001fee7d = t298;
    *(uint8_t*)0x7fff001fee7c = t299;
    *(uint8_t*)0x7fff001fee7b = t300;
    *(uint8_t*)0x7fff001fee7a = t301;
    *(uint8_t*)0x7fff001fee79 = t302;
    *(uint64_t*)0x7fff001fee78 = v6881;

    // 0x180f98463: mov qword ptr [rdx + 0x78], r15
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v7174;

    // 0x180f98467: mov qword ptr [rdx + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v7422;

    // 0x180f9846e: mov qword ptr [rdx + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t303;
    *(uint8_t*)0x7fff001fef0e = t304;
    *(uint8_t*)0x7fff001fef0d = t305;
    *(uint8_t*)0x7fff001fef0c = t306;
    *(uint8_t*)0x7fff001fef0b = t307;
    *(uint8_t*)0x7fff001fef0a = t308;
    *(uint8_t*)0x7fff001fef09 = t309;
    *(uint64_t*)0x7fff001fef08 = v7539;

    // 0x180f98475: mov qword ptr [rdx + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t310;
    *(uint8_t*)0x7fff001fef66 = t311;
    *(uint8_t*)0x7fff001fef65 = t312;
    *(uint8_t*)0x7fff001fef64 = t313;
    *(uint8_t*)0x7fff001fef63 = t314;
    *(uint8_t*)0x7fff001fef62 = t315;
    *(uint8_t*)0x7fff001fef61 = t316;
    *(uint64_t*)0x7fff001fef60 = v7566;

    // 0x180f98480: mov qword ptr [rdx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7664;

    // 0x180f98506: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7992;

    // 0x180f98527: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8025;

    // 0x1803f04b5: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x4;
    *(uint64_t*)0x7fff001fee38 = 0x1803f04ba;

    // 0x1803f04c2: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x4;
    *(uint64_t*)0x7fff001feff8 = 0x1803f04c7;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t317;
    *(uint8_t*)0x7fff001feff6 = t318;
    *(uint8_t*)0x7fff001feff5 = t319;
    *(uint8_t*)0x7fff001feff4 = t320;
    *(uint8_t*)0x7fff001feff3 = t321;
    *(uint8_t*)0x7fff001feff2 = t322;
    *(uint8_t*)0x7fff001feff1 = t323;
    *(uint64_t*)0x7fff001feff0 = v8256;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t324;
    *(uint8_t*)0x7fff001fefee = t325;
    *(uint8_t*)0x7fff001fefed = t326;
    *(uint8_t*)0x7fff001fefec = t327;
    *(uint8_t*)0x7fff001fefeb = t328;
    *(uint8_t*)0x7fff001fefea = t329;
    *(uint8_t*)0x7fff001fefe9 = t330;
    *(uint64_t*)0x7fff001fefe8 = v8260;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8270;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t331;
    *(uint8_t*)0x7fff001fefde = t332;
    *(uint8_t*)0x7fff001fefdd = t333;
    *(uint8_t*)0x7fff001fefdc = t334;
    *(uint8_t*)0x7fff001fefdb = t335;
    *(uint8_t*)0x7fff001fefda = t336;
    *(uint8_t*)0x7fff001fefd9 = t337;
    *(uint64_t*)0x7fff001fefd8 = v8276;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t338;
    *(uint8_t*)0x7fff001fefd6 = t339;
    *(uint8_t*)0x7fff001fefd5 = t340;
    *(uint8_t*)0x7fff001fefd4 = t341;
    *(uint8_t*)0x7fff001fefd3 = t342;
    *(uint8_t*)0x7fff001fefd2 = t343;
    *(uint8_t*)0x7fff001fefd1 = t344;
    *(uint64_t*)0x7fff001fefd0 = v8234;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t345;
    *(uint8_t*)0x7fff001fefce = t346;
    *(uint8_t*)0x7fff001fefcd = t347;
    *(uint8_t*)0x7fff001fefcc = t348;
    *(uint8_t*)0x7fff001fefcb = t349;
    *(uint8_t*)0x7fff001fefca = t350;
    *(uint8_t*)0x7fff001fefc9 = t351;
    *(uint64_t*)0x7fff001fefc8 = v8268;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dd8fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
