# Devirtualized pseudocode — chain driver_1403fab66

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fab66` |
| seed | `0xc6d03bcd9d79bbcb` |
| insns_emulated | `3666` |
| expected_insns | `1018` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9ef1afa6e590345a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 997 |
| raw mem_writes | 6272 |
| stmts after lifting | 2245 |
| constant-only writes before fold | 1356 |
| constant-only writes after fold  | 1356 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 700 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.30 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa96b5357459fc6db
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x9ef1afa6e590345c
```

## CSE common sub-expressions

```
    t1 = (v2979 - v2805)
    t2 = (v3391 - v2805)
    t3 = (v2805 + v2811)
    t4 = (v3419 + v3436)
    t5 = (v3526 >> 0x25)
    t6 = (v3609 & v3607)
    t7 = (v3567 & v3607)
    t8 = (v3633 & v3607)
    t9 = (v3569 + v3498)
   t10 = (v3582 >> 0x26)
   t11 = (v3498 >> 0x26)
   t12 = concat(0x0, (((~(v3682) & ~(v3686)) == 1) ? 0x1 : 0x0))
   t13 = zext<?>(v3698)
   t14 = (v3690 & v3715)
   t15 = (v3644 & v3715)
   t16 = zext<?>(v3739)
   t17 = (v3756 << 0x26)
   t18 = (v3764 | v3724)
   t19 = (v3778 - v3771)
   t20 = (v3796 - v3771)
   t21 = (v4826 ^ v4824)
   t22 = (v4828 * v4824)
   t23 = (v4839 >> 0x3c)
   t24 = (v4867 >> 0x20)
   t25 = zext<?>(v4878)
   t26 = (v4871 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t27 = (v4881 ^ v4835)
   t28 = (v4888 * v4824)
   t29 = (v4901 ^ v4899)
   t30 = (v4903 * v4899)
   t31 = (v4914 >> 0x3c)
   t32 = (v4923 >> 0x20)
   t33 = zext<?>(v4934)
   t34 = (v4927 >> (zext<64>(extract<7:0>(v4916)) & 0x3f))
   t35 = (v4937 ^ v4910)
   t36 = (v4955 ^ v4953)
   t37 = (v4957 * v4953)
   t38 = (v4968 >> 0x3c)
   t39 = (v4977 >> 0x20)
   t40 = zext<?>(v4988)
   t41 = (v4981 >> (zext<64>(extract<7:0>(v4970)) & 0x3f))
   t42 = (v4951 * v4899)
   t43 = (v4991 ^ v4964)
   t44 = (v5002 * v4953)
   t45 = (v5009 ^ v4895)
   t46 = (v5022 ^ v5020)
   t47 = (v5024 * v5020)
   t48 = (v5035 >> 0x3c)
   t49 = (v5044 >> 0x20)
   t50 = zext<?>(v5055)
   t51 = (v5048 >> (zext<64>(extract<7:0>(v5037)) & 0x3f))
   t52 = (v5065 ^ v5013)
   t53 = (v5058 ^ v5031)
   t54 = (v5074 * v5020)
   t55 = (v5081 ^ v4895)
   t56 = (v5092 ^ v5085)
   t57 = (v4998 ^ v4895)
   t58 = (v5119 + v5101)
   t59 = (v5094 | v5067)
   t60 = concat(0x0, ((v5141 == 1) ? 0x1 : 0x0))
   t61 = (v4540 ^ v5145)
   t62 = (v5147 * v5145)
   t63 = (v5158 >> 0x3c)
   t64 = (v5167 >> 0x20)
   t65 = zext<?>(v5178)
   t66 = (v5171 >> (zext<64>(extract<7:0>(v5160)) & 0x3f))
   t67 = (v5181 ^ v5154)
   t68 = (v5188 * v5145)
   t69 = (v5195 ^ v4895)
   t70 = concat(0x0, ((v5221 == 1) ? 0x1 : 0x0))
   t71 = zext<?>(v5273)
   t72 = (v5121 * v5274)
   t73 = (v5347 - v5321)
   t74 = (v5369 - v5361)
   t75 = (v5425 + v5371)
   t76 = (v5847 - v5839)
   t77 = (v5857 + v5849)
   t78 = (v5983 - v5981)
   t79 = (v6010 - v5839)
   t80 = (v6036 + v6028)
   t81 = (v6482 - v5839)
   t82 = (v6521 + v6513)
   t83 = (v5981 + v3459)
   t84 = (v6555 + v6547)
   t85 = (v6594 & v6590)
   t86 = (v6596 + v6596)
   t87 = (v6590 + v6592)
   t88 = (v6611 - v6603)
   t89 = (v6629 & v6631)
   t90 = (v6619 & v6631)
   t91 = (v6621 & v6631)
   t92 = (v6654 >> 0x26)
   t93 = (v6663 >> 0x25)
   t94 = zext<?>(v6672)
   t95 = concat(0x0, (((~(v6689) & ~(v6693)) == 1) ? 0x1 : 0x0))
   t96 = zext<?>(v6697)
   t97 = zext<?>(v6713)
   t98 = zext<?>(v6722)
   t99 = zext<?>(v6731)
  t100 = (v6732 << 0x26)
  t101 = (v6740 | v6647)
  t102 = (v6754 - v6592)
  t103 = (v6787 - v6768)
  t104 = (v6803 - v6768)
  t105 = (v6823 + v6821)
  t106 = (v6901 - v6747)
  t107 = (v6974 + v6747)
  t108 = concat(extract<63:8>(v6978), 0x1)
  t109 = -(v6592)
  t110 = (v7152 + v6592)
  t111 = (v7373 - v7371)
  t112 = (v7383 + v7375)
  t113 = (v7405 - v7397)
  t114 = (v7415 + v7407)
  t115 = (v7429 - v7397)
  t116 = (v7447 + v7439)
  t117 = (v7397 + v3459)
  t118 = (v7479 + v7471)
  t119 = (v7510 * v7512)
  t120 = (v7518 + v7514)
  t121 = (v7532 + v7508)
  t122 = (v7554 + v7546)
  t123 = (v7576 + v7568)
  t124 = (v7512 * v7508)
  t125 = (v7508 + v7594)
  t126 = (v7622 + v7614)
  t127 = (v7590 + v3513)
  t128 = (v7684 + v6571)
  t129 = (v7700 + v7692)
  t130 = (v7864 * v7862)
  t131 = (v7870 >> 0x20)
  t132 = (v7879 >> 0x3c)
  t133 = (v7872 >> (zext<64>(extract<7:0>(v7881)) & 0x3f))
  t134 = (v7888 ^ v7866)
  t135 = (v7895 * v7862)
  t136 = (v7902 ^ v7860)
  t137 = (v7913 * v7906)
  t138 = (v7919 ^ v7860)
  t139 = (v7921 ^ v7915)
  t140 = (v7935 * v7906)
  t141 = (v7941 ^ v7937)
  t142 = (v7950 * v7906)
  t143 = (v7956 - v7952)
  t144 = extract<63:56>(v2048)
  t145 = extract<55:48>(v2048)
  t146 = extract<47:40>(v2048)
  t147 = extract<39:32>(v2048)
  t148 = extract<31:24>(v2048)
  t149 = extract<23:16>(v2048)
  t150 = extract<15:8>(v2048)
  t151 = extract<63:56>(v2050)
  t152 = extract<55:48>(v2050)
  t153 = extract<47:40>(v2050)
  t154 = extract<39:32>(v2050)
  t155 = extract<31:24>(v2050)
  t156 = extract<23:16>(v2050)
  t157 = extract<15:8>(v2050)
  t158 = extract<63:56>(v2054)
  t159 = extract<55:48>(v2054)
  t160 = extract<47:40>(v2054)
  t161 = extract<39:32>(v2054)
  t162 = extract<31:24>(v2054)
  t163 = extract<23:16>(v2054)
  t164 = extract<15:8>(v2054)
  t165 = extract<63:56>(v2058)
  t166 = extract<55:48>(v2058)
  t167 = extract<47:40>(v2058)
  t168 = extract<39:32>(v2058)
  t169 = extract<31:24>(v2058)
  t170 = extract<23:16>(v2058)
  t171 = extract<15:8>(v2058)
  t172 = extract<63:56>(v2056)
  t173 = extract<55:48>(v2056)
  t174 = extract<47:40>(v2056)
  t175 = extract<39:32>(v2056)
  t176 = extract<31:24>(v2056)
  t177 = extract<23:16>(v2056)
  t178 = extract<15:8>(v2056)
  t179 = extract<63:56>(v2051)
  t180 = extract<55:48>(v2051)
  t181 = extract<47:40>(v2051)
  t182 = extract<39:32>(v2051)
  t183 = extract<31:24>(v2051)
  t184 = extract<23:16>(v2051)
  t185 = extract<15:8>(v2051)
  t186 = extract<63:56>(v2053)
  t187 = extract<55:48>(v2053)
  t188 = extract<47:40>(v2053)
  t189 = extract<39:32>(v2053)
  t190 = extract<31:24>(v2053)
  t191 = extract<23:16>(v2053)
  t192 = extract<15:8>(v2053)
  t193 = extract<63:56>(v2055)
  t194 = extract<55:48>(v2055)
  t195 = extract<47:40>(v2055)
  t196 = extract<39:32>(v2055)
  t197 = extract<31:24>(v2055)
  t198 = extract<23:16>(v2055)
  t199 = extract<15:8>(v2055)
  t200 = extract<63:56>(v2057)
  t201 = extract<55:48>(v2057)
  t202 = extract<47:40>(v2057)
  t203 = extract<39:32>(v2057)
  t204 = extract<31:24>(v2057)
  t205 = extract<23:16>(v2057)
  t206 = extract<15:8>(v2057)
  t207 = extract<63:56>(v2403)
  t208 = extract<55:48>(v2403)
  t209 = extract<47:40>(v2403)
  t210 = extract<39:32>(v2403)
  t211 = extract<31:24>(v2403)
  t212 = extract<23:16>(v2403)
  t213 = extract<15:8>(v2403)
  t214 = extract<63:56>(v2059)
  t215 = extract<55:48>(v2059)
  t216 = extract<47:40>(v2059)
  t217 = extract<39:32>(v2059)
  t218 = extract<31:24>(v2059)
  t219 = extract<23:16>(v2059)
  t220 = extract<15:8>(v2059)
  t221 = extract<63:56>(v2049)
  t222 = extract<55:48>(v2049)
  t223 = extract<47:40>(v2049)
  t224 = extract<39:32>(v2049)
  t225 = extract<31:24>(v2049)
  t226 = extract<23:16>(v2049)
  t227 = extract<15:8>(v2049)
  t228 = extract<63:56>(v3472)
  t229 = extract<55:48>(v3472)
  t230 = extract<47:40>(v3472)
  t231 = extract<39:32>(v3472)
  t232 = extract<31:24>(v3472)
  t233 = extract<23:16>(v3472)
  t234 = extract<15:8>(v3472)
  t235 = extract<63:56>(v3485)
  t236 = extract<55:48>(v3485)
  t237 = extract<47:40>(v3485)
  t238 = extract<39:32>(v3485)
  t239 = extract<31:24>(v3485)
  t240 = extract<23:16>(v3485)
  t241 = extract<15:8>(v3485)
  t242 = extract<63:56>(v3528)
  t243 = extract<55:48>(v3528)
  t244 = extract<47:40>(v3528)
  t245 = extract<39:32>(v3528)
  t246 = extract<31:24>(v3528)
  t247 = extract<23:16>(v3528)
  t248 = extract<15:8>(v3528)
  t249 = extract<63:56>(v3541)
  t250 = extract<55:48>(v3541)
  t251 = extract<47:40>(v3541)
  t252 = extract<39:32>(v3541)
  t253 = extract<31:24>(v3541)
  t254 = extract<23:16>(v3541)
  t255 = extract<15:8>(v3541)
  t256 = (v3618 - v3635)
  t257 = (extract<31:0>(v3666) + extract<31:0>(v3659))
  t258 = (v3724 - v3611)
  t259 = ((v3698 + extract<31:0>(v3688)) + zext<?>(v3733))
  t260 = extract<63:56>(v4540)
  t261 = extract<55:48>(v4540)
  t262 = extract<47:40>(v4540)
  t263 = extract<39:32>(v4540)
  t264 = extract<31:24>(v4540)
  t265 = extract<23:16>(v4540)
  t266 = extract<15:8>(v4540)
  t267 = extract<31:0>(v4841)
  t268 = extract<31:0>(v4916)
  t269 = extract<31:0>(v4970)
  t270 = extract<31:0>(v5037)
  t271 = extract<63:56>(v5101)
  t272 = extract<55:48>(v5101)
  t273 = extract<47:40>(v5101)
  t274 = extract<39:32>(v5101)
  t275 = extract<31:24>(v5101)
  t276 = extract<23:16>(v5101)
  t277 = extract<15:8>(v5101)
  t278 = extract<31:0>(v5160)
  t279 = (v5199 - v5206)
  t280 = (extract<31:0>(v5223) & extract<31:0>(v5143))
  t281 = extract<63:56>(v5274)
  t282 = extract<55:48>(v5274)
  t283 = extract<47:40>(v5274)
  t284 = extract<39:32>(v5274)
  t285 = extract<31:24>(v5273)
  t286 = extract<23:16>(v5273)
  t287 = extract<15:8>(v5273)
  t288 = extract<63:56>(v5839)
  t289 = extract<55:48>(v5839)
  t290 = extract<47:40>(v5839)
  t291 = extract<39:32>(v5839)
  t292 = extract<31:24>(v5839)
  t293 = extract<23:16>(v5839)
  t294 = extract<15:8>(v5839)
  t295 = extract<63:56>(v6571)
  t296 = extract<55:48>(v6571)
  t297 = extract<47:40>(v6571)
  t298 = extract<39:32>(v6571)
  t299 = extract<31:24>(v6571)
  t300 = extract<23:16>(v6571)
  t301 = extract<15:8>(v6571)
  t302 = (extract<31:0>(v6665) & 0x4de2b4)
  t303 = (v6647 - v6640)
  t304 = (extract<31:0>(v6695) | v6672)
  t305 = (v6640 - v6633)
  t306 = (extract<31:0>(v6656) + zext<?>(v6707))
  t307 = (v6713 - v6697)
  t308 = (v6722 + 0x26f15a)
  t309 = extract<63:56>(v7004)
  t310 = extract<55:48>(v7004)
  t311 = extract<47:40>(v7004)
  t312 = extract<39:32>(v7004)
  t313 = extract<31:24>(v7004)
  t314 = extract<23:16>(v7004)
  t315 = extract<15:8>(v7004)
  t316 = extract<63:56>(v6884)
  t317 = extract<55:48>(v6884)
  t318 = extract<47:40>(v6884)
  t319 = extract<39:32>(v6884)
  t320 = extract<31:24>(v6884)
  t321 = extract<23:16>(v6884)
  t322 = extract<15:8>(v6884)
  t323 = extract<63:56>(v6978)
  t324 = extract<55:48>(v6978)
  t325 = extract<47:40>(v6978)
  t326 = extract<39:32>(v6978)
  t327 = extract<31:24>(v6978)
  t328 = extract<23:16>(v6978)
  t329 = extract<15:8>(v6978)
  t330 = extract<63:56>(v7156)
  t331 = extract<55:48>(v7156)
  t332 = extract<47:40>(v7156)
  t333 = extract<39:32>(v7156)
  t334 = extract<31:24>(v7156)
  t335 = extract<23:16>(v7156)
  t336 = extract<15:8>(v7156)
  t337 = extract<63:56>(v7489)
  t338 = extract<55:48>(v7489)
  t339 = extract<47:40>(v7489)
  t340 = extract<39:32>(v7489)
  t341 = extract<31:24>(v7489)
  t342 = extract<23:16>(v7489)
  t343 = extract<15:8>(v7489)
  t344 = extract<63:56>(v7756)
  t345 = extract<55:48>(v7756)
  t346 = extract<47:40>(v7756)
  t347 = extract<39:32>(v7756)
  t348 = extract<31:24>(v7756)
  t349 = extract<23:16>(v7756)
  t350 = extract<15:8>(v7756)
  t351 = extract<63:56>(v7788)
  t352 = extract<55:48>(v7788)
  t353 = extract<47:40>(v7788)
  t354 = extract<39:32>(v7788)
  t355 = extract<31:24>(v7788)
  t356 = extract<23:16>(v7788)
  t357 = extract<15:8>(v7788)
  t358 = extract<63:56>(v7786)
  t359 = extract<55:48>(v7786)
  t360 = extract<47:40>(v7786)
  t361 = extract<39:32>(v7786)
  t362 = extract<31:24>(v7786)
  t363 = extract<23:16>(v7786)
  t364 = extract<15:8>(v7786)
  t365 = extract<7:0>(v7952)
  t366 = (0x2 * extract<7:0>(v7952))
  t367 = (0x3 * extract<7:0>(v7952))
  t368 = (0x4 * extract<7:0>(v7952))
  t369 = (0x5 * extract<7:0>(v7952))
  t370 = (0x6 * extract<7:0>(v7952))
  t371 = (0x7 * extract<7:0>(v7952))
  t372 = (0x8 * extract<7:0>(v7952))
  t373 = (0x9 * extract<7:0>(v7952))
  t374 = (0xa * extract<7:0>(v7952))
  t375 = (0xb * extract<7:0>(v7952))
  t376 = (0xc * extract<7:0>(v7952))
  t377 = (0xd * extract<7:0>(v7952))
  t378 = (0xe * extract<7:0>(v7952))
  t379 = (0xf * extract<7:0>(v7952))
  t380 = (0x10 * extract<7:0>(v7952))
  t381 = (0x11 * extract<7:0>(v7952))
  t382 = (0x12 * extract<7:0>(v7952))
  t383 = (0x13 * extract<7:0>(v7952))
  t384 = (0x14 * extract<7:0>(v7952))
  t385 = (0x15 * extract<7:0>(v7952))
  t386 = (0x16 * extract<7:0>(v7952))
  t387 = (0x17 * extract<7:0>(v7952))
  t388 = (0x18 * extract<7:0>(v7952))
  t389 = (0x19 * extract<7:0>(v7952))
  t390 = (0x1a * extract<7:0>(v7952))
  t391 = (0x1b * extract<7:0>(v7952))
  t392 = (0x1c * extract<7:0>(v7952))
  t393 = (0x1d * extract<7:0>(v7952))
  t394 = (0x1e * extract<7:0>(v7952))
  t395 = (0x1f * extract<7:0>(v7952))
  t396 = (0x20 * extract<7:0>(v7952))
  t397 = (0x21 * extract<7:0>(v7952))
  t398 = (0x22 * extract<7:0>(v7952))
  t399 = (0x23 * extract<7:0>(v7952))
  t400 = (0x24 * extract<7:0>(v7952))
  t401 = (0x25 * extract<7:0>(v7952))
  t402 = (0x26 * extract<7:0>(v7952))
  t403 = (0x27 * extract<7:0>(v7952))
  t404 = (0x28 * extract<7:0>(v7952))
  t405 = (0x29 * extract<7:0>(v7952))
  t406 = (0x2a * extract<7:0>(v7952))
  t407 = (0x2b * extract<7:0>(v7952))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14174466f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142a4a6f9: mov rbp, rsp
    rbp = v2770;

    // 0x142a4a703: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142a4a70f: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x142a4a717: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x142a4a730: mov r10, rcx
    r10 = v2811;

    // 0x142a4a74e: mov rdi, rcx
    rdi = v2844;

    // 0x142a4a751: mov r9, rcx
    r9 = v2844;

    // 0x142a4a754: xor rdi, rax
    rdi = v2846;

    // 0x142a4a75b: mov rdx, rdi
    rdx = v2859;

    // 0x142a4a76a: mov rbx, rdi
    rbx = v2859;

    // 0x142a4a78b: mov rdx, r9
    rdx = v2850;

    // 0x142a4a78e: mov r13, r9
    r13 = v2850;

    // 0x142a4a791: xor rdx, rax
    rdx = v2926;

    // 0x142a4a798: mov r10, rdx
    r10 = v2939;

    // 0x142a4a7a0: mov rcx, rdx
    rcx = v2939;

    // 0x142a4a7bc: sub rdi, r11
    rdi = t1;

    // 0x142a4a7c6: mov r8, r10
    r8 = v3000;

    // 0x142a4a7e8: mov r10, r13
    r10 = v2930;

    // 0x142a4a7ef: mov rbx, r13
    rbx = v2930;

    // 0x142a4a7f2: xor rbx, rax
    rbx = v3038;

    // 0x142a4a7f9: mov rdx, rbx
    rdx = v3062;

    // 0x142a4a800: mov r13, r12
    r13 = v2673;

    // 0x142a4a803: mov r12, rbx
    r12 = v3062;

    // 0x142a4a849: mov r14, r10
    r14 = v3040;

    // 0x142a4a84c: xor r14, rax
    r14 = v3171;

    // 0x142a4a853: mov rdx, r14
    rdx = v3182;

    // 0x142a4a85a: mov r12, r14
    r12 = v3182;

    // 0x142a4a8a2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2807;

    // 0x142a4a8bf: mov rsi, rcx
    rsi = v3318;

    // 0x142a4a8ff: mov r15, rdx
    r15 = v3389;

    // 0x142a4a902: sub rax, r11
    rax = t2;

    // 0x142a4a905: sub rax, rdi
    rax = v3395;

    // 0x142a4a908: add r11, qword ptr [rbp - 0x10]
    r11 = t3;

    // 0x142a4a90c: add r11, rdi
    r11 = v3411;

    // 0x142a4a916: imul rax, r10
    rax = v3403;

    // 0x142a4a91a: add r11, rax
    r11 = t4;

    // 0x142a4a924: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x142a4a92f: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x142a4a93a: mov rax, qword ptr [r13 + 0x50]
    rax = v2054;

    // 0x142a4a945: mov rdx, qword ptr [r13 + 0x88]
    rdx = v2058;

    // 0x142a4a94c: mov rax, qword ptr [r13 + 0xa8]
    rax = v2315;

    // 0x142a4a957: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x142a4a965: mov rdi, qword ptr [r13 + 0x100]
    rdi = v2055;

    // 0x142a4a96c: mov rax, qword ptr [r13 + 0x120]
    rax = v2057;

    // 0x142a4a97a: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x142a4a996: mov r14, r11
    r14 = v3556;

    // 0x142a4a99c: mov r12, rdi
    r12 = v3526;

    // 0x142a4a99f: lea rbx, [r11 + rdi]
    rbx = v3526;

    // 0x142a4a9a7: mov r13, rdi
    r13 = v3526;

    // 0x142a4a9aa: shr rdi, 0x25
    rdi = t5;

    // 0x142a4a9ae: mov rax, r11
    rax = v3556;

    // 0x142a4a9c1: mov r8, rdx
    r8 = v3498;

    // 0x142a4a9c4: and r8, rax
    r8 = t6;

    // 0x142a4a9c7: and r12, rax
    r12 = t7;

    // 0x142a4a9ca: add r14, r14
    r14 = v3560;

    // 0x142a4a9cd: mov rcx, rbx
    rcx = v3569;

    // 0x142a4a9d0: and rcx, rax
    rcx = t8;

    // 0x142a4a9d3: lea rax, [rbx + rdx]
    rax = t9;

    // 0x142a4a9d7: sub rax, r14
    rax = v3642;

    // 0x142a4a9de: shr r13, 0x26
    r13 = t10;

    // 0x142a4a9e2: shr rdx, 0x26
    rdx = t11;

    // 0x142a4a9eb: seta sil
    rsi = t12;

    // 0x142a4a9ef: sub rbx, r14
    rbx = v3569;

    // 0x142a4a9f2: add edx, r13d
    rdx = t13;

    // 0x142a4a9f5: add edx, r11d
    rdx = t13;

    // 0x142a4aa02: and rbx, r11
    rbx = t14;

    // 0x142a4aa05: and rax, r11
    rax = t15;

    // 0x142a4aa0b: adc edx, esi
    rdx = t16;

    // 0x142a4aa10: sbb edx, edi
    rdx = t16;

    // 0x142a4aa12: shl rdx, 0x26
    rdx = t17;

    // 0x142a4aa16: or rdx, rax
    rdx = t18;

    // 0x142a4aa19: mov rax, r9
    rax = v2963;

    // 0x142a4aa1c: sub rax, rdx
    rax = t19;

    // 0x142a4aa1f: mov r8, qword ptr [rbp - 0x40]
    r8 = v3263;

    // 0x142a4aa27: mov rsi, r15
    rsi = v3393;

    // 0x142a4aa2a: mov rcx, r15
    rcx = v3393;

    // 0x142a4aa2d: sub rcx, rdx
    rcx = t20;

    // 0x142a4aa30: add rdx, rax
    rdx = v3771;

    // 0x142a4aa33: sub rcx, rax
    rcx = v3798;

    // 0x142a4aa36: imul rcx, r10
    rcx = v3814;

    // 0x142a4aa4e: mov r15, qword ptr [rbp - 0x28]
    r15 = v2807;

    // 0x142a4aa55: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3500;

    // 0x142a4aa74: mov rdi, rsi
    rdi = v3794;

    // 0x142a4aa7a: sub rax, rcx
    rax = v3886;

    // 0x142a4aa7d: imul rax, r10
    rax = v3894;

    // 0x142a4aa84: mov rsi, rdx
    rsi = v3850;

    // 0x142a4aa87: add rbx, rcx
    rbx = v3906;

    // 0x142a4aa9a: mov rcx, r9
    rcx = v3852;

    // 0x142a4aaad: mov rcx, rsi
    rcx = v3914;

    // 0x142a4aac7: add rsi, rdx
    rsi = v3981;

    // 0x142a4aadf: add rdi, rsi
    rdi = v3884;

    // 0x142a4aae9: sub rax, rsi
    rax = v4010;

    // 0x142a4ab0a: mov rax, qword ptr [rbp - 0x10]
    rax = v2811;

    // 0x142a4ab1e: mov rax, qword ptr [rbp - 0x38]
    rax = v2907;

    // 0x142a4ab29: add rdi, rax
    rdi = v4091;

    // 0x142a4ab4a: mov r14, qword ptr [rbp - 0x68]
    r14 = v2792;

    // 0x142a4ab4e: mov r13, r14
    r13 = v4151;

    // 0x142a4ab51: xor r13, r8
    r13 = v4149;

    // 0x142a4ab58: mov rsi, r13
    rsi = v4162;

    // 0x142a4ab68: mov r11, r13
    r11 = v4162;

    // 0x142a4ab8c: mov r10, r14
    r10 = v4151;

    // 0x142a4ab8f: xor r10, rax
    r10 = v4222;

    // 0x142a4ab96: mov rsi, r10
    rsi = v4233;

    // 0x142a4ab9d: mov r9, r10
    r9 = v4233;

    // 0x142a4abc5: mov r8, r14
    r8 = v4151;

    // 0x142a4abc8: xor r8, rax
    r8 = v4295;

    // 0x142a4abcf: mov rsi, r8
    rsi = v4306;

    // 0x142a4abd6: mov r10, r8
    r10 = v4306;

    // 0x142a4abf6: mov rsi, rcx
    rsi = v4347;

    // 0x142a4ac0a: mov rdx, r11
    rdx = v4273;

    // 0x142a4ac25: mov rax, qword ptr [rbp - 0x88]
    rax = v3318;

    // 0x142a4ac2c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4051;

    // 0x142a4ac38: mov r8, r14
    r8 = v4151;

    // 0x142a4ac3b: mov r11, qword ptr [rbp - 0x98]
    r11 = v3826;

    // 0x142a4ac42: sub r8, r11
    r8 = v4437;

    // 0x142a4ac49: add r8, r11
    r8 = v4439;

    // 0x142a4ac53: mov r11, qword ptr [rbp - 0x20]
    r11 = v3350;

    // 0x142a4ac5e: mov rax, r9
    rax = v4400;

    // 0x142a4ac72: xor r14, r9
    r14 = v4496;

    // 0x142a4ac79: mov rsi, r14
    rsi = v4505;

    // 0x142a4ac80: mov r10, r14
    r10 = v4505;

    // 0x142a4ac98: mov r13, qword ptr [rbp - 0x90]
    r13 = v3485;

    // 0x142a4acd4: mov rax, qword ptr [rbp - 0x38]
    rax = v4123;

    // 0x142a4acdb: add rax, r15
    rax = v4619;

    // 0x142a4acde: sub rax, rdi
    rax = v4627;

    // 0x142a4acf2: add r12, rdi
    r12 = v4653;

    // 0x142a4acf5: mov r15, qword ptr [rbp - 0x88]
    r15 = v3318;

    // 0x142a4ad00: add r12, rcx
    r12 = v4661;

    // 0x142a4ad14: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2807;

    // 0x142a4ad3c: mov r14, r11
    r14 = v4472;

    // 0x142a4ad4f: sub rcx, rdx
    rcx = v4747;

    // 0x142a4ad66: add rax, rdx
    rax = v4773;

    // 0x142a4ad7a: mov r12, r15
    r12 = v4669;

    // 0x142a4ad7d: add rcx, rsi
    rcx = v4791;

    // 0x142a4ad91: mov rdx, r13
    rdx = v4540;

    // 0x142a4ad94: xor rdx, rax
    rdx = t21;

    // 0x142a4ad97: imul rdx, rax
    rdx = t22;

    // 0x142a4ad9b: mov rsi, rdx
    rsi = v4835;

    // 0x142a4ad9e: shr rsi, 0x3c
    rsi = t23;

    // 0x142a4ada4: mov r11, rdi
    r11 = v4696;

    // 0x142a4adad: mov rdi, rdx
    rdi = v4835;

    // 0x142a4adb2: shr rdi, cl
    rdi = t24;

    // 0x142a4adb5: mov ecx, esi
    rcx = t25;

    // 0x142a4adb7: shr rdi, cl
    rdi = t26;

    // 0x142a4adba: xor rdi, rdx
    rdi = t27;

    // 0x142a4adbd: imul rdi, rax
    rdi = t28;

    // 0x142a4adcb: mov rax, r13
    rax = v4540;

    // 0x142a4adce: xor rax, rdx
    rax = t29;

    // 0x142a4add1: imul rax, rdx
    rax = t30;

    // 0x142a4add5: mov rsi, rax
    rsi = v4910;

    // 0x142a4add8: shr rsi, 0x3c
    rsi = t31;

    // 0x142a4addc: mov r8, rax
    r8 = v4910;

    // 0x142a4ade1: shr r8, cl
    r8 = t32;

    // 0x142a4ade4: mov ecx, esi
    rcx = t33;

    // 0x142a4ade6: shr r8, cl
    r8 = t34;

    // 0x142a4ade9: xor r8, rax
    r8 = t35;

    // 0x142a4adec: mov r10, r8
    r10 = v4944;

    // 0x142a4adf9: mov r9, r13
    r9 = v4540;

    // 0x142a4adfc: xor r9, rax
    r9 = t36;

    // 0x142a4adff: imul r9, rax
    r9 = t37;

    // 0x142a4ae03: mov rsi, r9
    rsi = v4964;

    // 0x142a4ae06: shr rsi, 0x3c
    rsi = t38;

    // 0x142a4ae0a: mov r8, r9
    r8 = v4964;

    // 0x142a4ae0f: shr r8, cl
    r8 = t39;

    // 0x142a4ae12: mov ecx, esi
    rcx = t40;

    // 0x142a4ae14: shr r8, cl
    r8 = t41;

    // 0x142a4ae17: imul r10, rdx
    r10 = t42;

    // 0x142a4ae1b: xor r8, r9
    r8 = t43;

    // 0x142a4ae1e: imul r8, rax
    r8 = t44;

    // 0x142a4ae22: xor r8, rdi
    r8 = t45;

    // 0x142a4ae2f: mov rdx, r13
    rdx = v4540;

    // 0x142a4ae32: xor rdx, rax
    rdx = t46;

    // 0x142a4ae35: imul rdx, rax
    rdx = t47;

    // 0x142a4ae39: mov rsi, rdx
    rsi = v5031;

    // 0x142a4ae3c: shr rsi, 0x3c
    rsi = t48;

    // 0x142a4ae40: mov r9, rdx
    r9 = v5031;

    // 0x142a4ae45: shr r9, cl
    r9 = t49;

    // 0x142a4ae48: mov ecx, esi
    rcx = t50;

    // 0x142a4ae4a: shr r9, cl
    r9 = t51;

    // 0x142a4ae57: xor rcx, r8
    rcx = t52;

    // 0x142a4ae5a: xor r9, rdx
    r9 = t53;

    // 0x142a4ae5d: imul r9, rax
    r9 = t54;

    // 0x142a4ae61: xor r9, rdi
    r9 = t55;

    // 0x142a4ae6e: xor rax, r9
    rax = t56;

    // 0x142a4ae71: xor r10, rdi
    r10 = t57;

    // 0x142a4ae85: add rdx, r10
    rdx = t58;

    // 0x142a4ae8b: or rax, rcx
    rax = t59;

    // 0x142a4ae8e: sete r9b
    r9 = t60;

    // 0x142a4ae9c: xor r13, rax
    r13 = t61;

    // 0x142a4ae9f: imul r13, rax
    r13 = t62;

    // 0x142a4aea3: mov rsi, r13
    rsi = v5154;

    // 0x142a4aea6: shr rsi, 0x3c
    rsi = t63;

    // 0x142a4aeaa: mov r10, r13
    r10 = v5154;

    // 0x142a4aeaf: shr r10, cl
    r10 = t64;

    // 0x142a4aeb2: mov ecx, esi
    rcx = t65;

    // 0x142a4aeb4: shr r10, cl
    r10 = t66;

    // 0x142a4aeb7: xor r10, r13
    r10 = t67;

    // 0x142a4aeba: imul r10, rax
    r10 = t68;

    // 0x142a4aebe: xor r10, rdi
    r10 = t69;

    // 0x142a4aed0: sete dil
    rdi = t70;

    // 0x142a4aede: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2930;

    // 0x142a4aee2: xor rcx, rax
    rcx = v5225;

    // 0x142a4aee9: mov rsi, rcx
    rsi = v5236;

    // 0x142a4aef0: mov r10, rcx
    r10 = v5236;

    // 0x142a4aef3: mov r8, rcx
    r8 = v5236;

    // 0x142a4af03: and edi, r9d
    rdi = t71;

    // 0x142a4af1c: imul rdx, rdi
    rdx = t72;

    // 0x142a4af23: mov r15, r11
    r15 = v4850;

    // 0x142a4af37: sub rdi, rdx
    rdi = t73;

    // 0x142a4af3e: add rdi, rdx
    rdi = v5321;

    // 0x142a4af41: mov rax, r10
    rax = v5303;

    // 0x142a4af44: sub rax, rdi
    rax = t74;

    // 0x142a4af51: mov r8, qword ptr [rbp - 0x50]
    r8 = v3556;

    // 0x142a4af55: mov r10, r8
    r10 = v5381;

    // 0x142a4af58: xor r10, rdx
    r10 = v5379;

    // 0x142a4af5f: mov rsi, r10
    rsi = v5392;

    // 0x142a4af66: mov r9, r10
    r9 = v5392;

    // 0x142a4af7d: add r13, rax
    r13 = t75;

    // 0x142a4af91: mov r10, r8
    r10 = v5381;

    // 0x142a4af94: xor r10, rax
    r10 = v5446;

    // 0x142a4af9b: mov rsi, r10
    rsi = v5457;

    // 0x142a4afa2: mov rdx, r10
    rdx = v5457;

    // 0x142a4afc6: mov r11, rax
    r11 = v5510;

    // 0x142a4afda: mov r9, r8
    r9 = v5381;

    // 0x142a4afdd: xor r9, rax
    r9 = v5530;

    // 0x142a4afe4: mov rsi, r9
    rsi = v5541;

    // 0x142a4afeb: mov r10, r9
    r10 = v5541;

    // 0x142a4b016: mov rax, qword ptr [rbp - 0x40]
    rax = v3263;

    // 0x142a4b025: mov rax, r11
    rax = v5517;

    // 0x142a4b038: mov r10, r8
    r10 = v5381;

    // 0x142a4b03b: xor r10, r9
    r10 = v5647;

    // 0x142a4b042: mov rsi, r10
    rsi = v5658;

    // 0x142a4b049: mov r11, r10
    r11 = v5658;

    // 0x142a4b05d: mov rcx, r14
    rcx = v4736;

    // 0x142a4b087: mov r10, rsi
    r10 = v5744;

    // 0x142a4b098: mov rcx, r8
    rcx = v5381;

    // 0x142a4b09b: xor rcx, rax
    rcx = v5764;

    // 0x142a4b0a2: mov rsi, rcx
    rsi = v5775;

    // 0x142a4b0a9: mov r9, rcx
    r9 = v5775;

    // 0x142a4b0ac: mov r8, rcx
    r8 = v5775;

    // 0x142a4b0c7: add r13, rdi
    r13 = v5361;

    // 0x142a4b0ca: mov rax, r9
    rax = v5821;

    // 0x142a4b0cd: sub rax, r13
    rax = t76;

    // 0x142a4b0da: add rsi, rax
    rsi = t77;

    // 0x142a4b0dd: mov r8, qword ptr [rbp - 0x68]
    r8 = v2792;

    // 0x142a4b0e1: mov rdx, r8
    rdx = v5867;

    // 0x142a4b0ee: xor rdx, rdi
    rdx = v5871;

    // 0x142a4b0f5: mov rax, rdx
    rax = v5880;

    // 0x142a4b0fc: mov r11, rdx
    r11 = v5880;

    // 0x142a4b12b: mov r14, r12
    r14 = v4803;

    // 0x142a4b138: lea r12, [rsi + r13]
    r12 = v5839;

    // 0x142a4b146: sub r15, r12
    r15 = t78;

    // 0x142a4b154: mov rax, r11
    rax = v5926;

    // 0x142a4b157: sub rax, r13
    rax = t79;

    // 0x142a4b15a: sub rax, rsi
    rax = v6012;

    // 0x142a4b15d: sub rax, r15
    rax = v6020;

    // 0x142a4b16a: add rdi, rax
    rdi = t80;

    // 0x142a4b16d: mov rdx, r8
    rdx = v5867;

    // 0x142a4b170: mov rsi, r8
    rsi = v5867;

    // 0x142a4b17d: xor rdx, r10
    rdx = v6050;

    // 0x142a4b184: mov rax, rdx
    rax = v6059;

    // 0x142a4b18b: mov r13, rdx
    r13 = v6059;

    // 0x142a4b1a3: mov r10, r8
    r10 = v5867;

    // 0x142a4b1b0: xor r10, rbx
    r10 = v6107;

    // 0x142a4b1b7: mov rax, r10
    rax = v6116;

    // 0x142a4b1be: mov rdx, r10
    rdx = v6116;

    // 0x142a4b1d3: mov rax, qword ptr [rbp - 0x10]
    rax = v4595;

    // 0x142a4b1d7: mov r9, r14
    r9 = v5961;

    // 0x142a4b1fc: mov rax, r8
    rax = v5867;

    // 0x142a4b209: xor rax, r13
    rax = v6214;

    // 0x142a4b210: mov r8, rax
    r8 = v6223;

    // 0x142a4b217: mov rbx, rax
    rbx = v6223;

    // 0x142a4b226: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4022;

    // 0x142a4b22d: mov r8, qword ptr [rbp - 0x18]
    r8 = v4422;

    // 0x142a4b231: mov r14, qword ptr [rbp - 0xe8]
    r14 = v4453;

    // 0x142a4b25d: mov rax, rsi
    rax = v6048;

    // 0x142a4b26a: xor rax, rbx
    rax = v6319;

    // 0x142a4b271: mov r14, rax
    r14 = v6328;

    // 0x142a4b278: mov r8, rax
    r8 = v6328;

    // 0x142a4b291: mov r14, qword ptr [rbp - 0xe0]
    r14 = v4675;

    // 0x142a4b298: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4805;

    // 0x142a4b2cb: xor rsi, rbx
    rsi = v6415;

    // 0x142a4b2d2: mov rax, rsi
    rax = v6424;

    // 0x142a4b2d9: mov r14, rsi
    r14 = v6424;

    // 0x142a4b2f7: sub r14, qword ptr [rbp - 0xb8]
    r14 = t81;

    // 0x142a4b2fe: sub r14, qword ptr [rbp - 0x48]
    r14 = v6489;

    // 0x142a4b302: sub r14, r15
    r14 = v6497;

    // 0x142a4b305: sub r14, rdi
    r14 = v6505;

    // 0x142a4b312: add rcx, r14
    rcx = t82;

    // 0x142a4b315: add r12, qword ptr [rbp - 0xa0]
    r12 = t83;

    // 0x142a4b31c: add r12, r15
    r12 = v6531;

    // 0x142a4b31f: add r12, rdi
    r12 = v6539;

    // 0x142a4b32c: add rax, r12
    rax = t84;

    // 0x142a4b333: mov r14, r9
    r14 = v6464;

    // 0x142a4b336: add rax, rcx
    rax = v6557;

    // 0x142a4b347: mov r15, qword ptr [rbp - 0x90]
    r15 = v3485;

    // 0x142a4b34e: mov rsi, r15
    rsi = v6592;

    // 0x142a4b351: and rsi, rcx
    rsi = t85;

    // 0x142a4b354: add rsi, rsi
    rsi = t86;

    // 0x142a4b357: add rcx, r15
    rcx = t87;

    // 0x142a4b35a: mov rdx, rcx
    rdx = v6611;

    // 0x142a4b35d: sub rcx, rsi
    rcx = t88;

    // 0x142a4b360: mov rdi, r15
    rdi = v6592;

    // 0x142a4b36d: and rdi, rax
    rdi = t89;

    // 0x142a4b370: and rdx, rax
    rdx = t90;

    // 0x142a4b373: and rcx, rax
    rcx = t91;

    // 0x142a4b376: mov rsi, r15
    rsi = v6592;

    // 0x142a4b379: shr rsi, 0x26
    rsi = t92;

    // 0x142a4b37d: mov r8, r15
    r8 = v6592;

    // 0x142a4b380: shr r8, 0x25
    r8 = t93;

    // 0x142a4b384: and r8d, 0x4de2b4
    r8 = t94;

    // 0x142a4b390: seta bl
    rbx = t95;

    // 0x142a4b393: or ebx, r8d
    rbx = t96;

    // 0x142a4b399: adc esi, 0
    rsi = t97;

    // 0x142a4b39c: sub esi, ebx
    rsi = t98;

    // 0x142a4b39e: add esi, 0x26f15a
    rsi = t99;

    // 0x142a4b3a4: shl rsi, 0x26
    rsi = t100;

    // 0x142a4b3a8: or rsi, rcx
    rsi = t101;

    // 0x142a4b3ab: mov rdi, rsi
    rdi = v6747;

    // 0x142a4b3ae: sub rdi, r15
    rdi = t102;

    // 0x142a4b3b6: add rdi, r15
    rdi = v6592;

    // 0x142a4b3b9: mov r11, qword ptr [rbp - 0x40]
    r11 = v5614;

    // 0x142a4b3bd: mov r9, r11
    r9 = v6776;

    // 0x142a4b3c0: or r9, qword ptr [rbp - 0x20]
    r9 = v5744;

    // 0x142a4b3c4: mov rax, qword ptr [rbp - 0x120]
    rax = v3472;

    // 0x142a4b3cb: sub rax, rdi
    rax = t103;

    // 0x142a4b3ce: mov rdx, r9
    rdx = v6780;

    // 0x142a4b3d5: mov r8, qword ptr [rbp - 0x38]
    r8 = v4123;

    // 0x142a4b3d9: sub r8, rdi
    r8 = t104;

    // 0x142a4b3dc: sub r8, rdx
    r8 = v6805;

    // 0x142a4b3df: mov r10, r8
    r10 = v6813;

    // 0x142a4b3ec: add r8, r10
    r8 = t105;

    // 0x142a4b3ef: add rdi, rdx
    rdi = v6768;

    // 0x142a4b3f2: sub rax, rdx
    rax = v6789;

    // 0x142a4b3f5: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5993;

    // 0x142a4b3fd: add rdi, r8
    rdi = v6833;

    // 0x142a4b400: sub rax, r8
    rax = v6841;

    // 0x142a4b403: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6164;

    // 0x142a4b407: or rdx, r14
    rdx = v6569;

    // 0x142a4b40e: add rax, rdi
    rax = v6855;

    // 0x142a4b411: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5720;

    // 0x142a4b41f: mov rbx, r15
    rbx = v6592;

    // 0x142a4b422: sub rbx, rsi
    rbx = t106;

    // 0x142a4b42c: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2807;

    // 0x142a4b44f: mov rdi, rdx
    rdi = v6873;

    // 0x142a4b452: or rdi, rcx
    rdi = v6849;

    // 0x142a4b455: or r10, rdi
    r10 = v6951;

    // 0x142a4b458: imul rbx, r10
    rbx = v6903;

    // 0x142a4b45c: add rbx, rsi
    rbx = t107;

    // 0x142a4b45f: mov rsi, qword ptr [rbp - 0x108]
    rsi = v4573;

    // 0x142a4b474: mov r12, qword ptr [rbp - 0x128]
    r12 = v3075;

    // 0x142a4b47b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6571;

    // 0x142a4b48d: setne bl
    rbx = t108;

    // 0x142a4b4a6: or bl, byte ptr [rbp - 2]
    rbx = t108;

    // 0x142a4b4a9: mov r13, qword ptr [rbp - 0x20]
    r13 = v5744;

    // 0x142a4b4c6: imul r8, rsi
    r8 = v7109;

    // 0x142a4b4d7: imul rsi, qword ptr [rbp - 0x70]
    rsi = v3500;

    // 0x142a4b4e4: mov rax, qword ptr [rbp - 0x68]
    rax = v2792;

    // 0x142a4b4e8: mov rsi, rax
    rsi = v7140;

    // 0x142a4b4eb: sub rsi, r15
    rsi = t109;

    // 0x142a4b4ee: imul rsi, r10
    rsi = v7144;

    // 0x142a4b4f2: add rsi, r15
    rsi = t110;

    // 0x142a4b500: mov r8, qword ptr [rbp - 0x130]
    r8 = v3528;

    // 0x142a4b507: sub r8, rsi
    r8 = v7177;

    // 0x142a4b50a: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5329;

    // 0x142a4b50e: or rdi, rbx
    rdi = v7187;

    // 0x142a4b511: or rdi, r11
    rdi = v6776;

    // 0x142a4b514: or rdi, r13
    rdi = v7082;

    // 0x142a4b517: mov r15, r13
    r15 = v7082;

    // 0x142a4b51e: add rdi, rsi
    rdi = v7175;

    // 0x142a4b529: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3826;

    // 0x142a4b530: sub rdi, rsi
    rdi = v7235;

    // 0x142a4b537: add rdi, rsi
    rdi = v7175;

    // 0x142a4b548: mov r8, qword ptr [rbp - 0x138]
    r8 = v3541;

    // 0x142a4b54f: sub r8, rdi
    r8 = v7266;

    // 0x142a4b556: sub rsi, rdi
    rsi = v7259;

    // 0x142a4b559: mov r10, rdi
    r10 = v7249;

    // 0x142a4b55c: sub rsi, r9
    rsi = v7280;

    // 0x142a4b56c: add r10, r9
    r10 = v7276;

    // 0x142a4b56f: mov rsi, r8
    rsi = v7268;

    // 0x142a4b572: sub rsi, r9
    rsi = v7316;

    // 0x142a4b575: mov r13, rcx
    r13 = v6849;

    // 0x142a4b57c: add r10, rdi
    r10 = v7328;

    // 0x142a4b57f: sub rsi, rdi
    rsi = v7318;

    // 0x142a4b586: add rsi, r10
    rsi = v7332;

    // 0x142a4b591: mov rax, qword ptr [rbp - 0x100]
    rax = v5101;

    // 0x142a4b598: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5303;

    // 0x142a4b59f: sub rdx, rax
    rdx = t111;

    // 0x142a4b5ac: add rcx, rdx
    rcx = t112;

    // 0x142a4b5b3: add rcx, rax
    rcx = v7371;

    // 0x142a4b5b6: mov rax, qword ptr [rbp - 0x58]
    rax = v5821;

    // 0x142a4b5ba: sub rax, rcx
    rax = t113;

    // 0x142a4b5c7: add rdx, rax
    rdx = t114;

    // 0x142a4b5ce: mov rax, qword ptr [rbp - 0xb0]
    rax = v5926;

    // 0x142a4b5d5: sub rax, rcx
    rax = t115;

    // 0x142a4b5d8: sub rax, rdx
    rax = v7431;

    // 0x142a4b5e5: add rsi, rax
    rsi = t116;

    // 0x142a4b5e8: add rcx, qword ptr [rbp - 0xa0]
    rcx = t117;

    // 0x142a4b5ef: mov rax, qword ptr [rbp - 0x10]
    rax = v6164;

    // 0x142a4b5f7: add rcx, rdx
    rcx = v7457;

    // 0x142a4b604: add rdx, rcx
    rdx = t118;

    // 0x142a4b607: add rdx, rsi
    rdx = v7481;

    // 0x142a4b626: mov r9, qword ptr [rbp - 0x60]
    r9 = v5274;

    // 0x142a4b62a: imul rsi, r9
    rsi = t119;

    // 0x142a4b638: add rdx, rsi
    rdx = t120;

    // 0x142a4b63f: sub rsi, rdx
    rsi = v7514;

    // 0x142a4b642: lea rdi, [rsi + rcx]
    rdi = t121;

    // 0x142a4b64a: sub rsi, rdi
    rsi = v7532;

    // 0x142a4b657: add r8, rsi
    r8 = t122;

    // 0x142a4b65e: sub rsi, r8
    rsi = v7546;

    // 0x142a4b66b: add r10, rsi
    r10 = t123;

    // 0x142a4b672: imul r9, rcx
    r9 = t124;

    // 0x142a4b676: sub rsi, r10
    rsi = v7568;

    // 0x142a4b679: add rcx, rsi
    rcx = t125;

    // 0x142a4b680: sub rsi, rcx
    rsi = v7594;

    // 0x142a4b68d: add r11, rsi
    r11 = t126;

    // 0x142a4b694: add r9, qword ptr [rbp - 0xa8]
    r9 = t127;

    // 0x142a4b69b: add r9, rdx
    r9 = v7636;

    // 0x142a4b69e: add r9, rdi
    r9 = v7644;

    // 0x142a4b6a1: add r9, r8
    r9 = v7652;

    // 0x142a4b6a4: add r9, r10
    r9 = v7660;

    // 0x142a4b6a7: add r9, rcx
    r9 = v7668;

    // 0x142a4b6aa: add r9, r11
    r9 = v7676;

    // 0x142a4b6ad: add r9, qword ptr [rbp - 0x18]
    r9 = t128;

    // 0x142a4b6bb: add rax, r9
    rax = t129;

    // 0x142a4b6c5: pop rbp
    rbp = v2057;

    // 0x14047d143: mov rsp, r12
    rsp = v7002;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6884;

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
    r14 = v6978;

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
    rax = v7156;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7216;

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
    rdx = v7352;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401b0bc0: mov rsi, rdx
    rsi = v7792;

    // 0x1401b0bc3: mov rdi, rcx
    rdi = v7736;

    // 0x1401b0bd0: mov rdx, rcx
    rdx = v7736;

    // 0x1401b0bd3: imul rdx, rax
    rdx = t130;

    // 0x1401b0bd7: mov rbx, rdx
    rbx = v7866;

    // 0x1401b0bda: shr rbx, 0x20
    rbx = t131;

    // 0x1401b0bde: mov rcx, rdx
    rcx = v7866;

    // 0x1401b0be1: shr rcx, 0x3c
    rcx = t132;

    // 0x1401b0be5: shr rbx, cl
    rbx = t133;

    // 0x1401b0be8: xor rbx, rdx
    rbx = t134;

    // 0x1401b0beb: imul rbx, rax
    rbx = t135;

    // 0x1401b0bef: xor rbx, rdi
    rbx = t136;

    // 0x1401b0bfc: imul rax, rbx
    rax = t137;

    // 0x1401b0c0a: xor rcx, rdi
    rcx = t138;

    // 0x1401b0c0d: xor rcx, rax
    rcx = t139;

    // 0x1401b0c1a: imul rax, rbx
    rax = t140;

    // 0x1401b0c28: xor r8, rax
    r8 = t141;

    // 0x1401b0c35: imul rax, rbx
    rax = t142;

    // 0x1401b0c40: sub r9, rax
    r9 = t143;

    // 0x1401b0c43: xor edx, edx
    rdx = 0x0;

    // 0x1401b0c45: call r9
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t144;
    *(uint8_t*)0x7fff001fee4e = t145;
    *(uint8_t*)0x7fff001fee4d = t146;
    *(uint8_t*)0x7fff001fee4c = t147;
    *(uint8_t*)0x7fff001fee4b = t148;
    *(uint8_t*)0x7fff001fee4a = t149;
    *(uint8_t*)0x7fff001fee49 = t150;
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
    *(uint8_t*)0x7fff001fee77 = t151;
    *(uint8_t*)0x7fff001fee76 = t152;
    *(uint8_t*)0x7fff001fee75 = t153;
    *(uint8_t*)0x7fff001fee74 = t154;
    *(uint8_t*)0x7fff001fee73 = t155;
    *(uint8_t*)0x7fff001fee72 = t156;
    *(uint8_t*)0x7fff001fee71 = t157;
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
    *(uint8_t*)0x7fff001fee97 = t158;
    *(uint8_t*)0x7fff001fee96 = t159;
    *(uint8_t*)0x7fff001fee95 = t160;
    *(uint8_t*)0x7fff001fee94 = t161;
    *(uint8_t*)0x7fff001fee93 = t162;
    *(uint8_t*)0x7fff001fee92 = t163;
    *(uint8_t*)0x7fff001fee91 = t164;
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
    *(uint8_t*)0x7fff001feecf = t165;
    *(uint8_t*)0x7fff001feece = t166;
    *(uint8_t*)0x7fff001feecd = t167;
    *(uint8_t*)0x7fff001feecc = t168;
    *(uint8_t*)0x7fff001feecb = t169;
    *(uint8_t*)0x7fff001feeca = t170;
    *(uint8_t*)0x7fff001feec9 = t171;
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
    *(uint8_t*)0x7fff001fee27 = t172;
    *(uint8_t*)0x7fff001fee26 = t173;
    *(uint8_t*)0x7fff001fee25 = t174;
    *(uint8_t*)0x7fff001fee24 = t175;
    *(uint8_t*)0x7fff001fee23 = t176;
    *(uint8_t*)0x7fff001fee22 = t177;
    *(uint8_t*)0x7fff001fee21 = t178;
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
    *(uint8_t*)0x7fff001fef2f = t179;
    *(uint8_t*)0x7fff001fef2e = t180;
    *(uint8_t*)0x7fff001fef2d = t181;
    *(uint8_t*)0x7fff001fef2c = t182;
    *(uint8_t*)0x7fff001fef2b = t183;
    *(uint8_t*)0x7fff001fef2a = t184;
    *(uint8_t*)0x7fff001fef29 = t185;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t186;
    *(uint8_t*)0x7fff001fef3e = t187;
    *(uint8_t*)0x7fff001fef3d = t188;
    *(uint8_t*)0x7fff001fef3c = t189;
    *(uint8_t*)0x7fff001fef3b = t190;
    *(uint8_t*)0x7fff001fef3a = t191;
    *(uint8_t*)0x7fff001fef39 = t192;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t193;
    *(uint8_t*)0x7fff001fef46 = t194;
    *(uint8_t*)0x7fff001fef45 = t195;
    *(uint8_t*)0x7fff001fef44 = t196;
    *(uint8_t*)0x7fff001fef43 = t197;
    *(uint8_t*)0x7fff001fef42 = t198;
    *(uint8_t*)0x7fff001fef41 = t199;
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
    *(uint8_t*)0x7fff001fef67 = t200;
    *(uint8_t*)0x7fff001fef66 = t201;
    *(uint8_t*)0x7fff001fef65 = t202;
    *(uint8_t*)0x7fff001fef64 = t203;
    *(uint8_t*)0x7fff001fef63 = t204;
    *(uint8_t*)0x7fff001fef62 = t205;
    *(uint8_t*)0x7fff001fef61 = t206;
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
    *(uint8_t*)0x7fff001fef97 = t207;
    *(uint8_t*)0x7fff001fef96 = t208;
    *(uint8_t*)0x7fff001fef95 = t209;
    *(uint8_t*)0x7fff001fef94 = t210;
    *(uint8_t*)0x7fff001fef93 = t211;
    *(uint8_t*)0x7fff001fef92 = t212;
    *(uint8_t*)0x7fff001fef91 = t213;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t214;
    *(uint8_t*)0x7fff001fef9e = t215;
    *(uint8_t*)0x7fff001fef9d = t216;
    *(uint8_t*)0x7fff001fef9c = t217;
    *(uint8_t*)0x7fff001fef9b = t218;
    *(uint8_t*)0x7fff001fef9a = t219;
    *(uint8_t*)0x7fff001fef99 = t220;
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
    *(uint8_t*)0x7fff001fefb7 = t221;
    *(uint8_t*)0x7fff001fefb6 = t222;
    *(uint8_t*)0x7fff001fefb5 = t223;
    *(uint8_t*)0x7fff001fefb4 = t224;
    *(uint8_t*)0x7fff001fefb3 = t225;
    *(uint8_t*)0x7fff001fefb2 = t226;
    *(uint8_t*)0x7fff001fefb1 = t227;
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

    // 0x1403fab7d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141744680: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141744691: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142a4a6f8: push rbp
    *(uint8_t*)0x7fff001fee37 = t200;
    *(uint8_t*)0x7fff001fee36 = t201;
    *(uint8_t*)0x7fff001fee35 = t202;
    *(uint8_t*)0x7fff001fee34 = t203;
    *(uint8_t*)0x7fff001fee33 = t204;
    *(uint8_t*)0x7fff001fee32 = t205;
    *(uint8_t*)0x7fff001fee31 = t206;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142a4a70b: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x142a4a72c: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x46;
    *(uint8_t*)0x7fff001fee0e = 0xe7;
    *(uint8_t*)0x7fff001fee0d = 0x53;
    *(uint8_t*)0x7fff001fee0c = 0x8a;
    *(uint8_t*)0x7fff001fee0b = 0x3f;
    *(uint8_t*)0x7fff001fee0a = 0xb9;
    *(uint8_t*)0x7fff001fee09 = 0x43;
    *(uint64_t*)0x7fff001fee08 = v2807;

    // 0x142a4a733: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2811;

    // 0x142a4a7b8: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2907;

    // 0x142a4a7db: mov dword ptr [rbp - 0x80], eax
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x1;
    *(uint32_t*)0x7fff001fedb0 = 0x1;

    // 0x142a4a7eb: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2930;

    // 0x142a4a81b: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3011;

    // 0x142a4a834: mov dword ptr [rbp - 0x7c], ecx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x142a4a87d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x719a8fc050b90ce8;

    // 0x142a4a883: mov dword ptr [rbp - 0x78], ecx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x1;
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x142a4a890: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3263;

    // 0x142a4a8a6: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8aa8c9e10c0b0669;

    // 0x142a4a8a9: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142a4a8b9: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x8aa8c9e10c0b066a;

    // 0x142a4a8c2: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3318;

    // 0x142a4a8d5: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xeb9a37e170dcee34;

    // 0x142a4a8db: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3350;

    // 0x142a4a8eb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xeb9a37e170dcee33;

    // 0x142a4a8f1: mov dword ptr [rbp - 0x74], ecx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x142a4a91d: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v3075;

    // 0x142a4a928: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x5d;
    *(uint8_t*)0x7fff001fed96 = 0x9d;
    *(uint8_t*)0x7fff001fed95 = 0xe1;
    *(uint8_t*)0x7fff001fed94 = 0xbd;
    *(uint8_t*)0x7fff001fed93 = 0x73;
    *(uint8_t*)0x7fff001fed92 = 0x33;
    *(uint8_t*)0x7fff001fed91 = 0x8d;
    *(uint64_t*)0x7fff001fed90 = v3459;

    // 0x142a4a933: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t228;
    *(uint8_t*)0x7fff001fed16 = t229;
    *(uint8_t*)0x7fff001fed15 = t230;
    *(uint8_t*)0x7fff001fed14 = t231;
    *(uint8_t*)0x7fff001fed13 = t232;
    *(uint8_t*)0x7fff001fed12 = t233;
    *(uint8_t*)0x7fff001fed11 = t234;
    *(uint64_t*)0x7fff001fed10 = v3472;

    // 0x142a4a93e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t235;
    *(uint8_t*)0x7fff001feda6 = t236;
    *(uint8_t*)0x7fff001feda5 = t237;
    *(uint8_t*)0x7fff001feda4 = t238;
    *(uint8_t*)0x7fff001feda3 = t239;
    *(uint8_t*)0x7fff001feda2 = t240;
    *(uint8_t*)0x7fff001feda1 = t241;
    *(uint64_t*)0x7fff001feda0 = v3485;

    // 0x142a4a953: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v3500;

    // 0x142a4a95e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3513;

    // 0x142a4a973: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t242;
    *(uint8_t*)0x7fff001fed06 = t243;
    *(uint8_t*)0x7fff001fed05 = t244;
    *(uint8_t*)0x7fff001fed04 = t245;
    *(uint8_t*)0x7fff001fed03 = t246;
    *(uint8_t*)0x7fff001fed02 = t247;
    *(uint8_t*)0x7fff001fed01 = t248;
    *(uint64_t*)0x7fff001fed00 = v3528;

    // 0x142a4a981: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t249;
    *(uint8_t*)0x7fff001fecfe = t250;
    *(uint8_t*)0x7fff001fecfd = t251;
    *(uint8_t*)0x7fff001fecfc = t252;
    *(uint8_t*)0x7fff001fecfb = t253;
    *(uint8_t*)0x7fff001fecfa = t254;
    *(uint8_t*)0x7fff001fecf9 = t255;
    *(uint64_t*)0x7fff001fecf8 = v3541;

    // 0x142a4a9a3: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v3556;

    // 0x142a4a9e8: cmp r12, rcx
    *(bytes<0>*)<sym> = t256;

    // 0x142a4a9f2: add edx, r13d
    *(bytes<0>*)<sym> = t257;

    // 0x142a4aa08: cmp rax, r8
    *(bytes<0>*)<sym> = t258;

    // 0x142a4aa0b: adc edx, esi
    *(bytes<0>*)<sym> = t259;

    // 0x142a4aa0d: cmp rcx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142a4aa3d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3826;

    // 0x142a4aae2: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xec;
    *(uint64_t*)0x7fff001fed38 = v4022;

    // 0x142a4aaf9: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4051;

    // 0x142a4ab39: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x64;
    *(uint8_t*)0x7fff001fedfe = 0x76;
    *(uint8_t*)0x7fff001fedfd = 0x8a;
    *(uint8_t*)0x7fff001fedfc = 0x80;
    *(uint8_t*)0x7fff001fedfb = 0x52;
    *(uint8_t*)0x7fff001fedfa = 0x7e;
    *(uint8_t*)0x7fff001fedf9 = 0x15;
    *(uint64_t*)0x7fff001fedf8 = v4123;

    // 0x142a4abdc: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x6e;

    // 0x142a4abf9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x1;
    *(uint8_t*)0x7fff001fed1e = 0x8a;
    *(uint8_t*)0x7fff001fed1d = 0x14;
    *(uint8_t*)0x7fff001fed1c = 0x84;
    *(uint8_t*)0x7fff001fed1b = 0xf2;
    *(uint8_t*)0x7fff001fed1a = 0x97;
    *(uint8_t*)0x7fff001fed19 = 0xa6;
    *(uint64_t*)0x7fff001fed18 = v4347;

    // 0x142a4ac0d: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4273;

    // 0x142a4ac1e: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = 0xad;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0xf2;
    *(uint8_t*)0x7fff001fed23 = 0xfc;
    *(uint8_t*)0x7fff001fed22 = 0xf9;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4400;

    // 0x142a4ac34: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4422;

    // 0x142a4ac4c: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4453;

    // 0x142a4ac9f: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001fecef = t260;
    *(uint8_t*)0x7fff001fecee = t261;
    *(uint8_t*)0x7fff001feced = t262;
    *(uint8_t*)0x7fff001fecec = t263;
    *(uint8_t*)0x7fff001feceb = t264;
    *(uint8_t*)0x7fff001fecea = t265;
    *(uint8_t*)0x7fff001fece9 = t266;
    *(uint64_t*)0x7fff001fece8 = v4540;

    // 0x142a4acba: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xb4;
    *(uint8_t*)0x7fff001fed2e = 0x66;
    *(uint8_t*)0x7fff001fed2d = 0xd;
    *(uint8_t*)0x7fff001fed2c = 0xa0;
    *(uint8_t*)0x7fff001fed2b = 0x9;
    *(uint8_t*)0x7fff001fed2a = 0xe7;
    *(uint8_t*)0x7fff001fed29 = 0xe0;
    *(uint64_t*)0x7fff001fed28 = v4573;

    // 0x142a4accc: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4595;

    // 0x142a4ad03: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x29;
    *(uint8_t*)0x7fff001fed56 = 0x75;
    *(uint8_t*)0x7fff001fed55 = 0xf3;
    *(uint8_t*)0x7fff001fed54 = 0xc7;
    *(uint8_t*)0x7fff001fed53 = 0x94;
    *(uint8_t*)0x7fff001fed52 = 0xe1;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v4675;

    // 0x142a4ad80: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x1b;
    *(uint8_t*)0x7fff001fed59 = 0xb;
    *(uint64_t*)0x7fff001fed58 = v4805;

    // 0x142a4adb5: mov ecx, esi
    *(bytes<0>*)<sym> = t267;

    // 0x142a4ade4: mov ecx, esi
    *(bytes<0>*)<sym> = t268;

    // 0x142a4ae12: mov ecx, esi
    *(bytes<0>*)<sym> = t269;

    // 0x142a4ae48: mov ecx, esi
    *(bytes<0>*)<sym> = t270;

    // 0x142a4ae74: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = t271;
    *(uint8_t*)0x7fff001fed36 = t272;
    *(uint8_t*)0x7fff001fed35 = t273;
    *(uint8_t*)0x7fff001fed34 = t274;
    *(uint8_t*)0x7fff001fed33 = t275;
    *(uint8_t*)0x7fff001fed32 = t276;
    *(uint8_t*)0x7fff001fed31 = t277;
    *(uint64_t*)0x7fff001fed30 = v5101;

    // 0x142a4aeb2: mov ecx, esi
    *(bytes<0>*)<sym> = t278;

    // 0x142a4aecd: cmp r10, rax
    *(bytes<0>*)<sym> = t279;

    // 0x142a4af03: and edi, r9d
    *(bytes<0>*)<sym> = t280;

    // 0x142a4af06: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t281;
    *(uint8_t*)0x7fff001fedd6 = t282;
    *(uint8_t*)0x7fff001fedd5 = t283;
    *(uint8_t*)0x7fff001fedd4 = t284;
    *(uint8_t*)0x7fff001fedd3 = t285;
    *(uint8_t*)0x7fff001fedd2 = t286;
    *(uint8_t*)0x7fff001fedd1 = t287;
    *(uint64_t*)0x7fff001fedd0 = v5274;

    // 0x142a4af15: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xe6;
    *(uint8_t*)0x7fff001fed46 = 0xb7;
    *(uint8_t*)0x7fff001fed45 = 0x6;
    *(uint8_t*)0x7fff001fed44 = 0x6b;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0x77;
    *(uint8_t*)0x7fff001fed41 = 0x35;
    *(uint64_t*)0x7fff001fed40 = v5303;

    // 0x142a4af29: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5329;

    // 0x142a4afc9: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0xdc;
    *(uint8_t*)0x7fff001fed66 = 0xca;
    *(uint8_t*)0x7fff001fed65 = 0x73;
    *(uint8_t*)0x7fff001fed64 = 0xce;
    *(uint8_t*)0x7fff001fed63 = 0x59;
    *(uint8_t*)0x7fff001fed62 = 0xce;
    *(uint8_t*)0x7fff001fed61 = 0x4b;
    *(uint64_t*)0x7fff001fed60 = v5510;

    // 0x142a4b00f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x4d;
    *(uint8_t*)0x7fff001fed6e = 0xf0;
    *(uint8_t*)0x7fff001fed6d = 0x8b;
    *(uint8_t*)0x7fff001fed6c = 0x36;
    *(uint8_t*)0x7fff001fed6b = 0xe6;
    *(uint8_t*)0x7fff001fed6a = 0xd5;
    *(uint8_t*)0x7fff001fed69 = 0xab;
    *(uint64_t*)0x7fff001fed68 = v5594;

    // 0x142a4b01d: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5614;

    // 0x142a4b072: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x3a;
    *(uint8_t*)0x7fff001fed76 = 0xec;
    *(uint8_t*)0x7fff001fed75 = 0x1f;
    *(uint8_t*)0x7fff001fed74 = 0x38;
    *(uint8_t*)0x7fff001fed73 = 0xbf;
    *(uint8_t*)0x7fff001fed72 = 0x2a;
    *(uint8_t*)0x7fff001fed71 = 0xd0;
    *(uint64_t*)0x7fff001fed70 = v5720;

    // 0x142a4b08a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5744;

    // 0x142a4b0c3: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xc4;
    *(uint8_t*)0x7fff001fedde = 0xdb;
    *(uint8_t*)0x7fff001feddd = 0x8e;
    *(uint8_t*)0x7fff001feddc = 0x4c;
    *(uint8_t*)0x7fff001feddb = 0x22;
    *(uint8_t*)0x7fff001fedda = 0xf3;
    *(uint8_t*)0x7fff001fedd9 = 0xdc;
    *(uint64_t*)0x7fff001fedd8 = v5821;

    // 0x142a4b119: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0xe0;
    *(uint8_t*)0x7fff001fed86 = 0xe7;
    *(uint8_t*)0x7fff001fed85 = 0x6f;
    *(uint8_t*)0x7fff001fed84 = 0x71;
    *(uint8_t*)0x7fff001fed83 = 0xb4;
    *(uint8_t*)0x7fff001fed82 = 0xce;
    *(uint8_t*)0x7fff001fed81 = 0x14;
    *(uint64_t*)0x7fff001fed80 = v5926;

    // 0x142a4b124: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5944;

    // 0x142a4b131: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t288;
    *(uint8_t*)0x7fff001fed7e = t289;
    *(uint8_t*)0x7fff001fed7d = t290;
    *(uint8_t*)0x7fff001fed7c = t291;
    *(uint8_t*)0x7fff001fed7b = t292;
    *(uint8_t*)0x7fff001fed7a = t293;
    *(uint8_t*)0x7fff001fed79 = t294;
    *(uint64_t*)0x7fff001fed78 = v5839;

    // 0x142a4b14c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5993;

    // 0x142a4b1dd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6164;

    // 0x142a4b1f5: cmp r13, rax
    *(bytes<0>*)<sym> = 0xecc5f66d27ef420c;

    // 0x142a4b238: mov qword ptr [r8 + rcx], r14
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v6260;

    // 0x142a4b256: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7acf2a6f23b14897;

    // 0x142a4b29f: mov qword ptr [rcx + r14], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v6365;

    // 0x142a4b2ba: cmp r8, rax
    *(bytes<0>*)<sym> = 0xddf4d7ef1e7f768d;

    // 0x142a4b339: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t295;
    *(uint8_t*)0x7fff001fee1e = t296;
    *(uint8_t*)0x7fff001fee1d = t297;
    *(uint8_t*)0x7fff001fee1c = t298;
    *(uint8_t*)0x7fff001fee1b = t299;
    *(uint8_t*)0x7fff001fee1a = t300;
    *(uint8_t*)0x7fff001fee19 = t301;
    *(uint64_t*)0x7fff001fee18 = v6571;

    // 0x142a4b384: and r8d, 0x4de2b4
    *(bytes<0>*)<sym> = t302;

    // 0x142a4b38d: cmp rcx, rdx
    *(bytes<0>*)<sym> = t303;

    // 0x142a4b393: or ebx, r8d
    *(bytes<0>*)<sym> = t304;

    // 0x142a4b396: cmp rdx, rdi
    *(bytes<0>*)<sym> = t305;

    // 0x142a4b399: adc esi, 0
    *(bytes<0>*)<sym> = t306;

    // 0x142a4b39c: sub esi, ebx
    *(bytes<0>*)<sym> = t307;

    // 0x142a4b39e: add esi, 0x26f15a
    *(bytes<0>*)<sym> = t308;

    // 0x142a4b47f: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t309;
    *(uint8_t*)0x7fff001fee46 = t310;
    *(uint8_t*)0x7fff001fee45 = t311;
    *(uint8_t*)0x7fff001fee44 = t312;
    *(uint8_t*)0x7fff001fee43 = t313;
    *(uint8_t*)0x7fff001fee42 = t314;
    *(uint8_t*)0x7fff001fee41 = t315;
    *(uint64_t*)0x7fff001fee40 = v7004;

    // 0x142a4b483: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t316;
    *(uint8_t*)0x7fff001fee4e = t317;
    *(uint8_t*)0x7fff001fee4d = t318;
    *(uint8_t*)0x7fff001fee4c = t319;
    *(uint8_t*)0x7fff001fee4b = t320;
    *(uint8_t*)0x7fff001fee4a = t321;
    *(uint8_t*)0x7fff001fee49 = t322;
    *(uint64_t*)0x7fff001fee48 = v6884;

    // 0x142a4b488: mov qword ptr [r12 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t323;
    *(uint8_t*)0x7fff001fee96 = t324;
    *(uint8_t*)0x7fff001fee95 = t325;
    *(uint8_t*)0x7fff001fee94 = t326;
    *(uint8_t*)0x7fff001fee93 = t327;
    *(uint8_t*)0x7fff001fee92 = t328;
    *(uint8_t*)0x7fff001fee91 = t329;
    *(uint64_t*)0x7fff001fee90 = v6978;

    // 0x142a4b4dc: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v7125;

    // 0x142a4b4f5: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t330;
    *(uint8_t*)0x7fff001fef36 = t331;
    *(uint8_t*)0x7fff001fef35 = t332;
    *(uint8_t*)0x7fff001fef34 = t333;
    *(uint8_t*)0x7fff001fef33 = t334;
    *(uint8_t*)0x7fff001fef32 = t335;
    *(uint8_t*)0x7fff001fef31 = t336;
    *(uint64_t*)0x7fff001fef30 = v7156;

    // 0x142a4b521: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v7216;

    // 0x142a4b589: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7352;

    // 0x142a4b60a: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t337;
    *(uint8_t*)0x7fff001fefde = t338;
    *(uint8_t*)0x7fff001fefdd = t339;
    *(uint8_t*)0x7fff001fefdc = t340;
    *(uint8_t*)0x7fff001fefdb = t341;
    *(uint8_t*)0x7fff001fefda = t342;
    *(uint8_t*)0x7fff001fefd9 = t343;
    *(uint64_t*)0x7fff001fefd8 = v7489;

    // 0x14047d146: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xd1;
    *(uint64_t*)0x7fff001fee38 = 0x14047d14b;

    // 0x14047d153: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xd1;
    *(uint64_t*)0x7fff001feff8 = 0x14047d157;

    // 0x1401b0bb9: push rsi
    *(uint8_t*)0x7fff001feff7 = t344;
    *(uint8_t*)0x7fff001feff6 = t345;
    *(uint8_t*)0x7fff001feff5 = t346;
    *(uint8_t*)0x7fff001feff4 = t347;
    *(uint8_t*)0x7fff001feff3 = t348;
    *(uint8_t*)0x7fff001feff2 = t349;
    *(uint8_t*)0x7fff001feff1 = t350;
    *(uint64_t*)0x7fff001feff0 = v7756;

    // 0x1401b0bba: push rdi
    *(uint8_t*)0x7fff001fefef = t351;
    *(uint8_t*)0x7fff001fefee = t352;
    *(uint8_t*)0x7fff001fefed = t353;
    *(uint8_t*)0x7fff001fefec = t354;
    *(uint8_t*)0x7fff001fefeb = t355;
    *(uint8_t*)0x7fff001fefea = t356;
    *(uint8_t*)0x7fff001fefe9 = t357;
    *(uint64_t*)0x7fff001fefe8 = v7788;

    // 0x1401b0bbb: push rbx
    *(uint8_t*)0x7fff001fefe7 = t358;
    *(uint8_t*)0x7fff001fefe6 = t359;
    *(uint8_t*)0x7fff001fefe5 = t360;
    *(uint8_t*)0x7fff001fefe4 = t361;
    *(uint8_t*)0x7fff001fefe3 = t362;
    *(uint8_t*)0x7fff001fefe2 = t363;
    *(uint8_t*)0x7fff001fefe1 = t364;
    *(uint64_t*)0x7fff001fefe0 = v7786;

    // 0x1401b0c45: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x1b;
    *(uint8_t*)0x7fff001fefb9 = 0xc;
    *(uint64_t*)0x7fff001fefb8 = 0x1401b0c48;

    // 0x9ef1afa6e5902066: add byte ptr [rax], al
    *(uint8_t*)0x0 = t365;
    *(uint8_t*)0x0 = t365;

    // 0x9ef1afa6e5902068: add byte ptr [rax], al
    *(uint8_t*)0x0 = t366;
    *(uint8_t*)0x0 = t366;

    // 0x9ef1afa6e590206a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t367;
    *(uint8_t*)0x0 = t367;

    // 0x9ef1afa6e590206c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t368;
    *(uint8_t*)0x0 = t368;

    // 0x9ef1afa6e590206e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t369;
    *(uint8_t*)0x0 = t369;

    // 0x9ef1afa6e5902070: add byte ptr [rax], al
    *(uint8_t*)0x0 = t370;
    *(uint8_t*)0x0 = t370;

    // 0x9ef1afa6e5902072: add byte ptr [rax], al
    *(uint8_t*)0x0 = t371;
    *(uint8_t*)0x0 = t371;

    // 0x9ef1afa6e5902074: add byte ptr [rax], al
    *(uint8_t*)0x0 = t372;
    *(uint8_t*)0x0 = t372;

    // 0x9ef1afa6e5902076: add byte ptr [rax], al
    *(uint8_t*)0x0 = t373;
    *(uint8_t*)0x0 = t373;

    // 0x9ef1afa6e5902078: add byte ptr [rax], al
    *(uint8_t*)0x0 = t374;
    *(uint8_t*)0x0 = t374;

    // 0x9ef1afa6e590207a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t375;
    *(uint8_t*)0x0 = t375;

    // 0x9ef1afa6e590207c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t376;
    *(uint8_t*)0x0 = t376;

    // 0x9ef1afa6e590207e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t377;
    *(uint8_t*)0x0 = t377;

    // 0x9ef1afa6e5902080: add byte ptr [rax], al
    *(uint8_t*)0x0 = t378;
    *(uint8_t*)0x0 = t378;

    // 0x9ef1afa6e5902082: add byte ptr [rax], al
    *(uint8_t*)0x0 = t379;
    *(uint8_t*)0x0 = t379;

    // 0x9ef1afa6e5902084: add byte ptr [rax], al
    *(uint8_t*)0x0 = t380;
    *(uint8_t*)0x0 = t380;

    // 0x9ef1afa6e5902086: add byte ptr [rax], al
    *(uint8_t*)0x0 = t381;
    *(uint8_t*)0x0 = t381;

    // 0x9ef1afa6e5902088: add byte ptr [rax], al
    *(uint8_t*)0x0 = t382;
    *(uint8_t*)0x0 = t382;

    // 0x9ef1afa6e590208a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t383;
    *(uint8_t*)0x0 = t383;

    // 0x9ef1afa6e590208c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t384;
    *(uint8_t*)0x0 = t384;

    // 0x9ef1afa6e590208e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t385;
    *(uint8_t*)0x0 = t385;

    // 0x9ef1afa6e5902090: add byte ptr [rax], al
    *(uint8_t*)0x0 = t386;
    *(uint8_t*)0x0 = t386;

    // 0x9ef1afa6e5902092: add byte ptr [rax], al
    *(uint8_t*)0x0 = t387;
    *(uint8_t*)0x0 = t387;

    // 0x9ef1afa6e5902094: add byte ptr [rax], al
    *(uint8_t*)0x0 = t388;
    *(uint8_t*)0x0 = t388;

    // 0x9ef1afa6e5902096: add byte ptr [rax], al
    *(uint8_t*)0x0 = t389;
    *(uint8_t*)0x0 = t389;

    // 0x9ef1afa6e5902098: add byte ptr [rax], al
    *(uint8_t*)0x0 = t390;
    *(uint8_t*)0x0 = t390;

    // 0x9ef1afa6e590209a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t391;
    *(uint8_t*)0x0 = t391;

    // 0x9ef1afa6e590209c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t392;
    *(uint8_t*)0x0 = t392;

    // 0x9ef1afa6e590209e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t393;
    *(uint8_t*)0x0 = t393;

    // 0x9ef1afa6e59020a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t394;
    *(uint8_t*)0x0 = t394;

    // 0x9ef1afa6e59020a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x9ef1afa6e59020a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x9ef1afa6e59020a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x9ef1afa6e59020a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x9ef1afa6e59020aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x9ef1afa6e59020ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x9ef1afa6e59020ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x9ef1afa6e59020b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x9ef1afa6e59020b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x9ef1afa6e59020b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x9ef1afa6e59020b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x9ef1afa6e59020b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x9ef1afa6e59020ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;
```
