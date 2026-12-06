# Devirtualized pseudocode — chain driver_14039399c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14039399c` |
| seed | `0xa0d9cf27c5bc5b82` |
| insns_emulated | `10000` |
| expected_insns | `754` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc8e76a4638fa06b5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 719 |
| raw mem_writes | 19385 |
| stmts after lifting | 20104 |
| constant-only writes before fold | 19470 |
| constant-only writes after fold  | 19470 |
| byte-stores coalesced | 97 |
| stmts killed by DCE | 18834 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.48 |

## Final register state (meta.final_regs)

```
   rax = 0xc8e76a4638f9bef5
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc8e76a4638fa06b7
```

## CSE common sub-expressions

```
    t1 = (v3023 + v3011)
    t2 = (v3011 + v2053)
    t3 = (v4402 ^ v4400)
    t4 = (v4406 * v4400)
    t5 = (v4417 >> 0x3c)
    t6 = (v4426 >> 0x20)
    t7 = (v4428 >> (zext<64>(extract<7:0>(v4419)) & 0x3f))
    t8 = (v4444 ^ v4442)
    t9 = (v4448 * v4442)
   t10 = (v4459 >> 0x3c)
   t11 = (v4468 >> 0x20)
   t12 = (v4470 >> (zext<64>(extract<7:0>(v4461)) & 0x3f))
   t13 = (v4435 ^ v4413)
   t14 = (v4484 * v4400)
   t15 = (v4477 ^ v4455)
   t16 = (v4495 * v4442)
   t17 = (v4502 ^ v4491)
   t18 = (v4513 ^ v4506)
   t19 = (v4524 ^ v4522)
   t20 = (v4526 * v4522)
   t21 = (v4537 >> 0x3c)
   t22 = (v4546 >> 0x20)
   t23 = (v4548 >> (zext<64>(extract<7:0>(v4539)) & 0x3f))
   t24 = (v4555 ^ v4533)
   t25 = (v4562 * v4522)
   t26 = (v4569 ^ v4491)
   t27 = (v4580 ^ v4573)
   t28 = (v4582 | v4515)
   t29 = concat(extract<63:8>(v4515), ((v4632 == 1) ? 0x1 : 0x0))
   t30 = (v4649 ^ v4636)
   t31 = (v4651 * v4636)
   t32 = (v4662 >> 0x3c)
   t33 = (v4671 >> 0x20)
   t34 = (v4673 >> (zext<64>(extract<7:0>(v4664)) & 0x3f))
   t35 = concat(extract<63:8>(v4515), 0x0)
   t36 = (v4680 ^ v4658)
   t37 = (v4694 * v4636)
   t38 = (v4701 ^ v4491)
   t39 = concat(0x0, ((v4720 == 1) ? 0x1 : 0x0))
   t40 = (v4750 ^ v4748)
   t41 = (v4752 * v4748)
   t42 = (v4763 >> 0x3c)
   t43 = (v4772 >> 0x20)
   t44 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t45 = (v4781 ^ v4759)
   t46 = (v4788 * v4748)
   t47 = (v4795 ^ v4491)
   t48 = (v4799 - v4396)
   t49 = (v4848 + v4827)
   t50 = (v4862 ^ v4860)
   t51 = (v4864 * v4860)
   t52 = (v4875 >> 0x3c)
   t53 = (v4884 >> 0x20)
   t54 = (v4886 >> (zext<64>(extract<7:0>(v4877)) & 0x3f))
   t55 = (v4893 ^ v4871)
   t56 = (v4909 ^ v4907)
   t57 = (v4911 * v4907)
   t58 = (v4922 >> 0x3c)
   t59 = (v4931 >> 0x20)
   t60 = (v4933 >> (zext<64>(extract<7:0>(v4924)) & 0x3f))
   t61 = (v4900 * v4860)
   t62 = (v4940 ^ v4918)
   t63 = (v4951 * v4907)
   t64 = (v4958 ^ v4947)
   t65 = (v4971 ^ v4969)
   t66 = (v4973 * v4969)
   t67 = (v4984 >> 0x3c)
   t68 = (v4993 >> 0x20)
   t69 = (v4995 >> (zext<64>(extract<7:0>(v4986)) & 0x3f))
   t70 = (v5009 ^ v4962)
   t71 = (v5002 ^ v4980)
   t72 = (v5018 * v4969)
   t73 = (v5025 ^ v4947)
   t74 = (v5036 ^ v5029)
   t75 = (v5038 | v5011)
   t76 = (v5054 ^ v5052)
   t77 = (v5056 * v5052)
   t78 = (v5067 >> 0x3c)
   t79 = (v5076 >> 0x20)
   t80 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
   t81 = (v5085 ^ v5063)
   t82 = (v5092 * v5052)
   t83 = (v5099 ^ v4947)
   t84 = (v5110 ^ v5103)
   t85 = (v5112 | v5045)
   t86 = concat(0x0, ((v5214 == 1) ? 0x1 : 0x0))
   t87 = (v4858 ^ v5330)
   t88 = (v5332 * v5330)
   t89 = (v5343 >> 0x3c)
   t90 = (v5352 >> 0x20)
   t91 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t92 = (v5361 ^ v5339)
   t93 = (v5392 * v5330)
   t94 = (v5399 ^ v4947)
   t95 = (v5410 - v4396)
   t96 = (v5444 + v5436)
   t97 = (v5240 - v5527)
   t98 = -(v5527)
   t99 = (v5735 + v5711)
  t100 = (v5963 + v5711)
  t101 = (v5995 - v5988)
  t102 = (v6005 + v5997)
  t103 = (v6017 + v6025)
  t104 = (v6048 * v6050)
  t105 = (v6081 * v6083)
  t106 = (v6197 + v6189)
  t107 = extract<63:56>(v2048)
  t108 = extract<55:48>(v2048)
  t109 = extract<47:40>(v2048)
  t110 = extract<39:32>(v2048)
  t111 = extract<31:24>(v2048)
  t112 = extract<23:16>(v2048)
  t113 = extract<15:8>(v2048)
  t114 = extract<63:56>(v2050)
  t115 = extract<55:48>(v2050)
  t116 = extract<47:40>(v2050)
  t117 = extract<39:32>(v2050)
  t118 = extract<31:24>(v2050)
  t119 = extract<23:16>(v2050)
  t120 = extract<15:8>(v2050)
  t121 = extract<63:56>(v2054)
  t122 = extract<55:48>(v2054)
  t123 = extract<47:40>(v2054)
  t124 = extract<39:32>(v2054)
  t125 = extract<31:24>(v2054)
  t126 = extract<23:16>(v2054)
  t127 = extract<15:8>(v2054)
  t128 = extract<63:56>(v2058)
  t129 = extract<55:48>(v2058)
  t130 = extract<47:40>(v2058)
  t131 = extract<39:32>(v2058)
  t132 = extract<31:24>(v2058)
  t133 = extract<23:16>(v2058)
  t134 = extract<15:8>(v2058)
  t135 = extract<63:56>(v2056)
  t136 = extract<55:48>(v2056)
  t137 = extract<47:40>(v2056)
  t138 = extract<39:32>(v2056)
  t139 = extract<31:24>(v2056)
  t140 = extract<23:16>(v2056)
  t141 = extract<15:8>(v2056)
  t142 = extract<63:56>(v2051)
  t143 = extract<55:48>(v2051)
  t144 = extract<47:40>(v2051)
  t145 = extract<39:32>(v2051)
  t146 = extract<31:24>(v2051)
  t147 = extract<23:16>(v2051)
  t148 = extract<15:8>(v2051)
  t149 = extract<63:56>(v2053)
  t150 = extract<55:48>(v2053)
  t151 = extract<47:40>(v2053)
  t152 = extract<39:32>(v2053)
  t153 = extract<31:24>(v2053)
  t154 = extract<23:16>(v2053)
  t155 = extract<15:8>(v2053)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2057)
  t164 = extract<55:48>(v2057)
  t165 = extract<47:40>(v2057)
  t166 = extract<39:32>(v2057)
  t167 = extract<31:24>(v2057)
  t168 = extract<23:16>(v2057)
  t169 = extract<15:8>(v2057)
  t170 = extract<63:56>(v2403)
  t171 = extract<55:48>(v2403)
  t172 = extract<47:40>(v2403)
  t173 = extract<39:32>(v2403)
  t174 = extract<31:24>(v2403)
  t175 = extract<23:16>(v2403)
  t176 = extract<15:8>(v2403)
  t177 = extract<63:56>(v2059)
  t178 = extract<55:48>(v2059)
  t179 = extract<47:40>(v2059)
  t180 = extract<39:32>(v2059)
  t181 = extract<31:24>(v2059)
  t182 = extract<23:16>(v2059)
  t183 = extract<15:8>(v2059)
  t184 = extract<63:56>(v2049)
  t185 = extract<55:48>(v2049)
  t186 = extract<47:40>(v2049)
  t187 = extract<39:32>(v2049)
  t188 = extract<31:24>(v2049)
  t189 = extract<23:16>(v2049)
  t190 = extract<15:8>(v2049)
  t191 = extract<63:56>(v3025)
  t192 = extract<55:48>(v3025)
  t193 = extract<47:40>(v3025)
  t194 = extract<39:32>(v3025)
  t195 = extract<31:24>(v3025)
  t196 = extract<23:16>(v3025)
  t197 = extract<15:8>(v3025)
  t198 = extract<63:56>(v3044)
  t199 = extract<55:48>(v3044)
  t200 = extract<47:40>(v3044)
  t201 = extract<39:32>(v3044)
  t202 = extract<31:24>(v3044)
  t203 = extract<23:16>(v3044)
  t204 = extract<15:8>(v3044)
  t205 = extract<63:56>(v4446)
  t206 = extract<55:48>(v4446)
  t207 = extract<47:40>(v4446)
  t208 = extract<39:32>(v4446)
  t209 = extract<31:24>(v4446)
  t210 = extract<23:16>(v4446)
  t211 = extract<15:8>(v4446)
  t212 = (v4705 - v4712)
  t213 = extract<63:56>(v5242)
  t214 = extract<55:48>(v5242)
  t215 = extract<47:40>(v5242)
  t216 = extract<39:32>(v5242)
  t217 = extract<31:24>(v5242)
  t218 = extract<23:16>(v5242)
  t219 = extract<15:8>(v5242)
  t220 = extract<63:56>(v5255)
  t221 = extract<55:48>(v5255)
  t222 = extract<47:40>(v5255)
  t223 = extract<39:32>(v5255)
  t224 = extract<31:24>(v5255)
  t225 = extract<23:16>(v5255)
  t226 = extract<15:8>(v5255)
  t227 = extract<63:56>(v5268)
  t228 = extract<55:48>(v5268)
  t229 = extract<47:40>(v5268)
  t230 = extract<39:32>(v5268)
  t231 = extract<31:24>(v5268)
  t232 = extract<23:16>(v5268)
  t233 = extract<15:8>(v5268)
  t234 = extract<63:56>(v5281)
  t235 = extract<55:48>(v5281)
  t236 = extract<47:40>(v5281)
  t237 = extract<39:32>(v5281)
  t238 = extract<31:24>(v5281)
  t239 = extract<23:16>(v5281)
  t240 = extract<15:8>(v5281)
  t241 = extract<63:56>(v5663)
  t242 = extract<55:48>(v5663)
  t243 = extract<47:40>(v5663)
  t244 = extract<39:32>(v5663)
  t245 = extract<31:24>(v5663)
  t246 = extract<23:16>(v5663)
  t247 = extract<15:8>(v5663)
  t248 = extract<63:56>(v5739)
  t249 = extract<55:48>(v5739)
  t250 = extract<47:40>(v5739)
  t251 = extract<39:32>(v5739)
  t252 = extract<31:24>(v5739)
  t253 = extract<23:16>(v5739)
  t254 = extract<15:8>(v5739)
  t255 = extract<63:56>(v5875)
  t256 = extract<55:48>(v5875)
  t257 = extract<47:40>(v5875)
  t258 = extract<39:32>(v5875)
  t259 = extract<31:24>(v5875)
  t260 = extract<23:16>(v5875)
  t261 = extract<15:8>(v5875)
  t262 = extract<63:56>(v5967)
  t263 = extract<55:48>(v5967)
  t264 = extract<47:40>(v5967)
  t265 = extract<39:32>(v5967)
  t266 = extract<31:24>(v5967)
  t267 = extract<23:16>(v5967)
  t268 = extract<15:8>(v5967)
  t269 = extract<63:56>(v6029)
  t270 = extract<55:48>(v6029)
  t271 = extract<47:40>(v6029)
  t272 = extract<39:32>(v6029)
  t273 = extract<31:24>(v6029)
  t274 = extract<23:16>(v6029)
  t275 = extract<15:8>(v6029)
  t276 = extract<63:56>(v6062)
  t277 = extract<55:48>(v6062)
  t278 = extract<47:40>(v6062)
  t279 = extract<39:32>(v6062)
  t280 = extract<31:24>(v6062)
  t281 = extract<23:16>(v6062)
  t282 = extract<15:8>(v6062)
  t283 = extract<63:56>(v6093)
  t284 = extract<55:48>(v6093)
  t285 = extract<47:40>(v6093)
  t286 = extract<39:32>(v6093)
  t287 = extract<31:24>(v6093)
  t288 = extract<23:16>(v6093)
  t289 = extract<15:8>(v6093)
  t290 = extract<63:56>(v6128)
  t291 = extract<55:48>(v6128)
  t292 = extract<47:40>(v6128)
  t293 = extract<39:32>(v6128)
  t294 = extract<31:24>(v6128)
  t295 = extract<23:16>(v6128)
  t296 = extract<15:8>(v6128)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14136a335: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423b6ea4: mov rbp, rsp
    rbp = v2770;

    // 0x1423b6eae: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1423b6ed5: mov rsi, rdx
    rsi = v2820;

    // 0x1423b6ed8: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1423b6f0d: mov rcx, rdx
    rcx = v2862;

    // 0x1423b6f10: or rcx, rsi
    rcx = v2875;

    // 0x1423b6f13: mov rbx, rsi
    rbx = v2822;

    // 0x1423b6f24: mov rdx, rax
    rdx = v2897;

    // 0x1423b6f2a: mov rsi, rdx
    rsi = v2901;

    // 0x1423b6f3d: imul rdi, rcx
    rdi = v2921;

    // 0x1423b6f58: mov rdi, rsi
    rdi = v2962;

    // 0x1423b6f8c: imul rsi, rcx
    rsi = v3001;

    // 0x1423b6f90: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1423b6f95: add rcx, rdx
    rcx = t1;

    // 0x1423b6f9f: add rdx, qword ptr [r12 + 0xf8]
    rdx = t2;

    // 0x1423b6fb1: mov r10, r9
    r10 = v2824;

    // 0x1423b6fe6: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1423b701e: imul r9, rdi
    r9 = v3165;

    // 0x1423b7036: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1423b703e: mov rcx, r11
    rcx = v3216;

    // 0x1423b704f: mov rax, rcx
    rax = v3220;

    // 0x1423b7055: mov rsi, rax
    rsi = v3231;

    // 0x1423b7058: add r14, r9
    r14 = v3190;

    // 0x1423b7096: add rax, rsi
    rax = v3236;

    // 0x1423b709b: mov rcx, rax
    rcx = v3318;

    // 0x1423b70af: add rcx, rcx
    rcx = v3359;

    // 0x1423b70b8: lea rsi, [rax + r14]
    rsi = v3374;

    // 0x1423b70cc: add rcx, rax
    rcx = v3318;

    // 0x1423b7114: mov rbx, rdx
    rbx = v3495;

    // 0x1423b7128: mov r9, r11
    r9 = v3216;

    // 0x1423b712b: xor r9, rsi
    r9 = v3540;

    // 0x1423b7132: mov rcx, r9
    rcx = v3551;

    // 0x1423b7139: mov rdx, r9
    rdx = v3551;

    // 0x1423b7161: mov rsi, r11
    rsi = v3216;

    // 0x1423b7164: mov r14, r11
    r14 = v3216;

    // 0x1423b7167: xor rsi, rax
    rsi = v3601;

    // 0x1423b716e: mov rcx, rsi
    rcx = v3614;

    // 0x1423b7175: mov r9, rsi
    r9 = v3614;

    // 0x1423b7182: mov r11, r9
    r11 = v3643;

    // 0x1423b718f: mov r10, r14
    r10 = v3605;

    // 0x1423b7192: xor r10, r9
    r10 = v3652;

    // 0x1423b7199: mov rcx, r10
    rcx = v3663;

    // 0x1423b71a0: mov rsi, r10
    rsi = v3663;

    // 0x1423b71c2: mov r9, r14
    r9 = v3605;

    // 0x1423b71c5: xor r9, rax
    r9 = v3714;

    // 0x1423b71cc: mov rcx, r9
    rcx = v3725;

    // 0x1423b71d3: mov r10, r9
    r10 = v3725;

    // 0x1423b7205: add r15, rbx
    r15 = v3527;

    // 0x1423b7239: mov r10, r14
    r10 = v3605;

    // 0x1423b723c: xor r10, r9
    r10 = v3857;

    // 0x1423b7243: mov rcx, r10
    rcx = v3868;

    // 0x1423b724a: mov r11, r10
    r11 = v3868;

    // 0x1423b7275: mov rbx, rcx
    rbx = v3929;

    // 0x1423b7289: mov r9, r14
    r9 = v3605;

    // 0x1423b728c: xor r9, rsi
    r9 = v3949;

    // 0x1423b7293: mov rcx, r9
    rcx = v3960;

    // 0x1423b729a: mov rdx, r9
    rdx = v3960;

    // 0x1423b72b1: mov r11, r14
    r11 = v3605;

    // 0x1423b72b4: xor r11, r10
    r11 = v3996;

    // 0x1423b72bb: mov rcx, r11
    rcx = v4007;

    // 0x1423b72c2: mov r9, r11
    r9 = v4007;

    // 0x1423b72e4: mov r10, r14
    r10 = v3605;

    // 0x1423b72e7: xor r10, rsi
    r10 = v4058;

    // 0x1423b72ee: mov rcx, r10
    rcx = v4069;

    // 0x1423b72f5: mov r11, r10
    r11 = v4069;

    // 0x1423b72fc: shr r11, cl
    r11 = v4084;

    // 0x1423b7336: sub rsi, rax
    rsi = v4147;

    // 0x1423b7344: imul rsi, r10
    rsi = v4149;

    // 0x1423b7358: mov r10, r14
    r10 = v3605;

    // 0x1423b7362: xor r10, r9
    r10 = v4183;

    // 0x1423b7369: mov rcx, r10
    rcx = v4205;

    // 0x1423b7370: mov r11, r10
    r11 = v4205;

    // 0x1423b739a: mov r11, rdi
    r11 = v4276;

    // 0x1423b73a7: mov r9, r14
    r9 = v3605;

    // 0x1423b73aa: xor r9, rdi
    r9 = v4280;

    // 0x1423b73b1: mov rcx, r9
    rcx = v4291;

    // 0x1423b73b8: mov r10, r9
    r10 = v4291;

    // 0x1423b73bf: shr r10, cl
    r10 = v4306;

    // 0x1423b73d6: add rsi, rax
    rsi = v4170;

    // 0x1423b73ed: add rax, rsi
    rax = v4358;

    // 0x1423b73f0: mov r14, rax
    r14 = v4388;

    // 0x1423b73f3: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1423b7405: mov rsi, rax
    rsi = v4398;

    // 0x1423b7408: mov r10, rax
    r10 = v4398;

    // 0x1423b740b: xor rsi, rdx
    rsi = t3;

    // 0x1423b740e: imul rsi, rdx
    rsi = t4;

    // 0x1423b7412: mov rcx, rsi
    rcx = v4413;

    // 0x1423b7415: shr rcx, 0x3c
    rcx = t5;

    // 0x1423b7419: mov rax, rsi
    rax = v4413;

    // 0x1423b741c: shr rax, 0x20
    rax = t6;

    // 0x1423b7420: shr rax, cl
    rax = t7;

    // 0x1423b742d: mov r9, r10
    r9 = v4404;

    // 0x1423b7430: mov r11, r10
    r11 = v4404;

    // 0x1423b7433: xor r9, rdi
    r9 = t8;

    // 0x1423b7436: imul r9, rdi
    r9 = t9;

    // 0x1423b743a: mov rcx, r9
    rcx = v4455;

    // 0x1423b743d: shr rcx, 0x3c
    rcx = t10;

    // 0x1423b7441: mov r10, r9
    r10 = v4455;

    // 0x1423b7444: shr r10, 0x20
    r10 = t11;

    // 0x1423b7448: shr r10, cl
    r10 = t12;

    // 0x1423b744b: xor rax, rsi
    rax = t13;

    // 0x1423b744e: imul rax, rdx
    rax = t14;

    // 0x1423b7452: xor r10, r9
    r10 = t15;

    // 0x1423b7455: imul r10, rdi
    r10 = t16;

    // 0x1423b7459: xor r10, rax
    r10 = t17;

    // 0x1423b7466: xor rdx, r10
    rdx = t18;

    // 0x1423b7473: mov rdi, r11
    rdi = v4446;

    // 0x1423b7476: xor rdi, rsi
    rdi = t19;

    // 0x1423b7479: imul rdi, rsi
    rdi = t20;

    // 0x1423b747d: mov rcx, rdi
    rcx = v4533;

    // 0x1423b7480: shr rcx, 0x3c
    rcx = t21;

    // 0x1423b7484: mov r9, rdi
    r9 = v4533;

    // 0x1423b7487: shr r9, 0x20
    r9 = t22;

    // 0x1423b748b: shr r9, cl
    r9 = t23;

    // 0x1423b748e: xor r9, rdi
    r9 = t24;

    // 0x1423b7491: imul r9, rsi
    r9 = t25;

    // 0x1423b7495: xor r9, rax
    r9 = t26;

    // 0x1423b74a2: xor rcx, r9
    rcx = t27;

    // 0x1423b74c3: mov r10, rdi
    r10 = v4621;

    // 0x1423b74c6: or rcx, rdx
    rcx = t28;

    // 0x1423b74c9: sete dl
    rdx = t29;

    // 0x1423b74dd: mov rdi, r11
    rdi = v4446;

    // 0x1423b74e0: xor rdi, rsi
    rdi = t30;

    // 0x1423b74e3: imul rdi, rsi
    rdi = t31;

    // 0x1423b74e7: mov rcx, rdi
    rcx = v4658;

    // 0x1423b74ea: shr rcx, 0x3c
    rcx = t32;

    // 0x1423b74ee: mov r9, rdi
    r9 = v4658;

    // 0x1423b74f1: shr r9, 0x20
    r9 = t33;

    // 0x1423b74f5: shr r9, cl
    r9 = t34;

    // 0x1423b74f8: and dl, r8b
    rdx = t35;

    // 0x1423b74fb: xor r9, rdi
    r9 = t36;

    // 0x1423b74fe: imul r9, rsi
    r9 = t37;

    // 0x1423b7502: xor r9, rax
    r9 = t38;

    // 0x1423b7517: sete sil
    rsi = t39;

    // 0x1423b7520: mov rdi, rsi
    rdi = v4728;

    // 0x1423b7531: mov rsi, r11
    rsi = v4446;

    // 0x1423b7534: xor rsi, rdx
    rsi = t40;

    // 0x1423b7537: imul rsi, rdx
    rsi = t41;

    // 0x1423b753b: mov rcx, rsi
    rcx = v4759;

    // 0x1423b753e: shr rcx, 0x3c
    rcx = t42;

    // 0x1423b7542: mov r8, rsi
    r8 = v4759;

    // 0x1423b7545: shr r8, 0x20
    r8 = t43;

    // 0x1423b7549: shr r8, cl
    r8 = t44;

    // 0x1423b754c: xor r8, rsi
    r8 = t45;

    // 0x1423b754f: imul r8, rdx
    r8 = t46;

    // 0x1423b7553: xor r8, rax
    r8 = t47;

    // 0x1423b7556: sub r8, r14
    r8 = t48;

    // 0x1423b7559: mov rbx, r14
    rbx = v4396;

    // 0x1423b7560: sub r8, r10
    r8 = v4806;

    // 0x1423b7563: mov r15, r10
    r15 = v4625;

    // 0x1423b7574: add r11, r8
    r11 = t49;

    // 0x1423b7577: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1423b7586: mov rsi, r8
    rsi = v4858;

    // 0x1423b7589: xor rsi, rax
    rsi = t50;

    // 0x1423b758c: imul rsi, rax
    rsi = t51;

    // 0x1423b7590: mov rcx, rsi
    rcx = v4871;

    // 0x1423b7593: shr rcx, 0x3c
    rcx = t52;

    // 0x1423b7597: mov rdx, rsi
    rdx = v4871;

    // 0x1423b759a: shr rdx, 0x20
    rdx = t53;

    // 0x1423b759e: shr rdx, cl
    rdx = t54;

    // 0x1423b75a1: xor rdx, rsi
    rdx = t55;

    // 0x1423b75ae: mov r10, r8
    r10 = v4858;

    // 0x1423b75b1: xor r10, r9
    r10 = t56;

    // 0x1423b75b4: imul r10, r9
    r10 = t57;

    // 0x1423b75b8: mov rcx, r10
    rcx = v4918;

    // 0x1423b75bb: shr rcx, 0x3c
    rcx = t58;

    // 0x1423b75bf: mov rsi, r10
    rsi = v4918;

    // 0x1423b75c2: shr rsi, 0x20
    rsi = t59;

    // 0x1423b75c6: shr rsi, cl
    rsi = t60;

    // 0x1423b75c9: imul rdx, rax
    rdx = t61;

    // 0x1423b75cd: xor rsi, r10
    rsi = t62;

    // 0x1423b75d0: imul rsi, r9
    rsi = t63;

    // 0x1423b75d4: xor rsi, rdx
    rsi = t64;

    // 0x1423b75e1: mov r9, r8
    r9 = v4858;

    // 0x1423b75e4: xor r9, rax
    r9 = t65;

    // 0x1423b75e7: imul r9, rax
    r9 = t66;

    // 0x1423b75eb: mov rcx, r9
    rcx = v4980;

    // 0x1423b75ee: shr rcx, 0x3c
    rcx = t67;

    // 0x1423b75f2: mov r10, r9
    r10 = v4980;

    // 0x1423b75f5: shr r10, 0x20
    r10 = t68;

    // 0x1423b75f9: shr r10, cl
    r10 = t69;

    // 0x1423b7606: xor rcx, rsi
    rcx = t70;

    // 0x1423b7609: xor r10, r9
    r10 = t71;

    // 0x1423b760c: imul r10, rax
    r10 = t72;

    // 0x1423b7610: xor r10, rdx
    r10 = t73;

    // 0x1423b761d: xor rax, r10
    rax = t74;

    // 0x1423b7620: or rax, rcx
    rax = t75;

    // 0x1423b762d: mov r9, r8
    r9 = v4858;

    // 0x1423b7630: xor r9, rsi
    r9 = t76;

    // 0x1423b7633: imul r9, rsi
    r9 = t77;

    // 0x1423b7637: mov rcx, r9
    rcx = v5063;

    // 0x1423b763a: shr rcx, 0x3c
    rcx = t78;

    // 0x1423b763e: mov r10, r9
    r10 = v5063;

    // 0x1423b7641: shr r10, 0x20
    r10 = t79;

    // 0x1423b7645: shr r10, cl
    r10 = t80;

    // 0x1423b7648: xor r10, r9
    r10 = t81;

    // 0x1423b764b: imul r10, rsi
    r10 = t82;

    // 0x1423b764f: xor r10, rdx
    r10 = t83;

    // 0x1423b765c: xor rcx, r10
    rcx = t84;

    // 0x1423b7672: mov r10, qword ptr [rbp - 0xc8]
    r10 = v2822;

    // 0x1423b7683: add r13, rbx
    r13 = v4814;

    // 0x1423b76a2: or rcx, rax
    rcx = t85;

    // 0x1423b76a9: mov rbx, qword ptr [r12]
    rbx = v2710;

    // 0x1423b76b4: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1423b76b9: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1423b76c5: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1423b76d4: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1423b76e0: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1423b76f9: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2941;

    // 0x1423b770f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3084;

    // 0x1423b771b: sete r11b
    r11 = t86;

    // 0x1423b7729: xor r8, rdi
    r8 = t87;

    // 0x1423b772c: imul r8, rdi
    r8 = t88;

    // 0x1423b7730: mov rcx, r8
    rcx = v5339;

    // 0x1423b7733: shr rcx, 0x3c
    rcx = t89;

    // 0x1423b7737: mov r9, r8
    r9 = v5339;

    // 0x1423b773a: shr r9, 0x20
    r9 = t90;

    // 0x1423b773e: shr r9, cl
    r9 = t91;

    // 0x1423b7741: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3260;

    // 0x1423b7745: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3287;

    // 0x1423b774c: mov r15, qword ptr [rbp - 0xb0]
    r15 = v3794;

    // 0x1423b775a: xor r9, r8
    r9 = t92;

    // 0x1423b775d: imul r9, rdi
    r9 = t93;

    // 0x1423b7761: xor r9, rdx
    r9 = t94;

    // 0x1423b7764: mov rcx, r9
    rcx = v5403;

    // 0x1423b7767: sub rcx, qword ptr [rbp - 0x50]
    rcx = t95;

    // 0x1423b776b: sub rcx, qword ptr [rbp - 0x58]
    rcx = v5412;

    // 0x1423b776f: sub rcx, qword ptr [rbp - 0x60]
    rcx = v5420;

    // 0x1423b7773: sub rcx, rsi
    rcx = v5428;

    // 0x1423b7780: add rdi, rcx
    rdi = t96;

    // 0x1423b7786: add r13, rsi
    r13 = v5454;

    // 0x1423b779e: add rcx, rdi
    rcx = v5472;

    // 0x1423b77a1: mov rdx, rcx
    rdx = v5495;

    // 0x1423b77b1: mov r14, qword ptr [rbp - 0x28]
    r14 = v5268;

    // 0x1423b77b5: sub rax, r14
    rax = t97;

    // 0x1423b77be: mov r8, qword ptr [rbp - 0x48]
    r8 = v4322;

    // 0x1423b77c2: or r8, rsi
    r8 = v5539;

    // 0x1423b77c9: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x1423b77d3: mov r10, qword ptr [rbp - 0x68]
    r10 = v5298;

    // 0x1423b77d7: mov rbx, r10
    rbx = v5576;

    // 0x1423b77dd: sub rbx, r14
    rbx = t98;

    // 0x1423b77e0: sub rbx, r8
    rbx = v5587;

    // 0x1423b77e3: sub rax, r8
    rax = v5529;

    // 0x1423b77e6: add r8, r14
    r8 = v5527;

    // 0x1423b77ee: add r8, rbx
    r8 = v5611;

    // 0x1423b77f1: sub rax, rbx
    rax = v5603;

    // 0x1423b77f4: mov rcx, r11
    rcx = v5385;

    // 0x1423b77f7: or rcx, qword ptr [rbp - 0x38]
    rcx = v5185;

    // 0x1423b77fb: mov rbx, rcx
    rbx = v5641;

    // 0x1423b77fe: mov r11, qword ptr [rbp - 0x78]
    r11 = v4728;

    // 0x1423b7802: or rbx, r11
    rbx = v5650;

    // 0x1423b7809: add rax, r8
    rax = v5623;

    // 0x1423b780c: mov r12, qword ptr [rbp - 0x70]
    r12 = v2673;

    // 0x1423b781c: or rdi, qword ptr [rbp - 0xf8]
    rdi = v2862;

    // 0x1423b7834: or rdi, r11
    rdi = v5702;

    // 0x1423b7837: or rdi, rcx
    rdi = v5719;

    // 0x1423b783a: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3025;

    // 0x1423b7841: imul r8, rdi
    r8 = v5733;

    // 0x1423b7845: add r8, rax
    r8 = t99;

    // 0x1423b784d: mov rdx, r10
    rdx = v5576;

    // 0x1423b7850: mov r8, r10
    r8 = v5576;

    // 0x1423b7870: and r15, r10
    r15 = v5782;

    // 0x1423b7890: or r13, rdx
    r13 = v5816;

    // 0x1423b7893: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5242;

    // 0x1423b7897: sub rdx, r13
    rdx = v5861;

    // 0x1423b789a: imul rdx, rdi
    rdx = v5863;

    // 0x1423b789e: add rdx, r13
    rdx = v5871;

    // 0x1423b78a9: mov r14, qword ptr [rbp - 0x40]
    r14 = v4608;

    // 0x1423b78ad: or rsi, r14
    rsi = v5894;

    // 0x1423b78b0: mov r10, qword ptr [rbp - 0x48]
    r10 = v4322;

    // 0x1423b78b4: or rsi, r10
    rsi = v5903;

    // 0x1423b78b7: or rsi, rcx
    rsi = v5641;

    // 0x1423b78ba: or rsi, r11
    rsi = v5650;

    // 0x1423b78bd: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3605;

    // 0x1423b78c4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3495;

    // 0x1423b78d2: add rcx, r8
    rcx = v5928;

    // 0x1423b78dd: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3044;

    // 0x1423b78e4: imul rcx, rdi
    rcx = v5961;

    // 0x1423b78e8: add rcx, rax
    rcx = t100;

    // 0x1423b7901: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5255;

    // 0x1423b7908: sub rdx, rax
    rdx = t101;

    // 0x1423b7915: add rcx, rdx
    rcx = t102;

    // 0x1423b7925: imul rcx, rdi
    rcx = v6007;

    // 0x1423b7929: add rsi, rcx
    rsi = t103;

    // 0x1423b793e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5268;

    // 0x1423b7942: imul rax, rcx
    rax = t104;

    // 0x1423b7946: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5385;

    // 0x1423b794e: add rax, rcx
    rax = v6050;

    // 0x1423b7963: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4446;

    // 0x1423b796a: imul rax, rcx
    rax = t105;

    // 0x1423b7972: add rax, rcx
    rax = v6083;

    // 0x1423b797d: mov rax, qword ptr [rbp - 0x98]
    rax = v5281;

    // 0x1423b7984: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5315;

    // 0x1423b7988: sub rax, rcx
    rax = v6112;

    // 0x1423b798b: imul rax, rdi
    rax = v6116;

    // 0x1423b798f: add rax, rcx
    rax = v6124;

    // 0x1423b79a4: mov r8, qword ptr [rbp - 0x88]
    r8 = v5227;

    // 0x1423b79ae: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3929;

    // 0x1423b79c3: sub rcx, rax
    rcx = v6165;

    // 0x1423b79c6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5185;

    // 0x1423b79ce: sub r9, rax
    r9 = v5403;

    // 0x1423b79d1: sub r9, rcx
    r9 = v6181;

    // 0x1423b79de: add rsi, r9
    rsi = t106;

    // 0x1423b79e1: add rax, r8
    rax = v6149;

    // 0x1423b79e4: add rax, rcx
    rax = v6207;

    // 0x1423b79f8: add rcx, rsi
    rcx = v6225;

    // 0x1423b7a69: add rcx, rsi
    rcx = v6323;

    // 0x1423b7a6c: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v6325;

    // 0x1423b7a88: sub rsi, rdi
    rsi = v6337;

    // 0x1423b7a9c: sub rsi, r8
    rsi = v6359;

    // 0x1423b7ab0: sub rsi, r9
    rsi = v6381;

    // 0x1423b7ac4: sub rsi, r10
    rsi = v6403;

    // 0x1423b7ad8: add rax, qword ptr [rbp - 0x100]
    rax = v2824;

    // 0x1423b7ae2: add rax, rdi
    rax = v6455;

    // 0x1423b7ae5: add rax, r8
    rax = v6463;

    // 0x1423b7ae8: add rax, r9
    rax = v6471;

    // 0x1423b7aeb: add rax, r10
    rax = v6479;

    // 0x1423b7aee: add rax, r11
    rax = v6487;

    // 0x1423b7b09: pop rbp
    rbp = v2057;

    // 0x14040999b: mov rsp, r12
    rsp = v5671;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5663;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v5739;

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
    r9 = v5875;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v5942;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v5967;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6029;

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
    rbx = v6062;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6093;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6128;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404099ab: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t107;
    *(uint8_t*)0x7fff001fee4e = t108;
    *(uint8_t*)0x7fff001fee4d = t109;
    *(uint8_t*)0x7fff001fee4c = t110;
    *(uint8_t*)0x7fff001fee4b = t111;
    *(uint8_t*)0x7fff001fee4a = t112;
    *(uint8_t*)0x7fff001fee49 = t113;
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
    *(uint8_t*)0x7fff001fee77 = t114;
    *(uint8_t*)0x7fff001fee76 = t115;
    *(uint8_t*)0x7fff001fee75 = t116;
    *(uint8_t*)0x7fff001fee74 = t117;
    *(uint8_t*)0x7fff001fee73 = t118;
    *(uint8_t*)0x7fff001fee72 = t119;
    *(uint8_t*)0x7fff001fee71 = t120;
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
    *(uint8_t*)0x7fff001fee97 = t121;
    *(uint8_t*)0x7fff001fee96 = t122;
    *(uint8_t*)0x7fff001fee95 = t123;
    *(uint8_t*)0x7fff001fee94 = t124;
    *(uint8_t*)0x7fff001fee93 = t125;
    *(uint8_t*)0x7fff001fee92 = t126;
    *(uint8_t*)0x7fff001fee91 = t127;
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
    *(uint8_t*)0x7fff001feecf = t128;
    *(uint8_t*)0x7fff001feece = t129;
    *(uint8_t*)0x7fff001feecd = t130;
    *(uint8_t*)0x7fff001feecc = t131;
    *(uint8_t*)0x7fff001feecb = t132;
    *(uint8_t*)0x7fff001feeca = t133;
    *(uint8_t*)0x7fff001feec9 = t134;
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
    *(uint8_t*)0x7fff001fee27 = t135;
    *(uint8_t*)0x7fff001fee26 = t136;
    *(uint8_t*)0x7fff001fee25 = t137;
    *(uint8_t*)0x7fff001fee24 = t138;
    *(uint8_t*)0x7fff001fee23 = t139;
    *(uint8_t*)0x7fff001fee22 = t140;
    *(uint8_t*)0x7fff001fee21 = t141;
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
    *(uint8_t*)0x7fff001fef2f = t142;
    *(uint8_t*)0x7fff001fef2e = t143;
    *(uint8_t*)0x7fff001fef2d = t144;
    *(uint8_t*)0x7fff001fef2c = t145;
    *(uint8_t*)0x7fff001fef2b = t146;
    *(uint8_t*)0x7fff001fef2a = t147;
    *(uint8_t*)0x7fff001fef29 = t148;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t149;
    *(uint8_t*)0x7fff001fef3e = t150;
    *(uint8_t*)0x7fff001fef3d = t151;
    *(uint8_t*)0x7fff001fef3c = t152;
    *(uint8_t*)0x7fff001fef3b = t153;
    *(uint8_t*)0x7fff001fef3a = t154;
    *(uint8_t*)0x7fff001fef39 = t155;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t156;
    *(uint8_t*)0x7fff001fef46 = t157;
    *(uint8_t*)0x7fff001fef45 = t158;
    *(uint8_t*)0x7fff001fef44 = t159;
    *(uint8_t*)0x7fff001fef43 = t160;
    *(uint8_t*)0x7fff001fef42 = t161;
    *(uint8_t*)0x7fff001fef41 = t162;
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
    *(uint8_t*)0x7fff001fef67 = t163;
    *(uint8_t*)0x7fff001fef66 = t164;
    *(uint8_t*)0x7fff001fef65 = t165;
    *(uint8_t*)0x7fff001fef64 = t166;
    *(uint8_t*)0x7fff001fef63 = t167;
    *(uint8_t*)0x7fff001fef62 = t168;
    *(uint8_t*)0x7fff001fef61 = t169;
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
    *(uint8_t*)0x7fff001fef97 = t170;
    *(uint8_t*)0x7fff001fef96 = t171;
    *(uint8_t*)0x7fff001fef95 = t172;
    *(uint8_t*)0x7fff001fef94 = t173;
    *(uint8_t*)0x7fff001fef93 = t174;
    *(uint8_t*)0x7fff001fef92 = t175;
    *(uint8_t*)0x7fff001fef91 = t176;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t177;
    *(uint8_t*)0x7fff001fef9e = t178;
    *(uint8_t*)0x7fff001fef9d = t179;
    *(uint8_t*)0x7fff001fef9c = t180;
    *(uint8_t*)0x7fff001fef9b = t181;
    *(uint8_t*)0x7fff001fef9a = t182;
    *(uint8_t*)0x7fff001fef99 = t183;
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
    *(uint8_t*)0x7fff001fefb7 = t184;
    *(uint8_t*)0x7fff001fefb6 = t185;
    *(uint8_t*)0x7fff001fefb5 = t186;
    *(uint8_t*)0x7fff001fefb4 = t187;
    *(uint8_t*)0x7fff001fefb3 = t188;
    *(uint8_t*)0x7fff001fefb2 = t189;
    *(uint8_t*)0x7fff001fefb1 = t190;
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

    // 0x1403939b3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14136a346: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14136a357: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423b6ea3: push rbp
    *(uint8_t*)0x7fff001fee37 = t163;
    *(uint8_t*)0x7fff001fee36 = t164;
    *(uint8_t*)0x7fff001fee35 = t165;
    *(uint8_t*)0x7fff001fee34 = t166;
    *(uint8_t*)0x7fff001fee33 = t167;
    *(uint8_t*)0x7fff001fee32 = t168;
    *(uint8_t*)0x7fff001fee31 = t169;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1423b6ecf: cmp r13, rax
    *(bytes<0>*)<sym> = 0xaf31a4be91985528;

    // 0x1423b6eed: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd0084aa9a125afb6;

    // 0x1423b6f00: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd0084aa9a125afb5;

    // 0x1423b6f06: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v2862;

    // 0x1423b6f16: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2822;

    // 0x1423b6f47: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v2941;

    // 0x1423b6f5b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0xfc;
    *(uint8_t*)0x7fff001fed46 = 0x88;
    *(uint8_t*)0x7fff001fed45 = 0xf0;
    *(uint8_t*)0x7fff001fed44 = 0xc2;
    *(uint8_t*)0x7fff001fed43 = 0x63;
    *(uint8_t*)0x7fff001fed42 = 0x6c;
    *(uint8_t*)0x7fff001fed41 = 0x5a;
    *(uint64_t*)0x7fff001fed40 = v2962;

    // 0x1423b6f98: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t191;
    *(uint8_t*)0x7fff001fed4e = t192;
    *(uint8_t*)0x7fff001fed4d = t193;
    *(uint8_t*)0x7fff001fed4c = t194;
    *(uint8_t*)0x7fff001fed4b = t195;
    *(uint8_t*)0x7fff001fed4a = t196;
    *(uint8_t*)0x7fff001fed49 = t197;
    *(uint64_t*)0x7fff001fed48 = v3025;

    // 0x1423b6fa7: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t198;
    *(uint8_t*)0x7fff001fed2e = t199;
    *(uint8_t*)0x7fff001fed2d = t200;
    *(uint8_t*)0x7fff001fed2c = t201;
    *(uint8_t*)0x7fff001fed2b = t202;
    *(uint8_t*)0x7fff001fed2a = t203;
    *(uint8_t*)0x7fff001fed29 = t204;
    *(uint64_t*)0x7fff001fed28 = v3044;

    // 0x1423b6fb4: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v2824;

    // 0x1423b6fbe: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3084;

    // 0x1423b6fcc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x119b377b659fab09;

    // 0x1423b6fcf: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1423b6fdf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x119b377b659fab0a;

    // 0x1423b706a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3260;

    // 0x1423b7075: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3287;

    // 0x1423b70e4: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b70ec: cmp rsi, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b7117: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xc8;
    *(uint8_t*)0x7fff001fed66 = 0xe7;
    *(uint8_t*)0x7fff001fed65 = 0x6a;
    *(uint8_t*)0x7fff001fed64 = 0x46;
    *(uint8_t*)0x7fff001fed63 = 0x38;
    *(uint8_t*)0x7fff001fed62 = 0xf9;
    *(uint8_t*)0x7fff001fed61 = 0xbe;
    *(uint64_t*)0x7fff001fed60 = v3495;

    // 0x1423b7208: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0xc8;
    *(uint8_t*)0x7fff001fed86 = 0xe7;
    *(uint8_t*)0x7fff001fed85 = 0x6a;
    *(uint8_t*)0x7fff001fed84 = 0x46;
    *(uint8_t*)0x7fff001fed83 = 0x38;
    *(uint8_t*)0x7fff001fed82 = 0xf9;
    *(uint8_t*)0x7fff001fed81 = 0xbe;
    *(uint64_t*)0x7fff001fed80 = v3794;

    // 0x1423b7212: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xec;
    *(uint8_t*)0x7fff001fed56 = 0x16;
    *(uint8_t*)0x7fff001fed55 = 0x43;
    *(uint8_t*)0x7fff001fed54 = 0xc9;
    *(uint8_t*)0x7fff001fed53 = 0xa0;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0x9a;
    *(uint64_t*)0x7fff001fed50 = v3813;

    // 0x1423b7268: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x90ae00e4585c9b18;

    // 0x1423b7278: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3929;

    // 0x1423b733d: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4157;

    // 0x1423b735b: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3605;

    // 0x1423b7393: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd42620e5affb12cd;

    // 0x1423b73c8: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4322;

    // 0x1423b74bb: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4608;

    // 0x1423b74d6: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t205;
    *(uint8_t*)0x7fff001fed96 = t206;
    *(uint8_t*)0x7fff001fed95 = t207;
    *(uint8_t*)0x7fff001fed94 = t208;
    *(uint8_t*)0x7fff001fed93 = t209;
    *(uint8_t*)0x7fff001fed92 = t210;
    *(uint8_t*)0x7fff001fed91 = t211;
    *(uint64_t*)0x7fff001fed90 = v4446;

    // 0x1423b750f: cmp r9, rcx
    *(bytes<0>*)<sym> = t212;

    // 0x1423b7523: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4728;

    // 0x1423b755c: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x8a;
    *(uint8_t*)0x7fff001fede6 = 0xe0;
    *(uint8_t*)0x7fff001fede5 = 0x28;
    *(uint8_t*)0x7fff001fede4 = 0x7f;
    *(uint8_t*)0x7fff001fede3 = 0xee;
    *(uint8_t*)0x7fff001fede2 = 0xa;
    *(uint8_t*)0x7fff001fede1 = 0xa1;
    *(uint64_t*)0x7fff001fede0 = v4396;

    // 0x1423b7566: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4625;

    // 0x1423b7663: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5119;

    // 0x1423b7667: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x6a;
    *(uint8_t*)0x7fff001fee06 = 0x7a;
    *(uint8_t*)0x7fff001fee05 = 0xe3;
    *(uint8_t*)0x7fff001fee04 = 0x4a;
    *(uint8_t*)0x7fff001fee03 = 0x8c;
    *(uint8_t*)0x7fff001fee02 = 0x44;
    *(uint8_t*)0x7fff001fee01 = 0xbb;
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x1423b7697: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5185;

    // 0x1423b76a5: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1423b76ad: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x4e;
    *(uint8_t*)0x7fff001fedae = 0x66;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0xb3;
    *(uint8_t*)0x7fff001fedab = 0xa5;
    *(uint8_t*)0x7fff001fedaa = 0x59;
    *(uint8_t*)0x7fff001feda9 = 0x26;
    *(uint64_t*)0x7fff001feda8 = v5227;

    // 0x1423b76c1: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t213;
    *(uint8_t*)0x7fff001fedb6 = t214;
    *(uint8_t*)0x7fff001fedb5 = t215;
    *(uint8_t*)0x7fff001fedb4 = t216;
    *(uint8_t*)0x7fff001fedb3 = t217;
    *(uint8_t*)0x7fff001fedb2 = t218;
    *(uint8_t*)0x7fff001fedb1 = t219;
    *(uint64_t*)0x7fff001fedb0 = v5242;

    // 0x1423b76cd: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t220;
    *(uint8_t*)0x7fff001feda6 = t221;
    *(uint8_t*)0x7fff001feda5 = t222;
    *(uint8_t*)0x7fff001feda4 = t223;
    *(uint8_t*)0x7fff001feda3 = t224;
    *(uint8_t*)0x7fff001feda2 = t225;
    *(uint8_t*)0x7fff001feda1 = t226;
    *(uint64_t*)0x7fff001feda0 = v5255;

    // 0x1423b76dc: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t227;
    *(uint8_t*)0x7fff001fee0e = t228;
    *(uint8_t*)0x7fff001fee0d = t229;
    *(uint8_t*)0x7fff001fee0c = t230;
    *(uint8_t*)0x7fff001fee0b = t231;
    *(uint8_t*)0x7fff001fee0a = t232;
    *(uint8_t*)0x7fff001fee09 = t233;
    *(uint64_t*)0x7fff001fee08 = v5268;

    // 0x1423b76e8: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t234;
    *(uint8_t*)0x7fff001fed9e = t235;
    *(uint8_t*)0x7fff001fed9d = t236;
    *(uint8_t*)0x7fff001fed9c = t237;
    *(uint8_t*)0x7fff001fed9b = t238;
    *(uint8_t*)0x7fff001fed9a = t239;
    *(uint8_t*)0x7fff001fed99 = t240;
    *(uint64_t*)0x7fff001fed98 = v5281;

    // 0x1423b7701: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5298;

    // 0x1423b7717: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5315;

    // 0x1423b7753: mov qword ptr [r12 + rcx], r15
    *(uint8_t*)0x7fff001ff00f = 0xc8;
    *(uint8_t*)0x7fff001ff00e = 0xe7;
    *(uint8_t*)0x7fff001ff00d = 0x6a;
    *(uint8_t*)0x7fff001ff00c = 0x46;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xf9;
    *(uint8_t*)0x7fff001ff009 = 0xbe;
    *(uint64_t*)0x7fff001ff008 = v5372;

    // 0x1423b779a: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5385;

    // 0x1423b77a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x4d;
    *(uint8_t*)0x7fff001fee1e = 0x75;
    *(uint8_t*)0x7fff001fee1d = 0x4a;
    *(uint8_t*)0x7fff001fee1c = 0x82;
    *(uint8_t*)0x7fff001fee1b = 0xa8;
    *(uint8_t*)0x7fff001fee1a = 0x79;
    *(uint8_t*)0x7fff001fee19 = 0xfa;
    *(uint64_t*)0x7fff001fee18 = v5495;

    // 0x1423b7810: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = 0x4d;
    *(uint8_t*)0x7fff001fee46 = 0x75;
    *(uint8_t*)0x7fff001fee45 = 0x4a;
    *(uint8_t*)0x7fff001fee44 = 0x82;
    *(uint8_t*)0x7fff001fee43 = 0xa8;
    *(uint8_t*)0x7fff001fee42 = 0x79;
    *(uint8_t*)0x7fff001fee41 = 0xfa;
    *(uint64_t*)0x7fff001fee40 = v5503;

    // 0x1423b7814: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
    *(uint64_t*)0x7fff001fee48 = v5663;

    // 0x1423b7848: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
    *(uint64_t*)0x7fff001fee70 = v5739;

    // 0x1423b7876: cmp r15, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423b7883: cmp r15, rdx
    *(bytes<0>*)<sym> = v5784;

    // 0x1423b78a1: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t255;
    *(uint8_t*)0x7fff001fef2e = t256;
    *(uint8_t*)0x7fff001fef2d = t257;
    *(uint8_t*)0x7fff001fef2c = t258;
    *(uint8_t*)0x7fff001fef2b = t259;
    *(uint8_t*)0x7fff001fef2a = t260;
    *(uint8_t*)0x7fff001fef29 = t261;
    *(uint64_t*)0x7fff001fef28 = v5875;

    // 0x1423b78d5: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0xc8;
    *(uint8_t*)0x7fff001fef36 = 0xe7;
    *(uint8_t*)0x7fff001fef35 = 0x6a;
    *(uint8_t*)0x7fff001fef34 = 0x46;
    *(uint8_t*)0x7fff001fef33 = 0x38;
    *(uint8_t*)0x7fff001fef32 = 0xf9;
    *(uint8_t*)0x7fff001fef31 = 0xbe;
    *(uint64_t*)0x7fff001fef30 = v5942;

    // 0x1423b78eb: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t262;
    *(uint8_t*)0x7fff001fef3e = t263;
    *(uint8_t*)0x7fff001fef3d = t264;
    *(uint8_t*)0x7fff001fef3c = t265;
    *(uint8_t*)0x7fff001fef3b = t266;
    *(uint8_t*)0x7fff001fef3a = t267;
    *(uint8_t*)0x7fff001fef39 = t268;
    *(uint64_t*)0x7fff001fef38 = v5967;

    // 0x1423b792c: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t269;
    *(uint8_t*)0x7fff001fef46 = t270;
    *(uint8_t*)0x7fff001fef45 = t271;
    *(uint8_t*)0x7fff001fef44 = t272;
    *(uint8_t*)0x7fff001fef43 = t273;
    *(uint8_t*)0x7fff001fef42 = t274;
    *(uint8_t*)0x7fff001fef41 = t275;
    *(uint64_t*)0x7fff001fef40 = v6029;

    // 0x1423b7951: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t276;
    *(uint8_t*)0x7fff001fef96 = t277;
    *(uint8_t*)0x7fff001fef95 = t278;
    *(uint8_t*)0x7fff001fef94 = t279;
    *(uint8_t*)0x7fff001fef93 = t280;
    *(uint8_t*)0x7fff001fef92 = t281;
    *(uint8_t*)0x7fff001fef91 = t282;
    *(uint64_t*)0x7fff001fef90 = v6062;

    // 0x1423b7975: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t283;
    *(uint8_t*)0x7fff001fef9e = t284;
    *(uint8_t*)0x7fff001fef9d = t285;
    *(uint8_t*)0x7fff001fef9c = t286;
    *(uint8_t*)0x7fff001fef9b = t287;
    *(uint8_t*)0x7fff001fef9a = t288;
    *(uint8_t*)0x7fff001fef99 = t289;
    *(uint64_t*)0x7fff001fef98 = v6093;

    // 0x1423b7992: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t290;
    *(uint8_t*)0x7fff001fefb6 = t291;
    *(uint8_t*)0x7fff001fefb5 = t292;
    *(uint8_t*)0x7fff001fefb4 = t293;
    *(uint8_t*)0x7fff001fefb3 = t294;
    *(uint8_t*)0x7fff001fefb2 = t295;
    *(uint8_t*)0x7fff001fefb1 = t296;
    *(uint64_t*)0x7fff001fefb0 = v6128;

    // 0x1423b79fb: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x16;
    *(uint8_t*)0x7fff001fefde = 0xd2;
    *(uint8_t*)0x7fff001fefdd = 0x6;
    *(uint8_t*)0x7fff001fefdc = 0xdf;
    *(uint8_t*)0x7fff001fefdb = 0xda;
    *(uint8_t*)0x7fff001fefda = 0x47;
    *(uint8_t*)0x7fff001fefd9 = 0xb0;
    *(uint64_t*)0x7fff001fefd8 = v6237;

    // 0x1423b7a0d: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x45;
    *(uint8_t*)0x7fff001fefe6 = 0xea;
    *(uint8_t*)0x7fff001fefe5 = 0xaf;
    *(uint8_t*)0x7fff001fefe4 = 0x81;
    *(uint8_t*)0x7fff001fefe3 = 0xc5;
    *(uint8_t*)0x7fff001fefe2 = 0x9c;
    *(uint8_t*)0x7fff001fefe1 = 0x4c;
    *(uint64_t*)0x7fff001fefe0 = v6256;

    // 0x1423b7a1f: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xe7;
    *(uint8_t*)0x7fff001fefee = 0x42;
    *(uint8_t*)0x7fff001fefed = 0xe8;
    *(uint8_t*)0x7fff001fefec = 0x21;
    *(uint8_t*)0x7fff001fefeb = 0x3e;
    *(uint8_t*)0x7fff001fefea = 0xdc;
    *(uint8_t*)0x7fff001fefe9 = 0xdc;
    *(uint64_t*)0x7fff001fefe8 = v6269;

    // 0x1423b7a3b: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xe1;
    *(uint8_t*)0x7fff001feff6 = 0xd;
    *(uint8_t*)0x7fff001feff5 = 0xf4;
    *(uint8_t*)0x7fff001feff4 = 0x7c;
    *(uint8_t*)0x7fff001feff3 = 0xfc;
    *(uint8_t*)0x7fff001feff2 = 0x39;
    *(uint8_t*)0x7fff001feff1 = 0x59;
    *(uint64_t*)0x7fff001feff0 = v6292;

    // 0x14040999e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x1404099a3;

    // 0x1404099ab: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x99;
    *(uint64_t*)0x7fff001feff8 = 0x1404099af;

    // 0xc8e76a4638fa06b5: add byte ptr [rax], al
    *(uint8_t*)0xc8e76a4638f9bef5 = 0x55;
```
