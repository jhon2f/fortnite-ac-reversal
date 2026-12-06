# Devirtualized pseudocode — chain driver_1403acb01

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403acb01` |
| seed | `0x177002a4802c0b14` |
| insns_emulated | `4000` |
| expected_insns | `878` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17e8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 835 |
| raw mem_writes | 7137 |
| stmts after lifting | 7972 |
| constant-only writes before fold | 7261 |
| constant-only writes after fold  | 7261 |
| byte-stores coalesced | 96 |
| stmts killed by DCE | 6697 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x17ea
```

## CSE common sub-expressions

```
    t1 = (v3100 - v3067)
    t2 = (v3556 - v3466)
    t3 = (v3566 - v3547)
    t4 = (v3576 + v3568)
    t5 = (v3466 - v3334)
    t6 = (v3547 + v3588)
    t7 = (v3604 + v3596)
    t8 = (v3558 - v4031)
    t9 = (v4046 + v4038)
   t10 = (v4031 + v3588)
   t11 = (v4064 + v4056)
   t12 = (v4078 ^ v4074)
   t13 = (v4080 * v4074)
   t14 = (v4091 >> 0x3c)
   t15 = (v4100 >> 0x20)
   t16 = (v4102 >> (zext<64>(extract<7:0>(v4093)) & 0x3f))
   t17 = (v4109 ^ v4087)
   t18 = (v4128 * v4074)
   t19 = (v4143 ^ v4141)
   t20 = (v4145 * v4141)
   t21 = (v4156 >> 0x3c)
   t22 = (v4165 >> 0x20)
   t23 = (v4167 >> (zext<64>(extract<7:0>(v4158)) & 0x3f))
   t24 = (v4183 ^ v4181)
   t25 = (v4185 * v4181)
   t26 = (v4196 >> 0x3c)
   t27 = (v4205 >> 0x20)
   t28 = (v4207 >> (zext<64>(extract<7:0>(v4198)) & 0x3f))
   t29 = (v4174 ^ v4152)
   t30 = (v4221 * v4141)
   t31 = (v4214 ^ v4192)
   t32 = (v4232 * v4181)
   t33 = (v4239 ^ v4228)
   t34 = (v4250 ^ v4243)
   t35 = (v4261 ^ v4259)
   t36 = (v4263 * v4259)
   t37 = (v4274 >> 0x3c)
   t38 = (v4283 >> 0x20)
   t39 = (v4285 >> (zext<64>(extract<7:0>(v4276)) & 0x3f))
   t40 = (v4292 ^ v4270)
   t41 = (v4299 * v4259)
   t42 = (v4306 ^ v4228)
   t43 = (v4317 ^ v4310)
   t44 = (v4139 ^ v4228)
   t45 = (v4367 + v4349)
   t46 = (v4319 | v4252)
   t47 = concat(0x0, ((v4389 == 1) ? 0x1 : 0x0))
   t48 = (v4395 ^ v4393)
   t49 = (v4397 * v4393)
   t50 = (v4408 >> 0x3c)
   t51 = (v4417 >> 0x20)
   t52 = (v4419 >> (zext<64>(extract<7:0>(v4410)) & 0x3f))
   t53 = (v4426 ^ v4404)
   t54 = (v4442 * v4393)
   t55 = (v4449 ^ v4228)
   t56 = concat(0x0, ((v4468 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4474)
   t58 = (v4369 * v4482)
   t59 = (v4581 - v4553)
   t60 = (v4546 - v4595)
   t61 = (v4613 ^ v4611)
   t62 = (v4615 * v4611)
   t63 = (v4626 >> 0x3c)
   t64 = (v4635 >> 0x20)
   t65 = (v4637 >> (zext<64>(extract<7:0>(v4628)) & 0x3f))
   t66 = (v4651 + v4603)
   t67 = (v4644 ^ v4622)
   t68 = (v4661 * v4611)
   t69 = (v4674 ^ v4672)
   t70 = (v4676 * v4672)
   t71 = (v4687 >> 0x3c)
   t72 = (v4696 >> 0x20)
   t73 = (v4698 >> (zext<64>(extract<7:0>(v4689)) & 0x3f))
   t74 = (v4705 ^ v4683)
   t75 = (v4712 * v4672)
   t76 = (v4719 ^ v4668)
   t77 = (v4730 ^ v4723)
   t78 = (v4741 ^ v4739)
   t79 = (v4743 * v4739)
   t80 = (v4754 >> 0x3c)
   t81 = (v4763 >> 0x20)
   t82 = (v4765 >> (zext<64>(extract<7:0>(v4756)) & 0x3f))
   t83 = (v4772 ^ v4750)
   t84 = (v4779 * v4739)
   t85 = (v4786 ^ v4668)
   t86 = (v4799 ^ v4797)
   t87 = (v4801 * v4797)
   t88 = (v4812 >> 0x3c)
   t89 = (v4821 >> 0x20)
   t90 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t91 = (v4837 ^ v4790)
   t92 = (v4839 | v4732)
   t93 = (v4830 ^ v4808)
   t94 = (v4853 * v4797)
   t95 = (v4860 ^ v4668)
   t96 = (v4871 ^ v4864)
   t97 = (v4873 | v4846)
   t98 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t99 = (v4947 ^ v4945)
  t100 = (v4949 * v4945)
  t101 = (v4960 >> 0x3c)
  t102 = (v4969 >> 0x20)
  t103 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
  t104 = (v4978 ^ v4956)
  t105 = (v4985 * v4945)
  t106 = (v4992 ^ v4668)
  t107 = (v5022 - v5014)
  t108 = (v5032 + v5024)
  t109 = (v5065 - v5046)
  t110 = (v5105 - v5103)
  t111 = -(v5103)
  t112 = (v5107 + 0x4ba8)
  t113 = (v5744 ^ v5740)
  t114 = (v5746 * v5740)
  t115 = (v5757 >> 0x3c)
  t116 = (v5766 >> 0x20)
  t117 = (v5768 >> (zext<64>(extract<7:0>(v5759)) & 0x3f))
  t118 = (v5775 ^ v5753)
  t119 = (v5789 * v5740)
  t120 = (v5802 ^ v5800)
  t121 = (v5804 * v5800)
  t122 = (v5815 >> 0x3c)
  t123 = (v5824 >> 0x20)
  t124 = (v5826 >> (zext<64>(extract<7:0>(v5817)) & 0x3f))
  t125 = (v5833 ^ v5811)
  t126 = (v5840 * v5800)
  t127 = (v5847 ^ v5796)
  t128 = (v5858 ^ v5851)
  t129 = (v5869 ^ v5867)
  t130 = (v5871 * v5867)
  t131 = (v5882 >> 0x3c)
  t132 = (v5891 >> 0x20)
  t133 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
  t134 = (v5900 ^ v5878)
  t135 = (v5907 * v5867)
  t136 = (v5914 ^ v5796)
  t137 = (v5925 ^ v5918)
  t138 = (v5742 ^ v5934)
  t139 = (v5936 * v5934)
  t140 = (v5947 >> 0x3c)
  t141 = (v5956 >> 0x20)
  t142 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
  t143 = (v5927 | v5860)
  t144 = (v5965 ^ v5943)
  t145 = (v5979 * v5934)
  t146 = (v5986 ^ v5796)
  t147 = (v5997 ^ v5990)
  t148 = (v5999 | v5972)
  t149 = concat(0x0, ((v6035 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v6041)
  t151 = (v6056 + v6064)
  t152 = (v5046 + v6074)
  t153 = (v6100 + v6092)
  t154 = (v6172 - v6174)
  t155 = (v6174 + v6074)
  t156 = (v6226 + v4996)
  t157 = (v6285 * v4475)
  t158 = (v6291 + v6287)
  t159 = (v6326 + v6318)
  t160 = (v6361 + v6353)
  t161 = (v6394 + v6386)
  t162 = (v6440 - v6442)
  t163 = (v6460 - v6442)
  t164 = (v6483 + v6475)
  t165 = (v6717 + v6715)
  t166 = -(v6727)
  t167 = (v6739 + v6715)
  t168 = (v6755 + v6727)
  t169 = (v6788 - v6611)
  t170 = (v6798 + v6790)
  t171 = (v6848 + v6842)
  t172 = (v7020 + v6197)
  t173 = (v7057 * v7055)
  t174 = (v7055 + v7065)
  t175 = (v7085 + v7093)
  t176 = (v7059 + v3453)
  t177 = (v7155 + v6114)
  t178 = (v7171 + v7163)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v3067)
  t264 = extract<55:48>(v3067)
  t265 = extract<47:40>(v3067)
  t266 = extract<39:32>(v3067)
  t267 = extract<31:24>(v3067)
  t268 = extract<23:16>(v3067)
  t269 = extract<15:8>(v3067)
  t270 = extract<63:56>(v3414)
  t271 = extract<55:48>(v3414)
  t272 = extract<47:40>(v3414)
  t273 = extract<39:32>(v3414)
  t274 = extract<31:24>(v3414)
  t275 = extract<23:16>(v3414)
  t276 = extract<15:8>(v3414)
  t277 = extract<63:56>(v3427)
  t278 = extract<55:48>(v3427)
  t279 = extract<47:40>(v3427)
  t280 = extract<39:32>(v3427)
  t281 = extract<31:24>(v3427)
  t282 = extract<23:16>(v3427)
  t283 = extract<15:8>(v3427)
  t284 = extract<63:56>(v3440)
  t285 = extract<55:48>(v3440)
  t286 = extract<47:40>(v3440)
  t287 = extract<39:32>(v3440)
  t288 = extract<31:24>(v3440)
  t289 = extract<23:16>(v3440)
  t290 = extract<15:8>(v3440)
  t291 = extract<63:56>(v3468)
  t292 = extract<55:48>(v3468)
  t293 = extract<47:40>(v3468)
  t294 = extract<39:32>(v3468)
  t295 = extract<31:24>(v3468)
  t296 = extract<23:16>(v3468)
  t297 = extract<15:8>(v3468)
  t298 = extract<63:56>(v4349)
  t299 = extract<55:48>(v4349)
  t300 = extract<47:40>(v4349)
  t301 = extract<39:32>(v4349)
  t302 = extract<31:24>(v4349)
  t303 = extract<23:16>(v4349)
  t304 = extract<15:8>(v4349)
  t305 = (v4453 - v4460)
  t306 = (extract<31:0>(v4472) & extract<31:0>(v4391))
  t307 = extract<63:56>(v4475)
  t308 = extract<55:48>(v4475)
  t309 = extract<47:40>(v4475)
  t310 = extract<39:32>(v4475)
  t311 = extract<31:24>(v4474)
  t312 = extract<23:16>(v4474)
  t313 = extract<15:8>(v4474)
  t314 = extract<63:56>(v4996)
  t315 = extract<55:48>(v4996)
  t316 = extract<47:40>(v4996)
  t317 = extract<39:32>(v4996)
  t318 = extract<31:24>(v4996)
  t319 = extract<23:16>(v4996)
  t320 = extract<15:8>(v4996)
  t321 = extract<31:0>(v6039)
  t322 = extract<63:56>(v6114)
  t323 = extract<55:48>(v6114)
  t324 = extract<47:40>(v6114)
  t325 = extract<39:32>(v6114)
  t326 = extract<31:24>(v6114)
  t327 = extract<23:16>(v6114)
  t328 = extract<15:8>(v6114)
  t329 = extract<63:56>(v6176)
  t330 = extract<55:48>(v6176)
  t331 = extract<47:40>(v6176)
  t332 = extract<39:32>(v6176)
  t333 = extract<31:24>(v6176)
  t334 = extract<23:16>(v6176)
  t335 = extract<15:8>(v6176)
  t336 = extract<63:56>(v6197)
  t337 = extract<55:48>(v6197)
  t338 = extract<47:40>(v6197)
  t339 = extract<39:32>(v6197)
  t340 = extract<31:24>(v6197)
  t341 = extract<23:16>(v6197)
  t342 = extract<15:8>(v6197)
  t343 = extract<63:56>(v6550)
  t344 = extract<55:48>(v6550)
  t345 = extract<47:40>(v6550)
  t346 = extract<39:32>(v6550)
  t347 = extract<31:24>(v6550)
  t348 = extract<23:16>(v6550)
  t349 = extract<15:8>(v6550)
  t350 = extract<63:56>(v6540)
  t351 = extract<55:48>(v6540)
  t352 = extract<47:40>(v6540)
  t353 = extract<39:32>(v6540)
  t354 = extract<31:24>(v6540)
  t355 = extract<23:16>(v6540)
  t356 = extract<15:8>(v6540)
  t357 = extract<63:56>(v6769)
  t358 = extract<55:48>(v6769)
  t359 = extract<47:40>(v6769)
  t360 = extract<39:32>(v6769)
  t361 = extract<31:24>(v6769)
  t362 = extract<23:16>(v6769)
  t363 = extract<15:8>(v6769)
  t364 = extract<63:56>(v6856)
  t365 = extract<55:48>(v6856)
  t366 = extract<47:40>(v6856)
  t367 = extract<39:32>(v6856)
  t368 = extract<31:24>(v6856)
  t369 = extract<23:16>(v6856)
  t370 = extract<15:8>(v6856)
  t371 = extract<63:56>(v7036)
  t372 = extract<55:48>(v7036)
  t373 = extract<47:40>(v7036)
  t374 = extract<39:32>(v7036)
  t375 = extract<31:24>(v7036)
  t376 = extract<23:16>(v7036)
  t377 = extract<15:8>(v7036)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1428625f5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142303e2c: mov rbp, rsp
    rbp = v2770;

    // 0x142303e36: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142303e42: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142303e51: mov rax, qword ptr [r12 + 0x198]
    rax = v2731;

    // 0x142303e6b: mov r14, rdx
    r14 = v2837;

    // 0x142303e82: mov rdx, r8
    rdx = v2792;

    // 0x142303ea2: mov r11, rsi
    r11 = v2872;

    // 0x142303ea5: mov rdi, rsi
    rdi = v2872;

    // 0x142303ea8: xor r11, r10
    r11 = v2879;

    // 0x142303eaf: mov rcx, r11
    rcx = v2892;

    // 0x142303eb6: mov rsi, r11
    rsi = v2892;

    // 0x142303ed4: mov r10, rdi
    r10 = v2883;

    // 0x142303ed7: xor r10, rdx
    r10 = v2940;

    // 0x142303ede: mov rcx, r10
    rcx = v2951;

    // 0x142303ee5: mov r11, r10
    r11 = v2951;

    // 0x142303f10: mov r10, rdi
    r10 = v2883;

    // 0x142303f13: mov r15, rdi
    r15 = v2883;

    // 0x142303f1a: xor r10, rdx
    r10 = v3007;

    // 0x142303f21: mov rcx, r10
    rcx = v3031;

    // 0x142303f28: mov r11, r10
    r11 = v3031;

    // 0x142303f2f: shr r11, cl
    r11 = v3046;

    // 0x142303f35: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x142303f59: sub r11, r13
    r11 = t1;

    // 0x142303f67: mov rdi, r14
    rdi = v2839;

    // 0x142303f7a: or rcx, rbx
    rcx = v3000;

    // 0x142303f8b: xor r15, rbx
    r15 = v3152;

    // 0x142303f92: mov rcx, r15
    rcx = v3161;

    // 0x142303f99: mov r8, r12
    r8 = v2673;

    // 0x142303f9c: mov r12, r15
    r12 = v3161;

    // 0x142303fcc: imul r9, rcx
    r9 = v2921;

    // 0x142303fda: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2792;

    // 0x14230401a: mov r14, rax
    r14 = v2818;

    // 0x14230402e: sub rcx, rbx
    rcx = v3344;

    // 0x142304031: add r10, rbx
    r10 = v3352;

    // 0x142304038: mov rbx, r12
    rbx = v3332;

    // 0x14230403b: add r10, rcx
    r10 = v3368;

    // 0x142304045: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x14230404c: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x142304057: mov rax, qword ptr [r8 + 0x50]
    rax = v2054;

    // 0x14230405f: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x14230406a: mov rax, qword ptr [r8 + 0xc0]
    rax = v2390;

    // 0x142304075: mov rcx, qword ptr [r8 + 0x120]
    rcx = v2057;

    // 0x14230407c: mov r8, qword ptr [r8 + 0x158]
    r8 = v2059;

    // 0x142304098: mov r12, r14
    r12 = v3330;

    // 0x1423040a1: sub r9, r8
    r9 = v3494;

    // 0x1423040b5: add r11, r8
    r11 = v3481;

    // 0x1423040da: mov r8, rdx
    r8 = v3554;

    // 0x1423040dd: sub r8, rcx
    r8 = t2;

    // 0x1423040e0: mov r10, r8
    r10 = v3558;

    // 0x1423040e3: sub r10, r9
    r10 = t3;

    // 0x1423040f0: add r11, r10
    r11 = t4;

    // 0x1423040f3: mov r14, rsi
    r14 = v3334;

    // 0x1423040f6: sub rcx, rsi
    rcx = t5;

    // 0x1423040f9: add r9, rcx
    r9 = t6;

    // 0x142304106: add r10, r9
    r10 = t7;

    // 0x142304109: mov rax, qword ptr [rbp - 0x88]
    rax = v2805;

    // 0x142304117: mov rsi, rax
    rsi = v3616;

    // 0x14230411a: add r10, r11
    r10 = v3606;

    // 0x14230411d: mov r15, rbx
    r15 = v3380;

    // 0x14230412c: mov r13, r14
    r13 = v3586;

    // 0x14230413b: mov r11, r10
    r11 = v3654;

    // 0x14230414e: mov r14, r11
    r14 = v3695;

    // 0x142304155: or r9, r14
    r9 = v3662;

    // 0x142304181: or r9, r14
    r9 = v3766;

    // 0x142304184: mov r10, rdx
    r10 = v3554;

    // 0x142304191: add r10, r9
    r10 = v3790;

    // 0x1423041f5: mov r14, rdx
    r14 = v3554;

    // 0x142304220: add rdx, rbx
    rdx = v3987;

    // 0x142304234: sub r8, rbx
    r8 = t8;

    // 0x142304241: add r9, r8
    r9 = t9;

    // 0x142304244: add rbx, rcx
    rbx = t10;

    // 0x142304251: add rdx, rbx
    rdx = t11;

    // 0x14230425e: mov r8, qword ptr [rbp - 0x70]
    r8 = v3427;

    // 0x142304262: mov r14, r8
    r14 = v4076;

    // 0x142304265: xor r14, rbx
    r14 = t12;

    // 0x142304268: imul r14, rbx
    r14 = t13;

    // 0x14230426c: mov rcx, r14
    rcx = v4087;

    // 0x14230426f: shr rcx, 0x3c
    rcx = t14;

    // 0x142304273: mov rax, r14
    rax = v4087;

    // 0x142304276: shr rax, 0x20
    rax = t15;

    // 0x14230427a: shr rax, cl
    rax = t16;

    // 0x142304281: add rdx, r9
    rdx = v4066;

    // 0x142304284: xor rax, r14
    rax = t17;

    // 0x142304287: imul rax, rbx
    rax = t18;

    // 0x14230428b: mov rsi, rax
    rsi = v4135;

    // 0x142304298: mov r14, r8
    r14 = v4076;

    // 0x14230429b: xor r14, rbx
    r14 = t19;

    // 0x14230429e: imul r14, rbx
    r14 = t20;

    // 0x1423042a2: mov rcx, r14
    rcx = v4152;

    // 0x1423042a5: shr rcx, 0x3c
    rcx = t21;

    // 0x1423042a9: mov r9, r14
    r9 = v4152;

    // 0x1423042ac: shr r9, 0x20
    r9 = t22;

    // 0x1423042b0: shr r9, cl
    r9 = t23;

    // 0x1423042bd: mov rax, r8
    rax = v4076;

    // 0x1423042c0: xor rax, r15
    rax = t24;

    // 0x1423042c3: imul rax, r15
    rax = t25;

    // 0x1423042c7: mov rcx, rax
    rcx = v4192;

    // 0x1423042ca: shr rcx, 0x3c
    rcx = t26;

    // 0x1423042ce: mov r12, rax
    r12 = v4192;

    // 0x1423042d1: shr r12, 0x20
    r12 = t27;

    // 0x1423042d5: shr r12, cl
    r12 = t28;

    // 0x1423042d8: xor r9, r14
    r9 = t29;

    // 0x1423042db: imul r9, rbx
    r9 = t30;

    // 0x1423042df: xor r12, rax
    r12 = t31;

    // 0x1423042e2: imul r12, r15
    r12 = t32;

    // 0x1423042e6: xor r12, r9
    r12 = t33;

    // 0x1423042f3: xor r15, r12
    r15 = t34;

    // 0x142304300: mov rbx, r8
    rbx = v4076;

    // 0x142304303: xor rbx, rax
    rbx = t35;

    // 0x142304306: imul rbx, rax
    rbx = t36;

    // 0x14230430a: mov rcx, rbx
    rcx = v4270;

    // 0x14230430d: shr rcx, 0x3c
    rcx = t37;

    // 0x142304311: mov r14, rbx
    r14 = v4270;

    // 0x142304314: shr r14, 0x20
    r14 = t38;

    // 0x142304318: shr r14, cl
    r14 = t39;

    // 0x14230431b: xor r14, rbx
    r14 = t40;

    // 0x14230431e: imul r14, rax
    r14 = t41;

    // 0x142304322: xor r14, r9
    r14 = t42;

    // 0x14230432f: xor rax, r14
    rax = t43;

    // 0x142304332: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3380;

    // 0x142304336: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4010;

    // 0x142304346: xor rsi, r9
    rsi = t44;

    // 0x142304357: add rbx, rsi
    rbx = t45;

    // 0x14230435d: or rax, r15
    rax = t46;

    // 0x142304360: sete r14b
    r14 = t47;

    // 0x14230436e: mov r15, r8
    r15 = v4076;

    // 0x142304371: xor r15, rax
    r15 = t48;

    // 0x142304374: imul r15, rax
    r15 = t49;

    // 0x142304378: mov rcx, r15
    rcx = v4404;

    // 0x14230437b: shr rcx, 0x3c
    rcx = t50;

    // 0x14230437f: mov r12, r15
    r12 = v4404;

    // 0x142304382: shr r12, 0x20
    r12 = t51;

    // 0x142304386: shr r12, cl
    r12 = t52;

    // 0x142304391: xor r12, r15
    r12 = t53;

    // 0x142304394: imul r12, rax
    r12 = t54;

    // 0x142304398: xor r12, r9
    r12 = t55;

    // 0x1423043ad: sete al
    rax = t56;

    // 0x1423043b0: and eax, r14d
    rax = t57;

    // 0x1423043b3: mov rsi, rax
    rsi = v4475;

    // 0x1423043c4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2883;

    // 0x1423043c8: xor rdi, rax
    rdi = v4495;

    // 0x1423043cf: mov rcx, rdi
    rcx = v4506;

    // 0x1423043d6: mov r11, rdi
    r11 = v4506;

    // 0x1423043eb: imul rbx, rsi
    rbx = t58;

    // 0x1423043ef: mov r12, qword ptr [rbp - 0x68]
    r12 = v3485;

    // 0x1423043f6: mov r13, qword ptr [rbp - 0x18]
    r13 = v3125;

    // 0x14230440b: sub rsi, rbx
    rsi = t59;

    // 0x142304412: add rsi, rbx
    rsi = v4553;

    // 0x142304415: sub r11, rsi
    r11 = t60;

    // 0x142304422: mov rbx, r8
    rbx = v4076;

    // 0x142304425: xor rbx, rax
    rbx = t61;

    // 0x142304428: imul rbx, rax
    rbx = t62;

    // 0x14230442c: mov rcx, rbx
    rcx = v4622;

    // 0x14230442f: shr rcx, 0x3c
    rcx = t63;

    // 0x142304433: mov r10, rbx
    r10 = v4622;

    // 0x142304436: shr r10, 0x20
    r10 = t64;

    // 0x14230443a: shr r10, cl
    r10 = t65;

    // 0x142304447: add r9, r11
    r9 = t66;

    // 0x14230444a: xor r10, rbx
    r10 = t67;

    // 0x14230444d: imul r10, rax
    r10 = t68;

    // 0x14230445b: mov r11, r8
    r11 = v4076;

    // 0x14230445e: xor r11, rax
    r11 = t69;

    // 0x142304461: imul r11, rax
    r11 = t70;

    // 0x142304465: mov rcx, r11
    rcx = v4683;

    // 0x142304468: shr rcx, 0x3c
    rcx = t71;

    // 0x14230446c: mov rbx, r11
    rbx = v4683;

    // 0x14230446f: shr rbx, 0x20
    rbx = t72;

    // 0x142304473: shr rbx, cl
    rbx = t73;

    // 0x142304476: xor rbx, r11
    rbx = t74;

    // 0x142304479: imul rbx, rax
    rbx = t75;

    // 0x14230447d: xor rbx, r10
    rbx = t76;

    // 0x14230448a: xor r11, rbx
    r11 = t77;

    // 0x142304497: mov r14, r8
    r14 = v4076;

    // 0x14230449a: xor r14, rax
    r14 = t78;

    // 0x14230449d: imul r14, rax
    r14 = t79;

    // 0x1423044a1: mov rcx, r14
    rcx = v4750;

    // 0x1423044a4: shr rcx, 0x3c
    rcx = t80;

    // 0x1423044a8: mov rbx, r14
    rbx = v4750;

    // 0x1423044ab: shr rbx, 0x20
    rbx = t81;

    // 0x1423044af: shr rbx, cl
    rbx = t82;

    // 0x1423044b2: xor rbx, r14
    rbx = t83;

    // 0x1423044b5: imul rbx, rax
    rbx = t84;

    // 0x1423044b9: xor rbx, r10
    rbx = t85;

    // 0x1423044c6: mov r14, r8
    r14 = v4076;

    // 0x1423044c9: xor r14, rax
    r14 = t86;

    // 0x1423044cc: imul r14, rax
    r14 = t87;

    // 0x1423044d0: mov rcx, r14
    rcx = v4808;

    // 0x1423044d3: shr rcx, 0x3c
    rcx = t88;

    // 0x1423044d7: mov r15, r14
    r15 = v4808;

    // 0x1423044da: shr r15, 0x20
    r15 = t89;

    // 0x1423044de: shr r15, cl
    r15 = t90;

    // 0x1423044eb: xor rcx, rbx
    rcx = t91;

    // 0x1423044ee: or rcx, r11
    rcx = t92;

    // 0x1423044f1: xor r15, r14
    r15 = t93;

    // 0x1423044f4: imul r15, rax
    r15 = t94;

    // 0x1423044f8: xor r15, r10
    r15 = t95;

    // 0x142304505: xor rax, r15
    rax = t96;

    // 0x142304508: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3224;

    // 0x14230450c: mov r11, r13
    r11 = v4561;

    // 0x14230451a: or rax, rcx
    rax = t97;

    // 0x142304521: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4330;

    // 0x142304532: sete al
    rax = t98;

    // 0x142304538: mov r11, rax
    r11 = v4925;

    // 0x142304549: mov rdx, r8
    rdx = v4076;

    // 0x14230454c: xor rdx, rax
    rdx = t99;

    // 0x14230454f: imul rdx, rax
    rdx = t100;

    // 0x142304553: mov rcx, rdx
    rcx = v4956;

    // 0x142304556: shr rcx, 0x3c
    rcx = t101;

    // 0x14230455a: mov r8, rdx
    r8 = v4956;

    // 0x14230455d: shr r8, 0x20
    r8 = t102;

    // 0x142304561: shr r8, cl
    r8 = t103;

    // 0x142304564: xor r8, rdx
    r8 = t104;

    // 0x142304567: imul r8, rax
    r8 = t105;

    // 0x14230456b: xor r8, r10
    r8 = t106;

    // 0x142304572: add r9, rsi
    r9 = v4595;

    // 0x142304575: mov rcx, r8
    rcx = v4996;

    // 0x142304578: sub rcx, r9
    rcx = t107;

    // 0x142304585: add rdx, rcx
    rdx = t108;

    // 0x14230458c: add rdx, r9
    rdx = v5014;

    // 0x14230458f: mov r13, qword ptr [rbp - 0x28]
    r13 = v3380;

    // 0x1423045a3: sub rsi, rdx
    rsi = t109;

    // 0x1423045b8: lea r10, [rdx + rsi]
    r10 = v5046;

    // 0x1423045c6: sub r11, r10
    r11 = t110;

    // 0x1423045c9: neg r10
    r10 = t111;

    // 0x1423045cc: add r11, 0x4ba8
    r11 = t112;

    // 0x1423045ed: mov r15, rdi
    r15 = v4917;

    // 0x1423045f4: mov rsi, rbx
    rsi = v4919;

    // 0x142304622: or rcx, r8
    rcx = v5248;

    // 0x142304686: or rcx, r15
    rcx = v5427;

    // 0x14230468e: mov rdi, rcx
    rdi = v5434;

    // 0x1423046a8: mov rdi, r15
    rdi = v5477;

    // 0x1423046af: add rdi, rsi
    rdi = v5473;

    // 0x1423046bf: mov rcx, r8
    rcx = v5500;

    // 0x1423046e4: mov rax, r8
    rax = v5500;

    // 0x14230474c: mov r9, qword ptr [rbp - 0x48]
    r9 = v3440;

    // 0x142304750: mov r8, r9
    r8 = v5742;

    // 0x142304753: xor r8, rax
    r8 = t113;

    // 0x142304756: imul r8, rax
    r8 = t114;

    // 0x14230475a: mov rcx, r8
    rcx = v5753;

    // 0x14230475d: shr rcx, 0x3c
    rcx = t115;

    // 0x142304761: mov rsi, r8
    rsi = v5753;

    // 0x142304764: shr rsi, 0x20
    rsi = t116;

    // 0x142304768: shr rsi, cl
    rsi = t117;

    // 0x14230476e: xor rsi, r8
    rsi = t118;

    // 0x142304771: imul rsi, rax
    rsi = t119;

    // 0x14230477f: mov rdi, r9
    rdi = v5742;

    // 0x142304782: xor rdi, rax
    rdi = t120;

    // 0x142304785: imul rdi, rax
    rdi = t121;

    // 0x142304789: mov rcx, rdi
    rcx = v5811;

    // 0x14230478c: shr rcx, 0x3c
    rcx = t122;

    // 0x142304790: mov r8, rdi
    r8 = v5811;

    // 0x142304793: shr r8, 0x20
    r8 = t123;

    // 0x142304797: shr r8, cl
    r8 = t124;

    // 0x14230479a: xor r8, rdi
    r8 = t125;

    // 0x14230479d: imul r8, rax
    r8 = t126;

    // 0x1423047a1: xor r8, rsi
    r8 = t127;

    // 0x1423047ae: xor rdi, r8
    rdi = t128;

    // 0x1423047bb: mov r8, r9
    r8 = v5742;

    // 0x1423047be: xor r8, rax
    r8 = t129;

    // 0x1423047c1: imul r8, rax
    r8 = t130;

    // 0x1423047c5: mov rcx, r8
    rcx = v5878;

    // 0x1423047c8: shr rcx, 0x3c
    rcx = t131;

    // 0x1423047cc: mov r12, r8
    r12 = v5878;

    // 0x1423047cf: shr r12, 0x20
    r12 = t132;

    // 0x1423047d3: shr r12, cl
    r12 = t133;

    // 0x1423047d6: xor r12, r8
    r12 = t134;

    // 0x1423047d9: imul r12, rax
    r12 = t135;

    // 0x1423047dd: xor r12, rsi
    r12 = t136;

    // 0x1423047ea: xor r14, r12
    r14 = t137;

    // 0x1423047f7: xor r9, rax
    r9 = t138;

    // 0x1423047fa: imul r9, rax
    r9 = t139;

    // 0x1423047fe: mov rcx, r9
    rcx = v5943;

    // 0x142304801: shr rcx, 0x3c
    rcx = t140;

    // 0x142304805: mov r8, r9
    r8 = v5943;

    // 0x142304808: shr r8, 0x20
    r8 = t141;

    // 0x14230480c: shr r8, cl
    r8 = t142;

    // 0x14230480f: or r14, rdi
    r14 = t143;

    // 0x142304812: xor r8, r9
    r8 = t144;

    // 0x142304815: imul r8, rax
    r8 = t145;

    // 0x142304819: xor r8, rsi
    r8 = t146;

    // 0x142304826: xor rax, r8
    rax = t147;

    // 0x142304838: mov r12, rsi
    r12 = v6017;

    // 0x14230483b: or rax, r14
    rax = t148;

    // 0x142304844: sete r14b
    r14 = t149;

    // 0x142304848: or r14d, dword ptr [rbp - 0x40]
    r14 = t150;

    // 0x14230484f: sub r10, r11
    r10 = v5115;

    // 0x14230485c: add r10, rax
    r10 = t151;

    // 0x14230485f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3401;

    // 0x142304863: add rdx, rcx
    rdx = t152;

    // 0x142304866: add rdx, qword ptr [rbp - 0x10]
    rdx = v6076;

    // 0x14230486a: add rdx, r11
    rdx = v6084;

    // 0x142304877: add rax, rdx
    rax = t153;

    // 0x14230487e: add rax, r10
    rax = v6102;

    // 0x142304885: mov rax, qword ptr [rbp - 0x80]
    rax = v3453;

    // 0x142304899: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4563;

    // 0x1423048a1: mov rdi, rdx
    rdi = v6155;

    // 0x1423048b5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4349;

    // 0x1423048b9: sub rax, rdx
    rax = t154;

    // 0x1423048c0: mov rax, rcx
    rax = v6074;

    // 0x1423048c3: add rdx, rcx
    rdx = t155;

    // 0x1423048ca: sub rax, rdi
    rax = v6195;

    // 0x1423048da: add rdi, qword ptr [rbp - 0x18]
    rdi = t156;

    // 0x1423048de: mov r8, qword ptr [rbp - 0x30]
    r8 = v4925;

    // 0x1423048e6: sub rax, rdi
    rax = v6216;

    // 0x1423048f6: mov rcx, rbx
    rcx = v6258;

    // 0x1423048f9: mov rax, qword ptr [rbp - 0xc0]
    rax = v5075;

    // 0x142304915: imul r10, qword ptr [rbp - 0x78]
    r10 = t157;

    // 0x142304924: add rdx, r10
    rdx = t158;

    // 0x142304927: mov rcx, rsi
    rcx = v6153;

    // 0x142304932: sub r10, rdx
    r10 = v6287;

    // 0x14230493f: add rsi, r10
    rsi = t159;

    // 0x142304942: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4884;

    // 0x14230494e: sub r10, rsi
    r10 = v6318;

    // 0x14230495b: add rsi, r10
    rsi = t160;

    // 0x142304966: sub r10, rsi
    r10 = v6353;

    // 0x142304973: add rsi, r10
    rsi = t161;

    // 0x142304981: or rax, rcx
    rax = v6301;

    // 0x142304984: or rax, r8
    rax = v6242;

    // 0x142304987: or rax, rdx
    rax = v6336;

    // 0x14230498a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3414;

    // 0x142304991: mov r8, qword ptr [rbp - 0x70]
    r8 = v3427;

    // 0x142304995: sub rsi, r8
    rsi = t162;

    // 0x1423049a6: mov r11, qword ptr [rbp - 0x68]
    r11 = v3485;

    // 0x1423049ad: sub rcx, r8
    rcx = t163;

    // 0x1423049b0: sub rcx, rax
    rcx = v6467;

    // 0x1423049bd: add rdx, rcx
    rdx = t164;

    // 0x1423049c0: lea rcx, [rax + r8]
    rcx = v6442;

    // 0x1423049c4: sub rsi, rax
    rsi = v6444;

    // 0x1423049c7: mov r8, r12
    r8 = v6028;

    // 0x1423049d5: add rcx, rdx
    rcx = v6493;

    // 0x1423049d8: sub rsi, rdx
    rsi = v6495;

    // 0x1423049df: add rsi, rcx
    rsi = v6520;

    // 0x1423049e2: mov r12, qword ptr [rbp - 0xd0]
    r12 = v3174;

    // 0x1423049e9: mov rax, qword ptr [rbp - 0x10]
    rax = v6114;

    // 0x1423049fa: add r15, qword ptr [rbp - 0xb8]
    r15 = v5500;

    // 0x142304a1d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2805;

    // 0x142304a24: mov rdx, rsi
    rdx = v6601;

    // 0x142304a3b: add rdx, rcx
    rdx = v6591;

    // 0x142304a3e: add rcx, rsi
    rcx = v6601;

    // 0x142304a41: mov r11, rsi
    r11 = v6601;

    // 0x142304a55: or rax, r8
    rax = v6658;

    // 0x142304a5c: add r15, rcx
    r15 = v6672;

    // 0x142304a5f: sub rdx, rcx
    rdx = v6620;

    // 0x142304a66: add rdx, r15
    rdx = v6676;

    // 0x142304a7b: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3067;

    // 0x142304a82: add r15, rcx
    r15 = t165;

    // 0x142304a85: imul r15, rax
    r15 = v6719;

    // 0x142304a9a: sub rdx, r15
    rdx = t166;

    // 0x142304a9d: add rdx, rcx
    rdx = t167;

    // 0x142304aaa: add rax, r15
    rax = t168;

    // 0x142304ab1: add rax, rdx
    rax = v6757;

    // 0x142304abc: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3468;

    // 0x142304ac3: sub rcx, r9
    rcx = t169;

    // 0x142304ad0: add rax, rcx
    rax = t170;

    // 0x142304ae8: imul rcx, rax
    rcx = v6800;

    // 0x142304af9: add rax, rcx
    rax = t171;

    // 0x142304b04: add rdi, qword ptr [rbp - 0xb0]
    rdi = v6155;

    // 0x142304b0b: mov rax, qword ptr [rbp - 0xa8]
    rax = v6270;

    // 0x142304b12: add rdi, rax
    rdi = v6883;

    // 0x142304b15: sub rbx, rax
    rbx = v6258;

    // 0x142304b22: sub rax, rdi
    rax = v6901;

    // 0x142304b25: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6028;

    // 0x142304b30: sub rbx, rax
    rbx = v6893;

    // 0x142304b33: add rax, rdi
    rax = v6885;

    // 0x142304b40: add rcx, rax
    rcx = v6933;

    // 0x142304b47: add rcx, rbx
    rcx = v6935;

    // 0x142304b6a: add rcx, rax
    rcx = v6972;

    // 0x142304b8d: add rcx, rax
    rcx = v6999;

    // 0x142304ba2: add rax, qword ptr [rbp - 0x20]
    rax = t172;

    // 0x142304ba6: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6176;

    // 0x142304bae: add rax, rcx
    rax = v7022;

    // 0x142304bc3: mov rax, qword ptr [rbp - 0x78]
    rax = v4475;

    // 0x142304bc7: imul rax, rcx
    rax = t173;

    // 0x142304bcb: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v6404;

    // 0x142304bd2: sub r10, rdi
    r10 = v6386;

    // 0x142304bd5: add rcx, r10
    rcx = t174;

    // 0x142304bdc: sub r10, rcx
    r10 = v7065;

    // 0x142304be9: add r10, rdx
    r10 = t175;

    // 0x142304bf0: add rax, qword ptr [rbp - 0x80]
    rax = t176;

    // 0x142304bf4: add rax, qword ptr [rbp - 0x50]
    rax = v7107;

    // 0x142304bf8: add rax, qword ptr [rbp - 0x40]
    rax = v7115;

    // 0x142304bfc: add rax, qword ptr [rbp - 0x18]
    rax = v7123;

    // 0x142304c00: add rax, rdi
    rax = v7131;

    // 0x142304c03: add rax, rcx
    rax = v7139;

    // 0x142304c06: add rax, r10
    rax = v7147;

    // 0x142304c09: add rax, qword ptr [rbp - 0x10]
    rax = t177;

    // 0x142304c17: add rcx, rax
    rcx = t178;

    // 0x142304c21: pop rbp
    rbp = v2057;

    // 0x1403d6d35: mov rsp, r12
    rsp = v6548;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6540;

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
    rax = v6696;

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
    rbx = v6769;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6856;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d6d45: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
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
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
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

    // 0x1403acb18: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142862606: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142862617: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142303e2b: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142303e3e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2792;

    // 0x142303e4a: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2805;

    // 0x142303e65: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xc9b67ae66229db74;

    // 0x142303f16: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2883;

    // 0x142303f44: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2936;

    // 0x142303f5c: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t263;
    *(uint8_t*)0x7fff001fed5e = t264;
    *(uint8_t*)0x7fff001fed5d = t265;
    *(uint8_t*)0x7fff001fed5c = t266;
    *(uint8_t*)0x7fff001fed5b = t267;
    *(uint8_t*)0x7fff001fed5a = t268;
    *(uint8_t*)0x7fff001fed59 = t269;
    *(uint64_t*)0x7fff001fed58 = v3067;

    // 0x142303fba: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142303fc8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3224;

    // 0x142303ff1: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3125;

    // 0x142304003: cmp rax, r9
    *(bytes<0>*)<sym> = 0x6f4919f3bdc7d995;

    // 0x142304006: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142304017: cmp rax, r9
    *(bytes<0>*)<sym> = 0x6f4919f3bdc7d996;

    // 0x14230403e: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v3174;

    // 0x142304048: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3401;

    // 0x142304050: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t270;
    *(uint8_t*)0x7fff001fed6e = t271;
    *(uint8_t*)0x7fff001fed6d = t272;
    *(uint8_t*)0x7fff001fed6c = t273;
    *(uint8_t*)0x7fff001fed6b = t274;
    *(uint8_t*)0x7fff001fed6a = t275;
    *(uint8_t*)0x7fff001fed69 = t276;
    *(uint64_t*)0x7fff001fed68 = v3414;

    // 0x14230405b: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t277;
    *(uint8_t*)0x7fff001fedc6 = t278;
    *(uint8_t*)0x7fff001fedc5 = t279;
    *(uint8_t*)0x7fff001fedc4 = t280;
    *(uint8_t*)0x7fff001fedc3 = t281;
    *(uint8_t*)0x7fff001fedc2 = t282;
    *(uint8_t*)0x7fff001fedc1 = t283;
    *(uint64_t*)0x7fff001fedc0 = v3427;

    // 0x142304066: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t284;
    *(uint8_t*)0x7fff001fedee = t285;
    *(uint8_t*)0x7fff001feded = t286;
    *(uint8_t*)0x7fff001fedec = t287;
    *(uint8_t*)0x7fff001fedeb = t288;
    *(uint8_t*)0x7fff001fedea = t289;
    *(uint8_t*)0x7fff001fede9 = t290;
    *(uint64_t*)0x7fff001fede8 = v3440;

    // 0x142304071: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3453;

    // 0x142304083: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t291;
    *(uint8_t*)0x7fff001fed56 = t292;
    *(uint8_t*)0x7fff001fed55 = t293;
    *(uint8_t*)0x7fff001fed54 = t294;
    *(uint8_t*)0x7fff001fed53 = t295;
    *(uint8_t*)0x7fff001fed52 = t296;
    *(uint8_t*)0x7fff001fed51 = t297;
    *(uint64_t*)0x7fff001fed50 = v3468;

    // 0x1423040c2: mov qword ptr [r8 + r10], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v3524;

    // 0x142304120: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3380;

    // 0x142304144: cmp r9d, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x14230415f: test r11d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423041ca: cmp r14d, r9d
    *(bytes<0>*)<sym> = 0x1ff7f;

    // 0x1423041d5: cmp r14d, r15d
    *(bytes<0>*)<sym> = 0x1ff7f;

    // 0x1423041ee: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x13;
    *(uint8_t*)0x7fff001fedce = 0x81;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xa0;
    *(uint8_t*)0x7fff001fedcb = 0x8f;
    *(uint8_t*)0x7fff001fedca = 0x49;
    *(uint8_t*)0x7fff001fedc9 = 0x1d;
    *(uint64_t*)0x7fff001fedc8 = v3485;

    // 0x142304218: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3627;

    // 0x142304223: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4010;

    // 0x14230433e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v4330;

    // 0x142304349: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t298;
    *(uint8_t*)0x7fff001fee16 = t299;
    *(uint8_t*)0x7fff001fee15 = t300;
    *(uint8_t*)0x7fff001fee14 = t301;
    *(uint8_t*)0x7fff001fee13 = t302;
    *(uint8_t*)0x7fff001fee12 = t303;
    *(uint8_t*)0x7fff001fee11 = t304;
    *(uint64_t*)0x7fff001fee10 = v4349;

    // 0x14230438d: mov dword ptr [r10 + rcx], r11d
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x1423043a5: cmp r12, rax
    *(bytes<0>*)<sym> = t305;

    // 0x1423043b0: and eax, r14d
    *(bytes<0>*)<sym> = t306;

    // 0x1423043b6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t307;
    *(uint8_t*)0x7fff001fedbe = t308;
    *(uint8_t*)0x7fff001fedbd = t309;
    *(uint8_t*)0x7fff001fedbc = t310;
    *(uint8_t*)0x7fff001fedbb = t311;
    *(uint8_t*)0x7fff001fedba = t312;
    *(uint8_t*)0x7fff001fedb9 = t313;
    *(uint64_t*)0x7fff001fedb8 = v4475;

    // 0x1423043fd: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4563;

    // 0x142304512: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4884;

    // 0x14230453b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4925;

    // 0x14230456e: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t314;
    *(uint8_t*)0x7fff001fee1e = t315;
    *(uint8_t*)0x7fff001fee1d = t316;
    *(uint8_t*)0x7fff001fee1c = t317;
    *(uint8_t*)0x7fff001fee1b = t318;
    *(uint8_t*)0x7fff001fee1a = t319;
    *(uint8_t*)0x7fff001fee19 = t320;
    *(uint64_t*)0x7fff001fee18 = v4996;

    // 0x1423045a9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5075;

    // 0x1423045b4: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5088;

    // 0x1423045fe: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142304608: test r8d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142304633: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14230464c: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14230465a: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423046c2: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5500;

    // 0x1423046d8: cmp r8, rsi
    *(bytes<0>*)<sym> = v5500;

    // 0x1423046fb: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142304712: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14230471a: test eax, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14230482c: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142304848: or r14d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t321;

    // 0x142304881: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t322;
    *(uint8_t*)0x7fff001fee26 = t323;
    *(uint8_t*)0x7fff001fee25 = t324;
    *(uint8_t*)0x7fff001fee24 = t325;
    *(uint8_t*)0x7fff001fee23 = t326;
    *(uint8_t*)0x7fff001fee22 = t327;
    *(uint8_t*)0x7fff001fee21 = t328;
    *(uint64_t*)0x7fff001fee20 = v6114;

    // 0x1423048a4: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6155;

    // 0x1423048bc: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t329;
    *(uint8_t*)0x7fff001fee0e = t330;
    *(uint8_t*)0x7fff001fee0d = t331;
    *(uint8_t*)0x7fff001fee0c = t332;
    *(uint8_t*)0x7fff001fee0b = t333;
    *(uint8_t*)0x7fff001fee0a = t334;
    *(uint8_t*)0x7fff001fee09 = t335;
    *(uint64_t*)0x7fff001fee08 = v6176;

    // 0x1423048c6: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t336;
    *(uint8_t*)0x7fff001fee16 = t337;
    *(uint8_t*)0x7fff001fee15 = t338;
    *(uint8_t*)0x7fff001fee14 = t339;
    *(uint8_t*)0x7fff001fee13 = t340;
    *(uint8_t*)0x7fff001fee12 = t341;
    *(uint8_t*)0x7fff001fee11 = t342;
    *(uint64_t*)0x7fff001fee10 = v6197;

    // 0x142304904: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6270;

    // 0x14230492e: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6303;

    // 0x14230494a: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6338;

    // 0x142304962: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6371;

    // 0x14230497a: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6404;

    // 0x1423049ca: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6028;

    // 0x1423049ed: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t343;
    *(uint8_t*)0x7fff001fee46 = t344;
    *(uint8_t*)0x7fff001fee45 = t345;
    *(uint8_t*)0x7fff001fee44 = t346;
    *(uint8_t*)0x7fff001fee43 = t347;
    *(uint8_t*)0x7fff001fee42 = t348;
    *(uint8_t*)0x7fff001fee41 = t349;
    *(uint64_t*)0x7fff001fee40 = v6550;

    // 0x1423049f1: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v6540;

    // 0x142304a69: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6696;

    // 0x142304ab4: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t357;
    *(uint8_t*)0x7fff001fef96 = t358;
    *(uint8_t*)0x7fff001fef95 = t359;
    *(uint8_t*)0x7fff001fef94 = t360;
    *(uint8_t*)0x7fff001fef93 = t361;
    *(uint8_t*)0x7fff001fef92 = t362;
    *(uint8_t*)0x7fff001fef91 = t363;
    *(uint64_t*)0x7fff001fef90 = v6769;

    // 0x142304afc: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t364;
    *(uint8_t*)0x7fff001fef9e = t365;
    *(uint8_t*)0x7fff001fef9d = t366;
    *(uint8_t*)0x7fff001fef9c = t367;
    *(uint8_t*)0x7fff001fef9b = t368;
    *(uint8_t*)0x7fff001fef9a = t369;
    *(uint8_t*)0x7fff001fef99 = t370;
    *(uint64_t*)0x7fff001fef98 = v6856;

    // 0x142304b4a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0xb9;
    *(uint8_t*)0x7fff001fefde = 0xb8;
    *(uint8_t*)0x7fff001fefdd = 0x63;
    *(uint8_t*)0x7fff001fefdc = 0x33;
    *(uint8_t*)0x7fff001fefdb = 0x2f;
    *(uint8_t*)0x7fff001fefda = 0x6;
    *(uint8_t*)0x7fff001fefd9 = 0x9c;
    *(uint64_t*)0x7fff001fefd8 = v6947;

    // 0x142304b6d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x43;
    *(uint8_t*)0x7fff001fefe6 = 0x80;
    *(uint8_t*)0x7fff001fefe5 = 0xf0;
    *(uint8_t*)0x7fff001fefe4 = 0x5;
    *(uint8_t*)0x7fff001fefe3 = 0xf1;
    *(uint8_t*)0x7fff001fefe2 = 0x14;
    *(uint8_t*)0x7fff001fefe1 = 0x51;
    *(uint64_t*)0x7fff001fefe0 = v6974;

    // 0x142304b90: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0xd4;
    *(uint8_t*)0x7fff001fefee = 0xee;
    *(uint8_t*)0x7fff001fefed = 0x61;
    *(uint8_t*)0x7fff001fefec = 0x6f;
    *(uint8_t*)0x7fff001fefeb = 0xa2;
    *(uint8_t*)0x7fff001fefea = 0xe2;
    *(uint8_t*)0x7fff001fefe9 = 0xeb;
    *(uint64_t*)0x7fff001fefe8 = v7001;

    // 0x142304bb1: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t371;
    *(uint8_t*)0x7fff001feff6 = t372;
    *(uint8_t*)0x7fff001feff5 = t373;
    *(uint8_t*)0x7fff001feff4 = t374;
    *(uint8_t*)0x7fff001feff3 = t375;
    *(uint8_t*)0x7fff001feff2 = t376;
    *(uint8_t*)0x7fff001feff1 = t377;
    *(uint64_t*)0x7fff001feff0 = v7036;

    // 0x1403d6d38: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x6d;
    *(uint64_t*)0x7fff001fee38 = 0x1403d6d3d;

    // 0x1403d6d45: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x6d;
    *(uint64_t*)0x7fff001feff8 = 0x1403d6d49;

    // 0x17e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
