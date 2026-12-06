# Devirtualized pseudocode — chain driver_140468e83

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140468e83` |
| seed | `0x460ed70949970427` |
| insns_emulated | `4000` |
| expected_insns | `1099` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x458b65c3046ef5e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1034 |
| raw mem_writes | 6835 |
| stmts after lifting | 7869 |
| constant-only writes before fold | 7105 |
| constant-only writes after fold  | 7105 |
| byte-stores coalesced | 112 |
| stmts killed by DCE | 6418 |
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
   rip = 0x458b65c3046ef5e6
```

## CSE common sub-expressions

```
    t1 = (0x1c + v4636)
    t2 = (v4640 & v4638)
    t3 = (v4649 >> 0x29)
    t4 = zext<?>(v4666)
    t5 = (v4667 << 0x29)
    t6 = (v4675 | v4642)
    t7 = (v4689 - v4682)
    t8 = (v4838 ^ v4834)
    t9 = (v4840 * v4834)
   t10 = (v4851 >> 0x3c)
   t11 = (v4860 >> 0x20)
   t12 = (v4862 >> (zext<64>(extract<7:0>(v4853)) & 0x3f))
   t13 = (v4869 ^ v4847)
   t14 = (v4885 ^ v4883)
   t15 = (v4887 * v4883)
   t16 = (v4898 >> 0x3c)
   t17 = (v4907 >> 0x20)
   t18 = (v4909 >> (zext<64>(extract<7:0>(v4900)) & 0x3f))
   t19 = (v4876 * v4834)
   t20 = (v4916 ^ v4894)
   t21 = (v4927 * v4883)
   t22 = (v4934 ^ v4923)
   t23 = (v4947 ^ v4945)
   t24 = (v4949 * v4945)
   t25 = (v4960 >> 0x3c)
   t26 = (v4969 >> 0x20)
   t27 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t28 = (v4985 + v4938)
   t29 = (v4978 ^ v4956)
   t30 = (v4995 * v4945)
   t31 = (v5002 ^ v4923)
   t32 = (v5013 ^ v5006)
   t33 = (v5024 ^ v5022)
   t34 = (v5026 * v5022)
   t35 = (v5037 >> 0x3c)
   t36 = (v5046 >> 0x20)
   t37 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t38 = (v5055 ^ v5033)
   t39 = (v5062 * v5022)
   t40 = (v5069 ^ v4923)
   t41 = (v5080 ^ v5073)
   t42 = (v5082 | v5015)
   t43 = concat(0x0, ((v5101 == 1) ? 0x1 : 0x0))
   t44 = (v5107 ^ v5105)
   t45 = (v5109 * v5105)
   t46 = (v5120 >> 0x3c)
   t47 = (v5129 >> 0x20)
   t48 = (v5131 >> (zext<64>(extract<7:0>(v5122)) & 0x3f))
   t49 = (v5138 ^ v5116)
   t50 = (v5145 * v5105)
   t51 = (v5152 ^ v4923)
   t52 = concat(0x0, ((v5178 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5232)
   t54 = (v4987 * v5233)
   t55 = (v5465 - v5422)
   t56 = (v5700 - v5692)
   t57 = (v5710 + v5702)
   t58 = -(v5851)
   t59 = (v5861 - v5766)
   t60 = (v6211 + v6201)
   t61 = (v6251 ^ v6247)
   t62 = (v6253 * v6247)
   t63 = (v6264 >> 0x3c)
   t64 = (v6273 >> 0x20)
   t65 = (v6275 >> (zext<64>(extract<7:0>(v6266)) & 0x3f))
   t66 = (v6289 + v6239)
   t67 = (v6282 ^ v6260)
   t68 = (v6299 * v6247)
   t69 = (v6312 ^ v6310)
   t70 = (v6314 * v6310)
   t71 = (v6325 >> 0x3c)
   t72 = (v6334 >> 0x20)
   t73 = (v6336 >> (zext<64>(extract<7:0>(v6327)) & 0x3f))
   t74 = (v6343 ^ v6321)
   t75 = (v6350 * v6310)
   t76 = (v6306 ^ v6357)
   t77 = (v6368 ^ v6361)
   t78 = (v6379 ^ v6377)
   t79 = (v6381 * v6377)
   t80 = (v6392 >> 0x3c)
   t81 = (v6401 >> 0x20)
   t82 = (v6403 >> (zext<64>(extract<7:0>(v6394)) & 0x3f))
   t83 = (v6410 ^ v6388)
   t84 = (v6417 * v6377)
   t85 = (v6424 ^ v6357)
   t86 = (v6435 ^ v6428)
   t87 = (v6437 | v6370)
   t88 = concat(extract<63:8>(v6474), ((v6479 == 1) ? 0x1 : 0x0))
   t89 = concat(extract<63:8>(v6474), 0x0)
   t90 = (v6492 ^ v6490)
   t91 = (v6494 * v6490)
   t92 = (v6505 >> 0x3c)
   t93 = (v6514 >> 0x20)
   t94 = (v6516 >> (zext<64>(extract<7:0>(v6507)) & 0x3f))
   t95 = (v6523 ^ v6501)
   t96 = (v6530 * v6490)
   t97 = (v6537 ^ v6357)
   t98 = concat(0x0, ((v6556 == 1) ? 0x1 : 0x0))
   t99 = (v6575 ^ v6573)
  t100 = (v6577 * v6573)
  t101 = (v6588 >> 0x3c)
  t102 = (v6597 >> 0x20)
  t103 = (v6599 >> (zext<64>(extract<7:0>(v6590)) & 0x3f))
  t104 = (v6606 ^ v6584)
  t105 = (v6613 * v6573)
  t106 = (v6620 ^ v6357)
  t107 = (v6624 - v5766)
  t108 = (v6663 + v6655)
  t109 = (v5766 + v2794)
  t110 = (v6705 + v6697)
  t111 = (v6749 - v6751)
  t112 = (v6789 - v6808)
  t113 = (v6804 - v6808)
  t114 = (v6918 - v6920)
  t115 = (v6934 * v6916)
  t116 = (v6936 - v6920)
  t117 = -(v7080)
  t118 = (v7108 + v7118)
  t119 = (v7120 + v7108)
  t120 = (v7550 * v7552)
  t121 = (v7554 - v7543)
  t122 = (v7558 + v7566)
  t123 = (v7588 - v7580)
  t124 = (v7590 + v7566)
  t125 = (v7872 + v7590)
  t126 = (v8108 * v8110)
  t127 = (v8116 * v8110)
  t128 = (v8118 + v8122)
  t129 = (v8138 + v8130)
  t130 = (v8160 + v8152)
  t131 = (v8122 + v8174)
  t132 = (v8202 + v8194)
  t133 = (v8224 + v8216)
  t134 = (v8112 + v3043)
  t135 = (v8294 + v8286)
  t136 = (v8296 + v6730)
  t137 = extract<63:56>(v2048)
  t138 = extract<55:48>(v2048)
  t139 = extract<47:40>(v2048)
  t140 = extract<39:32>(v2048)
  t141 = extract<31:24>(v2048)
  t142 = extract<23:16>(v2048)
  t143 = extract<15:8>(v2048)
  t144 = extract<63:56>(v2050)
  t145 = extract<55:48>(v2050)
  t146 = extract<47:40>(v2050)
  t147 = extract<39:32>(v2050)
  t148 = extract<31:24>(v2050)
  t149 = extract<23:16>(v2050)
  t150 = extract<15:8>(v2050)
  t151 = extract<63:56>(v2054)
  t152 = extract<55:48>(v2054)
  t153 = extract<47:40>(v2054)
  t154 = extract<39:32>(v2054)
  t155 = extract<31:24>(v2054)
  t156 = extract<23:16>(v2054)
  t157 = extract<15:8>(v2054)
  t158 = extract<63:56>(v2058)
  t159 = extract<55:48>(v2058)
  t160 = extract<47:40>(v2058)
  t161 = extract<39:32>(v2058)
  t162 = extract<31:24>(v2058)
  t163 = extract<23:16>(v2058)
  t164 = extract<15:8>(v2058)
  t165 = extract<63:56>(v2056)
  t166 = extract<55:48>(v2056)
  t167 = extract<47:40>(v2056)
  t168 = extract<39:32>(v2056)
  t169 = extract<31:24>(v2056)
  t170 = extract<23:16>(v2056)
  t171 = extract<15:8>(v2056)
  t172 = extract<63:56>(v2051)
  t173 = extract<55:48>(v2051)
  t174 = extract<47:40>(v2051)
  t175 = extract<39:32>(v2051)
  t176 = extract<31:24>(v2051)
  t177 = extract<23:16>(v2051)
  t178 = extract<15:8>(v2051)
  t179 = extract<63:56>(v2053)
  t180 = extract<55:48>(v2053)
  t181 = extract<47:40>(v2053)
  t182 = extract<39:32>(v2053)
  t183 = extract<31:24>(v2053)
  t184 = extract<23:16>(v2053)
  t185 = extract<15:8>(v2053)
  t186 = extract<63:56>(v2055)
  t187 = extract<55:48>(v2055)
  t188 = extract<47:40>(v2055)
  t189 = extract<39:32>(v2055)
  t190 = extract<31:24>(v2055)
  t191 = extract<23:16>(v2055)
  t192 = extract<15:8>(v2055)
  t193 = extract<63:56>(v2057)
  t194 = extract<55:48>(v2057)
  t195 = extract<47:40>(v2057)
  t196 = extract<39:32>(v2057)
  t197 = extract<31:24>(v2057)
  t198 = extract<23:16>(v2057)
  t199 = extract<15:8>(v2057)
  t200 = extract<63:56>(v2403)
  t201 = extract<55:48>(v2403)
  t202 = extract<47:40>(v2403)
  t203 = extract<39:32>(v2403)
  t204 = extract<31:24>(v2403)
  t205 = extract<23:16>(v2403)
  t206 = extract<15:8>(v2403)
  t207 = extract<63:56>(v2059)
  t208 = extract<55:48>(v2059)
  t209 = extract<47:40>(v2059)
  t210 = extract<39:32>(v2059)
  t211 = extract<31:24>(v2059)
  t212 = extract<23:16>(v2059)
  t213 = extract<15:8>(v2059)
  t214 = extract<63:56>(v2049)
  t215 = extract<55:48>(v2049)
  t216 = extract<47:40>(v2049)
  t217 = extract<39:32>(v2049)
  t218 = extract<31:24>(v2049)
  t219 = extract<23:16>(v2049)
  t220 = extract<15:8>(v2049)
  t221 = extract<63:56>(v2807)
  t222 = extract<55:48>(v2807)
  t223 = extract<47:40>(v2807)
  t224 = extract<39:32>(v2807)
  t225 = extract<31:24>(v2807)
  t226 = extract<23:16>(v2807)
  t227 = extract<15:8>(v2807)
  t228 = extract<63:56>(v3017)
  t229 = extract<55:48>(v3017)
  t230 = extract<47:40>(v3017)
  t231 = extract<39:32>(v3017)
  t232 = extract<31:24>(v3017)
  t233 = extract<23:16>(v3017)
  t234 = extract<15:8>(v3017)
  t235 = extract<63:56>(v3030)
  t236 = extract<55:48>(v3030)
  t237 = extract<47:40>(v3030)
  t238 = extract<39:32>(v3030)
  t239 = extract<31:24>(v3030)
  t240 = extract<23:16>(v3030)
  t241 = extract<15:8>(v3030)
  t242 = extract<63:56>(v3056)
  t243 = extract<55:48>(v3056)
  t244 = extract<47:40>(v3056)
  t245 = extract<39:32>(v3056)
  t246 = extract<31:24>(v3056)
  t247 = extract<23:16>(v3056)
  t248 = extract<15:8>(v3056)
  t249 = extract<63:56>(v3084)
  t250 = extract<55:48>(v3084)
  t251 = extract<47:40>(v3084)
  t252 = extract<39:32>(v3084)
  t253 = extract<31:24>(v3084)
  t254 = extract<23:16>(v3084)
  t255 = extract<15:8>(v3084)
  t256 = extract<63:56>(v3097)
  t257 = extract<55:48>(v3097)
  t258 = extract<47:40>(v3097)
  t259 = extract<39:32>(v3097)
  t260 = extract<31:24>(v3097)
  t261 = extract<23:16>(v3097)
  t262 = extract<15:8>(v3097)
  t263 = extract<63:56>(v3110)
  t264 = extract<55:48>(v3110)
  t265 = extract<47:40>(v3110)
  t266 = extract<39:32>(v3110)
  t267 = extract<31:24>(v3110)
  t268 = extract<23:16>(v3110)
  t269 = extract<15:8>(v3110)
  t270 = (v4642 - 0x1c)
  t271 = (extract<31:0>(v4651) + zext<?>(v4660))
  t272 = (v5156 - v5163)
  t273 = (extract<31:0>(v5182) & extract<31:0>(v5103))
  t274 = extract<63:56>(v5233)
  t275 = extract<55:48>(v5233)
  t276 = extract<47:40>(v5233)
  t277 = extract<39:32>(v5233)
  t278 = extract<31:24>(v5232)
  t279 = extract<23:16>(v5232)
  t280 = extract<15:8>(v5232)
  t281 = (v6541 - v6548)
  t282 = extract<63:56>(v6730)
  t283 = extract<55:48>(v6730)
  t284 = extract<47:40>(v6730)
  t285 = extract<39:32>(v6730)
  t286 = extract<31:24>(v6730)
  t287 = extract<23:16>(v6730)
  t288 = extract<15:8>(v6730)
  t289 = extract<63:56>(v7590)
  t290 = extract<55:48>(v7590)
  t291 = extract<47:40>(v7590)
  t292 = extract<39:32>(v7590)
  t293 = extract<31:24>(v7590)
  t294 = extract<23:16>(v7590)
  t295 = extract<15:8>(v7590)
  t296 = extract<63:56>(v7718)
  t297 = extract<55:48>(v7718)
  t298 = extract<47:40>(v7718)
  t299 = extract<39:32>(v7718)
  t300 = extract<31:24>(v7718)
  t301 = extract<23:16>(v7718)
  t302 = extract<15:8>(v7718)
  t303 = extract<63:56>(v6908)
  t304 = extract<55:48>(v6908)
  t305 = extract<47:40>(v6908)
  t306 = extract<39:32>(v6908)
  t307 = extract<31:24>(v6908)
  t308 = extract<23:16>(v6908)
  t309 = extract<15:8>(v6908)
  t310 = extract<63:56>(v6988)
  t311 = extract<55:48>(v6988)
  t312 = extract<47:40>(v6988)
  t313 = extract<39:32>(v6988)
  t314 = extract<31:24>(v6988)
  t315 = extract<23:16>(v6988)
  t316 = extract<15:8>(v6988)
  t317 = extract<63:56>(v7329)
  t318 = extract<55:48>(v7329)
  t319 = extract<47:40>(v7329)
  t320 = extract<39:32>(v7329)
  t321 = extract<31:24>(v7329)
  t322 = extract<23:16>(v7329)
  t323 = extract<15:8>(v7329)
  t324 = extract<63:56>(v7203)
  t325 = extract<55:48>(v7203)
  t326 = extract<47:40>(v7203)
  t327 = extract<39:32>(v7203)
  t328 = extract<31:24>(v7203)
  t329 = extract<23:16>(v7203)
  t330 = extract<15:8>(v7203)
  t331 = extract<63:56>(v7537)
  t332 = extract<55:48>(v7537)
  t333 = extract<47:40>(v7537)
  t334 = extract<39:32>(v7537)
  t335 = extract<31:24>(v7537)
  t336 = extract<23:16>(v7537)
  t337 = extract<15:8>(v7537)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1421ed871: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b179c3: mov rbp, rsp
    rbp = v2770;

    // 0x140b179cd: mov r9, r12
    r9 = v2673;

    // 0x140b179d0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140b179db: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140b179e4: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140b17a0b: mov rdi, rcx
    rdi = v2848;

    // 0x140b17a12: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140b17a52: mov rcx, rsi
    rcx = v2863;

    // 0x140b17a58: mov rax, r8
    rax = v2929;

    // 0x140b17a6f: or r12, rdi
    r12 = v2912;

    // 0x140b17a72: imul rsi, r12
    rsi = v2960;

    // 0x140b17a87: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x140b17a92: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x140b17a9d: mov rax, qword ptr [r9 + 0xc0]
    rax = v2390;

    // 0x140b17aab: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x140b17ab9: mov r10, qword ptr [r9 + 0xf0]
    r10 = v2406;

    // 0x140b17acb: mov rax, qword ptr [r9 + 0x150]
    rax = v2403;

    // 0x140b17ad9: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140b17ae7: mov rax, qword ptr [r9 + 0x170]
    rax = v2049;

    // 0x140b17b0d: mov rax, r8
    rax = v2929;

    // 0x140b17b20: imul rsi, r12
    rsi = v3148;

    // 0x140b17b30: mov rdi, r9
    rdi = v3125;

    // 0x140b17b4f: mov r9, r10
    r9 = v3069;

    // 0x140b17b5a: mov rcx, rdi
    rcx = v3178;

    // 0x140b17ba1: mov r15, r14
    r15 = v3346;

    // 0x140b17ba8: or rsi, r15
    rsi = v3217;

    // 0x140b17bfb: or rsi, rax
    rsi = v3479;

    // 0x140b17c19: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2929;

    // 0x140b17c1d: mov rdx, rcx
    rdx = v3515;

    // 0x140b17c30: imul rsi, r12
    rsi = v3529;

    // 0x140b17c34: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2927;

    // 0x140b17c48: mov rax, qword ptr [rdx + rax]
    rax = v3486;

    // 0x140b17c59: mov rsi, rcx
    rsi = v3515;

    // 0x140b17c5c: mov r9, rcx
    r9 = v3515;

    // 0x140b17c7f: imul r8, r12
    r8 = v3586;

    // 0x140b17c87: mov rdi, rcx
    rdi = v3604;

    // 0x140b17c9e: mov rdx, r9
    rdx = v3574;

    // 0x140b17cb1: imul rsi, r12
    rsi = v3661;

    // 0x140b17cde: mov rdx, r9
    rdx = v3574;

    // 0x140b17cf1: imul rsi, r12
    rsi = v3733;

    // 0x140b17d1d: mov rdx, r9
    rdx = v3574;

    // 0x140b17d30: imul rsi, r12
    rsi = v3797;

    // 0x140b17d6d: mov rax, r9
    rax = v3574;

    // 0x140b17d80: imul rdx, r12
    rdx = v3894;

    // 0x140b17db5: mov r10, r13
    r10 = v2820;

    // 0x140b17dc4: mov rax, r9
    rax = v3574;

    // 0x140b17dd7: mov rax, rcx
    rax = v3984;

    // 0x140b17dee: sub rdx, rax
    rdx = v4007;

    // 0x140b17dfe: sub rcx, rax
    rcx = v3984;

    // 0x140b17e04: add rsi, rax
    rsi = v4041;

    // 0x140b17e0c: sub rcx, r9
    rcx = v4033;

    // 0x140b17e0f: add rsi, r9
    rsi = v4049;

    // 0x140b17e17: add rsi, rcx
    rsi = v4069;

    // 0x140b17e23: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3069;

    // 0x140b17e3a: add rdx, rax
    rdx = v4121;

    // 0x140b17e3d: mov rax, rdi
    rax = v4106;

    // 0x140b17e4d: add r9, rdx
    r9 = v4125;

    // 0x140b17e7c: mov r14, r9
    r14 = v4153;

    // 0x140b17e89: mov r13, r9
    r13 = v4153;

    // 0x140b17ec1: mov r11, r9
    r11 = v4153;

    // 0x140b17ef2: mov rax, qword ptr [rax + r8]
    rax = v3842;

    // 0x140b17f4c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2882;

    // 0x140b17f54: add rcx, rdi
    rcx = v4481;

    // 0x140b17f72: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2929;

    // 0x140b17f92: imul rcx, rdx
    rcx = v4593;

    // 0x140b17fa6: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3017;

    // 0x140b17fad: lea rax, [rdi + 0x1c]
    rax = t1;

    // 0x140b17fbb: and rsi, rax
    rsi = t2;

    // 0x140b17fbe: mov rax, rdi
    rax = v4636;

    // 0x140b17fc1: shr rax, 0x29
    rax = t3;

    // 0x140b17fc9: adc eax, 0
    rax = t4;

    // 0x140b17fcc: shl rax, 0x29
    rax = t5;

    // 0x140b17fd0: or rax, rsi
    rax = t6;

    // 0x140b17fda: sub r13, rax
    r13 = t7;

    // 0x140b17fdd: imul r13, rdx
    r13 = v4691;

    // 0x140b18032: mov r12, qword ptr [rbp - 0x88]
    r12 = v3030;

    // 0x140b18039: mov rdx, r12
    rdx = v4836;

    // 0x140b1803c: xor rdx, r8
    rdx = t8;

    // 0x140b1803f: imul rdx, r8
    rdx = t9;

    // 0x140b18043: mov rcx, rdx
    rcx = v4847;

    // 0x140b18046: shr rcx, 0x3c
    rcx = t10;

    // 0x140b1804a: mov rsi, rdx
    rsi = v4847;

    // 0x140b1804d: shr rsi, 0x20
    rsi = t11;

    // 0x140b18051: shr rsi, cl
    rsi = t12;

    // 0x140b18054: xor rsi, rdx
    rsi = t13;

    // 0x140b18061: mov r10, r12
    r10 = v4836;

    // 0x140b18064: xor r10, rdx
    r10 = t14;

    // 0x140b18067: imul r10, rdx
    r10 = t15;

    // 0x140b1806b: mov rcx, r10
    rcx = v4894;

    // 0x140b1806e: shr rcx, 0x3c
    rcx = t16;

    // 0x140b18072: mov r9, r10
    r9 = v4894;

    // 0x140b18075: shr r9, 0x20
    r9 = t17;

    // 0x140b18079: shr r9, cl
    r9 = t18;

    // 0x140b1807c: imul rsi, r8
    rsi = t19;

    // 0x140b18080: xor r9, r10
    r9 = t20;

    // 0x140b18083: imul r9, rdx
    r9 = t21;

    // 0x140b18087: xor r9, rsi
    r9 = t22;

    // 0x140b18094: mov r8, r12
    r8 = v4836;

    // 0x140b18097: xor r8, rdx
    r8 = t23;

    // 0x140b1809a: imul r8, rdx
    r8 = t24;

    // 0x140b1809e: mov rcx, r8
    rcx = v4956;

    // 0x140b180a1: shr rcx, 0x3c
    rcx = t25;

    // 0x140b180a5: mov r10, r8
    r10 = v4956;

    // 0x140b180a8: shr r10, 0x20
    r10 = t26;

    // 0x140b180ac: shr r10, cl
    r10 = t27;

    // 0x140b180b9: add r11, r9
    r11 = t28;

    // 0x140b180bc: xor r10, r8
    r10 = t29;

    // 0x140b180bf: imul r10, rdx
    r10 = t30;

    // 0x140b180c3: xor r10, rsi
    r10 = t31;

    // 0x140b180d0: xor rdx, r10
    rdx = t32;

    // 0x140b180dd: mov r9, r12
    r9 = v4836;

    // 0x140b180e0: xor r9, r8
    r9 = t33;

    // 0x140b180e3: imul r9, r8
    r9 = t34;

    // 0x140b180e7: mov rcx, r9
    rcx = v5033;

    // 0x140b180ea: shr rcx, 0x3c
    rcx = t35;

    // 0x140b180ee: mov r10, r9
    r10 = v5033;

    // 0x140b180f1: shr r10, 0x20
    r10 = t36;

    // 0x140b180f5: shr r10, cl
    r10 = t37;

    // 0x140b180f8: xor r10, r9
    r10 = t38;

    // 0x140b180fb: imul r10, r8
    r10 = t39;

    // 0x140b180ff: xor r10, rsi
    r10 = t40;

    // 0x140b1810c: xor rcx, r10
    rcx = t41;

    // 0x140b18112: or rcx, rdx
    rcx = t42;

    // 0x140b18115: sete r9b
    r9 = t43;

    // 0x140b18123: mov r8, r12
    r8 = v4836;

    // 0x140b18126: xor r8, rdx
    r8 = t44;

    // 0x140b18129: imul r8, rdx
    r8 = t45;

    // 0x140b1812d: mov rcx, r8
    rcx = v5116;

    // 0x140b18130: shr rcx, 0x3c
    rcx = t46;

    // 0x140b18134: mov r10, r8
    r10 = v5116;

    // 0x140b18137: shr r10, 0x20
    r10 = t47;

    // 0x140b1813b: shr r10, cl
    r10 = t48;

    // 0x140b1813e: xor r10, r8
    r10 = t49;

    // 0x140b18141: imul r10, rdx
    r10 = t50;

    // 0x140b18145: xor r10, rsi
    r10 = t51;

    // 0x140b18157: sete dl
    rdx = t52;

    // 0x140b1815a: mov r8, rdx
    r8 = v5180;

    // 0x140b18176: mov rsi, rcx
    rsi = v5186;

    // 0x140b18179: mov r10, rcx
    r10 = v5186;

    // 0x140b1817c: xor rsi, rdx
    rsi = v5190;

    // 0x140b18183: mov rcx, rsi
    rcx = v5203;

    // 0x140b1818a: mov r14, rsi
    r14 = v5203;

    // 0x140b18194: and r8d, r9d
    r8 = t53;

    // 0x140b181af: mov r9, r10
    r9 = v5194;

    // 0x140b181b2: mov r15, r10
    r15 = v5194;

    // 0x140b181b5: xor r9, rdx
    r9 = v5262;

    // 0x140b181bc: mov rcx, r9
    rcx = v5275;

    // 0x140b181c3: mov rsi, r9
    rsi = v5275;

    // 0x140b181e4: mov rbx, rcx
    rbx = v5324;

    // 0x140b181f8: mov r9, r10
    r9 = v5194;

    // 0x140b181fb: xor r9, rdx
    r9 = v5344;

    // 0x140b18202: mov rcx, r9
    rcx = v5355;

    // 0x140b18209: mov r10, r9
    r10 = v5355;

    // 0x140b18231: imul r11, r8
    r11 = t54;

    // 0x140b18235: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3955;

    // 0x140b18243: mov r12, rcx
    r12 = v5426;

    // 0x140b18246: mov r8, qword ptr [rbp - 0x30]
    r8 = v3959;

    // 0x140b1825b: sub r9, r11
    r9 = t55;

    // 0x140b18262: mov rcx, rbx
    rcx = v5331;

    // 0x140b18275: mov rbx, r15
    rbx = v5266;

    // 0x140b1827f: mov r14, r15
    r14 = v5266;

    // 0x140b18282: xor r14, r10
    r14 = v5490;

    // 0x140b18289: mov rcx, r14
    rcx = v5514;

    // 0x140b18290: mov r15, r14
    r15 = v5514;

    // 0x140b182a6: mov rdi, r8
    rdi = v5445;

    // 0x140b182d1: mov r8, rcx
    r8 = v5603;

    // 0x140b182e2: mov rdx, rbx
    rdx = v5492;

    // 0x140b182e5: xor rdx, rax
    rdx = v5623;

    // 0x140b182ec: mov rcx, rdx
    rcx = v5634;

    // 0x140b182f3: mov rdi, rdx
    rdi = v5634;

    // 0x140b1830e: add r9, r11
    r9 = v5422;

    // 0x140b18311: mov rax, rdi
    rax = v5674;

    // 0x140b18314: sub rax, r9
    rax = t56;

    // 0x140b18321: add r15, rax
    r15 = t57;

    // 0x140b1832e: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4426;

    // 0x140b18332: mov rsi, rdi
    rsi = v5722;

    // 0x140b1833c: mov rcx, rsi
    rcx = v5733;

    // 0x140b18343: mov rdx, rsi
    rdx = v5733;

    // 0x140b18351: add r15, r9
    r15 = v5692;

    // 0x140b18365: mov rsi, rdi
    rsi = v5722;

    // 0x140b18368: mov r10, rdi
    r10 = v5722;

    // 0x140b18372: mov rcx, rsi
    rcx = v5798;

    // 0x140b18379: mov rdi, rsi
    rdi = v5798;

    // 0x140b1838a: mov r8, qword ptr [rbp - 0x10]
    r8 = v2882;

    // 0x140b18394: mov r14, r12
    r14 = v5443;

    // 0x140b18397: mov rax, r15
    rax = v5766;

    // 0x140b1839a: neg rax
    rax = t58;

    // 0x140b183a7: sub rbx, r15
    rbx = t59;

    // 0x140b183db: mov r9, r10
    r9 = v5789;

    // 0x140b183de: mov r11, r10
    r11 = v5789;

    // 0x140b183e8: mov rcx, r9
    rcx = v5937;

    // 0x140b183ef: mov r10, r9
    r10 = v5937;

    // 0x140b1842b: mov r9, r11
    r9 = v5928;

    // 0x140b18435: mov rcx, r9
    rcx = v6033;

    // 0x140b1843c: mov r10, r9
    r10 = v6033;

    // 0x140b18485: mov rdi, r11
    rdi = v5928;

    // 0x140b1848f: mov rcx, rdi
    rcx = v6141;

    // 0x140b18496: mov r8, rdi
    r8 = v6141;

    // 0x140b184b1: mov rcx, rax
    rcx = v5853;

    // 0x140b184b4: sub rcx, rbx
    rcx = v6199;

    // 0x140b184c4: add rsi, rcx
    rsi = t60;

    // 0x140b184cb: sub rax, rbx
    rax = v5853;

    // 0x140b184ce: sub rax, rsi
    rax = v6231;

    // 0x140b184db: mov r10, qword ptr [rbp - 0x110]
    r10 = v3097;

    // 0x140b184e2: mov r13, r10
    r13 = v6249;

    // 0x140b184e5: xor r13, r9
    r13 = t61;

    // 0x140b184e8: imul r13, r9
    r13 = t62;

    // 0x140b184ec: mov rcx, r13
    rcx = v6260;

    // 0x140b184ef: shr rcx, 0x3c
    rcx = t63;

    // 0x140b184f3: mov rdi, r13
    rdi = v6260;

    // 0x140b184f6: shr rdi, 0x20
    rdi = t64;

    // 0x140b184fa: shr rdi, cl
    rdi = t65;

    // 0x140b18507: add r8, rax
    r8 = t66;

    // 0x140b1850a: xor rdi, r13
    rdi = t67;

    // 0x140b1850d: imul rdi, r9
    rdi = t68;

    // 0x140b1851b: mov r13, r10
    r13 = v6249;

    // 0x140b1851e: xor r13, r9
    r13 = t69;

    // 0x140b18521: imul r13, r9
    r13 = t70;

    // 0x140b18525: mov rcx, r13
    rcx = v6321;

    // 0x140b18528: shr rcx, 0x3c
    rcx = t71;

    // 0x140b1852c: mov rdx, r13
    rdx = v6321;

    // 0x140b1852f: shr rdx, 0x20
    rdx = t72;

    // 0x140b18533: shr rdx, cl
    rdx = t73;

    // 0x140b18536: xor rdx, r13
    rdx = t74;

    // 0x140b18539: imul rdx, r9
    rdx = t75;

    // 0x140b1853d: xor rdi, rdx
    rdi = t76;

    // 0x140b1854a: xor r9, rdi
    r9 = t77;

    // 0x140b18557: mov rax, r10
    rax = v6249;

    // 0x140b1855a: xor rax, rdi
    rax = t78;

    // 0x140b1855d: imul rax, rdi
    rax = t79;

    // 0x140b18561: mov rcx, rax
    rcx = v6388;

    // 0x140b18564: shr rcx, 0x3c
    rcx = t80;

    // 0x140b18568: mov r13, rax
    r13 = v6388;

    // 0x140b1856b: shr r13, 0x20
    r13 = t81;

    // 0x140b1856f: shr r13, cl
    r13 = t82;

    // 0x140b18572: xor r13, rax
    r13 = t83;

    // 0x140b18575: imul r13, rdi
    r13 = t84;

    // 0x140b18579: xor r13, rdx
    r13 = t85;

    // 0x140b18586: xor rax, r13
    rax = t86;

    // 0x140b18589: mov r11, r14
    r11 = v5849;

    // 0x140b1858f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2848;

    // 0x140b185a1: or rax, r9
    rax = t87;

    // 0x140b185a4: sete al
    rax = t88;

    // 0x140b185a7: and al, dil
    rax = t89;

    // 0x140b185b4: mov r9, r10
    r9 = v6249;

    // 0x140b185b7: xor r9, rdi
    r9 = t90;

    // 0x140b185ba: imul r9, rdi
    r9 = t91;

    // 0x140b185be: mov rcx, r9
    rcx = v6501;

    // 0x140b185c1: shr rcx, 0x3c
    rcx = t92;

    // 0x140b185c5: mov r13, r9
    r13 = v6501;

    // 0x140b185c8: shr r13, 0x20
    r13 = t93;

    // 0x140b185cc: shr r13, cl
    r13 = t94;

    // 0x140b185cf: xor r13, r9
    r13 = t95;

    // 0x140b185d2: imul r13, rdi
    r13 = t96;

    // 0x140b185d6: xor r13, rdx
    r13 = t97;

    // 0x140b185eb: sete cl
    rcx = t98;

    // 0x140b185f3: mov r14, rcx
    r14 = v6564;

    // 0x140b18600: mov r9, r10
    r9 = v6249;

    // 0x140b18603: xor r9, rax
    r9 = t99;

    // 0x140b18606: imul r9, rax
    r9 = t100;

    // 0x140b1860a: mov rcx, r9
    rcx = v6584;

    // 0x140b1860d: shr rcx, 0x3c
    rcx = t101;

    // 0x140b18611: mov rdi, r9
    rdi = v6584;

    // 0x140b18614: shr rdi, 0x20
    rdi = t102;

    // 0x140b18618: shr rdi, cl
    rdi = t103;

    // 0x140b1861b: xor rdi, r9
    rdi = t104;

    // 0x140b1861e: imul rdi, rax
    rdi = t105;

    // 0x140b18622: xor rdi, rdx
    rdi = t106;

    // 0x140b18625: sub rdi, r15
    rdi = t107;

    // 0x140b18628: sub rdi, rbx
    rdi = v6631;

    // 0x140b1862b: sub rdi, r8
    rdi = v6639;

    // 0x140b1862e: sub rdi, rsi
    rdi = v6647;

    // 0x140b1863b: add rax, rdi
    rax = t108;

    // 0x140b1863e: add r15, qword ptr [rbp - 0xb8]
    r15 = t109;

    // 0x140b18645: add r15, rbx
    r15 = v6673;

    // 0x140b18648: add r15, rsi
    r15 = v6681;

    // 0x140b1864b: add r15, r8
    r15 = v6689;

    // 0x140b18658: add rcx, r15
    rcx = t110;

    // 0x140b18666: add rcx, rax
    rcx = v6707;

    // 0x140b1866d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2807;

    // 0x140b18671: mov r8, qword ptr [rbp - 0x88]
    r8 = v3030;

    // 0x140b18678: sub rdi, r8
    rdi = t111;

    // 0x140b1867b: mov rax, qword ptr [rbp - 0x30]
    rax = v5603;

    // 0x140b1867f: or rax, qword ptr [rbp - 0x18]
    rax = v5447;

    // 0x140b1868c: mov r11, qword ptr [rbp - 0x108]
    r11 = v3604;

    // 0x140b18696: mov rdx, rax
    rdx = v6763;

    // 0x140b186ab: lea rsi, [r8 + rdx]
    rsi = v6751;

    // 0x140b186af: sub r11, rsi
    r11 = t112;

    // 0x140b186b2: mov r9, qword ptr [rbp - 0x28]
    r9 = v5871;

    // 0x140b186ba: add rdx, r11
    rdx = v6820;

    // 0x140b186bd: sub rdi, rdx
    rdi = v6753;

    // 0x140b186c0: sub rcx, rsi
    rcx = t113;

    // 0x140b186c3: sub rcx, r11
    rcx = v6840;

    // 0x140b186c6: add r11, rsi
    r11 = v6808;

    // 0x140b186d1: mov rdx, rdi
    rdx = v6832;

    // 0x140b186d4: sub rdx, rcx
    rdx = v6879;

    // 0x140b186d7: add r11, rcx
    r11 = v6856;

    // 0x140b186da: or r14, qword ptr [rbp - 0x10]
    r14 = v6457;

    // 0x140b186e2: add r11, rdx
    r11 = v6889;

    // 0x140b186e5: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3084;

    // 0x140b186ec: mov rcx, rdx
    rcx = v6916;

    // 0x140b186ef: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3017;

    // 0x140b186f6: sub rcx, rsi
    rcx = t114;

    // 0x140b18707: imul r10, rdx
    r10 = t115;

    // 0x140b1870b: sub r10, rsi
    r10 = t116;

    // 0x140b1870e: sub r10, rcx
    r10 = v6940;

    // 0x140b18715: add r10, rcx
    r10 = v6930;

    // 0x140b18718: add rsi, r10
    rsi = v6920;

    // 0x140b18722: add r10, rsi
    r10 = v6968;

    // 0x140b18725: mov rcx, qword ptr [rbp - 0x90]
    rcx = v5911;

    // 0x140b1872f: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6000;

    // 0x140b18733: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2912;

    // 0x140b18747: mov r13, qword ptr [rbp - 0x128]
    r13 = v3178;

    // 0x140b1874e: mov rcx, r8
    rcx = v6751;

    // 0x140b18751: sub rcx, r13
    rcx = v7041;

    // 0x140b18758: or r12, r14
    r12 = v7051;

    // 0x140b1875b: imul r12, rcx
    r12 = v7043;

    // 0x140b1875f: mov rdi, qword ptr [rbp - 0x100]
    rdi = v4481;

    // 0x140b18766: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5266;

    // 0x140b18774: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3056;

    // 0x140b1879b: add rcx, rdx
    rcx = v7080;

    // 0x140b1879e: mov rax, r9
    rax = v7094;

    // 0x140b187a1: sub rax, rdx
    rax = t117;

    // 0x140b187ae: mov rdx, qword ptr [rbp - 0x70]
    rdx = v4426;

    // 0x140b187b6: lea r15, [rax + rdx]
    r15 = t118;

    // 0x140b187ba: add r8, rax
    r8 = t119;

    // 0x140b187bd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5871;

    // 0x140b187c5: add rcx, r15
    rcx = v7098;

    // 0x140b187c8: sub r8, r15
    r8 = v7126;

    // 0x140b187cb: sub r9, r15
    r9 = v7094;

    // 0x140b187ce: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6123;

    // 0x140b187d6: add rcx, r8
    rcx = v7140;

    // 0x140b187d9: sub r9, r8
    r9 = v7156;

    // 0x140b187e0: mov r15, r14
    r15 = v6897;

    // 0x140b187e7: add r9, rcx
    r9 = v7170;

    // 0x140b187ea: add rbx, rdi
    rbx = v7064;

    // 0x140b187f7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3842;

    // 0x140b1880c: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3069;

    // 0x140b18813: lea r8, [rbx + rcx]
    r8 = v7211;

    // 0x140b18817: sub rax, rcx
    rax = v7239;

    // 0x140b1881a: sub rdi, rcx
    rdi = v7249;

    // 0x140b18821: mov r14, rsi
    r14 = v7164;

    // 0x140b18824: add r8, rax
    r8 = v7257;

    // 0x140b18827: sub rdi, rax
    rdi = v7267;

    // 0x140b1882e: add rdi, r8
    rdi = v7281;

    // 0x140b18835: mov rax, qword ptr [rbp - 0xd0]
    rax = v5579;

    // 0x140b18843: add r12, r13
    r12 = v7060;

    // 0x140b18854: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3071;

    // 0x140b1888a: mov rax, rbx
    rax = v7392;

    // 0x140b18891: add rax, r8
    rax = v7343;

    // 0x140b188aa: add rcx, rbx
    rcx = v7412;

    // 0x140b188ad: add rsi, rbx
    rsi = v7412;

    // 0x140b188b4: add rax, rcx
    rax = v7442;

    // 0x140b188b7: mov rdx, rsi
    rdx = v7434;

    // 0x140b188ba: sub rdx, rcx
    rdx = v7454;

    // 0x140b188bd: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6897;

    // 0x140b188c5: add rdx, rax
    rdx = v7446;

    // 0x140b188cc: mov rax, rcx
    rax = v7464;

    // 0x140b188cf: or rax, qword ptr [rbp - 0xa8]
    rax = v2912;

    // 0x140b188dd: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6000;

    // 0x140b188e5: or rcx, rax
    rcx = v7507;

    // 0x140b188f2: imul rax, rcx
    rax = v7521;

    // 0x140b18903: imul rdi, qword ptr [rbp - 0xa0]
    rdi = v3084;

    // 0x140b18923: mov r14, qword ptr [rbp - 0x50]
    r14 = v3110;

    // 0x140b18927: imul rbx, r14
    rbx = t120;

    // 0x140b1892b: sub rbx, rax
    rbx = t121;

    // 0x140b18938: add rbx, r8
    rbx = t122;

    // 0x140b18940: add rbx, rax
    rbx = v7543;

    // 0x140b18943: mov rax, r14
    rax = v7552;

    // 0x140b18946: sub rax, rbx
    rax = t123;

    // 0x140b1894d: lea r14, [rax + r8]
    r14 = t124;

    // 0x140b18956: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3763;

    // 0x140b18969: mov rdx, rsi
    rdx = v7615;

    // 0x140b1897e: mov rax, qword ptr [rbp - 0x148]
    rax = v3257;

    // 0x140b1898d: or r15, rax
    r15 = v7621;

    // 0x140b1899e: mov rax, qword ptr [rbp - 0x120]
    rax = v2792;

    // 0x140b189a5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v6730;

    // 0x140b189bf: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7301;

    // 0x140b189ca: mov rcx, qword ptr [rbp - 0x48]
    rcx = v7470;

    // 0x140b189df: mov r12, rax
    r12 = v7716;

    // 0x140b18a09: or r15, rax
    r15 = v7849;

    // 0x140b18a0c: sub r8, r14
    r8 = v7566;

    // 0x140b18a0f: mov rax, r8
    rax = v7872;

    // 0x140b18a2a: add r8, qword ptr [rbp - 0x50]
    r8 = t125;

    // 0x140b18a2e: mov r11, qword ptr [rbp - 0x28]
    r11 = v5871;

    // 0x140b18a36: sub rcx, rdx
    rcx = v7898;

    // 0x140b18a39: mov r9, qword ptr [rbp - 0x60]
    r9 = v6123;

    // 0x140b18a41: sub r8, rdx
    r8 = v7906;

    // 0x140b18a44: sub r8, rcx
    r8 = v7934;

    // 0x140b18a4c: add r14, rbx
    r14 = v7580;

    // 0x140b18a4f: add r14, rdx
    r14 = v7954;

    // 0x140b18a52: add r14, rcx
    r14 = v7962;

    // 0x140b18a62: add rax, r8
    rax = v7980;

    // 0x140b18a7e: mov r8, qword ptr [rbp - 0x30]
    r8 = v5603;

    // 0x140b18a86: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6181;

    // 0x140b18a8d: sub rdx, rax
    rdx = v8023;

    // 0x140b18aa1: add rcx, rax
    rcx = v8019;

    // 0x140b18aae: sub rax, rcx
    rax = v8055;

    // 0x140b18ab1: mov r10, qword ptr [rbp - 0x10]
    r10 = v6457;

    // 0x140b18ab9: add rcx, qword ptr [rbp - 0xb8]
    rcx = v2794;

    // 0x140b18acd: add rdx, rax
    rdx = v8081;

    // 0x140b18ae2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5233;

    // 0x140b18ae9: imul rax, rcx
    rax = t126;

    // 0x140b18af7: imul rsi, rcx
    rsi = t127;

    // 0x140b18b05: lea rdx, [rsi + rcx]
    rdx = t128;

    // 0x140b18b0e: sub rsi, rdx
    rsi = v8118;

    // 0x140b18b1b: add rdi, rsi
    rdi = t129;

    // 0x140b18b22: sub rsi, rdi
    rsi = v8130;

    // 0x140b18b2f: add r8, rsi
    r8 = t130;

    // 0x140b18b36: sub rsi, r8
    rsi = v8152;

    // 0x140b18b39: add rcx, rsi
    rcx = t131;

    // 0x140b18b40: sub rsi, rcx
    rsi = v8174;

    // 0x140b18b4d: add r9, rsi
    r9 = t132;

    // 0x140b18b54: sub rsi, r9
    rsi = v8194;

    // 0x140b18b61: add r10, rsi
    r10 = t133;

    // 0x140b18b6c: add rax, qword ptr [rbp - 0xb0]
    rax = t134;

    // 0x140b18b73: add rax, rdx
    rax = v8238;

    // 0x140b18b76: add rax, rdi
    rax = v8246;

    // 0x140b18b79: add rax, r8
    rax = v8254;

    // 0x140b18b7c: add rax, rcx
    rax = v8262;

    // 0x140b18b7f: add rax, r9
    rax = v8270;

    // 0x140b18b82: add rax, r10
    rax = v8278;

    // 0x140b18b8f: add rcx, rax
    rcx = t135;

    // 0x140b18b92: add rcx, qword ptr [rbp - 0x20]
    rcx = t136;

    // 0x140b18b9d: pop rbp
    rbp = v2057;

    // 0x14039f997: mov rsp, r12
    rsp = v7814;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6908;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6988;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7329;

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
    r9 = v7203;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7775;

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
    r10 = v7788;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7537;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7988;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14039f9a7: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t137;
    *(uint8_t*)0x7fff001fee4e = t138;
    *(uint8_t*)0x7fff001fee4d = t139;
    *(uint8_t*)0x7fff001fee4c = t140;
    *(uint8_t*)0x7fff001fee4b = t141;
    *(uint8_t*)0x7fff001fee4a = t142;
    *(uint8_t*)0x7fff001fee49 = t143;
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
    *(uint8_t*)0x7fff001fee77 = t144;
    *(uint8_t*)0x7fff001fee76 = t145;
    *(uint8_t*)0x7fff001fee75 = t146;
    *(uint8_t*)0x7fff001fee74 = t147;
    *(uint8_t*)0x7fff001fee73 = t148;
    *(uint8_t*)0x7fff001fee72 = t149;
    *(uint8_t*)0x7fff001fee71 = t150;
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
    *(uint8_t*)0x7fff001fee97 = t151;
    *(uint8_t*)0x7fff001fee96 = t152;
    *(uint8_t*)0x7fff001fee95 = t153;
    *(uint8_t*)0x7fff001fee94 = t154;
    *(uint8_t*)0x7fff001fee93 = t155;
    *(uint8_t*)0x7fff001fee92 = t156;
    *(uint8_t*)0x7fff001fee91 = t157;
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
    *(uint8_t*)0x7fff001feecf = t158;
    *(uint8_t*)0x7fff001feece = t159;
    *(uint8_t*)0x7fff001feecd = t160;
    *(uint8_t*)0x7fff001feecc = t161;
    *(uint8_t*)0x7fff001feecb = t162;
    *(uint8_t*)0x7fff001feeca = t163;
    *(uint8_t*)0x7fff001feec9 = t164;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t165;
    *(uint8_t*)0x7fff001fee26 = t166;
    *(uint8_t*)0x7fff001fee25 = t167;
    *(uint8_t*)0x7fff001fee24 = t168;
    *(uint8_t*)0x7fff001fee23 = t169;
    *(uint8_t*)0x7fff001fee22 = t170;
    *(uint8_t*)0x7fff001fee21 = t171;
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
    *(uint8_t*)0x7fff001fef2f = t172;
    *(uint8_t*)0x7fff001fef2e = t173;
    *(uint8_t*)0x7fff001fef2d = t174;
    *(uint8_t*)0x7fff001fef2c = t175;
    *(uint8_t*)0x7fff001fef2b = t176;
    *(uint8_t*)0x7fff001fef2a = t177;
    *(uint8_t*)0x7fff001fef29 = t178;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t179;
    *(uint8_t*)0x7fff001fef3e = t180;
    *(uint8_t*)0x7fff001fef3d = t181;
    *(uint8_t*)0x7fff001fef3c = t182;
    *(uint8_t*)0x7fff001fef3b = t183;
    *(uint8_t*)0x7fff001fef3a = t184;
    *(uint8_t*)0x7fff001fef39 = t185;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t186;
    *(uint8_t*)0x7fff001fef46 = t187;
    *(uint8_t*)0x7fff001fef45 = t188;
    *(uint8_t*)0x7fff001fef44 = t189;
    *(uint8_t*)0x7fff001fef43 = t190;
    *(uint8_t*)0x7fff001fef42 = t191;
    *(uint8_t*)0x7fff001fef41 = t192;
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
    *(uint8_t*)0x7fff001fef67 = t193;
    *(uint8_t*)0x7fff001fef66 = t194;
    *(uint8_t*)0x7fff001fef65 = t195;
    *(uint8_t*)0x7fff001fef64 = t196;
    *(uint8_t*)0x7fff001fef63 = t197;
    *(uint8_t*)0x7fff001fef62 = t198;
    *(uint8_t*)0x7fff001fef61 = t199;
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
    *(uint8_t*)0x7fff001fef97 = t200;
    *(uint8_t*)0x7fff001fef96 = t201;
    *(uint8_t*)0x7fff001fef95 = t202;
    *(uint8_t*)0x7fff001fef94 = t203;
    *(uint8_t*)0x7fff001fef93 = t204;
    *(uint8_t*)0x7fff001fef92 = t205;
    *(uint8_t*)0x7fff001fef91 = t206;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t207;
    *(uint8_t*)0x7fff001fef9e = t208;
    *(uint8_t*)0x7fff001fef9d = t209;
    *(uint8_t*)0x7fff001fef9c = t210;
    *(uint8_t*)0x7fff001fef9b = t211;
    *(uint8_t*)0x7fff001fef9a = t212;
    *(uint8_t*)0x7fff001fef99 = t213;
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
    *(uint8_t*)0x7fff001fefb7 = t214;
    *(uint8_t*)0x7fff001fefb6 = t215;
    *(uint8_t*)0x7fff001fefb5 = t216;
    *(uint8_t*)0x7fff001fefb4 = t217;
    *(uint8_t*)0x7fff001fefb3 = t218;
    *(uint8_t*)0x7fff001fefb2 = t219;
    *(uint8_t*)0x7fff001fefb1 = t220;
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

    // 0x140468e9a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1421ed882: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1421ed893: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b179c2: push rbp
    *(uint8_t*)0x7fff001fee37 = t193;
    *(uint8_t*)0x7fff001fee36 = t194;
    *(uint8_t*)0x7fff001fee35 = t195;
    *(uint8_t*)0x7fff001fee34 = t196;
    *(uint8_t*)0x7fff001fee33 = t197;
    *(uint8_t*)0x7fff001fee32 = t198;
    *(uint8_t*)0x7fff001fee31 = t199;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b179d4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x87;
    *(uint8_t*)0x7fff001fed7e = 0x2a;
    *(uint8_t*)0x7fff001fed7d = 0xff;
    *(uint8_t*)0x7fff001fed7c = 0x73;
    *(uint8_t*)0x7fff001fed7b = 0xb4;
    *(uint8_t*)0x7fff001fed7a = 0x45;
    *(uint8_t*)0x7fff001fed79 = 0xa4;
    *(uint64_t*)0x7fff001fed78 = v2794;

    // 0x140b179e0: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t221;
    *(uint8_t*)0x7fff001fedf6 = t222;
    *(uint8_t*)0x7fff001fedf5 = t223;
    *(uint8_t*)0x7fff001fedf4 = t224;
    *(uint8_t*)0x7fff001fedf3 = t225;
    *(uint8_t*)0x7fff001fedf2 = t226;
    *(uint8_t*)0x7fff001fedf1 = t227;
    *(uint64_t*)0x7fff001fedf0 = v2807;

    // 0x140b17a05: cmp r13, rax
    *(bytes<0>*)<sym> = 0x86bf4ca70485fb92;

    // 0x140b17a0e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2848;

    // 0x140b17a26: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe0fea204f9ed67e4;

    // 0x140b17a2c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2882;

    // 0x140b17a3d: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe0fea204f9ed67e3;

    // 0x140b17a44: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v2912;

    // 0x140b17a5b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2929;

    // 0x140b17a79: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x140b17a80: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2792;

    // 0x140b17a8b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t228;
    *(uint8_t*)0x7fff001fed9e = t229;
    *(uint8_t*)0x7fff001fed9d = t230;
    *(uint8_t*)0x7fff001fed9c = t231;
    *(uint8_t*)0x7fff001fed9b = t232;
    *(uint8_t*)0x7fff001fed9a = t233;
    *(uint8_t*)0x7fff001fed99 = t234;
    *(uint64_t*)0x7fff001fed98 = v3017;

    // 0x140b17a96: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t235;
    *(uint8_t*)0x7fff001fedae = t236;
    *(uint8_t*)0x7fff001fedad = t237;
    *(uint8_t*)0x7fff001fedac = t238;
    *(uint8_t*)0x7fff001fedab = t239;
    *(uint8_t*)0x7fff001fedaa = t240;
    *(uint8_t*)0x7fff001feda9 = t241;
    *(uint64_t*)0x7fff001feda8 = v3030;

    // 0x140b17aa4: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3043;

    // 0x140b17ab2: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t242;
    *(uint8_t*)0x7fff001fecfe = t243;
    *(uint8_t*)0x7fff001fecfd = t244;
    *(uint8_t*)0x7fff001fecfc = t245;
    *(uint8_t*)0x7fff001fecfb = t246;
    *(uint8_t*)0x7fff001fecfa = t247;
    *(uint8_t*)0x7fff001fecf9 = t248;
    *(uint64_t*)0x7fff001fecf8 = v3056;

    // 0x140b17ac7: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3071;

    // 0x140b17ad2: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t249;
    *(uint8_t*)0x7fff001fed96 = t250;
    *(uint8_t*)0x7fff001fed95 = t251;
    *(uint8_t*)0x7fff001fed94 = t252;
    *(uint8_t*)0x7fff001fed93 = t253;
    *(uint8_t*)0x7fff001fed92 = t254;
    *(uint8_t*)0x7fff001fed91 = t255;
    *(uint64_t*)0x7fff001fed90 = v3084;

    // 0x140b17ae0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t256;
    *(uint8_t*)0x7fff001fed26 = t257;
    *(uint8_t*)0x7fff001fed25 = t258;
    *(uint8_t*)0x7fff001fed24 = t259;
    *(uint8_t*)0x7fff001fed23 = t260;
    *(uint8_t*)0x7fff001fed22 = t261;
    *(uint8_t*)0x7fff001fed21 = t262;
    *(uint64_t*)0x7fff001fed20 = v3097;

    // 0x140b17aee: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t263;
    *(uint8_t*)0x7fff001fede6 = t264;
    *(uint8_t*)0x7fff001fede5 = t265;
    *(uint8_t*)0x7fff001fede4 = t266;
    *(uint8_t*)0x7fff001fede3 = t267;
    *(uint8_t*)0x7fff001fede2 = t268;
    *(uint8_t*)0x7fff001fede1 = t269;
    *(uint64_t*)0x7fff001fede0 = v3110;

    // 0x140b17b3b: mov dword ptr [rbp - 0x58], eax
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x140b17b52: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v3069;

    // 0x140b17b5d: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3178;

    // 0x140b17b6a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3257;

    // 0x140b17b74: mov dword ptr [rbp - 0x54], ebx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x140b17b80: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b17b97: cmp esi, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b17bb3: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3377;

    // 0x140b17bbd: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b17bc2: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b17bd3: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b17c08: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fece0 = v3486;

    // 0x140b17c83: mov qword ptr [r8 + rcx], rax
    *(uint64_t*)0x7fff001fece0 = v3561;

    // 0x140b17c8a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0xb8;
    *(uint8_t*)0x7fff001fed2e = 0xb7;
    *(uint8_t*)0x7fff001fed2d = 0x3;
    *(uint8_t*)0x7fff001fed2c = 0x41;
    *(uint8_t*)0x7fff001fed2b = 0xd;
    *(uint8_t*)0x7fff001fed2a = 0xd6;
    *(uint8_t*)0x7fff001fed29 = 0x5e;
    *(uint64_t*)0x7fff001fed28 = v3604;

    // 0x140b17d09: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3763;

    // 0x140b17d4b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x1;
    *(uint8_t*)0x7fff001fed1a = 0x50;
    *(uint8_t*)0x7fff001fed19 = 0x1c;
    *(uint64_t*)0x7fff001fed18 = v3842;

    // 0x140b17d5c: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3842;

    // 0x140b17da1: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5de4d46a4459c83;

    // 0x140b17da4: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x140b17db2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf5de4d46a4459c84;

    // 0x140b17dc0: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3959;

    // 0x140b17e9a: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b17ea0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x46edfb6;

    // 0x140b17ed0: cmp ecx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b17ee5: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x8b65c30;

    // 0x140b17ef6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x1;
    *(uint8_t*)0x7fff001fedc2 = 0x50;
    *(uint8_t*)0x7fff001fedc1 = 0x1c;
    *(uint64_t*)0x7fff001fedc0 = v4426;

    // 0x140b17f1d: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x45;
    *(uint8_t*)0x7fff001fed36 = 0x8b;
    *(uint8_t*)0x7fff001fed35 = 0x65;
    *(uint8_t*)0x7fff001fed34 = 0xc3;
    *(uint8_t*)0x7fff001fed33 = 0x4;
    *(uint8_t*)0x7fff001fed32 = 0x6e;
    *(uint8_t*)0x7fff001fed31 = 0xdf;
    *(uint64_t*)0x7fff001fed30 = v4481;

    // 0x140b17f2e: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x61;
    *(uint8_t*)0x7fff001fedce = 0x31;
    *(uint8_t*)0x7fff001fedcd = 0xea;
    *(uint8_t*)0x7fff001fedcc = 0xd1;
    *(uint8_t*)0x7fff001fedcb = 0x66;
    *(uint8_t*)0x7fff001fedca = 0xf0;
    *(uint8_t*)0x7fff001fedc9 = 0x71;
    *(uint64_t*)0x7fff001fedc8 = v3955;

    // 0x140b17f61: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001ff00f = 0x45;
    *(uint8_t*)0x7fff001ff00e = 0x8b;
    *(uint8_t*)0x7fff001ff00d = 0x65;
    *(uint8_t*)0x7fff001ff00c = 0xc3;
    *(uint8_t*)0x7fff001ff00b = 0x4;
    *(uint8_t*)0x7fff001ff00a = 0x6e;
    *(uint8_t*)0x7fff001ff009 = 0xdf;
    *(uint64_t*)0x7fff001ff008 = v4551;

    // 0x140b17fc5: cmp rsi, 0x1c
    *(bytes<0>*)<sym> = t270;

    // 0x140b17fc9: adc eax, 0
    *(bytes<0>*)<sym> = t271;

    // 0x140b18013: cmp edx, esi
    *(bytes<0>*)<sym> = 0x3880;

    // 0x140b1801a: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x1c40;

    // 0x140b18154: cmp r10, rcx
    *(bytes<0>*)<sym> = t272;

    // 0x140b18194: and r8d, r9d
    *(bytes<0>*)<sym> = t273;

    // 0x140b18197: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t274;
    *(uint8_t*)0x7fff001fed3e = t275;
    *(uint8_t*)0x7fff001fed3d = t276;
    *(uint8_t*)0x7fff001fed3c = t277;
    *(uint8_t*)0x7fff001fed3b = t278;
    *(uint8_t*)0x7fff001fed3a = t279;
    *(uint8_t*)0x7fff001fed39 = t280;
    *(uint64_t*)0x7fff001fed38 = v5233;

    // 0x140b181e7: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x50;
    *(uint8_t*)0x7fff001fed4e = 0x8b;
    *(uint8_t*)0x7fff001fed4d = 0x3d;
    *(uint8_t*)0x7fff001fed4c = 0x6c;
    *(uint8_t*)0x7fff001fed4b = 0x78;
    *(uint8_t*)0x7fff001fed4a = 0x1b;
    *(uint8_t*)0x7fff001fed49 = 0xe7;
    *(uint64_t*)0x7fff001fed48 = v5324;

    // 0x140b1822a: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = 0xbd;
    *(uint8_t*)0x7fff001fed56 = 0xdb;
    *(uint8_t*)0x7fff001fed55 = 0xce;
    *(uint8_t*)0x7fff001fed54 = 0x60;
    *(uint8_t*)0x7fff001fed53 = 0x96;
    *(uint8_t*)0x7fff001fed52 = 0x60;
    *(uint8_t*)0x7fff001fed51 = 0x58;
    *(uint64_t*)0x7fff001fed50 = v5404;

    // 0x140b1823e: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xfe;

    // 0x140b1824d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5447;

    // 0x140b18278: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5266;

    // 0x140b1829a: mov dword ptr [r13 + rax], edi
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x140b182bc: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xd3;
    *(uint8_t*)0x7fff001fed66 = 0x51;
    *(uint8_t*)0x7fff001fed65 = 0x90;
    *(uint8_t*)0x7fff001fed64 = 0xa3;
    *(uint8_t*)0x7fff001fed63 = 0xaa;
    *(uint8_t*)0x7fff001fed62 = 0xe2;
    *(uint8_t*)0x7fff001fed61 = 0xcc;
    *(uint64_t*)0x7fff001fed60 = v5579;

    // 0x140b182d4: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5603;

    // 0x140b18307: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xa6;
    *(uint8_t*)0x7fff001fed46 = 0x41;
    *(uint8_t*)0x7fff001fed45 = 0xd6;
    *(uint8_t*)0x7fff001fed44 = 0xf6;
    *(uint8_t*)0x7fff001fed43 = 0x85;
    *(uint8_t*)0x7fff001fed42 = 0xe1;
    *(uint8_t*)0x7fff001fed41 = 0x3e;
    *(uint64_t*)0x7fff001fed40 = v5674;

    // 0x140b183ad: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5871;

    // 0x140b183ca: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5911;

    // 0x140b18416: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6000;

    // 0x140b1845f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xff77828b95e8eb3b;

    // 0x140b18466: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6104;

    // 0x140b184aa: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0xb9;
    *(uint8_t*)0x7fff001fed5e = 0x10;
    *(uint8_t*)0x7fff001fed5d = 0x8f;
    *(uint8_t*)0x7fff001fed5c = 0x44;
    *(uint8_t*)0x7fff001fed5b = 0x62;
    *(uint8_t*)0x7fff001fed5a = 0xbe;
    *(uint8_t*)0x7fff001fed59 = 0xc5;
    *(uint64_t*)0x7fff001fed58 = v6181;

    // 0x140b18599: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6457;

    // 0x140b185e3: cmp r13, rcx
    *(bytes<0>*)<sym> = t281;

    // 0x140b1865b: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6571;

    // 0x140b18669: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t282;
    *(uint8_t*)0x7fff001fee16 = t283;
    *(uint8_t*)0x7fff001fee15 = t284;
    *(uint8_t*)0x7fff001fee14 = t285;
    *(uint8_t*)0x7fff001fee13 = t286;
    *(uint8_t*)0x7fff001fee12 = t287;
    *(uint8_t*)0x7fff001fee11 = t288;
    *(uint64_t*)0x7fff001fee10 = v6730;

    // 0x140b186c9: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6123;

    // 0x140b187e3: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6897;

    // 0x140b18831: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x45;
    *(uint8_t*)0x7fff001fedfe = 0x8b;
    *(uint8_t*)0x7fff001fedfd = 0x65;
    *(uint8_t*)0x7fff001fedfc = 0xc3;
    *(uint8_t*)0x7fff001fedfb = 0x4;
    *(uint8_t*)0x7fff001fedfa = 0x6e;
    *(uint8_t*)0x7fff001fedf9 = 0xdf;
    *(uint64_t*)0x7fff001fedf8 = v7301;

    // 0x140b188c8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7470;

    // 0x140b18949: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t289;
    *(uint8_t*)0x7fff001fede6 = t290;
    *(uint8_t*)0x7fff001fede5 = t291;
    *(uint8_t*)0x7fff001fede4 = t292;
    *(uint8_t*)0x7fff001fede3 = t293;
    *(uint8_t*)0x7fff001fede2 = t294;
    *(uint8_t*)0x7fff001fede1 = t295;
    *(uint64_t*)0x7fff001fede0 = v7590;

    // 0x140b18973: cmp dword ptr [rbp - 0x58], r15d
    *(bytes<0>*)<sym> = 0xffffffce;

    // 0x140b1899b: cmp dword ptr [rbp - 0x54], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b189a9: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t296;
    *(uint8_t*)0x7fff001fee46 = t297;
    *(uint8_t*)0x7fff001fee45 = t298;
    *(uint8_t*)0x7fff001fee44 = t299;
    *(uint8_t*)0x7fff001fee43 = t300;
    *(uint8_t*)0x7fff001fee42 = t301;
    *(uint8_t*)0x7fff001fee41 = t302;
    *(uint64_t*)0x7fff001fee40 = v7718;

    // 0x140b189ac: mov qword ptr [rax + 8], r11
    *(uint8_t*)0x7fff001fee4f = t303;
    *(uint8_t*)0x7fff001fee4e = t304;
    *(uint8_t*)0x7fff001fee4d = t305;
    *(uint8_t*)0x7fff001fee4c = t306;
    *(uint8_t*)0x7fff001fee4b = t307;
    *(uint8_t*)0x7fff001fee4a = t308;
    *(uint8_t*)0x7fff001fee49 = t309;
    *(uint64_t*)0x7fff001fee48 = v6908;

    // 0x140b189b0: mov qword ptr [rax + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t310;
    *(uint8_t*)0x7fff001fee76 = t311;
    *(uint8_t*)0x7fff001fee75 = t312;
    *(uint8_t*)0x7fff001fee74 = t313;
    *(uint8_t*)0x7fff001fee73 = t314;
    *(uint8_t*)0x7fff001fee72 = t315;
    *(uint8_t*)0x7fff001fee71 = t316;
    *(uint64_t*)0x7fff001fee70 = v6988;

    // 0x140b189b4: mov qword ptr [rax + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t317;
    *(uint8_t*)0x7fff001fee96 = t318;
    *(uint8_t*)0x7fff001fee95 = t319;
    *(uint8_t*)0x7fff001fee94 = t320;
    *(uint8_t*)0x7fff001fee93 = t321;
    *(uint8_t*)0x7fff001fee92 = t322;
    *(uint8_t*)0x7fff001fee91 = t323;
    *(uint64_t*)0x7fff001fee90 = v7329;

    // 0x140b189b8: mov qword ptr [rax + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t324;
    *(uint8_t*)0x7fff001fef2e = t325;
    *(uint8_t*)0x7fff001fef2d = t326;
    *(uint8_t*)0x7fff001fef2c = t327;
    *(uint8_t*)0x7fff001fef2b = t328;
    *(uint8_t*)0x7fff001fef2a = t329;
    *(uint8_t*)0x7fff001fef29 = t330;
    *(uint64_t*)0x7fff001fef28 = v7203;

    // 0x140b189c3: mov qword ptr [rax + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x45;
    *(uint8_t*)0x7fff001fef36 = 0x8b;
    *(uint8_t*)0x7fff001fef35 = 0x65;
    *(uint8_t*)0x7fff001fef34 = 0xc3;
    *(uint8_t*)0x7fff001fef33 = 0x4;
    *(uint8_t*)0x7fff001fef32 = 0x6e;
    *(uint8_t*)0x7fff001fef31 = 0xdf;
    *(uint64_t*)0x7fff001fef30 = v7775;

    // 0x140b189ce: mov qword ptr [rax + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7788;

    // 0x140b189d8: mov qword ptr [rax + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t331;
    *(uint8_t*)0x7fff001fef96 = t332;
    *(uint8_t*)0x7fff001fef95 = t333;
    *(uint8_t*)0x7fff001fef94 = t334;
    *(uint8_t*)0x7fff001fef93 = t335;
    *(uint8_t*)0x7fff001fef92 = t336;
    *(uint8_t*)0x7fff001fef91 = t337;
    *(uint64_t*)0x7fff001fef90 = v7537;

    // 0x140b189e2: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b18a65: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x10;
    *(uint64_t*)0x7fff001fefb0 = v7988;

    // 0x140b18ad0: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0x38;
    *(uint8_t*)0x7fff001fefdd = 0x28;
    *(uint8_t*)0x7fff001fefdc = 0xd0;
    *(uint8_t*)0x7fff001fefdb = 0x41;
    *(uint8_t*)0x7fff001fefda = 0x6b;
    *(uint8_t*)0x7fff001fefd9 = 0x8;
    *(uint64_t*)0x7fff001fefd8 = v8089;

    // 0x14039f99a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x14039f99f;

    // 0x14039f9a7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x14039f9ab;

    // 0x458b65c3046ef5e4: add byte ptr [rax], al
    *(uint8_t*)0x458b65c3046edfb6 = 0x10;
```
