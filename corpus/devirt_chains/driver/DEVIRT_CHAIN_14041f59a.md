# Devirtualized pseudocode — chain driver_14041f59a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041f59a` |
| seed | `0xb45df9f3fa275067` |
| insns_emulated | `3554` |
| expected_insns | `843` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a7a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 840 |
| raw mem_writes | 6315 |
| stmts after lifting | 2015 |
| constant-only writes before fold | 1241 |
| constant-only writes after fold  | 1241 |
| byte-stores coalesced | 108 |
| stmts killed by DCE | 640 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a7c
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4894 ^ v4890)
    t3 = (v4896 * v4890)
    t4 = (v4907 >> 0x3c)
    t5 = (v4916 >> 0x20)
    t6 = (v4918 >> (zext<64>(extract<7:0>(v4909)) & 0x3f))
    t7 = (v4925 ^ v4903)
    t8 = (v4954 * v4890)
    t9 = (v4967 ^ v4965)
   t10 = (v4971 * v4965)
   t11 = (v4982 >> 0x3c)
   t12 = (v4991 >> 0x20)
   t13 = (v4993 >> (zext<64>(extract<7:0>(v4984)) & 0x3f))
   t14 = (v5000 ^ v4978)
   t15 = (v5007 * v4965)
   t16 = (v4961 ^ v5014)
   t17 = (v5027 ^ v5025)
   t18 = (v5029 * v5025)
   t19 = (v5040 >> 0x3c)
   t20 = (v5049 >> 0x20)
   t21 = (v5051 >> (zext<64>(extract<7:0>(v5042)) & 0x3f))
   t22 = (v5065 ^ v5018)
   t23 = (v5058 ^ v5036)
   t24 = (v5074 * v5025)
   t25 = (v5081 ^ v5014)
   t26 = (v5092 ^ v5085)
   t27 = (v5094 | v5067)
   t28 = concat(0x0, ((v5170 == 1) ? 0x1 : 0x0))
   t29 = (v5178 ^ v5174)
   t30 = (v5180 * v5174)
   t31 = (v5191 >> 0x3c)
   t32 = (v5200 >> 0x20)
   t33 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
   t34 = (v5209 ^ v5187)
   t35 = (v5216 * v5174)
   t36 = (v5223 ^ v5014)
   t37 = concat(0x0, ((v5256 == 1) ? 0x1 : 0x0))
   t38 = (v5264 ^ v5262)
   t39 = (v5266 * v5262)
   t40 = (v5277 >> 0x3c)
   t41 = (v5286 >> 0x20)
   t42 = (v5288 >> (zext<64>(extract<7:0>(v5279)) & 0x3f))
   t43 = (v5295 ^ v5273)
   t44 = (v5322 * v5262)
   t45 = (v5329 ^ v5014)
   t46 = (v5333 - v5101)
   t47 = (v5366 + v5358)
   t48 = zext<?>(v5999)
   t49 = (v6004 | v6002)
   t50 = -(v6006)
   t51 = (v6013 + v6000)
   t52 = (v6021 + 0xfffffff)
   t53 = (v6000 + v6002)
   t54 = concat(0x0, ((v6054 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v6070)
   t56 = (v6096 & v6029)
   t57 = (v6071 << 0x29)
   t58 = (v6120 + v6113)
   t59 = (v6204 - v6206)
   t60 = (v6233 >> 0x6)
   t61 = (v6235 - v6206)
   t62 = (v6352 & v6350)
   t63 = (v6340 & v6350)
   t64 = (v6329 >> 0x21)
   t65 = zext<?>(v6384)
   t66 = zext<?>(v6400)
   t67 = zext<?>(v6424)
   t68 = (v6425 << 0x21)
   t69 = (v6447 - v6440)
   t70 = (v6465 - v6440)
   t71 = (v6488 + v6480)
   t72 = (v7163 * v7161)
   t73 = (v7169 >> 0x20)
   t74 = (v7178 >> 0x3c)
   t75 = (v7171 >> (zext<64>(extract<7:0>(v7180)) & 0x3f))
   t76 = (v7187 ^ v7165)
   t77 = (v7196 * v7161)
   t78 = (v7203 ^ v7157)
   t79 = (v7228 * v7207)
   t80 = -(v7230)
   t81 = (v7246 * v7207)
   t82 = (v7252 ^ v7157)
   t83 = (v7254 ^ v7248)
   t84 = (v7268 * v7207)
   t85 = (v7274 - v7270)
   t86 = extract<63:56>(v2048)
   t87 = extract<55:48>(v2048)
   t88 = extract<47:40>(v2048)
   t89 = extract<39:32>(v2048)
   t90 = extract<31:24>(v2048)
   t91 = extract<23:16>(v2048)
   t92 = extract<15:8>(v2048)
   t93 = extract<63:56>(v2050)
   t94 = extract<55:48>(v2050)
   t95 = extract<47:40>(v2050)
   t96 = extract<39:32>(v2050)
   t97 = extract<31:24>(v2050)
   t98 = extract<23:16>(v2050)
   t99 = extract<15:8>(v2050)
  t100 = extract<63:56>(v2054)
  t101 = extract<55:48>(v2054)
  t102 = extract<47:40>(v2054)
  t103 = extract<39:32>(v2054)
  t104 = extract<31:24>(v2054)
  t105 = extract<23:16>(v2054)
  t106 = extract<15:8>(v2054)
  t107 = extract<63:56>(v2058)
  t108 = extract<55:48>(v2058)
  t109 = extract<47:40>(v2058)
  t110 = extract<39:32>(v2058)
  t111 = extract<31:24>(v2058)
  t112 = extract<23:16>(v2058)
  t113 = extract<15:8>(v2058)
  t114 = extract<63:56>(v2056)
  t115 = extract<55:48>(v2056)
  t116 = extract<47:40>(v2056)
  t117 = extract<39:32>(v2056)
  t118 = extract<31:24>(v2056)
  t119 = extract<23:16>(v2056)
  t120 = extract<15:8>(v2056)
  t121 = extract<63:56>(v2051)
  t122 = extract<55:48>(v2051)
  t123 = extract<47:40>(v2051)
  t124 = extract<39:32>(v2051)
  t125 = extract<31:24>(v2051)
  t126 = extract<23:16>(v2051)
  t127 = extract<15:8>(v2051)
  t128 = extract<63:56>(v2053)
  t129 = extract<55:48>(v2053)
  t130 = extract<47:40>(v2053)
  t131 = extract<39:32>(v2053)
  t132 = extract<31:24>(v2053)
  t133 = extract<23:16>(v2053)
  t134 = extract<15:8>(v2053)
  t135 = extract<63:56>(v2055)
  t136 = extract<55:48>(v2055)
  t137 = extract<47:40>(v2055)
  t138 = extract<39:32>(v2055)
  t139 = extract<31:24>(v2055)
  t140 = extract<23:16>(v2055)
  t141 = extract<15:8>(v2055)
  t142 = extract<63:56>(v2057)
  t143 = extract<55:48>(v2057)
  t144 = extract<47:40>(v2057)
  t145 = extract<39:32>(v2057)
  t146 = extract<31:24>(v2057)
  t147 = extract<23:16>(v2057)
  t148 = extract<15:8>(v2057)
  t149 = extract<63:56>(v2403)
  t150 = extract<55:48>(v2403)
  t151 = extract<47:40>(v2403)
  t152 = extract<39:32>(v2403)
  t153 = extract<31:24>(v2403)
  t154 = extract<23:16>(v2403)
  t155 = extract<15:8>(v2403)
  t156 = extract<63:56>(v2059)
  t157 = extract<55:48>(v2059)
  t158 = extract<47:40>(v2059)
  t159 = extract<39:32>(v2059)
  t160 = extract<31:24>(v2059)
  t161 = extract<23:16>(v2059)
  t162 = extract<15:8>(v2059)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v4037)
  t171 = extract<55:48>(v4037)
  t172 = extract<47:40>(v4037)
  t173 = extract<39:32>(v4037)
  t174 = extract<31:24>(v4037)
  t175 = extract<23:16>(v4037)
  t176 = extract<15:8>(v4037)
  t177 = extract<63:56>(v4050)
  t178 = extract<55:48>(v4050)
  t179 = extract<47:40>(v4050)
  t180 = extract<39:32>(v4050)
  t181 = extract<31:24>(v4050)
  t182 = extract<23:16>(v4050)
  t183 = extract<15:8>(v4050)
  t184 = extract<63:56>(v4063)
  t185 = extract<55:48>(v4063)
  t186 = extract<47:40>(v4063)
  t187 = extract<39:32>(v4063)
  t188 = extract<31:24>(v4063)
  t189 = extract<23:16>(v4063)
  t190 = extract<15:8>(v4063)
  t191 = extract<63:56>(v4076)
  t192 = extract<55:48>(v4076)
  t193 = extract<47:40>(v4076)
  t194 = extract<39:32>(v4076)
  t195 = extract<31:24>(v4076)
  t196 = extract<23:16>(v4076)
  t197 = extract<15:8>(v4076)
  t198 = extract<63:56>(v4089)
  t199 = extract<55:48>(v4089)
  t200 = extract<47:40>(v4089)
  t201 = extract<39:32>(v4089)
  t202 = extract<31:24>(v4089)
  t203 = extract<23:16>(v4089)
  t204 = extract<15:8>(v4089)
  t205 = extract<63:56>(v4102)
  t206 = extract<55:48>(v4102)
  t207 = extract<47:40>(v4102)
  t208 = extract<39:32>(v4102)
  t209 = extract<31:24>(v4102)
  t210 = extract<23:16>(v4102)
  t211 = extract<15:8>(v4102)
  t212 = extract<63:56>(v4115)
  t213 = extract<55:48>(v4115)
  t214 = extract<47:40>(v4115)
  t215 = extract<39:32>(v4115)
  t216 = extract<31:24>(v4115)
  t217 = extract<23:16>(v4115)
  t218 = extract<15:8>(v4115)
  t219 = extract<63:56>(v4128)
  t220 = extract<55:48>(v4128)
  t221 = extract<47:40>(v4128)
  t222 = extract<39:32>(v4128)
  t223 = extract<31:24>(v4128)
  t224 = extract<23:16>(v4128)
  t225 = extract<15:8>(v4128)
  t226 = extract<63:56>(v4141)
  t227 = extract<55:48>(v4141)
  t228 = extract<47:40>(v4141)
  t229 = extract<39:32>(v4141)
  t230 = extract<31:24>(v4141)
  t231 = extract<23:16>(v4141)
  t232 = extract<15:8>(v4141)
  t233 = extract<63:56>(v4154)
  t234 = extract<55:48>(v4154)
  t235 = extract<47:40>(v4154)
  t236 = extract<39:32>(v4154)
  t237 = extract<31:24>(v4154)
  t238 = extract<23:16>(v4154)
  t239 = extract<15:8>(v4154)
  t240 = (v5234 - v5241)
  t241 = extract<31:0>(v5997)
  t242 = (v6037 - v6002)
  t243 = (v6037 - v6029)
  t244 = (extract<31:0>(v6060) - zext<?>(v6064))
  t245 = extract<63:56>(v6306)
  t246 = extract<55:48>(v6306)
  t247 = extract<47:40>(v6306)
  t248 = extract<39:32>(v6306)
  t249 = extract<31:24>(v6306)
  t250 = extract<23:16>(v6306)
  t251 = extract<15:8>(v6306)
  t252 = extract<31:0>(v6368)
  t253 = (v6361 - v6354)
  t254 = (extract<31:0>(v6368) + zext<?>(v6394))
  t255 = (v6400 - (v6384 + zext<?>(v6418)))
  t256 = extract<63:56>(v6532)
  t257 = extract<55:48>(v6532)
  t258 = extract<47:40>(v6532)
  t259 = extract<39:32>(v6532)
  t260 = extract<31:24>(v6532)
  t261 = extract<23:16>(v6532)
  t262 = extract<15:8>(v6532)
  t263 = extract<63:56>(v7035)
  t264 = extract<55:48>(v7035)
  t265 = extract<47:40>(v7035)
  t266 = extract<39:32>(v7035)
  t267 = extract<31:24>(v7035)
  t268 = extract<23:16>(v7035)
  t269 = extract<15:8>(v7035)
  t270 = extract<63:56>(v7043)
  t271 = extract<55:48>(v7043)
  t272 = extract<47:40>(v7043)
  t273 = extract<39:32>(v7043)
  t274 = extract<31:24>(v7043)
  t275 = extract<23:16>(v7043)
  t276 = extract<15:8>(v7043)
  t277 = extract<63:56>(v7075)
  t278 = extract<55:48>(v7075)
  t279 = extract<47:40>(v7075)
  t280 = extract<39:32>(v7075)
  t281 = extract<31:24>(v7075)
  t282 = extract<23:16>(v7075)
  t283 = extract<15:8>(v7075)
  t284 = extract<63:56>(v7073)
  t285 = extract<55:48>(v7073)
  t286 = extract<47:40>(v7073)
  t287 = extract<39:32>(v7073)
  t288 = extract<31:24>(v7073)
  t289 = extract<23:16>(v7073)
  t290 = extract<15:8>(v7073)
  t291 = extract<7:0>(v7221)
  t292 = (0x2 * extract<7:0>(v7221))
  t293 = (0x3 * extract<7:0>(v7221))
  t294 = (0x4 * extract<7:0>(v7221))
  t295 = (0x5 * extract<7:0>(v7221))
  t296 = (0x6 * extract<7:0>(v7221))
  t297 = (0x7 * extract<7:0>(v7221))
  t298 = (0x8 * extract<7:0>(v7221))
  t299 = (0x9 * extract<7:0>(v7221))
  t300 = (0xa * extract<7:0>(v7221))
  t301 = (0xb * extract<7:0>(v7221))
  t302 = (0xc * extract<7:0>(v7221))
  t303 = (0xd * extract<7:0>(v7221))
  t304 = (0xe * extract<7:0>(v7221))
  t305 = (0xf * extract<7:0>(v7221))
  t306 = (0x10 * extract<7:0>(v7221))
  t307 = (0x11 * extract<7:0>(v7221))
  t308 = (0x12 * extract<7:0>(v7221))
  t309 = (0x13 * extract<7:0>(v7221))
  t310 = (0x14 * extract<7:0>(v7221))
  t311 = (0x15 * extract<7:0>(v7221))
  t312 = (0x16 * extract<7:0>(v7221))
  t313 = (0x17 * extract<7:0>(v7221))
  t314 = (0x18 * extract<7:0>(v7221))
  t315 = (0x19 * extract<7:0>(v7221))
  t316 = (0x1a * extract<7:0>(v7221))
  t317 = (0x1b * extract<7:0>(v7221))
  t318 = (0x1c * extract<7:0>(v7221))
  t319 = (0x1d * extract<7:0>(v7221))
  t320 = (0x1e * extract<7:0>(v7221))
  t321 = (0x1f * extract<7:0>(v7221))
  t322 = (0x20 * extract<7:0>(v7221))
  t323 = (0x21 * extract<7:0>(v7221))
  t324 = (0x22 * extract<7:0>(v7221))
  t325 = (0x23 * extract<7:0>(v7221))
  t326 = (0x24 * extract<7:0>(v7221))
  t327 = (0x25 * extract<7:0>(v7221))
  t328 = (0x26 * extract<7:0>(v7221))
  t329 = (0x27 * extract<7:0>(v7221))
  t330 = (0x28 * extract<7:0>(v7221))
  t331 = (0x29 * extract<7:0>(v7221))
  t332 = (0x2a * extract<7:0>(v7221))
  t333 = (0x2b * extract<7:0>(v7221))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142130ac3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cd6124: mov rbp, rsp
    rbp = v2783;

    // 0x141cd6132: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x141cd613a: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141cd6146: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x141cd6165: mov rdx, rdi
    rdx = v2849;

    // 0x141cd6184: mov rsi, rax
    rsi = v2842;

    // 0x141cd61bc: setb bl
    rbx = t1;

    // 0x141cd61d7: sub rcx, r8
    rcx = v2980;

    // 0x141cd61dd: add r14, r8
    r14 = v2996;

    // 0x141cd61e0: or bl, al
    rbx = t1;

    // 0x141cd61ed: add r14, rcx
    r14 = v3004;

    // 0x141cd6203: mov r11, r8
    r11 = v3055;

    // 0x141cd620d: mov rcx, r11
    rcx = v3068;

    // 0x141cd6214: mov r9, r11
    r9 = v3068;

    // 0x141cd6228: mov r14, r8
    r14 = v3055;

    // 0x141cd6232: mov rcx, r14
    rcx = v3108;

    // 0x141cd6239: mov r15, r14
    r15 = v3108;

    // 0x141cd626b: mov rbx, r8
    rbx = v3055;

    // 0x141cd6275: mov rcx, rbx
    rcx = v3187;

    // 0x141cd627c: mov r14, rbx
    r14 = v3187;

    // 0x141cd62a7: mov r14, r8
    r14 = v3055;

    // 0x141cd62b1: mov rcx, r14
    rcx = v3254;

    // 0x141cd62b8: mov r15, r14
    r15 = v3254;

    // 0x141cd62f2: mov rcx, r8
    rcx = v3335;

    // 0x141cd62f9: mov r14, r8
    r14 = v3335;

    // 0x141cd6328: mov rdx, rax
    rdx = v3403;

    // 0x141cd633f: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141cd636a: mov r10, rbx
    r10 = v3466;

    // 0x141cd6373: sub rcx, r9
    rcx = v3478;

    // 0x141cd6380: add r8, r9
    r8 = v3494;

    // 0x141cd6383: mov r11, qword ptr [rbp - 0x18]
    r11 = v3019;

    // 0x141cd638b: add r8, rcx
    r8 = v3513;

    // 0x141cd63b2: sub rcx, rdi
    rcx = v3562;

    // 0x141cd63b8: add r9, rdi
    r9 = v3582;

    // 0x141cd63bf: add r9, rcx
    r9 = v3590;

    // 0x141cd63c2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141cd63c6: add rax, rdx
    rax = v3610;

    // 0x141cd63f7: mov rax, qword ptr [rbp - 0x10]
    rax = v2816;

    // 0x141cd641f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2853;

    // 0x141cd643d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2818;

    // 0x141cd6441: mov r15, rdi
    r15 = v3751;

    // 0x141cd6444: xor r15, r10
    r15 = v3749;

    // 0x141cd644b: mov rcx, r15
    rcx = v3762;

    // 0x141cd6452: mov rsi, r15
    rsi = v3762;

    // 0x141cd6466: mov rdx, rdi
    rdx = v3751;

    // 0x141cd6469: xor rdx, r13
    rdx = v3791;

    // 0x141cd6470: mov rcx, rdx
    rcx = v3802;

    // 0x141cd6477: mov rax, rdx
    rax = v3802;

    // 0x141cd64a9: mov r10, rdi
    r10 = v3751;

    // 0x141cd64ac: xor r10, rax
    r10 = v3869;

    // 0x141cd64b3: mov rcx, r10
    rcx = v3880;

    // 0x141cd64ba: mov r15, r10
    r15 = v3880;

    // 0x141cd64e2: mov r15, qword ptr [rbp - 0x28]
    r15 = v3648;

    // 0x141cd64ed: or rax, rdx
    rax = v3862;

    // 0x141cd64fe: mov rdx, rdi
    rdx = v3751;

    // 0x141cd6501: xor rdx, rax
    rdx = v3969;

    // 0x141cd6508: mov rcx, rdx
    rcx = v3980;

    // 0x141cd650f: mov r10, rdx
    r10 = v3980;

    // 0x141cd6530: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141cd653c: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141cd6548: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141cd6554: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141cd6563: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141cd6572: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141cd6581: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141cd6590: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141cd659c: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141cd65ab: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141cd65b7: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141cd65d0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3036;

    // 0x141cd6615: mov rdx, rax
    rdx = v4233;

    // 0x141cd6629: imul rbx, rdx
    rbx = v3741;

    // 0x141cd662d: mov rdi, rdx
    rdi = v4240;

    // 0x141cd664c: mov r11, qword ptr [rbp - 0x70]
    r11 = v2831;

    // 0x141cd6660: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2853;

    // 0x141cd666b: mov r14, qword ptr [rbp - 0x48]
    r14 = v2888;

    // 0x141cd6673: sub rax, rsi
    rax = v4331;

    // 0x141cd667b: add rsi, rcx
    rsi = v4304;

    // 0x141cd668e: sub rcx, rax
    rcx = v4374;

    // 0x141cd66a2: add rsi, rax
    rsi = v4400;

    // 0x141cd66a9: add rsi, rdx
    rsi = v4408;

    // 0x141cd66e7: mov r8, r11
    r8 = v4302;

    // 0x141cd66fa: imul rdx, rdi
    rdx = v4467;

    // 0x141cd6719: add rax, rsi
    rax = v4526;

    // 0x141cd6728: mov r9, rax
    r9 = v4561;

    // 0x141cd673c: mov rax, r10
    rax = v4199;

    // 0x141cd673f: xor rax, rsi
    rax = v4588;

    // 0x141cd6746: mov rcx, rax
    rcx = v4599;

    // 0x141cd674d: mov rdx, rax
    rdx = v4599;

    // 0x141cd6764: mov r8, r10
    r8 = v4199;

    // 0x141cd6767: xor r8, rdi
    r8 = v4635;

    // 0x141cd676e: mov rcx, r8
    rcx = v4646;

    // 0x141cd6775: mov rax, r8
    rax = v4646;

    // 0x141cd6797: mov rdi, r10
    rdi = v4199;

    // 0x141cd67a1: xor rdi, rsi
    rdi = v4697;

    // 0x141cd67a8: mov rcx, rdi
    rcx = v4719;

    // 0x141cd67af: mov r8, rdi
    r8 = v4719;

    // 0x141cd67ea: mov rdi, r10
    rdi = v4199;

    // 0x141cd67ed: xor rdi, rsi
    rdi = v4791;

    // 0x141cd67f4: mov rcx, rdi
    rcx = v4802;

    // 0x141cd67fb: mov r8, rdi
    r8 = v4802;

    // 0x141cd6826: mov r10, qword ptr [rbp - 0x88]
    r10 = v3403;

    // 0x141cd682d: sub r14, r10
    r14 = v4858;

    // 0x141cd6830: imul r14, r9
    r14 = v4862;

    // 0x141cd6846: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4128;

    // 0x141cd684a: mov r8, rsi
    r8 = v4892;

    // 0x141cd684d: xor r8, rdi
    r8 = t2;

    // 0x141cd6850: imul r8, rdi
    r8 = t3;

    // 0x141cd6854: mov rcx, r8
    rcx = v4903;

    // 0x141cd6857: shr rcx, 0x3c
    rcx = t4;

    // 0x141cd685b: mov rdx, r8
    rdx = v4903;

    // 0x141cd685e: shr rdx, 0x20
    rdx = t5;

    // 0x141cd6862: shr rdx, cl
    rdx = t6;

    // 0x141cd686a: mov rax, rcx
    rax = v4934;

    // 0x141cd6871: xor rdx, r8
    rdx = t7;

    // 0x141cd6874: imul rdx, rdi
    rdx = t8;

    // 0x141cd6882: mov r8, rsi
    r8 = v4892;

    // 0x141cd6885: mov r13, rsi
    r13 = v4892;

    // 0x141cd6888: xor r8, rdi
    r8 = t9;

    // 0x141cd688b: imul r8, rdi
    r8 = t10;

    // 0x141cd688f: mov rcx, r8
    rcx = v4978;

    // 0x141cd6892: shr rcx, 0x3c
    rcx = t11;

    // 0x141cd6896: mov rsi, r8
    rsi = v4978;

    // 0x141cd6899: shr rsi, 0x20
    rsi = t12;

    // 0x141cd689d: shr rsi, cl
    rsi = t13;

    // 0x141cd68a0: xor rsi, r8
    rsi = t14;

    // 0x141cd68a3: imul rsi, rdi
    rsi = t15;

    // 0x141cd68a7: xor rdx, rsi
    rdx = t16;

    // 0x141cd68b4: mov r8, r13
    r8 = v4969;

    // 0x141cd68b7: xor r8, rdi
    r8 = t17;

    // 0x141cd68ba: imul r8, rdi
    r8 = t18;

    // 0x141cd68be: mov rcx, r8
    rcx = v5036;

    // 0x141cd68c1: shr rcx, 0x3c
    rcx = t19;

    // 0x141cd68c5: mov r9, r8
    r9 = v5036;

    // 0x141cd68c8: shr r9, 0x20
    r9 = t20;

    // 0x141cd68cc: shr r9, cl
    r9 = t21;

    // 0x141cd68d9: xor rcx, rdx
    rcx = t22;

    // 0x141cd68dc: xor r9, r8
    r9 = t23;

    // 0x141cd68df: imul r9, rdi
    r9 = t24;

    // 0x141cd68e3: xor r9, rsi
    r9 = t25;

    // 0x141cd68f0: xor rdi, r9
    rdi = t26;

    // 0x141cd68f3: lea r15, [r10 + r14]
    r15 = v4870;

    // 0x141cd6910: lea rdx, [r15 + r10]
    rdx = v5101;

    // 0x141cd6930: or rdi, rcx
    rdi = t27;

    // 0x141cd6933: sete bl
    rbx = t28;

    // 0x141cd6940: mov r8, r13
    r8 = v4969;

    // 0x141cd6943: mov r11, r13
    r11 = v4969;

    // 0x141cd6946: xor r11, rdi
    r11 = t29;

    // 0x141cd6949: imul r11, rdi
    r11 = t30;

    // 0x141cd694d: mov rcx, r11
    rcx = v5187;

    // 0x141cd6950: shr rcx, 0x3c
    rcx = t31;

    // 0x141cd6954: mov r13, r11
    r13 = v5187;

    // 0x141cd6957: shr r13, 0x20
    r13 = t32;

    // 0x141cd695b: shr r13, cl
    r13 = t33;

    // 0x141cd695e: xor r13, r11
    r13 = t34;

    // 0x141cd6961: imul r13, rdi
    r13 = t35;

    // 0x141cd6967: xor r13, rsi
    r13 = t36;

    // 0x141cd6979: sete al
    rax = t37;

    // 0x141cd697c: mov r9, rax
    r9 = v5258;

    // 0x141cd6989: mov rax, r8
    rax = v5176;

    // 0x141cd698c: xor rax, rdi
    rax = t38;

    // 0x141cd698f: imul rax, rdi
    rax = t39;

    // 0x141cd6993: mov rcx, rax
    rcx = v5273;

    // 0x141cd6996: shr rcx, 0x3c
    rcx = t40;

    // 0x141cd699a: mov r13, rax
    r13 = v5273;

    // 0x141cd699d: shr r13, 0x20
    r13 = t41;

    // 0x141cd69a1: shr r13, cl
    r13 = t42;

    // 0x141cd69ae: xor r13, rax
    r13 = t43;

    // 0x141cd69b1: imul r13, rdi
    r13 = t44;

    // 0x141cd69b5: xor r13, rsi
    r13 = t45;

    // 0x141cd69b8: sub r13, r15
    r13 = t46;

    // 0x141cd69bb: mov r11, r15
    r11 = v5101;

    // 0x141cd69be: sub r13, r10
    r13 = v5340;

    // 0x141cd69c1: sub r13, r12
    r13 = v5350;

    // 0x141cd69ce: add rsi, r13
    rsi = t47;

    // 0x141cd69dd: sub rdx, rax
    rdx = v5140;

    // 0x141cd69f7: mov r9, qword ptr [rbp - 0x30]
    r9 = v2818;

    // 0x141cd69fb: mov rdx, r9
    rdx = v5413;

    // 0x141cd69fe: xor rdx, r8
    rdx = v5411;

    // 0x141cd6a05: mov rcx, rdx
    rcx = v5424;

    // 0x141cd6a0c: mov rbx, rdx
    rbx = v5424;

    // 0x141cd6a23: mov rdx, r9
    rdx = v5413;

    // 0x141cd6a26: xor rdx, r13
    rdx = v5460;

    // 0x141cd6a2d: mov rcx, rdx
    rcx = v5471;

    // 0x141cd6a34: mov rax, rdx
    rax = v5471;

    // 0x141cd6a56: mov r13, r9
    r13 = v5413;

    // 0x141cd6a59: xor r13, rdx
    r13 = v5522;

    // 0x141cd6a60: mov rcx, r13
    rcx = v5533;

    // 0x141cd6a67: mov r8, r13
    r8 = v5533;

    // 0x141cd6aa2: mov r8, r9
    r8 = v5413;

    // 0x141cd6aa5: xor r8, rdx
    r8 = v5605;

    // 0x141cd6aac: mov rcx, r8
    rcx = v5616;

    // 0x141cd6ab3: mov rbx, r8
    rbx = v5616;

    // 0x141cd6ad4: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3648;

    // 0x141cd6ada: mov r15, qword ptr [rbp - 0x70]
    r15 = v2831;

    // 0x141cd6b04: xor r9, rax
    r9 = v5725;

    // 0x141cd6b0b: mov rcx, r9
    rcx = v5734;

    // 0x141cd6b12: mov r8, r9
    r8 = v5734;

    // 0x141cd6b2f: sub r8, r10
    r8 = v5788;

    // 0x141cd6b32: sub r8, r12
    r8 = v5796;

    // 0x141cd6b35: sub r8, rsi
    r8 = v5804;

    // 0x141cd6b38: sub r8, rdi
    r8 = v5812;

    // 0x141cd6b4f: add r14, r10
    r14 = v5838;

    // 0x141cd6b52: add r14, qword ptr [rbp - 0x50]
    r14 = v5846;

    // 0x141cd6b56: add r14, rdi
    r14 = v5854;

    // 0x141cd6b6a: add r11, rcx
    r11 = v5872;

    // 0x141cd6b7a: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4199;

    // 0x141cd6b81: mov r8, r13
    r8 = v5920;

    // 0x141cd6b8f: mov rax, qword ptr [rbp - 0xc0]
    rax = v4037;

    // 0x141cd6b96: sub rax, r8
    rax = v5942;

    // 0x141cd6ba3: or rdi, qword ptr [rbp - 0x18]
    rdi = v5148;

    // 0x141cd6ba7: or rdi, qword ptr [rbp - 0x20]
    rdi = v5304;

    // 0x141cd6bab: or rdi, qword ptr [rbp - 0x10]
    rdi = v4934;

    // 0x141cd6bb3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v4063;

    // 0x141cd6bba: mov ecx, ebx
    rcx = t48;

    // 0x141cd6bc2: mov r10, rcx
    r10 = v6000;

    // 0x141cd6bc5: or r10, r9
    r10 = t49;

    // 0x141cd6bc8: neg r10
    r10 = t50;

    // 0x141cd6bcb: add r10, rcx
    r10 = t51;

    // 0x141cd6bce: add r10, 0xfffffff
    r10 = t52;

    // 0x141cd6bd5: add rcx, r9
    rcx = t53;

    // 0x141cd6bde: setb r14b
    r14 = t54;

    // 0x141cd6be5: sbb r14d, 0
    r14 = t55;

    // 0x141cd6bf3: mov r9, qword ptr [rbp - 0x40]
    r9 = v4420;

    // 0x141cd6bf7: mov r12, qword ptr [rbp - 0x58]
    r12 = v4538;

    // 0x141cd6c09: and rcx, r10
    rcx = t56;

    // 0x141cd6c0c: add rax, r8
    rax = v5924;

    // 0x141cd6c0f: shl r14, 0x29
    r14 = t57;

    // 0x141cd6c13: sub rcx, rax
    rcx = v6098;

    // 0x141cd6c16: add rcx, r14
    rcx = t58;

    // 0x141cd6c19: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5685;

    // 0x141cd6c21: mov r8, qword ptr [rbp - 0xd0]
    r8 = v4115;

    // 0x141cd6c28: sub r8, rax
    r8 = v6142;

    // 0x141cd6c2b: sub r8, rcx
    r8 = v6144;

    // 0x141cd6c2e: add rcx, rax
    rcx = v6105;

    // 0x141cd6c35: add rcx, r8
    rcx = v6168;

    // 0x141cd6c38: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x141cd6c45: mov rax, qword ptr [rbp - 0xe0]
    rax = v4050;

    // 0x141cd6c4c: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4141;

    // 0x141cd6c53: sub rax, r8
    rax = t59;

    // 0x141cd6c5f: mov r9, rbx
    r9 = v5997;

    // 0x141cd6c62: shr r9, cl
    r9 = t60;

    // 0x141cd6c65: mov rcx, rdi
    rcx = v5986;

    // 0x141cd6c6c: sub r9, r8
    r9 = t61;

    // 0x141cd6c6f: add r8, rcx
    r8 = v6206;

    // 0x141cd6c72: sub r9, rcx
    r9 = v6248;

    // 0x141cd6c75: sub rax, rcx
    rax = v6208;

    // 0x141cd6c7c: mov r11, rsi
    r11 = v6136;

    // 0x141cd6c7f: add r8, r9
    r8 = v6256;

    // 0x141cd6c82: sub rax, r9
    rax = v6272;

    // 0x141cd6c89: add rax, r8
    rax = v6286;

    // 0x141cd6c91: mov rbx, r13
    rbx = v5920;

    // 0x141cd6c94: mov rcx, r13
    rcx = v5920;

    // 0x141cd6c97: mov rax, qword ptr [rbp - 0x78]
    rax = v4128;

    // 0x141cd6c9b: or rcx, rax
    rcx = v6329;

    // 0x141cd6c9e: lea r8, [rax + r13]
    r8 = v6329;

    // 0x141cd6ca2: mov r9, r8
    r9 = v6338;

    // 0x141cd6cb2: mov r10, rax
    r10 = v6329;

    // 0x141cd6cb5: and r10, rcx
    r10 = t62;

    // 0x141cd6cb8: and r9, rcx
    r9 = t63;

    // 0x141cd6cbb: shr rax, 0x21
    rax = t64;

    // 0x141cd6cc6: or r14d, eax
    r14 = t65;

    // 0x141cd6ccc: adc ebx, eax
    rbx = t66;

    // 0x141cd6cd4: sbb ebx, r14d
    rbx = t67;

    // 0x141cd6cd7: shl rbx, 0x21
    rbx = t68;

    // 0x141cd6cdb: or rbx, r8
    rbx = v6433;

    // 0x141cd6cde: mov rax, qword ptr [rbp - 0xe8]
    rax = v4076;

    // 0x141cd6ce5: sub rax, rbx
    rax = t69;

    // 0x141cd6ce8: mov rcx, rax
    rcx = v6449;

    // 0x141cd6cfc: sub r8, rbx
    r8 = t70;

    // 0x141cd6cff: sub r8, rcx
    r8 = v6472;

    // 0x141cd6d0c: add r9, r8
    r9 = t71;

    // 0x141cd6d0f: lea r8, [rcx + rbx]
    r8 = v6440;

    // 0x141cd6d13: sub rax, rcx
    rax = v6449;

    // 0x141cd6d1a: add r8, r9
    r8 = v6498;

    // 0x141cd6d1d: sub rax, r9
    rax = v6500;

    // 0x141cd6d24: add rax, r8
    rax = v6512;

    // 0x141cd6d2f: mov r10, qword ptr [rbp - 0x20]
    r10 = v5304;

    // 0x141cd6d33: or r10, qword ptr [rbp - 0x18]
    r10 = v5148;

    // 0x141cd6d37: mov rax, qword ptr [rbp - 0x68]
    rax = v4154;

    // 0x141cd6d3b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4203;

    // 0x141cd6d42: sub rax, rcx
    rax = v6560;

    // 0x141cd6d56: add rax, rcx
    rax = v6562;

    // 0x141cd6d5d: sub rdi, rax
    rdi = v6578;

    // 0x141cd6d6d: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4102;

    // 0x141cd6d74: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4184;

    // 0x141cd6d78: sub r15, rsi
    r15 = v6622;

    // 0x141cd6d7b: mov r8, qword ptr [rbp - 0x10]
    r8 = v4934;

    // 0x141cd6d7f: mov r12, qword ptr [rbp - 0x28]
    r12 = v5954;

    // 0x141cd6d83: or r12, r8
    r12 = v6634;

    // 0x141cd6d8a: mov r13, qword ptr [rbp - 0x100]
    r13 = v4167;

    // 0x141cd6d91: sub r13, rsi
    r13 = v6649;

    // 0x141cd6d94: sub r13, r12
    r13 = v6651;

    // 0x141cd6dac: mov rbx, qword ptr [rbp - 0x60]
    rbx = v4561;

    // 0x141cd6db0: imul r9, rbx
    r9 = v6673;

    // 0x141cd6dc5: sub r9, rdi
    r9 = v6683;

    // 0x141cd6dd9: sub r9, r8
    r9 = v6701;

    // 0x141cd6de9: mov r14, r11
    r14 = v6284;

    // 0x141cd6df0: sub r9, r10
    r9 = v6723;

    // 0x141cd6e04: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4089;

    // 0x141cd6e0b: mov rax, qword ptr [rbp - 0x68]
    rax = v6585;

    // 0x141cd6e0f: sub rsi, rax
    rsi = v6769;

    // 0x141cd6e12: sub rsi, rcx
    rsi = v6773;

    // 0x141cd6e1d: or rdx, r14
    rdx = v6741;

    // 0x141cd6e20: mov r9, qword ptr [rbp - 0x38]
    r9 = v4184;

    // 0x141cd6e24: add r9, r12
    r9 = v6645;

    // 0x141cd6e27: sub r15, r12
    r15 = v6626;

    // 0x141cd6e2a: add r9, r13
    r9 = v6667;

    // 0x141cd6e2d: sub r15, r13
    r15 = v6814;

    // 0x141cd6e34: add r15, r9
    r15 = v6822;

    // 0x141cd6e37: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x141cd6e43: add rcx, rax
    rcx = v6771;

    // 0x141cd6e46: add rcx, rsi
    rcx = v6789;

    // 0x141cd6e5b: sub rcx, qword ptr [rbp - 0x88]
    rcx = v6890;

    // 0x141cd6e78: add rdx, rcx
    rdx = v6906;

    // 0x141cd6e8d: imul rcx, rbx
    rcx = v6933;

    // 0x141cd6e98: add rcx, rdi
    rcx = v6939;

    // 0x141cd6e9b: add rcx, r8
    rcx = v6947;

    // 0x141cd6e9e: add rcx, r10
    rcx = v6955;

    // 0x141cd6ea1: add rcx, r11
    rcx = v6963;

    // 0x141cd6ebc: pop rbp
    rbp = v2057;

    // 0x1403d184e: mov rsp, r12
    rsp = v6850;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6172;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6306;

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
    r9 = v6532;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6842;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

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
    rdx = v6871;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7029;

    // 0x14014ff7b: mov rax, rcx
    rax = v7023;

    // 0x14014ff88: mov r10, rsi
    r10 = v7157;

    // 0x14014ff8b: imul r10, r8
    r10 = t72;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7165;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t73;

    // 0x14014ff96: mov rcx, r10
    rcx = v7165;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t74;

    // 0x14014ff9d: shr rbx, cl
    rbx = t75;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7079;

    // 0x14014ffa3: xor rbx, r10
    rbx = t76;

    // 0x14014ffa6: imul rbx, r8
    rbx = t77;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t78;

    // 0x14014ffb1: or rax, r9
    rax = v7053;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t79;

    // 0x14014ffc9: neg rcx
    rcx = t80;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t81;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t82;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t83;

    // 0x14014fff8: imul rdx, rbx
    rdx = t84;

    // 0x140150003: sub r9, rdx
    r9 = t85;

    // 0x140150006: mov rdx, rax
    rdx = v7221;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t86;
    *(uint8_t*)0x7fff001fee4e = t87;
    *(uint8_t*)0x7fff001fee4d = t88;
    *(uint8_t*)0x7fff001fee4c = t89;
    *(uint8_t*)0x7fff001fee4b = t90;
    *(uint8_t*)0x7fff001fee4a = t91;
    *(uint8_t*)0x7fff001fee49 = t92;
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
    *(uint8_t*)0x7fff001fee77 = t93;
    *(uint8_t*)0x7fff001fee76 = t94;
    *(uint8_t*)0x7fff001fee75 = t95;
    *(uint8_t*)0x7fff001fee74 = t96;
    *(uint8_t*)0x7fff001fee73 = t97;
    *(uint8_t*)0x7fff001fee72 = t98;
    *(uint8_t*)0x7fff001fee71 = t99;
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
    *(uint8_t*)0x7fff001fee97 = t100;
    *(uint8_t*)0x7fff001fee96 = t101;
    *(uint8_t*)0x7fff001fee95 = t102;
    *(uint8_t*)0x7fff001fee94 = t103;
    *(uint8_t*)0x7fff001fee93 = t104;
    *(uint8_t*)0x7fff001fee92 = t105;
    *(uint8_t*)0x7fff001fee91 = t106;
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
    *(uint8_t*)0x7fff001feecf = t107;
    *(uint8_t*)0x7fff001feece = t108;
    *(uint8_t*)0x7fff001feecd = t109;
    *(uint8_t*)0x7fff001feecc = t110;
    *(uint8_t*)0x7fff001feecb = t111;
    *(uint8_t*)0x7fff001feeca = t112;
    *(uint8_t*)0x7fff001feec9 = t113;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t114;
    *(uint8_t*)0x7fff001fee26 = t115;
    *(uint8_t*)0x7fff001fee25 = t116;
    *(uint8_t*)0x7fff001fee24 = t117;
    *(uint8_t*)0x7fff001fee23 = t118;
    *(uint8_t*)0x7fff001fee22 = t119;
    *(uint8_t*)0x7fff001fee21 = t120;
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
    *(uint8_t*)0x7fff001fef2f = t121;
    *(uint8_t*)0x7fff001fef2e = t122;
    *(uint8_t*)0x7fff001fef2d = t123;
    *(uint8_t*)0x7fff001fef2c = t124;
    *(uint8_t*)0x7fff001fef2b = t125;
    *(uint8_t*)0x7fff001fef2a = t126;
    *(uint8_t*)0x7fff001fef29 = t127;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t128;
    *(uint8_t*)0x7fff001fef3e = t129;
    *(uint8_t*)0x7fff001fef3d = t130;
    *(uint8_t*)0x7fff001fef3c = t131;
    *(uint8_t*)0x7fff001fef3b = t132;
    *(uint8_t*)0x7fff001fef3a = t133;
    *(uint8_t*)0x7fff001fef39 = t134;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t135;
    *(uint8_t*)0x7fff001fef46 = t136;
    *(uint8_t*)0x7fff001fef45 = t137;
    *(uint8_t*)0x7fff001fef44 = t138;
    *(uint8_t*)0x7fff001fef43 = t139;
    *(uint8_t*)0x7fff001fef42 = t140;
    *(uint8_t*)0x7fff001fef41 = t141;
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
    *(uint8_t*)0x7fff001fef67 = t142;
    *(uint8_t*)0x7fff001fef66 = t143;
    *(uint8_t*)0x7fff001fef65 = t144;
    *(uint8_t*)0x7fff001fef64 = t145;
    *(uint8_t*)0x7fff001fef63 = t146;
    *(uint8_t*)0x7fff001fef62 = t147;
    *(uint8_t*)0x7fff001fef61 = t148;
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
    *(uint8_t*)0x7fff001fef97 = t149;
    *(uint8_t*)0x7fff001fef96 = t150;
    *(uint8_t*)0x7fff001fef95 = t151;
    *(uint8_t*)0x7fff001fef94 = t152;
    *(uint8_t*)0x7fff001fef93 = t153;
    *(uint8_t*)0x7fff001fef92 = t154;
    *(uint8_t*)0x7fff001fef91 = t155;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t156;
    *(uint8_t*)0x7fff001fef9e = t157;
    *(uint8_t*)0x7fff001fef9d = t158;
    *(uint8_t*)0x7fff001fef9c = t159;
    *(uint8_t*)0x7fff001fef9b = t160;
    *(uint8_t*)0x7fff001fef9a = t161;
    *(uint8_t*)0x7fff001fef99 = t162;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t163;
    *(uint8_t*)0x7fff001fefb6 = t164;
    *(uint8_t*)0x7fff001fefb5 = t165;
    *(uint8_t*)0x7fff001fefb4 = t166;
    *(uint8_t*)0x7fff001fefb3 = t167;
    *(uint8_t*)0x7fff001fefb2 = t168;
    *(uint8_t*)0x7fff001fefb1 = t169;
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

    // 0x14041f5b1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142130ad4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142130ae2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142130af7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141cd6123: push rbp
    *(uint8_t*)0x7fff001fee37 = t142;
    *(uint8_t*)0x7fff001fee36 = t143;
    *(uint8_t*)0x7fff001fee35 = t144;
    *(uint8_t*)0x7fff001fee34 = t145;
    *(uint8_t*)0x7fff001fee33 = t146;
    *(uint8_t*)0x7fff001fee32 = t147;
    *(uint8_t*)0x7fff001fee31 = t148;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cd612e: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x141cd6142: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x141cd616b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2853;

    // 0x141cd6191: cmp r13, r9
    *(bytes<0>*)<sym> = 0xabc18f34c86549fe;

    // 0x141cd61a6: cmp r13, r9
    *(bytes<0>*)<sym> = 0x4bed0078a39049b4;

    // 0x141cd61ac: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x1;

    // 0x141cd61b9: cmp r13, r9
    *(bytes<0>*)<sym> = 0x4bed0078a39049b3;

    // 0x141cd61bf: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141cd61c9: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2816;

    // 0x141cd61d0: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2961;

    // 0x141cd61e5: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3019;

    // 0x141cd61f0: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3036;

    // 0x141cd6317: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa36d9edd454ec86d;

    // 0x141cd632b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3403;

    // 0x141cd635b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2888;

    // 0x141cd6379: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v3429;

    // 0x141cd63c9: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x46;
    *(uint8_t*)0x7fff001feda6 = 0x2a;
    *(uint8_t*)0x7fff001feda5 = 0x59;
    *(uint8_t*)0x7fff001feda4 = 0x2a;
    *(uint8_t*)0x7fff001feda3 = 0x30;
    *(uint8_t*)0x7fff001feda2 = 0x81;
    *(uint8_t*)0x7fff001feda1 = 0x24;
    *(uint64_t*)0x7fff001feda0 = v3612;

    // 0x141cd63dc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8cd77821f477bb20;

    // 0x141cd63e2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3648;

    // 0x141cd63f3: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0x64;
    *(uint8_t*)0x7fff001fedc6 = 0x51;
    *(uint8_t*)0x7fff001fedc5 = 0x67;
    *(uint8_t*)0x7fff001fedc4 = 0x9f;
    *(uint8_t*)0x7fff001fedc3 = 0x74;
    *(uint8_t*)0x7fff001fedc2 = 0x3e;
    *(uint8_t*)0x7fff001fedc1 = 0xe8;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x141cd63fe: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3683;

    // 0x141cd64ce: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x19;
    *(uint8_t*)0x7fff001fed7e = 0x71;
    *(uint8_t*)0x7fff001fed7d = 0x5d;
    *(uint8_t*)0x7fff001fed7c = 0x87;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1b;
    *(uint8_t*)0x7fff001fed79 = 0x50;
    *(uint64_t*)0x7fff001fed78 = v3838;

    // 0x141cd652d: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141cd6535: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t170;
    *(uint8_t*)0x7fff001fed76 = t171;
    *(uint8_t*)0x7fff001fed75 = t172;
    *(uint8_t*)0x7fff001fed74 = t173;
    *(uint8_t*)0x7fff001fed73 = t174;
    *(uint8_t*)0x7fff001fed72 = t175;
    *(uint8_t*)0x7fff001fed71 = t176;
    *(uint64_t*)0x7fff001fed70 = v4037;

    // 0x141cd6541: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t177;
    *(uint8_t*)0x7fff001fed56 = t178;
    *(uint8_t*)0x7fff001fed55 = t179;
    *(uint8_t*)0x7fff001fed54 = t180;
    *(uint8_t*)0x7fff001fed53 = t181;
    *(uint8_t*)0x7fff001fed52 = t182;
    *(uint8_t*)0x7fff001fed51 = t183;
    *(uint64_t*)0x7fff001fed50 = v4050;

    // 0x141cd654d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t184;
    *(uint8_t*)0x7fff001fed6e = t185;
    *(uint8_t*)0x7fff001fed6d = t186;
    *(uint8_t*)0x7fff001fed6c = t187;
    *(uint8_t*)0x7fff001fed6b = t188;
    *(uint8_t*)0x7fff001fed6a = t189;
    *(uint8_t*)0x7fff001fed69 = t190;
    *(uint64_t*)0x7fff001fed68 = v4063;

    // 0x141cd655c: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t191;
    *(uint8_t*)0x7fff001fed4e = t192;
    *(uint8_t*)0x7fff001fed4d = t193;
    *(uint8_t*)0x7fff001fed4c = t194;
    *(uint8_t*)0x7fff001fed4b = t195;
    *(uint8_t*)0x7fff001fed4a = t196;
    *(uint8_t*)0x7fff001fed49 = t197;
    *(uint64_t*)0x7fff001fed48 = v4076;

    // 0x141cd656b: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t198;
    *(uint8_t*)0x7fff001fed2e = t199;
    *(uint8_t*)0x7fff001fed2d = t200;
    *(uint8_t*)0x7fff001fed2c = t201;
    *(uint8_t*)0x7fff001fed2b = t202;
    *(uint8_t*)0x7fff001fed2a = t203;
    *(uint8_t*)0x7fff001fed29 = t204;
    *(uint64_t*)0x7fff001fed28 = v4089;

    // 0x141cd657a: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t205;
    *(uint8_t*)0x7fff001fed46 = t206;
    *(uint8_t*)0x7fff001fed45 = t207;
    *(uint8_t*)0x7fff001fed44 = t208;
    *(uint8_t*)0x7fff001fed43 = t209;
    *(uint8_t*)0x7fff001fed42 = t210;
    *(uint8_t*)0x7fff001fed41 = t211;
    *(uint64_t*)0x7fff001fed40 = v4102;

    // 0x141cd6589: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t212;
    *(uint8_t*)0x7fff001fed66 = t213;
    *(uint8_t*)0x7fff001fed65 = t214;
    *(uint8_t*)0x7fff001fed64 = t215;
    *(uint8_t*)0x7fff001fed63 = t216;
    *(uint8_t*)0x7fff001fed62 = t217;
    *(uint8_t*)0x7fff001fed61 = t218;
    *(uint64_t*)0x7fff001fed60 = v4115;

    // 0x141cd6598: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t219;
    *(uint8_t*)0x7fff001fedbe = t220;
    *(uint8_t*)0x7fff001fedbd = t221;
    *(uint8_t*)0x7fff001fedbc = t222;
    *(uint8_t*)0x7fff001fedbb = t223;
    *(uint8_t*)0x7fff001fedba = t224;
    *(uint8_t*)0x7fff001fedb9 = t225;
    *(uint64_t*)0x7fff001fedb8 = v4128;

    // 0x141cd65a4: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t226;
    *(uint8_t*)0x7fff001fed5e = t227;
    *(uint8_t*)0x7fff001fed5d = t228;
    *(uint8_t*)0x7fff001fed5c = t229;
    *(uint8_t*)0x7fff001fed5b = t230;
    *(uint8_t*)0x7fff001fed5a = t231;
    *(uint8_t*)0x7fff001fed59 = t232;
    *(uint64_t*)0x7fff001fed58 = v4141;

    // 0x141cd65b3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t233;
    *(uint8_t*)0x7fff001fedce = t234;
    *(uint8_t*)0x7fff001fedcd = t235;
    *(uint8_t*)0x7fff001fedcc = t236;
    *(uint8_t*)0x7fff001fedcb = t237;
    *(uint8_t*)0x7fff001fedca = t238;
    *(uint8_t*)0x7fff001fedc9 = t239;
    *(uint64_t*)0x7fff001fedc8 = v4154;

    // 0x141cd65bf: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xd1;
    *(uint8_t*)0x7fff001fed36 = 0xd9;
    *(uint8_t*)0x7fff001fed35 = 0xf1;
    *(uint8_t*)0x7fff001fed34 = 0x1d;
    *(uint8_t*)0x7fff001fed33 = 0x86;
    *(uint8_t*)0x7fff001fed32 = 0xaf;
    *(uint8_t*)0x7fff001fed31 = 0xef;
    *(uint64_t*)0x7fff001fed30 = v4167;

    // 0x141cd65d8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4184;

    // 0x141cd65f8: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4203;

    // 0x141cd6606: mov qword ptr [r14 + rsi], rdi
    *(uint64_t*)0x7fff001fed90 = v3751;

    // 0x141cd6630: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4240;

    // 0x141cd663e: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fed97 = t205;
    *(uint8_t*)0x7fff001fed96 = t206;
    *(uint8_t*)0x7fff001fed95 = t207;
    *(uint8_t*)0x7fff001fed94 = t208;
    *(uint8_t*)0x7fff001fed93 = t209;
    *(uint8_t*)0x7fff001fed92 = t210;
    *(uint8_t*)0x7fff001fed91 = t211;
    *(uint64_t*)0x7fff001fed90 = v4102;

    // 0x141cd66ac: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x7a;
    *(uint8_t*)0x7fff001fedf6 = 0x19;
    *(uint8_t*)0x7fff001fedf5 = 0x16;
    *(uint8_t*)0x7fff001fedf4 = 0xab;
    *(uint8_t*)0x7fff001fedf3 = 0xda;
    *(uint8_t*)0x7fff001fedf2 = 0x53;
    *(uint8_t*)0x7fff001fedf1 = 0x6b;
    *(uint64_t*)0x7fff001fedf0 = v4420;

    // 0x141cd671c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x1;
    *(uint8_t*)0x7fff001feddb = 0x40;
    *(uint8_t*)0x7fff001fedda = 0x14;
    *(uint8_t*)0x7fff001fedd9 = 0xff;
    *(uint64_t*)0x7fff001fedd8 = v4538;

    // 0x141cd672b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4561;

    // 0x141cd679a: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4199;

    // 0x141cd686d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4934;

    // 0x141cd6928: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5148;

    // 0x141cd6976: cmp r13, rcx
    *(bytes<0>*)<sym> = t240;

    // 0x141cd69aa: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5304;

    // 0x141cd69d9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5380;

    // 0x141cd6ae4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5685;

    // 0x141cd6b6d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x26;
    *(uint8_t*)0x7fff001fee06 = 0x2;
    *(uint8_t*)0x7fff001fee05 = 0xef;
    *(uint8_t*)0x7fff001fee04 = 0xb2;
    *(uint8_t*)0x7fff001fee03 = 0xad;
    *(uint8_t*)0x7fff001fee02 = 0xf5;
    *(uint8_t*)0x7fff001fee01 = 0xe2;
    *(uint64_t*)0x7fff001fee00 = v5884;

    // 0x141cd6b9f: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5954;

    // 0x141cd6bba: mov ecx, ebx
    *(bytes<0>*)<sym> = t241;

    // 0x141cd6bdb: cmp rcx, r9
    *(bytes<0>*)<sym> = t242;

    // 0x141cd6be2: cmp rcx, r10
    *(bytes<0>*)<sym> = t243;

    // 0x141cd6be5: sbb r14d, 0
    *(bytes<0>*)<sym> = t244;

    // 0x141cd6bfb: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6083;

    // 0x141cd6c3c: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = 0x26;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0xef;
    *(uint8_t*)0x7fff001fee44 = 0xb2;
    *(uint8_t*)0x7fff001fee43 = 0xad;
    *(uint8_t*)0x7fff001fee42 = 0xf5;
    *(uint8_t*)0x7fff001fee41 = 0xe2;
    *(uint64_t*)0x7fff001fee40 = v5884;

    // 0x141cd6c40: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6172;

    // 0x141cd6c8c: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t245;
    *(uint8_t*)0x7fff001fee76 = t246;
    *(uint8_t*)0x7fff001fee75 = t247;
    *(uint8_t*)0x7fff001fee74 = t248;
    *(uint8_t*)0x7fff001fee73 = t249;
    *(uint8_t*)0x7fff001fee72 = t250;
    *(uint8_t*)0x7fff001fee71 = t251;
    *(uint64_t*)0x7fff001fee70 = v6306;

    // 0x141cd6cc6: or r14d, eax
    *(bytes<0>*)<sym> = t252;

    // 0x141cd6cc9: cmp r9, r10
    *(bytes<0>*)<sym> = t253;

    // 0x141cd6ccc: adc ebx, eax
    *(bytes<0>*)<sym> = t254;

    // 0x141cd6cd1: cmp r9, r8
    *(bytes<0>*)<sym> = v6361;

    // 0x141cd6cd4: sbb ebx, r14d
    *(bytes<0>*)<sym> = t255;

    // 0x141cd6d27: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t256;
    *(uint8_t*)0x7fff001fef2e = t257;
    *(uint8_t*)0x7fff001fef2d = t258;
    *(uint8_t*)0x7fff001fef2c = t259;
    *(uint8_t*)0x7fff001fef2b = t260;
    *(uint8_t*)0x7fff001fef2a = t261;
    *(uint8_t*)0x7fff001fef29 = t262;
    *(uint64_t*)0x7fff001fef28 = v6532;

    // 0x141cd6d59: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6585;

    // 0x141cd6e3b: mov qword ptr [r12 + 0x100], r15
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v6842;

    // 0x141cd6e49: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6871;

    // 0x141cd6e7b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6914;

    // 0x1403d1851: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x1403d1856;

    // 0x1403d185e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x1403d1862;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t263;
    *(uint8_t*)0x7fff001feff6 = t264;
    *(uint8_t*)0x7fff001feff5 = t265;
    *(uint8_t*)0x7fff001feff4 = t266;
    *(uint8_t*)0x7fff001feff3 = t267;
    *(uint8_t*)0x7fff001feff2 = t268;
    *(uint8_t*)0x7fff001feff1 = t269;
    *(uint64_t*)0x7fff001feff0 = v7035;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t270;
    *(uint8_t*)0x7fff001fefee = t271;
    *(uint8_t*)0x7fff001fefed = t272;
    *(uint8_t*)0x7fff001fefec = t273;
    *(uint8_t*)0x7fff001fefeb = t274;
    *(uint8_t*)0x7fff001fefea = t275;
    *(uint8_t*)0x7fff001fefe9 = t276;
    *(uint64_t*)0x7fff001fefe8 = v7043;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t277;
    *(uint8_t*)0x7fff001fefe6 = t278;
    *(uint8_t*)0x7fff001fefe5 = t279;
    *(uint8_t*)0x7fff001fefe4 = t280;
    *(uint8_t*)0x7fff001fefe3 = t281;
    *(uint8_t*)0x7fff001fefe2 = t282;
    *(uint8_t*)0x7fff001fefe1 = t283;
    *(uint64_t*)0x7fff001fefe0 = v7075;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t284;
    *(uint8_t*)0x7fff001fefde = t285;
    *(uint8_t*)0x7fff001fefdd = t286;
    *(uint8_t*)0x7fff001fefdc = t287;
    *(uint8_t*)0x7fff001fefdb = t288;
    *(uint8_t*)0x7fff001fefda = t289;
    *(uint8_t*)0x7fff001fefd9 = t290;
    *(uint64_t*)0x7fff001fefd8 = v7073;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t291;
    *(uint8_t*)0x0 = t291;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t292;
    *(uint8_t*)0x0 = t292;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t293;
    *(uint8_t*)0x0 = t293;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t294;
    *(uint8_t*)0x0 = t294;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t295;
    *(uint8_t*)0x0 = t295;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t296;
    *(uint8_t*)0x0 = t296;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t297;
    *(uint8_t*)0x0 = t297;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t298;
    *(uint8_t*)0x0 = t298;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t299;
    *(uint8_t*)0x0 = t299;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t300;
    *(uint8_t*)0x0 = t300;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t301;
    *(uint8_t*)0x0 = t301;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t302;
    *(uint8_t*)0x0 = t302;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t303;
    *(uint8_t*)0x0 = t303;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t304;
    *(uint8_t*)0x0 = t304;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t305;
    *(uint8_t*)0x0 = t305;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t306;
    *(uint8_t*)0x0 = t306;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t307;
    *(uint8_t*)0x0 = t307;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t308;
    *(uint8_t*)0x0 = t308;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t309;
    *(uint8_t*)0x0 = t309;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t310;
    *(uint8_t*)0x0 = t310;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t311;
    *(uint8_t*)0x0 = t311;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t312;
    *(uint8_t*)0x0 = t312;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t313;
    *(uint8_t*)0x0 = t313;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t314;
    *(uint8_t*)0x0 = t314;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t315;
    *(uint8_t*)0x0 = t315;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t316;
    *(uint8_t*)0x0 = t316;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t317;
    *(uint8_t*)0x0 = t317;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t318;
    *(uint8_t*)0x0 = t318;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t319;
    *(uint8_t*)0x0 = t319;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t320;
    *(uint8_t*)0x0 = t320;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t321;
    *(uint8_t*)0x0 = t321;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t322;
    *(uint8_t*)0x0 = t322;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t323;
    *(uint8_t*)0x0 = t323;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t324;
    *(uint8_t*)0x0 = t324;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t325;
    *(uint8_t*)0x0 = t325;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t326;
    *(uint8_t*)0x0 = t326;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t327;
    *(uint8_t*)0x0 = t327;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t328;
    *(uint8_t*)0x0 = t328;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t329;
    *(uint8_t*)0x0 = t329;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t330;
    *(uint8_t*)0x0 = t330;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t331;
    *(uint8_t*)0x0 = t331;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t332;
    *(uint8_t*)0x0 = t332;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t333;
    *(uint8_t*)0x0 = t333;
```
