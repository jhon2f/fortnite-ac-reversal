# Devirtualized pseudocode — chain driver_1403ff4ae

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ff4ae` |
| seed | `0xe6d9171bd13fb161` |
| insns_emulated | `4000` |
| expected_insns | `941` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x95376691a760f14a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 883 |
| raw mem_writes | 7213 |
| stmts after lifting | 8096 |
| constant-only writes before fold | 7321 |
| constant-only writes after fold  | 7321 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 6651 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x95376691a760d9e0
   rcx = 0x14032bb38
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x95376691a760f14c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3453)
    t2 = (v3466 >> 0x14)
    t3 = zext<?>(v3535)
    t4 = zext<?>(v3543)
    t5 = (v3551 >> 0x15)
    t6 = zext<?>(v3578)
    t7 = concat(0x0, (((~(v3589) & ~(v3593)) == 1) ? 0x1 : 0x0))
    t8 = zext<?>(v3623)
    t9 = zext<?>(v3632)
   t10 = (v3645 << 0x15)
   t11 = (v3544 | v3655)
   t12 = (v3694 >> 0x29)
   t13 = zext<?>(v3730)
   t14 = zext<?>(v3738)
   t15 = (v3746 >> 0x2a)
   t16 = zext<?>(v3782)
   t17 = concat(0x0, (((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v3815)
   t19 = concat(0x0, ((v3836 == 1) ? 0x1 : 0x0))
   t20 = zext<?>(v3840)
   t21 = zext<?>(v3843)
   t22 = zext<?>(v3851)
   t23 = (v3910 & v3662)
   t24 = zext<?>(v3935)
   t25 = zext<?>(v3946)
   t26 = zext<?>(v3970)
   t27 = (v3962 << 0x2a)
   t28 = (v3912 | v3978)
   t29 = (v3992 >> 0x3f)
   t30 = zext<?>(v4010)
   t31 = (v3434 >> 0x3e)
   t32 = concat(extract<63:8>(v4011), (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0))
   t33 = concat(0x0, (((v3836 == 1) ? 0x1 : 0x0) & v3812))
   t34 = concat(0x0, ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812)))
   t35 = zext<?>(v4070)
   t36 = concat(extract<63:8>(v4071), ((v4084 == 1) ? 0x1 : 0x0))
   t37 = concat(extract<63:8>(v4071), (((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))))
   t38 = concat(extract<63:8>(v4071), ((((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))) | (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0)))
   t39 = concat(extract<63:8>(v4071), (((((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))) | (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3994)))
   t40 = concat(extract<63:8>(v4011), 0x0)
   t41 = concat(0x0, (((((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))) | (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3994)))
   t42 = zext<?>(v4180)
   t43 = (v4181 << 0x3f)
   t44 = ((extract<0:0>((v3985 >> 0x3f)) == 0) ? v3985 : (v3985 & (v3985 - 0x8000000000000000)))
   t45 = (v4191 | v4183)
   t46 = (v4468 - v4470)
   t47 = (v4619 ^ v4617)
   t48 = (v4621 * v4617)
   t49 = (v4632 >> 0x3c)
   t50 = (v4641 >> 0x20)
   t51 = (v4643 >> (zext<64>(extract<7:0>(v4634)) & 0x3f))
   t52 = (v4650 ^ v4628)
   t53 = (v4666 ^ v4664)
   t54 = (v4668 * v4664)
   t55 = (v4679 >> 0x3c)
   t56 = (v4688 >> 0x20)
   t57 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
   t58 = (v4657 * v4617)
   t59 = (v4697 ^ v4675)
   t60 = (v4708 * v4664)
   t61 = (v4715 ^ v4704)
   t62 = (v4728 ^ v4726)
   t63 = (v4730 * v4726)
   t64 = (v4741 >> 0x3c)
   t65 = (v4750 >> 0x20)
   t66 = (v4752 >> (zext<64>(extract<7:0>(v4743)) & 0x3f))
   t67 = (v4766 ^ v4719)
   t68 = (v4759 ^ v4737)
   t69 = (v4775 * v4726)
   t70 = (v4782 ^ v4704)
   t71 = (v4793 ^ v4786)
   t72 = (v4795 | v4768)
   t73 = concat(extract<63:8>(v4039), ((v4849 == 1) ? 0x1 : 0x0))
   t74 = (v4855 ^ v4853)
   t75 = (v4857 * v4853)
   t76 = (v4868 >> 0x3c)
   t77 = (v4877 >> 0x20)
   t78 = (v4879 >> (zext<64>(extract<7:0>(v4870)) & 0x3f))
   t79 = (v4886 ^ v4864)
   t80 = (v4893 * v4853)
   t81 = (v4900 ^ v4704)
   t82 = concat(0x0, ((v4928 == 1) ? 0x1 : 0x0))
   t83 = (v4615 ^ v4956)
   t84 = (v4958 * v4956)
   t85 = (v4969 >> 0x3c)
   t86 = (v4978 >> 0x20)
   t87 = (v4980 >> (zext<64>(extract<7:0>(v4971)) & 0x3f))
   t88 = (v4987 ^ v4965)
   t89 = (v4994 * v4956)
   t90 = (v5001 ^ v4704)
   t91 = (v5041 + v5033)
   t92 = (v5069 ^ v5067)
   t93 = (v5071 * v5067)
   t94 = (v5082 >> 0x3c)
   t95 = (v5091 >> 0x20)
   t96 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t97 = (v5100 ^ v5078)
   t98 = (v5114 ^ v5116)
   t99 = (v5118 * v5116)
  t100 = (v5129 >> 0x3c)
  t101 = (v5138 >> 0x20)
  t102 = (v5140 >> (zext<64>(extract<7:0>(v5131)) & 0x3f))
  t103 = (v5107 * v5067)
  t104 = (v5147 ^ v5125)
  t105 = (v5158 * v5116)
  t106 = (v5154 ^ v5165)
  t107 = (v5176 ^ v5178)
  t108 = (v5180 * v5178)
  t109 = (v5191 >> 0x3c)
  t110 = (v5200 >> 0x20)
  t111 = (v5202 >> (zext<64>(extract<7:0>(v5193)) & 0x3f))
  t112 = (v5216 ^ v5169)
  t113 = (v5209 ^ v5187)
  t114 = (v5225 * v5178)
  t115 = (v5232 ^ v5165)
  t116 = (v5243 ^ v5236)
  t117 = (v5245 | v5218)
  t118 = (v5259 ^ v5274)
  t119 = (v5276 * v5274)
  t120 = (v5287 >> 0x3c)
  t121 = (v5296 >> 0x20)
  t122 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
  t123 = (v5305 ^ v5283)
  t124 = (v5312 * v5274)
  t125 = (v5319 ^ v5165)
  t126 = (v5330 ^ v5323)
  t127 = (v5332 | v5252)
  t128 = concat(0x0, ((v5384 == 1) ? 0x1 : 0x0))
  t129 = (v5410 ^ v5412)
  t130 = (v5414 * v5412)
  t131 = (v5425 >> 0x3c)
  t132 = (v5434 >> 0x20)
  t133 = (v5436 >> (zext<64>(extract<7:0>(v5427)) & 0x3f))
  t134 = (v5443 ^ v5421)
  t135 = (v5450 * v5412)
  t136 = (v5457 ^ v5165)
  t137 = (v5521 + v5500)
  t138 = (v5924 - v5926)
  t139 = (v6137 - v6130)
  t140 = (v6166 + v6145)
  t141 = (v6336 + v5005)
  t142 = (v6587 - v6579)
  t143 = (v6959 - v6961)
  t144 = (v6971 + v6963)
  t145 = (v6996 - v6990)
  t146 = (v7012 + v7004)
  t147 = (v7022 - v7024)
  t148 = (v7034 + v7026)
  t149 = (v7050 - v7044)
  t150 = (v7066 + v7058)
  t151 = (v6990 + v6198)
  t152 = (v7266 + v7258)
  t153 = (v7044 + v6238)
  t154 = (v7303 + v7295)
  t155 = zext<?>(v7414)
  t156 = (v7417 - v7415)
  t157 = (v7499 + v5461)
  t158 = extract<63:56>(v2048)
  t159 = extract<55:48>(v2048)
  t160 = extract<47:40>(v2048)
  t161 = extract<39:32>(v2048)
  t162 = extract<31:24>(v2048)
  t163 = extract<23:16>(v2048)
  t164 = extract<15:8>(v2048)
  t165 = extract<63:56>(v2050)
  t166 = extract<55:48>(v2050)
  t167 = extract<47:40>(v2050)
  t168 = extract<39:32>(v2050)
  t169 = extract<31:24>(v2050)
  t170 = extract<23:16>(v2050)
  t171 = extract<15:8>(v2050)
  t172 = extract<63:56>(v2054)
  t173 = extract<55:48>(v2054)
  t174 = extract<47:40>(v2054)
  t175 = extract<39:32>(v2054)
  t176 = extract<31:24>(v2054)
  t177 = extract<23:16>(v2054)
  t178 = extract<15:8>(v2054)
  t179 = extract<63:56>(v2058)
  t180 = extract<55:48>(v2058)
  t181 = extract<47:40>(v2058)
  t182 = extract<39:32>(v2058)
  t183 = extract<31:24>(v2058)
  t184 = extract<23:16>(v2058)
  t185 = extract<15:8>(v2058)
  t186 = extract<63:56>(v2056)
  t187 = extract<55:48>(v2056)
  t188 = extract<47:40>(v2056)
  t189 = extract<39:32>(v2056)
  t190 = extract<31:24>(v2056)
  t191 = extract<23:16>(v2056)
  t192 = extract<15:8>(v2056)
  t193 = extract<63:56>(v2051)
  t194 = extract<55:48>(v2051)
  t195 = extract<47:40>(v2051)
  t196 = extract<39:32>(v2051)
  t197 = extract<31:24>(v2051)
  t198 = extract<23:16>(v2051)
  t199 = extract<15:8>(v2051)
  t200 = extract<63:56>(v2053)
  t201 = extract<55:48>(v2053)
  t202 = extract<47:40>(v2053)
  t203 = extract<39:32>(v2053)
  t204 = extract<31:24>(v2053)
  t205 = extract<23:16>(v2053)
  t206 = extract<15:8>(v2053)
  t207 = extract<63:56>(v2055)
  t208 = extract<55:48>(v2055)
  t209 = extract<47:40>(v2055)
  t210 = extract<39:32>(v2055)
  t211 = extract<31:24>(v2055)
  t212 = extract<23:16>(v2055)
  t213 = extract<15:8>(v2055)
  t214 = extract<63:56>(v2057)
  t215 = extract<55:48>(v2057)
  t216 = extract<47:40>(v2057)
  t217 = extract<39:32>(v2057)
  t218 = extract<31:24>(v2057)
  t219 = extract<23:16>(v2057)
  t220 = extract<15:8>(v2057)
  t221 = extract<63:56>(v2403)
  t222 = extract<55:48>(v2403)
  t223 = extract<47:40>(v2403)
  t224 = extract<39:32>(v2403)
  t225 = extract<31:24>(v2403)
  t226 = extract<23:16>(v2403)
  t227 = extract<15:8>(v2403)
  t228 = extract<63:56>(v2059)
  t229 = extract<55:48>(v2059)
  t230 = extract<47:40>(v2059)
  t231 = extract<39:32>(v2059)
  t232 = extract<31:24>(v2059)
  t233 = extract<23:16>(v2059)
  t234 = extract<15:8>(v2059)
  t235 = extract<63:56>(v2049)
  t236 = extract<55:48>(v2049)
  t237 = extract<47:40>(v2049)
  t238 = extract<39:32>(v2049)
  t239 = extract<31:24>(v2049)
  t240 = extract<23:16>(v2049)
  t241 = extract<15:8>(v2049)
  t242 = extract<31:0>(v3434)
  t243 = (v3453 & 0x1fffff)
  t244 = extract<31:0>(v3553)
  t245 = -(v3535)
  t246 = (v3578 + extract<31:0>(v3597))
  t247 = extract<31:0>(v3597)
  t248 = (v3623 & 0x1fffff)
  t249 = extract<63:56>(v3748)
  t250 = extract<55:48>(v3748)
  t251 = extract<47:40>(v3748)
  t252 = extract<39:32>(v3748)
  t253 = extract<31:24>(v3748)
  t254 = extract<23:16>(v3748)
  t255 = extract<15:8>(v3748)
  t256 = extract<31:0>(v3748)
  t257 = -(v3730)
  t258 = (extract<31:0>(v3553) + v3632)
  t259 = (v3815 & 0x1fffff)
  t260 = extract<31:0>(v3838)
  t261 = (v3840 & v3632)
  t262 = (v3843 | extract<31:0>(v3806))
  t263 = (v3782 + v3851)
  t264 = (v3935 & 0x1fffff)
  t265 = (0x1fffff & v3935)
  t266 = extract<31:0>(v3994)
  t267 = -(v3946)
  t268 = (v3851 + extract<31:0>(v3748))
  t269 = (v4070 & 0x1fffff)
  t270 = (((((v4084 == 1) ? 0x1 : 0x0) & ((((~(v3800) & ~(v3804)) == 1) ? 0x1 : 0x0) | (((v3836 == 1) ? 0x1 : 0x0) & v3812))) | (((~(v4048) & ~(v4052)) == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v3994))
  t271 = zext<?>(v4179)
  t272 = extract<63:56>(v4193)
  t273 = extract<55:48>(v4193)
  t274 = extract<47:40>(v4193)
  t275 = extract<39:32>(v4193)
  t276 = extract<31:24>(v4193)
  t277 = extract<23:16>(v4193)
  t278 = extract<15:8>(v4193)
  t279 = (v4913 - v4920)
  t280 = extract<63:56>(v5005)
  t281 = extract<55:48>(v5005)
  t282 = extract<47:40>(v5005)
  t283 = extract<39:32>(v5005)
  t284 = extract<31:24>(v5005)
  t285 = extract<23:16>(v5005)
  t286 = extract<15:8>(v5005)
  t287 = extract<63:56>(v5065)
  t288 = extract<55:48>(v5065)
  t289 = extract<47:40>(v5065)
  t290 = extract<39:32>(v5065)
  t291 = extract<31:24>(v5065)
  t292 = extract<23:16>(v5065)
  t293 = extract<15:8>(v5065)
  t294 = extract<63:56>(v5461)
  t295 = extract<55:48>(v5461)
  t296 = extract<47:40>(v5461)
  t297 = extract<39:32>(v5461)
  t298 = extract<31:24>(v5461)
  t299 = extract<23:16>(v5461)
  t300 = extract<15:8>(v5461)
  t301 = extract<63:56>(v5939)
  t302 = extract<55:48>(v5939)
  t303 = extract<47:40>(v5939)
  t304 = extract<39:32>(v5939)
  t305 = extract<31:24>(v5939)
  t306 = extract<23:16>(v5939)
  t307 = extract<15:8>(v5939)
  t308 = extract<63:56>(v5965)
  t309 = extract<55:48>(v5965)
  t310 = extract<47:40>(v5965)
  t311 = extract<39:32>(v5965)
  t312 = extract<31:24>(v5965)
  t313 = extract<23:16>(v5965)
  t314 = extract<15:8>(v5965)
  t315 = extract<63:56>(v6168)
  t316 = extract<55:48>(v6168)
  t317 = extract<47:40>(v6168)
  t318 = extract<39:32>(v6168)
  t319 = extract<31:24>(v6168)
  t320 = extract<23:16>(v6168)
  t321 = extract<15:8>(v6168)
  t322 = extract<63:56>(v7276)
  t323 = extract<55:48>(v7276)
  t324 = extract<47:40>(v7276)
  t325 = extract<39:32>(v7276)
  t326 = extract<31:24>(v7276)
  t327 = extract<23:16>(v7276)
  t328 = extract<15:8>(v7276)
  t329 = extract<63:56>(v7313)
  t330 = extract<55:48>(v7313)
  t331 = extract<47:40>(v7313)
  t332 = extract<39:32>(v7313)
  t333 = extract<31:24>(v7313)
  t334 = extract<23:16>(v7313)
  t335 = extract<15:8>(v7313)
  t336 = extract<31:0>(v5065)
  t337 = extract<63:56>(v7433)
  t338 = extract<55:48>(v7433)
  t339 = extract<47:40>(v7433)
  t340 = extract<39:32>(v7433)
  t341 = extract<63:56>(v7507)
  t342 = extract<55:48>(v7507)
  t343 = extract<47:40>(v7507)
  t344 = extract<39:32>(v7507)
  t345 = extract<31:24>(v7507)
  t346 = extract<23:16>(v7507)
  t347 = extract<15:8>(v7507)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400d8efa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a58c94: mov rbp, rsp
    rbp = v2770;

    // 0x140a58c9e: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140a58ca6: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140a58cae: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x140a58cf2: mov rsi, rdx
    rsi = v2865;

    // 0x140a58d13: mov rdx, rcx
    rdx = v2900;

    // 0x140a58d2d: mov r11, rdi
    r11 = v2931;

    // 0x140a58d44: sub rsi, rdx
    rsi = v2955;

    // 0x140a58d70: sub rcx, rdx
    rcx = v2900;

    // 0x140a58d73: sub rcx, rdi
    rcx = v3015;

    // 0x140a58d7d: add r10, rdx
    r10 = v3035;

    // 0x140a58d80: add r10, rdi
    r10 = v3043;

    // 0x140a58d83: add r10, rcx
    r10 = v3051;

    // 0x140a58d97: mov rsi, r8
    rsi = v2794;

    // 0x140a58d9a: mov r9, r8
    r9 = v2794;

    // 0x140a58dab: mov rax, rsi
    rax = v3091;

    // 0x140a58db1: mov r8, rax
    r8 = v3102;

    // 0x140a58dc6: mov rax, rcx
    rax = v3080;

    // 0x140a58dcc: add rax, r8
    rax = v3107;

    // 0x140a58dd9: lea rdi, [rax + rcx]
    rdi = v3138;

    // 0x140a58dec: add r8, r8
    r8 = v3152;

    // 0x140a58def: mov rsi, rdi
    rsi = v3140;

    // 0x140a58df2: sub rdi, r8
    rdi = v3140;

    // 0x140a58df5: mov r8, rax
    r8 = v3130;

    // 0x140a58e35: mov r10, rdx
    r10 = v3272;

    // 0x140a58e42: mov rcx, r8
    rcx = v3246;

    // 0x140a58e4e: mov rsi, rax
    rsi = v3299;

    // 0x140a58e51: mov rcx, rdx
    rcx = v3300;

    // 0x140a58e5b: mov rax, r9
    rax = v3089;

    // 0x140a58e5e: mov rdi, r9
    rdi = v3089;

    // 0x140a58e70: mov r9, rax
    r9 = v3359;

    // 0x140a58e73: mov r10, rdx
    r10 = v3360;

    // 0x140a58e76: mov rdx, r8
    rdx = v3246;

    // 0x140a58e7d: mov rax, rdi
    rax = v3328;

    // 0x140a58e83: mov r15, rdx
    r15 = v3380;

    // 0x140a58e86: mov rdx, rax
    rdx = v3379;

    // 0x140a58e89: add rdx, r9
    rdx = v3364;

    // 0x140a58e98: add rdx, rsi
    rdx = v3304;

    // 0x140a58e9e: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x140a58eac: lea r11d, [rdx + rbx]
    r11 = t1;

    // 0x140a58eb0: mov eax, r11d
    rax = t1;

    // 0x140a58eb3: sub r11d, ecx
    r11 = t1;

    // 0x140a58eb6: mov rcx, rbx
    rcx = v3434;

    // 0x140a58eb9: shr rcx, 0x14
    rcx = t2;

    // 0x140a58ec4: mov r12, rdx
    r12 = v3418;

    // 0x140a58ed4: mov r14, rcx
    r14 = v3504;

    // 0x140a58ee4: and eax, edi
    rax = t3;

    // 0x140a58ee6: and r11d, edi
    r11 = t4;

    // 0x140a58ee9: mov rcx, rbx
    rcx = v3434;

    // 0x140a58eec: shr rcx, 0x15
    rcx = t5;

    // 0x140a58ef0: mov r8, rdx
    r8 = v3418;

    // 0x140a58efd: add r8d, ecx
    r8 = t6;

    // 0x140a58f07: seta sil
    rsi = t7;

    // 0x140a58f19: add r8d, esi
    r8 = t8;

    // 0x140a58f1c: mov r13d, esi
    r13 = t9;

    // 0x140a58f1f: mov esi, r8d
    rsi = t8;

    // 0x140a58f22: sub r8d, r12d
    r8 = t8;

    // 0x140a58f25: sub r8d, r9d
    r8 = t8;

    // 0x140a58f28: mov r9d, r8d
    r9 = t8;

    // 0x140a58f2b: shl r8, 0x15
    r8 = t10;

    // 0x140a58f2f: or r11, r8
    r11 = t11;

    // 0x140a58f39: mov rax, rdx
    rax = v3418;

    // 0x140a58f43: mov r8, rbx
    r8 = v3434;

    // 0x140a58f46: shr r8, 0x29
    r8 = t12;

    // 0x140a58f4a: mov r14, rdx
    r14 = v3418;

    // 0x140a58f58: and esi, edi
    rsi = t13;

    // 0x140a58f5a: and r9d, edi
    r9 = t14;

    // 0x140a58f5d: mov r8, rbx
    r8 = v3434;

    // 0x140a58f60: shr r8, 0x2a
    r8 = t15;

    // 0x140a58f72: add eax, r8d
    rax = t16;

    // 0x140a58f7b: seta r8b
    r8 = t17;

    // 0x140a58f83: add ecx, r13d
    rcx = t18;

    // 0x140a58f8f: sete r14b
    r14 = t19;

    // 0x140a58f93: mov ecx, r14d
    rcx = t20;

    // 0x140a58f96: and ecx, r13d
    rcx = t21;

    // 0x140a58f99: or ecx, r8d
    rcx = t22;

    // 0x140a58fc7: and r12, r11
    r12 = t23;

    // 0x140a58fd3: add eax, ecx
    rax = t24;

    // 0x140a58fd5: mov r9d, eax
    r9 = t24;

    // 0x140a58fd8: and r9d, edi
    r9 = t25;

    // 0x140a58fdb: sub eax, dword ptr [rbp - 8]
    rax = t24;

    // 0x140a58fde: sub eax, r11d
    rax = t24;

    // 0x140a58fe1: and edi, eax
    rdi = t26;

    // 0x140a58fe3: shl rax, 0x2a
    rax = t27;

    // 0x140a58fe7: or r12, rax
    r12 = t28;

    // 0x140a58fea: mov rax, rbx
    rax = v3434;

    // 0x140a58fed: shr rax, 0x3f
    rax = t29;

    // 0x140a58ff1: mov r10, qword ptr [rbp - 0x30]
    r10 = v3504;

    // 0x140a58ffa: xor eax, r10d
    rax = t30;

    // 0x140a59002: shr rbx, 0x3e
    rbx = t31;

    // 0x140a59009: xor ebx, eax
    rbx = t30;

    // 0x140a5900f: seta al
    rax = t32;

    // 0x140a59012: and r14b, byte ptr [rbp - 0x10]
    r14 = t33;

    // 0x140a59016: or r8b, r14b
    r8 = t34;

    // 0x140a59019: add ecx, dword ptr [rbp - 0x70]
    rcx = t35;

    // 0x140a59022: sete cl
    rcx = t36;

    // 0x140a59025: and cl, r8b
    rcx = t37;

    // 0x140a59028: or cl, al
    rcx = t38;

    // 0x140a5902a: xor cl, bl
    rcx = t39;

    // 0x140a5902f: seta al
    rax = t40;

    // 0x140a5904f: xor dl, cl
    rdx = t41;

    // 0x140a59051: movzx eax, dl
    rax = t42;

    // 0x140a59054: shl rax, 0x3f
    rax = t43;

    // 0x140a59058: btr r12, 0x3f
    r12 = t44;

    // 0x140a5905d: or r12, rax
    r12 = t45;

    // 0x140a5906e: mov r9, qword ptr [rbp - 0x68]
    r9 = v3089;

    // 0x140a59072: mov rsi, r9
    rsi = v4213;

    // 0x140a59075: xor rsi, rax
    rsi = v4211;

    // 0x140a5907c: mov rcx, rsi
    rcx = v4224;

    // 0x140a59083: mov rdx, rsi
    rdx = v4224;

    // 0x140a59097: mov r8, r9
    r8 = v4213;

    // 0x140a5909a: mov r10, r9
    r10 = v4213;

    // 0x140a5909d: xor r8, rdi
    r8 = v4253;

    // 0x140a590a4: mov rcx, r8
    rcx = v4266;

    // 0x140a590ab: mov r9, r8
    r9 = v4266;

    // 0x140a590dd: mov rdi, r10
    rdi = v4257;

    // 0x140a590e0: xor rdi, rsi
    rdi = v4334;

    // 0x140a590e7: mov rcx, rdi
    rcx = v4345;

    // 0x140a590ee: mov r8, rdi
    r8 = v4345;

    // 0x140a59119: mov r8, r10
    r8 = v4257;

    // 0x140a5911c: xor r8, rsi
    r8 = v4401;

    // 0x140a59123: mov rcx, r8
    rcx = v4412;

    // 0x140a5912a: mov r9, r8
    r9 = v4412;

    // 0x140a5914b: mov r8, r12
    r8 = v4193;

    // 0x140a5914e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3308;

    // 0x140a59152: sub r8, rsi
    r8 = t46;

    // 0x140a59155: mov r12, qword ptr [rbp - 0x40]
    r12 = v2931;

    // 0x140a5915d: add r8, rsi
    r8 = v4470;

    // 0x140a59177: mov r8, r10
    r8 = v4257;

    // 0x140a5917a: xor r8, rdi
    r8 = v4521;

    // 0x140a59181: mov rcx, r8
    rcx = v4532;

    // 0x140a59188: mov r9, r8
    r9 = v4532;

    // 0x140a591b3: mov r11, rcx
    r11 = v4593;

    // 0x140a591ba: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2673;

    // 0x140a591c1: mov rdx, qword ptr [r14 + 0x158]
    rdx = v2059;

    // 0x140a591d2: mov r8, rdx
    r8 = v4615;

    // 0x140a591d5: xor r8, rdi
    r8 = t47;

    // 0x140a591d8: imul r8, rdi
    r8 = t48;

    // 0x140a591dc: mov rcx, r8
    rcx = v4628;

    // 0x140a591df: shr rcx, 0x3c
    rcx = t49;

    // 0x140a591e3: mov rsi, r8
    rsi = v4628;

    // 0x140a591e6: shr rsi, 0x20
    rsi = t50;

    // 0x140a591ea: shr rsi, cl
    rsi = t51;

    // 0x140a591ed: xor rsi, r8
    rsi = t52;

    // 0x140a591fa: mov r10, rdx
    r10 = v4615;

    // 0x140a591fd: xor r10, r9
    r10 = t53;

    // 0x140a59200: imul r10, r9
    r10 = t54;

    // 0x140a59204: mov rcx, r10
    rcx = v4675;

    // 0x140a59207: shr rcx, 0x3c
    rcx = t55;

    // 0x140a5920b: mov r8, r10
    r8 = v4675;

    // 0x140a5920e: shr r8, 0x20
    r8 = t56;

    // 0x140a59212: shr r8, cl
    r8 = t57;

    // 0x140a59215: imul rsi, rdi
    rsi = t58;

    // 0x140a59219: xor r8, r10
    r8 = t59;

    // 0x140a5921c: imul r8, r9
    r8 = t60;

    // 0x140a59220: xor r8, rsi
    r8 = t61;

    // 0x140a5922d: mov r9, rdx
    r9 = v4615;

    // 0x140a59230: xor r9, rdi
    r9 = t62;

    // 0x140a59233: imul r9, rdi
    r9 = t63;

    // 0x140a59237: mov rcx, r9
    rcx = v4737;

    // 0x140a5923a: shr rcx, 0x3c
    rcx = t64;

    // 0x140a5923e: mov r10, r9
    r10 = v4737;

    // 0x140a59241: shr r10, 0x20
    r10 = t65;

    // 0x140a59245: shr r10, cl
    r10 = t66;

    // 0x140a59252: xor rcx, r8
    rcx = t67;

    // 0x140a59255: xor r10, r9
    r10 = t68;

    // 0x140a59258: imul r10, rdi
    r10 = t69;

    // 0x140a5925c: xor r10, rsi
    r10 = t70;

    // 0x140a59269: xor rdi, r10
    rdi = t71;

    // 0x140a59270: mov r15, qword ptr [rbp - 0x58]
    r15 = v2796;

    // 0x140a59277: mov r11, qword ptr [rbp - 0x60]
    r11 = v2865;

    // 0x140a5928f: sub r8, rax
    r8 = v4830;

    // 0x140a59296: or rdi, rcx
    rdi = t72;

    // 0x140a59299: sete bl
    rbx = t73;

    // 0x140a592a6: mov r9, rdx
    r9 = v4615;

    // 0x140a592a9: xor r9, rdi
    r9 = t74;

    // 0x140a592ac: imul r9, rdi
    r9 = t75;

    // 0x140a592b0: mov rcx, r9
    rcx = v4864;

    // 0x140a592b3: shr rcx, 0x3c
    rcx = t76;

    // 0x140a592b7: mov r10, r9
    r10 = v4864;

    // 0x140a592ba: shr r10, 0x20
    r10 = t77;

    // 0x140a592be: shr r10, cl
    r10 = t78;

    // 0x140a592c1: xor r10, r9
    r10 = t79;

    // 0x140a592c4: imul r10, rdi
    r10 = t80;

    // 0x140a592c8: mov rdi, r11
    rdi = v4810;

    // 0x140a592ce: xor r10, rsi
    r10 = t81;

    // 0x140a592e4: sete r9b
    r9 = t82;

    // 0x140a592ef: mov r10, r9
    r10 = v4936;

    // 0x140a59303: xor rdx, r9
    rdx = t83;

    // 0x140a59306: imul rdx, r9
    rdx = t84;

    // 0x140a5930a: mov rcx, rdx
    rcx = v4965;

    // 0x140a5930d: shr rcx, 0x3c
    rcx = t85;

    // 0x140a59311: mov rdi, rdx
    rdi = v4965;

    // 0x140a59314: shr rdi, 0x20
    rdi = t86;

    // 0x140a59318: shr rdi, cl
    rdi = t87;

    // 0x140a5931b: xor rdi, rdx
    rdi = t88;

    // 0x140a5931e: imul rdi, r9
    rdi = t89;

    // 0x140a59322: xor rdi, rsi
    rdi = t90;

    // 0x140a5932c: add r8, rax
    r8 = v4802;

    // 0x140a5932f: mov rcx, rdi
    rcx = v5005;

    // 0x140a59332: sub rcx, r8
    rcx = v5031;

    // 0x140a5933f: add rax, rcx
    rax = t91;

    // 0x140a59346: add rax, r8
    rax = v5023;

    // 0x140a59349: mov rdi, rax
    rdi = v5055;

    // 0x140a5934c: mov rax, qword ptr [r14 + 0x88]
    rax = v2058;

    // 0x140a5935d: mov rsi, rax
    rsi = v5065;

    // 0x140a59360: xor rsi, r8
    rsi = t92;

    // 0x140a59363: imul rsi, r8
    rsi = t93;

    // 0x140a59367: mov rcx, rsi
    rcx = v5078;

    // 0x140a5936a: shr rcx, 0x3c
    rcx = t94;

    // 0x140a5936e: mov rdx, rsi
    rdx = v5078;

    // 0x140a59371: shr rdx, 0x20
    rdx = t95;

    // 0x140a59375: shr rdx, cl
    rdx = t96;

    // 0x140a59378: xor rdx, rsi
    rdx = t97;

    // 0x140a5937b: mov r9, rax
    r9 = v5065;

    // 0x140a59388: xor r9, r10
    r9 = t98;

    // 0x140a5938b: imul r9, r10
    r9 = t99;

    // 0x140a5938f: mov rcx, r9
    rcx = v5125;

    // 0x140a59392: shr rcx, 0x3c
    rcx = t100;

    // 0x140a59396: mov rsi, r9
    rsi = v5125;

    // 0x140a59399: shr rsi, 0x20
    rsi = t101;

    // 0x140a5939d: shr rsi, cl
    rsi = t102;

    // 0x140a593a0: imul rdx, r8
    rdx = t103;

    // 0x140a593a4: xor rsi, r9
    rsi = t104;

    // 0x140a593a7: imul rsi, r10
    rsi = t105;

    // 0x140a593ab: xor rdx, rsi
    rdx = t106;

    // 0x140a593ae: mov r8, rax
    r8 = v5065;

    // 0x140a593bb: xor r8, r9
    r8 = t107;

    // 0x140a593be: imul r8, r9
    r8 = t108;

    // 0x140a593c2: mov rcx, r8
    rcx = v5187;

    // 0x140a593c5: shr rcx, 0x3c
    rcx = t109;

    // 0x140a593c9: mov r10, r8
    r10 = v5187;

    // 0x140a593cc: shr r10, 0x20
    r10 = t110;

    // 0x140a593d0: shr r10, cl
    r10 = t111;

    // 0x140a593dd: xor rcx, rdx
    rcx = t112;

    // 0x140a593e0: xor r10, r8
    r10 = t113;

    // 0x140a593e3: imul r10, r9
    r10 = t114;

    // 0x140a593e7: xor r10, rsi
    r10 = t115;

    // 0x140a593f4: xor r8, r10
    r8 = t116;

    // 0x140a593f7: or r8, rcx
    r8 = t117;

    // 0x140a593fa: mov rdx, rax
    rdx = v5065;

    // 0x140a593fd: mov r11, rax
    r11 = v5065;

    // 0x140a5940e: xor rdx, r9
    rdx = t118;

    // 0x140a59411: imul rdx, r9
    rdx = t119;

    // 0x140a59415: mov rcx, rdx
    rcx = v5283;

    // 0x140a59418: shr rcx, 0x3c
    rcx = t120;

    // 0x140a5941c: mov r10, rdx
    r10 = v5283;

    // 0x140a5941f: shr r10, 0x20
    r10 = t121;

    // 0x140a59423: shr r10, cl
    r10 = t122;

    // 0x140a59426: xor r10, rdx
    r10 = t123;

    // 0x140a59429: imul r10, r9
    r10 = t124;

    // 0x140a5942d: xor r10, rsi
    r10 = t125;

    // 0x140a5943a: xor rcx, r10
    rcx = t126;

    // 0x140a5943d: mov rax, r12
    rax = v4480;

    // 0x140a5944f: sub r9, rdi
    r9 = v5350;

    // 0x140a59460: mov r10, r9
    r10 = v5373;

    // 0x140a59463: or rcx, r8
    rcx = t127;

    // 0x140a5946b: sete cl
    rcx = t128;

    // 0x140a59470: mov rdx, rcx
    rdx = v5390;

    // 0x140a59477: mov r8, r11
    r8 = v5261;

    // 0x140a59484: xor r8, r9
    r8 = t129;

    // 0x140a59487: imul r8, r9
    r8 = t130;

    // 0x140a5948b: mov rcx, r8
    rcx = v5421;

    // 0x140a5948e: shr rcx, 0x3c
    rcx = t131;

    // 0x140a59492: mov rax, r8
    rax = v5421;

    // 0x140a59495: shr rax, 0x20
    rax = t132;

    // 0x140a59499: shr rax, cl
    rax = t133;

    // 0x140a5949c: xor rax, r8
    rax = t134;

    // 0x140a5949f: imul rax, r9
    rax = t135;

    // 0x140a594a3: xor rax, rsi
    rax = t136;

    // 0x140a594ad: mov rcx, rax
    rcx = v5461;

    // 0x140a594b0: sub rcx, rdi
    rcx = v5479;

    // 0x140a594b7: sub rcx, r10
    rcx = v5481;

    // 0x140a594ba: mov r12, r10
    r12 = v5377;

    // 0x140a594cb: add rsi, rcx
    rsi = t137;

    // 0x140a594d8: mov rax, qword ptr [rbp - 0x48]
    rax = v3246;

    // 0x140a594dc: mov r8, rax
    r8 = v5533;

    // 0x140a594e6: mov rcx, r8
    rcx = v5544;

    // 0x140a594ed: mov r9, r8
    r9 = v5544;

    // 0x140a59504: mov rbx, rax
    rbx = v5533;

    // 0x140a5950e: mov rcx, rbx
    rcx = v5591;

    // 0x140a59515: mov r8, rbx
    r8 = v5591;

    // 0x140a59537: mov r11, rax
    r11 = v5533;

    // 0x140a59541: mov rcx, r11
    rcx = v5653;

    // 0x140a59548: mov rbx, r11
    rbx = v5653;

    // 0x140a59583: mov r10, rax
    r10 = v5533;

    // 0x140a5958d: mov rcx, r10
    rcx = v5736;

    // 0x140a59594: mov rbx, r10
    rbx = v5736;

    // 0x140a595bd: mov r13, qword ptr [rbp - 0x38]
    r13 = v3002;

    // 0x140a595cb: add r9, rdi
    r9 = v5063;

    // 0x140a595d8: sub r10, r9
    r10 = v5828;

    // 0x140a59600: mov rcx, rax
    rcx = v5880;

    // 0x140a59607: mov r12, rax
    r12 = v5880;

    // 0x140a59611: mov rbx, r14
    rbx = v4613;

    // 0x140a59614: mov rdx, qword ptr [r14]
    rdx = v2710;

    // 0x140a5961b: mov rcx, qword ptr [r14 + 8]
    rcx = v2048;

    // 0x140a5961f: mov rsi, qword ptr [r14 + 0xc0]
    rsi = v2390;

    // 0x140a5962a: mov r14, qword ptr [r14 + 0xe8]
    r14 = v2051;

    // 0x140a59646: mov r14, qword ptr [rbx + 0x170]
    r14 = v2049;

    // 0x140a5965e: mov r15, qword ptr [rbp - 0x50]
    r15 = v3059;

    // 0x140a59662: mov r14, qword ptr [rbp - 8]
    r14 = v4486;

    // 0x140a59677: mov r8, r12
    r8 = v6013;

    // 0x140a5967a: sub r8, qword ptr [rbp - 0x80]
    r8 = v6020;

    // 0x140a5967e: sub r8, qword ptr [rbp - 0x20]
    r8 = v6022;

    // 0x140a59682: sub r8, qword ptr [rbp - 0x10]
    r8 = v6030;

    // 0x140a59686: sub r8, r10
    r8 = v6038;

    // 0x140a59696: add r9, rdx
    r9 = v5911;

    // 0x140a59699: add r9, r10
    r9 = v6064;

    // 0x140a596ad: mov r8, rdi
    r8 = v5995;

    // 0x140a596b7: add rdx, rax
    rdx = v6082;

    // 0x140a596c8: mov rax, qword ptr [rbp - 0x58]
    rax = v2796;

    // 0x140a596cf: sub rcx, rsi
    rcx = t138;

    // 0x140a596d2: sub rcx, rdx
    rcx = t139;

    // 0x140a596d5: mov r10, rdx
    r10 = v6130;

    // 0x140a596e9: add rdx, rcx
    rdx = t140;

    // 0x140a59771: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2824;

    // 0x140a59778: or rsi, rax
    rsi = v6327;

    // 0x140a59785: add rdx, qword ptr [rbp - 0x90]
    rdx = t141;

    // 0x140a5978c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5390;

    // 0x140a59790: mov rbx, rdi
    rbx = v6346;

    // 0x140a59793: mov r11, qword ptr [rbp - 0x88]
    r11 = v5360;

    // 0x140a5979a: or rbx, r11
    rbx = v6350;

    // 0x140a597a4: mov r9, qword ptr [rbp - 0x98]
    r9 = v4936;

    // 0x140a597ab: or rsi, r9
    rsi = v6329;

    // 0x140a597b5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4812;

    // 0x140a597bc: mov rax, rsi
    rax = v6390;

    // 0x140a597bf: or rax, qword ptr [rbp - 0x28]
    rax = v5838;

    // 0x140a597c3: or rax, r8
    rax = v6094;

    // 0x140a597c6: or rax, rbx
    rax = v6352;

    // 0x140a597c9: or rax, r9
    rax = v6370;

    // 0x140a597ed: add rbx, rax
    rbx = v6443;

    // 0x140a597fb: mov r8, rsi
    r8 = v6390;

    // 0x140a597fe: sub rax, rbx
    rax = v6439;

    // 0x140a5980b: add rsi, rax
    rsi = v6478;

    // 0x140a59812: mov r15, rsi
    r15 = v6488;

    // 0x140a5981c: mov rsi, r9
    rsi = v6370;

    // 0x140a5981f: or rsi, r8
    rsi = v6468;

    // 0x140a59822: mov r8, rsi
    r8 = v6507;

    // 0x140a59834: sub rcx, r8
    rcx = v6531;

    // 0x140a5984e: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3089;

    // 0x140a59856: mov r14, qword ptr [rbp - 0x78]
    r14 = v3308;

    // 0x140a59861: add r14, rsi
    r14 = v6565;

    // 0x140a59864: mov r9, qword ptr [rbp - 0x18]
    r9 = v4193;

    // 0x140a59868: sub r9, r14
    r9 = t142;

    // 0x140a5986f: mov rcx, r11
    rcx = v6350;

    // 0x140a59876: add rsi, r9
    rsi = v6610;

    // 0x140a5987d: sub rbx, rsi
    rbx = v6567;

    // 0x140a59880: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5911;

    // 0x140a59884: add rsi, rdx
    rsi = v6641;

    // 0x140a59898: mov rsi, rdi
    rsi = v6346;

    // 0x140a5989f: add rdx, r11
    rdx = v6674;

    // 0x140a598ac: sub r8, rdx
    r8 = v6686;

    // 0x140a598af: sub r12, rdx
    r12 = v6013;

    // 0x140a598b2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5838;

    // 0x140a598c1: sub r12, r8
    r12 = v6696;

    // 0x140a598d1: mov r8, rdi
    r8 = v6731;

    // 0x140a598d8: sub rax, r15
    rax = v6470;

    // 0x140a598e5: add rdi, rax
    rdi = v6753;

    // 0x140a598f3: sub rax, rdi
    rax = v6745;

    // 0x140a59900: add rdi, rax
    rdi = v6786;

    // 0x140a59903: mov rcx, rsi
    rcx = v6672;

    // 0x140a59911: sub rax, rdi
    rax = v6778;

    // 0x140a5991e: add rsi, rax
    rsi = v6821;

    // 0x140a5992c: sub rax, rsi
    rax = v6813;

    // 0x140a59939: add rsi, rax
    rsi = v6854;

    // 0x140a5993c: mov rdi, rsi
    rdi = v6856;

    // 0x140a5993f: mov r15, rbx
    r15 = v6633;

    // 0x140a59949: sub r10, r15
    r10 = v6872;

    // 0x140a5994c: sub r10, r9
    r10 = v6880;

    // 0x140a59953: sub rbx, r15
    rbx = v6633;

    // 0x140a59956: sub rbx, r10
    rbx = v6900;

    // 0x140a59959: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5995;

    // 0x140a5997a: or rsi, rdx
    rsi = v6704;

    // 0x140a5997d: mov rax, qword ptr [rbp - 0x60]
    rax = v5065;

    // 0x140a59981: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6198;

    // 0x140a59985: sub rax, rcx
    rax = t143;

    // 0x140a59992: add r8, rax
    r8 = t144;

    // 0x140a59995: mov r14, qword ptr [rbp - 0xa8]
    r14 = v6372;

    // 0x140a5999c: or r14, qword ptr [rbp - 0xf0]
    r14 = v6981;

    // 0x140a599a3: imul r8, r14
    r8 = v6973;

    // 0x140a599a7: mov rax, qword ptr [rbp - 0x80]
    rax = v6218;

    // 0x140a599ae: sub rax, r8
    rax = t145;

    // 0x140a599bb: add r9, rax
    r9 = t146;

    // 0x140a599be: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5939;

    // 0x140a599c5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6238;

    // 0x140a599c9: sub rcx, rdx
    rcx = t147;

    // 0x140a599d6: add rax, rcx
    rax = t148;

    // 0x140a599d9: imul rax, r14
    rax = v7036;

    // 0x140a599dd: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6258;

    // 0x140a599e7: sub rcx, rax
    rcx = t149;

    // 0x140a599f4: add rdi, rcx
    rdi = t150;

    // 0x140a599f7: mov r12, qword ptr [rbp - 0x110]
    r12 = v5952;

    // 0x140a599fe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6278;

    // 0x140a59a12: imul rcx, r14
    rcx = v7090;

    // 0x140a59a16: mov r14, qword ptr [rbp - 0xf8]
    r14 = v6298;

    // 0x140a59a23: mov rdx, r14
    rdx = v7112;

    // 0x140a59a3f: or rsi, qword ptr [rbp - 0x30]
    rsi = v5390;

    // 0x140a59a43: mov r12, qword ptr [rbp - 8]
    r12 = v6168;

    // 0x140a59a47: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6516;

    // 0x140a59a4e: sub r12, rdx
    r12 = v7151;

    // 0x140a59a51: sub r12, r13
    r12 = v7155;

    // 0x140a59a5c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v6130;

    // 0x140a59a67: add rsi, rdx
    rsi = v7188;

    // 0x140a59a6a: add rsi, r13
    rsi = v7196;

    // 0x140a59a6d: mov r12, rsi
    r12 = v7204;

    // 0x140a59a7d: add rsi, qword ptr [rbp - 8]
    rsi = v7216;

    // 0x140a59a81: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x140a59a88: mov r12, qword ptr [rbp - 0x50]
    r12 = v6107;

    // 0x140a59a94: add r8, qword ptr [rbp - 0x38]
    r8 = t151;

    // 0x140a59aa2: add rsi, r8
    rsi = t152;

    // 0x140a59aa5: add rsi, r9
    rsi = v7268;

    // 0x140a59aaf: add rax, qword ptr [rbp - 0x10]
    rax = t153;

    // 0x140a59abd: add rdx, rax
    rdx = t154;

    // 0x140a59ac0: add rdx, rdi
    rdx = v7305;

    // 0x140a59aca: mov rax, qword ptr [rbp - 0x18]
    rax = v6610;

    // 0x140a59ace: add rax, qword ptr [rbp - 0x78]
    rax = v6579;

    // 0x140a59ad2: add rax, r15
    rax = v7334;

    // 0x140a59ad5: add rax, r10
    rax = v7342;

    // 0x140a59ad8: add rax, rbx
    rax = v7350;

    // 0x140a59af3: add rax, r14
    rax = v7140;

    // 0x140a59afd: mov eax, dword ptr [rbp - 0x60]
    rax = t155;

    // 0x140a59b00: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5965;

    // 0x140a59b07: sub rcx, rax
    rcx = t156;

    // 0x140a59b0a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6415;

    // 0x140a59b12: add rdx, rax
    rdx = v7415;

    // 0x140a59b1c: add r11, qword ptr [rbp - 0x68]
    r11 = v6643;

    // 0x140a59b20: add r11, qword ptr [rbp - 0xd8]
    r11 = v7452;

    // 0x140a59b34: add rax, qword ptr [rbp - 0xb8]
    rax = v7470;

    // 0x140a59b50: add rax, qword ptr [rbp - 0x120]
    rax = t157;

    // 0x140a59b6d: add rax, qword ptr [rbp - 0x40]
    rax = v5926;

    // 0x140a59b71: add rax, qword ptr [rbp - 0x90]
    rax = v7532;

    // 0x140a59b78: add rax, qword ptr [rbp - 0xe0]
    rax = v7540;

    // 0x140a59b7f: add rax, qword ptr [rbp - 0xa0]
    rax = v7548;

    // 0x140a59b86: add rax, qword ptr [rbp - 0x98]
    rax = v7556;

    // 0x140a59b8d: add rax, qword ptr [rbp - 0x88]
    rax = v7564;

    // 0x140a59b94: add rax, qword ptr [rbp - 0xc0]
    rax = v7572;

    // 0x140a59bac: mov r12, r13
    r12 = v7232;

    // 0x140a59bb6: pop rbp
    rbp = v2057;

    // 0x1403c735f: mov rsp, r12
    rsp = v7606;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7224;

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
    rsi = v7276;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7313;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7358;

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
    r10 = v7395;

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
    rdx = v7433;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403c736f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t158;
    *(uint8_t*)0x7fff001fee4e = t159;
    *(uint8_t*)0x7fff001fee4d = t160;
    *(uint8_t*)0x7fff001fee4c = t161;
    *(uint8_t*)0x7fff001fee4b = t162;
    *(uint8_t*)0x7fff001fee4a = t163;
    *(uint8_t*)0x7fff001fee49 = t164;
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
    *(uint8_t*)0x7fff001fee77 = t165;
    *(uint8_t*)0x7fff001fee76 = t166;
    *(uint8_t*)0x7fff001fee75 = t167;
    *(uint8_t*)0x7fff001fee74 = t168;
    *(uint8_t*)0x7fff001fee73 = t169;
    *(uint8_t*)0x7fff001fee72 = t170;
    *(uint8_t*)0x7fff001fee71 = t171;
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
    *(uint8_t*)0x7fff001fee97 = t172;
    *(uint8_t*)0x7fff001fee96 = t173;
    *(uint8_t*)0x7fff001fee95 = t174;
    *(uint8_t*)0x7fff001fee94 = t175;
    *(uint8_t*)0x7fff001fee93 = t176;
    *(uint8_t*)0x7fff001fee92 = t177;
    *(uint8_t*)0x7fff001fee91 = t178;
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
    *(uint8_t*)0x7fff001feecf = t179;
    *(uint8_t*)0x7fff001feece = t180;
    *(uint8_t*)0x7fff001feecd = t181;
    *(uint8_t*)0x7fff001feecc = t182;
    *(uint8_t*)0x7fff001feecb = t183;
    *(uint8_t*)0x7fff001feeca = t184;
    *(uint8_t*)0x7fff001feec9 = t185;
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
    *(uint8_t*)0x7fff001fee27 = t186;
    *(uint8_t*)0x7fff001fee26 = t187;
    *(uint8_t*)0x7fff001fee25 = t188;
    *(uint8_t*)0x7fff001fee24 = t189;
    *(uint8_t*)0x7fff001fee23 = t190;
    *(uint8_t*)0x7fff001fee22 = t191;
    *(uint8_t*)0x7fff001fee21 = t192;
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
    *(uint8_t*)0x7fff001fef2f = t193;
    *(uint8_t*)0x7fff001fef2e = t194;
    *(uint8_t*)0x7fff001fef2d = t195;
    *(uint8_t*)0x7fff001fef2c = t196;
    *(uint8_t*)0x7fff001fef2b = t197;
    *(uint8_t*)0x7fff001fef2a = t198;
    *(uint8_t*)0x7fff001fef29 = t199;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t200;
    *(uint8_t*)0x7fff001fef3e = t201;
    *(uint8_t*)0x7fff001fef3d = t202;
    *(uint8_t*)0x7fff001fef3c = t203;
    *(uint8_t*)0x7fff001fef3b = t204;
    *(uint8_t*)0x7fff001fef3a = t205;
    *(uint8_t*)0x7fff001fef39 = t206;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t207;
    *(uint8_t*)0x7fff001fef46 = t208;
    *(uint8_t*)0x7fff001fef45 = t209;
    *(uint8_t*)0x7fff001fef44 = t210;
    *(uint8_t*)0x7fff001fef43 = t211;
    *(uint8_t*)0x7fff001fef42 = t212;
    *(uint8_t*)0x7fff001fef41 = t213;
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
    *(uint8_t*)0x7fff001fef67 = t214;
    *(uint8_t*)0x7fff001fef66 = t215;
    *(uint8_t*)0x7fff001fef65 = t216;
    *(uint8_t*)0x7fff001fef64 = t217;
    *(uint8_t*)0x7fff001fef63 = t218;
    *(uint8_t*)0x7fff001fef62 = t219;
    *(uint8_t*)0x7fff001fef61 = t220;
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
    *(uint8_t*)0x7fff001fef97 = t221;
    *(uint8_t*)0x7fff001fef96 = t222;
    *(uint8_t*)0x7fff001fef95 = t223;
    *(uint8_t*)0x7fff001fef94 = t224;
    *(uint8_t*)0x7fff001fef93 = t225;
    *(uint8_t*)0x7fff001fef92 = t226;
    *(uint8_t*)0x7fff001fef91 = t227;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t228;
    *(uint8_t*)0x7fff001fef9e = t229;
    *(uint8_t*)0x7fff001fef9d = t230;
    *(uint8_t*)0x7fff001fef9c = t231;
    *(uint8_t*)0x7fff001fef9b = t232;
    *(uint8_t*)0x7fff001fef9a = t233;
    *(uint8_t*)0x7fff001fef99 = t234;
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
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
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

    // 0x1403ff4c5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400d8f0b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400d8f1c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140a58c93: push rbp
    *(uint8_t*)0x7fff001fee37 = t214;
    *(uint8_t*)0x7fff001fee36 = t215;
    *(uint8_t*)0x7fff001fee35 = t216;
    *(uint8_t*)0x7fff001fee34 = t217;
    *(uint8_t*)0x7fff001fee33 = t218;
    *(uint8_t*)0x7fff001fee32 = t219;
    *(uint8_t*)0x7fff001fee31 = t220;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a58ccf: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdd5e1ec9f1423341;

    // 0x140a58cd5: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v2824;

    // 0x140a58ce8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xdd5e1ec9f1423342;

    // 0x140a58ceb: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v2796;

    // 0x140a58cf5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v2865;

    // 0x140a58d26: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x764e95b6a74c5e26;

    // 0x140a58d30: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2931;

    // 0x140a58d65: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x4668934afead0692;

    // 0x140a58d6c: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3002;

    // 0x140a58d86: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3059;

    // 0x140a58e18: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58e26: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58e57: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v3308;

    // 0x140a58e61: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v3089;

    // 0x140a58e69: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v3246;

    // 0x140a58eac: lea r11d, [rdx + rbx]
    *(bytes<0>*)<sym> = t242;

    // 0x140a58ebd: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140a58ed7: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3504;

    // 0x140a58ee4: and eax, edi
    *(bytes<0>*)<sym> = t243;

    // 0x140a58ee6: and r11d, edi
    *(bytes<0>*)<sym> = t243;

    // 0x140a58efd: add r8d, ecx
    *(bytes<0>*)<sym> = t244;

    // 0x140a58f00: cmp esi, eax
    *(bytes<0>*)<sym> = t245;

    // 0x140a58f0e: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58f15: mov dword ptr [rbp - 0x18], r9d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x140a58f19: add r8d, esi
    *(bytes<0>*)<sym> = t246;

    // 0x140a58f1c: mov r13d, esi
    *(bytes<0>*)<sym> = t247;

    // 0x140a58f54: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3712;

    // 0x140a58f58: and esi, edi
    *(bytes<0>*)<sym> = t248;

    // 0x140a58f5a: and r9d, edi
    *(bytes<0>*)<sym> = t248;

    // 0x140a58f64: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t249;
    *(uint8_t*)0x7fff001fedc6 = t250;
    *(uint8_t*)0x7fff001fedc5 = t251;
    *(uint8_t*)0x7fff001fedc4 = t252;
    *(uint8_t*)0x7fff001fedc3 = t253;
    *(uint8_t*)0x7fff001fedc2 = t254;
    *(uint8_t*)0x7fff001fedc1 = t255;
    *(uint64_t*)0x7fff001fedc0 = v3748;

    // 0x140a58f6e: mov dword ptr [rbp - 0x28], r14d
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x140a58f72: add eax, r8d
    *(bytes<0>*)<sym> = t256;

    // 0x140a58f78: cmp r10d, esi
    *(bytes<0>*)<sym> = t257;

    // 0x140a58f7f: mov dword ptr [rbp - 0x10], r13d
    *(uint32_t*)0x7fff001fee20 = v3632;

    // 0x140a58f83: add ecx, r13d
    *(bytes<0>*)<sym> = t258;

    // 0x140a58f89: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t259;

    // 0x140a58f93: mov ecx, r14d
    *(bytes<0>*)<sym> = t260;

    // 0x140a58f96: and ecx, r13d
    *(bytes<0>*)<sym> = t261;

    // 0x140a58f99: or ecx, r8d
    *(bytes<0>*)<sym> = t262;

    // 0x140a58f9f: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58fb2: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a58fd3: add eax, ecx
    *(bytes<0>*)<sym> = t263;

    // 0x140a58fd8: and r9d, edi
    *(bytes<0>*)<sym> = t264;

    // 0x140a58fe1: and edi, eax
    *(bytes<0>*)<sym> = t265;

    // 0x140a58ffa: xor eax, r10d
    *(bytes<0>*)<sym> = t266;

    // 0x140a5900b: cmp dword ptr [rbp - 0x28], r9d
    *(bytes<0>*)<sym> = t267;

    // 0x140a59019: add ecx, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t268;

    // 0x140a5901c: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t269;

    // 0x140a5902c: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a59040: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a59051: movzx eax, dl
    *(bytes<0>*)<sym> = t270;
    *(bytes<0>*)<sym> = t271;

    // 0x140a59060: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t272;
    *(uint8_t*)0x7fff001fee1e = t273;
    *(uint8_t*)0x7fff001fee1d = t274;
    *(uint8_t*)0x7fff001fee1c = t275;
    *(uint8_t*)0x7fff001fee1b = t276;
    *(uint8_t*)0x7fff001fee1a = t277;
    *(uint8_t*)0x7fff001fee19 = t278;
    *(uint64_t*)0x7fff001fee18 = v4193;

    // 0x140a59160: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4486;

    // 0x140a591a6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x47137c312ddd5490;

    // 0x140a591b6: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4593;

    // 0x140a5927e: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v4812;

    // 0x140a592db: cmp r10, rcx
    *(bytes<0>*)<sym> = t279;

    // 0x140a592f2: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4936;

    // 0x140a59325: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t280;
    *(uint8_t*)0x7fff001feda6 = t281;
    *(uint8_t*)0x7fff001feda5 = t282;
    *(uint8_t*)0x7fff001feda4 = t283;
    *(uint8_t*)0x7fff001feda3 = t284;
    *(uint8_t*)0x7fff001feda2 = t285;
    *(uint8_t*)0x7fff001feda1 = t286;
    *(uint64_t*)0x7fff001feda0 = v5005;

    // 0x140a59400: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t287;
    *(uint8_t*)0x7fff001fedd6 = t288;
    *(uint8_t*)0x7fff001fedd5 = t289;
    *(uint8_t*)0x7fff001fedd4 = t290;
    *(uint8_t*)0x7fff001fedd3 = t291;
    *(uint8_t*)0x7fff001fedd2 = t292;
    *(uint8_t*)0x7fff001fedd1 = t293;
    *(uint64_t*)0x7fff001fedd0 = v5065;

    // 0x140a59455: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5360;

    // 0x140a59473: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5390;

    // 0x140a594a6: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t294;
    *(uint8_t*)0x7fff001fed16 = t295;
    *(uint8_t*)0x7fff001fed15 = t296;
    *(uint8_t*)0x7fff001fed14 = t297;
    *(uint8_t*)0x7fff001fed13 = t298;
    *(uint8_t*)0x7fff001fed12 = t299;
    *(uint8_t*)0x7fff001fed11 = t300;
    *(uint64_t*)0x7fff001fed10 = v5461;

    // 0x140a594b3: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5063;

    // 0x140a594bd: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5377;

    // 0x140a595b9: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5792;

    // 0x140a595de: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5838;

    // 0x140a59617: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xd0;
    *(uint8_t*)0x7fff001fedee = 0xfc;
    *(uint8_t*)0x7fff001feded = 0x67;
    *(uint8_t*)0x7fff001fedec = 0x72;
    *(uint8_t*)0x7fff001fedeb = 0x84;
    *(uint8_t*)0x7fff001fedea = 0x20;
    *(uint8_t*)0x7fff001fede9 = 0x29;
    *(uint64_t*)0x7fff001fede8 = v5911;

    // 0x140a59626: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1;
    *(uint8_t*)0x7fff001fedf3 = 0x40;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x3d;
    *(uint64_t*)0x7fff001fedf0 = v5926;

    // 0x140a59631: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = t301;
    *(uint8_t*)0x7fff001fed2e = t302;
    *(uint8_t*)0x7fff001fed2d = t303;
    *(uint8_t*)0x7fff001fed2c = t304;
    *(uint8_t*)0x7fff001fed2b = t305;
    *(uint8_t*)0x7fff001fed2a = t306;
    *(uint8_t*)0x7fff001fed29 = t307;
    *(uint64_t*)0x7fff001fed28 = v5939;

    // 0x140a5963f: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5952;

    // 0x140a5964d: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t308;
    *(uint8_t*)0x7fff001fed1e = t309;
    *(uint8_t*)0x7fff001fed1d = t310;
    *(uint8_t*)0x7fff001fed1c = t311;
    *(uint8_t*)0x7fff001fed1b = t312;
    *(uint8_t*)0x7fff001fed1a = t313;
    *(uint8_t*)0x7fff001fed19 = t314;
    *(uint64_t*)0x7fff001fed18 = v5965;

    // 0x140a59666: mov qword ptr [rbx + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x95;
    *(uint8_t*)0x7fff001ff00e = 0x37;
    *(uint8_t*)0x7fff001ff00d = 0x66;
    *(uint8_t*)0x7fff001ff00c = 0x91;
    *(uint8_t*)0x7fff001ff00b = 0xa7;
    *(uint8_t*)0x7fff001ff00a = 0x60;
    *(uint8_t*)0x7fff001ff009 = 0xd9;
    *(uint64_t*)0x7fff001ff008 = v5982;

    // 0x140a596b0: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5995;

    // 0x140a596ba: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0xa3;
    *(uint8_t*)0x7fff001fede6 = 0x18;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0x75;
    *(uint8_t*)0x7fff001fede3 = 0xd1;
    *(uint8_t*)0x7fff001fede2 = 0xfb;
    *(uint8_t*)0x7fff001fede1 = 0x1;
    *(uint64_t*)0x7fff001fede0 = v6107;

    // 0x140a596d8: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x40;
    *(uint8_t*)0x7fff001fed66 = 0xdb;
    *(uint8_t*)0x7fff001fed65 = 0x86;
    *(uint8_t*)0x7fff001fed64 = 0xd6;
    *(uint8_t*)0x7fff001fed63 = 0x94;
    *(uint8_t*)0x7fff001fed62 = 0x19;
    *(uint8_t*)0x7fff001fed61 = 0xe5;
    *(uint64_t*)0x7fff001fed60 = v6130;

    // 0x140a596ec: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t315;
    *(uint8_t*)0x7fff001fee2e = t316;
    *(uint8_t*)0x7fff001fee2d = t317;
    *(uint8_t*)0x7fff001fee2c = t318;
    *(uint8_t*)0x7fff001fee2b = t319;
    *(uint8_t*)0x7fff001fee2a = t320;
    *(uint8_t*)0x7fff001fee29 = t321;
    *(uint64_t*)0x7fff001fee28 = v6168;

    // 0x140a5970a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0xa8;
    *(uint8_t*)0x7fff001fedfe = 0x38;
    *(uint8_t*)0x7fff001fedfd = 0x6f;
    *(uint8_t*)0x7fff001fedfc = 0x66;
    *(uint8_t*)0x7fff001fedfb = 0x1c;
    *(uint8_t*)0x7fff001fedfa = 0xc7;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v6198;

    // 0x140a5971b: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x33;
    *(uint8_t*)0x7fff001fedb6 = 0x56;
    *(uint8_t*)0x7fff001fedb5 = 0x69;
    *(uint8_t*)0x7fff001fedb4 = 0x39;
    *(uint8_t*)0x7fff001fedb3 = 0xd9;
    *(uint8_t*)0x7fff001fedb2 = 0x85;
    *(uint8_t*)0x7fff001fedb1 = 0xcd;
    *(uint64_t*)0x7fff001fedb0 = v6218;

    // 0x140a5972c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x49;
    *(uint8_t*)0x7fff001fee26 = 0xd6;
    *(uint8_t*)0x7fff001fee25 = 0xdb;
    *(uint8_t*)0x7fff001fee24 = 0x15;
    *(uint8_t*)0x7fff001fee23 = 0x6f;
    *(uint8_t*)0x7fff001fee22 = 0xdc;
    *(uint8_t*)0x7fff001fee21 = 0xfe;
    *(uint64_t*)0x7fff001fee20 = v6238;

    // 0x140a5973d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x6e;
    *(uint8_t*)0x7fff001fed36 = 0x36;
    *(uint8_t*)0x7fff001fed35 = 0xe7;
    *(uint8_t*)0x7fff001fed34 = 0x75;
    *(uint8_t*)0x7fff001fed33 = 0xb8;
    *(uint8_t*)0x7fff001fed32 = 0x35;
    *(uint8_t*)0x7fff001fed31 = 0x70;
    *(uint64_t*)0x7fff001fed30 = v6258;

    // 0x140a59751: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xe4;
    *(uint8_t*)0x7fff001fee16 = 0x82;
    *(uint8_t*)0x7fff001fee15 = 0x60;
    *(uint8_t*)0x7fff001fee14 = 0x9e;
    *(uint8_t*)0x7fff001fee13 = 0xc;
    *(uint8_t*)0x7fff001fee12 = 0xdb;
    *(uint8_t*)0x7fff001fee11 = 0x1;
    *(uint64_t*)0x7fff001fee10 = v6278;

    // 0x140a59762: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xed;
    *(uint8_t*)0x7fff001fed3e = 0xd4;
    *(uint8_t*)0x7fff001fed3d = 0x2e;
    *(uint8_t*)0x7fff001fed3c = 0x84;
    *(uint8_t*)0x7fff001fed3b = 0x95;
    *(uint8_t*)0x7fff001fed3a = 0xa1;
    *(uint8_t*)0x7fff001fed39 = 0x61;
    *(uint64_t*)0x7fff001fed38 = v6298;

    // 0x140a5979d: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6352;

    // 0x140a597ae: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6372;

    // 0x140a597cc: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6415;

    // 0x140a597f4: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6453;

    // 0x140a59815: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6488;

    // 0x140a5982a: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6516;

    // 0x140a5986b: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x95;
    *(uint8_t*)0x7fff001fedbe = 0x37;
    *(uint8_t*)0x7fff001fedbd = 0x66;
    *(uint8_t*)0x7fff001fedbc = 0x91;
    *(uint8_t*)0x7fff001fedbb = 0xa7;
    *(uint8_t*)0x7fff001fedba = 0x60;
    *(uint8_t*)0x7fff001fedb9 = 0xd9;
    *(uint64_t*)0x7fff001fedb8 = v6579;

    // 0x140a59879: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6610;

    // 0x140a59887: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0xd0;
    *(uint8_t*)0x7fff001fedce = 0xfc;
    *(uint8_t*)0x7fff001fedcd = 0x67;
    *(uint8_t*)0x7fff001fedcc = 0x72;
    *(uint8_t*)0x7fff001fedcb = 0x84;
    *(uint8_t*)0x7fff001fedca = 0x20;
    *(uint8_t*)0x7fff001fedc9 = 0x29;
    *(uint64_t*)0x7fff001fedc8 = v6643;

    // 0x140a598ba: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6706;

    // 0x140a598ec: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6763;

    // 0x140a5990a: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6798;

    // 0x140a59925: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6831;

    // 0x140a59968: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6922;

    // 0x140a59973: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6937;

    // 0x140a59a58: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7171;

    // 0x140a59a8c: mov qword ptr [r13], r12
    *(uint8_t*)0x7fff001fee47 = 0xa3;
    *(uint8_t*)0x7fff001fee46 = 0x18;
    *(uint8_t*)0x7fff001fee45 = 0x4c;
    *(uint8_t*)0x7fff001fee44 = 0x75;
    *(uint8_t*)0x7fff001fee43 = 0xd1;
    *(uint8_t*)0x7fff001fee42 = 0xfb;
    *(uint8_t*)0x7fff001fee41 = 0x1;
    *(uint64_t*)0x7fff001fee40 = v7234;

    // 0x140a59a90: mov qword ptr [r13 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x32;
    *(uint8_t*)0x7fff001fee49 = 0xbb;
    *(uint64_t*)0x7fff001fee48 = v7224;

    // 0x140a59aa8: mov qword ptr [r13 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t322;
    *(uint8_t*)0x7fff001feece = t323;
    *(uint8_t*)0x7fff001feecd = t324;
    *(uint8_t*)0x7fff001feecc = t325;
    *(uint8_t*)0x7fff001feecb = t326;
    *(uint8_t*)0x7fff001feeca = t327;
    *(uint8_t*)0x7fff001feec9 = t328;
    *(uint64_t*)0x7fff001feec8 = v7276;

    // 0x140a59ac3: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t329;
    *(uint8_t*)0x7fff001fef2e = t330;
    *(uint8_t*)0x7fff001fef2d = t331;
    *(uint8_t*)0x7fff001fef2c = t332;
    *(uint8_t*)0x7fff001fef2b = t333;
    *(uint8_t*)0x7fff001fef2a = t334;
    *(uint8_t*)0x7fff001fef29 = t335;
    *(uint64_t*)0x7fff001fef28 = v7313;

    // 0x140a59adb: mov qword ptr [r13 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x95;
    *(uint8_t*)0x7fff001fef36 = 0x37;
    *(uint8_t*)0x7fff001fef35 = 0x66;
    *(uint8_t*)0x7fff001fef34 = 0x91;
    *(uint8_t*)0x7fff001fef33 = 0xa7;
    *(uint8_t*)0x7fff001fef32 = 0x60;
    *(uint8_t*)0x7fff001fef31 = 0xd9;
    *(uint64_t*)0x7fff001fef30 = v7358;

    // 0x140a59af6: mov qword ptr [r13 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7395;

    // 0x140a59afd: mov eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t336;

    // 0x140a59b15: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t337;
    *(uint8_t*)0x7fff001fefb6 = t338;
    *(uint8_t*)0x7fff001fefb5 = t339;
    *(uint8_t*)0x7fff001fefb4 = t340;
    *(uint8_t*)0x7fff001fefb3 = t291;
    *(uint8_t*)0x7fff001fefb2 = t292;
    *(uint8_t*)0x7fff001fefb1 = t293;
    *(uint64_t*)0x7fff001fefb0 = v7433;

    // 0x140a59b3b: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf0;
    *(uint8_t*)0x7fff001fefde = 0x10;
    *(uint8_t*)0x7fff001fefdd = 0xe7;
    *(uint8_t*)0x7fff001fefdc = 0x25;
    *(uint8_t*)0x7fff001fefdb = 0xd7;
    *(uint8_t*)0x7fff001fefda = 0x67;
    *(uint8_t*)0x7fff001fefd9 = 0xee;
    *(uint64_t*)0x7fff001fefd8 = v7478;

    // 0x140a59b57: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t341;
    *(uint8_t*)0x7fff001fefe6 = t342;
    *(uint8_t*)0x7fff001fefe5 = t343;
    *(uint8_t*)0x7fff001fefe4 = t344;
    *(uint8_t*)0x7fff001fefe3 = t345;
    *(uint8_t*)0x7fff001fefe2 = t346;
    *(uint8_t*)0x7fff001fefe1 = t347;
    *(uint64_t*)0x7fff001fefe0 = v7507;

    // 0x1403c7362: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x73;
    *(uint64_t*)0x7fff001fee38 = 0x1403c7367;

    // 0x1403c736f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x73;
    *(uint64_t*)0x7fff001feff8 = 0x1403c7373;

    // 0x95376691a760f14a: add byte ptr [rax], al
    *(uint8_t*)0x95376691a760d9e0 = 0x40;
```
