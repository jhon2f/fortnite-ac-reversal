# Devirtualized pseudocode — chain driver_1404248ad

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404248ad` |
| seed | `0x19f505334b374074` |
| insns_emulated | `4000` |
| expected_insns | `854` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x13d7551e38d25a62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 814 |
| raw mem_writes | 7139 |
| stmts after lifting | 7953 |
| constant-only writes before fold | 7321 |
| constant-only writes after fold  | 7321 |
| byte-stores coalesced | 91 |
| stmts killed by DCE | 6708 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x13d7551e38d2424a
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x13d7551e38d25a64
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v4371 ^ v4369)
    t3 = (v4373 * v4369)
    t4 = (v4384 >> 0x3c)
    t5 = (v4393 >> 0x20)
    t6 = (v4395 >> (zext<64>(extract<7:0>(v4386)) & 0x3f))
    t7 = (v4402 ^ v4380)
    t8 = (v4429 * v4369)
    t9 = (v4442 ^ v4440)
   t10 = (v4444 * v4440)
   t11 = (v4455 >> 0x3c)
   t12 = (v4464 >> 0x20)
   t13 = (v4466 >> (zext<64>(extract<7:0>(v4457)) & 0x3f))
   t14 = (v4473 ^ v4451)
   t15 = (v4480 * v4440)
   t16 = (v4487 ^ v4436)
   t17 = (v4498 ^ v4491)
   t18 = (v4509 ^ v4507)
   t19 = (v4511 * v4507)
   t20 = (v4522 >> 0x3c)
   t21 = (v4531 >> 0x20)
   t22 = (v4533 >> (zext<64>(extract<7:0>(v4524)) & 0x3f))
   t23 = (v4540 ^ v4518)
   t24 = (v4547 * v4507)
   t25 = (v4554 ^ v4436)
   t26 = (v4565 ^ v4558)
   t27 = (v4567 | v4500)
   t28 = concat(extract<63:8>(v4618), ((v4623 == 1) ? 0x1 : 0x0))
   t29 = concat(extract<63:8>(v4618), 0x0)
   t30 = (v4636 ^ v4634)
   t31 = (v4638 * v4634)
   t32 = (v4649 >> 0x3c)
   t33 = (v4658 >> 0x20)
   t34 = (v4660 >> (zext<64>(extract<7:0>(v4651)) & 0x3f))
   t35 = (v4667 ^ v4645)
   t36 = (v4674 * v4634)
   t37 = (v4681 ^ v4436)
   t38 = concat(0x0, ((v4700 == 1) ? 0x1 : 0x0))
   t39 = (v4313 ^ v4717)
   t40 = (v4719 * v4717)
   t41 = (v4730 >> 0x3c)
   t42 = (v4739 >> 0x20)
   t43 = (v4741 >> (zext<64>(extract<7:0>(v4732)) & 0x3f))
   t44 = (v4748 ^ v4726)
   t45 = (v4755 * v4717)
   t46 = (v4762 ^ v4436)
   t47 = (v4802 + v4794)
   t48 = (v4831 ^ v4829)
   t49 = (v4833 * v4829)
   t50 = (v4844 >> 0x3c)
   t51 = (v4853 >> 0x20)
   t52 = (v4855 >> (zext<64>(extract<7:0>(v4846)) & 0x3f))
   t53 = (v4862 ^ v4840)
   t54 = (v4877 * v4829)
   t55 = (v4890 ^ v4888)
   t56 = (v4892 * v4888)
   t57 = (v4903 >> 0x3c)
   t58 = (v4912 >> 0x20)
   t59 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t60 = (v4921 ^ v4899)
   t61 = (v4928 * v4888)
   t62 = (v4884 ^ v4935)
   t63 = (v4946 ^ v4939)
   t64 = (v4957 ^ v4955)
   t65 = (v4959 * v4955)
   t66 = (v4970 >> 0x3c)
   t67 = (v4979 >> 0x20)
   t68 = (v4981 >> (zext<64>(extract<7:0>(v4972)) & 0x3f))
   t69 = (v4988 ^ v4966)
   t70 = (v4995 * v4955)
   t71 = (v5002 ^ v4935)
   t72 = (v5015 ^ v5013)
   t73 = (v5017 * v5013)
   t74 = (v5028 >> 0x3c)
   t75 = (v5037 >> 0x20)
   t76 = (v5039 >> (zext<64>(extract<7:0>(v5030)) & 0x3f))
   t77 = (v5053 ^ v5006)
   t78 = (v5055 | v4948)
   t79 = (v5046 ^ v5024)
   t80 = (v5069 * v5013)
   t81 = (v5076 ^ v4935)
   t82 = (v5087 ^ v5080)
   t83 = (v5089 | v5062)
   t84 = concat(0x0, ((v5148 == 1) ? 0x1 : 0x0))
   t85 = (v5156 ^ v5154)
   t86 = (v5158 * v5154)
   t87 = (v5169 >> 0x3c)
   t88 = (v5178 >> 0x20)
   t89 = (v5180 >> (zext<64>(extract<7:0>(v5171)) & 0x3f))
   t90 = (v5187 ^ v5165)
   t91 = (v5212 * v5154)
   t92 = (v5219 ^ v4935)
   t93 = (v5259 + v5251)
   t94 = (v5296 ^ v5294)
   t95 = (v5298 * v5294)
   t96 = (v5309 >> 0x3c)
   t97 = (v5318 >> 0x20)
   t98 = (v5320 >> (zext<64>(extract<7:0>(v5311)) & 0x3f))
   t99 = (v5327 ^ v5305)
  t100 = (v5343 ^ v5341)
  t101 = (v5345 * v5341)
  t102 = (v5356 >> 0x3c)
  t103 = (v5365 >> 0x20)
  t104 = (v5367 >> (zext<64>(extract<7:0>(v5358)) & 0x3f))
  t105 = (v5334 * v5294)
  t106 = (v5374 ^ v5352)
  t107 = (v5385 * v5341)
  t108 = (v5381 ^ v5392)
  t109 = (v5405 ^ v5403)
  t110 = (v5407 * v5403)
  t111 = (v5418 >> 0x3c)
  t112 = (v5427 >> 0x20)
  t113 = (v5429 >> (zext<64>(extract<7:0>(v5420)) & 0x3f))
  t114 = (v5443 ^ v5396)
  t115 = (v5436 ^ v5414)
  t116 = (v5452 * v5403)
  t117 = (v5459 ^ v5392)
  t118 = (v5470 ^ v5463)
  t119 = (v5472 | v5445)
  t120 = (v5488 ^ v5486)
  t121 = (v5490 * v5486)
  t122 = (v5501 >> 0x3c)
  t123 = (v5510 >> 0x20)
  t124 = (v5512 >> (zext<64>(extract<7:0>(v5503)) & 0x3f))
  t125 = (v5519 ^ v5497)
  t126 = (v5526 * v5486)
  t127 = (v5533 ^ v5392)
  t128 = (v5544 ^ v5537)
  t129 = (v5546 | v5479)
  t130 = concat(0x0, ((v5611 == 1) ? 0x1 : 0x0))
  t131 = (v4298 ^ v5615)
  t132 = (v5617 * v5615)
  t133 = (v5628 >> 0x3c)
  t134 = (v5637 >> 0x20)
  t135 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
  t136 = (v5646 ^ v5624)
  t137 = (v5679 * v5615)
  t138 = (v5686 ^ v5392)
  t139 = (v5740 + v5732)
  t140 = (v6297 - v6299)
  t141 = (v6331 - v6329)
  t142 = (v6341 + v6333)
  t143 = (v6500 * v6502)
  t144 = (v6502 - v6321)
  t145 = (v6504 - v6321)
  t146 = (v6591 - v6357)
  t147 = (v6609 + v6601)
  t148 = (v6894 - v6357)
  t149 = (v6934 + v6926)
  t150 = extract<63:56>(v2048)
  t151 = extract<55:48>(v2048)
  t152 = extract<47:40>(v2048)
  t153 = extract<39:32>(v2048)
  t154 = extract<31:24>(v2048)
  t155 = extract<23:16>(v2048)
  t156 = extract<15:8>(v2048)
  t157 = extract<63:56>(v2050)
  t158 = extract<55:48>(v2050)
  t159 = extract<47:40>(v2050)
  t160 = extract<39:32>(v2050)
  t161 = extract<31:24>(v2050)
  t162 = extract<23:16>(v2050)
  t163 = extract<15:8>(v2050)
  t164 = extract<63:56>(v2054)
  t165 = extract<55:48>(v2054)
  t166 = extract<47:40>(v2054)
  t167 = extract<39:32>(v2054)
  t168 = extract<31:24>(v2054)
  t169 = extract<23:16>(v2054)
  t170 = extract<15:8>(v2054)
  t171 = extract<63:56>(v2058)
  t172 = extract<55:48>(v2058)
  t173 = extract<47:40>(v2058)
  t174 = extract<39:32>(v2058)
  t175 = extract<31:24>(v2058)
  t176 = extract<23:16>(v2058)
  t177 = extract<15:8>(v2058)
  t178 = extract<63:56>(v2056)
  t179 = extract<55:48>(v2056)
  t180 = extract<47:40>(v2056)
  t181 = extract<39:32>(v2056)
  t182 = extract<31:24>(v2056)
  t183 = extract<23:16>(v2056)
  t184 = extract<15:8>(v2056)
  t185 = extract<63:56>(v2051)
  t186 = extract<55:48>(v2051)
  t187 = extract<47:40>(v2051)
  t188 = extract<39:32>(v2051)
  t189 = extract<31:24>(v2051)
  t190 = extract<23:16>(v2051)
  t191 = extract<15:8>(v2051)
  t192 = extract<63:56>(v2053)
  t193 = extract<55:48>(v2053)
  t194 = extract<47:40>(v2053)
  t195 = extract<39:32>(v2053)
  t196 = extract<31:24>(v2053)
  t197 = extract<23:16>(v2053)
  t198 = extract<15:8>(v2053)
  t199 = extract<63:56>(v2055)
  t200 = extract<55:48>(v2055)
  t201 = extract<47:40>(v2055)
  t202 = extract<39:32>(v2055)
  t203 = extract<31:24>(v2055)
  t204 = extract<23:16>(v2055)
  t205 = extract<15:8>(v2055)
  t206 = extract<63:56>(v2057)
  t207 = extract<55:48>(v2057)
  t208 = extract<47:40>(v2057)
  t209 = extract<39:32>(v2057)
  t210 = extract<31:24>(v2057)
  t211 = extract<23:16>(v2057)
  t212 = extract<15:8>(v2057)
  t213 = extract<63:56>(v2403)
  t214 = extract<55:48>(v2403)
  t215 = extract<47:40>(v2403)
  t216 = extract<39:32>(v2403)
  t217 = extract<31:24>(v2403)
  t218 = extract<23:16>(v2403)
  t219 = extract<15:8>(v2403)
  t220 = extract<63:56>(v2059)
  t221 = extract<55:48>(v2059)
  t222 = extract<47:40>(v2059)
  t223 = extract<39:32>(v2059)
  t224 = extract<31:24>(v2059)
  t225 = extract<23:16>(v2059)
  t226 = extract<15:8>(v2059)
  t227 = extract<63:56>(v2049)
  t228 = extract<55:48>(v2049)
  t229 = extract<47:40>(v2049)
  t230 = extract<39:32>(v2049)
  t231 = extract<31:24>(v2049)
  t232 = extract<23:16>(v2049)
  t233 = extract<15:8>(v2049)
  t234 = extract<63:56>(v2933)
  t235 = extract<55:48>(v2933)
  t236 = extract<47:40>(v2933)
  t237 = extract<39:32>(v2933)
  t238 = extract<31:24>(v2933)
  t239 = extract<23:16>(v2933)
  t240 = extract<15:8>(v2933)
  t241 = extract<63:56>(v2994)
  t242 = extract<55:48>(v2994)
  t243 = extract<47:40>(v2994)
  t244 = extract<39:32>(v2994)
  t245 = extract<31:24>(v2994)
  t246 = extract<23:16>(v2994)
  t247 = extract<15:8>(v2994)
  t248 = extract<63:56>(v3015)
  t249 = extract<55:48>(v3015)
  t250 = extract<47:40>(v3015)
  t251 = extract<39:32>(v3015)
  t252 = extract<31:24>(v3015)
  t253 = extract<23:16>(v3015)
  t254 = extract<15:8>(v3015)
  t255 = extract<63:56>(v4285)
  t256 = extract<55:48>(v4285)
  t257 = extract<47:40>(v4285)
  t258 = extract<39:32>(v4285)
  t259 = extract<31:24>(v4285)
  t260 = extract<23:16>(v4285)
  t261 = extract<15:8>(v4285)
  t262 = extract<63:56>(v4300)
  t263 = extract<55:48>(v4300)
  t264 = extract<47:40>(v4300)
  t265 = extract<39:32>(v4300)
  t266 = extract<31:24>(v4300)
  t267 = extract<23:16>(v4300)
  t268 = extract<15:8>(v4300)
  t269 = extract<63:56>(v4315)
  t270 = extract<55:48>(v4315)
  t271 = extract<47:40>(v4315)
  t272 = extract<39:32>(v4315)
  t273 = extract<31:24>(v4315)
  t274 = extract<23:16>(v4315)
  t275 = extract<15:8>(v4315)
  t276 = (v4685 - v4692)
  t277 = extract<63:56>(v4766)
  t278 = extract<55:48>(v4766)
  t279 = extract<47:40>(v4766)
  t280 = extract<39:32>(v4766)
  t281 = extract<31:24>(v4766)
  t282 = extract<23:16>(v4766)
  t283 = extract<15:8>(v4766)
  t284 = extract<63:56>(v5223)
  t285 = extract<55:48>(v5223)
  t286 = extract<47:40>(v5223)
  t287 = extract<39:32>(v5223)
  t288 = extract<31:24>(v5223)
  t289 = extract<23:16>(v5223)
  t290 = extract<15:8>(v5223)
  t291 = extract<63:56>(v5690)
  t292 = extract<55:48>(v5690)
  t293 = extract<47:40>(v5690)
  t294 = extract<39:32>(v5690)
  t295 = extract<31:24>(v5690)
  t296 = extract<23:16>(v5690)
  t297 = extract<15:8>(v5690)
  t298 = extract<63:56>(v6550)
  t299 = extract<55:48>(v6550)
  t300 = extract<47:40>(v6550)
  t301 = extract<39:32>(v6550)
  t302 = extract<31:24>(v6550)
  t303 = extract<23:16>(v6550)
  t304 = extract<15:8>(v6550)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428b4767: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142796e82: mov rbp, rsp
    rbp = v2770;

    // 0x142796e8c: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x142796e94: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142796eb6: setb bl
    rbx = t1;

    // 0x142796ec8: mov rax, rdi
    rax = v2794;

    // 0x142796ed8: mov rdi, rsi
    rdi = v2840;

    // 0x142796eef: mov r10, rdx
    r10 = v2836;

    // 0x142796ef9: add r13, r8
    r13 = v2885;

    // 0x142796f1d: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x142796f22: add rdi, r9
    rdi = v2931;

    // 0x142796f39: mov rdi, rsi
    rdi = v2840;

    // 0x142796f4c: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142796f5b: add rdi, r9
    rdi = v2981;

    // 0x142796f65: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x142796f6d: add rdi, r9
    rdi = v3013;

    // 0x142796f8b: or bl, r9b
    rbx = t1;

    // 0x142796f95: imul rdi, r8
    rdi = v2973;

    // 0x142796fd8: sub rsi, r8
    rsi = v3155;

    // 0x142796feb: add rdx, r8
    rdx = v3181;

    // 0x142796ff2: add rdx, rdi
    rdx = v3189;

    // 0x142796ff9: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x142797006: mov r9, rdx
    r9 = v3220;

    // 0x14279700c: mov r11, rdx
    r11 = v3220;

    // 0x142797028: mov r12, r10
    r12 = v3260;

    // 0x142797036: add r12, r15
    r12 = v3284;

    // 0x142797040: mov rdi, r14
    rdi = v3296;

    // 0x142797047: add rdi, r12
    rdi = v3288;

    // 0x1427970b6: mov r14, rsi
    r14 = v3326;

    // 0x14279718c: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x142797190: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1427971bb: mov rdi, rcx
    rdi = v3898;

    // 0x1427971be: mov r8, rcx
    r8 = v3898;

    // 0x1427971c8: mov rcx, rdi
    rcx = v3913;

    // 0x1427971cf: mov r9, rdi
    r9 = v3913;

    // 0x1427971d6: shr r9, cl
    r9 = v3928;

    // 0x1427971ed: mov r14, r9
    r14 = v3959;

    // 0x1427971fa: mov rdi, r8
    rdi = v3904;

    // 0x142797204: mov rcx, rdi
    rcx = v3976;

    // 0x14279720b: mov r9, rdi
    r9 = v3976;

    // 0x14279721f: mov r11, r8
    r11 = v3904;

    // 0x142797229: mov rcx, r8
    rcx = v4016;

    // 0x142797230: mov r10, r8
    r10 = v4016;

    // 0x142797262: mov rsi, r11
    rsi = v4007;

    // 0x142797265: mov r10, r11
    r10 = v4007;

    // 0x142797276: mov rcx, rsi
    rcx = v4107;

    // 0x14279727d: mov r8, rsi
    r8 = v4107;

    // 0x14279729e: mov r15, qword ptr [rbp - 8]
    r15 = v2836;

    // 0x1427972a6: add rbx, rdx
    rbx = v3840;

    // 0x1427972dd: mov rcx, r10
    rcx = v4241;

    // 0x1427972e4: mov r11, r10
    r11 = v4241;

    // 0x1427972ee: mov rcx, r12
    rcx = v3856;

    // 0x1427972f1: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1427972f9: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x142797305: mov r12, qword ptr [r12 + 0x50]
    r12 = v2054;

    // 0x14279730a: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x142797315: mov r8, qword ptr [rcx + 0x120]
    r8 = v2057;

    // 0x14279731c: mov rcx, qword ptr [rcx + 0x158]
    rcx = v2059;

    // 0x14279734d: mov r10, rcx
    r10 = v4365;

    // 0x14279735a: mov r9, r8
    r9 = v4313;

    // 0x14279735d: xor r9, rax
    r9 = t2;

    // 0x142797360: imul r9, rax
    r9 = t3;

    // 0x142797364: mov rcx, r9
    rcx = v4380;

    // 0x142797367: shr rcx, 0x3c
    rcx = t4;

    // 0x14279736b: mov rdx, r9
    rdx = v4380;

    // 0x14279736e: shr rdx, 0x20
    rdx = t5;

    // 0x142797372: shr rdx, cl
    rdx = t6;

    // 0x142797378: mov rbx, r10
    rbx = v4409;

    // 0x14279737f: xor rdx, r9
    rdx = t7;

    // 0x142797382: imul rdx, rax
    rdx = t8;

    // 0x142797390: mov r9, r8
    r9 = v4313;

    // 0x142797393: xor r9, rax
    r9 = t9;

    // 0x142797396: imul r9, rax
    r9 = t10;

    // 0x14279739a: mov rcx, r9
    rcx = v4451;

    // 0x14279739d: shr rcx, 0x3c
    rcx = t11;

    // 0x1427973a1: mov r11, r9
    r11 = v4451;

    // 0x1427973a4: shr r11, 0x20
    r11 = t12;

    // 0x1427973a8: shr r11, cl
    r11 = t13;

    // 0x1427973ab: xor r11, r9
    r11 = t14;

    // 0x1427973ae: imul r11, rax
    r11 = t15;

    // 0x1427973b2: xor r11, rdx
    r11 = t16;

    // 0x1427973bf: xor r10, r11
    r10 = t17;

    // 0x1427973cc: mov r9, r8
    r9 = v4313;

    // 0x1427973cf: xor r9, rax
    r9 = t18;

    // 0x1427973d2: imul r9, rax
    r9 = t19;

    // 0x1427973d6: mov rcx, r9
    rcx = v4518;

    // 0x1427973d9: shr rcx, 0x3c
    rcx = t20;

    // 0x1427973dd: mov r11, r9
    r11 = v4518;

    // 0x1427973e0: shr r11, 0x20
    r11 = t21;

    // 0x1427973e4: shr r11, cl
    r11 = t22;

    // 0x1427973e7: xor r11, r9
    r11 = t23;

    // 0x1427973ea: imul r11, rax
    r11 = t24;

    // 0x1427973ee: xor r11, rdx
    r11 = t25;

    // 0x1427973fb: xor rax, r11
    rax = t26;

    // 0x142797402: mov r11, r15
    r11 = v4163;

    // 0x142797408: mov r15, qword ptr [rbp - 0x38]
    r15 = v2834;

    // 0x142797419: sub r9, rsi
    r9 = v4591;

    // 0x142797427: or rax, r10
    rax = t27;

    // 0x14279742a: sete al
    rax = t28;

    // 0x14279742d: and al, r11b
    rax = t29;

    // 0x14279743a: mov r11, r8
    r11 = v4313;

    // 0x14279743d: xor r11, r10
    r11 = t30;

    // 0x142797440: imul r11, r10
    r11 = t31;

    // 0x142797444: mov rcx, r11
    rcx = v4645;

    // 0x142797447: shr rcx, 0x3c
    rcx = t32;

    // 0x14279744b: mov rbx, r11
    rbx = v4645;

    // 0x14279744e: shr rbx, 0x20
    rbx = t33;

    // 0x142797452: shr rbx, cl
    rbx = t34;

    // 0x142797455: xor rbx, r11
    rbx = t35;

    // 0x142797458: imul rbx, r10
    rbx = t36;

    // 0x14279745c: xor rbx, rdx
    rbx = t37;

    // 0x142797471: sete cl
    rcx = t38;

    // 0x142797479: mov r10, rcx
    r10 = v4708;

    // 0x142797486: xor r8, rax
    r8 = t39;

    // 0x142797489: imul r8, rax
    r8 = t40;

    // 0x14279748d: mov rcx, r8
    rcx = v4726;

    // 0x142797490: shr rcx, 0x3c
    rcx = t41;

    // 0x142797494: mov r11, r8
    r11 = v4726;

    // 0x142797497: shr r11, 0x20
    r11 = t42;

    // 0x14279749b: shr r11, cl
    r11 = t43;

    // 0x14279749e: xor r11, r8
    r11 = t44;

    // 0x1427974a1: imul r11, rax
    r11 = t45;

    // 0x1427974a5: xor r11, rdx
    r11 = t46;

    // 0x1427974af: add r9, rsi
    r9 = v4574;

    // 0x1427974b2: mov rax, r11
    rax = v4766;

    // 0x1427974b5: sub rax, r9
    rax = v4792;

    // 0x1427974c2: add r14, rax
    r14 = t47;

    // 0x1427974c9: mov r13, r10
    r13 = v4715;

    // 0x1427974da: mov rsi, r12
    rsi = v4298;

    // 0x1427974dd: xor rsi, rax
    rsi = t48;

    // 0x1427974e0: imul rsi, rax
    rsi = t49;

    // 0x1427974e4: mov rcx, rsi
    rcx = v4840;

    // 0x1427974e7: shr rcx, 0x3c
    rcx = t50;

    // 0x1427974eb: mov r8, rsi
    r8 = v4840;

    // 0x1427974ee: shr r8, 0x20
    r8 = t51;

    // 0x1427974f2: shr r8, cl
    r8 = t52;

    // 0x1427974f5: add r14, r9
    r14 = v4784;

    // 0x1427974f8: xor r8, rsi
    r8 = t53;

    // 0x1427974fb: imul r8, rax
    r8 = t54;

    // 0x142797509: mov r9, r12
    r9 = v4298;

    // 0x14279750c: xor r9, rsi
    r9 = t55;

    // 0x14279750f: imul r9, rsi
    r9 = t56;

    // 0x142797513: mov rcx, r9
    rcx = v4899;

    // 0x142797516: shr rcx, 0x3c
    rcx = t57;

    // 0x14279751a: mov rax, r9
    rax = v4899;

    // 0x14279751d: shr rax, 0x20
    rax = t58;

    // 0x142797521: shr rax, cl
    rax = t59;

    // 0x142797524: xor rax, r9
    rax = t60;

    // 0x142797527: imul rax, rsi
    rax = t61;

    // 0x14279752b: xor r8, rax
    r8 = t62;

    // 0x142797538: xor rsi, r8
    rsi = t63;

    // 0x142797545: mov r10, r12
    r10 = v4298;

    // 0x142797548: xor r10, r9
    r10 = t64;

    // 0x14279754b: imul r10, r9
    r10 = t65;

    // 0x14279754f: mov rcx, r10
    rcx = v4966;

    // 0x142797552: shr rcx, 0x3c
    rcx = t66;

    // 0x142797556: mov r8, r10
    r8 = v4966;

    // 0x142797559: shr r8, 0x20
    r8 = t67;

    // 0x14279755d: shr r8, cl
    r8 = t68;

    // 0x142797560: xor r8, r10
    r8 = t69;

    // 0x142797563: imul r8, r9
    r8 = t70;

    // 0x142797567: xor r8, rax
    r8 = t71;

    // 0x142797574: mov r10, r12
    r10 = v4298;

    // 0x142797577: xor r10, r9
    r10 = t72;

    // 0x14279757a: imul r10, r9
    r10 = t73;

    // 0x14279757e: mov rcx, r10
    rcx = v5024;

    // 0x142797581: shr rcx, 0x3c
    rcx = t74;

    // 0x142797585: mov r11, r10
    r11 = v5024;

    // 0x142797588: shr r11, 0x20
    r11 = t75;

    // 0x14279758c: shr r11, cl
    r11 = t76;

    // 0x142797599: xor rcx, r8
    rcx = t77;

    // 0x14279759c: or rcx, rsi
    rcx = t78;

    // 0x14279759f: xor r11, r10
    r11 = t79;

    // 0x1427975a2: imul r11, r9
    r11 = t80;

    // 0x1427975a6: xor r11, rax
    r11 = t81;

    // 0x1427975b3: xor r8, r11
    r8 = t82;

    // 0x1427975b6: mov r10, r15
    r10 = v4582;

    // 0x1427975bc: mov r11, qword ptr [rbp - 0x18]
    r11 = v3051;

    // 0x1427975cd: sub rsi, r14
    rsi = v5109;

    // 0x1427975df: or r8, rcx
    r8 = t83;

    // 0x1427975e2: sete r9b
    r9 = t84;

    // 0x1427975e6: mov rbx, r9
    rbx = v5150;

    // 0x1427975f3: mov r9, r12
    r9 = v4298;

    // 0x1427975f6: xor r9, r8
    r9 = t85;

    // 0x1427975f9: imul r9, r8
    r9 = t86;

    // 0x1427975fd: mov rcx, r9
    rcx = v5165;

    // 0x142797600: shr rcx, 0x3c
    rcx = t87;

    // 0x142797604: mov r15, r9
    r15 = v5165;

    // 0x142797607: shr r15, 0x20
    r15 = t88;

    // 0x14279760b: shr r15, cl
    r15 = t89;

    // 0x142797615: xor r15, r9
    r15 = t90;

    // 0x142797618: imul r15, r8
    r15 = t91;

    // 0x14279761c: xor r15, rax
    r15 = t92;

    // 0x142797626: mov rcx, r15
    rcx = v5223;

    // 0x142797629: sub rcx, r14
    rcx = v5241;

    // 0x14279762c: sub rcx, rsi
    rcx = v5243;

    // 0x142797639: add rdx, rcx
    rdx = t93;

    // 0x14279764f: mov rbx, r10
    rbx = v5096;

    // 0x14279765f: mov r10, r12
    r10 = v4298;

    // 0x142797662: xor r10, r9
    r10 = t94;

    // 0x142797665: imul r10, r9
    r10 = t95;

    // 0x142797669: mov rcx, r10
    rcx = v5305;

    // 0x14279766c: shr rcx, 0x3c
    rcx = t96;

    // 0x142797670: mov r8, r10
    r8 = v5305;

    // 0x142797673: shr r8, 0x20
    r8 = t97;

    // 0x142797677: shr r8, cl
    r8 = t98;

    // 0x14279767a: xor r8, r10
    r8 = t99;

    // 0x142797687: mov r11, r12
    r11 = v4298;

    // 0x14279768a: xor r11, r10
    r11 = t100;

    // 0x14279768d: imul r11, r10
    r11 = t101;

    // 0x142797691: mov rcx, r11
    rcx = v5352;

    // 0x142797694: shr rcx, 0x3c
    rcx = t102;

    // 0x142797698: mov r15, r11
    r15 = v5352;

    // 0x14279769b: shr r15, 0x20
    r15 = t103;

    // 0x14279769f: shr r15, cl
    r15 = t104;

    // 0x1427976a2: imul r8, r9
    r8 = t105;

    // 0x1427976a6: xor r15, r11
    r15 = t106;

    // 0x1427976a9: imul r15, r10
    r15 = t107;

    // 0x1427976ad: xor r8, r15
    r8 = t108;

    // 0x1427976ba: mov r10, r12
    r10 = v4298;

    // 0x1427976bd: xor r10, r9
    r10 = t109;

    // 0x1427976c0: imul r10, r9
    r10 = t110;

    // 0x1427976c4: mov rcx, r10
    rcx = v5414;

    // 0x1427976c7: shr rcx, 0x3c
    rcx = t111;

    // 0x1427976cb: mov r11, r10
    r11 = v5414;

    // 0x1427976ce: shr r11, 0x20
    r11 = t112;

    // 0x1427976d2: shr r11, cl
    r11 = t113;

    // 0x1427976df: xor rcx, r8
    rcx = t114;

    // 0x1427976e2: xor r11, r10
    r11 = t115;

    // 0x1427976e5: imul r11, r9
    r11 = t116;

    // 0x1427976e9: xor r11, r15
    r11 = t117;

    // 0x1427976f6: xor r8, r11
    r8 = t118;

    // 0x1427976f9: or r8, rcx
    r8 = t119;

    // 0x142797706: mov r10, r12
    r10 = v4298;

    // 0x142797709: xor r10, r9
    r10 = t120;

    // 0x14279770c: imul r10, r9
    r10 = t121;

    // 0x142797710: mov rcx, r10
    rcx = v5497;

    // 0x142797713: shr rcx, 0x3c
    rcx = t122;

    // 0x142797717: mov r11, r10
    r11 = v5497;

    // 0x14279771a: shr r11, 0x20
    r11 = t123;

    // 0x14279771e: shr r11, cl
    r11 = t124;

    // 0x142797721: xor r11, r10
    r11 = t125;

    // 0x142797724: imul r11, r9
    r11 = t126;

    // 0x142797728: xor r11, r15
    r11 = t127;

    // 0x142797735: xor rcx, r11
    rcx = t128;

    // 0x142797742: add rbx, r14
    rbx = v4869;

    // 0x14279774f: sub r9, rbx
    r9 = v5572;

    // 0x142797761: or rcx, r8
    rcx = t129;

    // 0x142797764: sete r10b
    r10 = t130;

    // 0x142797772: xor r12, r11
    r12 = t131;

    // 0x142797775: imul r12, r11
    r12 = t132;

    // 0x142797779: mov rcx, r12
    rcx = v5624;

    // 0x14279777c: shr rcx, 0x3c
    rcx = t133;

    // 0x142797780: mov rdi, r12
    rdi = v5624;

    // 0x142797783: shr rdi, 0x20
    rdi = t134;

    // 0x142797787: shr rdi, cl
    rdi = t135;

    // 0x142797794: mov r8, qword ptr [rbp - 0x10]
    r8 = v3085;

    // 0x14279779f: mov r10, rax
    r10 = v5659;

    // 0x1427977a6: xor rdi, r12
    rdi = t136;

    // 0x1427977a9: imul rdi, r11
    rdi = t137;

    // 0x1427977ad: xor rdi, r15
    rdi = t138;

    // 0x1427977b4: sub rdi, r14
    rdi = v5690;

    // 0x1427977b7: sub rdi, rsi
    rdi = v5708;

    // 0x1427977ba: sub rdi, rdx
    rdi = v5716;

    // 0x1427977bd: sub rdi, r9
    rdi = v5724;

    // 0x1427977ca: add rax, rdi
    rax = t139;

    // 0x1427977cd: add rbx, qword ptr [rbp - 0x58]
    rbx = v4272;

    // 0x1427977d1: add rbx, r9
    rbx = v5750;

    // 0x1427977e5: add rcx, rax
    rcx = v5768;

    // 0x1427977ec: mov rax, r13
    rax = v4816;

    // 0x1427977ef: or rax, qword ptr [rbp - 0x40]
    rax = v4601;

    // 0x1427977f3: mov r12, rax
    r12 = v5801;

    // 0x142797828: mov rsi, r8
    rsi = v5657;

    // 0x142797835: mov rax, r8
    rax = v5657;

    // 0x142797866: mov rdi, r8
    rdi = v5657;

    // 0x142797873: mov r13, r8
    r13 = v5657;

    // 0x1427978e5: mov r14, qword ptr [rbp - 0x30]
    r14 = v3201;

    // 0x1427978e9: mov r15, qword ptr [rbp - 0x20]
    r15 = v4169;

    // 0x142797919: btr rsi, 0x3f
    rsi = v6156;

    // 0x14279791e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4300;

    // 0x142797922: sub rsi, rcx
    rsi = t140;

    // 0x142797925: add rsi, rax
    rsi = v6301;

    // 0x14279792c: add rsi, rcx
    rsi = v6299;

    // 0x14279792f: mov rax, qword ptr [rbp - 0x98]
    rax = v4188;

    // 0x142797936: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4766;

    // 0x14279793d: sub rcx, rax
    rcx = t141;

    // 0x14279794a: add rdi, rcx
    rdi = t142;

    // 0x14279794d: mov r15, qword ptr [rbp - 0x68]
    r15 = v4715;

    // 0x142797955: add rdi, rax
    rdi = v6329;

    // 0x142797965: mov r11, qword ptr [rbp - 0x78]
    r11 = v5119;

    // 0x14279796d: mov rdx, rax
    rdx = v6377;

    // 0x14279798d: add r8, r14
    r8 = v6400;

    // 0x142797990: mov rax, qword ptr [rbp - 0x40]
    rax = v4601;

    // 0x14279799c: sub r14, r8
    r14 = v6396;

    // 0x1427979a9: add r8, r14
    r8 = v6435;

    // 0x1427979b4: sub r14, r8
    r14 = v6427;

    // 0x1427979c1: add r10, r14
    r10 = v6468;

    // 0x1427979c8: or r11, qword ptr [rbp - 0x18]
    r11 = v5582;

    // 0x1427979cc: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5194;

    // 0x1427979d0: mov r8, rcx
    r8 = v6489;

    // 0x1427979d3: or r8, r11
    r8 = v6482;

    // 0x1427979e0: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4285;

    // 0x1427979e7: imul r9, rbx
    r9 = t143;

    // 0x1427979eb: sub rbx, rsi
    rbx = t144;

    // 0x1427979f2: sub r9, rsi
    r9 = t145;

    // 0x1427979f5: sub r9, rbx
    r9 = v6520;

    // 0x1427979f8: add rbx, rsi
    rbx = v6321;

    // 0x1427979fb: mov r13, qword ptr [rbp - 8]
    r13 = v5659;

    // 0x142797a03: add rbx, r9
    rbx = v6536;

    // 0x142797a06: mov r12, qword ptr [rbp - 0x50]
    r12 = v2673;

    // 0x142797a0a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5780;

    // 0x142797a17: or r11, rax
    r11 = v6410;

    // 0x142797a1a: mov rax, qword ptr [rbp - 0x88]
    rax = v5223;

    // 0x142797a21: sub rax, rdi
    rax = t146;

    // 0x142797a24: sub rax, rdx
    rax = v6593;

    // 0x142797a31: add r9, rax
    r9 = t147;

    // 0x142797a38: sub r14, r10
    r14 = v6460;

    // 0x142797a45: add rsi, r14
    rsi = v6631;

    // 0x142797a4c: or rcx, r15
    rcx = v6351;

    // 0x142797a4f: or r11, r13
    r11 = v6544;

    // 0x142797a52: mov rdx, r13
    rdx = v6544;

    // 0x142797a55: or rcx, r11
    rcx = v6652;

    // 0x142797a69: mov r15, qword ptr [rbp - 0xd8]
    r15 = v2933;

    // 0x142797a74: add r15, r11
    r15 = v6670;

    // 0x142797a84: add rcx, r11
    rcx = v6670;

    // 0x142797a9d: mov rax, qword ptr [rbp - 0xa8]
    rax = v3840;

    // 0x142797ab4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5801;

    // 0x142797abc: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3220;

    // 0x142797ac6: sub r13, r15
    r13 = v6763;

    // 0x142797ac9: or r8, rdx
    r8 = v6659;

    // 0x142797ad0: add r13, r15
    r13 = v6757;

    // 0x142797ad3: add r13, rax
    r13 = v6735;

    // 0x142797ade: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v2923;

    // 0x142797ae5: add rbx, qword ptr [rbp - 0xb0]
    rbx = v4007;

    // 0x142797af0: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3015;

    // 0x142797af7: sub r15, rbx
    r15 = v6831;

    // 0x142797afe: add rbx, r11
    rbx = v6670;

    // 0x142797b01: add rbx, r15
    rbx = v6841;

    // 0x142797b0c: mov rax, qword ptr [rbp - 0x20]
    rax = v6377;

    // 0x142797b1e: sub rbx, r8
    rbx = v6876;

    // 0x142797b24: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5690;

    // 0x142797b28: sub rcx, rdi
    rcx = t148;

    // 0x142797b2b: sub rcx, rax
    rcx = v6896;

    // 0x142797b2e: sub rcx, r9
    rcx = v6904;

    // 0x142797b31: mov rax, qword ptr [rbp - 0x18]
    rax = v5582;

    // 0x142797b39: sub rcx, rbx
    rcx = v6912;

    // 0x142797b46: add rdx, rcx
    rdx = t149;

    // 0x142797b4d: add rdi, r8
    rdi = v6944;

    // 0x142797b50: add rdi, rbx
    rdi = v6952;

    // 0x142797b60: mov rcx, qword ptr [rbp - 8]
    rcx = v5659;

    // 0x142797b68: add r8, rdx
    r8 = v6970;

    // 0x142797b82: sub r14, rsi
    r14 = v6623;

    // 0x142797b8f: add rdi, r14
    rdi = v7017;

    // 0x142797b96: sub r14, rdi
    r14 = v7009;

    // 0x142797ba3: add r8, r14
    r8 = v7039;

    // 0x142797baa: add rdx, qword ptr [rbp - 0xb8]
    rdx = v3858;

    // 0x142797bb1: add rdx, qword ptr [rbp - 0x30]
    rdx = v7053;

    // 0x142797bb5: add rdx, qword ptr [rbp - 0x28]
    rdx = v7061;

    // 0x142797bb9: add rdx, r10
    rdx = v7069;

    // 0x142797bbc: add rdx, rsi
    rdx = v7077;

    // 0x142797bbf: add rdx, rdi
    rdx = v7085;

    // 0x142797bc2: add rdx, r8
    rdx = v7093;

    // 0x142797bdd: pop rbp
    rbp = v2057;

    // 0x140428019: mov rsp, r12
    rsp = v6558;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6550;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6684;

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
    r9 = v6707;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6798;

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
    rdx = v6853;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140428029: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t150;
    *(uint8_t*)0x7fff001fee4e = t151;
    *(uint8_t*)0x7fff001fee4d = t152;
    *(uint8_t*)0x7fff001fee4c = t153;
    *(uint8_t*)0x7fff001fee4b = t154;
    *(uint8_t*)0x7fff001fee4a = t155;
    *(uint8_t*)0x7fff001fee49 = t156;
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
    *(uint8_t*)0x7fff001fee77 = t157;
    *(uint8_t*)0x7fff001fee76 = t158;
    *(uint8_t*)0x7fff001fee75 = t159;
    *(uint8_t*)0x7fff001fee74 = t160;
    *(uint8_t*)0x7fff001fee73 = t161;
    *(uint8_t*)0x7fff001fee72 = t162;
    *(uint8_t*)0x7fff001fee71 = t163;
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
    *(uint8_t*)0x7fff001fee97 = t164;
    *(uint8_t*)0x7fff001fee96 = t165;
    *(uint8_t*)0x7fff001fee95 = t166;
    *(uint8_t*)0x7fff001fee94 = t167;
    *(uint8_t*)0x7fff001fee93 = t168;
    *(uint8_t*)0x7fff001fee92 = t169;
    *(uint8_t*)0x7fff001fee91 = t170;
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
    *(uint8_t*)0x7fff001feecf = t171;
    *(uint8_t*)0x7fff001feece = t172;
    *(uint8_t*)0x7fff001feecd = t173;
    *(uint8_t*)0x7fff001feecc = t174;
    *(uint8_t*)0x7fff001feecb = t175;
    *(uint8_t*)0x7fff001feeca = t176;
    *(uint8_t*)0x7fff001feec9 = t177;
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
    *(uint8_t*)0x7fff001fee27 = t178;
    *(uint8_t*)0x7fff001fee26 = t179;
    *(uint8_t*)0x7fff001fee25 = t180;
    *(uint8_t*)0x7fff001fee24 = t181;
    *(uint8_t*)0x7fff001fee23 = t182;
    *(uint8_t*)0x7fff001fee22 = t183;
    *(uint8_t*)0x7fff001fee21 = t184;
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
    *(uint8_t*)0x7fff001fef2f = t185;
    *(uint8_t*)0x7fff001fef2e = t186;
    *(uint8_t*)0x7fff001fef2d = t187;
    *(uint8_t*)0x7fff001fef2c = t188;
    *(uint8_t*)0x7fff001fef2b = t189;
    *(uint8_t*)0x7fff001fef2a = t190;
    *(uint8_t*)0x7fff001fef29 = t191;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t192;
    *(uint8_t*)0x7fff001fef3e = t193;
    *(uint8_t*)0x7fff001fef3d = t194;
    *(uint8_t*)0x7fff001fef3c = t195;
    *(uint8_t*)0x7fff001fef3b = t196;
    *(uint8_t*)0x7fff001fef3a = t197;
    *(uint8_t*)0x7fff001fef39 = t198;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t199;
    *(uint8_t*)0x7fff001fef46 = t200;
    *(uint8_t*)0x7fff001fef45 = t201;
    *(uint8_t*)0x7fff001fef44 = t202;
    *(uint8_t*)0x7fff001fef43 = t203;
    *(uint8_t*)0x7fff001fef42 = t204;
    *(uint8_t*)0x7fff001fef41 = t205;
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
    *(uint8_t*)0x7fff001fef67 = t206;
    *(uint8_t*)0x7fff001fef66 = t207;
    *(uint8_t*)0x7fff001fef65 = t208;
    *(uint8_t*)0x7fff001fef64 = t209;
    *(uint8_t*)0x7fff001fef63 = t210;
    *(uint8_t*)0x7fff001fef62 = t211;
    *(uint8_t*)0x7fff001fef61 = t212;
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
    *(uint8_t*)0x7fff001fef97 = t213;
    *(uint8_t*)0x7fff001fef96 = t214;
    *(uint8_t*)0x7fff001fef95 = t215;
    *(uint8_t*)0x7fff001fef94 = t216;
    *(uint8_t*)0x7fff001fef93 = t217;
    *(uint8_t*)0x7fff001fef92 = t218;
    *(uint8_t*)0x7fff001fef91 = t219;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t220;
    *(uint8_t*)0x7fff001fef9e = t221;
    *(uint8_t*)0x7fff001fef9d = t222;
    *(uint8_t*)0x7fff001fef9c = t223;
    *(uint8_t*)0x7fff001fef9b = t224;
    *(uint8_t*)0x7fff001fef9a = t225;
    *(uint8_t*)0x7fff001fef99 = t226;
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
    *(uint8_t*)0x7fff001fefb7 = t227;
    *(uint8_t*)0x7fff001fefb6 = t228;
    *(uint8_t*)0x7fff001fefb5 = t229;
    *(uint8_t*)0x7fff001fefb4 = t230;
    *(uint8_t*)0x7fff001fefb3 = t231;
    *(uint8_t*)0x7fff001fefb2 = t232;
    *(uint8_t*)0x7fff001fefb1 = t233;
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

    // 0x1404248c4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1428b4778: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1428b4789: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142796e81: push rbp
    *(uint8_t*)0x7fff001fee37 = t206;
    *(uint8_t*)0x7fff001fee36 = t207;
    *(uint8_t*)0x7fff001fee35 = t208;
    *(uint8_t*)0x7fff001fee34 = t209;
    *(uint8_t*)0x7fff001fee33 = t210;
    *(uint8_t*)0x7fff001fee32 = t211;
    *(uint8_t*)0x7fff001fee31 = t212;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142796eb3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xf7503ef5a5f01da1;

    // 0x142796ec5: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xf7503ef5a5f01da2;

    // 0x142796ef2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2836;

    // 0x142796f09: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x3a;
    *(uint8_t*)0x7fff001fed4e = 0xb5;
    *(uint8_t*)0x7fff001fed4d = 0xf6;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0x91;
    *(uint8_t*)0x7fff001fed4a = 0xbb;
    *(uint8_t*)0x7fff001fed49 = 0x9e;
    *(uint64_t*)0x7fff001fed48 = v2903;

    // 0x142796f25: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t234;
    *(uint8_t*)0x7fff001fed5e = t235;
    *(uint8_t*)0x7fff001fed5d = t236;
    *(uint8_t*)0x7fff001fed5c = t237;
    *(uint8_t*)0x7fff001fed5b = t238;
    *(uint8_t*)0x7fff001fed5a = t239;
    *(uint8_t*)0x7fff001fed59 = t240;
    *(uint64_t*)0x7fff001fed58 = v2933;

    // 0x142796f54: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2923;

    // 0x142796f5e: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t241;
    *(uint8_t*)0x7fff001fed6e = t242;
    *(uint8_t*)0x7fff001fed6d = t243;
    *(uint8_t*)0x7fff001fed6c = t244;
    *(uint8_t*)0x7fff001fed6b = t245;
    *(uint8_t*)0x7fff001fed6a = t246;
    *(uint8_t*)0x7fff001fed69 = t247;
    *(uint64_t*)0x7fff001fed68 = v2994;

    // 0x142796f70: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t248;
    *(uint8_t*)0x7fff001fed56 = t249;
    *(uint8_t*)0x7fff001fed55 = t250;
    *(uint8_t*)0x7fff001fed54 = t251;
    *(uint8_t*)0x7fff001fed53 = t252;
    *(uint8_t*)0x7fff001fed52 = t253;
    *(uint8_t*)0x7fff001fed51 = t254;
    *(uint64_t*)0x7fff001fed50 = v3015;

    // 0x142796f84: cmp rax, rdi
    *(bytes<0>*)<sym> = 0xc0764447a50428ec;

    // 0x142796f8e: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3051;

    // 0x142796f9f: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3085;

    // 0x142796fad: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x6a;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0xb4;
    *(uint8_t*)0x7fff001fedfc = 0x36;
    *(uint8_t*)0x7fff001fedfb = 0x25;
    *(uint8_t*)0x7fff001fedfa = 0x2c;
    *(uint8_t*)0x7fff001fedf9 = 0x6c;
    *(uint64_t*)0x7fff001fedf8 = v2834;

    // 0x142796ff5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3201;

    // 0x14279700f: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3220;

    // 0x142797024: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v2673;

    // 0x14279707d: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797085: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427970c0: cmp r15, r12
    *(bytes<0>*)<sym> = v3284;

    // 0x1427970c7: cmp rsi, r12
    *(bytes<0>*)<sym> = v3326;

    // 0x142797121: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797138: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797144: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797152: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797198: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3858;

    // 0x1427971a5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x13;
    *(uint8_t*)0x7fff001fed8e = 0xd7;
    *(uint8_t*)0x7fff001fed8d = 0x55;
    *(uint8_t*)0x7fff001fed8c = 0x1e;
    *(uint8_t*)0x7fff001fed8b = 0x38;
    *(uint8_t*)0x7fff001fed8a = 0xd2;
    *(uint8_t*)0x7fff001fed89 = 0x42;
    *(uint64_t*)0x7fff001fed88 = v3840;

    // 0x142797268: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v4007;

    // 0x1427972a9: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v4169;

    // 0x1427972b0: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x86;
    *(uint8_t*)0x7fff001fed9e = 0xf9;
    *(uint8_t*)0x7fff001fed9d = 0x35;
    *(uint8_t*)0x7fff001fed9c = 0xe6;
    *(uint8_t*)0x7fff001fed9b = 0x67;
    *(uint8_t*)0x7fff001fed9a = 0xe1;
    *(uint8_t*)0x7fff001fed99 = 0xe3;
    *(uint64_t*)0x7fff001fed98 = v4188;

    // 0x1427972f5: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x8;
    *(uint8_t*)0x7fff001fedde = 0x51;
    *(uint8_t*)0x7fff001feddd = 0xd;
    *(uint8_t*)0x7fff001feddc = 0x2b;
    *(uint8_t*)0x7fff001feddb = 0xb8;
    *(uint8_t*)0x7fff001fedda = 0xef;
    *(uint8_t*)0x7fff001fedd9 = 0xb4;
    *(uint64_t*)0x7fff001fedd8 = v4272;

    // 0x1427972fe: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t255;
    *(uint8_t*)0x7fff001fed96 = t256;
    *(uint8_t*)0x7fff001fed95 = t257;
    *(uint8_t*)0x7fff001fed94 = t258;
    *(uint8_t*)0x7fff001fed93 = t259;
    *(uint8_t*)0x7fff001fed92 = t260;
    *(uint8_t*)0x7fff001fed91 = t261;
    *(uint64_t*)0x7fff001fed90 = v4285;

    // 0x142797311: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t262;
    *(uint8_t*)0x7fff001fee0e = t263;
    *(uint8_t*)0x7fff001fee0d = t264;
    *(uint8_t*)0x7fff001fee0c = t265;
    *(uint8_t*)0x7fff001fee0b = t266;
    *(uint8_t*)0x7fff001fee0a = t267;
    *(uint8_t*)0x7fff001fee09 = t268;
    *(uint64_t*)0x7fff001fee08 = v4300;

    // 0x14279732d: mov qword ptr [r14 + r13], rcx
    *(uint8_t*)0x7fff001ff027 = t269;
    *(uint8_t*)0x7fff001ff026 = t270;
    *(uint8_t*)0x7fff001ff025 = t271;
    *(uint8_t*)0x7fff001ff024 = t272;
    *(uint8_t*)0x7fff001ff023 = t273;
    *(uint8_t*)0x7fff001ff022 = t274;
    *(uint8_t*)0x7fff001ff021 = t275;
    *(uint64_t*)0x7fff001ff020 = v4315;

    // 0x142797347: cmp r11, rax
    *(bytes<0>*)<sym> = 0x735690c938243d5e;

    // 0x14279737b: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4409;

    // 0x14279741f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4601;

    // 0x142797469: cmp rbx, rcx
    *(bytes<0>*)<sym> = t276;

    // 0x1427974a8: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t277;
    *(uint8_t*)0x7fff001feda6 = t278;
    *(uint8_t*)0x7fff001feda5 = t279;
    *(uint8_t*)0x7fff001feda4 = t280;
    *(uint8_t*)0x7fff001feda3 = t281;
    *(uint8_t*)0x7fff001feda2 = t282;
    *(uint8_t*)0x7fff001feda1 = t283;
    *(uint64_t*)0x7fff001feda0 = v4766;

    // 0x1427974cc: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4715;

    // 0x1427975d4: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5119;

    // 0x142797611: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5194;

    // 0x14279761f: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t284;
    *(uint8_t*)0x7fff001fedae = t285;
    *(uint8_t*)0x7fff001fedad = t286;
    *(uint8_t*)0x7fff001fedac = t287;
    *(uint8_t*)0x7fff001fedab = t288;
    *(uint8_t*)0x7fff001fedaa = t289;
    *(uint8_t*)0x7fff001feda9 = t290;
    *(uint64_t*)0x7fff001feda8 = v5223;

    // 0x14279764c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x78e4e4dc4038fabc;

    // 0x142797756: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5582;

    // 0x1427977a2: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5659;

    // 0x1427977b0: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t291;
    *(uint8_t*)0x7fff001fedc6 = t292;
    *(uint8_t*)0x7fff001fedc5 = t293;
    *(uint8_t*)0x7fff001fedc4 = t294;
    *(uint8_t*)0x7fff001fedc3 = t295;
    *(uint8_t*)0x7fff001fedc2 = t296;
    *(uint8_t*)0x7fff001fedc1 = t297;
    *(uint64_t*)0x7fff001fedc0 = v5690;

    // 0x1427977e8: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x62;
    *(uint8_t*)0x7fff001fee26 = 0xe3;
    *(uint8_t*)0x7fff001fee25 = 0x1e;
    *(uint8_t*)0x7fff001fee24 = 0x67;
    *(uint8_t*)0x7fff001fee23 = 0x7;
    *(uint8_t*)0x7fff001fee22 = 0xbb;
    *(uint8_t*)0x7fff001fee21 = 0xa0;
    *(uint64_t*)0x7fff001fee20 = v5780;

    // 0x1427977f6: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5801;

    // 0x142797844: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14279784b: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x84a13;

    // 0x14279788b: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14279789a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427978a1: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x8b527;

    // 0x1427978d4: cmp r11d, edi
    *(bytes<0>*)<sym> = 0xfff237fb;

    // 0x1427978ed: mov qword ptr [r11 + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x13;
    *(uint8_t*)0x7fff001ff00e = 0xd7;
    *(uint8_t*)0x7fff001ff00d = 0x55;
    *(uint8_t*)0x7fff001ff00c = 0x1e;
    *(uint8_t*)0x7fff001ff00b = 0x38;
    *(uint8_t*)0x7fff001ff00a = 0xd2;
    *(uint8_t*)0x7fff001ff009 = 0x42;
    *(uint64_t*)0x7fff001ff008 = v6198;

    // 0x1427978fe: test eax, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797908: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142797970: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6377;

    // 0x142797998: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6412;

    // 0x1427979b0: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6445;

    // 0x142797a0e: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x62;
    *(uint8_t*)0x7fff001fee46 = 0xe3;
    *(uint8_t*)0x7fff001fee45 = 0x1e;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0x7;
    *(uint8_t*)0x7fff001fee42 = 0xbb;
    *(uint8_t*)0x7fff001fee41 = 0xa0;
    *(uint64_t*)0x7fff001fee40 = v6560;

    // 0x142797a12: mov qword ptr [r12 + 8], rbx
    *(uint8_t*)0x7fff001fee4f = t298;
    *(uint8_t*)0x7fff001fee4e = t299;
    *(uint8_t*)0x7fff001fee4d = t300;
    *(uint8_t*)0x7fff001fee4c = t301;
    *(uint8_t*)0x7fff001fee4b = t302;
    *(uint8_t*)0x7fff001fee4a = t303;
    *(uint8_t*)0x7fff001fee49 = t304;
    *(uint64_t*)0x7fff001fee48 = v6550;

    // 0x142797a77: mov qword ptr [r12 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v6684;

    // 0x142797a87: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v6707;

    // 0x142797ad6: mov qword ptr [r12 + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = 0x13;
    *(uint8_t*)0x7fff001fef36 = 0xd7;
    *(uint8_t*)0x7fff001fef35 = 0x55;
    *(uint8_t*)0x7fff001fef34 = 0x1e;
    *(uint8_t*)0x7fff001fef33 = 0x38;
    *(uint8_t*)0x7fff001fef32 = 0xd2;
    *(uint8_t*)0x7fff001fef31 = 0x42;
    *(uint64_t*)0x7fff001fef30 = v6798;

    // 0x142797b04: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v6853;

    // 0x142797b6b: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0x65;
    *(uint8_t*)0x7fff001fefde = 0x86;
    *(uint8_t*)0x7fff001fefdd = 0xf7;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0x83;
    *(uint8_t*)0x7fff001fefda = 0xa7;
    *(uint8_t*)0x7fff001fefd9 = 0x34;
    *(uint64_t*)0x7fff001fefd8 = v6984;

    // 0x14042801c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x80;
    *(uint64_t*)0x7fff001fee38 = 0x140428021;

    // 0x140428029: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x80;
    *(uint64_t*)0x7fff001feff8 = 0x14042802d;

    // 0x13d7551e38d25a62: add byte ptr [rax], al
    *(uint8_t*)0x13d7551e38d2424a = 0xc2;
```
