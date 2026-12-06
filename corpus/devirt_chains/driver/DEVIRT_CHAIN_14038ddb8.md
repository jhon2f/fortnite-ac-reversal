# Devirtualized pseudocode — chain driver_14038ddb8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14038ddb8` |
| seed | `0xe742702d67566a1e` |
| insns_emulated | `3013` |
| expected_insns | `500` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe3b36e3835aa51b5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 488 |
| raw mem_writes | 5702 |
| stmts after lifting | 1372 |
| constant-only writes before fold | 805 |
| constant-only writes after fold  | 805 |
| byte-stores coalesced | 72 |
| stmts killed by DCE | 335 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.54 |

## Final register state (meta.final_regs)

```
   rax = 0xe3b36e3835aa3e8f
   rcx = 0x140337488
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe3b36e3835aa51b7
```

## CSE common sub-expressions

```
    t1 = (v3911 ^ v3909)
    t2 = (v3913 * v3909)
    t3 = (v3924 >> 0x3c)
    t4 = (v3933 >> 0x20)
    t5 = (v3935 >> (zext<64>(extract<7:0>(v3926)) & 0x3f))
    t6 = (v3951 ^ v3949)
    t7 = (v3953 * v3949)
    t8 = (v3964 >> 0x3c)
    t9 = (v3973 >> 0x20)
   t10 = (v3975 >> (zext<64>(extract<7:0>(v3966)) & 0x3f))
   t11 = (v3942 ^ v3920)
   t12 = (v3989 * v3909)
   t13 = (v3982 ^ v3960)
   t14 = (v4000 * v3949)
   t15 = (v3996 ^ v4007)
   t16 = (v4018 ^ v4011)
   t17 = (v4029 ^ v4027)
   t18 = (v4031 * v4027)
   t19 = (v4042 >> 0x3c)
   t20 = (v4051 >> 0x20)
   t21 = (v4053 >> (zext<64>(extract<7:0>(v4044)) & 0x3f))
   t22 = (v4060 ^ v4038)
   t23 = (v4067 * v4027)
   t24 = (v4074 ^ v4007)
   t25 = (v4085 ^ v4078)
   t26 = (v4087 | v4020)
   t27 = concat(extract<63:8>(v4132), ((v4137 == 1) ? 0x1 : 0x0))
   t28 = (v4143 ^ v4141)
   t29 = (v4145 * v4141)
   t30 = (v4156 >> 0x3c)
   t31 = (v4165 >> 0x20)
   t32 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t33 = (v4174 ^ v4152)
   t34 = (v4198 * v4141)
   t35 = concat(0x0, (0x1 & ((v4137 == 1) ? 0x1 : 0x0)))
   t36 = (v4205 ^ v4007)
   t37 = concat(0x0, ((v4238 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4243)
   t39 = zext<?>(v4246)
   t40 = (v3413 ^ v4254)
   t41 = (v4256 * v4254)
   t42 = (v4267 >> 0x3c)
   t43 = (v4276 >> 0x20)
   t44 = (v4278 >> (zext<64>(extract<7:0>(v4269)) & 0x3f))
   t45 = (v4285 ^ v4263)
   t46 = (v4292 * v4254)
   t47 = (v4299 ^ v4007)
   t48 = (v4312 - v4128)
   t49 = (v4328 + v4320)
   t50 = (v4330 * v4247)
   t51 = (v4356 + v4364)
   t52 = (v4553 - v4563)
   t53 = (v4575 * v4247)
   t54 = (v4583 + v4567)
   t55 = (v4599 & v4595)
   t56 = (v4601 + v4601)
   t57 = (v4595 + v4597)
   t58 = (v4616 - v4608)
   t59 = (v4634 & v4464)
   t60 = (v4624 & v4464)
   t61 = (v4626 & v4464)
   t62 = (v4657 >> 0x2a)
   t63 = (v4597 >> 0x29)
   t64 = zext<?>(v4673)
   t65 = concat(0x0, (((~(v4690) & ~(v4694)) == 1) ? 0x1 : 0x0))
   t66 = zext<?>(v4698)
   t67 = zext<?>(v4742)
   t68 = zext<?>(v4751)
   t69 = zext<?>(v4760)
   t70 = (v4761 << 0x2a)
   t71 = (v4769 | v4650)
   t72 = (v4804 - v4776)
   t73 = -(v4776)
   t74 = (v4830 + v4854)
   t75 = (v4846 - v4854)
   t76 = (v4866 * v4247)
   t77 = (v4874 + v4858)
   t78 = (v4926 * v4917)
   t79 = (v4934 + v3463)
   t80 = (v5037 * v4247)
   t81 = (v4303 - v3786)
   t82 = (v5089 + v5081)
   t83 = (v5091 * v4247)
   t84 = (v5109 + v5117)
   t85 = (v5174 * v4247)
   t86 = (v5194 + v5182)
   t87 = (v5202 + v4368)
   t88 = (v5218 + v5210)
   t89 = extract<63:56>(v2048)
   t90 = extract<55:48>(v2048)
   t91 = extract<47:40>(v2048)
   t92 = extract<39:32>(v2048)
   t93 = extract<31:24>(v2048)
   t94 = extract<23:16>(v2048)
   t95 = extract<15:8>(v2048)
   t96 = extract<63:56>(v2050)
   t97 = extract<55:48>(v2050)
   t98 = extract<47:40>(v2050)
   t99 = extract<39:32>(v2050)
  t100 = extract<31:24>(v2050)
  t101 = extract<23:16>(v2050)
  t102 = extract<15:8>(v2050)
  t103 = extract<63:56>(v2054)
  t104 = extract<55:48>(v2054)
  t105 = extract<47:40>(v2054)
  t106 = extract<39:32>(v2054)
  t107 = extract<31:24>(v2054)
  t108 = extract<23:16>(v2054)
  t109 = extract<15:8>(v2054)
  t110 = extract<63:56>(v2058)
  t111 = extract<55:48>(v2058)
  t112 = extract<47:40>(v2058)
  t113 = extract<39:32>(v2058)
  t114 = extract<31:24>(v2058)
  t115 = extract<23:16>(v2058)
  t116 = extract<15:8>(v2058)
  t117 = extract<63:56>(v2056)
  t118 = extract<55:48>(v2056)
  t119 = extract<47:40>(v2056)
  t120 = extract<39:32>(v2056)
  t121 = extract<31:24>(v2056)
  t122 = extract<23:16>(v2056)
  t123 = extract<15:8>(v2056)
  t124 = extract<63:56>(v2051)
  t125 = extract<55:48>(v2051)
  t126 = extract<47:40>(v2051)
  t127 = extract<39:32>(v2051)
  t128 = extract<31:24>(v2051)
  t129 = extract<23:16>(v2051)
  t130 = extract<15:8>(v2051)
  t131 = extract<63:56>(v2053)
  t132 = extract<55:48>(v2053)
  t133 = extract<47:40>(v2053)
  t134 = extract<39:32>(v2053)
  t135 = extract<31:24>(v2053)
  t136 = extract<23:16>(v2053)
  t137 = extract<15:8>(v2053)
  t138 = extract<63:56>(v2055)
  t139 = extract<55:48>(v2055)
  t140 = extract<47:40>(v2055)
  t141 = extract<39:32>(v2055)
  t142 = extract<31:24>(v2055)
  t143 = extract<23:16>(v2055)
  t144 = extract<15:8>(v2055)
  t145 = extract<63:56>(v2057)
  t146 = extract<55:48>(v2057)
  t147 = extract<47:40>(v2057)
  t148 = extract<39:32>(v2057)
  t149 = extract<31:24>(v2057)
  t150 = extract<23:16>(v2057)
  t151 = extract<15:8>(v2057)
  t152 = extract<63:56>(v2403)
  t153 = extract<55:48>(v2403)
  t154 = extract<47:40>(v2403)
  t155 = extract<39:32>(v2403)
  t156 = extract<31:24>(v2403)
  t157 = extract<23:16>(v2403)
  t158 = extract<15:8>(v2403)
  t159 = extract<63:56>(v2059)
  t160 = extract<55:48>(v2059)
  t161 = extract<47:40>(v2059)
  t162 = extract<39:32>(v2059)
  t163 = extract<31:24>(v2059)
  t164 = extract<23:16>(v2059)
  t165 = extract<15:8>(v2059)
  t166 = extract<63:56>(v2049)
  t167 = extract<55:48>(v2049)
  t168 = extract<47:40>(v2049)
  t169 = extract<39:32>(v2049)
  t170 = extract<31:24>(v2049)
  t171 = extract<23:16>(v2049)
  t172 = extract<15:8>(v2049)
  t173 = extract<63:56>(v3374)
  t174 = extract<55:48>(v3374)
  t175 = extract<47:40>(v3374)
  t176 = extract<39:32>(v3374)
  t177 = extract<31:24>(v3374)
  t178 = extract<23:16>(v3374)
  t179 = extract<15:8>(v3374)
  t180 = extract<63:56>(v3387)
  t181 = extract<55:48>(v3387)
  t182 = extract<47:40>(v3387)
  t183 = extract<39:32>(v3387)
  t184 = extract<31:24>(v3387)
  t185 = extract<23:16>(v3387)
  t186 = extract<15:8>(v3387)
  t187 = extract<63:56>(v3400)
  t188 = extract<55:48>(v3400)
  t189 = extract<47:40>(v3400)
  t190 = extract<39:32>(v3400)
  t191 = extract<31:24>(v3400)
  t192 = extract<23:16>(v3400)
  t193 = extract<15:8>(v3400)
  t194 = extract<63:56>(v3415)
  t195 = extract<55:48>(v3415)
  t196 = extract<47:40>(v3415)
  t197 = extract<39:32>(v3415)
  t198 = extract<31:24>(v3415)
  t199 = extract<23:16>(v3415)
  t200 = extract<15:8>(v3415)
  t201 = (v4216 - v4223)
  t202 = (0x1 & ((v4137 == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v4242)
  t204 = (extract<31:0>(v4240) & v4243)
  t205 = extract<63:56>(v4368)
  t206 = extract<55:48>(v4368)
  t207 = extract<47:40>(v4368)
  t208 = extract<39:32>(v4368)
  t209 = extract<31:24>(v4368)
  t210 = extract<23:16>(v4368)
  t211 = extract<15:8>(v4368)
  t212 = (extract<31:0>(v4666) & 0x1a722c)
  t213 = (v4650 - v4643)
  t214 = (extract<31:0>(v4696) | v4673)
  t215 = (v4643 - v4636)
  t216 = extract<63:56>(v4716)
  t217 = extract<55:48>(v4716)
  t218 = extract<47:40>(v4716)
  t219 = extract<39:32>(v4716)
  t220 = extract<31:24>(v4716)
  t221 = extract<23:16>(v4716)
  t222 = extract<15:8>(v4716)
  t223 = extract<63:56>(v4587)
  t224 = extract<55:48>(v4587)
  t225 = extract<47:40>(v4587)
  t226 = extract<39:32>(v4587)
  t227 = extract<31:24>(v4587)
  t228 = extract<23:16>(v4587)
  t229 = extract<15:8>(v4587)
  t230 = (extract<31:0>(v4659) + zext<?>(v4708))
  t231 = (v4742 - v4698)
  t232 = (v4751 + 0x2d3916)
  t233 = extract<63:56>(v4878)
  t234 = extract<55:48>(v4878)
  t235 = extract<47:40>(v4878)
  t236 = extract<39:32>(v4878)
  t237 = extract<31:24>(v4878)
  t238 = extract<23:16>(v4878)
  t239 = extract<15:8>(v4878)
  t240 = extract<63:56>(v4938)
  t241 = extract<55:48>(v4938)
  t242 = extract<47:40>(v4938)
  t243 = extract<39:32>(v4938)
  t244 = extract<31:24>(v4938)
  t245 = extract<23:16>(v4938)
  t246 = extract<15:8>(v4938)
  t247 = extract<63:56>(v5049)
  t248 = extract<55:48>(v5049)
  t249 = extract<47:40>(v5049)
  t250 = extract<39:32>(v5049)
  t251 = extract<31:24>(v5049)
  t252 = extract<23:16>(v5049)
  t253 = extract<15:8>(v5049)
  t254 = extract<63:56>(v5121)
  t255 = extract<55:48>(v5121)
  t256 = extract<47:40>(v5121)
  t257 = extract<39:32>(v5121)
  t258 = extract<31:24>(v5121)
  t259 = extract<23:16>(v5121)
  t260 = extract<15:8>(v5121)
  t261 = extract<7:0>(v5288)
  t262 = (0x2 * extract<7:0>(v5288))
  t263 = (0x3 * extract<7:0>(v5288))
  t264 = (0x4 * extract<7:0>(v5288))
  t265 = (0x5 * extract<7:0>(v5288))
  t266 = (0x6 * extract<7:0>(v5288))
  t267 = (0x7 * extract<7:0>(v5288))
  t268 = (0x8 * extract<7:0>(v5288))
  t269 = (0x9 * extract<7:0>(v5288))
  t270 = (0xa * extract<7:0>(v5288))
  t271 = (0xb * extract<7:0>(v5288))
  t272 = (0xc * extract<7:0>(v5288))
  t273 = (0xd * extract<7:0>(v5288))
  t274 = (0xe * extract<7:0>(v5288))
  t275 = (0xf * extract<7:0>(v5288))
  t276 = (0x10 * extract<7:0>(v5288))
  t277 = (0x11 * extract<7:0>(v5288))
  t278 = (0x12 * extract<7:0>(v5288))
  t279 = (0x13 * extract<7:0>(v5288))
  t280 = (0x14 * extract<7:0>(v5288))
  t281 = (0x15 * extract<7:0>(v5288))
  t282 = (0x16 * extract<7:0>(v5288))
  t283 = (0x17 * extract<7:0>(v5288))
  t284 = (0x18 * extract<7:0>(v5288))
  t285 = (0x19 * extract<7:0>(v5288))
  t286 = (0x1a * extract<7:0>(v5288))
  t287 = (0x1b * extract<7:0>(v5288))
  t288 = (0x1c * extract<7:0>(v5288))
  t289 = (0x1d * extract<7:0>(v5288))
  t290 = (0x1e * extract<7:0>(v5288))
  t291 = (0x1f * extract<7:0>(v5288))
  t292 = (0x20 * extract<7:0>(v5288))
  t293 = (0x21 * extract<7:0>(v5288))
  t294 = (0x22 * extract<7:0>(v5288))
  t295 = (0x23 * extract<7:0>(v5288))
  t296 = (0x24 * extract<7:0>(v5288))
  t297 = (0x25 * extract<7:0>(v5288))
  t298 = (0x26 * extract<7:0>(v5288))
  t299 = (0x27 * extract<7:0>(v5288))
  t300 = (0x28 * extract<7:0>(v5288))
  t301 = (0x29 * extract<7:0>(v5288))
  t302 = (0x2a * extract<7:0>(v5288))
  t303 = (0x2b * extract<7:0>(v5288))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14235a376: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141833ae6: mov rbp, rsp
    rbp = v2770;

    // 0x141833af0: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x141833afc: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x141833b04: mov r8, qword ptr [r12 + 0x198]
    r8 = v2731;

    // 0x141833b5c: imul rdx, r9
    rdx = v2882;

    // 0x141833b77: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141833b9f: imul rcx, r9
    rcx = v2959;

    // 0x141833baf: mov r8, rdi
    r8 = v2805;

    // 0x141833bb2: mov rbx, rdi
    rbx = v2805;

    // 0x141833bbf: mov rsi, rdx
    rsi = v3003;

    // 0x141833bc6: mov r13, rdi
    r13 = v2805;

    // 0x141833bdb: mov r14, r10
    r14 = v3043;

    // 0x141833bed: add r14, rcx
    r14 = v3056;

    // 0x141833c0f: mov r9, r15
    r9 = v3079;

    // 0x141833c1c: mov r11, rcx
    r11 = v3083;

    // 0x141833c1f: sub rcx, r15
    rcx = v3083;

    // 0x141833c77: mov rbx, r12
    rbx = v2673;

    // 0x141833c7a: mov r12, rdi
    r12 = v3100;

    // 0x141833cb3: mov r8, qword ptr [rbx]
    r8 = v2710;

    // 0x141833cba: mov r8, qword ptr [rbx + 8]
    r8 = v2048;

    // 0x141833cc2: mov r8, qword ptr [rbx + 0x30]
    r8 = v2050;

    // 0x141833cca: mov r8, qword ptr [rbx + 0x88]
    r8 = v2058;

    // 0x141833cd5: mov r14, qword ptr [rbx + 0x158]
    r14 = v2059;

    // 0x141833cdc: mov r8, qword ptr [rbx + 0x170]
    r8 = v2049;

    // 0x141833d0d: mov rax, r12
    rax = v3463;

    // 0x141833d2d: mov r10, qword ptr [rbp - 0x48]
    r10 = v2860;

    // 0x141833d31: imul rcx, r10
    rcx = v3490;

    // 0x141833d46: mov rax, r8
    rax = v3430;

    // 0x141833d49: mov rsi, r8
    rsi = v3430;

    // 0x141833d4c: xor rsi, rdx
    rsi = v3533;

    // 0x141833d53: mov rcx, rsi
    rcx = v3546;

    // 0x141833d5a: mov rbx, rsi
    rbx = v3546;

    // 0x141833d6e: mov r9, rax
    r9 = v3535;

    // 0x141833d71: mov rdi, rax
    rdi = v3535;

    // 0x141833d74: xor r9, r8
    r9 = v3575;

    // 0x141833d7b: mov rcx, r9
    rcx = v3588;

    // 0x141833d82: mov rax, r9
    rax = v3588;

    // 0x141833da4: mov r8, rdi
    r8 = v3579;

    // 0x141833da7: xor r8, rsi
    r8 = v3639;

    // 0x141833dae: mov rcx, r8
    rcx = v3650;

    // 0x141833db5: mov rdx, r8
    rdx = v3650;

    // 0x141833dd3: mov r8, rdi
    r8 = v3579;

    // 0x141833dd6: mov r15, rdi
    r15 = v3579;

    // 0x141833ddd: xor r8, rsi
    r8 = v3697;

    // 0x141833de4: mov rcx, r8
    rcx = v3721;

    // 0x141833deb: mov r9, r8
    r9 = v3721;

    // 0x141833e3b: xor r15, r8
    r15 = v3819;

    // 0x141833e42: mov rcx, r15
    rcx = v3828;

    // 0x141833e49: mov r9, r15
    r9 = v3828;

    // 0x141833e74: mov r15, rax
    r15 = v3889;

    // 0x141833e85: mov r9, r14
    r9 = v3413;

    // 0x141833e88: xor r9, r11
    r9 = t1;

    // 0x141833e8b: imul r9, r11
    r9 = t2;

    // 0x141833e8f: mov rcx, r9
    rcx = v3920;

    // 0x141833e92: shr rcx, 0x3c
    rcx = t3;

    // 0x141833e96: mov rdx, r9
    rdx = v3920;

    // 0x141833e99: shr rdx, 0x20
    rdx = t4;

    // 0x141833e9d: shr rdx, cl
    rdx = t5;

    // 0x141833eaa: mov rax, r14
    rax = v3413;

    // 0x141833ead: xor rax, r8
    rax = t6;

    // 0x141833eb0: imul rax, r8
    rax = t7;

    // 0x141833eb4: mov rcx, rax
    rcx = v3960;

    // 0x141833eb7: shr rcx, 0x3c
    rcx = t8;

    // 0x141833ebb: mov rsi, rax
    rsi = v3960;

    // 0x141833ebe: shr rsi, 0x20
    rsi = t9;

    // 0x141833ec2: shr rsi, cl
    rsi = t10;

    // 0x141833ec5: xor rdx, r9
    rdx = t11;

    // 0x141833ec8: imul rdx, r11
    rdx = t12;

    // 0x141833ecc: xor rsi, rax
    rsi = t13;

    // 0x141833ecf: imul rsi, r8
    rsi = t14;

    // 0x141833ed3: xor rdx, rsi
    rdx = t15;

    // 0x141833ee0: xor r8, rdx
    r8 = t16;

    // 0x141833eed: mov rdx, r14
    rdx = v3413;

    // 0x141833ef0: xor rdx, rax
    rdx = t17;

    // 0x141833ef3: imul rdx, rax
    rdx = t18;

    // 0x141833ef7: mov rcx, rdx
    rcx = v4038;

    // 0x141833efa: shr rcx, 0x3c
    rcx = t19;

    // 0x141833efe: mov r9, rdx
    r9 = v4038;

    // 0x141833f01: shr r9, 0x20
    r9 = t20;

    // 0x141833f05: shr r9, cl
    r9 = t21;

    // 0x141833f08: xor r9, rdx
    r9 = t22;

    // 0x141833f0b: imul r9, rax
    r9 = t23;

    // 0x141833f0f: xor r9, rsi
    r9 = t24;

    // 0x141833f1c: xor rax, r9
    rax = t25;

    // 0x141833f23: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2807;

    // 0x141833f38: sub rdx, rdi
    rdx = v4118;

    // 0x141833f3b: imul rdx, rcx
    rdx = v4120;

    // 0x141833f3f: or rax, r8
    rax = t26;

    // 0x141833f42: sete al
    rax = t27;

    // 0x141833f4f: mov r9, r14
    r9 = v3413;

    // 0x141833f52: xor r9, r8
    r9 = t28;

    // 0x141833f55: imul r9, r8
    r9 = t29;

    // 0x141833f59: mov rcx, r9
    rcx = v4152;

    // 0x141833f5c: shr rcx, 0x3c
    rcx = t30;

    // 0x141833f60: mov r11, r9
    r11 = v4152;

    // 0x141833f63: shr r11, 0x20
    r11 = t31;

    // 0x141833f67: shr r11, cl
    r11 = t32;

    // 0x141833f74: mov r15, qword ptr [rbp - 0x10]
    r15 = v2971;

    // 0x141833f78: mov r13, qword ptr [rbp - 0x58]
    r13 = v3514;

    // 0x141833f80: xor r11, r9
    r11 = t33;

    // 0x141833f83: imul r11, r8
    r11 = t34;

    // 0x141833f87: and r10b, al
    r10 = t35;

    // 0x141833f8a: xor r11, rsi
    r11 = t36;

    // 0x141833f9d: sete r9b
    r9 = t37;

    // 0x141833fa1: movzx eax, r10b
    rax = t38;

    // 0x141833fa5: and r9d, eax
    r9 = t39;

    // 0x141833fb2: xor r14, rax
    r14 = t40;

    // 0x141833fb5: imul r14, rax
    r14 = t41;

    // 0x141833fb9: mov rcx, r14
    rcx = v4263;

    // 0x141833fbc: shr rcx, 0x3c
    rcx = t42;

    // 0x141833fc0: mov r8, r14
    r8 = v4263;

    // 0x141833fc3: shr r8, 0x20
    r8 = t43;

    // 0x141833fc7: shr r8, cl
    r8 = t44;

    // 0x141833fca: xor r8, r14
    r8 = t45;

    // 0x141833fcd: imul r8, rax
    r8 = t46;

    // 0x141833fd1: xor r8, rsi
    r8 = t47;

    // 0x141833fd4: mov rax, r8
    rax = v4303;

    // 0x141833fd7: sub rax, rdi
    rax = v4310;

    // 0x141833fda: sub rax, rdx
    rax = t48;

    // 0x141833fe7: add rcx, rax
    rcx = t49;

    // 0x141833fea: add rdi, qword ptr [rbp - 0x18]
    rdi = v3361;

    // 0x141833ffe: imul rcx, r9
    rcx = t50;

    // 0x141834002: add rax, rcx
    rax = t51;

    // 0x14183400c: mov rdx, rcx
    rdx = v4387;

    // 0x141834016: add rdx, rcx
    rdx = v4398;

    // 0x141834041: or rdx, rdi
    rdx = v4457;

    // 0x141834044: mov rax, qword ptr [rbp - 0x50]
    rax = v3374;

    // 0x141834048: sub rax, rdx
    rax = v4480;

    // 0x14183404b: mov rsi, rax
    rsi = v4482;

    // 0x14183404e: mov r13, rax
    r13 = v4482;

    // 0x141834051: mov r15, qword ptr [rbp - 0x38]
    r15 = v3889;

    // 0x141834063: mov r11, qword ptr [rbp - 0x20]
    r11 = v2807;

    // 0x14183406e: sub rdi, rdx
    rdi = v4511;

    // 0x141834071: sub rdi, rsi
    rdi = v4519;

    // 0x141834081: add rdx, rsi
    rdx = v4496;

    // 0x141834084: sub r13, rsi
    r13 = v4492;

    // 0x141834087: mov r14, qword ptr [rbp - 0x40]
    r14 = v4100;

    // 0x14183408b: imul r10, r14
    r10 = v4537;

    // 0x14183408f: add rdx, r10
    rdx = v4563;

    // 0x141834092: sub r13, r10
    r13 = t52;

    // 0x141834095: imul r13, r9
    r13 = t53;

    // 0x141834099: add r13, rdx
    r13 = t54;

    // 0x1418340a6: mov rax, qword ptr [rbp - 0x60]
    rax = v3400;

    // 0x1418340aa: mov rsi, rax
    rsi = v4597;

    // 0x1418340ad: and rsi, rdx
    rsi = t55;

    // 0x1418340b0: add rsi, rsi
    rsi = t56;

    // 0x1418340b3: add rdx, rax
    rdx = t57;

    // 0x1418340b6: mov rdi, rdx
    rdi = v4616;

    // 0x1418340b9: sub rdx, rsi
    rdx = t58;

    // 0x1418340bc: mov rsi, rax
    rsi = v4597;

    // 0x1418340bf: and rsi, rcx
    rsi = t59;

    // 0x1418340c2: and rdi, rcx
    rdi = t60;

    // 0x1418340c5: and rdx, rcx
    rdx = t61;

    // 0x1418340c8: mov rcx, rax
    rcx = v4597;

    // 0x1418340cb: shr rcx, 0x2a
    rcx = t62;

    // 0x1418340cf: shr rax, 0x29
    rax = t63;

    // 0x1418340d3: and eax, 0x1a722c
    rax = t64;

    // 0x1418340de: seta r10b
    r10 = t65;

    // 0x1418340e2: or r10d, eax
    r10 = t66;

    // 0x1418340e8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3254;

    // 0x1418340ec: mov rax, qword ptr [rbp - 0x10]
    rax = v4368;

    // 0x1418340f7: mov r13, rsi
    r13 = v4714;

    // 0x1418340fa: adc ecx, 0
    rcx = t67;

    // 0x1418340fd: sub ecx, r10d
    rcx = t68;

    // 0x141834100: add ecx, 0x2d3916
    rcx = t69;

    // 0x141834106: shl rcx, 0x2a
    rcx = t70;

    // 0x14183410a: or rcx, rdx
    rcx = t71;

    // 0x141834117: mov r10, r11
    r10 = v4502;

    // 0x14183412a: mov rax, qword ptr [rbp - 0x68]
    rax = v3387;

    // 0x14183412e: sub rax, rcx
    rax = t72;

    // 0x141834131: mov rdx, r15
    rdx = v4494;

    // 0x141834138: mov rdi, rsi
    rdi = v4796;

    // 0x14183413b: sub rdi, rcx
    rdi = t73;

    // 0x14183413e: add rcx, rdx
    rcx = v4776;

    // 0x141834141: sub rdi, rdx
    rdi = v4822;

    // 0x141834144: sub rax, rdx
    rax = v4806;

    // 0x141834147: imul rdi, r14
    rdi = v4838;

    // 0x14183414b: add rcx, rdi
    rcx = t74;

    // 0x14183414e: sub rax, rdi
    rax = t75;

    // 0x141834151: imul rax, r9
    rax = t76;

    // 0x141834155: add rax, rcx
    rax = t77;

    // 0x14183416a: or rcx, r9
    rcx = v4247;

    // 0x14183416d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2805;

    // 0x141834174: imul rdx, rcx
    rdx = t78;

    // 0x141834178: add rdx, r12
    rdx = t79;

    // 0x141834182: mov rcx, r11
    rcx = v4502;

    // 0x14183418b: mov rdx, r15
    rdx = v4494;

    // 0x14183418e: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3579;

    // 0x141834195: mov rax, qword ptr [rbp - 0x78]
    rax = v3415;

    // 0x141834199: sub rax, rdi
    rax = v4985;

    // 0x1418341a0: sub rsi, rdi
    rsi = v4796;

    // 0x1418341a7: sub rsi, rdx
    rsi = v4999;

    // 0x1418341aa: sub rax, rdx
    rax = v4987;

    // 0x1418341b1: add rcx, rsi
    rcx = v5025;

    // 0x1418341b4: sub rax, rsi
    rax = v5017;

    // 0x1418341b7: imul rax, r9
    rax = t80;

    // 0x1418341bb: add rax, rcx
    rax = v5045;

    // 0x1418341d6: sub r8, rbx
    r8 = t81;

    // 0x1418341e3: add rcx, r8
    rcx = t82;

    // 0x1418341f7: imul rcx, r9
    rcx = t83;

    // 0x1418341fb: add rdx, rcx
    rdx = t84;

    // 0x14183421d: add rdx, rcx
    rdx = v5146;

    // 0x141834220: imul rdx, r14
    rdx = v5148;

    // 0x141834238: imul rcx, r9
    rcx = t85;

    // 0x14183423c: add r15, qword ptr [rbp - 0x28]
    r15 = v2792;

    // 0x141834243: add r15, rcx
    r15 = t86;

    // 0x141834246: add r15, qword ptr [rbp - 0x10]
    r15 = t87;

    // 0x141834254: add rax, r15
    rax = t88;

    // 0x141834257: mov r12, r13
    r12 = v4740;

    // 0x141834261: pop rbp
    rbp = v2057;

    // 0x14046e43f: mov rsp, r12
    rsp = v5228;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v4587;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v4878;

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
    rax = v4938;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v5049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046e44f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t89;
    *(uint8_t*)0x7fff001fee4e = t90;
    *(uint8_t*)0x7fff001fee4d = t91;
    *(uint8_t*)0x7fff001fee4c = t92;
    *(uint8_t*)0x7fff001fee4b = t93;
    *(uint8_t*)0x7fff001fee4a = t94;
    *(uint8_t*)0x7fff001fee49 = t95;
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
    *(uint8_t*)0x7fff001fee77 = t96;
    *(uint8_t*)0x7fff001fee76 = t97;
    *(uint8_t*)0x7fff001fee75 = t98;
    *(uint8_t*)0x7fff001fee74 = t99;
    *(uint8_t*)0x7fff001fee73 = t100;
    *(uint8_t*)0x7fff001fee72 = t101;
    *(uint8_t*)0x7fff001fee71 = t102;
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
    *(uint8_t*)0x7fff001fee97 = t103;
    *(uint8_t*)0x7fff001fee96 = t104;
    *(uint8_t*)0x7fff001fee95 = t105;
    *(uint8_t*)0x7fff001fee94 = t106;
    *(uint8_t*)0x7fff001fee93 = t107;
    *(uint8_t*)0x7fff001fee92 = t108;
    *(uint8_t*)0x7fff001fee91 = t109;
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
    *(uint8_t*)0x7fff001feecf = t110;
    *(uint8_t*)0x7fff001feece = t111;
    *(uint8_t*)0x7fff001feecd = t112;
    *(uint8_t*)0x7fff001feecc = t113;
    *(uint8_t*)0x7fff001feecb = t114;
    *(uint8_t*)0x7fff001feeca = t115;
    *(uint8_t*)0x7fff001feec9 = t116;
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
    *(uint8_t*)0x7fff001fee27 = t117;
    *(uint8_t*)0x7fff001fee26 = t118;
    *(uint8_t*)0x7fff001fee25 = t119;
    *(uint8_t*)0x7fff001fee24 = t120;
    *(uint8_t*)0x7fff001fee23 = t121;
    *(uint8_t*)0x7fff001fee22 = t122;
    *(uint8_t*)0x7fff001fee21 = t123;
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
    *(uint8_t*)0x7fff001fef2f = t124;
    *(uint8_t*)0x7fff001fef2e = t125;
    *(uint8_t*)0x7fff001fef2d = t126;
    *(uint8_t*)0x7fff001fef2c = t127;
    *(uint8_t*)0x7fff001fef2b = t128;
    *(uint8_t*)0x7fff001fef2a = t129;
    *(uint8_t*)0x7fff001fef29 = t130;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t131;
    *(uint8_t*)0x7fff001fef3e = t132;
    *(uint8_t*)0x7fff001fef3d = t133;
    *(uint8_t*)0x7fff001fef3c = t134;
    *(uint8_t*)0x7fff001fef3b = t135;
    *(uint8_t*)0x7fff001fef3a = t136;
    *(uint8_t*)0x7fff001fef39 = t137;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t138;
    *(uint8_t*)0x7fff001fef46 = t139;
    *(uint8_t*)0x7fff001fef45 = t140;
    *(uint8_t*)0x7fff001fef44 = t141;
    *(uint8_t*)0x7fff001fef43 = t142;
    *(uint8_t*)0x7fff001fef42 = t143;
    *(uint8_t*)0x7fff001fef41 = t144;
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
    *(uint8_t*)0x7fff001fef67 = t145;
    *(uint8_t*)0x7fff001fef66 = t146;
    *(uint8_t*)0x7fff001fef65 = t147;
    *(uint8_t*)0x7fff001fef64 = t148;
    *(uint8_t*)0x7fff001fef63 = t149;
    *(uint8_t*)0x7fff001fef62 = t150;
    *(uint8_t*)0x7fff001fef61 = t151;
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
    *(uint8_t*)0x7fff001fef97 = t152;
    *(uint8_t*)0x7fff001fef96 = t153;
    *(uint8_t*)0x7fff001fef95 = t154;
    *(uint8_t*)0x7fff001fef94 = t155;
    *(uint8_t*)0x7fff001fef93 = t156;
    *(uint8_t*)0x7fff001fef92 = t157;
    *(uint8_t*)0x7fff001fef91 = t158;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t159;
    *(uint8_t*)0x7fff001fef9e = t160;
    *(uint8_t*)0x7fff001fef9d = t161;
    *(uint8_t*)0x7fff001fef9c = t162;
    *(uint8_t*)0x7fff001fef9b = t163;
    *(uint8_t*)0x7fff001fef9a = t164;
    *(uint8_t*)0x7fff001fef99 = t165;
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
    *(uint8_t*)0x7fff001fefb7 = t166;
    *(uint8_t*)0x7fff001fefb6 = t167;
    *(uint8_t*)0x7fff001fefb5 = t168;
    *(uint8_t*)0x7fff001fefb4 = t169;
    *(uint8_t*)0x7fff001fefb3 = t170;
    *(uint8_t*)0x7fff001fefb2 = t171;
    *(uint8_t*)0x7fff001fefb1 = t172;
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

    // 0x14038ddcf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14235a387: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14235a398: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141833ae5: push rbp
    *(uint8_t*)0x7fff001fee37 = t145;
    *(uint8_t*)0x7fff001fee36 = t146;
    *(uint8_t*)0x7fff001fee35 = t147;
    *(uint8_t*)0x7fff001fee34 = t148;
    *(uint8_t*)0x7fff001fee33 = t149;
    *(uint8_t*)0x7fff001fee32 = t150;
    *(uint8_t*)0x7fff001fee31 = t151;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141833af8: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141833b23: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x205dde759f4ccc8f;

    // 0x141833b26: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141833b37: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x205dde759f4ccc90;

    // 0x141833b3a: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x8a;
    *(uint8_t*)0x7fff001fee16 = 0x9;
    *(uint8_t*)0x7fff001fee15 = 0x1f;
    *(uint8_t*)0x7fff001fee14 = 0x7c;
    *(uint8_t*)0x7fff001fee13 = 0xf1;
    *(uint8_t*)0x7fff001fee12 = 0x2;
    *(uint8_t*)0x7fff001fee11 = 0x9b;
    *(uint64_t*)0x7fff001fee10 = v2807;

    // 0x141833b60: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2860;

    // 0x141833ba6: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2971;

    // 0x141833bc9: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x141833be9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3056;

    // 0x141833c46: cmp rcx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x141833c84: cmp qword ptr [rbp - 0x18], r14
    *(bytes<0>*)<sym> = v3056;

    // 0x141833c8c: cmp rdi, r14
    *(bytes<0>*)<sym> = v3100;

    // 0x141833cac: cmp r11, r9
    *(bytes<0>*)<sym> = v3143;

    // 0x141833caf: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v3254;

    // 0x141833cb6: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x19;
    *(uint8_t*)0x7fff001fee1e = 0xcd;
    *(uint8_t*)0x7fff001fee1d = 0x3c;
    *(uint8_t*)0x7fff001fee1c = 0x62;
    *(uint8_t*)0x7fff001fee1b = 0x43;
    *(uint8_t*)0x7fff001fee1a = 0xda;
    *(uint8_t*)0x7fff001fee19 = 0xf7;
    *(uint64_t*)0x7fff001fee18 = v3361;

    // 0x141833cbe: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t173;
    *(uint8_t*)0x7fff001fede6 = t174;
    *(uint8_t*)0x7fff001fede5 = t175;
    *(uint8_t*)0x7fff001fede4 = t176;
    *(uint8_t*)0x7fff001fede3 = t177;
    *(uint8_t*)0x7fff001fede2 = t178;
    *(uint8_t*)0x7fff001fede1 = t179;
    *(uint64_t*)0x7fff001fede0 = v3374;

    // 0x141833cc6: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t180;
    *(uint8_t*)0x7fff001fedce = t181;
    *(uint8_t*)0x7fff001fedcd = t182;
    *(uint8_t*)0x7fff001fedcc = t183;
    *(uint8_t*)0x7fff001fedcb = t184;
    *(uint8_t*)0x7fff001fedca = t185;
    *(uint8_t*)0x7fff001fedc9 = t186;
    *(uint64_t*)0x7fff001fedc8 = v3387;

    // 0x141833cd1: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t187;
    *(uint8_t*)0x7fff001fedd6 = t188;
    *(uint8_t*)0x7fff001fedd5 = t189;
    *(uint8_t*)0x7fff001fedd4 = t190;
    *(uint8_t*)0x7fff001fedd3 = t191;
    *(uint8_t*)0x7fff001fedd2 = t192;
    *(uint8_t*)0x7fff001fedd1 = t193;
    *(uint64_t*)0x7fff001fedd0 = v3400;

    // 0x141833ce3: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t194;
    *(uint8_t*)0x7fff001fedbe = t195;
    *(uint8_t*)0x7fff001fedbd = t196;
    *(uint8_t*)0x7fff001fedbc = t197;
    *(uint8_t*)0x7fff001fedbb = t198;
    *(uint8_t*)0x7fff001fedba = t199;
    *(uint8_t*)0x7fff001fedb9 = t200;
    *(uint64_t*)0x7fff001fedb8 = v3415;

    // 0x141833d38: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xe3;
    *(uint8_t*)0x7fff001fedde = 0xb3;
    *(uint8_t*)0x7fff001feddd = 0x6e;
    *(uint8_t*)0x7fff001feddc = 0x38;
    *(uint8_t*)0x7fff001feddb = 0x35;
    *(uint8_t*)0x7fff001fedda = 0xaa;
    *(uint8_t*)0x7fff001fedd9 = 0x3e;
    *(uint64_t*)0x7fff001fedd8 = v3514;

    // 0x141833dd9: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v3579;

    // 0x141833e67: cmp r9, rax
    *(bytes<0>*)<sym> = 0x9840546356f09db8;

    // 0x141833e77: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3889;

    // 0x141833f2a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4100;

    // 0x141833f7c: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff00f = 0xe3;
    *(uint8_t*)0x7fff001ff00e = 0xb3;
    *(uint8_t*)0x7fff001ff00d = 0x6e;
    *(uint8_t*)0x7fff001ff00c = 0x38;
    *(uint8_t*)0x7fff001ff00b = 0x35;
    *(uint8_t*)0x7fff001ff00a = 0xaa;
    *(uint8_t*)0x7fff001ff009 = 0x3e;
    *(uint64_t*)0x7fff001ff008 = v4185;

    // 0x141833f9a: cmp r11, rax
    *(bytes<0>*)<sym> = t201;

    // 0x141833fa1: movzx eax, r10b
    *(bytes<0>*)<sym> = t202;
    *(bytes<0>*)<sym> = t203;

    // 0x141833fa5: and r9d, eax
    *(bytes<0>*)<sym> = t204;

    // 0x141834005: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
    *(uint64_t*)0x7fff001fee20 = v4368;

    // 0x141834023: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xffffffffffffffe1;

    // 0x14183402a: cmp rsi, rdx
    *(bytes<0>*)<sym> = v4422;

    // 0x1418340d3: and eax, 0x1a722c
    *(bytes<0>*)<sym> = t212;

    // 0x1418340db: cmp rdx, rdi
    *(bytes<0>*)<sym> = t213;

    // 0x1418340e2: or r10d, eax
    *(bytes<0>*)<sym> = t214;

    // 0x1418340e5: cmp rdi, rsi
    *(bytes<0>*)<sym> = t215;

    // 0x1418340f0: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = t216;
    *(uint8_t*)0x7fff001fee46 = t217;
    *(uint8_t*)0x7fff001fee45 = t218;
    *(uint8_t*)0x7fff001fee44 = t219;
    *(uint8_t*)0x7fff001fee43 = t220;
    *(uint8_t*)0x7fff001fee42 = t221;
    *(uint8_t*)0x7fff001fee41 = t222;
    *(uint64_t*)0x7fff001fee40 = v4716;

    // 0x1418340f3: mov qword ptr [rsi + 8], r13
    *(uint8_t*)0x7fff001fee4f = t223;
    *(uint8_t*)0x7fff001fee4e = t224;
    *(uint8_t*)0x7fff001fee4d = t225;
    *(uint8_t*)0x7fff001fee4c = t226;
    *(uint8_t*)0x7fff001fee4b = t227;
    *(uint8_t*)0x7fff001fee4a = t228;
    *(uint8_t*)0x7fff001fee49 = t229;
    *(uint64_t*)0x7fff001fee48 = v4587;

    // 0x1418340fa: adc ecx, 0
    *(bytes<0>*)<sym> = t230;

    // 0x1418340fd: sub ecx, r10d
    *(bytes<0>*)<sym> = t231;

    // 0x141834100: add ecx, 0x2d3916
    *(bytes<0>*)<sym> = t232;

    // 0x141834158: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t233;
    *(uint8_t*)0x7fff001fee76 = t234;
    *(uint8_t*)0x7fff001fee75 = t235;
    *(uint8_t*)0x7fff001fee74 = t236;
    *(uint8_t*)0x7fff001fee73 = t237;
    *(uint8_t*)0x7fff001fee72 = t238;
    *(uint8_t*)0x7fff001fee71 = t239;
    *(uint64_t*)0x7fff001fee70 = v4878;

    // 0x14183417b: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t240;
    *(uint8_t*)0x7fff001fef36 = t241;
    *(uint8_t*)0x7fff001fef35 = t242;
    *(uint8_t*)0x7fff001fef34 = t243;
    *(uint8_t*)0x7fff001fef33 = t244;
    *(uint8_t*)0x7fff001fef32 = t245;
    *(uint8_t*)0x7fff001fef31 = t246;
    *(uint64_t*)0x7fff001fef30 = v4938;

    // 0x1418341be: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t247;
    *(uint8_t*)0x7fff001fefb6 = t248;
    *(uint8_t*)0x7fff001fefb5 = t249;
    *(uint8_t*)0x7fff001fefb4 = t250;
    *(uint8_t*)0x7fff001fefb3 = t251;
    *(uint8_t*)0x7fff001fefb2 = t252;
    *(uint8_t*)0x7fff001fefb1 = t253;
    *(uint64_t*)0x7fff001fefb0 = v5049;

    // 0x1418341cf: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xaf;
    *(uint8_t*)0x7fff001fefde = 0xd4;
    *(uint8_t*)0x7fff001fefdd = 0xc8;
    *(uint8_t*)0x7fff001fefdc = 0x22;
    *(uint8_t*)0x7fff001fefdb = 0x97;
    *(uint8_t*)0x7fff001fefda = 0x2f;
    *(uint8_t*)0x7fff001fefd9 = 0xe1;
    *(uint64_t*)0x7fff001fefd8 = v5068;

    // 0x14183420c: mov qword ptr [r13 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t254;
    *(uint8_t*)0x7fff001fefe6 = t255;
    *(uint8_t*)0x7fff001fefe5 = t256;
    *(uint8_t*)0x7fff001fefe4 = t257;
    *(uint8_t*)0x7fff001fefe3 = t258;
    *(uint8_t*)0x7fff001fefe2 = t259;
    *(uint8_t*)0x7fff001fefe1 = t260;
    *(uint64_t*)0x7fff001fefe0 = v5121;

    // 0x14046e442: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0xe4;
    *(uint64_t*)0x7fff001fee38 = 0x14046e447;

    // 0x14046e44f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0xe4;
    *(uint64_t*)0x7fff001feff8 = 0x14046e453;

    // 0xe3b36e3835aa3e8f: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t261;
    *(uint8_t*)0xe3b36e3835aa3e8f = t261;

    // 0xe3b36e3835aa3e91: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t262;
    *(uint8_t*)0xe3b36e3835aa3e8f = t262;

    // 0xe3b36e3835aa3e93: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t263;
    *(uint8_t*)0xe3b36e3835aa3e8f = t263;

    // 0xe3b36e3835aa3e95: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t264;
    *(uint8_t*)0xe3b36e3835aa3e8f = t264;

    // 0xe3b36e3835aa3e97: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t265;
    *(uint8_t*)0xe3b36e3835aa3e8f = t265;

    // 0xe3b36e3835aa3e99: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t266;
    *(uint8_t*)0xe3b36e3835aa3e8f = t266;

    // 0xe3b36e3835aa3e9b: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t267;
    *(uint8_t*)0xe3b36e3835aa3e8f = t267;

    // 0xe3b36e3835aa3e9d: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t268;
    *(uint8_t*)0xe3b36e3835aa3e8f = t268;

    // 0xe3b36e3835aa3e9f: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t269;
    *(uint8_t*)0xe3b36e3835aa3e8f = t269;

    // 0xe3b36e3835aa3ea1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t270;
    *(uint8_t*)0xe3b36e3835aa3e8f = t270;

    // 0xe3b36e3835aa3ea3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t271;
    *(uint8_t*)0xe3b36e3835aa3e8f = t271;

    // 0xe3b36e3835aa3ea5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t272;
    *(uint8_t*)0xe3b36e3835aa3e8f = t272;

    // 0xe3b36e3835aa3ea7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t273;
    *(uint8_t*)0xe3b36e3835aa3e8f = t273;

    // 0xe3b36e3835aa3ea9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t274;
    *(uint8_t*)0xe3b36e3835aa3e8f = t274;

    // 0xe3b36e3835aa3eab: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t275;
    *(uint8_t*)0xe3b36e3835aa3e8f = t275;

    // 0xe3b36e3835aa3ead: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t276;
    *(uint8_t*)0xe3b36e3835aa3e8f = t276;

    // 0xe3b36e3835aa3eaf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t277;
    *(uint8_t*)0xe3b36e3835aa3e8f = t277;

    // 0xe3b36e3835aa3eb1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t278;
    *(uint8_t*)0xe3b36e3835aa3e8f = t278;

    // 0xe3b36e3835aa3eb3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t279;
    *(uint8_t*)0xe3b36e3835aa3e8f = t279;

    // 0xe3b36e3835aa3eb5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t280;
    *(uint8_t*)0xe3b36e3835aa3e8f = t280;

    // 0xe3b36e3835aa3eb7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t281;
    *(uint8_t*)0xe3b36e3835aa3e8f = t281;

    // 0xe3b36e3835aa3eb9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t282;
    *(uint8_t*)0xe3b36e3835aa3e8f = t282;

    // 0xe3b36e3835aa3ebb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t283;
    *(uint8_t*)0xe3b36e3835aa3e8f = t283;

    // 0xe3b36e3835aa3ebd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t284;
    *(uint8_t*)0xe3b36e3835aa3e8f = t284;

    // 0xe3b36e3835aa3ebf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t285;
    *(uint8_t*)0xe3b36e3835aa3e8f = t285;

    // 0xe3b36e3835aa3ec1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t286;
    *(uint8_t*)0xe3b36e3835aa3e8f = t286;

    // 0xe3b36e3835aa3ec3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t287;
    *(uint8_t*)0xe3b36e3835aa3e8f = t287;

    // 0xe3b36e3835aa3ec5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t288;
    *(uint8_t*)0xe3b36e3835aa3e8f = t288;

    // 0xe3b36e3835aa3ec7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t289;
    *(uint8_t*)0xe3b36e3835aa3e8f = t289;

    // 0xe3b36e3835aa3ec9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t290;
    *(uint8_t*)0xe3b36e3835aa3e8f = t290;

    // 0xe3b36e3835aa3ecb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t291;
    *(uint8_t*)0xe3b36e3835aa3e8f = t291;

    // 0xe3b36e3835aa3ecd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t292;
    *(uint8_t*)0xe3b36e3835aa3e8f = t292;

    // 0xe3b36e3835aa3ecf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t293;
    *(uint8_t*)0xe3b36e3835aa3e8f = t293;

    // 0xe3b36e3835aa3ed1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t294;
    *(uint8_t*)0xe3b36e3835aa3e8f = t294;

    // 0xe3b36e3835aa3ed3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t295;
    *(uint8_t*)0xe3b36e3835aa3e8f = t295;

    // 0xe3b36e3835aa3ed5: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t296;
    *(uint8_t*)0xe3b36e3835aa3e8f = t296;

    // 0xe3b36e3835aa3ed7: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t297;
    *(uint8_t*)0xe3b36e3835aa3e8f = t297;

    // 0xe3b36e3835aa3ed9: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t298;
    *(uint8_t*)0xe3b36e3835aa3e8f = t298;

    // 0xe3b36e3835aa3edb: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t299;
    *(uint8_t*)0xe3b36e3835aa3e8f = t299;

    // 0xe3b36e3835aa3edd: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t300;
    *(uint8_t*)0xe3b36e3835aa3e8f = t300;

    // 0xe3b36e3835aa3edf: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t301;
    *(uint8_t*)0xe3b36e3835aa3e8f = t301;

    // 0xe3b36e3835aa3ee1: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t302;
    *(uint8_t*)0xe3b36e3835aa3e8f = t302;

    // 0xe3b36e3835aa3ee3: add byte ptr [rax], al
    *(uint8_t*)0xe3b36e3835aa3e8f = t303;
    *(uint8_t*)0xe3b36e3835aa3e8f = t303;
```
