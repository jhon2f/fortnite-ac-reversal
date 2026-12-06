# Devirtualized pseudocode — chain bdll_1803be818

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803be818` |
| seed | `0x25e9a0e57190b39d` |
| insns_emulated | `4000` |
| expected_insns | `769` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18c2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 735 |
| raw mem_writes | 7286 |
| stmts after lifting | 8021 |
| constant-only writes before fold | 7368 |
| constant-only writes after fold  | 7368 |
| byte-stores coalesced | 94 |
| stmts killed by DCE | 6837 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x18c4
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2809)
    t2 = (v2845 + v2838)
    t3 = (v2872 + v2864)
    t4 = (v3185 - v2809)
    t5 = (v3187 - v2886)
    t6 = (v3796 ^ v3794)
    t7 = (v3798 * v3794)
    t8 = (v3809 >> 0x3c)
    t9 = (v3818 >> 0x20)
   t10 = (v3820 >> (zext<64>(extract<7:0>(v3811)) & 0x3f))
   t11 = (v3836 ^ v3834)
   t12 = (v3838 * v3834)
   t13 = (v3849 >> 0x3c)
   t14 = (v3858 >> 0x20)
   t15 = (v3860 >> (zext<64>(extract<7:0>(v3851)) & 0x3f))
   t16 = (v3827 ^ v3805)
   t17 = (v3874 * v3794)
   t18 = (v3867 ^ v3845)
   t19 = (v3885 * v3834)
   t20 = (v3881 ^ v3892)
   t21 = (v3903 ^ v3896)
   t22 = (v3914 ^ v3912)
   t23 = (v3916 * v3912)
   t24 = (v3927 >> 0x3c)
   t25 = (v3936 >> 0x20)
   t26 = (v3938 >> (zext<64>(extract<7:0>(v3929)) & 0x3f))
   t27 = (v3945 ^ v3923)
   t28 = (v3952 * v3912)
   t29 = (v3959 ^ v3892)
   t30 = (v3970 ^ v3963)
   t31 = (v3972 | v3905)
   t32 = concat(0x0, ((v4024 == 1) ? 0x1 : 0x0))
   t33 = (v4054 ^ v4039)
   t34 = (v4056 * v4039)
   t35 = (v4067 >> 0x3c)
   t36 = (v4076 >> 0x20)
   t37 = (v4078 >> (zext<64>(extract<7:0>(v4069)) & 0x3f))
   t38 = (v4085 ^ v4063)
   t39 = (v4099 * v4039)
   t40 = (v4106 ^ v3892)
   t41 = (v4117 ^ v4110)
   t42 = concat(0x0, ((v4124 == 1) ? 0x1 : 0x0))
   t43 = (v4165 ^ v4163)
   t44 = (v4167 * v4163)
   t45 = (v4178 >> 0x3c)
   t46 = (v4187 >> 0x20)
   t47 = (v4189 >> (zext<64>(extract<7:0>(v4180)) & 0x3f))
   t48 = (v4196 ^ v4174)
   t49 = (v4203 * v4163)
   t50 = (v4210 ^ v3892)
   t51 = (v4214 - v3782)
   t52 = (v4237 + v4229)
   t53 = (v4810 * v4808)
   t54 = zext<?>(v4843)
   t55 = zext<?>(v4846)
   t56 = zext<?>(v4854)
   t57 = zext<?>(v4863)
   t58 = zext<?>(v4868)
   t59 = zext<?>(v4876)
   t60 = zext<?>(v4885)
   t61 = zext<?>(v4894)
   t62 = zext<?>(v4903)
   t63 = (v4911 >> 0x1d)
   t64 = (v4920 >> 0x1c)
   t65 = zext<?>(v4929)
   t66 = concat(0x0, ((v4946 == 1) ? 0x1 : 0x0))
   t67 = concat(0x0, (((~(v4963) & ~(v4967)) == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4971)
   t69 = zext<?>(v4982)
   t70 = zext<?>(v4987)
   t71 = zext<?>(v4995)
   t72 = zext<?>(v5004)
   t73 = zext<?>(v5013)
   t74 = (v5005 << 0x1d)
   t75 = (v4904 | v5021)
   t76 = (v5035 >> 0x3a)
   t77 = concat(extract<63:8>(v4972), ((v5049 == 1) ? 0x1 : 0x0))
   t78 = concat(0x0, (((v4946 == 1) ? 0x1 : 0x0) & ((v5049 == 1) ? 0x1 : 0x0)))
   t79 = concat(0x124ea5, ((v5062 == 1) ? 0x1 : 0x0))
   t80 = concat(0x124ea5, (((v5062 == 1) ? 0x1 : 0x0) | (((v4946 == 1) ? 0x1 : 0x0) & ((v5049 == 1) ? 0x1 : 0x0))))
   t81 = zext<?>(v5077)
   t82 = concat(0x0, ((v5083 == 1) ? 0x1 : 0x0))
   t83 = concat(0x0, ((((~(v4963) & ~(v4967)) == 1) ? 0x1 : 0x0) & ((v5083 == 1) ? 0x1 : 0x0)))
   t84 = concat(extract<63:8>(v5014), (((~(v5096) & ~(v5100)) == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v5014), ((((~(v5096) & ~(v5100)) == 1) ? 0x1 : 0x0) | ((((~(v4963) & ~(v4967)) == 1) ? 0x1 : 0x0) & ((v5083 == 1) ? 0x1 : 0x0))))
   t86 = concat(0x124ea5, ((((v5062 == 1) ? 0x1 : 0x0) | (((v4946 == 1) ? 0x1 : 0x0) & ((v5049 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5037)))
   t87 = concat(0x124ea5, (((((v5062 == 1) ? 0x1 : 0x0) | (((v4946 == 1) ? 0x1 : 0x0) & ((v5049 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5037)) - (((((~(v5096) & ~(v5100)) == 1) ? 0x1 : 0x0) | ((((~(v4963) & ~(v4967)) == 1) ? 0x1 : 0x0) & ((v5083 == 1) ? 0x1 : 0x0))) + zext<?>(v5119))))
   t88 = (v5129 & v5028)
   t89 = zext<?>(v5139)
   t90 = (v5140 << 0x3a)
   t91 = (v5131 | v5142)
   t92 = concat(extract<63:8>(v4972), 0x1)
   t93 = (v5171 | v4019)
   t94 = (v5182 + v5180)
   t95 = concat(0x0, ((v5178 == 0) ? 0x1 : 0x0))
   t96 = concat(0x0, (((v5178 == 0) ? 0x1 : 0x0) | 0x1))
   t97 = concat(0x0, ((((v5178 == 0) ? 0x1 : 0x0) | 0x1) & 0xab))
   t98 = zext<?>(v5269)
   t99 = (v5201 - v5149)
  t100 = (v5279 * v5272)
  t101 = (v5287 + v5149)
  t102 = (v5203 - v5207)
  t103 = (v5310 * v5272)
  t104 = (v5444 * v5446)
  t105 = (v5331 + v5318)
  t106 = concat(extract<63:8>(v5820), 0x0)
  t107 = (v6216 - v6218)
  t108 = (v6220 - v6176)
  t109 = (v6244 + v6236)
  t110 = (v6246 + v4682)
  t111 = (v6176 + v6218)
  t112 = (v6278 + v6270)
  t113 = extract<63:56>(v2059)
  t114 = extract<55:48>(v2059)
  t115 = extract<47:40>(v2059)
  t116 = extract<39:32>(v2059)
  t117 = extract<31:24>(v2059)
  t118 = extract<23:16>(v2059)
  t119 = extract<15:8>(v2059)
  t120 = extract<63:56>(v2050)
  t121 = extract<55:48>(v2050)
  t122 = extract<47:40>(v2050)
  t123 = extract<39:32>(v2050)
  t124 = extract<31:24>(v2050)
  t125 = extract<23:16>(v2050)
  t126 = extract<15:8>(v2050)
  t127 = extract<63:56>(v2056)
  t128 = extract<55:48>(v2056)
  t129 = extract<47:40>(v2056)
  t130 = extract<39:32>(v2056)
  t131 = extract<31:24>(v2056)
  t132 = extract<23:16>(v2056)
  t133 = extract<15:8>(v2056)
  t134 = extract<63:56>(v2048)
  t135 = extract<55:48>(v2048)
  t136 = extract<47:40>(v2048)
  t137 = extract<39:32>(v2048)
  t138 = extract<31:24>(v2048)
  t139 = extract<23:16>(v2048)
  t140 = extract<15:8>(v2048)
  t141 = extract<63:56>(v2049)
  t142 = extract<55:48>(v2049)
  t143 = extract<47:40>(v2049)
  t144 = extract<39:32>(v2049)
  t145 = extract<31:24>(v2049)
  t146 = extract<23:16>(v2049)
  t147 = extract<15:8>(v2049)
  t148 = extract<63:56>(v2055)
  t149 = extract<55:48>(v2055)
  t150 = extract<47:40>(v2055)
  t151 = extract<39:32>(v2055)
  t152 = extract<31:24>(v2055)
  t153 = extract<23:16>(v2055)
  t154 = extract<15:8>(v2055)
  t155 = extract<63:56>(v2054)
  t156 = extract<55:48>(v2054)
  t157 = extract<47:40>(v2054)
  t158 = extract<39:32>(v2054)
  t159 = extract<31:24>(v2054)
  t160 = extract<23:16>(v2054)
  t161 = extract<15:8>(v2054)
  t162 = extract<63:56>(v2051)
  t163 = extract<55:48>(v2051)
  t164 = extract<47:40>(v2051)
  t165 = extract<39:32>(v2051)
  t166 = extract<31:24>(v2051)
  t167 = extract<23:16>(v2051)
  t168 = extract<15:8>(v2051)
  t169 = extract<63:56>(v2247)
  t170 = extract<55:48>(v2247)
  t171 = extract<47:40>(v2247)
  t172 = extract<39:32>(v2247)
  t173 = extract<31:24>(v2247)
  t174 = extract<23:16>(v2247)
  t175 = extract<15:8>(v2247)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2053)
  t184 = extract<55:48>(v2053)
  t185 = extract<47:40>(v2053)
  t186 = extract<39:32>(v2053)
  t187 = extract<31:24>(v2053)
  t188 = extract<23:16>(v2053)
  t189 = extract<15:8>(v2053)
  t190 = extract<63:56>(v2057)
  t191 = extract<55:48>(v2057)
  t192 = extract<47:40>(v2057)
  t193 = extract<39:32>(v2057)
  t194 = extract<31:24>(v2057)
  t195 = extract<23:16>(v2057)
  t196 = extract<15:8>(v2057)
  t197 = extract<63:56>(v2809)
  t198 = extract<55:48>(v2809)
  t199 = extract<47:40>(v2809)
  t200 = extract<39:32>(v2809)
  t201 = extract<31:24>(v2809)
  t202 = extract<23:16>(v2809)
  t203 = extract<15:8>(v2809)
  t204 = extract<63:56>(v2882)
  t205 = extract<55:48>(v2882)
  t206 = extract<47:40>(v2882)
  t207 = extract<39:32>(v2882)
  t208 = extract<31:24>(v2882)
  t209 = extract<23:16>(v2882)
  t210 = extract<15:8>(v2882)
  t211 = extract<63:56>(v4019)
  t212 = extract<55:48>(v4019)
  t213 = extract<47:40>(v4019)
  t214 = extract<39:32>(v4019)
  t215 = extract<31:24>(v4019)
  t216 = extract<23:16>(v4019)
  t217 = extract<15:8>(v4019)
  t218 = extract<63:56>(v3792)
  t219 = extract<55:48>(v3792)
  t220 = extract<47:40>(v3792)
  t221 = extract<39:32>(v3792)
  t222 = extract<31:24>(v3792)
  t223 = extract<23:16>(v3792)
  t224 = extract<15:8>(v3792)
  t225 = extract<63:56>(v4119)
  t226 = extract<55:48>(v4119)
  t227 = extract<47:40>(v4119)
  t228 = extract<39:32>(v4119)
  t229 = extract<31:24>(v4119)
  t230 = extract<23:16>(v4119)
  t231 = extract<15:8>(v4119)
  t232 = extract<63:56>(v4820)
  t233 = extract<55:48>(v4820)
  t234 = extract<47:40>(v4820)
  t235 = extract<39:32>(v4820)
  t236 = extract<31:24>(v4820)
  t237 = extract<23:16>(v4820)
  t238 = extract<15:8>(v4820)
  t239 = extract<31:0>(v4841)
  t240 = (v4843 & 0xd6766aa)
  t241 = (v4846 + v4846)
  t242 = extract<31:0>((v4841 + v4839))
  t243 = (v4863 & 0x1fffffff)
  t244 = -(v4854)
  t245 = (v4876 + extract<31:0>(v4841))
  t246 = (v4885 + 0xd6766aa)
  t247 = (v4894 & 0x1fffffff)
  t248 = (extract<31:0>(v4922) & 0x49d4ac8)
  t249 = (v4868 - 0xd6766aa)
  t250 = (v4903 - v4868)
  t251 = (extract<31:0>(v4913) + extract<31:0>(v4952))
  t252 = extract<31:0>((v4972 + v4980))
  t253 = (v4982 & 0x1fffffff)
  t254 = (v4982 - v4929)
  t255 = (v4995 - extract<31:0>(v4969))
  t256 = (0x1fffffff & v5004)
  t257 = (v4971 & 0x1fffffff)
  t258 = (v4987 - 0x124ea564)
  t259 = (v4929 | extract<31:0>(v4969))
  t260 = (v5013 - v4987)
  t261 = (((((v5062 == 1) ? 0x1 : 0x0) | (((v4946 == 1) ? 0x1 : 0x0) & ((v5049 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5037)) - (((((~(v5096) & ~(v5100)) == 1) ? 0x1 : 0x0) | ((((~(v4963) & ~(v4967)) == 1) ? 0x1 : 0x0) & ((v5083 == 1) ? 0x1 : 0x0))) + zext<?>(v5119)))
  t262 = zext<?>(v5138)
  t263 = extract<63:56>(v5211)
  t264 = extract<55:48>(v5211)
  t265 = extract<47:40>(v5211)
  t266 = extract<39:32>(v5211)
  t267 = extract<31:24>(v5211)
  t268 = extract<23:16>(v5211)
  t269 = extract<15:8>(v5211)
  t270 = ((((v5178 == 0) ? 0x1 : 0x0) | 0x1) & 0xab)
  t271 = zext<?>(v5268)
  t272 = extract<63:56>(v5291)
  t273 = extract<55:48>(v5291)
  t274 = extract<47:40>(v5291)
  t275 = extract<39:32>(v5291)
  t276 = extract<31:24>(v5291)
  t277 = extract<23:16>(v5291)
  t278 = extract<15:8>(v5291)
  t279 = extract<63:56>(v5207)
  t280 = extract<55:48>(v5207)
  t281 = extract<47:40>(v5207)
  t282 = extract<39:32>(v5207)
  t283 = extract<31:24>(v5207)
  t284 = extract<23:16>(v5207)
  t285 = extract<15:8>(v5207)
  t286 = extract<63:56>(v5513)
  t287 = extract<55:48>(v5513)
  t288 = extract<47:40>(v5513)
  t289 = extract<39:32>(v5513)
  t290 = extract<31:24>(v5513)
  t291 = extract<23:16>(v5513)
  t292 = extract<15:8>(v5513)
  t293 = extract<63:56>(v5794)
  t294 = extract<55:48>(v5794)
  t295 = extract<47:40>(v5794)
  t296 = extract<39:32>(v5794)
  t297 = extract<31:24>(v5794)
  t298 = extract<23:16>(v5794)
  t299 = extract<15:8>(v5794)
  t300 = extract<63:56>(v5807)
  t301 = extract<55:48>(v5807)
  t302 = extract<47:40>(v5807)
  t303 = extract<39:32>(v5807)
  t304 = extract<31:24>(v5807)
  t305 = extract<23:16>(v5807)
  t306 = extract<15:8>(v5807)
  t307 = extract<63:56>(v5820)
  t308 = extract<55:48>(v5820)
  t309 = extract<47:40>(v5820)
  t310 = extract<39:32>(v5820)
  t311 = extract<31:24>(v5820)
  t312 = extract<23:16>(v5820)
  t313 = extract<15:8>(v5820)
  t314 = extract<63:56>(v5456)
  t315 = extract<55:48>(v5456)
  t316 = extract<47:40>(v5456)
  t317 = extract<39:32>(v5456)
  t318 = extract<31:24>(v5456)
  t319 = extract<23:16>(v5456)
  t320 = extract<15:8>(v5456)
  t321 = extract<63:56>(v6292)
  t322 = extract<55:48>(v6292)
  t323 = extract<47:40>(v6292)
  t324 = extract<39:32>(v6292)
  t325 = extract<31:24>(v6292)
  t326 = extract<23:16>(v6292)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180d88f7c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1814c8048: mov rbp, rsp
    rbp = v2774;

    // 0x1814c8052: mov rcx, r12
    rcx = v2673;

    // 0x1814c8059: mov rbx, qword ptr [r12 + 0xb8]
    rbx = v2054;

    // 0x1814c8061: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x1814c8069: mov r12, qword ptr [r12 + 0x170]
    r12 = v2411;

    // 0x1814c8071: mov rsi, qword ptr [rcx + 0x199]
    rsi = v2735;

    // 0x1814c8097: sub rax, rbx
    rax = t1;

    // 0x1814c809e: add rax, rcx
    rax = t2;

    // 0x1814c80ab: add rcx, rax
    rcx = t3;

    // 0x1814c80ae: imul rcx, rdx
    rcx = v2874;

    // 0x1814c80b2: mov r14, rcx
    r14 = v2882;

    // 0x1814c80c3: mov rcx, rsi
    rcx = v2815;

    // 0x1814c80dc: mov r15, rcx
    r15 = v2901;

    // 0x1814c80f1: mov rdi, r12
    rdi = v2813;

    // 0x1814c80f4: xor rdi, rax
    rdi = v2947;

    // 0x1814c80fb: mov rcx, rdi
    rcx = v2958;

    // 0x1814c8102: mov r8, rdi
    r8 = v2958;

    // 0x1814c810f: mov r11, r8
    r11 = v2987;

    // 0x1814c811c: mov r9, r12
    r9 = v2813;

    // 0x1814c811f: xor r9, r8
    r9 = v2996;

    // 0x1814c8126: mov rcx, r9
    rcx = v3007;

    // 0x1814c812d: mov rdi, r9
    rdi = v3007;

    // 0x1814c814c: mov r8, r12
    r8 = v2813;

    // 0x1814c814f: xor r8, rax
    r8 = v3051;

    // 0x1814c8156: mov rcx, r8
    rcx = v3062;

    // 0x1814c815d: mov r9, r8
    r9 = v3062;

    // 0x1814c8188: mov r9, r12
    r9 = v2813;

    // 0x1814c818b: xor r9, rax
    r9 = v3118;

    // 0x1814c8192: mov rcx, r9
    rcx = v3129;

    // 0x1814c8199: mov r10, r9
    r10 = v3129;

    // 0x1814c81a0: shr r10, cl
    r10 = v3144;

    // 0x1814c81c1: sub rax, rbx
    rax = t4;

    // 0x1814c81c4: sub rax, r14
    rax = t5;

    // 0x1814c81f8: mov r9, r12
    r9 = v2813;

    // 0x1814c81fb: xor r9, r8
    r9 = v3262;

    // 0x1814c8202: mov rcx, r9
    rcx = v3273;

    // 0x1814c8209: mov r10, r9
    r10 = v3273;

    // 0x1814c8234: mov rbx, rcx
    rbx = v3334;

    // 0x1814c8248: mov rdi, r12
    rdi = v2813;

    // 0x1814c824b: xor rdi, r9
    rdi = v3354;

    // 0x1814c8252: mov rcx, rdi
    rcx = v3365;

    // 0x1814c8259: mov r8, rdi
    r8 = v3365;

    // 0x1814c8270: mov r11, r12
    r11 = v2813;

    // 0x1814c8273: xor r11, r10
    r11 = v3401;

    // 0x1814c827a: mov rcx, r11
    rcx = v3412;

    // 0x1814c8281: mov rdi, r11
    rdi = v3412;

    // 0x1814c82a3: mov r10, r12
    r10 = v2813;

    // 0x1814c82a6: xor r10, r9
    r10 = v3463;

    // 0x1814c82ad: mov rcx, r10
    rcx = v3474;

    // 0x1814c82b4: mov r11, r10
    r11 = v3474;

    // 0x1814c82f5: sub r8, rax
    r8 = v3552;

    // 0x1814c8303: imul r8, r10
    r8 = v3554;

    // 0x1814c8317: mov r10, r12
    r10 = v2813;

    // 0x1814c831a: xor r10, r9
    r10 = v3588;

    // 0x1814c8321: mov rcx, r10
    rcx = v3599;

    // 0x1814c8328: mov r11, r10
    r11 = v3599;

    // 0x1814c832f: shr r11, cl
    r11 = v3614;

    // 0x1814c8350: mov r11, rdx
    r11 = v3670;

    // 0x1814c835d: mov r9, r12
    r9 = v2813;

    // 0x1814c8360: xor r9, rdx
    r9 = v3674;

    // 0x1814c8367: mov rcx, r9
    rcx = v3685;

    // 0x1814c836e: mov r10, r9
    r10 = v3685;

    // 0x1814c838f: add r8, rax
    r8 = v3575;

    // 0x1814c83a6: add r13, r8
    r13 = v3752;

    // 0x1814c83a9: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x1814c83ad: mov rsi, qword ptr [rax + 0x120]
    rsi = v2058;

    // 0x1814c83be: mov r9, rsi
    r9 = v3792;

    // 0x1814c83c1: xor r9, r8
    r9 = t6;

    // 0x1814c83c4: imul r9, r8
    r9 = t7;

    // 0x1814c83c8: mov rcx, r9
    rcx = v3805;

    // 0x1814c83cb: shr rcx, 0x3c
    rcx = t8;

    // 0x1814c83cf: mov rdi, r9
    rdi = v3805;

    // 0x1814c83d2: shr rdi, 0x20
    rdi = t9;

    // 0x1814c83d6: shr rdi, cl
    rdi = t10;

    // 0x1814c83e3: mov r11, rsi
    r11 = v3792;

    // 0x1814c83e6: xor r11, r10
    r11 = t11;

    // 0x1814c83e9: imul r11, r10
    r11 = t12;

    // 0x1814c83ed: mov rcx, r11
    rcx = v3845;

    // 0x1814c83f0: shr rcx, 0x3c
    rcx = t13;

    // 0x1814c83f4: mov rdx, r11
    rdx = v3845;

    // 0x1814c83f7: shr rdx, 0x20
    rdx = t14;

    // 0x1814c83fb: shr rdx, cl
    rdx = t15;

    // 0x1814c83fe: xor rdi, r9
    rdi = t16;

    // 0x1814c8401: imul rdi, r8
    rdi = t17;

    // 0x1814c8405: xor rdx, r11
    rdx = t18;

    // 0x1814c8408: imul rdx, r10
    rdx = t19;

    // 0x1814c840c: xor rdi, rdx
    rdi = t20;

    // 0x1814c8419: xor r8, rdi
    r8 = t21;

    // 0x1814c8426: mov r9, rsi
    r9 = v3792;

    // 0x1814c8429: xor r9, rdi
    r9 = t22;

    // 0x1814c842c: imul r9, rdi
    r9 = t23;

    // 0x1814c8430: mov rcx, r9
    rcx = v3923;

    // 0x1814c8433: shr rcx, 0x3c
    rcx = t24;

    // 0x1814c8437: mov r10, r9
    r10 = v3923;

    // 0x1814c843a: shr r10, 0x20
    r10 = t25;

    // 0x1814c843e: shr r10, cl
    r10 = t26;

    // 0x1814c8441: xor r10, r9
    r10 = t27;

    // 0x1814c8444: imul r10, rdi
    r10 = t28;

    // 0x1814c8448: xor r10, rdx
    r10 = t29;

    // 0x1814c8455: xor rdi, r10
    rdi = t30;

    // 0x1814c8458: mov rax, r15
    rax = v2932;

    // 0x1814c845d: mov r10, qword ptr [rbp - 0x18]
    r10 = v2934;

    // 0x1814c847f: or rdi, r8
    rdi = t31;

    // 0x1814c8486: sete bl
    rbx = t32;

    // 0x1814c8493: mov r9, rsi
    r9 = v3792;

    // 0x1814c849a: mov r8, rsi
    r8 = v3792;

    // 0x1814c849d: xor r8, rdi
    r8 = t33;

    // 0x1814c84a0: imul r8, rdi
    r8 = t34;

    // 0x1814c84a4: mov rcx, r8
    rcx = v4063;

    // 0x1814c84a7: shr rcx, 0x3c
    rcx = t35;

    // 0x1814c84ab: mov r15, r8
    r15 = v4063;

    // 0x1814c84ae: shr r15, 0x20
    r15 = t36;

    // 0x1814c84b2: shr r15, cl
    r15 = t37;

    // 0x1814c84b8: xor r15, r8
    r15 = t38;

    // 0x1814c84bb: imul r15, rdi
    r15 = t39;

    // 0x1814c84bf: xor r15, rdx
    r15 = t40;

    // 0x1814c84cc: xor rcx, r15
    rcx = t41;

    // 0x1814c84d8: sete sil
    rsi = t42;

    // 0x1814c84e1: mov r11, rsi
    r11 = v4143;

    // 0x1814c84f5: mov rdi, r9
    rdi = v4041;

    // 0x1814c84f8: xor rdi, rsi
    rdi = t43;

    // 0x1814c84fb: imul rdi, rsi
    rdi = t44;

    // 0x1814c84ff: mov rcx, rdi
    rcx = v4174;

    // 0x1814c8502: shr rcx, 0x3c
    rcx = t45;

    // 0x1814c8506: mov r8, rdi
    r8 = v4174;

    // 0x1814c8509: shr r8, 0x20
    r8 = t46;

    // 0x1814c850d: shr r8, cl
    r8 = t47;

    // 0x1814c8510: xor r8, rdi
    r8 = t48;

    // 0x1814c8513: imul r8, rsi
    r8 = t49;

    // 0x1814c8517: xor r8, rdx
    r8 = t50;

    // 0x1814c851a: sub r8, r13
    r8 = t51;

    // 0x1814c851d: sub r8, r14
    r8 = v4221;

    // 0x1814c852a: add r10, r8
    r10 = t52;

    // 0x1814c8541: mov rdx, rax
    rdx = v3979;

    // 0x1814c8556: mov rdi, r12
    rdi = v2813;

    // 0x1814c8559: mov rbx, r12
    rbx = v2813;

    // 0x1814c855c: xor rbx, rsi
    rbx = v4283;

    // 0x1814c8563: mov rcx, rbx
    rcx = v4296;

    // 0x1814c856a: mov r8, rbx
    r8 = v4296;

    // 0x1814c8585: mov r15, r12
    r15 = v2813;

    // 0x1814c8588: xor r15, rbx
    r15 = v4336;

    // 0x1814c858f: mov rcx, r15
    rcx = v4347;

    // 0x1814c8596: mov rsi, r15
    rsi = v4347;

    // 0x1814c85c1: mov rbx, r12
    rbx = v2813;

    // 0x1814c85c4: xor rbx, r8
    rbx = v4403;

    // 0x1814c85cb: mov rcx, rbx
    rcx = v4414;

    // 0x1814c85d2: mov r12, rbx
    r12 = v4414;

    // 0x1814c8603: mov r11, r14
    r11 = v4015;

    // 0x1814c8606: add r8, r13
    r8 = v3782;

    // 0x1814c862b: mov rdx, rdi
    rdx = v4285;

    // 0x1814c8632: xor rdx, r12
    rdx = v4527;

    // 0x1814c8639: mov rcx, rdx
    rcx = v4549;

    // 0x1814c8640: mov rax, rdx
    rax = v4549;

    // 0x1814c8675: mov rdx, rdi
    rdx = v4285;

    // 0x1814c8678: xor rdx, rax
    rdx = v4622;

    // 0x1814c867f: mov rcx, rdx
    rcx = v4633;

    // 0x1814c8686: mov rdi, rdx
    rdi = v4633;

    // 0x1814c86a5: mov rax, rdi
    rax = v4682;

    // 0x1814c86ab: sub rax, r11
    rax = v4702;

    // 0x1814c86ae: sub rax, r10
    rax = v4710;

    // 0x1814c86b1: sub rax, rbx
    rax = v4718;

    // 0x1814c86c1: mov r11, qword ptr [rbp - 0x48]
    r11 = v2673;

    // 0x1814c86c5: mov rax, qword ptr [r11]
    rax = v2710;

    // 0x1814c86cf: add r8, rbx
    r8 = v4759;

    // 0x1814c86e3: add rax, rcx
    rax = v4777;

    // 0x1814c86ea: mov rax, qword ptr [r11 + 8]
    rax = v2059;

    // 0x1814c86f8: imul rcx, rax
    rcx = t53;

    // 0x1814c8700: add rcx, rax
    rcx = v4808;

    // 0x1814c870c: mov r15, qword ptr [rbp - 0x20]
    r15 = v3792;

    // 0x1814c8710: mov ecx, r15d
    rcx = t54;

    // 0x1814c8713: and ecx, eax
    rcx = t55;

    // 0x1814c8715: add ecx, ecx
    rcx = t56;

    // 0x1814c8717: lea r9d, [r15 + rax]
    r9 = t57;

    // 0x1814c8720: and r9d, edx
    r9 = t58;

    // 0x1814c8723: neg ecx
    rcx = t59;

    // 0x1814c8725: add ecx, r15d
    rcx = t60;

    // 0x1814c8728: add ecx, 0xd6766aa
    rcx = t61;

    // 0x1814c872e: and ecx, edx
    rcx = t62;

    // 0x1814c8730: mov r8, r15
    r8 = v4841;

    // 0x1814c8733: shr r8, 0x1d
    r8 = t63;

    // 0x1814c8737: mov rsi, r15
    rsi = v4841;

    // 0x1814c873a: shr rsi, 0x1c
    rsi = t64;

    // 0x1814c873e: and esi, 0x49d4ac8
    rsi = t65;

    // 0x1814c8749: setb bl
    rbx = t66;

    // 0x1814c8751: seta dil
    rdi = t67;

    // 0x1814c8755: add r8d, ebx
    r8 = t68;

    // 0x1814c875d: lea r9d, [r8 + rax]
    r9 = t69;

    // 0x1814c8761: mov r10d, r9d
    r10 = t69;

    // 0x1814c8764: and r10d, edx
    r10 = t70;

    // 0x1814c8767: sub r9d, esi
    r9 = t71;

    // 0x1814c876a: sub r9d, edi
    r9 = t72;

    // 0x1814c876d: and edx, r9d
    rdx = t73;

    // 0x1814c8770: shl r9, 0x1d
    r9 = t74;

    // 0x1814c8774: or rcx, r9
    rcx = t75;

    // 0x1814c8777: mov r9, r15
    r9 = v4841;

    // 0x1814c877a: shr r9, 0x3a
    r9 = t76;

    // 0x1814c8785: sete r8b
    r8 = t77;

    // 0x1814c8789: and bl, r8b
    rbx = t78;

    // 0x1814c878f: setb al
    rax = t79;

    // 0x1814c8792: or al, bl
    rax = t80;

    // 0x1814c8794: or esi, edi
    rsi = t81;

    // 0x1814c8796: sete bl
    rbx = t82;

    // 0x1814c8799: and dil, bl
    rdi = t83;

    // 0x1814c879f: seta dl
    rdx = t84;

    // 0x1814c87a2: or dl, dil
    rdx = t85;

    // 0x1814c87a5: add al, r9b
    rax = t86;

    // 0x1814c87ad: sbb al, dl
    rax = t87;

    // 0x1814c87b9: and rdx, rcx
    rdx = t88;

    // 0x1814c87bc: movzx eax, al
    rax = t89;

    // 0x1814c87bf: shl rax, 0x3a
    rax = t90;

    // 0x1814c87c3: or rdx, rax
    rdx = t91;

    // 0x1814c87c6: mov r9, qword ptr [rbp - 0x58]
    r9 = v3979;

    // 0x1814c87cf: mov r8b, byte ptr [rbp - 0x40]
    r8 = t92;

    // 0x1814c87d6: mov rax, qword ptr [rbp - 8]
    rax = v4119;

    // 0x1814c87da: or rax, qword ptr [rbp - 0x28]
    rax = t93;

    // 0x1814c87de: mov rax, qword ptr [rbp - 0x38]
    rax = v2809;

    // 0x1814c87e2: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2882;

    // 0x1814c87e6: lea rdi, [rcx + rax]
    rdi = t94;

    // 0x1814c87ea: mov r10, r11
    r10 = v4744;

    // 0x1814c87ed: mov rax, qword ptr [r11 + 0x50]
    rax = v2234;

    // 0x1814c87f5: mov rax, qword ptr [r11 + 0x78]
    rax = v2048;

    // 0x1814c87f9: mov r13, qword ptr [r11 + 0x80]
    r13 = v2049;

    // 0x1814c8807: mov r12, qword ptr [r11 + 0xf0]
    r12 = v2247;

    // 0x1814c8815: mov r11, qword ptr [r11 + 0x138]
    r11 = v2053;

    // 0x1814c8828: mov r10, qword ptr [rbp - 0x10]
    r10 = v3203;

    // 0x1814c8834: setne dil
    rdi = t95;

    // 0x1814c8838: or dil, r8b
    rdi = t96;

    // 0x1814c883b: and dil, bl
    rdi = t97;

    // 0x1814c8841: mov r10, qword ptr [rbp - 0x50]
    r10 = v4479;

    // 0x1814c8848: movzx edi, dil
    rdi = t98;

    // 0x1814c884c: or r8d, edi
    r8 = t98;

    // 0x1814c884f: sub rax, rdx
    rax = t99;

    // 0x1814c8852: imul rax, r8
    rax = t100;

    // 0x1814c8856: add rax, rdx
    rax = t101;

    // 0x1814c885d: sub r13, r12
    r13 = t102;

    // 0x1814c8860: mov rdi, r12
    rdi = v5207;

    // 0x1814c8867: imul r13, r8
    r13 = t103;

    // 0x1814c887d: add r12, rsi
    r12 = v5205;

    // 0x1814c889e: mov rdx, rsi
    rdx = v5364;

    // 0x1814c88b6: add rcx, rdx
    rcx = v5209;

    // 0x1814c88b9: sub r11, rdx
    r11 = v5399;

    // 0x1814c88bc: mov rdx, r14
    rdx = v4664;

    // 0x1814c88c7: add r11, rcx
    r11 = v5403;

    // 0x1814c88d4: mov rax, qword ptr [rbp - 8]
    rax = v5211;

    // 0x1814c88d8: imul r14, rax
    r14 = t104;

    // 0x1814c88e0: add r14, rax
    r14 = v5446;

    // 0x1814c88e8: mov r8, qword ptr [rbp - 0x10]
    r8 = v5228;

    // 0x1814c890c: add r13, rdi
    r13 = t105;

    // 0x1814c8929: mov rax, rcx
    rax = v5568;

    // 0x1814c8930: or r9, rax
    r9 = v5578;

    // 0x1814c8975: mov r9, r8
    r9 = v5685;

    // 0x1814c897c: or r13, r9
    r13 = v5704;

    // 0x1814c8999: mov rax, qword ptr [rbp - 0x18]
    rax = v4789;

    // 0x1814c899d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x1814c89a4: mov rax, qword ptr [rbp - 0x68]
    rax = v4820;

    // 0x1814c89ac: mov rax, qword ptr [rbp - 0x28]
    rax = v5291;

    // 0x1814c89b4: mov rax, qword ptr [rbp - 8]
    rax = v5513;

    // 0x1814c89d4: mov r12, rdx
    r12 = v5781;

    // 0x1814c89d7: seta al
    rax = t106;

    // 0x1814c89da: or al, cl
    rax = t106;

    // 0x1814c89dc: xor al, r10b
    rax = t106;

    // 0x1814c89e6: btr r13, 0x3f
    r13 = v5711;

    // 0x1814c89eb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5228;

    // 0x1814c89ef: sub r13, rdx
    r13 = v5894;

    // 0x1814c89f2: add r13, rax
    r13 = v5886;

    // 0x1814c89f5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3562;

    // 0x1814c8a00: add r13, rdx
    r13 = v5896;

    // 0x1814c8a03: mov r10, qword ptr [rbp - 0x90]
    r10 = v3716;

    // 0x1814c8a0a: mov rax, r10
    rax = v5928;

    // 0x1814c8a0d: or r10, rcx
    r10 = v5914;

    // 0x1814c8a21: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3334;

    // 0x1814c8a36: add rcx, r11
    rcx = v5955;

    // 0x1814c8a39: imul r10, rcx
    r10 = v5957;

    // 0x1814c8a4d: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4002;

    // 0x1814c8a58: sub r11, rcx
    r11 = v5969;

    // 0x1814c8a68: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4143;

    // 0x1814c8a73: or rsi, rdi
    rsi = v5987;

    // 0x1814c8a76: mov r8, qword ptr [rbp - 0x78]
    r8 = v4285;

    // 0x1814c8a7a: mov rdi, r8
    rdi = v6024;

    // 0x1814c8a84: sub r15, r13
    r15 = v5224;

    // 0x1814c8a87: add r15, r8
    r15 = v6035;

    // 0x1814c8a8a: sub rdi, r13
    rdi = v6026;

    // 0x1814c8a91: sub r15, rax
    r15 = v6043;

    // 0x1814c8a98: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5364;

    // 0x1814c8a9c: sub rsi, r13
    rsi = v6075;

    // 0x1814c8a9f: sub rsi, rax
    rsi = v6077;

    // 0x1814c8aa2: sub rsi, r15
    rsi = v6085;

    // 0x1814c8aa5: add r15, rax
    r15 = v6059;

    // 0x1814c8aa8: sub rdi, r15
    rdi = v6051;

    // 0x1814c8aab: add r15, r13
    r15 = v5920;

    // 0x1814c8aae: mov rbx, qword ptr [rbp - 0x50]
    rbx = v4479;

    // 0x1814c8ab6: sub rdi, rsi
    rdi = v6109;

    // 0x1814c8ab9: add r15, rsi
    r15 = v6127;

    // 0x1814c8abc: mov r13, qword ptr [rbp - 0x60]
    r13 = v4664;

    // 0x1814c8ac4: add r15, rdi
    r15 = v6149;

    // 0x1814c8ad9: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3979;

    // 0x1814c8b01: mov r14, qword ptr [rbp - 0x70]
    r14 = v4746;

    // 0x1814c8b05: mov rsi, r14
    rsi = v6214;

    // 0x1814c8b08: mov r15, qword ptr [rbp - 0x30]
    r15 = v5207;

    // 0x1814c8b0c: sub rsi, r15
    rsi = t107;

    // 0x1814c8b0f: sub rsi, rax
    rsi = t108;

    // 0x1814c8b12: sub rsi, rdi
    rsi = v6228;

    // 0x1814c8b1f: add r8, rsi
    r8 = t109;

    // 0x1814c8b22: add r8, qword ptr [rbp - 0x80]
    r8 = t110;

    // 0x1814c8b26: add rax, r15
    rax = t111;

    // 0x1814c8b29: add rax, rdi
    rax = v6262;

    // 0x1814c8b36: add rsi, rax
    rsi = t112;

    // 0x1814c8b3d: add rsi, r8
    rsi = v6280;

    // 0x1814c8b59: mov rdi, r9
    rdi = v5949;

    // 0x1814c8b67: sub rsi, rax
    rsi = v6327;

    // 0x1814c8b6a: mov r8, r14
    r8 = v6214;

    // 0x1814c8b6d: mov r9, qword ptr [rbp - 0x38]
    r9 = v5188;

    // 0x1814c8b74: add r8, rax
    r8 = v6341;

    // 0x1814c8b88: add rax, rsi
    rax = v6359;

    // 0x1814c8b9d: mov rax, rdi
    rax = v6321;

    // 0x1814c8ba4: sub r11, rdx
    r11 = v5993;

    // 0x1814c8bae: sub r11, rsi
    r11 = v6398;

    // 0x1814c8bc2: add rax, r9
    rax = v6339;

    // 0x1814c8bc8: add rax, rcx
    rax = v6448;

    // 0x1814c8bcb: add rax, rdx
    rax = v6456;

    // 0x1814c8bce: add rax, rsi
    rax = v6464;

    // 0x1814c8bd1: add rax, rdi
    rax = v6472;

    // 0x1814c8bec: pop rbp
    rbp = v2057;

    // 0x18040af6f: mov rsp, r12
    rsp = v5866;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v5794;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v2050;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5807;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5820;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v5345;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5436;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v5456;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v6153;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18040af7f: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t113;
    *(uint8_t*)0x7fff001fee4e = t114;
    *(uint8_t*)0x7fff001fee4d = t115;
    *(uint8_t*)0x7fff001fee4c = t116;
    *(uint8_t*)0x7fff001fee4b = t117;
    *(uint8_t*)0x7fff001fee4a = t118;
    *(uint8_t*)0x7fff001fee49 = t119;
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
    *(uint8_t*)0x7fff001fee7f = t120;
    *(uint8_t*)0x7fff001fee7e = t121;
    *(uint8_t*)0x7fff001fee7d = t122;
    *(uint8_t*)0x7fff001fee7c = t123;
    *(uint8_t*)0x7fff001fee7b = t124;
    *(uint8_t*)0x7fff001fee7a = t125;
    *(uint8_t*)0x7fff001fee79 = t126;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t127;
    *(uint8_t*)0x7fff001fee26 = t128;
    *(uint8_t*)0x7fff001fee25 = t129;
    *(uint8_t*)0x7fff001fee24 = t130;
    *(uint8_t*)0x7fff001fee23 = t131;
    *(uint8_t*)0x7fff001fee22 = t132;
    *(uint8_t*)0x7fff001fee21 = t133;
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
    *(uint8_t*)0x7fff001feebf = t134;
    *(uint8_t*)0x7fff001feebe = t135;
    *(uint8_t*)0x7fff001feebd = t136;
    *(uint8_t*)0x7fff001feebc = t137;
    *(uint8_t*)0x7fff001feebb = t138;
    *(uint8_t*)0x7fff001feeba = t139;
    *(uint8_t*)0x7fff001feeb9 = t140;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t141;
    *(uint8_t*)0x7fff001feec6 = t142;
    *(uint8_t*)0x7fff001feec5 = t143;
    *(uint8_t*)0x7fff001feec4 = t144;
    *(uint8_t*)0x7fff001feec3 = t145;
    *(uint8_t*)0x7fff001feec2 = t146;
    *(uint8_t*)0x7fff001feec1 = t147;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t148;
    *(uint8_t*)0x7fff001feee6 = t149;
    *(uint8_t*)0x7fff001feee5 = t150;
    *(uint8_t*)0x7fff001feee4 = t151;
    *(uint8_t*)0x7fff001feee3 = t152;
    *(uint8_t*)0x7fff001feee2 = t153;
    *(uint8_t*)0x7fff001feee1 = t154;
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
    *(uint8_t*)0x7fff001feeff = t155;
    *(uint8_t*)0x7fff001feefe = t156;
    *(uint8_t*)0x7fff001feefd = t157;
    *(uint8_t*)0x7fff001feefc = t158;
    *(uint8_t*)0x7fff001feefb = t159;
    *(uint8_t*)0x7fff001feefa = t160;
    *(uint8_t*)0x7fff001feef9 = t161;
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
    *(uint8_t*)0x7fff001fef0f = t162;
    *(uint8_t*)0x7fff001fef0e = t163;
    *(uint8_t*)0x7fff001fef0d = t164;
    *(uint8_t*)0x7fff001fef0c = t165;
    *(uint8_t*)0x7fff001fef0b = t166;
    *(uint8_t*)0x7fff001fef0a = t167;
    *(uint8_t*)0x7fff001fef09 = t168;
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
    *(uint8_t*)0x7fff001fef37 = t169;
    *(uint8_t*)0x7fff001fef36 = t170;
    *(uint8_t*)0x7fff001fef35 = t171;
    *(uint8_t*)0x7fff001fef34 = t172;
    *(uint8_t*)0x7fff001fef33 = t173;
    *(uint8_t*)0x7fff001fef32 = t174;
    *(uint8_t*)0x7fff001fef31 = t175;
    *(uint64_t*)0x7fff001fef30 = v2247;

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
    *(uint8_t*)0x7fff001fef67 = t176;
    *(uint8_t*)0x7fff001fef66 = t177;
    *(uint8_t*)0x7fff001fef65 = t178;
    *(uint8_t*)0x7fff001fef64 = t179;
    *(uint8_t*)0x7fff001fef63 = t180;
    *(uint8_t*)0x7fff001fef62 = t181;
    *(uint8_t*)0x7fff001fef61 = t182;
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
    *(uint8_t*)0x7fff001fef7f = t183;
    *(uint8_t*)0x7fff001fef7e = t184;
    *(uint8_t*)0x7fff001fef7d = t185;
    *(uint8_t*)0x7fff001fef7c = t186;
    *(uint8_t*)0x7fff001fef7b = t187;
    *(uint8_t*)0x7fff001fef7a = t188;
    *(uint8_t*)0x7fff001fef79 = t189;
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
    *(uint8_t*)0x7fff001fefbf = t190;
    *(uint8_t*)0x7fff001fefbe = t191;
    *(uint8_t*)0x7fff001fefbd = t192;
    *(uint8_t*)0x7fff001fefbc = t193;
    *(uint8_t*)0x7fff001fefbb = t194;
    *(uint8_t*)0x7fff001fefba = t195;
    *(uint8_t*)0x7fff001fefb9 = t196;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803be82f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180d88f8d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180d88fa7: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd9 = v2735;

    // 0x1814c8047: push rbp
    *(uint8_t*)0x7fff001fee37 = t190;
    *(uint8_t*)0x7fff001fee36 = t191;
    *(uint8_t*)0x7fff001fee35 = t192;
    *(uint8_t*)0x7fff001fee34 = t193;
    *(uint8_t*)0x7fff001fee33 = t194;
    *(uint8_t*)0x7fff001fee32 = t195;
    *(uint8_t*)0x7fff001fee31 = t196;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1814c8055: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x1814c8084: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xb9884a43bf2fe18;

    // 0x1814c809a: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t197;
    *(uint8_t*)0x7fff001fedfe = t198;
    *(uint8_t*)0x7fff001fedfd = t199;
    *(uint8_t*)0x7fff001fedfc = t200;
    *(uint8_t*)0x7fff001fedfb = t201;
    *(uint8_t*)0x7fff001fedfa = t202;
    *(uint8_t*)0x7fff001fedf9 = t203;
    *(uint64_t*)0x7fff001fedf8 = v2809;

    // 0x1814c80b5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t204;
    *(uint8_t*)0x7fff001fee06 = t205;
    *(uint8_t*)0x7fff001fee05 = t206;
    *(uint8_t*)0x7fff001fee04 = t207;
    *(uint8_t*)0x7fff001fee03 = t208;
    *(uint8_t*)0x7fff001fee02 = t209;
    *(uint8_t*)0x7fff001fee01 = t210;
    *(uint64_t*)0x7fff001fee00 = v2882;

    // 0x1814c80c6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xf7cfc108414ee829;

    // 0x1814c80d9: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf7cfc108414ee82a;

    // 0x1814c80e3: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2934;

    // 0x1814c81cb: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3203;

    // 0x1814c81d2: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x4a;
    *(uint8_t*)0x7fff001fed86 = 0x78;
    *(uint8_t*)0x7fff001fed85 = 0x46;
    *(uint8_t*)0x7fff001fed84 = 0x24;
    *(uint8_t*)0x7fff001fed83 = 0xe3;
    *(uint8_t*)0x7fff001fed82 = 0xde;
    *(uint8_t*)0x7fff001fed81 = 0x51;
    *(uint64_t*)0x7fff001fed80 = v3218;

    // 0x1814c8227: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc774a0296f9bfb77;

    // 0x1814c8237: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3334;

    // 0x1814c82fc: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3562;

    // 0x1814c834a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x22aae9c5a3a3d1c6;

    // 0x1814c837e: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3716;

    // 0x1814c8474: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4002;

    // 0x1814c8482: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t211;
    *(uint8_t*)0x7fff001fee0e = t212;
    *(uint8_t*)0x7fff001fee0d = t213;
    *(uint8_t*)0x7fff001fee0c = t214;
    *(uint8_t*)0x7fff001fee0b = t215;
    *(uint8_t*)0x7fff001fee0a = t216;
    *(uint8_t*)0x7fff001fee09 = t217;
    *(uint64_t*)0x7fff001fee08 = v4019;

    // 0x1814c8496: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t218;
    *(uint8_t*)0x7fff001fee16 = t219;
    *(uint8_t*)0x7fff001fee15 = t220;
    *(uint8_t*)0x7fff001fee14 = t221;
    *(uint8_t*)0x7fff001fee13 = t222;
    *(uint8_t*)0x7fff001fee12 = t223;
    *(uint8_t*)0x7fff001fee11 = t224;
    *(uint64_t*)0x7fff001fee10 = v3792;

    // 0x1814c84cf: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t225;
    *(uint8_t*)0x7fff001fee2e = t226;
    *(uint8_t*)0x7fff001fee2d = t227;
    *(uint8_t*)0x7fff001fee2c = t228;
    *(uint8_t*)0x7fff001fee2b = t229;
    *(uint8_t*)0x7fff001fee2a = t230;
    *(uint8_t*)0x7fff001fee29 = t231;
    *(uint64_t*)0x7fff001fee28 = v4119;

    // 0x1814c84e4: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4143;

    // 0x1814c853e: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xb0d61dc18d0201ac;

    // 0x1814c8544: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x67;
    *(uint8_t*)0x7fff001fedde = 0x4e;
    *(uint8_t*)0x7fff001feddd = 0xcd;
    *(uint8_t*)0x7fff001feddc = 0xc7;
    *(uint8_t*)0x7fff001feddb = 0x8e;
    *(uint8_t*)0x7fff001fedda = 0x11;
    *(uint8_t*)0x7fff001fedd9 = 0xea;
    *(uint64_t*)0x7fff001fedd8 = v3979;

    // 0x1814c85fb: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4479;

    // 0x1814c862e: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4285;

    // 0x1814c8664: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5bf23815355a208e;

    // 0x1814c86a1: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xe6;
    *(uint8_t*)0x7fff001fedb6 = 0xe4;
    *(uint8_t*)0x7fff001fedb5 = 0x60;
    *(uint8_t*)0x7fff001fedb4 = 0x76;
    *(uint8_t*)0x7fff001fedb3 = 0x3b;
    *(uint8_t*)0x7fff001fedb2 = 0xb7;
    *(uint8_t*)0x7fff001fedb1 = 0x53;
    *(uint64_t*)0x7fff001fedb0 = v4682;

    // 0x1814c86c8: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x78;
    *(uint8_t*)0x7fff001fedc6 = 0x22;
    *(uint8_t*)0x7fff001fedc5 = 0x6a;
    *(uint8_t*)0x7fff001fedc4 = 0xf5;
    *(uint8_t*)0x7fff001fedc3 = 0xe3;
    *(uint8_t*)0x7fff001fedc2 = 0xfc;
    *(uint8_t*)0x7fff001fedc1 = 0x9e;
    *(uint64_t*)0x7fff001fedc0 = v4746;

    // 0x1814c86e6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0xcb;
    *(uint8_t*)0x7fff001fee1e = 0xe7;
    *(uint8_t*)0x7fff001fee1d = 0x72;
    *(uint8_t*)0x7fff001fee1c = 0x5b;
    *(uint8_t*)0x7fff001fee1b = 0xaa;
    *(uint8_t*)0x7fff001fee1a = 0x5a;
    *(uint8_t*)0x7fff001fee19 = 0xda;
    *(uint64_t*)0x7fff001fee18 = v4789;

    // 0x1814c8703: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t232;
    *(uint8_t*)0x7fff001fedce = t233;
    *(uint8_t*)0x7fff001fedcd = t234;
    *(uint8_t*)0x7fff001fedcc = t235;
    *(uint8_t*)0x7fff001fedcb = t236;
    *(uint8_t*)0x7fff001fedca = t237;
    *(uint8_t*)0x7fff001fedc9 = t238;
    *(uint64_t*)0x7fff001fedc8 = v4820;

    // 0x1814c8710: mov ecx, r15d
    *(bytes<0>*)<sym> = t239;

    // 0x1814c8713: and ecx, eax
    *(bytes<0>*)<sym> = t240;

    // 0x1814c8715: add ecx, ecx
    *(bytes<0>*)<sym> = t241;

    // 0x1814c8717: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t242;

    // 0x1814c8720: and r9d, edx
    *(bytes<0>*)<sym> = t243;

    // 0x1814c8723: neg ecx
    *(bytes<0>*)<sym> = t244;

    // 0x1814c8725: add ecx, r15d
    *(bytes<0>*)<sym> = t245;

    // 0x1814c8728: add ecx, 0xd6766aa
    *(bytes<0>*)<sym> = t246;

    // 0x1814c872e: and ecx, edx
    *(bytes<0>*)<sym> = t247;

    // 0x1814c873e: and esi, 0x49d4ac8
    *(bytes<0>*)<sym> = t248;

    // 0x1814c8746: cmp r9d, eax
    *(bytes<0>*)<sym> = t249;

    // 0x1814c874e: cmp ecx, r9d
    *(bytes<0>*)<sym> = t250;

    // 0x1814c8755: add r8d, ebx
    *(bytes<0>*)<sym> = t251;

    // 0x1814c875d: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t252;

    // 0x1814c8764: and r10d, edx
    *(bytes<0>*)<sym> = t253;

    // 0x1814c8767: sub r9d, esi
    *(bytes<0>*)<sym> = t254;

    // 0x1814c876a: sub r9d, edi
    *(bytes<0>*)<sym> = t255;

    // 0x1814c876d: and edx, r9d
    *(bytes<0>*)<sym> = t256;

    // 0x1814c877e: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t257;

    // 0x1814c878c: cmp r10d, eax
    *(bytes<0>*)<sym> = t258;

    // 0x1814c8794: or esi, edi
    *(bytes<0>*)<sym> = t259;

    // 0x1814c879c: cmp edx, r10d
    *(bytes<0>*)<sym> = t260;

    // 0x1814c87bc: movzx eax, al
    *(bytes<0>*)<sym> = t261;
    *(bytes<0>*)<sym> = t262;

    // 0x1814c87f1: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x1;
    *(uint8_t*)0x7fff001fedfb = 0x7f;
    *(uint8_t*)0x7fff001fedfa = 0xff;
    *(uint8_t*)0x7fff001fedf9 = 0xb6;
    *(uint64_t*)0x7fff001fedf8 = v5188;

    // 0x1814c881c: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t263;
    *(uint8_t*)0x7fff001fee2e = t264;
    *(uint8_t*)0x7fff001fee2d = t265;
    *(uint8_t*)0x7fff001fee2c = t266;
    *(uint8_t*)0x7fff001fee2b = t267;
    *(uint8_t*)0x7fff001fee2a = t268;
    *(uint8_t*)0x7fff001fee29 = t269;
    *(uint64_t*)0x7fff001fee28 = v5211;

    // 0x1814c8830: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5228;

    // 0x1814c8848: movzx edi, dil
    *(bytes<0>*)<sym> = t270;
    *(bytes<0>*)<sym> = t271;

    // 0x1814c8859: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t272;
    *(uint8_t*)0x7fff001fee0e = t273;
    *(uint8_t*)0x7fff001fee0d = t274;
    *(uint8_t*)0x7fff001fee0c = t275;
    *(uint8_t*)0x7fff001fee0b = t276;
    *(uint8_t*)0x7fff001fee0a = t277;
    *(uint8_t*)0x7fff001fee09 = t278;
    *(uint64_t*)0x7fff001fee08 = v5291;

    // 0x1814c8863: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = t279;
    *(uint8_t*)0x7fff001fee06 = t280;
    *(uint8_t*)0x7fff001fee05 = t281;
    *(uint8_t*)0x7fff001fee04 = t282;
    *(uint8_t*)0x7fff001fee03 = t283;
    *(uint8_t*)0x7fff001fee02 = t284;
    *(uint8_t*)0x7fff001fee01 = t285;
    *(uint64_t*)0x7fff001fee00 = v5207;

    // 0x1814c889a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x88;
    *(uint8_t*)0x7fff001fedf6 = 0xb2;
    *(uint8_t*)0x7fff001fedf5 = 0xb9;
    *(uint8_t*)0x7fff001fedf4 = 0x17;
    *(uint8_t*)0x7fff001fedf3 = 0x71;
    *(uint8_t*)0x7fff001fedf2 = 0x93;
    *(uint8_t*)0x7fff001fedf1 = 0x29;
    *(uint64_t*)0x7fff001fedf0 = v5364;

    // 0x1814c88bf: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4664;

    // 0x1814c890f: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t286;
    *(uint8_t*)0x7fff001fee2e = t287;
    *(uint8_t*)0x7fff001fee2d = t288;
    *(uint8_t*)0x7fff001fee2c = t289;
    *(uint8_t*)0x7fff001fee2b = t290;
    *(uint8_t*)0x7fff001fee2a = t291;
    *(uint8_t*)0x7fff001fee29 = t292;
    *(uint64_t*)0x7fff001fee28 = v5513;

    // 0x1814c8916: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c891e: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xfffff001;

    // 0x1814c8948: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c898f: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c8996: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1814c89a1: mov qword ptr [rdx], rax
    *(uint8_t*)0x7fff001fee47 = 0xcb;
    *(uint8_t*)0x7fff001fee46 = 0xe7;
    *(uint8_t*)0x7fff001fee45 = 0x72;
    *(uint8_t*)0x7fff001fee44 = 0x5b;
    *(uint8_t*)0x7fff001fee43 = 0xaa;
    *(uint8_t*)0x7fff001fee42 = 0x5a;
    *(uint8_t*)0x7fff001fee41 = 0xda;
    *(uint64_t*)0x7fff001fee40 = v5779;

    // 0x1814c89a8: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t293;
    *(uint8_t*)0x7fff001fee4e = t294;
    *(uint8_t*)0x7fff001fee4d = t295;
    *(uint8_t*)0x7fff001fee4c = t296;
    *(uint8_t*)0x7fff001fee4b = t297;
    *(uint8_t*)0x7fff001fee4a = t298;
    *(uint8_t*)0x7fff001fee49 = t299;
    *(uint64_t*)0x7fff001fee48 = v5794;

    // 0x1814c89b0: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t300;
    *(uint8_t*)0x7fff001feebe = t301;
    *(uint8_t*)0x7fff001feebd = t302;
    *(uint8_t*)0x7fff001feebc = t303;
    *(uint8_t*)0x7fff001feebb = t304;
    *(uint8_t*)0x7fff001feeba = t305;
    *(uint8_t*)0x7fff001feeb9 = t306;
    *(uint64_t*)0x7fff001feeb8 = v5807;

    // 0x1814c89b8: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t307;
    *(uint8_t*)0x7fff001feec6 = t308;
    *(uint8_t*)0x7fff001feec5 = t309;
    *(uint8_t*)0x7fff001feec4 = t310;
    *(uint8_t*)0x7fff001feec3 = t311;
    *(uint8_t*)0x7fff001feec2 = t312;
    *(uint8_t*)0x7fff001feec1 = t313;
    *(uint64_t*)0x7fff001feec0 = v5820;

    // 0x1814c89bf: mov qword ptr [rdx + 0x88], r12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v5345;

    // 0x1814c89c6: mov qword ptr [rdx + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v5436;

    // 0x1814c89cd: mov qword ptr [rdx + 0x138], r14
    *(uint8_t*)0x7fff001fef7f = t314;
    *(uint8_t*)0x7fff001fef7e = t315;
    *(uint8_t*)0x7fff001fef7d = t316;
    *(uint8_t*)0x7fff001fef7c = t317;
    *(uint8_t*)0x7fff001fef7b = t318;
    *(uint8_t*)0x7fff001fef7a = t319;
    *(uint8_t*)0x7fff001fef79 = t320;
    *(uint64_t*)0x7fff001fef78 = v5456;

    // 0x1814c8ac7: mov qword ptr [r12 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6153;

    // 0x1814c8b40: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t321;
    *(uint8_t*)0x7fff001fefde = t322;
    *(uint8_t*)0x7fff001fefdd = t323;
    *(uint8_t*)0x7fff001fefdc = t324;
    *(uint8_t*)0x7fff001fefdb = t325;
    *(uint8_t*)0x7fff001fefda = t326;
    *(uint64_t*)0x7fff001fefd8 = v6292;

    // 0x1814c8b8b: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x80;
    *(uint8_t*)0x7fff001fefe2 = 0x3b;
    *(uint8_t*)0x7fff001fefe1 = 0x7f;
    *(uint64_t*)0x7fff001fefe0 = v6371;

    // 0x18040af72: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x18040af77;

    // 0x18040af7f: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x18040af81;

    // 0x18c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
