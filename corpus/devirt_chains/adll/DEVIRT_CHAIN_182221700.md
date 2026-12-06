# Devirtualized pseudocode — chain adll_182221700

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x182221700` |
| seed | `0xad3557b5bbb00790` |
| insns_emulated | `1028` |
| expected_insns | `937` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 920 |
| raw mem_writes | 1104 |
| stmts after lifting | 2024 |
| constant-only writes before fold | 1248 |
| constant-only writes after fold  | 1248 |
| byte-stores coalesced | 109 |
| stmts killed by DCE | 668 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x59bf5056779c0636
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2917 + v2059)
    t2 = (v2924 - v4041)
    t3 = (v4058 + v4048)
    t4 = (v4178 - v4174)
    t5 = (v4153 - v4174)
    t6 = (v4192 - v4188)
    t7 = (v4174 + v4210)
    t8 = (v4229 + v4188)
    t9 = (v4642 + v2831)
   t10 = (v4716 + v4677)
   t11 = (v4736 ^ v4732)
   t12 = (v4738 * v4732)
   t13 = (v4749 >> 0x3c)
   t14 = (v4758 >> 0x20)
   t15 = (v4760 >> (zext<64>(extract<7:0>(v4751)) & 0x3f))
   t16 = (v4767 ^ v4745)
   t17 = (v4786 * v4732)
   t18 = (v4799 ^ v4797)
   t19 = (v4801 * v4797)
   t20 = (v4812 >> 0x3c)
   t21 = (v4821 >> 0x20)
   t22 = (v4823 >> (zext<64>(extract<7:0>(v4814)) & 0x3f))
   t23 = (v4830 ^ v4808)
   t24 = (v4837 * v4797)
   t25 = (v4844 ^ v4793)
   t26 = (v4857 ^ v4855)
   t27 = (v4859 * v4855)
   t28 = (v4870 >> 0x3c)
   t29 = (v4879 >> 0x20)
   t30 = (v4881 >> (zext<64>(extract<7:0>(v4872)) & 0x3f))
   t31 = (v4895 + v4848)
   t32 = (v4888 ^ v4866)
   t33 = (v4905 * v4855)
   t34 = (v4912 ^ v4793)
   t35 = (v4923 ^ v4916)
   t36 = concat(0x0, ((v4937 == 0) ? 0x1 : 0x0))
   t37 = (v4950 ^ v4948)
   t38 = (v4952 * v4948)
   t39 = (v4963 >> 0x3c)
   t40 = (v4972 >> 0x20)
   t41 = (v4974 >> (zext<64>(extract<7:0>(v4965)) & 0x3f))
   t42 = (v4981 ^ v4959)
   t43 = (v5001 * v4948)
   t44 = (v5008 ^ v4793)
   t45 = (v5019 ^ v5012)
   t46 = concat(0x0, ((v5033 == 0) ? 0x1 : 0x0))
   t47 = (v5028 | v4932)
   t48 = concat(0x0, ((v5056 == 1) ? 0x1 : 0x0))
   t49 = (v4734 ^ v5060)
   t50 = (v5062 * v5060)
   t51 = (v5073 >> 0x3c)
   t52 = (v5082 >> 0x20)
   t53 = (v5084 >> (zext<64>(extract<7:0>(v5075)) & 0x3f))
   t54 = (v5091 ^ v5069)
   t55 = (v5111 * v5060)
   t56 = (v5118 ^ v4793)
   t57 = concat(0x0, ((v5144 == 0) ? 0x1 : 0x0))
   t58 = concat(0x0, ((v5144 == 1) ? 0x1 : 0x0))
   t59 = zext<?>(v5159)
   t60 = (v4897 * v5167)
   t61 = (v5417 - v5389)
   t62 = (v5427 + v5389)
   t63 = (v5635 - v5627)
   t64 = (v5645 + v5637)
   t65 = (v5943 - v5659)
   t66 = (v6044 - v5659)
   t67 = (v6051 - v5966)
   t68 = (v6067 + v6059)
   t69 = (v6281 + v5659)
   t70 = (v6291 - v6283)
   t71 = (v6495 - v5659)
   t72 = (v6497 - v5966)
   t73 = (v6529 + v6521)
   t74 = (v6283 + v2790)
   t75 = (v6555 + v6547)
   t76 = (v6599 - v2818)
   t77 = zext<?>(v6644)
   t78 = zext<?>(v6647)
   t79 = zext<?>(v6657)
   t80 = zext<?>(v6660)
   t81 = zext<?>(v6668)
   t82 = zext<?>(v6685)
   t83 = (v6704 * v6706)
   t84 = (v6712 + v6708)
   t85 = (v6708 - v6722)
   t86 = (v6745 + v6737)
   t87 = (v6780 + v6772)
   t88 = (v6772 - v6792)
   t89 = (v6815 + v6807)
   t90 = (v6849 - v4056)
   t91 = (v6859 + v6851)
   t92 = (v6869 * v6861)
   t93 = (v6877 - v6873)
   t94 = (v6887 + v6873)
   t95 = (v6930 * v6871)
   t96 = (v6932 * v6922)
   t97 = (v6903 + v6938)
   t98 = (v6950 - v6942)
   t99 = (v6960 + v6952)
  t100 = (v6938 + v6970)
  t101 = (v6922 - v6974)
  t102 = (v6861 - v6893)
  t103 = (v7006 - v6942)
  t104 = (v7008 - v6970)
  t105 = (v7032 + v7024)
  t106 = (v7042 - v6893)
  t107 = (v7088 | v6686)
  t108 = (v7102 * v7095)
  t109 = (v7104 + v2818)
  t110 = -(v7142)
  t111 = (v7146 * v7095)
  t112 = (v7154 + v7142)
  t113 = (v7205 + v7197)
  t114 = (v7227 + v7219)
  t115 = (v7252 - v6893)
  t116 = (v6893 + v4210)
  t117 = (v7270 - v7286)
  t118 = (v7278 + v7286)
  t119 = (v7331 - v7329)
  t120 = (v7333 * v7095)
  t121 = (v7341 + v7329)
  t122 = (v7364 - v6942)
  t123 = (v7366 - v6970)
  t124 = (v7382 - v7075)
  t125 = (v7400 + v7398)
  t126 = (v6970 + v6942)
  t127 = (v7422 + v7075)
  t128 = (v7438 + v7430)
  t129 = (v6934 + v2911)
  t130 = (v7506 + v6722)
  t131 = (v7522 + v6792)
  t132 = (v7562 + v7554)
  t133 = (v7564 + v6571)
  t134 = (v7726 * v7724)
  t135 = (v7732 >> 0x20)
  t136 = (v7741 >> 0x3c)
  t137 = (v7734 >> (zext<64>(extract<7:0>(v7743)) & 0x3f))
  t138 = (v7750 ^ v7728)
  t139 = (v7757 * v7724)
  t140 = (v7764 ^ v7616)
  t141 = (v7775 * v7768)
  t142 = (v7781 ^ v7777)
  t143 = (v7768 * v7798)
  t144 = (v7804 ^ v7800)
  t145 = (v7823 * v7722)
  t146 = extract<127:64>((zext<?>(v7823) * zext<?>(v7722)))
  t147 = extract<63:0>(bvudiv(concat(v7826, v7825), zext<?>(v7626)))
  t148 = extract<63:0>(bvurem(concat(v7826, v7825), zext<?>(v7626)))
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2055)
  t157 = extract<55:48>(v2055)
  t158 = extract<47:40>(v2055)
  t159 = extract<39:32>(v2055)
  t160 = extract<31:24>(v2055)
  t161 = extract<23:16>(v2055)
  t162 = extract<15:8>(v2055)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2053)
  t171 = extract<55:48>(v2053)
  t172 = extract<47:40>(v2053)
  t173 = extract<39:32>(v2053)
  t174 = extract<31:24>(v2053)
  t175 = extract<23:16>(v2053)
  t176 = extract<15:8>(v2053)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2059)
  t192 = extract<55:48>(v2059)
  t193 = extract<47:40>(v2059)
  t194 = extract<39:32>(v2059)
  t195 = extract<31:24>(v2059)
  t196 = extract<23:16>(v2059)
  t197 = extract<15:8>(v2059)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2057)
  t206 = extract<55:48>(v2057)
  t207 = extract<47:40>(v2057)
  t208 = extract<39:32>(v2057)
  t209 = extract<31:24>(v2057)
  t210 = extract<23:16>(v2057)
  t211 = extract<15:8>(v2057)
  t212 = extract<63:56>(v2048)
  t213 = extract<55:48>(v2048)
  t214 = extract<47:40>(v2048)
  t215 = extract<39:32>(v2048)
  t216 = extract<31:24>(v2048)
  t217 = extract<23:16>(v2048)
  t218 = extract<15:8>(v2048)
  t219 = extract<63:56>(v2051)
  t220 = extract<55:48>(v2051)
  t221 = extract<47:40>(v2051)
  t222 = extract<39:32>(v2051)
  t223 = extract<31:24>(v2051)
  t224 = extract<23:16>(v2051)
  t225 = extract<15:8>(v2051)
  t226 = extract<63:56>(v2818)
  t227 = extract<55:48>(v2818)
  t228 = extract<47:40>(v2818)
  t229 = extract<39:32>(v2818)
  t230 = extract<31:24>(v2818)
  t231 = extract<23:16>(v2818)
  t232 = extract<15:8>(v2818)
  t233 = extract<63:56>(v2831)
  t234 = extract<55:48>(v2831)
  t235 = extract<47:40>(v2831)
  t236 = extract<39:32>(v2831)
  t237 = extract<31:24>(v2831)
  t238 = extract<23:16>(v2831)
  t239 = extract<15:8>(v2831)
  t240 = extract<63:56>(v2846)
  t241 = extract<55:48>(v2846)
  t242 = extract<47:40>(v2846)
  t243 = extract<39:32>(v2846)
  t244 = extract<31:24>(v2846)
  t245 = extract<23:16>(v2846)
  t246 = extract<15:8>(v2846)
  t247 = extract<63:56>(v2859)
  t248 = extract<55:48>(v2859)
  t249 = extract<47:40>(v2859)
  t250 = extract<39:32>(v2859)
  t251 = extract<31:24>(v2859)
  t252 = extract<23:16>(v2859)
  t253 = extract<15:8>(v2859)
  t254 = extract<63:56>(v2872)
  t255 = extract<55:48>(v2872)
  t256 = extract<47:40>(v2872)
  t257 = extract<39:32>(v2872)
  t258 = extract<31:24>(v2872)
  t259 = extract<23:16>(v2872)
  t260 = extract<15:8>(v2872)
  t261 = extract<63:56>(v2885)
  t262 = extract<55:48>(v2885)
  t263 = extract<47:40>(v2885)
  t264 = extract<39:32>(v2885)
  t265 = extract<31:24>(v2885)
  t266 = extract<23:16>(v2885)
  t267 = extract<15:8>(v2885)
  t268 = extract<63:56>(v4060)
  t269 = extract<55:48>(v4060)
  t270 = extract<47:40>(v4060)
  t271 = extract<39:32>(v4060)
  t272 = extract<31:24>(v4060)
  t273 = extract<23:16>(v4060)
  t274 = extract<15:8>(v4060)
  t275 = extract<31:0>(v4939)
  t276 = extract<63:56>(v4249)
  t277 = extract<55:48>(v4249)
  t278 = extract<47:40>(v4249)
  t279 = extract<39:32>(v4249)
  t280 = extract<31:24>(v4249)
  t281 = extract<23:16>(v4249)
  t282 = extract<15:8>(v4249)
  t283 = extract<31:0>(v5035)
  t284 = (v5122 - v5129)
  t285 = extract<31:0>(v5146)
  t286 = (extract<31:0>(v5157) & extract<31:0>(v5058))
  t287 = extract<63:56>(v5160)
  t288 = extract<55:48>(v5160)
  t289 = extract<47:40>(v5160)
  t290 = extract<39:32>(v5160)
  t291 = extract<31:24>(v5159)
  t292 = extract<23:16>(v5159)
  t293 = extract<15:8>(v5159)
  t294 = extract<63:56>(v6571)
  t295 = extract<55:48>(v6571)
  t296 = extract<47:40>(v6571)
  t297 = extract<39:32>(v6571)
  t298 = extract<31:24>(v6571)
  t299 = extract<23:16>(v6571)
  t300 = extract<15:8>(v6571)
  t301 = extract<63:56>(v6601)
  t302 = extract<55:48>(v6601)
  t303 = extract<47:40>(v6601)
  t304 = extract<39:32>(v6601)
  t305 = extract<31:24>(v6601)
  t306 = extract<23:16>(v6601)
  t307 = extract<15:8>(v6601)
  t308 = (v6644 | extract<31:0>(v5035))
  t309 = (v6657 | 0x1)
  t310 = (v6647 | v6660)
  t311 = (0x1 & v6668)
  t312 = extract<63:56>(v6686)
  t313 = extract<55:48>(v6686)
  t314 = extract<47:40>(v6686)
  t315 = extract<39:32>(v6686)
  t316 = extract<31:24>(v6685)
  t317 = extract<23:16>(v6685)
  t318 = extract<15:8>(v6685)
  t319 = extract<63:56>(v6722)
  t320 = extract<55:48>(v6722)
  t321 = extract<47:40>(v6722)
  t322 = extract<39:32>(v6722)
  t323 = extract<31:24>(v6722)
  t324 = extract<23:16>(v6722)
  t325 = extract<15:8>(v6722)
  t326 = extract<63:56>(v6792)
  t327 = extract<55:48>(v6792)
  t328 = extract<47:40>(v6792)
  t329 = extract<39:32>(v6792)
  t330 = extract<31:24>(v6792)
  t331 = extract<23:16>(v6792)
  t332 = extract<15:8>(v6792)
  t333 = extract<63:56>(v7060)
  t334 = extract<55:48>(v7060)
  t335 = extract<47:40>(v7060)
  t336 = extract<39:32>(v7060)
  t337 = extract<31:24>(v7060)
  t338 = extract<23:16>(v7060)
  t339 = extract<15:8>(v7060)
  t340 = extract<63:56>(v7118)
  t341 = extract<55:48>(v7118)
  t342 = extract<47:40>(v7118)
  t343 = extract<39:32>(v7118)
  t344 = extract<31:24>(v7118)
  t345 = extract<23:16>(v7118)
  t346 = extract<15:8>(v7118)
  t347 = extract<63:56>(v7108)
  t348 = extract<55:48>(v7108)
  t349 = extract<47:40>(v7108)
  t350 = extract<39:32>(v7108)
  t351 = extract<31:24>(v7108)
  t352 = extract<23:16>(v7108)
  t353 = extract<15:8>(v7108)
  t354 = extract<63:56>(v7158)
  t355 = extract<55:48>(v7158)
  t356 = extract<47:40>(v7158)
  t357 = extract<39:32>(v7158)
  t358 = extract<31:24>(v7158)
  t359 = extract<23:16>(v7158)
  t360 = extract<15:8>(v7158)
  t361 = extract<63:56>(v7308)
  t362 = extract<55:48>(v7308)
  t363 = extract<47:40>(v7308)
  t364 = extract<39:32>(v7308)
  t365 = extract<31:24>(v7308)
  t366 = extract<23:16>(v7308)
  t367 = extract<15:8>(v7308)
  t368 = extract<63:56>(v7345)
  t369 = extract<55:48>(v7345)
  t370 = extract<47:40>(v7345)
  t371 = extract<39:32>(v7345)
  t372 = extract<31:24>(v7345)
  t373 = extract<23:16>(v7345)
  t374 = extract<15:8>(v7345)
  t375 = extract<63:56>(v7448)
  t376 = extract<55:48>(v7448)
  t377 = extract<47:40>(v7448)
  t378 = extract<39:32>(v7448)
  t379 = extract<31:24>(v7448)
  t380 = extract<23:16>(v7448)
  t381 = extract<15:8>(v7448)
  t382 = extract<63:56>(v7652)
  t383 = extract<55:48>(v7652)
  t384 = extract<47:40>(v7652)
  t385 = extract<39:32>(v7652)
  t386 = extract<31:24>(v7652)
  t387 = extract<23:16>(v7652)
  t388 = extract<15:8>(v7652)
  t389 = extract<63:56>(v7642)
  t390 = extract<55:48>(v7642)
  t391 = extract<47:40>(v7642)
  t392 = extract<39:32>(v7642)
  t393 = extract<31:24>(v7642)
  t394 = extract<23:16>(v7642)
  t395 = extract<15:8>(v7642)
  t396 = extract<63:56>(v7608)
  t397 = extract<55:48>(v7608)
  t398 = extract<47:40>(v7608)
  t399 = extract<39:32>(v7608)
  t400 = extract<31:24>(v7608)
  t401 = extract<23:16>(v7608)
  t402 = extract<15:8>(v7608)
  t403 = (v7664 & v7783)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x1800c861d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18223dac7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18223dad0: mov r8, qword ptr [r12 + 8]
    r8 = v2056;

    // 0x18223dadf: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x18223dae9: mov r13, qword ptr [r12 + 0x38]
    r13 = v2053;

    // 0x18223daf3: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x18223daf8: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x18223db05: mov rcx, qword ptr [r12 + 0x130]
    rcx = v2057;

    // 0x18223db12: mov rcx, qword ptr [r12 + 0x160]
    rcx = v2048;

    // 0x18223db22: mov rcx, qword ptr [r12 + 0x168]
    rcx = v2051;

    // 0x18223db32: mov rcx, qword ptr [r12 + 0x188]
    rcx = v2598;

    // 0x18223db42: mov r14, qword ptr [r12 + 0x190]
    r14 = v2652;

    // 0x18223db4a: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x18223db5f: add rcx, qword ptr [r12 + 0xd8]
    rcx = t1;

    // 0x18223db7e: mov r10, r11
    r10 = v2932;

    // 0x18223db98: or r9, r10
    r9 = v2949;

    // 0x18223db9b: mov rsi, r11
    rsi = v2932;

    // 0x18223dbbd: or rdx, rsi
    rdx = v3038;

    // 0x18223dbf7: mov rsi, r11
    rsi = v2932;

    // 0x18223dc09: or rsi, r10
    rsi = v3098;

    // 0x18223dc13: add rsi, rdx
    rsi = v3054;

    // 0x18223dc2a: mov rbp, r10
    rbp = v3181;

    // 0x18223dc37: mov r10, r11
    r10 = v2932;

    // 0x18223dc4a: mov rdx, r10
    rdx = v3220;

    // 0x18223dc51: or r15, rdx
    r15 = v3187;

    // 0x18223dc54: mov rdx, r11
    rdx = v2932;

    // 0x18223dc88: or rdx, r12
    rdx = v3297;

    // 0x18223dc8b: mov r15, r11
    r15 = v2932;

    // 0x18223dcab: btr rdx, 0x3f
    rdx = v3318;

    // 0x18223dcb3: add rdx, r10
    rdx = v3359;

    // 0x18223dcd3: mov r10, r11
    r10 = v2932;

    // 0x18223dce5: mov r15, r10
    r15 = v3441;

    // 0x18223dcec: or rax, r15
    rax = v3408;

    // 0x18223dcef: mov r15, r11
    r15 = v2932;

    // 0x18223dd1e: add r10, rax
    r10 = v3509;

    // 0x18223dd21: lea rax, [rsi + rdx]
    rax = v3156;

    // 0x18223dd25: sub r10, rdx
    r10 = v3524;

    // 0x18223dd52: imul rdx, r9
    rdx = v3570;

    // 0x18223dd76: imul rbx, rbp
    rbx = v3609;

    // 0x18223ddb1: add rsi, r15
    rsi = v3674;

    // 0x18223ddee: imul rax, r9
    rax = v3748;

    // 0x18223de12: imul rsi, rbp
    rsi = v3787;

    // 0x18223de52: add rax, r10
    rax = v3855;

    // 0x18223de82: imul r8, r9
    r8 = v3914;

    // 0x18223dea6: imul rdx, rbp
    rdx = v3953;

    // 0x18223dedc: add r8, rsi
    r8 = v4019;

    // 0x18223deec: sub rcx, rax
    rcx = t2;

    // 0x18223deef: mov r10, rax
    r10 = v4041;

    // 0x18223defc: add rax, rcx
    rax = t3;

    // 0x18223deff: mov rsi, rax
    rsi = v4060;

    // 0x18223df27: mov rdx, rcx
    rdx = v4100;

    // 0x18223df3f: mov rbx, r10
    rbx = v4056;

    // 0x18223df5f: mov r10, rsi
    r10 = v4068;

    // 0x18223df62: imul r10, r9
    r10 = v4172;

    // 0x18223df66: mov rax, rdx
    rax = v4108;

    // 0x18223df69: sub rax, r10
    rax = t4;

    // 0x18223df6c: imul rax, rbp
    rax = v4180;

    // 0x18223df70: sub rcx, r10
    rcx = t5;

    // 0x18223df73: sub rcx, rax
    rcx = t6;

    // 0x18223df8b: add r10, rdx
    r10 = t7;

    // 0x18223df8e: add r10, rax
    r10 = t8;

    // 0x18223df95: add r10, rcx
    r10 = v4237;

    // 0x18223dfc2: imul rbx, r9
    rbx = v4285;

    // 0x18223dfe6: imul rcx, rbp
    rcx = v4324;

    // 0x18223e014: add rbx, rdx
    rbx = v4379;

    // 0x18223e041: imul rax, r9
    rax = v4427;

    // 0x18223e045: mov rsi, r9
    rsi = v3092;

    // 0x18223e075: imul rdx, rbp
    rdx = v4490;

    // 0x18223e0b2: mov r14, r12
    r14 = v3406;

    // 0x18223e0b9: add r9, r15
    r9 = v4558;

    // 0x18223e0ee: imul r15, rsi
    r15 = v4630;

    // 0x18223e112: imul rcx, rbp
    rcx = v4669;

    // 0x18223e136: add r15, r13
    r15 = t9;

    // 0x18223e139: add r15, rcx
    r15 = t10;

    // 0x18223e146: mov rsi, qword ptr [rsp + 8]
    rsi = v2859;

    // 0x18223e14b: mov rbp, rsi
    rbp = v4734;

    // 0x18223e14e: xor rbp, r12
    rbp = t11;

    // 0x18223e151: imul rbp, r12
    rbp = t12;

    // 0x18223e155: mov rcx, rbp
    rcx = v4745;

    // 0x18223e158: shr rcx, 0x3c
    rcx = t13;

    // 0x18223e15c: mov rax, rbp
    rax = v4745;

    // 0x18223e15f: shr rax, 0x20
    rax = t14;

    // 0x18223e163: shr rax, cl
    rax = t15;

    // 0x18223e16a: add r15, rdx
    r15 = v4724;

    // 0x18223e16d: xor rax, rbp
    rax = t16;

    // 0x18223e170: imul rax, r12
    rax = t17;

    // 0x18223e17e: mov r12, rsi
    r12 = v4734;

    // 0x18223e181: xor r12, rdx
    r12 = t18;

    // 0x18223e184: imul r12, rdx
    r12 = t19;

    // 0x18223e188: mov rcx, r12
    rcx = v4808;

    // 0x18223e18b: shr rcx, 0x3c
    rcx = t20;

    // 0x18223e18f: mov rbp, r12
    rbp = v4808;

    // 0x18223e192: shr rbp, 0x20
    rbp = t21;

    // 0x18223e196: shr rbp, cl
    rbp = t22;

    // 0x18223e199: xor rbp, r12
    rbp = t23;

    // 0x18223e19c: imul rbp, rdx
    rbp = t24;

    // 0x18223e1a0: xor rbp, rax
    rbp = t25;

    // 0x18223e1ad: mov r13, rsi
    r13 = v4734;

    // 0x18223e1b0: xor r13, r12
    r13 = t26;

    // 0x18223e1b3: imul r13, r12
    r13 = t27;

    // 0x18223e1b7: mov rcx, r13
    rcx = v4866;

    // 0x18223e1ba: shr rcx, 0x3c
    rcx = t28;

    // 0x18223e1be: mov r14, r13
    r14 = v4866;

    // 0x18223e1c1: shr r14, 0x20
    r14 = t29;

    // 0x18223e1c5: shr r14, cl
    r14 = t30;

    // 0x18223e1d2: add rdx, rbp
    rdx = t31;

    // 0x18223e1d5: xor r14, r13
    r14 = t32;

    // 0x18223e1d8: imul r14, r12
    r14 = t33;

    // 0x18223e1dc: xor r14, rax
    r14 = t34;

    // 0x18223e1eb: xor r12, r14
    r12 = t35;

    // 0x18223e1ee: setne cl
    rcx = t36;

    // 0x18223e1ff: mov r13, rsi
    r13 = v4734;

    // 0x18223e202: xor r13, r14
    r13 = t37;

    // 0x18223e205: imul r13, r14
    r13 = t38;

    // 0x18223e209: mov rcx, r13
    rcx = v4959;

    // 0x18223e20c: shr rcx, 0x3c
    rcx = t39;

    // 0x18223e210: mov rbp, r13
    rbp = v4959;

    // 0x18223e213: shr rbp, 0x20
    rbp = t40;

    // 0x18223e217: shr rbp, cl
    rbp = t41;

    // 0x18223e228: xor rbp, r13
    rbp = t42;

    // 0x18223e22b: imul rbp, r14
    rbp = t43;

    // 0x18223e22f: xor rbp, rax
    rbp = t44;

    // 0x18223e23e: xor rcx, rbp
    rcx = t45;

    // 0x18223e241: setne dil
    rdi = t46;

    // 0x18223e24c: or rcx, r12
    rcx = t47;

    // 0x18223e24f: sete r8b
    r8 = t48;

    // 0x18223e25d: xor rsi, r10
    rsi = t49;

    // 0x18223e260: imul rsi, r10
    rsi = t50;

    // 0x18223e264: mov rcx, rsi
    rcx = v5069;

    // 0x18223e267: shr rcx, 0x3c
    rcx = t51;

    // 0x18223e26b: mov r14, rsi
    r14 = v5069;

    // 0x18223e26e: shr r14, 0x20
    r14 = t52;

    // 0x18223e272: shr r14, cl
    r14 = t53;

    // 0x18223e283: xor r14, rsi
    r14 = t54;

    // 0x18223e286: imul r14, r10
    r14 = t55;

    // 0x18223e28a: xor r14, rax
    r14 = t56;

    // 0x18223e29c: setne cl
    rcx = t57;

    // 0x18223e2a8: sete al
    rax = t58;

    // 0x18223e2ab: and eax, r8d
    rax = t59;

    // 0x18223e2ae: mov rdi, rax
    rdi = v5160;

    // 0x18223e2c3: mov r8, r11
    r8 = v2932;

    // 0x18223e2c6: xor r8, rax
    r8 = v5180;

    // 0x18223e2cd: mov rcx, r8
    rcx = v5191;

    // 0x18223e2d4: mov rsi, r8
    rsi = v5191;

    // 0x18223e2eb: mov r10, r11
    r10 = v2932;

    // 0x18223e2ee: xor r10, r8
    r10 = v5227;

    // 0x18223e2f5: mov rcx, r10
    rcx = v5238;

    // 0x18223e2fc: mov rbx, r10
    rbx = v5238;

    // 0x18223e31e: mov r8, r11
    r8 = v2932;

    // 0x18223e321: xor r8, rax
    r8 = v5289;

    // 0x18223e328: mov rcx, r8
    rcx = v5300;

    // 0x18223e32f: mov r10, r8
    r10 = v5300;

    // 0x18223e346: mov r9, rcx
    r9 = v5331;

    // 0x18223e36a: imul rdx, rdi
    rdx = t60;

    // 0x18223e36e: mov r12, qword ptr [rsp + 0x80]
    r12 = v2913;

    // 0x18223e379: mov rdi, qword ptr [rsp + 0x40]
    rdi = v3092;

    // 0x18223e392: sub rax, rdx
    rax = t61;

    // 0x18223e395: imul rax, rcx
    rax = v5419;

    // 0x18223e399: mov rcx, r9
    rcx = v5338;

    // 0x18223e3ac: mov r10, r11
    r10 = v2932;

    // 0x18223e3af: xor r10, r8
    r10 = v5442;

    // 0x18223e3b6: mov rcx, r10
    rcx = v5453;

    // 0x18223e3bd: mov r14, r10
    r14 = v5453;

    // 0x18223e3ce: mov rcx, rdi
    rcx = v5397;

    // 0x18223e3f1: mov rbx, rdi
    rbx = v5536;

    // 0x18223e402: xor r11, r9
    r11 = v5542;

    // 0x18223e409: mov rcx, r11
    rcx = v5551;

    // 0x18223e410: mov rdi, r11
    rdi = v5551;

    // 0x18223e431: add rax, rdx
    rax = t62;

    // 0x18223e434: mov rcx, rdi
    rcx = v5609;

    // 0x18223e437: sub rcx, rax
    rcx = t63;

    // 0x18223e444: add r10, rcx
    r10 = t64;

    // 0x18223e44b: add r10, rax
    r10 = v5627;

    // 0x18223e458: mov r8, qword ptr [rsp + 0x10]
    r8 = v2805;

    // 0x18223e45d: mov rsi, r8
    rsi = v5669;

    // 0x18223e467: mov rcx, rsi
    rcx = v5680;

    // 0x18223e46e: mov rax, rsi
    rax = v5680;

    // 0x18223e475: shr rax, cl
    rax = v5695;

    // 0x18223e485: mov rdi, r8
    rdi = v5669;

    // 0x18223e488: mov r9, r8
    r9 = v5669;

    // 0x18223e492: mov rcx, rdi
    rcx = v5729;

    // 0x18223e499: mov r8, rdi
    r8 = v5729;

    // 0x18223e4bb: mov rsi, r9
    rsi = v5720;

    // 0x18223e4c5: mov rcx, rsi
    rcx = v5791;

    // 0x18223e4cc: mov rdi, rsi
    rdi = v5791;

    // 0x18223e507: mov rdi, r9
    rdi = v5720;

    // 0x18223e511: mov rcx, rdi
    rcx = v5874;

    // 0x18223e518: mov r8, rdi
    r8 = v5874;

    // 0x18223e539: mov rdi, qword ptr [rsp + 0x28]
    rdi = v3183;

    // 0x18223e540: mov r11, r12
    r11 = v5393;

    // 0x18223e550: sub r8, r10
    r8 = t65;

    // 0x18223e55f: imul r8, rsi
    r8 = v5945;

    // 0x18223e577: mov rsi, r9
    rsi = v5720;

    // 0x18223e581: mov rcx, rsi
    rcx = v6004;

    // 0x18223e588: mov rdi, rsi
    rdi = v6004;

    // 0x18223e59c: sub rdi, r10
    rdi = t66;

    // 0x18223e59f: sub rdi, r8
    rdi = t67;

    // 0x18223e5ac: add r14, rdi
    r14 = t68;

    // 0x18223e5af: mov rax, qword ptr [rsp + 0x30]
    rax = v2831;

    // 0x18223e5b4: mov r13, qword ptr [rax]
    r13 = v3867;

    // 0x18223e5c1: mov rsi, r13
    rsi = v6079;

    // 0x18223e5cb: mov rcx, rsi
    rcx = v6092;

    // 0x18223e5d2: mov rax, rsi
    rax = v6092;

    // 0x18223e5e9: mov rdi, r13
    rdi = v6079;

    // 0x18223e5f3: mov rcx, rdi
    rcx = v6139;

    // 0x18223e5fa: mov r9, rdi
    r9 = v6139;

    // 0x18223e61c: mov rsi, r13
    rsi = v6079;

    // 0x18223e626: mov rcx, rsi
    rcx = v6201;

    // 0x18223e62d: mov rdi, rsi
    rdi = v6201;

    // 0x18223e662: mov r12, qword ptr [rsp]
    r12 = v3406;

    // 0x18223e669: lea rdi, [r8 + r14]
    rdi = v5966;

    // 0x18223e66d: add rdi, r10
    rdi = t69;

    // 0x18223e67a: sub rdx, rdi
    rdx = t70;

    // 0x18223e69e: mov r12, r13
    r12 = v6079;

    // 0x18223e6ad: mov rcx, r13
    rcx = v6356;

    // 0x18223e6b4: mov rbp, r13
    rbp = v6356;

    // 0x18223e6f0: mov r13, r12
    r13 = v6336;

    // 0x18223e6fa: mov rcx, r13
    rcx = v6437;

    // 0x18223e701: mov r12, r13
    r12 = v6437;

    // 0x18223e71d: mov rax, r12
    rax = v6477;

    // 0x18223e720: sub rax, r10
    rax = t71;

    // 0x18223e723: sub rax, r8
    rax = t72;

    // 0x18223e726: sub rax, r14
    rax = v6505;

    // 0x18223e729: sub rax, rdx
    rax = v6513;

    // 0x18223e736: add rcx, rax
    rcx = t73;

    // 0x18223e739: add rdi, qword ptr [rsp + 0x78]
    rdi = t74;

    // 0x18223e73e: add rdi, rdx
    rdi = v6539;

    // 0x18223e74b: add rax, rdi
    rax = t75;

    // 0x18223e752: mov r13, r9
    r13 = v6419;

    // 0x18223e755: add rax, rcx
    rax = v6557;

    // 0x18223e75c: mov rax, qword ptr [rsp + 0x90]
    rax = v5518;

    // 0x18223e769: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2805;

    // 0x18223e76e: sub rcx, qword ptr [rsp + 0x70]
    rcx = t76;

    // 0x18223e793: mov ecx, dword ptr [rsp + 0x50]
    rcx = t77;

    // 0x18223e797: or ecx, dword ptr [rsp + 0x48]
    rcx = t78;

    // 0x18223e79b: mov rdi, qword ptr [rsp + 0x98]
    rdi = v5399;

    // 0x18223e7a3: mov edx, dword ptr [rsp + 0x38]
    rdx = t79;

    // 0x18223e7a7: or edx, edi
    rdx = t80;

    // 0x18223e7a9: or ecx, edx
    rcx = t81;

    // 0x18223e7b2: and eax, ecx
    rax = t82;

    // 0x18223e7c3: mov rdx, qword ptr [rsp + 0xa8]
    rdx = v5160;

    // 0x18223e7cb: imul rax, rdx
    rax = t83;

    // 0x18223e7d9: add rcx, rax
    rcx = t84;

    // 0x18223e7dc: imul rcx, rdi
    rcx = v6714;

    // 0x18223e7e5: sub rax, rcx
    rax = t85;

    // 0x18223e7f2: add rcx, rax
    rcx = t86;

    // 0x18223e7f5: mov r12, qword ptr [rsp + 0x40]
    r12 = v5580;

    // 0x18223e803: sub rax, rcx
    rax = v6737;

    // 0x18223e810: add rcx, rax
    rcx = t87;

    // 0x18223e813: mov rsi, qword ptr [rsp + 0xa0]
    rsi = v5953;

    // 0x18223e81b: imul rcx, rsi
    rcx = v6782;

    // 0x18223e824: sub rax, rcx
    rax = t88;

    // 0x18223e831: add rbp, rax
    rbp = t89;

    // 0x18223e83d: mov rcx, rbx
    rcx = v5986;

    // 0x18223e840: or rcx, rsi
    rcx = v6790;

    // 0x18223e843: mov rsi, qword ptr [rsp + 0xf0]
    rsi = v2872;

    // 0x18223e84b: sub rsi, qword ptr [rsp + 0xb8]
    rsi = t90;

    // 0x18223e85d: add r9, rsi
    r9 = t91;

    // 0x18223e860: mov rsi, rdx
    rsi = v6706;

    // 0x18223e863: mov r8, rdx
    r8 = v6706;

    // 0x18223e866: imul rsi, r9
    rsi = t92;

    // 0x18223e86a: mov rdx, qword ptr [rsp + 0xc0]
    rdx = v4060;

    // 0x18223e872: sub rdx, rsi
    rdx = t93;

    // 0x18223e875: imul rdx, rdi
    rdx = v6879;

    // 0x18223e879: mov r14, rdi
    r14 = v6655;

    // 0x18223e87c: add rdx, rsi
    rdx = t94;

    // 0x18223e88c: mov rdi, qword ptr [rsp + 0xf8]
    rdi = v2898;

    // 0x18223e8ae: mov rdi, r8
    rdi = v6871;

    // 0x18223e8b1: imul r10, r8
    r10 = t95;

    // 0x18223e8b5: imul rdi, r11
    rdi = t96;

    // 0x18223e8b9: add r15, rdi
    r15 = t97;

    // 0x18223e8bc: mov rbx, qword ptr [rsp + 0xe0]
    rbx = v3720;

    // 0x18223e8c4: sub rbx, r15
    rbx = t98;

    // 0x18223e8d1: add r8, rbx
    r8 = t99;

    // 0x18223e8d4: imul r8, r14
    r8 = v6962;

    // 0x18223e8d8: add rdi, r8
    rdi = t100;

    // 0x18223e8db: sub r11, rdi
    r11 = t101;

    // 0x18223e8de: sub r9, rdx
    r9 = t102;

    // 0x18223e8e9: mov rsi, qword ptr [rsp + 0xb0]
    rsi = v4462;

    // 0x18223e8f1: sub rsi, r15
    rsi = t103;

    // 0x18223e8f4: sub rsi, r8
    rsi = t104;

    // 0x18223e8f7: sub rsi, r11
    rsi = v7016;

    // 0x18223e904: add r12, rsi
    r12 = t105;

    // 0x18223e907: mov rsi, qword ptr [rsp + 0x60]
    rsi = v4100;

    // 0x18223e90c: sub rsi, rdx
    rsi = t106;

    // 0x18223e90f: sub rsi, r9
    rsi = v7044;

    // 0x18223e912: imul rsi, rcx
    rsi = v7052;

    // 0x18223e91b: imul r12, rcx
    r12 = v7034;

    // 0x18223e91f: mov rsi, qword ptr [rsp + 0x28]
    rsi = v6301;

    // 0x18223e924: or rcx, rsi
    rcx = v6842;

    // 0x18223e927: or rcx, r13
    rcx = v7081;

    // 0x18223e92a: or rcx, qword ptr [rsp + 0x58]
    rcx = t107;

    // 0x18223e92f: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6601;

    // 0x18223e934: imul rbx, rcx
    rbx = t108;

    // 0x18223e938: add rbx, qword ptr [rsp + 0x70]
    rbx = t109;

    // 0x18223e93d: mov r14, qword ptr [rsp + 0x68]
    r14 = v2673;

    // 0x18223e942: mov rdi, qword ptr [rsp]
    rdi = v6571;

    // 0x18223e94d: mov rbx, qword ptr [rsp + 0x100]
    rbx = v2846;

    // 0x18223e955: mov rdi, qword ptr [rsp + 0x20]
    rdi = v6629;

    // 0x18223e95a: sub rdi, rbx
    rdi = t110;

    // 0x18223e95d: imul rdi, rcx
    rdi = t111;

    // 0x18223e961: add rdi, rbx
    rdi = t112;

    // 0x18223e968: mov rdi, qword ptr [rsp + 0x88]
    rdi = v6477;

    // 0x18223e982: sub rax, rbp
    rax = v6807;

    // 0x18223e98f: add rdi, rax
    rdi = t113;

    // 0x18223e996: sub rax, rdi
    rax = v7197;

    // 0x18223e9a3: add r14, rax
    r14 = t114;

    // 0x18223e9ae: or r13, rsi
    r13 = v7079;

    // 0x18223e9b1: mov rax, qword ptr [rsp + 0xd8]
    rax = v4153;

    // 0x18223e9b9: sub rax, rdx
    rax = t115;

    // 0x18223e9bc: add rdx, qword ptr [rsp + 0xd0]
    rdx = t116;

    // 0x18223e9c4: sub rax, r9
    rax = v7254;

    // 0x18223e9c7: add rdx, r9
    rdx = v7262;

    // 0x18223e9ca: mov r9, qword ptr [rsp + 0x60]
    r9 = v7060;

    // 0x18223e9cf: sub rax, r9
    rax = t117;

    // 0x18223e9d2: add rdx, r9
    rdx = t118;

    // 0x18223e9d9: add rdx, rax
    rdx = v7296;

    // 0x18223e9dc: mov r9, qword ptr [rsp + 0x68]
    r9 = v2673;

    // 0x18223e9e8: mov rdx, qword ptr [rsp + 0x108]
    rdx = v2885;

    // 0x18223e9f0: mov rax, qword ptr [rsp + 0x30]
    rax = v6079;

    // 0x18223e9f5: sub rax, rdx
    rax = t119;

    // 0x18223e9f8: imul rax, rcx
    rax = t120;

    // 0x18223e9fc: add rax, rdx
    rax = t121;

    // 0x18223ea06: mov rcx, qword ptr [rsp + 0xe8]
    rcx = v3801;

    // 0x18223ea0e: sub rcx, r15
    rcx = t122;

    // 0x18223ea11: sub rcx, r8
    rcx = t123;

    // 0x18223ea14: sub rcx, r11
    rcx = v7374;

    // 0x18223ea17: sub rcx, r12
    rcx = t124;

    // 0x18223ea1a: mov rdx, rcx
    rdx = v7390;

    // 0x18223ea27: add rcx, rdx
    rcx = t125;

    // 0x18223ea2e: add r8, r15
    r8 = t126;

    // 0x18223ea31: add r8, r11
    r8 = v7414;

    // 0x18223ea34: add r8, r12
    r8 = t127;

    // 0x18223ea41: add rax, r8
    rax = t128;

    // 0x18223ea44: add rax, rcx
    rax = v7440;

    // 0x18223ea4e: mov rdx, qword ptr [rsp + 8]
    rdx = v5609;

    // 0x18223ea65: add rax, rbx
    rax = v7479;

    // 0x18223ea6f: add r10, qword ptr [rsp + 0xc8]
    r10 = t129;

    // 0x18223ea77: add r10, qword ptr [rsp + 0x50]
    r10 = t130;

    // 0x18223ea7c: add r10, qword ptr [rsp + 0x48]
    r10 = v7514;

    // 0x18223ea81: add r10, qword ptr [rsp + 0x38]
    r10 = t131;

    // 0x18223ea86: add r10, qword ptr [rsp + 0x18]
    r10 = v7530;

    // 0x18223ea8b: add r10, rdi
    r10 = v7538;

    // 0x18223ea8e: add r10, r14
    r10 = v7546;

    // 0x18223ea9b: add rax, r10
    rax = t132;

    // 0x18223ea9e: add rax, qword ptr [rsp]
    rax = t133;

    // 0x18223eaa2: mov r12, r9
    r12 = v7316;

    // 0x18223eaac: pop rbp
    rbp = v2057;

    // 0x18221df3e: mov rsp, r12
    rsp = v7580;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7108;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7158;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7308;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7345;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7448;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7662;

    // 0x18005c632: mov rsi, rdx
    rsi = v7616;

    // 0x18005c635: imul rsi, r11
    rsi = t134;

    // 0x18005c639: mov rax, rsi
    rax = v7728;

    // 0x18005c63c: shr rax, 0x20
    rax = t135;

    // 0x18005c640: mov rcx, rsi
    rcx = v7728;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t136;

    // 0x18005c647: shr rax, cl
    rax = t137;

    // 0x18005c64a: xor rax, rsi
    rax = t138;

    // 0x18005c64d: imul rax, r11
    rax = t139;

    // 0x18005c651: xor rax, rdx
    rax = t140;

    // 0x18005c65e: imul rdx, rax
    rdx = t141;

    // 0x18005c66c: xor rcx, rdx
    rcx = t142;

    // 0x18005c67e: imul rax, rdx
    rax = t143;

    // 0x18005c68c: xor rsi, rax
    rsi = t144;

    // 0x18005c68f: mov r11, rcx
    r11 = v7783;

    // 0x18005c697: mov rax, r11
    rax = v7813;

    // 0x18005c69a: mul r10
    rax = t145;
    rdx = t146;

    // 0x18005c69d: div r8
    rax = t147;
    rdx = t148;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t149;
    *(uint8_t*)0x7fff001fee4e = t150;
    *(uint8_t*)0x7fff001fee4d = t151;
    *(uint8_t*)0x7fff001fee4c = t152;
    *(uint8_t*)0x7fff001fee4b = t153;
    *(uint8_t*)0x7fff001fee4a = t154;
    *(uint8_t*)0x7fff001fee49 = t155;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t156;
    *(uint8_t*)0x7fff001fee6e = t157;
    *(uint8_t*)0x7fff001fee6d = t158;
    *(uint8_t*)0x7fff001fee6c = t159;
    *(uint8_t*)0x7fff001fee6b = t160;
    *(uint8_t*)0x7fff001fee6a = t161;
    *(uint8_t*)0x7fff001fee69 = t162;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t163;
    *(uint8_t*)0x7fff001fee76 = t164;
    *(uint8_t*)0x7fff001fee75 = t165;
    *(uint8_t*)0x7fff001fee74 = t166;
    *(uint8_t*)0x7fff001fee73 = t167;
    *(uint8_t*)0x7fff001fee72 = t168;
    *(uint8_t*)0x7fff001fee71 = t169;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t170;
    *(uint8_t*)0x7fff001fee7e = t171;
    *(uint8_t*)0x7fff001fee7d = t172;
    *(uint8_t*)0x7fff001fee7c = t173;
    *(uint8_t*)0x7fff001fee7b = t174;
    *(uint8_t*)0x7fff001fee7a = t175;
    *(uint8_t*)0x7fff001fee79 = t176;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t184;
    *(uint8_t*)0x7fff001feeae = t185;
    *(uint8_t*)0x7fff001feead = t186;
    *(uint8_t*)0x7fff001feeac = t187;
    *(uint8_t*)0x7fff001feeab = t188;
    *(uint8_t*)0x7fff001feeaa = t189;
    *(uint8_t*)0x7fff001feea9 = t190;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t191;
    *(uint8_t*)0x7fff001fef1e = t192;
    *(uint8_t*)0x7fff001fef1d = t193;
    *(uint8_t*)0x7fff001fef1c = t194;
    *(uint8_t*)0x7fff001fef1b = t195;
    *(uint8_t*)0x7fff001fef1a = t196;
    *(uint8_t*)0x7fff001fef19 = t197;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t198;
    *(uint8_t*)0x7fff001fef5e = t199;
    *(uint8_t*)0x7fff001fef5d = t200;
    *(uint8_t*)0x7fff001fef5c = t201;
    *(uint8_t*)0x7fff001fef5b = t202;
    *(uint8_t*)0x7fff001fef5a = t203;
    *(uint8_t*)0x7fff001fef59 = t204;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t205;
    *(uint8_t*)0x7fff001fef76 = t206;
    *(uint8_t*)0x7fff001fef75 = t207;
    *(uint8_t*)0x7fff001fef74 = t208;
    *(uint8_t*)0x7fff001fef73 = t209;
    *(uint8_t*)0x7fff001fef72 = t210;
    *(uint8_t*)0x7fff001fef71 = t211;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t212;
    *(uint8_t*)0x7fff001fefa6 = t213;
    *(uint8_t*)0x7fff001fefa5 = t214;
    *(uint8_t*)0x7fff001fefa4 = t215;
    *(uint8_t*)0x7fff001fefa3 = t216;
    *(uint8_t*)0x7fff001fefa2 = t217;
    *(uint8_t*)0x7fff001fefa1 = t218;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t219;
    *(uint8_t*)0x7fff001fefae = t220;
    *(uint8_t*)0x7fff001fefad = t221;
    *(uint8_t*)0x7fff001fefac = t222;
    *(uint8_t*)0x7fff001fefab = t223;
    *(uint8_t*)0x7fff001fefaa = t224;
    *(uint8_t*)0x7fff001fefa9 = t225;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x182221717: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800c862e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800c863f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18223dabf: push rbp
    *(uint8_t*)0x7fff001fee37 = t205;
    *(uint8_t*)0x7fff001fee36 = t206;
    *(uint8_t*)0x7fff001fee35 = t207;
    *(uint8_t*)0x7fff001fee34 = t208;
    *(uint8_t*)0x7fff001fee33 = t209;
    *(uint8_t*)0x7fff001fee32 = t210;
    *(uint8_t*)0x7fff001fee31 = t211;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18223dacb: mov qword ptr [rsp + 0x78], rax
    *(uint8_t*)0x7fff001fed9f = 0x11;
    *(uint8_t*)0x7fff001fed9e = 0xb3;
    *(uint8_t*)0x7fff001fed9d = 0xd6;
    *(uint8_t*)0x7fff001fed9c = 0x59;
    *(uint8_t*)0x7fff001fed9b = 0x3f;
    *(uint8_t*)0x7fff001fed9a = 0x42;
    *(uint8_t*)0x7fff001fed99 = 0xd0;
    *(uint64_t*)0x7fff001fed98 = v2790;

    // 0x18223dada: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed30 = v2805;

    // 0x18223dae4: mov qword ptr [rsp + 0x70], rax
    *(uint8_t*)0x7fff001fed97 = t226;
    *(uint8_t*)0x7fff001fed96 = t227;
    *(uint8_t*)0x7fff001fed95 = t228;
    *(uint8_t*)0x7fff001fed94 = t229;
    *(uint8_t*)0x7fff001fed93 = t230;
    *(uint8_t*)0x7fff001fed92 = t231;
    *(uint8_t*)0x7fff001fed91 = t232;
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x18223daee: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fed57 = t233;
    *(uint8_t*)0x7fff001fed56 = t234;
    *(uint8_t*)0x7fff001fed55 = t235;
    *(uint8_t*)0x7fff001fed54 = t236;
    *(uint8_t*)0x7fff001fed53 = t237;
    *(uint8_t*)0x7fff001fed52 = t238;
    *(uint8_t*)0x7fff001fed51 = t239;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x18223dafd: mov qword ptr [rsp + 0x100], rcx
    *(uint8_t*)0x7fff001fee27 = t240;
    *(uint8_t*)0x7fff001fee26 = t241;
    *(uint8_t*)0x7fff001fee25 = t242;
    *(uint8_t*)0x7fff001fee24 = t243;
    *(uint8_t*)0x7fff001fee23 = t244;
    *(uint8_t*)0x7fff001fee22 = t245;
    *(uint8_t*)0x7fff001fee21 = t246;
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x18223db0d: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed2f = t247;
    *(uint8_t*)0x7fff001fed2e = t248;
    *(uint8_t*)0x7fff001fed2d = t249;
    *(uint8_t*)0x7fff001fed2c = t250;
    *(uint8_t*)0x7fff001fed2b = t251;
    *(uint8_t*)0x7fff001fed2a = t252;
    *(uint8_t*)0x7fff001fed29 = t253;
    *(uint64_t*)0x7fff001fed28 = v2859;

    // 0x18223db1a: mov qword ptr [rsp + 0xf0], rcx
    *(uint8_t*)0x7fff001fee17 = t254;
    *(uint8_t*)0x7fff001fee16 = t255;
    *(uint8_t*)0x7fff001fee15 = t256;
    *(uint8_t*)0x7fff001fee14 = t257;
    *(uint8_t*)0x7fff001fee13 = t258;
    *(uint8_t*)0x7fff001fee12 = t259;
    *(uint8_t*)0x7fff001fee11 = t260;
    *(uint64_t*)0x7fff001fee10 = v2872;

    // 0x18223db2a: mov qword ptr [rsp + 0x108], rcx
    *(uint8_t*)0x7fff001fee2f = t261;
    *(uint8_t*)0x7fff001fee2e = t262;
    *(uint8_t*)0x7fff001fee2d = t263;
    *(uint8_t*)0x7fff001fee2c = t264;
    *(uint8_t*)0x7fff001fee2b = t265;
    *(uint8_t*)0x7fff001fee2a = t266;
    *(uint8_t*)0x7fff001fee29 = t267;
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x18223db3a: mov qword ptr [rsp + 0xf8], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v2898;

    // 0x18223db8a: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x18;

    // 0x18223dba2: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dbca: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x34c2496ebda3a405;

    // 0x18223dbdf: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x34c2496ebda3a406;

    // 0x18223dbfe: cmp r10, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dc23: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x3aee34295480d1e;

    // 0x18223dc40: cmp r15d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dc5b: mov qword ptr [rsp + 0x68], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x18223dc63: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dc92: test r10d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dcc7: cmp rdi, r10
    *(bytes<0>*)<sym> = 0xe9db95840433653a;

    // 0x18223dcdc: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223dcf6: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18223ddb8: mov qword ptr [r10 + rax], rsi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x38;
    *(uint64_t*)0x18 = v3686;

    // 0x18223ddd6: mov qword ptr [rsp + 0xe0], rsi
    *(uint8_t*)0x7fff001fee07 = 0xab;
    *(uint8_t*)0x7fff001fee06 = 0x56;
    *(uint8_t*)0x7fff001fee05 = 0xd4;
    *(uint8_t*)0x7fff001fee04 = 0x13;
    *(uint8_t*)0x7fff001fee03 = 0x67;
    *(uint8_t*)0x7fff001fee02 = 0xf;
    *(uint8_t*)0x7fff001fee01 = 0x3c;
    *(uint64_t*)0x7fff001fee00 = v3720;

    // 0x18223de23: mov qword ptr [rsp + 0xe8], rdx
    *(uint8_t*)0x7fff001fee0f = 0x9c;
    *(uint8_t*)0x7fff001fee0e = 0xb5;
    *(uint8_t*)0x7fff001fee0d = 0xe9;
    *(uint8_t*)0x7fff001fee0c = 0x48;
    *(uint8_t*)0x7fff001fee0b = 0xff;
    *(uint8_t*)0x7fff001fee0a = 0x5;
    *(uint8_t*)0x7fff001fee09 = 0x1b;
    *(uint64_t*)0x7fff001fee08 = v3801;

    // 0x18223de55: mov qword ptr [r8], rax
    *(uint8_t*)0x7 = 0xd9;
    *(uint8_t*)0x6 = 0xa7;
    *(uint8_t*)0x5 = 0xbb;
    *(uint8_t*)0x4 = 0xf;
    *(uint8_t*)0x3 = 0xf1;
    *(uint8_t*)0x2 = 0x3c;
    *(uint8_t*)0x1 = 0x58;
    *(uint64_t*)0x0 = v3867;

    // 0x18223decd: mov qword ptr [rsp + 0xc8], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x7f;
    *(uint8_t*)0x7fff001fedea = 0xff;
    *(uint8_t*)0x7fff001fede9 = 0xbd;
    *(uint64_t*)0x7fff001fede8 = v2911;

    // 0x18223df02: mov qword ptr [rsp + 0xc0], rax
    *(uint8_t*)0x7fff001fede7 = t268;
    *(uint8_t*)0x7fff001fede6 = t269;
    *(uint8_t*)0x7fff001fede5 = t270;
    *(uint8_t*)0x7fff001fede4 = t271;
    *(uint8_t*)0x7fff001fede3 = t272;
    *(uint8_t*)0x7fff001fede2 = t273;
    *(uint8_t*)0x7fff001fede1 = t274;
    *(uint64_t*)0x7fff001fede0 = v4060;

    // 0x18223df2a: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fed80 = v4100;

    // 0x18223df42: mov qword ptr [rsp + 0xb8], r10
    *(uint8_t*)0x7fff001feddf = 0xb4;
    *(uint8_t*)0x7fff001fedde = 0x9d;
    *(uint8_t*)0x7fff001feddd = 0x6;
    *(uint8_t*)0x7fff001feddc = 0xb6;
    *(uint8_t*)0x7fff001feddb = 0x83;
    *(uint8_t*)0x7fff001fedda = 0x7;
    *(uint8_t*)0x7fff001fedd9 = 0x65;
    *(uint64_t*)0x7fff001fedd8 = v4056;

    // 0x18223df57: mov qword ptr [rsp + 0xd8], rcx
    *(uint8_t*)0x7fff001fedff = 0x58;
    *(uint8_t*)0x7fff001fedfe = 0x5;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0x97;
    *(uint8_t*)0x7fff001fedfb = 0x29;
    *(uint8_t*)0x7fff001fedfa = 0x48;
    *(uint8_t*)0x7fff001fedf9 = 0x16;
    *(uint64_t*)0x7fff001fedf8 = v4153;

    // 0x18223df83: mov qword ptr [rsp + 0xd0], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x9c;
    *(uint8_t*)0x7fff001fedf6 = 0x15;
    *(uint8_t*)0x7fff001fedf5 = 0xa;
    *(uint8_t*)0x7fff001fedf4 = 0xa3;
    *(uint8_t*)0x7fff001fedf3 = 0x28;
    *(uint8_t*)0x7fff001fedf2 = 0x6a;
    *(uint8_t*)0x7fff001fedf1 = 0x5f;
    *(uint64_t*)0x7fff001fedf0 = v4210;

    // 0x18223e048: mov qword ptr [rsp + 0x40], r9
    *(uint64_t*)0x7fff001fed60 = v3092;

    // 0x18223e05d: mov qword ptr [rsp + 0xb0], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xe;
    *(uint8_t*)0x7fff001fedd6 = 0xe1;
    *(uint8_t*)0x7fff001fedd5 = 0xab;
    *(uint8_t*)0x7fff001fedd4 = 0x34;
    *(uint8_t*)0x7fff001fedd3 = 0x2a;
    *(uint8_t*)0x7fff001fedd2 = 0xda;
    *(uint8_t*)0x7fff001fedd1 = 0xf2;
    *(uint64_t*)0x7fff001fedd0 = v4462;

    // 0x18223e079: mov qword ptr [rsp + 0x28], rbp
    *(uint64_t*)0x7fff001fed48 = v3183;

    // 0x18223e0b5: mov qword ptr [rsp], r12
    *(uint64_t*)0x7fff001fed20 = v3406;

    // 0x18223e0d6: mov qword ptr [rsp + 0x80], rdi
    *(uint8_t*)0x7fff001feda7 = 0xc1;
    *(uint8_t*)0x7fff001feda6 = 0xc2;
    *(uint8_t*)0x7fff001feda5 = 0xf0;
    *(uint8_t*)0x7fff001feda4 = 0xf;
    *(uint8_t*)0x7fff001feda3 = 0x8c;
    *(uint8_t*)0x7fff001feda2 = 0x5c;
    *(uint8_t*)0x7fff001feda1 = 0xf;
    *(uint64_t*)0x7fff001feda0 = v2913;

    // 0x18223e1f1: mov dword ptr [rsp + 0x50], ecx
    *(uint32_t*)0x7fff001fed70 = t275;

    // 0x18223e224: mov qword ptr [rcx + r8], r10
    *(uint8_t*)0x1821d38b7 = t276;
    *(uint8_t*)0x1821d38b6 = t277;
    *(uint8_t*)0x1821d38b5 = t278;
    *(uint8_t*)0x1821d38b4 = t279;
    *(uint8_t*)0x1821d38b3 = t280;
    *(uint8_t*)0x1821d38b2 = t281;
    *(uint8_t*)0x1821d38b1 = t282;
    *(uint64_t*)0x1821d38b0 = v4249;

    // 0x18223e245: mov dword ptr [rsp + 0x48], edi
    *(uint32_t*)0x7fff001fed68 = t283;

    // 0x18223e27f: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x1821d38bf = 0x0;
    *(uint8_t*)0x1821d38be = 0x0;
    *(uint8_t*)0x1821d38bd = 0x0;
    *(uint8_t*)0x1821d38bc = 0x0;
    *(uint8_t*)0x1821d38bb = 0xe0;
    *(uint8_t*)0x1821d38ba = 0x1a;
    *(uint8_t*)0x1821d38b9 = 0x4e;
    *(uint64_t*)0x1821d38b8 = v4583;

    // 0x18223e299: cmp r14, rax
    *(bytes<0>*)<sym> = t284;

    // 0x18223e29f: mov dword ptr [rsp + 0x38], ecx
    *(uint32_t*)0x7fff001fed58 = t285;

    // 0x18223e2ab: and eax, r8d
    *(bytes<0>*)<sym> = t286;

    // 0x18223e2b1: mov qword ptr [rsp + 0xa8], rax
    *(uint8_t*)0x7fff001fedcf = t287;
    *(uint8_t*)0x7fff001fedce = t288;
    *(uint8_t*)0x7fff001fedcd = t289;
    *(uint8_t*)0x7fff001fedcc = t290;
    *(uint8_t*)0x7fff001fedcb = t291;
    *(uint8_t*)0x7fff001fedca = t292;
    *(uint8_t*)0x7fff001fedc9 = t293;
    *(uint64_t*)0x7fff001fedc8 = v5160;

    // 0x18223e349: mov qword ptr [rsp + 0x20], rcx
    *(uint64_t*)0x7fff001fed40 = v5331;

    // 0x18223e365: mov qword ptr [rsp + 0x18], r8
    *(uint64_t*)0x7fff001fed38 = v5371;

    // 0x18223e380: mov qword ptr [rsp + 0x98], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5399;

    // 0x18223e3e5: mov qword ptr [rsp + 0x90], r8
    *(uint8_t*)0x7fff001fedb7 = 0x5;
    *(uint8_t*)0x7fff001fedb6 = 0xd0;
    *(uint8_t*)0x7fff001fedb5 = 0x2e;
    *(uint8_t*)0x7fff001fedb4 = 0xae;
    *(uint8_t*)0x7fff001fedb3 = 0x9e;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x93;
    *(uint64_t*)0x7fff001fedb0 = v5518;

    // 0x18223e41d: mov qword ptr [rsp + 0x40], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5580;

    // 0x18223e42c: mov qword ptr [rsp + 8], rdi
    *(uint8_t*)0x7fff001fed2f = 0xc1;
    *(uint8_t*)0x7fff001fed2e = 0x26;
    *(uint8_t*)0x7fff001fed2d = 0x54;
    *(uint8_t*)0x7fff001fed2c = 0x44;
    *(uint8_t*)0x7fff001fed2b = 0x5;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0xc2;
    *(uint64_t*)0x7fff001fed28 = v5609;

    // 0x18223e557: mov qword ptr [rsp + 0xa0], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5953;

    // 0x18223e681: mov qword ptr [rsp + 0x28], r9
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6301;

    // 0x18223e6a1: mov qword ptr [rsp + 0x30], r13
    *(uint8_t*)0x7fff001fed57 = 0xd9;
    *(uint8_t*)0x7fff001fed56 = 0xa7;
    *(uint8_t*)0x7fff001fed55 = 0xbb;
    *(uint8_t*)0x7fff001fed54 = 0xf;
    *(uint8_t*)0x7fff001fed53 = 0xf1;
    *(uint8_t*)0x7fff001fed52 = 0x3c;
    *(uint8_t*)0x7fff001fed51 = 0x58;
    *(uint64_t*)0x7fff001fed50 = v6079;

    // 0x18223e6d2: cmp rbp, rcx
    *(bytes<0>*)<sym> = 0xd882621779ac7bba;

    // 0x18223e715: mov qword ptr [rsp + 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x43;
    *(uint8_t*)0x7fff001fedae = 0x4c;
    *(uint8_t*)0x7fff001fedad = 0xec;
    *(uint8_t*)0x7fff001fedac = 0xeb;
    *(uint8_t*)0x7fff001fedab = 0x1f;
    *(uint8_t*)0x7fff001fedaa = 0xd7;
    *(uint8_t*)0x7fff001feda9 = 0xf;
    *(uint64_t*)0x7fff001feda8 = v6477;

    // 0x18223e758: mov qword ptr [rsp], rax
    *(uint8_t*)0x7fff001fed27 = t294;
    *(uint8_t*)0x7fff001fed26 = t295;
    *(uint8_t*)0x7fff001fed25 = t296;
    *(uint8_t*)0x7fff001fed24 = t297;
    *(uint8_t*)0x7fff001fed23 = t298;
    *(uint8_t*)0x7fff001fed22 = t299;
    *(uint8_t*)0x7fff001fed21 = t300;
    *(uint64_t*)0x7fff001fed20 = v6571;

    // 0x18223e773: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fed37 = t301;
    *(uint8_t*)0x7fff001fed36 = t302;
    *(uint8_t*)0x7fff001fed35 = t303;
    *(uint8_t*)0x7fff001fed34 = t304;
    *(uint8_t*)0x7fff001fed33 = t305;
    *(uint8_t*)0x7fff001fed32 = t306;
    *(uint8_t*)0x7fff001fed31 = t307;
    *(uint64_t*)0x7fff001fed30 = v6601;

    // 0x18223e78b: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6629;

    // 0x18223e793: mov ecx, dword ptr [rsp + 0x50]
    *(bytes<0>*)<sym> = t275;

    // 0x18223e797: or ecx, dword ptr [rsp + 0x48]
    *(bytes<0>*)<sym> = t308;

    // 0x18223e7a3: mov edx, dword ptr [rsp + 0x38]
    *(bytes<0>*)<sym> = t285;

    // 0x18223e7a7: or edx, edi
    *(bytes<0>*)<sym> = t309;

    // 0x18223e7a9: or ecx, edx
    *(bytes<0>*)<sym> = t310;

    // 0x18223e7b2: and eax, ecx
    *(bytes<0>*)<sym> = t311;

    // 0x18223e7b4: mov qword ptr [rsp + 0x58], rax
    *(uint8_t*)0x7fff001fed7f = t312;
    *(uint8_t*)0x7fff001fed7e = t313;
    *(uint8_t*)0x7fff001fed7d = t314;
    *(uint8_t*)0x7fff001fed7c = t315;
    *(uint8_t*)0x7fff001fed7b = t316;
    *(uint8_t*)0x7fff001fed7a = t317;
    *(uint8_t*)0x7fff001fed79 = t318;
    *(uint64_t*)0x7fff001fed78 = v6686;

    // 0x18223e7e0: mov qword ptr [rsp + 0x50], rcx
    *(uint8_t*)0x7fff001fed77 = t319;
    *(uint8_t*)0x7fff001fed76 = t320;
    *(uint8_t*)0x7fff001fed75 = t321;
    *(uint8_t*)0x7fff001fed74 = t322;
    *(uint8_t*)0x7fff001fed73 = t323;
    *(uint8_t*)0x7fff001fed72 = t324;
    *(uint8_t*)0x7fff001fed71 = t325;
    *(uint64_t*)0x7fff001fed70 = v6722;

    // 0x18223e7fe: mov qword ptr [rsp + 0x48], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6757;

    // 0x18223e81f: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fed5f = t326;
    *(uint8_t*)0x7fff001fed5e = t327;
    *(uint8_t*)0x7fff001fed5d = t328;
    *(uint8_t*)0x7fff001fed5c = t329;
    *(uint8_t*)0x7fff001fed5b = t330;
    *(uint8_t*)0x7fff001fed5a = t331;
    *(uint8_t*)0x7fff001fed59 = t332;
    *(uint64_t*)0x7fff001fed58 = v6792;

    // 0x18223e838: mov qword ptr [rsp + 0x18], rbp
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6825;

    // 0x18223e916: mov qword ptr [rsp + 0x60], rsi
    *(uint8_t*)0x7fff001fed87 = t333;
    *(uint8_t*)0x7fff001fed86 = t334;
    *(uint8_t*)0x7fff001fed85 = t335;
    *(uint8_t*)0x7fff001fed84 = t336;
    *(uint8_t*)0x7fff001fed83 = t337;
    *(uint8_t*)0x7fff001fed82 = t338;
    *(uint8_t*)0x7fff001fed81 = t339;
    *(uint64_t*)0x7fff001fed80 = v7060;

    // 0x18223e946: mov qword ptr [r14], rdi
    *(uint8_t*)0x7fff001fee47 = t340;
    *(uint8_t*)0x7fff001fee46 = t341;
    *(uint8_t*)0x7fff001fee45 = t342;
    *(uint8_t*)0x7fff001fee44 = t343;
    *(uint8_t*)0x7fff001fee43 = t344;
    *(uint8_t*)0x7fff001fee42 = t345;
    *(uint8_t*)0x7fff001fee41 = t346;
    *(uint64_t*)0x7fff001fee40 = v7118;

    // 0x18223e949: mov qword ptr [r14 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t347;
    *(uint8_t*)0x7fff001fee76 = t348;
    *(uint8_t*)0x7fff001fee75 = t349;
    *(uint8_t*)0x7fff001fee74 = t350;
    *(uint8_t*)0x7fff001fee73 = t351;
    *(uint8_t*)0x7fff001fee72 = t352;
    *(uint8_t*)0x7fff001fee71 = t353;
    *(uint64_t*)0x7fff001fee70 = v7108;

    // 0x18223e964: mov qword ptr [r14 + 0x68], rdi
    *(uint8_t*)0x7fff001feeaf = t354;
    *(uint8_t*)0x7fff001feeae = t355;
    *(uint8_t*)0x7fff001feead = t356;
    *(uint8_t*)0x7fff001feeac = t357;
    *(uint8_t*)0x7fff001feeab = t358;
    *(uint8_t*)0x7fff001feeaa = t359;
    *(uint8_t*)0x7fff001feea9 = t360;
    *(uint64_t*)0x7fff001feea8 = v7158;

    // 0x18223e9e1: mov qword ptr [r9 + 0x160], rdx
    *(uint8_t*)0x7fff001fefa7 = t361;
    *(uint8_t*)0x7fff001fefa6 = t362;
    *(uint8_t*)0x7fff001fefa5 = t363;
    *(uint8_t*)0x7fff001fefa4 = t364;
    *(uint8_t*)0x7fff001fefa3 = t365;
    *(uint8_t*)0x7fff001fefa2 = t366;
    *(uint8_t*)0x7fff001fefa1 = t367;
    *(uint64_t*)0x7fff001fefa0 = v7308;

    // 0x18223e9ff: mov qword ptr [r9 + 0x168], rax
    *(uint8_t*)0x7fff001fefaf = t368;
    *(uint8_t*)0x7fff001fefae = t369;
    *(uint8_t*)0x7fff001fefad = t370;
    *(uint8_t*)0x7fff001fefac = t371;
    *(uint8_t*)0x7fff001fefab = t372;
    *(uint8_t*)0x7fff001fefaa = t373;
    *(uint8_t*)0x7fff001fefa9 = t374;
    *(uint64_t*)0x7fff001fefa8 = v7345;

    // 0x18223ea47: mov qword ptr [r9 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t375;
    *(uint8_t*)0x7fff001fefce = t376;
    *(uint8_t*)0x7fff001fefcd = t377;
    *(uint8_t*)0x7fff001fefcc = t378;
    *(uint8_t*)0x7fff001fefcb = t379;
    *(uint8_t*)0x7fff001fefca = t380;
    *(uint8_t*)0x7fff001fefc9 = t381;
    *(uint64_t*)0x7fff001fefc8 = v7448;

    // 0x18223ea68: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x37;
    *(uint8_t*)0x7fff001fefde = 0x83;
    *(uint8_t*)0x7fff001fefdd = 0xf2;
    *(uint8_t*)0x7fff001fefdc = 0xc3;
    *(uint8_t*)0x7fff001fefdb = 0x8f;
    *(uint8_t*)0x7fff001fefda = 0xd7;
    *(uint8_t*)0x7fff001fefd9 = 0x41;
    *(uint64_t*)0x7fff001fefd8 = v7487;

    // 0x18221df41: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xdf;
    *(uint64_t*)0x7fff001fee38 = 0x18221df46;

    // 0x18221df4e: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xdf;
    *(uint64_t*)0x7fff001feff8 = 0x18221df53;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t382;
    *(uint8_t*)0x7fff001feff6 = t383;
    *(uint8_t*)0x7fff001feff5 = t384;
    *(uint8_t*)0x7fff001feff4 = t385;
    *(uint8_t*)0x7fff001feff3 = t386;
    *(uint8_t*)0x7fff001feff2 = t387;
    *(uint8_t*)0x7fff001feff1 = t388;
    *(uint64_t*)0x7fff001feff0 = v7652;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t389;
    *(uint8_t*)0x7fff001fefee = t390;
    *(uint8_t*)0x7fff001fefed = t391;
    *(uint8_t*)0x7fff001fefec = t392;
    *(uint8_t*)0x7fff001fefeb = t393;
    *(uint8_t*)0x7fff001fefea = t394;
    *(uint8_t*)0x7fff001fefe9 = t395;
    *(uint64_t*)0x7fff001fefe8 = v7642;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t396;
    *(uint8_t*)0x7fff001fefe6 = t397;
    *(uint8_t*)0x7fff001fefe5 = t398;
    *(uint8_t*)0x7fff001fefe4 = t399;
    *(uint8_t*)0x7fff001fefe3 = t400;
    *(uint8_t*)0x7fff001fefe2 = t401;
    *(uint8_t*)0x7fff001fefe1 = t402;
    *(uint64_t*)0x7fff001fefe0 = v7608;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7664;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t403;
```
